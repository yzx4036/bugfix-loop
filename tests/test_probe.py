"""Iteration #14: debug probe framework (dump schema, summaries, VS Code configs).

    PYTHONPATH=src python -m unittest tests.test_probe -v
"""

from __future__ import annotations

import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import dap, probe  # noqa: E402


class FakeAdapter(probe.DebugAdapter):
    name = "fake"

    def __init__(self, frames=(), scopes=(), variables=()):
        self.frames = list(frames)
        self.scopes = list(scopes)
        self.variables = list(variables)

    def get_stack(self):
        return self.frames

    def get_scopes(self, frame_id):
        return self.scopes

    def get_variables(self, variables_reference):
        return self.variables


class ProbeDumpTests(unittest.TestCase):
    def test_null_adapter_is_explicit(self):
        adapter = probe.get_debug_adapter()
        self.assertIsInstance(adapter, probe.NullDebugAdapter)
        with self.assertRaises(probe.DebugAdapterError):
            adapter.start(target="x")

    def test_registry(self):
        probe.register_debug_adapter("fake-test", FakeAdapter)
        try:
            self.assertIsInstance(probe.get_debug_adapter("fake-test"), FakeAdapter)
            self.assertIn("fake-test", probe.adapter_names())
        finally:
            probe._ADAPTERS.pop("fake-test", None)
        with self.assertRaises(ValueError):
            probe.get_debug_adapter("nope")

    def test_collect_dump_caps_and_marks_truncated(self):
        frames = [
            {"frame_id": i, "name": f"f{i}", "file": "a.py", "line": i}
            for i in range(probe.MAX_FRAMES + 5)
        ]
        scopes = [{"name": "locals", "variables_reference": 1}]
        variables = [
            {"name": f"v{i}", "type": "int", "value": str(i)}
            for i in range(probe.MAX_VARIABLES_PER_SCOPE + 5)
        ]
        dump = probe.collect_dump(
            FakeAdapter(frames, scopes, variables),
            target="game",
            breakpoint={"file": "a.py", "line": 3},
            stopped_reason="exception",
        )
        self.assertEqual(len(dump["stack"]), probe.MAX_FRAMES)
        self.assertEqual(
            len(dump["scopes"][0]["variables"]), probe.MAX_VARIABLES_PER_SCOPE
        )
        self.assertTrue(dump["truncated"])
        probe.validate_dump(dump)

    def test_collect_dump_caps_scopes(self):
        scopes = [
            {"name": f"s{i}", "variables_reference": i}
            for i in range(probe.MAX_SCOPES + 5)
        ]
        dump = probe.collect_dump(
            FakeAdapter([{"frame_id": 1, "name": "f", "file": "a.py", "line": 1}], scopes, []),
            target="game",
            breakpoint={},
        )
        self.assertEqual(len(dump["scopes"]), probe.MAX_SCOPES)
        self.assertTrue(dump["truncated"])

    def test_validate_dump_rejects_bad_shape(self):
        good = probe.make_dump(
            adapter="fake", target="t", breakpoint={}, stack=[], scopes=[]
        )
        probe.validate_dump(good)
        mutators = {
            "missing field": lambda d: d.pop("stack"),
            "newer version": lambda d: d.update(schema_version=99),
            "wrong type": lambda d: d.update(adapter=1),
            "bool as int": lambda d: d.update(schema_version=True),
            "int as bool": lambda d: d.update(truncated=1),
            "bad frame": lambda d: d.update(stack=[{"name": "no-id"}]),
            "bad scope": lambda d: d.update(scopes=[{"name": "x"}]),
        }
        for label, mutate in mutators.items():
            with self.subTest(label):
                bad = json.loads(json.dumps(good))
                mutate(bad)
                with self.assertRaises(ValueError):
                    probe.validate_dump(bad)

    def test_field_limits_are_enforced_on_write_and_read(self):
        dump = probe.make_dump(
            adapter="a" * 500,
            target="t",
            breakpoint={"condition": "c" * 5000},
            stack=[],
            scopes=[],
        )
        self.assertEqual(len(dump["adapter"]), probe.FIELD_LIMITS["adapter"])
        self.assertEqual(
            len(dump["breakpoint"]["condition"]),
            probe.FIELD_LIMITS["breakpoint.condition"],
        )
        probe.validate_dump(dump)
        tampered = json.loads(json.dumps(dump))
        tampered["adapter"] = "a" * (probe.FIELD_LIMITS["adapter"] + 1)
        with self.assertRaises(ValueError):
            probe.validate_dump(tampered)

    def test_write_and_load_roundtrip(self):
        with tempfile.TemporaryDirectory() as tmp:
            first = probe.make_dump(
                adapter="fake", target="t", breakpoint={}, stack=[], scopes=[]
            )
            second = probe.make_dump(
                adapter="fake", target="t2", breakpoint={}, stack=[], scopes=[]
            )
            path = probe.write_dump(tmp, first)
            probe.write_dump(tmp, second)
            self.assertTrue(path.is_file())
            loaded = probe.load_debug_dumps(tmp)
            self.assertEqual([dump["target"] for dump in loaded], ["t", "t2"])

    def test_corrupt_dump_is_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            directory = probe.debug_dir(tmp)
            directory.mkdir(parents=True)
            (directory / "dump-1.json").write_text("{not json", encoding="utf-8")
            (directory / "dump-2.json").write_text(
                json.dumps({"schema_version": probe.DUMP_SCHEMA_VERSION}),
                encoding="utf-8",
            )
            self.assertEqual(probe.load_debug_dumps(tmp), [])

    def test_summarize_is_bounded_and_mentions_top_frame(self):
        dump = probe.make_dump(
            adapter="fake",
            target="game.exe",
            stopped_reason="exception",
            breakpoint={"file": "a.py", "line": 3},
            stack=[{"frame_id": 1, "name": "boom", "file": "a.py", "line": 3}],
            scopes=[
                {
                    "name": "locals",
                    "variables": [{"name": "x", "type": "int", "value": "1"}],
                }
            ],
        )
        text = probe.summarize_dump(dump, max_chars=120)
        self.assertLessEqual(len(text), 120)
        self.assertIn("boom", text)

    def test_debug_context_is_empty_without_dumps(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(probe.debug_context(tmp), "")


class DAPClientTests(unittest.TestCase):
    def test_message_roundtrip(self):
        payload = {"seq": 1, "type": "request", "command": "initialize"}
        raw = dap.encode_message(payload)
        self.assertTrue(raw.startswith(b"Content-Length: "))
        self.assertEqual(dap.read_message(io.BytesIO(raw)), payload)

    def test_eof_and_malformed_frames(self):
        self.assertIsNone(dap.read_message(io.BytesIO(b"")))
        cases = {
            "missing length": b"X: 1\r\n\r\n{}",
            "bad length": b"Content-Length: nope\r\n\r\n{}",
            "truncated header": b"Content-Length: 3",
            "truncated body": b"Content-Length: 10\r\n\r\n{}",
            "invalid json": b"Content-Length: 4\r\n\r\nnope",
            "not an object": b"Content-Length: 2\r\n\r\n[]",
        }
        for label, raw in cases.items():
            with self.subTest(label), self.assertRaises(dap.DAPError):
                dap.read_message(io.BytesIO(raw))

    def test_dap_start_failure_cleans_up_the_process(self):
        command = [
            sys.executable,
            str(Path(__file__).with_name("fake_dap_adapter.py")),
        ]
        adapter = probe.DAPDebugAdapter(command, timeout=0.3)
        with mock.patch.dict(os.environ, {"FAKE_DAP_SILENT": "1"}):
            with self.assertRaises(dap.DAPError):
                adapter.start(target="game.py")
        self.assertIsNone(adapter._process)
        self.assertIsNone(adapter._client)

    def test_dap_adapter_session(self):
        command = [
            sys.executable,
            str(Path(__file__).with_name("fake_dap_adapter.py")),
        ]
        adapter = probe.DAPDebugAdapter(command, timeout=10)
        try:
            adapter.start(target="game.py")
            adapter.set_breakpoint(file="game.py", line=3)
            stopped = adapter.continue_()
            self.assertEqual(stopped["reason"], "breakpoint")
            dump = probe.collect_dump(
                adapter,
                target="game.py",
                breakpoint={"file": "game.py", "line": 3},
                stopped_reason=stopped["reason"],
            )
            probe.validate_dump(dump)
            self.assertEqual(dump["stack"][0]["name"], "boom")
            self.assertEqual(dump["scopes"][0]["variables"][0]["value"], "42")
            before = adapter.get_stack()[0]["line"]
            stepped = adapter.step()
            self.assertEqual(stepped["reason"], "step")
            self.assertEqual(adapter.get_stack()[0]["line"], before + 1)
        finally:
            adapter.stop()

    def test_wait_false_response_is_consumed_later(self):
        reader = io.BytesIO()
        reader.write(
            dap.encode_message(
                {
                    "seq": 1,
                    "type": "response",
                    "request_seq": 1,
                    "success": False,
                    "message": "boom",
                }
            )
        )
        reader.write(
            dap.encode_message(
                {"seq": 2, "type": "response", "request_seq": 2, "success": True}
            )
        )
        reader.seek(0)
        client = dap.DAPClient(reader, io.BytesIO(), timeout=2)
        client.start()
        try:
            first = client.send_request("launch", {}, wait=False)
            second = client.send_request("configurationDone", {}, wait=False)
            self.assertEqual((first, second), (1, 2))
            rejected = client.take_response(1, timeout=2)
            self.assertFalse(rejected["success"])
            self.assertEqual(rejected["message"], "boom")
            self.assertTrue(client.take_response(2, timeout=2)["success"])
            self.assertIsNone(client.take_response(3))
        finally:
            client.join(timeout=2)


try:
    import debugpy  # noqa: F401

    HAS_DEBUGPY = True
except ModuleNotFoundError:
    HAS_DEBUGPY = False

requires_debugpy = unittest.skipUnless(HAS_DEBUGPY, "debugpy is required")


@requires_debugpy
class DebugpyDAPTests(unittest.TestCase):
    """#20: a real debugpy DAP session (not only the fake adapter)."""

    def test_exception_breakpoint_reports_stack_and_locals(self):
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "boom.py"
            script.write_text(
                "def fail(n):\n"
                "    value = n * 2\n"
                "    raise ValueError('boom')\n"
                "\n"
                "fail(21)\n",
                encoding="utf-8",
            )
            adapter = probe.DAPDebugAdapter(
                [sys.executable, "-m", "debugpy.adapter"],
                launch_args={
                    "program": str(script),
                    "justMyCode": True,
                    "console": "internalConsole",
                },
                timeout=30,
            )
            try:
                adapter.start(target=str(script))
                adapter.set_breakpoint(exception="uncaught")
                adapter.continue_()
                dump = probe.collect_dump(
                    adapter,
                    target=str(script),
                    breakpoint={"exception": "uncaught"},
                    stopped_reason="exception",
                )
                probe.validate_dump(dump)
                self.assertTrue(dump["stack"])
                names = {
                    var["name"]: var["value"]
                    for scope in dump["scopes"]
                    for var in scope["variables"]
                }
                self.assertEqual(names.get("value"), "42")
            finally:
                adapter.stop()


class LocateDumpIntegrationTests(unittest.TestCase):
    """#20: locate() must actually quote debug probe dumps in its prompt."""

    def test_locate_prompt_includes_debug_dump(self):
        from bugfix_loop import nodes

        with tempfile.TemporaryDirectory() as tmp:
            dump = probe.make_dump(
                adapter="fake",
                target="game.py",
                stopped_reason="exception",
                breakpoint={"file": "a.py", "line": 3},
                stack=[{"frame_id": 1, "name": "boom", "file": "a.py", "line": 3}],
                scopes=[
                    {
                        "name": "locals",
                        "variables": [{"name": "hp", "type": "int", "value": "0"}],
                    }
                ],
            )
            probe.write_dump(tmp, dump)
            captured = {}

            class RecordingLLM:
                def complete(self, system, user, *, json_mode=False):
                    captured["user"] = user
                    return '{"hypothesis": "h", "suspects": ["a.py"]}'

            result = nodes.locate(
                {
                    "repo": tmp,
                    "bug": "crash",
                    "logs": "trace",
                    "artifacts_dir": tmp,
                    "_llm": RecordingLLM(),
                }
            )
        self.assertIn("boom", captured["user"])
        self.assertIn("hp", captured["user"])
        self.assertIn("debug dumps attached", "\n".join(result["log"]))


class VscodeConfigTests(unittest.TestCase):
    def test_creates_both_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = probe.write_vscode_configs(tmp, adapter="dap-python")
            self.assertTrue(all(Path(path).is_file() for path in paths))
            launch = json.loads(
                (Path(tmp) / ".vscode" / "launch.json").read_text(encoding="utf-8")
            )
            self.assertEqual(launch["version"], "0.2.0")
            self.assertIn(
                "bugfix-loop: Python",
                [config["name"] for config in launch["configurations"]],
            )
            tasks = json.loads(
                (Path(tmp) / ".vscode" / "tasks.json").read_text(encoding="utf-8")
            )
            self.assertIn(
                "bugfix-loop: run task", [task["label"] for task in tasks["tasks"]]
            )
            self.assertTrue(
                any(item.get("id") == "bugfixTask" for item in tasks["inputs"])
            )

    def test_merges_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as tmp:
            vscode = Path(tmp) / ".vscode"
            vscode.mkdir()
            (vscode / "launch.json").write_text(
                json.dumps(
                    {"version": "0.2.0", "configurations": [{"name": "mine"}]}
                ),
                encoding="utf-8",
            )
            probe.write_vscode_configs(tmp)
            probe.write_vscode_configs(tmp)
            launch = json.loads((vscode / "launch.json").read_text(encoding="utf-8"))
            names = [config["name"] for config in launch["configurations"]]
            self.assertEqual(names[0], "mine")
            self.assertEqual(len(names), len(set(names)))
            tasks = json.loads((vscode / "tasks.json").read_text(encoding="utf-8"))
            labels = [task["label"] for task in tasks["tasks"]]
            self.assertEqual(len(labels), len(set(labels)))

    def test_invalid_existing_json_fails_loudly(self):
        with tempfile.TemporaryDirectory() as tmp:
            vscode = Path(tmp) / ".vscode"
            vscode.mkdir()
            (vscode / "launch.json").write_text("not json", encoding="utf-8")
            with self.assertRaises(ValueError):
                probe.write_vscode_configs(tmp)
            # The broken file is left untouched instead of being overwritten.
            self.assertEqual(
                (vscode / "launch.json").read_text(encoding="utf-8"), "not json"
            )


if __name__ == "__main__":
    unittest.main()
