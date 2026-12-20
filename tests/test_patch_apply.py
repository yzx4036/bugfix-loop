"""Iteration #03: patch parsing, isolated verification and safe apply/revert.

    PYTHONPATH=src python3 -m unittest tests.test_patch_apply -v

``python3`` is the POSIX spelling: on Windows use ``python``.  Subprocess test
commands inside the suite use ``sys.executable`` instead of either name.
"""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import cli, nodes, runner as runner_mod, tools  # noqa: E402
from bugfix_loop import adapters as adapters_mod  # noqa: E402
from bugfix_loop.tools import (  # noqa: E402
    check_rel_path,
    parse_patch,
    patch_real_path,
    patch_target_paths,
    repo_sandbox,
)

#: The system ``patch`` backs verify/apply on non-git trees; tests that reach
#: it skip where it is unavailable (e.g. the windows-latest CI runner).
requires_patch = unittest.skipUnless(
    shutil.which("patch"), "system 'patch' command not available"
)

DEFECTIVE = """def score(records):
    return records[0] + len(records[1:])
"""

RED_TEST = """import unittest

from src.compute import score


class ScoreTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(score([]), 0)
"""

FIX_PATCH = """--- a/src/compute.py
+++ b/src/compute.py
@@ -1,2 +1,4 @@
 def score(records):
+    if not records:
+        return 0
     return records[0] + len(records[1:])
"""

MODIFY_A = """--- a/a.txt
+++ b/a.txt
@@ -1 +1 @@
-one
+two
"""

CREATE_644 = """new file mode 100644
--- /dev/null
+++ b/new.txt
@@ -0,0 +1 @@
+hello
"""

CREATE_755 = """new file mode 100755
--- /dev/null
+++ b/bin/tool.sh
@@ -0,0 +1 @@
+#!/bin/sh
"""


def _wait_for(path, timeout=20.0):
    deadline = time.monotonic() + timeout
    while not Path(path).exists():
        if time.monotonic() > deadline:
            raise AssertionError(f"timed out waiting for {path}")
        time.sleep(0.01)


def _symlink_or_skip(test, target, link, *, target_is_directory=False):
    """Create a symlink, or skip when the platform/privileges forbid it.

    Windows needs SeCreateSymbolicLinkPrivilege (or developer mode); the flag
    is ignored on POSIX.
    """
    try:
        os.symlink(target, link, target_is_directory=target_is_directory)
    except (OSError, NotImplementedError) as exc:  # e.g. WinError 1314
        test.skipTest(f"cannot create symlinks here: {exc}")


def _hold_lock_worker(home, thread_id, marker, hold_seconds):
    """Child process: hold the thread lock, announce it, then sleep."""
    from bugfix_loop import runner as child_runner

    with child_runner.thread_lock(home, thread_id, timeout=10):
        Path(marker).write_text("locked", encoding="utf-8")
        time.sleep(hold_seconds)


# --------------------------------------------------------------------------- #
# A. patch parsing
# --------------------------------------------------------------------------- #


class PatchParsingTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def test_parse_plain_modify(self):
        entries = parse_patch("--- a/x.py\n+++ b/x.py\n@@ -1 +1 @@\n-old\n+new\n")
        self.assertEqual(len(entries), 1)
        entry = entries[0]
        self.assertEqual(entry.old_path, "a/x.py")
        self.assertEqual(entry.new_path, "b/x.py")
        self.assertEqual(entry.kind, "modify")
        self.assertIsNone(entry.mode)

    def test_parse_create_and_delete_dev_null(self):
        create = parse_patch("--- /dev/null\n+++ b/new.txt\n@@ -0,0 +1 @@\n+hi\n")
        self.assertIsNone(create[0].old_path)
        self.assertEqual(create[0].new_path, "b/new.txt")
        self.assertEqual(create[0].kind, "create")
        delete = parse_patch("--- a/old.txt\n+++ /dev/null\n@@ -1 +0,0 @@\n-bye\n")
        self.assertEqual(delete[0].old_path, "a/old.txt")
        self.assertIsNone(delete[0].new_path)
        self.assertEqual(delete[0].kind, "delete")

    def test_parse_git_extended_headers(self):
        rename = parse_patch(
            "diff --git a/old.txt b/new.txt\n"
            "similarity index 100%\n"
            "rename from old.txt\n"
            "rename to new.txt\n"
        )
        self.assertEqual((rename[0].old_path, rename[0].new_path), ("old.txt", "new.txt"))
        self.assertEqual(rename[0].kind, "rename")

        mode = parse_patch("diff --git a/x.sh b/x.sh\nold mode 100644\nnew mode 100755\n")
        self.assertEqual(mode[0].kind, "mode")
        self.assertEqual(mode[0].mode, "100755")

        binary = parse_patch(
            "diff --git a/x.bin b/x.bin\nnew file mode 100644\n"
            "index 0000000..e69de29\nGIT binary patch\nliteral 0\nHcmV?d00001\n"
        )
        self.assertEqual(binary[0].kind, "binary")
        self.assertEqual(binary[0].mode, "100644")

        differ = parse_patch(
            "diff --git a/x.bin b/x.bin\nBinary files a/x.bin and b/x.bin differ\n"
        )
        self.assertEqual(differ[0].kind, "binary")
        self.assertEqual((differ[0].old_path, differ[0].new_path), ("a/x.bin", "b/x.bin"))

    def test_hunk_content_is_not_mistaken_for_headers(self):
        patch = "--- a/x.txt\n+++ b/x.txt\n@@ -1,2 +1,2 @@\n--- removed\n+++ added\n"
        entries = parse_patch(patch)
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0].kind, "modify")

    def test_multiple_files_without_git_headers(self):
        patch = (
            "--- a/x.txt\n+++ b/x.txt\n@@ -1 +1 @@\n-a\n+b\n"
            "--- a/y.txt\n+++ b/y.txt\n@@ -1 +1 @@\n-c\n+d\n"
        )
        self.assertEqual([e.new_path for e in parse_patch(patch)], ["b/x.txt", "b/y.txt"])

    def test_patch_real_path_strips_p1(self):
        self.assertEqual(patch_real_path("a/src/x.py"), "src/x.py")
        self.assertEqual(patch_real_path("b/src/x.py"), "src/x.py")
        # Any other prefix is stripped too: it is not a reason to let it pass.
        self.assertEqual(patch_real_path("other/x.py"), "x.py")
        # -p1 strips the first component *before* collapsing "." / empty parts.
        self.assertEqual(patch_real_path("./x"), "x")
        self.assertEqual(patch_real_path("a/./x"), "x")
        self.assertEqual(patch_real_path("a//x"), "x")
        for bad in ("/etc/x", "//x", "C:/x", "c:x", "a/C:/x", "a/../../x", "x.py", "", "a/./"):
            with self.subTest(path=bad), self.assertRaises(ValueError):
                patch_real_path(bad)

    @requires_patch
    def test_patch_real_path_matches_patch_p1(self):
        cases = {"./x": "x", "a/./x": "x", "a//x": "x", "a/b/x": "b/x", "other/x": "x"}
        for index, (header, expected) in enumerate(cases.items()):
            with self.subTest(header=header):
                self.assertEqual(patch_real_path(header), expected)
                work = self.root / f"p1-{index}"
                target = work / expected
                target.parent.mkdir(parents=True)
                target.write_text("one\n", encoding="utf-8")
                patch = f"--- {header}\n+++ {header}\n@@ -1 +1 @@\n-one\n+two\n"
                code, output = tools.run_cmd(
                    "patch --dry-run -p1 --batch", cwd=str(work), input_text=patch
                )
                self.assertEqual(code, 0, f"{header}: {output}")

    def test_parse_malformed_and_empty(self):
        self.assertEqual(parse_patch(""), [])
        self.assertEqual(parse_patch("  \n"), [])
        self.assertEqual(parse_patch("not a diff\n"), [])
        entries = parse_patch("--- a/x.txt\n")  # header-only: modelled as delete
        self.assertEqual(len(entries), 1)
        self.assertEqual((entries[0].old_path, entries[0].new_path), ("a/x.txt", None))
        self.assertEqual(entries[0].kind, "delete")

    def test_parse_c_style_quoted_header(self):
        patch = '--- "a/sp ace.txt"\n+++ "b/sp ace.txt"\n@@ -1 +1 @@\n-a\n+b\n'
        entries = parse_patch(patch)
        self.assertEqual(
            (entries[0].old_path, entries[0].new_path), ("a/sp ace.txt", "b/sp ace.txt")
        )
        self.assertEqual(patch_target_paths(patch), ["sp ace.txt"])

    def test_tab_separated_timestamp_keeps_spaces(self):
        patch = (
            "--- a/foo bar.txt\t2020-01-01 00:00:00\n"
            "+++ b/foo bar.txt\t\n"
            "@@ -1 +1 @@\n-a\n+b\n"
        )
        self.assertEqual(patch_target_paths(patch), ["foo bar.txt"])

    def test_diff_git_fallback(self):
        entries = parse_patch("diff --git a/x.txt b/x.txt\n")
        self.assertEqual(len(entries), 1)
        self.assertEqual(
            (entries[0].old_path, entries[0].new_path, entries[0].kind),
            ("a/x.txt", "b/x.txt", "modify"),
        )
        # Mirror form with spaces resolves; a non-mirrored pair fails closed.
        entries = parse_patch(
            "diff --git a/foo bar.txt b/foo bar.txt\nold mode 100644\nnew mode 100755\n"
        )
        self.assertEqual(
            (entries[0].old_path, entries[0].new_path, entries[0].kind),
            ("a/foo bar.txt", "b/foo bar.txt", "mode"),
        )
        with self.assertRaises(ValueError):
            parse_patch("diff --git a/old.txt b/new.txt\nold mode 100644\nnew mode 100755\n")

    def test_rename_and_copy_single_entry(self):
        cases = {
            "rename-meta": (
                "diff --git a/old.txt b/new.txt\nsimilarity index 100%\n"
                "rename from old.txt\nrename to new.txt\n",
                ("rename", "old.txt", "new.txt"),
            ),
            "rename-hunk": (
                "diff --git a/old.txt b/new.txt\nsimilarity index 90%\n"
                "rename from old.txt\nrename to new.txt\nindex 1..2 100644\n"
                "--- a/old.txt\n+++ b/new.txt\n@@ -1,2 +1,2 @@\n one\n-two\n+TWO\n",
                ("rename", "old.txt", "new.txt"),
            ),
            "rename-quoted": (
                'diff --git "a/old name.txt" "b/new name.txt"\nsimilarity index 90%\n'
                'rename from "old name.txt"\nrename to "new name.txt"\n',
                ("rename", "old name.txt", "new name.txt"),
            ),
            "copy-meta": (
                "diff --git a/src.txt b/copy.txt\nsimilarity index 100%\n"
                "copy from src.txt\ncopy to copy.txt\n",
                ("copy", "src.txt", "copy.txt"),
            ),
            "copy-hunk": (
                "diff --git a/src.txt b/copy.txt\nsimilarity index 90%\n"
                "copy from src.txt\ncopy to copy.txt\nindex 1..2 100644\n"
                "--- a/src.txt\n+++ b/copy.txt\n@@ -1,2 +1,2 @@\n one\n-two\n+TWO\n",
                ("copy", "src.txt", "copy.txt"),
            ),
            "copy-quoted": (
                'diff --git "a/src name.txt" "b/copy name.txt"\nsimilarity index 90%\n'
                'copy from "src name.txt"\ncopy to "copy name.txt"\n',
                ("copy", "src name.txt", "copy name.txt"),
            ),
        }
        for name, (patch, expected) in cases.items():
            with self.subTest(case=name):
                entries = parse_patch(patch)
                self.assertEqual(len(entries), 1, entries)
                entry = entries[0]
                self.assertEqual(
                    (entry.kind, entry.old_path, entry.new_path), expected
                )
                self.assertEqual(
                    patch_target_paths(patch), [expected[1], expected[2]]
                )

    def test_patch_target_paths(self):
        self.assertEqual(
            patch_target_paths("--- /dev/null\n+++ b/new.txt\n@@ -0,0 +1 @@\n+hi\n"),
            ["new.txt"],
        )
        self.assertEqual(patch_target_paths("--- a/x\n+++ b/x\n@@ -1 +1 @@\n-a\n+b\n"), ["x"])

    def test_check_rel_path(self):
        self.assertEqual(check_rel_path("./a//b.txt"), "a/b.txt")
        for bad in ("/abs", "C:/x", "a/../../x", "", ".."):
            with self.subTest(path=bad), self.assertRaises(ValueError):
                check_rel_path(bad)


# --------------------------------------------------------------------------- #
# B. isolated verification
# --------------------------------------------------------------------------- #


class PatchAvailabilityTests(unittest.TestCase):
    """The `patch` probe behind the fail-closed paths of verify/apply."""

    def test_reason_is_none_when_patch_is_on_path(self):
        with mock.patch("bugfix_loop.tools.shutil.which", return_value="/usr/bin/patch"):
            self.assertIsNone(tools.patch_unavailable_reason())

    def test_reason_names_platform_and_install_hint(self):
        with mock.patch("bugfix_loop.tools.shutil.which", return_value=None):
            reason = tools.patch_unavailable_reason()
        self.assertIn(sys.platform, reason)
        self.assertIn("patch", reason)
        self.assertIn("install", reason)


class VerifySandboxTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.repo = self.root / "repo"
        (self.repo / "src").mkdir(parents=True)
        (self.repo / "tests").mkdir()
        (self.repo / "src" / "compute.py").write_text(DEFECTIVE, encoding="utf-8")
        (self.repo / "tests" / "test_compute.py").write_text(RED_TEST, encoding="utf-8")

    def tearDown(self):
        self._tmp.cleanup()

    def verify_state(self, **overrides) -> dict:
        state = {
            "repo": str(self.repo),
            "patch": FIX_PATCH,
            "patch_files": ["src/compute.py"],
            "test_cmd": f'"{sys.executable}" -m unittest discover -s tests -q',
            "attempts": 0,
            "max_attempts": 3,
        }
        state.update(overrides)
        return nodes.verify(state)

    def test_verify_kind_ok_on_red_then_green(self):
        result = self.verify_state()
        self.assertTrue(result["verify_ok"], result)
        self.assertEqual(result["verify_kind"], "ok")

    def test_environment_failure_is_not_a_product_failure(self):
        with mock.patch.object(
            nodes, "repo_sandbox", side_effect=OSError("No space left on device")
        ):
            result = self.verify_state()
        self.assertFalse(result["verify_ok"])
        self.assertEqual(result["verify_kind"], "environment")
        self.assertIn("not a product defect", result["verify_output"])
        self.assertTrue(
            any("not a product defect" in line for line in result["log"]),
            result["log"],
        )

    def test_patch_target_missing_reports_the_real_path(self):
        (self.repo / "src" / "nodes").mkdir()
        (self.repo / "src" / "nodes" / "views.py").write_text("x = 1\n", encoding="utf-8")
        patch = (
            "diff --git a/src/views.py b/src/views.py\n"
            "--- a/src/views.py\n"
            "+++ b/src/views.py\n"
            "@@ -1 +1 @@\n"
            "-x = 1\n"
            "+x = 2\n"
        )
        result = self.verify_state(patch=patch, patch_files=["src/views.py"])
        self.assertFalse(result["verify_ok"])
        self.assertEqual(result["verify_kind"], "patch_failed")
        self.assertIn("patch target does not exist", result["verify_output"])
        self.assertIn("src/nodes/views.py", result["verify_output"])

    def test_repo_that_is_not_a_directory_is_an_environment_failure(self):
        file_path = self.root / "not-a-repo.txt"
        file_path.write_text("x", encoding="utf-8")
        result = self.verify_state(repo=str(file_path))
        self.assertEqual(result["verify_kind"], "environment")
        self.assertIn("not a directory", result["verify_output"])

    def test_rename_missing_source_is_reported(self):
        (self.repo / "newname.txt").write_text("x\n", encoding="utf-8")
        patch = (
            "diff --git a/old.txt b/newname.txt\n"
            "rename from old.txt\n"
            "rename to newname.txt\n"
        )
        result = self.verify_state(patch=patch, patch_files=[])
        self.assertEqual(result["verify_kind"], "patch_failed")
        self.assertIn("old.txt", result["verify_output"])

    def test_escalation_report_names_the_failure_kind(self):
        result = nodes.escalate(
            {
                "task_id": "t",
                "attempts": 1,
                "max_attempts": 2,
                "verify_kind": "environment",
                "verify_output": "boom",
                "artifacts_dir": str(self.root),
            }
        )
        self.assertIn("验证环境异常", result["report"])
        self.assertIn("environment", result["report"])

    def snapshot(self, root=None) -> dict:
        root = Path(root or self.repo)
        result = {}
        for path in sorted(root.rglob("*")):
            rel = path.relative_to(root).as_posix()
            if path.is_symlink():
                result[rel] = ("link", os.readlink(path))
            elif path.is_file():
                result[rel] = (
                    "file",
                    hashlib.sha256(path.read_bytes()).hexdigest(),
                    stat.S_IMODE(path.stat().st_mode),
                )
            elif path.is_dir():
                result[rel] = ("dir",)
        return result

    def test_verify_fails_closed_without_patch(self):
        empty_bin = self.root / "empty-bin"
        empty_bin.mkdir()
        calls = []
        real_run = tools.run_cmd

        def recording(cmd, *, cwd, timeout, max_output=20_000):
            calls.append(cmd)
            return real_run(cmd, cwd=cwd, timeout=timeout, max_output=max_output)

        # PATH masking (not a mock): `patch` really is unresolvable here.
        # The shell adapter is swapped in the registry: that is the seam
        # verify() resolves its test command through.
        with mock.patch.dict(os.environ, {"PATH": str(empty_bin)}), \
                mock.patch.dict(adapters_mod._ADAPTERS, {"shell": recording}):
            result = self.verify_state()
        self.assertFalse(result["verify_ok"])
        self.assertEqual(result["attempts"], 1)
        self.assertIn("cannot prove fix", result["verify_output"])
        self.assertIn("patch", result["verify_output"])
        self.assertTrue(any("cannot_prove_fix" in line for line in result["log"]))
        # The pre-patch defect test ran; the patch command never did.
        self.assertTrue(any("unittest" in cmd for cmd in calls), calls)
        self.assertFalse(any(cmd.startswith("patch") for cmd in calls), calls)

    @requires_patch
    def test_verify_red_then_green(self):
        result = self.verify_state()
        self.assertTrue(result["verify_ok"], result)
        self.assertEqual(result["attempts"], 0)
        log = "\n".join(result["log"])
        self.assertIn("pre-patch red", log)
        self.assertIn("post-patch green", log)

    @requires_patch
    def test_verify_leaves_repo_unchanged(self):
        before = self.snapshot()
        self.verify_state()
        self.assertEqual(self.snapshot(), before)

    @requires_patch
    def test_verify_leaves_git_worktree_and_index_unchanged(self):
        subprocess.run(["git", "init", "-q"], cwd=self.repo, check=True)
        subprocess.run(["git", "add", "."], cwd=self.repo, check=True)
        subprocess.run(
            ["git", "-c", "user.email=t@example.com", "-c", "user.name=t", "commit", "-qm", "init"],
            cwd=self.repo,
            check=True,
        )
        before = self.snapshot()
        result = self.verify_state()
        self.assertTrue(result["verify_ok"], result)
        self.assertEqual(self.snapshot(), before)
        status = subprocess.run(
            ["git", "status", "--porcelain"], cwd=self.repo, capture_output=True, text=True
        )
        self.assertEqual(status.stdout, "")

    def test_verify_green_before_patch_cannot_prove_fix(self):
        (self.repo / "tests" / "test_compute.py").write_text(
            "import unittest\n\n"
            "class Green(unittest.TestCase):\n"
            "    def test_ok(self):\n"
            "        self.assertTrue(True)\n",
            encoding="utf-8",
        )
        result = self.verify_state()
        self.assertFalse(result["verify_ok"])
        self.assertEqual(result["attempts"], 1)
        self.assertTrue(any("cannot_prove_fix" in line for line in result["log"]))

    def test_verify_empty_patch_skips_test_cmd(self):
        sentinel = self.root / "sentinel"
        test_cmd = f'"{sys.executable}" -c "open({str(sentinel)!r}, \'w\').close()"'
        result = self.verify_state(patch="", test_cmd=test_cmd)
        self.assertFalse(result["verify_ok"])
        self.assertEqual(result["attempts"], 1)
        self.assertFalse(sentinel.exists())

    @requires_patch
    def test_verify_patch_apply_failure(self):
        bad = (
            "--- a/src/compute.py\n+++ b/src/compute.py\n@@ -1,2 +1,2 @@\n"
            " def nope(records):\n-    return 1\n+    return 2\n"
        )
        # Non-zero start: proves the node increments instead of writing 1.
        result = self.verify_state(patch=bad, attempts=2)
        self.assertFalse(result["verify_ok"])
        self.assertEqual(result["attempts"], 3)
        self.assertIn("patch", result["verify_output"].lower())

    def test_verify_cannot_prove_increments_attempts(self):
        (self.repo / "tests" / "test_compute.py").write_text(
            "import unittest\n\n"
            "class Green(unittest.TestCase):\n"
            "    def test_ok(self):\n"
            "        self.assertTrue(True)\n",
            encoding="utf-8",
        )
        result = self.verify_state(attempts=2)
        self.assertFalse(result["verify_ok"])
        self.assertEqual(result["attempts"], 3)

    def test_verify_path_escape_rejected_before_patch(self):
        outside = self.root / "outside"
        outside.mkdir()
        _symlink_or_skip(self, outside, self.repo / "link", target_is_directory=True)
        cases = {
            "old-end": "--- a/../../x\n+++ b/../../x\n@@ -1 +1 @@\n-a\n+b\n",
            "new-end": "--- a/src/compute.py\n+++ b/../outside.txt\n@@ -1 +1 @@\n-a\n+b\n",
            "absolute": "--- /etc/x\n+++ b/src/compute.py\n@@ -1 +1 @@\n-a\n+b\n",
            "drive": "--- a/C:/x\n+++ b/src/compute.py\n@@ -1 +1 @@\n-a\n+b\n",
            "symlink-parent": "--- a/link/x.txt\n+++ b/link/x.txt\n@@ -1 +1 @@\n-a\n+b\n",
        }
        before_repo = self.snapshot()
        before_root = self.snapshot(self.root)
        for name, patch in cases.items():
            with self.subTest(case=name):
                with mock.patch.object(nodes, "run_cmd") as run:
                    result = self.verify_state(patch=patch, patch_files=[])
                run.assert_not_called()
                self.assertFalse(result["verify_ok"])
        self.assertFalse((outside / "x.txt").exists())
        self.assertEqual(self.snapshot(), before_repo)
        self.assertEqual(self.snapshot(self.root), before_root)

    @requires_patch
    def test_verify_sandbox_cleanup(self):
        sandbox_root = self.root / "sandbox-root"
        sandbox_root.mkdir()
        bad = (
            "--- a/src/compute.py\n+++ b/src/compute.py\n@@ -1,2 +1,2 @@\n"
            " def nope(records):\n-    return 1\n+    return 2\n"
        )
        with mock.patch.object(tools.tempfile, "tempdir", str(sandbox_root)):
            self.assertTrue(self.verify_state()["verify_ok"])
            self.assertEqual(list(sandbox_root.glob("bugfix-sandbox-*")), [])
            self.assertFalse(self.verify_state(patch=bad)["verify_ok"])
            self.assertEqual(list(sandbox_root.glob("bugfix-sandbox-*")), [])
            with mock.patch.object(nodes, "run_cmd", side_effect=RuntimeError("boom")):
                with self.assertRaises(RuntimeError):
                    self.verify_state()
            self.assertEqual(list(sandbox_root.glob("bugfix-sandbox-*")), [])

    def test_repo_sandbox_ignores_git_and_bugfix_state(self):
        (self.repo / ".git").mkdir()
        (self.repo / ".git" / "config").write_text("x", encoding="utf-8")
        (self.repo / ".bugfix-loop").mkdir()
        (self.repo / ".bugfix-loop" / "state.json").write_text("{}", encoding="utf-8")
        with repo_sandbox(self.repo) as sandbox:
            self.assertFalse((sandbox / ".git").exists())
            self.assertFalse((sandbox / ".bugfix-loop").exists())
            self.assertTrue((sandbox / "src" / "compute.py").is_file())


