"""#31 audit regressions: verification integrity and provider honesty."""

from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import llm as llm_mod  # noqa: E402
from bugfix_loop import nodes  # noqa: E402
from bugfix_loop.runner import run_task  # noqa: E402


class VerificationIntegrityTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.repo = self.root / "repo"
        (self.repo / "src").mkdir(parents=True)
        (self.repo / "scripts").mkdir()
        (self.repo / "src" / "compute.py").write_text(
            "def score(x):\n    return x + 1\n", encoding="utf-8"
        )
        (self.repo / "scripts" / "check.py").write_text(
            "import sys\nsys.exit(0)\n", encoding="utf-8"
        )

    def tearDown(self):
        self._tmp.cleanup()

    def write_task(self, **overrides):
        task = {
            "task_id": "integrity",
            "repo": str(self.repo),
            "bug": "score is off by one",
            "logs": "",
            "test_cmd": f'"{sys.executable}" scripts/check.py',
            "max_attempts": 3,
        }
        task.update(overrides)
        path = self.root / "task.json"
        path.write_text(json.dumps(task), encoding="utf-8")
        return str(path)

    def _llm(self, patch_text):
        class PatchingLLM:
            def complete(self, system, user, *, json_mode=False):
                if "[classify]" in system or "[repro]" in system:
                    return '{"category": "logic", "severity": "medium"}'
                return (
                    "```diff\n"
                    "--- a/scripts/check.py\n"
                    "+++ b/scripts/check.py\n"
                    "@@ -1,2 +1,2 @@\n"
                    "-import sys\n"
                    "+import os\n"
                    " sys.exit(0)\n"
                    "```"
                )

        return PatchingLLM()

    def test_test_command_targets(self):
        targets = nodes._test_command_targets(
            f'"{sys.executable}" scripts/check.py', str(self.repo)
        )
        self.assertEqual(targets, {"scripts/check.py"})

    def test_test_command_targets_normalise_absolute_and_hidden_paths(self):
        hidden = self.repo / ".hidden"
        hidden.mkdir()
        (hidden / "check.py").write_text("pass\n", encoding="utf-8")
        absolute = str(self.repo.resolve() / "scripts" / "check.py")
        targets = nodes._test_command_targets(
            f'python "{absolute}" --flag ./scripts/../.hidden/check.py notes.txt',
            str(self.repo),
        )
        self.assertIn("scripts/check.py", targets)
        self.assertIn(".hidden/check.py", targets)
        self.assertNotIn("notes.txt", targets)
        self.assertNotIn("--flag", targets)

        unquoted = nodes._test_command_targets(
            rf'python {self.repo.resolve()}\scripts\check.py --flag',
            str(self.repo),
        )
        self.assertEqual(unquoted, {"scripts/check.py"})

    def test_self_modifying_patch_is_rejected_with_absolute_test_command(self):
        state = {
            "repo": str(self.repo),
            "test_cmd": f'"{sys.executable}" "{self.repo.resolve() / "scripts" / "check.py"}"',
            "patch": (
                "--- a/scripts/check.py\n+++ b/scripts/check.py\n"
                "@@ -1 +1 @@\n-import sys\n+import os\n"
            ),
            "patch_files": ["scripts/check.py"],
            "attempts": 0,
        }
        result = nodes.verify(state)
        self.assertEqual(result["verify_kind"], "test_tampered")

    def test_self_modifying_patch_is_rejected_and_does_not_retry(self):
        state = {
            "repo": str(self.repo),
            "test_cmd": f'"{sys.executable}" scripts/check.py',
            "patch": (
                "--- a/scripts/check.py\n+++ b/scripts/check.py\n"
                "@@ -1 +1 @@\n-import sys\n+import os\n"
            ),
            "patch_files": ["scripts/check.py"],
            "attempts": 0,
        }
        result = nodes.verify(state)
        self.assertEqual(result["verify_kind"], "test_tampered")
        self.assertFalse(result["verify_ok"])
        self.assertEqual(nodes.route_verify(result), "escalate")
        self.assertIn("self-modifying", " ".join(result["log"]))

    def test_route_verify_stops_on_cannot_prove(self):
        state = {"verify_ok": False, "verify_kind": "cannot_prove", "attempts": 1, "max_attempts": 3}
        self.assertEqual(nodes.route_verify(state), "escalate")

    def test_escalate_distinguishes_write_denied_from_verify_failed(self):
        for allow, expected in ((False, "write-denied"), (True, "verify-failed")):
            with self.subTest(allow_write=allow):
                state = {
                    "task_id": "integrity",
                    "allow_write": allow,
                    "attempts": 2,
                    "max_attempts": 2,
                    "verify_kind": "test_tampered",
                    "verify_output": "",
                    "review_notes": "",
                    "llm_provider": "mock",
                }
                result = nodes.escalate(state)
                self.assertEqual(result["failure_kind"], expected)
                self.assertIn(f"failure: {expected}", result["report"])
                self.assertIn("llm provider: mock", result["report"])


class MockFallbackTests(unittest.TestCase):
    def test_no_provider_fails_loudly(self):
        clean = {k: v for k, v in os.environ.items() if not k.startswith("BUGFIX_LLM_")}
        with mock.patch.object(llm_mod, "load_env", lambda: None), mock.patch.dict(
            os.environ, clean, clear=True
        ):
            with self.assertRaises(ValueError) as ctx:
                llm_mod.get_llm()
        self.assertIn("no LLM provider configured", str(ctx.exception))

    def test_explicit_mock_still_works(self):
        clean = {k: v for k, v in os.environ.items() if not k.startswith("BUGFIX_LLM_")}
        clean["BUGFIX_LLM_PROVIDER"] = "mock"
        with mock.patch.object(llm_mod, "load_env", lambda: None), mock.patch.dict(
            os.environ, clean, clear=True
        ):
            llm = llm_mod.get_llm()
        self.assertEqual(type(llm).__name__, "MockLLM")

    def test_run_task_saves_snapshot_when_get_llm_fails(self):
        from bugfix_loop import runner as runner_mod

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            home = root / "home"
            repo = root / "repo"
            home.mkdir()
            repo.mkdir()
            task = root / "task.json"
            task.write_text(
                json.dumps({"task_id": "snap", "repo": str(repo), "bug": "b", "test_cmd": "echo ok"}),
                encoding="utf-8",
            )
            with mock.patch.object(
                runner_mod, "get_llm", side_effect=ValueError("no LLM provider configured")
            ):
                with self.assertRaises(ValueError):
                    run_task(str(task), home=home)
            thread = next((home / ".bugfix-loop" / "threads").iterdir())
            state = runner_mod.load_state(home, thread.name)
            self.assertEqual(state["status"], "failed")
            self.assertTrue(any("no LLM provider configured" in line for line in state["log"]))


if __name__ == "__main__":
    unittest.main()
