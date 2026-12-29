"""#32: read-only batch matrix and uloop-probe adapter."""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import batch as batch_mod  # noqa: E402
from bugfix_loop import cli  # noqa: E402
from bugfix_loop import uloop_probe  # noqa: E402
from bugfix_loop.runner import load_task  # noqa: E402


class BatchMatrixTests(unittest.TestCase):
    def test_validates_entries(self):
        for bad in (
            {},
            {"batch_id": "b", "entries": []},
            {"batch_id": "b", "entries": [{"id": "../evil", "cmd": "x"}]},
            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x"}, {"id": "a", "cmd": "y"}]},
            {"batch_id": "b", "entries": [{"id": "a", "cmd": ""}]},
            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "timeout": 0}]},
            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "skip_if": "yes"}]},
        ):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    batch_mod.BatchMatrix.from_dict(bad)

    def test_run_batch_results_and_evidence(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            out = Path(out_tmp) / "out"
            matrix = batch_mod.BatchMatrix.from_dict(
                {
                    "batch_id": "demo",
                    "repo": tmp,
                    "entries": [
                        {"id": "ok", "cmd": "echo hi"},
                        {"id": "bad", "cmd": "exit 3"},
                        {"id": "skip", "cmd": "echo never", "skip_if": True},
                    ],
                }
            )
            result = batch_mod.run_batch(matrix, out_dir=out)
            self.assertEqual(result["counts"], {"PASS": 1, "FAIL": 1, "SKIP": 1})
            self.assertEqual(result["exit_code"], 1)
            self.assertTrue((out / "matrix.json").is_file())
            self.assertTrue((out / "summary.md").is_file())
            by_id = {row["id"]: row for row in result["results"]}
            self.assertEqual(by_id["ok"]["status"], "PASS")
            self.assertEqual(by_id["bad"]["exit"], 3)
            self.assertEqual(by_id["skip"]["output"], "skipped by explicit skip_if")
            for row in result["results"]:
                self.assertTrue(Path(row["artifact"]).is_file())

    def test_all_green_exit_code_is_zero(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            matrix = batch_mod.BatchMatrix.from_dict(
                {"batch_id": "green", "repo": tmp, "entries": [{"id": "ok", "cmd": "echo ok"}]}
            )
            result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
            self.assertEqual(result["exit_code"], 0)

    def test_batch_never_writes_inside_the_target_repo(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            root = Path(tmp)
            (root / "sentinel.txt").write_text("unchanged", encoding="utf-8")
            before = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
            matrix = batch_mod.BatchMatrix.from_dict(
                {
                    "batch_id": "readonly",
                    "repo": str(root),
                    "entries": [
                        {"id": "writer", "cmd": "echo polluted > polluted.txt"},
                        {"id": "clear", "cmd": "del sentinel.txt"},
                        {
                            "id": "abs-writer",
                            "cmd": f'echo polluted > "{root.resolve() / "polluted.txt"}"',
                        },
                    ],
                }
            )
            result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
            self.assertEqual(result["counts"]["PASS"], 2)
            self.assertEqual(result["counts"]["FAIL"], 1)
            by_id = {row["id"]: row for row in result["results"]}
            self.assertIn("read-only", by_id["abs-writer"]["output"])
            after = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
            self.assertEqual(after, before)
            with self.assertRaises(ValueError):
                batch_mod.run_batch(matrix, out_dir=root / "reports")

    def test_batch_id_rejects_path_separators(self):
        for bad in ("../evil", "a/b", "a\\b", ".."):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    batch_mod.BatchMatrix.from_dict(
                        {"batch_id": bad, "repo": ".", "entries": [{"id": "a", "cmd": "echo x"}]}
                    )

    def test_export_task_from_failed_entry(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            out = Path(out_tmp) / "out"
            matrix = batch_mod.BatchMatrix.from_dict(
                {
                    "batch_id": "b",
                    "repo": tmp,
                    "entries": [
                        {"id": "bad", "cmd": "exit 2", "bug": "custom bug", "logs": "custom log"},
                        {"id": "skip", "cmd": "echo no", "skip_if": True},
                    ],
                }
            )
            result = batch_mod.run_batch(matrix, out_dir=out)
            task_path = Path(tmp) / "exported.json"
            task = batch_mod.export_task(result, "bad", out_path=task_path)
            self.assertEqual(task["test_cmd"], "exit 2")
            self.assertEqual(task["bug"], "custom bug")
            self.assertEqual(task["logs"], "custom log")
            loaded = load_task(task_path)
            self.assertEqual(loaded["test_cmd"], "exit 2")
            with self.assertRaises(ValueError):
                batch_mod.export_task(result, "skip", out_path=task_path)

    def test_export_task_from_live_editor_adapter_is_safe(self):
        result = {
            "batch_id": "unity",
            "repo": "E:/proj",
            "results": [
                {
                    "id": "p1",
                    "status": "FAIL",
                    "adapter": "uloop-probe",
                    "cmd": "FooProbe.Run()",
                    "output": "[FooProbe] FAIL",
                }
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "task.json"
            task = batch_mod.export_task(result, "p1", out_path=path)
        self.assertNotIn("adapter", task)  # uloop-probe must not enter verify's sandbox
        self.assertIn("uloop-probe", task["bug"])


class FakeUloopClient:
    def __init__(self, *, project_path, timeout):
        self.project_path = project_path
        self.calls = []
        self.ready = True
        self.reports = []

    def status(self):
        self.calls.append("status")
        return {"Ready": self.ready}

    def run(self, *args):
        self.calls.append(" ".join(args))
        if "version" in args:
            return {"Version": "3.23.0"}
        if "focus-window" in args:
            return {"Success": True}
        if "compile" in args:
            return {"Success": True}
        if "control-play-mode" in args:
            return {"Success": True}
        if "execute-dynamic-code" in args:
            code = args[-1]
            if code == "ReadReport()" and self.reports:
                return {"Result": self.reports.pop(0)}
            return {"Result": "[FooProbe] PASS"}
        raise AssertionError(f"unexpected uloop call: {args}")


class UloopProbeTests(unittest.TestCase):
    def test_parse_probe_result(self):
        text = "[A] PASS\n[B] FAIL\nFAIL: bad\nPASS\n"
        self.assertEqual(uloop_probe.parse_probe_result(text), (2, 2, 4))
        self.assertEqual(uloop_probe.parse_probe_result("no verdicts"), (0, 0, 0))

    def test_sync_probe_lifecycle(self):
        clients = []

        def factory(*, project_path, timeout):
            client = FakeUloopClient(project_path=project_path, timeout=timeout)
            clients.append(client)
            return client

        code, output = uloop_probe.uloop_probe_adapter(
            "FooProbe.Run()", cwd="E:/proj", client_factory=factory, max_output=None
        )
        self.assertEqual(code, 0)
        self.assertIn("[FooProbe] PASS", output)
        calls = clients[0].calls
        self.assertIn("compile --force-recompile", calls)
        self.assertIn("control-play-mode --action Play", calls)
        self.assertIn("execute-dynamic-code FooProbe.Run()", calls)
        self.assertIn("control-play-mode --action Stop", calls)

    def test_async_probe_reads_report_and_counts_failures(self):
        client = FakeUloopClient(project_path="E:/proj", timeout=10)
        client.reports = ["[FooProbe] FAIL", "[FooProbe] PASS"]
        code, output = uloop_probe.uloop_probe_adapter(
            "FooProbe.Start()",
            cwd="E:/proj",
            client_factory=lambda **kw: client,
            poll_interval=0,
            max_output=None,
        )
        self.assertEqual(code, 1)
        self.assertIn("FAIL", output)
        self.assertTrue(any("ReadReport()" in call for call in client.calls))

    def test_unready_editor_fails_loudly(self):
        client = FakeUloopClient(project_path=None, timeout=10)
        client.ready = False
        with self.assertRaises(Exception) as ctx:
            uloop_probe.uloop_probe_adapter(
                "FooProbe.Run()", cwd="", client_factory=lambda **kw: client
            )
        self.assertIn("not ready", str(ctx.exception))

    def test_preflight_failure_never_becomes_pass(self):
        from bugfix_loop.uloop import UloopError

        class BrokenVersion(FakeUloopClient):
            def run(self, *args):
                if "version" in args:
                    raise UloopError("version check failed")
                return super().run(*args)

        client = BrokenVersion(project_path=None, timeout=10)
        with self.assertRaisesRegex(UloopError, "version check failed"):
            uloop_probe.uloop_probe_adapter(
                "FooProbe.Run()", cwd="", client_factory=lambda **kw: client
            )

    def test_stop_is_called_when_play_fails(self):
        from bugfix_loop.uloop import UloopError

        class BrokenPlay(FakeUloopClient):
            def run(self, *args):
                if "control-play-mode --action Play" == " ".join(args):
                    self.calls.append(" ".join(args))
                    raise UloopError("play crashed")
                return super().run(*args)

        client = BrokenPlay(project_path=None, timeout=10)
        with self.assertRaisesRegex(UloopError, "play crashed"):
            uloop_probe.uloop_probe_adapter(
                "FooProbe.Run()", cwd="", client_factory=lambda **kw: client
            )
        self.assertIn("control-play-mode --action Stop", client.calls)

    def test_async_reports_do_not_stop_on_first_pass(self):
        class SequenceReports(FakeUloopClient):
            def __init__(self, **kw):
                super().__init__(**kw)
                self.queue = ["[FooProbe] PASS", "[FooProbe] FAIL"]

            def run(self, *args):
                if "execute-dynamic-code" in args and args[-1] == "ReadReport()":
                    self.calls.append("ReadReport()")
                    return {"Result": self.queue.pop(0) if self.queue else ""}
                return super().run(*args)

        client = SequenceReports(project_path=None, timeout=10)
        code, output = uloop_probe.uloop_probe_adapter(
            "FooProbe.Start()",
            cwd="",
            client_factory=lambda **kw: client,
            poll_interval=0,
            max_output=None,
        )
        self.assertEqual(code, 1)
        self.assertIn("FAIL", output)
        self.assertIn("PASS", output)

    def test_cli_batch_and_export(self):
        import contextlib
        import io

        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            root = Path(tmp)
            matrix = root / "matrix.json"
            matrix.write_text(
                json.dumps(
                    {
                        "batch_id": "cli-demo",
                        "repo": str(root),
                        "entries": [{"id": "bad", "cmd": "exit 1"}],
                    }
                ),
                encoding="utf-8",
            )
            out = Path(out_tmp) / "out"
            stdout = io.StringIO()
            with contextlib.redirect_stdout(stdout):
                code = cli.main(["--home", str(root), "batch", "--matrix", str(matrix), "--out", str(out)])
            self.assertEqual(code, 1)
            payload = json.loads(stdout.getvalue())
            self.assertEqual(payload["counts"]["FAIL"], 1)
            task_path = Path(out_tmp) / "task.json"
            with contextlib.redirect_stdout(io.StringIO()):
                code = cli.main(
                    ["batch-export", "--result", str(out / "matrix.json"), "--entry", "bad", "--out", str(task_path)]
                )
            self.assertEqual(code, 0)
            self.assertEqual(load_task(task_path)["test_cmd"], "exit 1")


if __name__ == "__main__":
    unittest.main()