# --------------------------------------------------------------------------- #
# C. apply / revert
# --------------------------------------------------------------------------- #


class ApplyTestBase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.repo = self.root / "repo"
        self.repo.mkdir()

    def tearDown(self):
        self._tmp.cleanup()

    # -- fixtures ------------------------------------------------------

    def write(self, rel: str, content: str, mode: int | None = None) -> Path:
        path = self.repo / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        if mode is not None:
            os.chmod(path, mode)
        return path

    def make_thread(self, thread_id: str = "t1", **overrides) -> str:
        state = {
            "task_id": "task",
            "repo": str(self.repo),
            "bug": "bug",
            "patch": "",
            "patch_files": [],
            "status": "done",
            "approved": True,
            "allow_write": True,
            "applied": False,
            "attempts": 0,
            "log": [],
            "artifacts": [],
        }
        state.update(overrides)
        runner_mod.save_state(self.home, thread_id, state)
        return thread_id

    def state(self, thread_id: str = "t1") -> dict:
        return runner_mod.load_state(self.home, thread_id)

    def git_commit_all(self) -> None:
        subprocess.run(["git", "init", "-q"], cwd=self.repo, check=True)
        subprocess.run(["git", "add", "."], cwd=self.repo, check=True)
        subprocess.run(
            ["git", "-c", "user.email=t@example.com", "-c", "user.name=t", "commit", "-qm", "init"],
            cwd=self.repo,
            check=True,
        )

    def git_patch(self, before: dict[str, str], after: dict[str, str]) -> str:
        """Real ``git diff`` output for the change, generated in a scratch repo."""
        gen = self.root / "gen"
        gen.mkdir()
        subprocess.run(["git", "init", "-q"], cwd=gen, check=True)
        for rel, content in before.items():
            path = gen / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        subprocess.run(["git", "add", "."], cwd=gen, check=True)
        subprocess.run(
            ["git", "-c", "user.email=t@example.com", "-c", "user.name=t", "commit", "-qm", "init"],
            cwd=gen,
            check=True,
        )
        for rel, content in after.items():
            path = gen / rel
            if content is None:
                path.unlink()
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            if rel not in before:
                subprocess.run(["git", "add", "-N", rel], cwd=gen, check=True)
        return subprocess.run(
            ["git", "diff"], cwd=gen, capture_output=True, text=True, check=True
        ).stdout

    def run_cli(self, *args: str) -> tuple[int, str, str]:
        stdout, stderr = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = cli.main(["--home", str(self.home), *args])
        return code, stdout.getvalue(), stderr.getvalue()

    # -- snapshots -----------------------------------------------------

    def snapshot(self, root=None) -> dict:
        root = Path(root or self.repo)
        result = {}
        for path in sorted(root.rglob("*")):
            rel = path.relative_to(root).as_posix()
            if path.is_symlink():
                result[rel] = ("link", os.readlink(path))
            elif path.is_file():
                result[rel] = (
                    "file",
                    hashlib.sha256(path.read_bytes()).hexdigest(),
                    stat.S_IMODE(path.stat().st_mode),
                )
            elif path.is_dir():
                result[rel] = ("dir",)
        return result

    def sha(self, rel: str) -> str:
        return hashlib.sha256((self.repo / rel).read_bytes()).hexdigest()

    def assert_mode(self, raw_mode: int, expected: int, label: str = "") -> None:
        """Compare modes; on Windows only the read-only bit is expressible."""
        actual = stat.S_IMODE(raw_mode)
        if os.name == "nt":
            self.assertEqual(
                bool(actual & stat.S_IWRITE),
                bool(expected & stat.S_IWRITE),
                label,
            )
        else:
            self.assertEqual(actual, expected, label)

    def mode(self, rel: str) -> int:
        return stat.S_IMODE((self.repo / rel).stat().st_mode)


