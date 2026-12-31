"""#31 follow-up: model-name diagnostics and executable repro experiments."""

from __future__ import annotations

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
from bugfix_loop.batch import BatchMatrix  # noqa: E402


class ModelDiagnosticsTests(unittest.TestCase):
    def test_aliases_and_default_marker(self):
        for raw, expected in (
            ("subq", "opencode-go/subq-savant-1.4-free"),
            ("subq-savant-1.4-free", "opencode-go/subq-savant-1.4-free"),
            ("deepseek/deepseek-flash", "deepseek/deepseek-flash"),
            ("default", ""),
            ("AUTO", ""),
        ):
            with self.subTest(raw=raw), mock.patch.dict(
                os.environ, {"BUGFIX_LLM_MODEL": raw}
            ):
                self.assertEqual(llm_mod._opencode_model(), expected)

    def test_malformed_explicit_model_fails_loudly(self):
        for bad in ("noslash", "a/", "/b", "a/b/c"):
            with self.subTest(bad=bad), mock.patch.dict(
                os.environ, {"BUGFIX_LLM_MODEL": bad}
            ):
                with self.assertRaises(ValueError) as ctx:
                    llm_mod._opencode_model()
                self.assertIn("provider/model", str(ctx.exception))

    def test_hint_only_for_opencode_model_errors(self):
        err = 'opencode-server: HTTP 404: {"_tag":"ModelNotFoundError"}'
        self.assertIn("opencode service restart", llm_mod.opencode_model_hint(err))
        self.assertIn("BUGFIX_LLM_MODEL=default", llm_mod.opencode_model_hint(err))
        self.assertEqual(llm_mod.opencode_model_hint("some unrelated error"), "some unrelated error")
        self.assertEqual(
            llm_mod.opencode_model_hint('other-service: HTTP 404: {"_tag":"ModelNotFoundError"}'),
            'other-service: HTTP 404: {"_tag":"ModelNotFoundError"}',
        )

    def test_empty_override_keeps_config_fallback(self):
        with tempfile.TemporaryDirectory() as tmp:
            config_dir = Path(tmp)
            (config_dir / "opencode.json").write_text(
                json.dumps({"model": "alpha/m1"}), encoding="utf-8"
            )
            with mock.patch.dict(
                os.environ, {"BUGFIX_LLM_MODEL": "", "OPENCODE_CONFIG_DIR": str(config_dir)}
            ):
                self.assertEqual(llm_mod._opencode_model(), "alpha/m1")


class ReproExperimentTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        (self.root / "artifacts").mkdir()

    def tearDown(self):
        self._tmp.cleanup()

    def test_extract_experiment_requires_commands(self):
        self.assertIsNone(nodes._extract_experiment("plain text reproduction"))
        self.assertIsNone(nodes._extract_experiment('{"experiment": {}}'))
        self.assertIsNone(
            nodes._extract_experiment(
                '{"experiment": {"baseline_cmd": "echo A", "expected": "A fails"}}'
            )
        )
        self.assertIsNone(
            nodes._extract_experiment(
                '{"experiment": {"baseline_cmd": "echo A", "treatment_cmd": "echo B"}}'
            )
        )
        parsed = nodes._extract_experiment(
            '```json\n{"experiment": {"baseline_cmd": "echo A", '
            '"treatment_cmd": "echo B", "expected": "A fails, B passes"}}\n```'
        )
        self.assertEqual(parsed["commands"]["baseline_cmd"], "echo A")
        self.assertEqual(parsed["expected"], "A fails, B passes")
        self.assertEqual(len(parsed["matrix"]["entries"]), 2)

    def test_extract_experiment_from_mixed_reply_and_binds_repo(self):
        reply = (
            "Repro steps:\n```bash\npython repro.py\n```\n"
            "Conclusion: stale bounds.\n"
            '```json\n{"experiment": {"baseline_cmd": "python A", '
            '"treatment_cmd": "python B", "expected": "A fails B passes"}}\n```\n'
        )
        parsed = nodes._extract_experiment(reply, repo="E:/some-project")
        self.assertIsNotNone(parsed)
        self.assertEqual(parsed["matrix"]["repo"], "E:/some-project")

    def test_plain_repro_does_not_write_a_matrix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            class PlainLLM:
                def complete(self, system, user, *, json_mode=False):
                    return "Steps: click during scroll"

            result = nodes.repro(
                {
                    "_llm": PlainLLM(),
                    "artifacts_dir": str(root),
                    "bug": "b",
                    "hypothesis": "",
                    "suspects": [],
                    "attempts": 0,
                }
            )
            self.assertNotIn("repro_experiment", result)
            self.assertEqual(list(root.glob("discrimination-matrix-*.json")), [])

    def test_repro_writes_executable_matrix_and_escalate_links_it(self):
        class ExperimentLLM:
            def complete(self, system, user, *, json_mode=False):
                return json.dumps(
                    {
                        "repro": "bounds are stale, not product code",
                        "experiment": {
                            "baseline_cmd": "python probe.py A",
                            "treatment_cmd": "python probe.py B",
                            "control_cmd": "python probe.py C",
                            "expected": "A/C fail, B passes",
                        },
                    }
                )

        state = {
            "_llm": ExperimentLLM(),
            "artifacts_dir": str(self.root),
            "bug": "click misses during scroll",
            "hypothesis": "stale bounds",
            "suspects": [],
            "attempts": 0,
        }
        result = nodes.repro(state)
        experiment = result["repro_experiment"]
        matrix_path = Path(experiment["matrix_path"])
        self.assertTrue(matrix_path.is_file())
        matrix = BatchMatrix.from_file(matrix_path)
        self.assertEqual(
            [entry.id for entry in matrix.entries], ["baseline", "treatment", "control"]
        )
        escalation = nodes.escalate(
            {
                "task_id": "demo",
                "allow_write": False,
                "attempts": 1,
                "max_attempts": 1,
                "verify_kind": "cannot_prove",
                "verify_output": "",
                "review_notes": "",
                "repro_experiment": experiment,
            }
        )
        self.assertIn("bugfix-loop batch --matrix", escalation["report"])
        self.assertIn("A/C fail, B passes", escalation["report"])


if __name__ == "__main__":
    unittest.main()
