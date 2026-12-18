"""Iteration #16: Unity uloop debug adapter (driven by a fake uloop CLI).

    PYTHONPATH=src python -m unittest tests.test_uloop -v
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import probe, uloop  # noqa: E402

FAKE = [sys.executable, str(Path(__file__).with_name("fake_uloop.py"))]


class UloopClientTests(unittest.TestCase):
    def test_status_is_parsed(self):
        client = uloop.UloopClient(FAKE)
        status = client.status()
        self.assertTrue(status["Ready"])

    def test_failure_exit_code_raises(self):
        client = uloop.UloopClient(FAKE)
        with self.assertRaises(uloop.UloopError):
            client.run("nope")

    def test_no_json_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "noisy.py"
            script.write_text("print('Unity server is starting')\n", encoding="utf-8")
            client = uloop.UloopClient([sys.executable, str(script)])
            with self.assertRaises(uloop.UloopError):
                client.status()

    def test_missing_executable_raises(self):
        client = uloop.UloopClient(["definitely-not-a-real-uloop-binary"])
        with self.assertRaises(uloop.UloopError):
            client.status()


class UloopDebugAdapterTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.record = Path(self._tmp.name) / "calls.jsonl"
        self._env = mock.patch.dict(os.environ, {"FAKE_ULOOP_RECORD": str(self.record)})
        self._env.start()

    def tearDown(self):
        self._env.stop()
        self._tmp.cleanup()

    def adapter(self, watches=("hp",)):
        return uloop.UloopDebugAdapter(
            uloop.UloopClient(FAKE, project_path="E:/Proj/UnityGame"),
            watch_expressions=list(watches),
        )

    def calls(self):
        if not self.record.exists():
            return []
        return [
            json.loads(line)
            for line in self.record.read_text(encoding="utf-8").splitlines()
        ]

    def test_start_requires_ready_editor(self):
        with mock.patch.dict(os.environ, {"FAKE_ULOOP_STATE": "notready"}):
            with self.assertRaises(probe.DebugAdapterError) as raised:
                self.adapter().start(target="game")
        self.assertIn("not ready", str(raised.exception))

    def test_string_ready_is_not_accepted(self):
        # A JSON string "false" is truthy: Ready must be a real boolean.
        with mock.patch.dict(os.environ, {"FAKE_ULOOP_STATE": "stringfalse"}):
            with self.assertRaises(probe.DebugAdapterError):
                self.adapter().start(target="game")

    def test_full_session(self):
        adapter = self.adapter()
        adapter.start(target="game")
        adapter.set_breakpoint(file="Assets/Game.cs", line=3, condition="hp < 10")
        stopped = adapter.continue_()
        self.assertEqual(stopped["reason"], "pause-point")

        dump = probe.collect_dump(
            adapter,
            target="game",
            breakpoint={"file": "Assets/Game.cs", "line": 3},
            stopped_reason=stopped["reason"],
        )
        probe.validate_dump(dump)
        self.assertEqual(dump["stack"][0]["name"], "Game.Boom () in E:\\\\proj\\\\game.cs:3")
        self.assertEqual(dump["stack"][0]["line"], 3)
        self.assertEqual(dump["scopes"][0]["name"], "watch")
        self.assertEqual(
            dump["scopes"][0]["variables"],
            [{"name": "bugfix-watch-0", "type": "int", "value": "42"}],
        )

        adapter.step()
        executed = [" ".join(call) for call in self.calls()]
        self.assertTrue(
            any("enable-pause-point" in call and "--hit-when hp < 10" in call for call in executed),
            executed,
        )
        self.assertTrue(any("control-play-mode --action Step" in call for call in executed))
        self.assertTrue(all("--project-path E:/Proj/UnityGame" in call for call in executed))

    def test_editor_logs_are_archived(self):
        with tempfile.TemporaryDirectory() as tmp:
            adapter = uloop.UloopDebugAdapter(
                uloop.UloopClient(FAKE),
                watch_expressions=["hp"],
                artifacts_dir=tmp,
            )
            adapter.start(target="game")
            adapter.set_breakpoint(file="Assets/Game.cs", line=3)
            adapter.continue_()
            archived = list((Path(tmp) / "artifacts").glob("*.json"))
            self.assertEqual(len(archived), 1, archived)
            self.assertIn(
                "missing prefab", archived[0].read_text(encoding="utf-8")
            )

    def test_archive_failure_does_not_break_the_session(self):
        with tempfile.TemporaryDirectory() as tmp:
            adapter = uloop.UloopDebugAdapter(
                uloop.UloopClient(FAKE),
                watch_expressions=["hp"],
                artifacts_dir=tmp,
            )
            adapter.start(target="game")
            adapter.set_breakpoint(file="Assets/Game.cs", line=3)
            with mock.patch.object(
                uloop, "archive_artifact", side_effect=OSError("disk full")
            ):
                stopped = adapter.continue_()
            self.assertEqual(stopped["reason"], "pause-point")

    def test_step_before_pause_is_refused(self):
        adapter = self.adapter(watches=())
        adapter.start(target="game")
        with self.assertRaises(probe.DebugAdapterError):
            adapter.step()

    def test_exception_breakpoints_are_unsupported(self):
        adapter = self.adapter()
        adapter.start(target="game")
        with self.assertRaises(probe.DebugAdapterError):
            adapter.set_breakpoint(exception="uncaught")

    def test_no_watch_expressions_means_no_scope(self):
        adapter = self.adapter(watches=())
        adapter.start(target="game")
        self.assertEqual(adapter.get_scopes(1), [])
        self.assertEqual(adapter.get_variables(1), [])


if __name__ == "__main__":
    unittest.main()