class ApplyCommandTests(ApplyTestBase):
    def test_mode_matches_compares_readonly_bit_on_windows(self):
        """Windows stores no POSIX bits: only the read-only flag is asserted."""
        target = self.repo / "a.txt"
        self.write("a.txt", "one\n")
        cases = (
            (0o666, 0o644, True),
            (0o666, 0o755, True),
            (0o666, 0o444, False),
            (0o444, 0o444, True),
            (0o444, 0o644, False),
        )
        for actual, expected, matches in cases:
            with self.subTest(actual=oct(actual), expected=oct(expected)), \
                    mock.patch.object(runner_mod, "_file_mode", return_value=actual), \
                    mock.patch.object(runner_mod.os, "name", "nt"):
                self.assertEqual(runner_mod._mode_matches(target, expected), matches)

    @requires_patch
    def test_preview_then_write(self):
        self.write("a.txt", "one\n")
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"])

        code, out, err = self.run_cli("apply", thread)
        self.assertEqual(code, 0, err)
        preview = json.loads(out)
        self.assertEqual(
            set(preview), {"thread_id", "applied", "dry_run", "files", "output"}
        )
        self.assertTrue(preview["dry_run"])
        self.assertFalse(preview["applied"])
        self.assertEqual(preview["files"], ["a.txt"])
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "one\n")

        code, out, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 0, err)
        written = json.loads(out)
        self.assertEqual(
            set(written), {"thread_id", "applied", "dry_run", "files", "output"}
        )
        self.assertFalse(written["dry_run"])
        self.assertTrue(written["applied"])
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "two\n")
        self.assertTrue(runner_mod.repo_lock_path(self.home, self.repo).exists())
        self.assertTrue(self.state(thread)["applied"])

    def test_git_backend_runs_check_first(self):
        self.write("a.txt", "one\n")
        self.git_commit_all()
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"])
        calls = []
        real_run = runner_mod._run_patch_cmd

        def recording_run(cmd, repo, patch_text):
            calls.append(cmd)
            return real_run(cmd, repo, patch_text)

        with mock.patch.object(runner_mod, "_run_patch_cmd", side_effect=recording_run):
            code, out, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 0, err)
        self.assertIn("git apply --check", json.loads(out)["output"])
        self.assertIn("git apply --check", calls)
        self.assertIn("git apply", calls)
        self.assertLess(calls.index("git apply --check"), calls.index("git apply"))
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "two\n")

    # -- M1: space-containing standard Git paths ------------------------

    @requires_patch
    def test_space_path_modify_roundtrip(self):
        before = {"foo bar.txt": "one\n", "keep.txt": "keep\n"}
        patch = self.git_patch(before, {"foo bar.txt": "two\n"})
        self.assertEqual(patch_target_paths(patch), ["foo bar.txt"])
        for backend in ("plain", "git"):
            with self.subTest(backend=backend):
                case_root = self.root / f"space-modify-{backend}"
                self.repo = case_root / "repo"
                self.repo.mkdir(parents=True)
                self.home = case_root / "home"
                self.home.mkdir()
                for rel, content in before.items():
                    self.write(rel, content)
                if backend == "git":
                    self.git_commit_all()
                original_sha = self.sha("foo bar.txt")
                original_mode = self.mode("foo bar.txt")
                thread = self.make_thread(patch=patch, patch_files=["foo bar.txt"])
                code, out, err = self.run_cli("apply", thread, "--write")
                self.assertEqual(code, 0, err)
                payload = json.loads(out)
                self.assertEqual(payload["files"], ["foo bar.txt"])
                self.assertEqual(
                    (self.repo / "foo bar.txt").read_text(encoding="utf-8"), "two\n"
                )
                self.assertEqual(
                    (self.repo / "keep.txt").read_text(encoding="utf-8"), "keep\n"
                )
                manifest = json.loads(
                    (Path(self.state(thread)["backup_dir"]) / "manifest.json").read_text(
                        encoding="utf-8"
                    )
                )
                self.assertEqual(
                    [item["path"] for item in manifest["items"]], ["foo bar.txt"]
                )
                code, _, err = self.run_cli("apply", thread, "--revert")
                self.assertEqual(code, 0, err)
                self.assertEqual(self.sha("foo bar.txt"), original_sha)
                self.assertEqual(self.mode("foo bar.txt"), original_mode)
                self.assertEqual(
                    (self.repo / "foo bar.txt").read_text(encoding="utf-8"), "one\n"
                )

    def test_c_style_quoted_path_git_backend(self):
        # git apply understands C-style quoted names; the system patch on this
        # machine does not, so only the git backend is asserted end to end.
        patch = '--- "a/sp ace.txt"\n+++ "b/sp ace.txt"\n@@ -1 +1 @@\n-one\n+two\n'
        self.write("sp ace.txt", "one\n")
        self.git_commit_all()
        thread = self.make_thread(patch=patch, patch_files=["sp ace.txt"])
        code, out, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 0, err)
        self.assertEqual(json.loads(out)["files"], ["sp ace.txt"])
        self.assertEqual(
            (self.repo / "sp ace.txt").read_text(encoding="utf-8"), "two\n"
        )

    @requires_patch
    def test_space_path_create_roundtrip(self):
        patch = self.git_patch({"seed.txt": "seed\n"}, {"new file.txt": "hello\n"})
        self.assertEqual(patch_target_paths(patch), ["new file.txt"])
        thread = self.make_thread(patch=patch, patch_files=["new file.txt"])
        code, out, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 0, err)
        self.assertEqual(json.loads(out)["files"], ["new file.txt"])
        self.assertTrue((self.repo / "new file.txt").is_file())
        manifest = json.loads(
            (Path(self.state(thread)["backup_dir"]) / "manifest.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertFalse(manifest["items"][0]["existed_before"])
        code, _, err = self.run_cli("apply", thread, "--revert")
        self.assertEqual(code, 0, err)
        self.assertFalse((self.repo / "new file.txt").exists())

    @requires_patch
    def test_backend_target_guard_rejects_parser_drift(self):
        self.write("a.txt", "one\n")
        self.write("b.txt", "one\n")
        patch = "--- a/b.txt\n+++ b/b.txt\n@@ -1 +1 @@\n-one\n+two\n"
        thread = self.make_thread(patch=patch, patch_files=["b.txt"])
        with mock.patch.object(
            runner_mod,
            "_validate_patch_for_apply",
            side_effect=lambda parsed_patch, declared: {"a.txt": ("modify", None)},
        ):
            code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 1)
        self.assertIn("target mismatch", err)
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "one\n")
        self.assertEqual((self.repo / "b.txt").read_text(encoding="utf-8"), "one\n")

    def test_ambiguous_git_paths_fail_before_backup(self):
        self.write("a.txt", "one\n")
        patch = "diff --git a/old.txt b/new.txt\nold mode 100644\nnew mode 100755\n"
        thread = self.make_thread(patch=patch, patch_files=[])
        before = self.snapshot()
        code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 1)
        self.assertIn("ambiguous", err)
        self.assertEqual(self.snapshot(), before)
        self.assertFalse((runner_mod.thread_dir(self.home, thread) / "backup").exists())

    # -- M2: backup integrity ------------------------------------------

    @requires_patch
    def test_corrupted_backup_aborts_before_repo_write(self):
        self.write("a.txt", "one\n")
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"])
        real_copy = runner_mod.shutil.copy2
        corrupted = []

        def corrupting_copy(src, dst, *args, **kwargs):
            result = real_copy(src, dst, *args, **kwargs)
            if "files" in Path(dst).parts:
                Path(dst).write_text("CORRUPT", encoding="utf-8")
                corrupted.append(str(dst))
            return result

        before = self.snapshot()
        with mock.patch.object(runner_mod.shutil, "copy2", side_effect=corrupting_copy):
            code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 1)
        self.assertTrue(corrupted)
        self.assertIn("backup corrupted", err)
        self.assertIn(corrupted[0], err)
        self.assertEqual(self.snapshot(), before)
        state = self.state(thread)
        self.assertFalse(state.get("applied"))
        self.assertNotIn("backup_dir", state)

    @requires_patch
    def test_corrupted_backup_blocks_rollback_restore(self):
        self.write("a.txt", "one\n")
        self.write("b.txt", "one\n")
        patch = (
            "--- a/a.txt\n+++ b/a.txt\n@@ -1 +1 @@\n-one\n+two\n"
            "--- a/b.txt\n+++ b/b.txt\n@@ -1 +1 @@\n-one\n+two\n"
        )
        thread = self.make_thread(patch=patch, patch_files=["a.txt", "b.txt"])
        real_run = runner_mod._run_patch_cmd
        corrupted = []

        def failing_after_apply(cmd, repo, patch_text):
            code, output = real_run(cmd, repo, patch_text)
            if not cmd.startswith("patch --dry-run") and not cmd.startswith(
                "git apply --check"
            ):
                manifest_path = next(
                    (runner_mod.thread_dir(self.home, thread) / "backup").glob(
                        "*/manifest.json"
                    )
                )
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
                item = next(i for i in manifest["items"] if i["path"] == "b.txt")
                bad = manifest_path.parent / item["backup"]
                bad.write_text("CORRUPT", encoding="utf-8")
                corrupted.append(str(bad))
                return 1, output + "\nsimulated post-write failure"
            return code, output

        with mock.patch.object(runner_mod, "_run_patch_cmd", side_effect=failing_after_apply):
            code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 1)
        self.assertIn("rollback was incomplete", err)
        self.assertIn(corrupted[0], err)
        # All-or-nothing: the corrupt batch aborts before any restore, so
        # BOTH files keep the patched bytes and no target is half-restored.
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "two\n")
        self.assertEqual((self.repo / "b.txt").read_text(encoding="utf-8"), "two\n")
        self.assertFalse(self.state(thread).get("applied"))

    @requires_patch
    def test_corrupted_backup_blocks_revert(self):
        self.write("a.txt", "one\n")
        self.write("b.txt", "one\n")
        patch = (
            "--- a/a.txt\n+++ b/a.txt\n@@ -1 +1 @@\n-one\n+two\n"
            "--- a/b.txt\n+++ b/b.txt\n@@ -1 +1 @@\n-one\n+two\n"
        )
        thread = self.make_thread(patch=patch, patch_files=["a.txt", "b.txt"])
        code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 0, err)
        backup_dir = Path(self.state(thread)["backup_dir"])
        manifest = json.loads(
            (backup_dir / "manifest.json").read_text(encoding="utf-8")
        )
        item = next(i for i in manifest["items"] if i["path"] == "a.txt")
        bad = backup_dir / item["backup"]
        bad.write_text("CORRUPT", encoding="utf-8")
        before = self.snapshot()
        code, _, err = self.run_cli("apply", thread, "--revert")
        self.assertEqual(code, 1)
        self.assertIn("backup corrupted", err)
        # The revert path resolves the backup dir before reporting: compare
        # canonical paths (Windows may spell the temp dir as an 8.3 short name).
        self.assertIn(str(bad.resolve()), err)
        # The batch pre-check aborts before writing: both files unchanged.
        self.assertEqual(self.snapshot(), before)
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "two\n")
        self.assertEqual((self.repo / "b.txt").read_text(encoding="utf-8"), "two\n")
        self.assertTrue(self.state(thread)["applied"])

    # -- R1: unique restore temp files ---------------------------------

    _USER_FILES = {
        ".a.txt.bugfix-restore.tmp": ("USER DATA", 0o640),
        ".a.txt.bugfix-restore-old.tmp": ("USER TWO", 0o600),
        ".a.txt.bugfix-restore-123.tmp": ("USER THREE", 0o644),
    }

    def place_user_restore_files(self) -> dict:
        for rel, (content, mode) in self._USER_FILES.items():
            path = self.repo / rel
            path.write_text(content, encoding="utf-8")
            os.chmod(path, mode)
        return dict(self._USER_FILES)

    def assert_user_restore_files_intact(self, placed: dict, expected_files: set) -> None:
        for rel, (content, mode) in placed.items():
            path = self.repo / rel
            self.assertTrue(path.is_file(), rel)
            self.assertEqual(path.read_text(encoding="utf-8"), content, rel)
            self.assert_mode(path.stat().st_mode, mode, rel)
        current = {
            p.relative_to(self.repo).as_posix()
            for p in self.repo.rglob("*")
            if p.is_file()
        }
        self.assertEqual(current, expected_files, "restore temp file leaked or user file lost")

    @requires_patch
    def test_restore_temp_file_unique_on_revert(self):
        self.write("a.txt", "one\n")
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"])
        code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 0, err)
        placed = self.place_user_restore_files()
        expected = {
            p.relative_to(self.repo).as_posix()
            for p in self.repo.rglob("*")
            if p.is_file()
        }
        code, out, err = self.run_cli("apply", thread, "--revert")
        self.assertEqual(code, 0, err)
        payload = json.loads(out)
        self.assertEqual(
            set(payload), {"thread_id", "applied", "dry_run", "files", "output"}
        )
        self.assertFalse(payload["applied"])
        self.assertFalse(payload["dry_run"])
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "one\n")
        self.assert_user_restore_files_intact(placed, expected)

    @requires_patch
    def test_restore_temp_file_unique_on_rollback(self):
        self.write("a.txt", "one\n")
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"])
        placed = self.place_user_restore_files()
        expected = {
            p.relative_to(self.repo).as_posix()
            for p in self.repo.rglob("*")
            if p.is_file()
        }
        real_run = runner_mod._run_patch_cmd

        def failing_after_apply(cmd, repo, patch_text):
            code, output = real_run(cmd, repo, patch_text)
            if not cmd.startswith("patch --dry-run") and not cmd.startswith(
                "git apply --check"
            ):
                return 1, output + "\nsimulated post-write failure"
            return code, output

        with mock.patch.object(runner_mod, "_run_patch_cmd", side_effect=failing_after_apply):
            code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 1)
        self.assertIn("simulated post-write failure", err)
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "one\n")
        self.assert_user_restore_files_intact(placed, expected)
        self.assertFalse(self.state(thread).get("applied"))

    @requires_patch
    def test_restore_temp_file_unique_on_restore_error(self):
        self.write("a.txt", "one\n")
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"])
        code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 0, err)
        placed = self.place_user_restore_files()
        expected = {
            p.relative_to(self.repo).as_posix()
            for p in self.repo.rglob("*")
            if p.is_file()
        }
        with mock.patch.object(
            runner_mod.os, "replace", side_effect=OSError("simulated replace failure")
        ):
            code, _, err = self.run_cli("apply", thread, "--revert")
        self.assertEqual(code, 1)
        self.assertIn("revert failed", err)
        # The failed restore never replaced the target...
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "two\n")
        # ...and its unique temp file was cleaned up without touching user files.
        self.assert_user_restore_files_intact(placed, expected)
        self.assertTrue(self.state(thread)["applied"])

    # -- N5: backup_dir containment ------------------------------------

    @requires_patch
    def test_revert_rejects_backup_dir_outside_thread_root(self):
        self.write("a.txt", "one\n")
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"])
        code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 0, err)
        state = self.state(thread)
        evil = self.root / "evil-backup"
        shutil.copytree(Path(state["backup_dir"]), evil)
        state["backup_dir"] = str(evil)
        runner_mod.save_state(self.home, thread, state)
        code, _, err = self.run_cli("apply", thread, "--revert")
        self.assertEqual(code, 1)
        self.assertIn("escapes", err)

    def test_forged_patch_files_rejected(self):
        self.write("a.txt", "one\n")
        self.write("b.txt", "one\n")
        patch = (
            "--- a/a.txt\n+++ b/a.txt\n@@ -1 +1 @@\n-one\n+two\n"
            "--- a/b.txt\n+++ b/b.txt\n@@ -1 +1 @@\n-one\n+two\n"
        )
        thread = self.make_thread(patch=patch, patch_files=["a.txt"])
        code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 1)
        self.assertIn("a.txt", err)
        self.assertIn("b.txt", err)
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "one\n")
        self.assertEqual((self.repo / "b.txt").read_text(encoding="utf-8"), "one\n")
        self.assertFalse(self.state(thread)["applied"])

    def test_patch_body_escape_rejected(self):
        self.write("a.txt", "one\n")
        patch = "--- a/a.txt\n+++ b/../outside.txt\n@@ -1 +1 @@\n-one\n+two\n"
        thread = self.make_thread(patch=patch, patch_files=["a.txt"])
        code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 1)
        self.assertFalse((self.root / "outside.txt").exists())
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "one\n")

    @requires_patch
    def test_create_then_revert_removes_file_and_dirs(self):
        patch = CREATE_644.replace("b/new.txt", "b/made/deep/new.txt")
        thread = self.make_thread(patch=patch, patch_files=["made/deep/new.txt"])
        code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 0, err)
        self.assertTrue((self.repo / "made/deep/new.txt").is_file())
        manifest = json.loads(
            (Path(self.state(thread)["backup_dir"]) / "manifest.json").read_text(encoding="utf-8")
        )
        self.assertFalse(manifest["items"][0]["existed_before"])
        self.assertEqual(
            manifest["items"][0]["created_dirs"], ["made", "made/deep"]
        )

        code, out, err = self.run_cli("apply", thread, "--revert")
        self.assertEqual(code, 0, err)
        self.assertFalse((self.repo / "made/deep/new.txt").exists())
        self.assertFalse((self.repo / "made").exists())
        self.assertFalse(self.state(thread)["applied"])

    @requires_patch
    def test_apply_then_revert_restores_sha_and_mode(self):
        self.write("a.txt", "one\n", mode=0o750)
        original_sha, original_mode = self.sha("a.txt"), self.mode("a.txt")
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"])
        code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 0, err)
        self.assertNotEqual(self.sha("a.txt"), original_sha)
        code, out, err = self.run_cli("apply", thread, "--revert")
        self.assertEqual(code, 0, err)
        self.assertEqual(
            set(json.loads(out)), {"thread_id", "applied", "dry_run", "files", "output"}
        )
        self.assertEqual(self.sha("a.txt"), original_sha)
        self.assertEqual(self.mode("a.txt"), original_mode)

    @requires_patch
    def test_create_mode_ignores_umask(self):
        for backend in ("plain", "git"):
            with self.subTest(backend=backend):
                case_root = self.root / f"case-{backend}"
                self.repo = case_root / "repo"
                self.repo.mkdir(parents=True)
                self.home = case_root / "home"
                self.home.mkdir()
                self.write("seed.txt", "seed\n")
                if backend == "git":
                    subprocess.run(["git", "init", "-q"], cwd=self.repo, check=True)
                    subprocess.run(["git", "add", "."], cwd=self.repo, check=True)
                    subprocess.run(
                        ["git", "-c", "user.email=t@example.com", "-c", "user.name=t",
                         "commit", "-qm", "init"],
                        cwd=self.repo,
                        check=True,
                    )
                patch = CREATE_644 + CREATE_755
                thread = self.make_thread(
                    patch=patch, patch_files=["new.txt", "bin/tool.sh"]
                )
                old_umask = os.umask(0o077)
                try:
                    code, _, err = self.run_cli("apply", thread, "--write")
                finally:
                    os.umask(old_umask)
                self.assertEqual(code, 0, err)
                self.assert_mode(self.mode("new.txt"), 0o644, "new.txt")
                self.assert_mode(self.mode("bin/tool.sh"), 0o755, "bin/tool.sh")
                code, _, err = self.run_cli("apply", thread, "--revert")
                self.assertEqual(code, 0, err)
                self.assertFalse((self.repo / "new.txt").exists())
                self.assertFalse((self.repo / "bin/tool.sh").exists())

    @requires_patch
    def test_partial_failure_rolls_back(self):
        self.write("a.txt", "one\n", mode=0o750)
        original_sha, original_mode = self.sha("a.txt"), self.mode("a.txt")
        patch = CREATE_644 + MODIFY_A
        thread = self.make_thread(patch=patch, patch_files=["new.txt", "a.txt"])
        real_run = runner_mod._run_patch_cmd

        def failing_real_apply(cmd, repo, patch_text):
            code, output = real_run(cmd, repo, patch_text)
            if not cmd.startswith("patch --dry-run") and not cmd.startswith("git apply --check"):
                # The files are already written at this point: simulate a
                # failure after the second write so the rollback must undo both.
                return 1, output + "\nsimulated post-write failure"
            return code, output

        with mock.patch.object(runner_mod, "_run_patch_cmd", side_effect=failing_real_apply):
            code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 1, err)
        self.assertFalse((self.repo / "new.txt").exists())
        self.assertEqual(self.sha("a.txt"), original_sha)
        self.assertEqual(self.mode("a.txt"), original_mode)
        state = self.state(thread)
        self.assertFalse(state.get("applied"))
        self.assertNotIn("backup_dir", state)
        # A failed apply keeps its manifest/backup for audit (design: 冲突即失败并保留备份).
        backups = list((runner_mod.thread_dir(self.home, thread) / "backup").glob("*/manifest.json"))
        self.assertEqual(len(backups), 1)

    @requires_patch
    def test_duplicate_apply_fails_without_state_change(self):
        self.write("a.txt", "one\n")
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"])
        code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 0, err)
        state_file = runner_mod.state_path(self.home, thread)
        before = state_file.read_bytes()
        code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 1)
        self.assertEqual(state_file.read_bytes(), before)
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "two\n")

    @requires_patch
    def test_write_requires_allow_write(self):
        self.write("a.txt", "one\n")
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"], allow_write=False)
        code, out, _ = self.run_cli("apply", thread)
        self.assertEqual(code, 0)
        self.assertTrue(json.loads(out)["dry_run"])
        code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 1)
        self.assertIn("allow_write", err)
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "one\n")

    def test_apply_fails_closed_without_patch(self):
        self.write("a.txt", "one\n")
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"])
        empty_bin = self.root / "empty-bin"
        empty_bin.mkdir()
        # PATH masking (not a mock): `patch` really is unresolvable here.
        with mock.patch.dict(os.environ, {"PATH": str(empty_bin)}):
            code, _, err = self.run_cli("apply", thread)
        self.assertEqual(code, 1)
        self.assertIn("patch", err)
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "one\n")
        self.assertFalse(self.state(thread).get("applied"))

    def test_apply_git_backend_does_not_require_patch(self):
        self.write("a.txt", "one\n")
        self.git_commit_all()
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"])
        with mock.patch.object(
            runner_mod, "patch_unavailable_reason", return_value="no patch (test)"
        ):
            code, out, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 0, err)
        self.assertTrue(json.loads(out)["applied"])
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), "two\n")

    def test_requires_done_status(self):
        self.write("a.txt", "one\n")
        thread = self.make_thread(
            patch=MODIFY_A, patch_files=["a.txt"], status="awaiting_approval", approved=False
        )
        code, _, err = self.run_cli("apply", thread)
        self.assertEqual(code, 1)
        self.assertIn("awaiting_approval", err)

    def test_requires_approval(self):
        self.write("a.txt", "one\n")
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"], approved=False)
        code, _, err = self.run_cli("apply", thread)
        self.assertEqual(code, 1)
        self.assertIn("approved", err)

    def test_apply_times_out_when_thread_locked(self):
        import multiprocessing

        self.write("a.txt", "one\n")
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"])
        runner_mod.thread_dir(self.home, thread).mkdir(parents=True, exist_ok=True)
        marker = self.root / "marker"
        ctx = multiprocessing.get_context("spawn")
        proc = ctx.Process(
            target=_hold_lock_worker,
            args=(str(self.home), thread, str(marker), 30),
        )
        proc.start()
        try:
            _wait_for(marker)
            with mock.patch.dict(os.environ, {"BUGFIX_THREAD_LOCK_TIMEOUT": "0.2"}):
                code, _, err = self.run_cli("apply", thread)
        finally:
            proc.kill()
            proc.join(5)
        self.assertEqual(code, 1)
        self.assertIn("timed out", err)

    @requires_patch
    def test_concurrent_applies_are_serialized(self):
        self.write("a.txt", "one\n")
        # Text-mode writes may store different bytes than the source literal
        # (Windows turns "\n" into "\r\n"): hash what is actually on disk.
        original_sha = hashlib.sha256((self.repo / "a.txt").read_bytes()).hexdigest()
        patch_b = MODIFY_A.replace("+two", "+three")
        thread_a = self.make_thread("ta", patch=MODIFY_A, patch_files=["a.txt"])
        thread_b = self.make_thread("tb", patch=patch_b, patch_files=["a.txt"])
        results = {}
        entered = []
        ready = {name: threading.Event() for name in ("a", "b")}
        real_apply_locked = runner_mod._apply_locked

        def recording_apply_locked(*args, **kwargs):
            entered.append(threading.current_thread().name)
            return real_apply_locked(*args, **kwargs)

        def worker(name, thread_id):
            ready[name].set()
            try:
                results[name] = runner_mod.apply(thread_id, home=self.home, dry_run=False)
            except Exception as exc:  # noqa: BLE001 - recorded for the assertions
                results[name] = exc

        lock_path = runner_mod.repo_lock_path(self.home, self.repo)
        with mock.patch.object(
            runner_mod, "_apply_locked", side_effect=recording_apply_locked
        ):
            with runner_mod.file_lock(lock_path, timeout=5):
                workers = [
                    threading.Thread(target=worker, args=(name, thread_id), daemon=True)
                    for name, thread_id in (("a", thread_a), ("b", thread_b))
                ]
                for item in workers:
                    item.start()
                for event in ready.values():
                    self.assertTrue(event.wait(30), "worker did not start")
                # Both threads are past the starting point: any entry into the
                # critical section now means the repo lock does not exclude them.
                time.sleep(0.5)
                self.assertEqual(entered, [], results)
            for item in workers:
                item.join(30)
                self.assertFalse(item.is_alive(), "worker did not finish")
        successes = [name for name, value in results.items() if isinstance(value, dict)]
        failures = [name for name, value in results.items() if isinstance(value, Exception)]
        self.assertEqual((len(successes), len(failures)), (1, 1), results)
        winner = successes[0]
        expected = "two\n" if winner == "a" else "three\n"
        self.assertEqual((self.repo / "a.txt").read_text(encoding="utf-8"), expected)
        winner_thread = thread_a if winner == "a" else thread_b
        state = self.state(winner_thread)
        self.assertTrue(state["applied"])
        manifest = json.loads(
            (Path(state["backup_dir"]) / "manifest.json").read_text(encoding="utf-8")
        )
        self.assertEqual([item["path"] for item in manifest["items"]], ["a.txt"])
        # The manifest snapshots the file as it was before any write.
        self.assertEqual(manifest["items"][0]["sha256"], original_sha)

    def test_reject_delete_patch(self):
        self.write("a.txt", "one\n")
        patch = "deleted file mode 100644\n--- a/a.txt\n+++ /dev/null\n@@ -1 +0,0 @@\n-one\n"
        thread = self.make_thread(patch=patch, patch_files=["a.txt"])
        before = self.snapshot()
        code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 1)
        self.assertIn("delete", err)
        self.assertEqual(self.snapshot(), before)
        self.assertFalse((runner_mod.thread_dir(self.home, thread) / "backup").exists())

    def test_reject_rename_patch(self):
        self.write("a.txt", "one\n")
        patch = (
            "diff --git a/a.txt b/b.txt\nsimilarity index 100%\n"
            "rename from a.txt\nrename to b.txt\n"
        )
        thread = self.make_thread(patch=patch, patch_files=[])
        before = self.snapshot()
        code, _, err = self.run_cli("apply", thread, "--write")
        self.assertEqual(code, 1)
        self.assertIn("rename", err)
        self.assertEqual(self.snapshot(), before)
        self.assertFalse((runner_mod.thread_dir(self.home, thread) / "backup").exists())

    def test_reject_symlink_and_binary_patches(self):
        self.write("a.txt", "one\n")
        cases = {
            "symlink": (
                "new file mode 120000\n--- /dev/null\n+++ b/link\n@@ -0,0 +1 @@\n+a.txt\n",
                ["link"],
            ),
            "binary": (
                "diff --git a/x.bin b/x.bin\nnew file mode 100644\n"
                "index 0000000..e69de29\nGIT binary patch\nliteral 0\nHcmV?d00001\n",
                ["x.bin"],
            ),
        }
        for index, (category, (patch, files)) in enumerate(cases.items()):
            with self.subTest(category=category):
                thread = self.make_thread(f"t-{index}", patch=patch, patch_files=files)
                code, _, err = self.run_cli("apply", thread, "--write")
                self.assertEqual(code, 1)
                self.assertIn(category, err)

    def test_reject_target_or_parent_symlink_inside_repo(self):
        self.write("real.txt", "one\n")
        _symlink_or_skip(self, self.repo / "real.txt", self.repo / "link")
        cases = {
            "target": ("link", "--- a/link\n+++ b/link\n@@ -1 +1 @@\n-one\n+two\n"),
            "parent": ("link/x", "--- a/link/x\n+++ b/link/x\n@@ -1 +1 @@\n-one\n+two\n"),
        }
        for index, (name, (rel, patch)) in enumerate(cases.items()):
            with self.subTest(case=name):
                thread = self.make_thread(f"t-{index}", patch=patch, patch_files=[rel])
                code, _, err = self.run_cli("apply", thread, "--write")
                self.assertEqual(code, 1)
                self.assertIn("symlink", err)
                self.assertTrue((self.repo / "link").is_symlink())
                self.assertEqual((self.repo / "real.txt").read_text(encoding="utf-8"), "one\n")

    def test_missing_backup_manifest_for_revert(self):
        self.write("a.txt", "one\n")
        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"])
        code, _, err = self.run_cli("apply", thread, "--revert")
        self.assertEqual(code, 1)
        self.assertIn("backup", err)


if __name__ == "__main__":
    unittest.main()
