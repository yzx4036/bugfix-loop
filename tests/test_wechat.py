"""Iteration #22: WeChat DevTools CLI wrapper.

A fake ``cli.bat`` stands in for the GUI developer tools: these tests verify
the wrapper's resolution, login gate and argument plumbing without an IDE.

    PYTHONPATH=src python -m unittest tests.test_wechat -v
"""

from __future__ import annotations

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import wechat  # noqa: E402

FAKE_CLI = (
    "@echo off\r\n"
    'if "%1"=="islogin" (\r\n'
    '  echo {"login":%FAKE_WX_LOGIN%}\r\n'
    "  exit /b 0\r\n"
    ")\r\n"
    'if defined FAKE_WX_RECORD echo %*>>"%FAKE_WX_RECORD%"\r\n'
    'if "%1"=="auto" (\r\n'
    "  if defined FAKE_WX_FAIL_AUTO exit /b 1\r\n"
    "  echo cli %*\r\n"
    "  echo wsEndpoint: ws://127.0.0.1:9420/fake\r\n"
    "  exit /b 0\r\n"
    ")\r\n"
    "echo cli %*\r\n"
    "exit /b 0\r\n"
)


@unittest.skipUnless(os.name == "nt", "cli.bat is Windows-only")
class WechatDevtoolsTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.home = Path(self._tmp.name)
        (self.home / "cli.bat").write_text(FAKE_CLI, encoding="ascii")
        self._env = mock.patch.dict(
            os.environ,
            {
                "WECHAT_DEVTOOLS_HOME": str(self.home),
                "FAKE_WX_LOGIN": "true",
                "FAKE_WX_RECORD": str(self.home / "calls.log"),
            },
        )
        self._env.start()

    def tearDown(self):
        self._env.stop()
        self._tmp.cleanup()

    def test_find_honours_env(self):
        self.assertEqual(wechat.find_wechat_devtools(), self.home)

    def test_missing_devtools(self):
        with mock.patch.dict(os.environ, {"WECHAT_DEVTOOLS_HOME": ""}):
            with self.assertRaises(wechat.WechatDevtoolsError) as raised:
                wechat.find_wechat_devtools(roots=[])
        self.assertIn("WECHAT_DEVTOOLS_HOME", str(raised.exception))

    def test_bad_env_override_is_rejected(self):
        with mock.patch.dict(os.environ, {"WECHAT_DEVTOOLS_HOME": str(self.home / "nope")}):
            with self.assertRaises(wechat.WechatDevtoolsError):
                wechat.find_wechat_devtools()

    def test_is_logged_in(self):
        self.assertTrue(wechat.WechatDevtools().is_logged_in())

    def test_not_logged_in(self):
        with mock.patch.dict(os.environ, {"FAKE_WX_LOGIN": "false"}):
            self.assertFalse(wechat.WechatDevtools().is_logged_in())

    def test_adapter_requires_login(self):
        with mock.patch.dict(os.environ, {"FAKE_WX_LOGIN": "false"}):
            code, output = wechat.wechat_devtools_adapter("echo hi", cwd=str(self.home))
        self.assertEqual(code, 1)
        self.assertIn("not logged in", output)

    def test_adapter_runs_the_command_when_logged_in(self):
        code, output = wechat.wechat_devtools_adapter("echo smoke-ok", cwd=str(self.home))
        self.assertEqual(code, 0, output)
        self.assertIn("smoke-ok", output)

    def test_unsafe_arguments_are_refused(self):
        devtools = wechat.WechatDevtools()
        with self.assertRaises(wechat.WechatDevtoolsError):
            devtools.open('C:/proj/evil" & echo INJECTED & "')

    def test_login_output_parsing(self):
        self.assertTrue(wechat._login_from_output('{"login":true}'))
        self.assertTrue(wechat._login_from_output('noise\n{"login": true, "x": 1}\nmore'))
        self.assertFalse(wechat._login_from_output('{"login":false}'))
        self.assertFalse(wechat._login_from_output('debug: "login":true but not json'))
        self.assertFalse(wechat._login_from_output('{"login":true} {"broken":'))

    def test_adapter_is_registered_lazily_in_a_fresh_process(self):
        import subprocess

        env = {**os.environ, "PYTHONPATH": str(Path(__file__).parent.parent / "src")}
        env.pop("WECHAT_DEVTOOLS_HOME", None)
        result = subprocess.run(
            [
                sys.executable,
                "-c",
                "from bugfix_loop.adapters import get_test_adapter; "
                "print(get_test_adapter('wechat-devtools').__name__)",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
            timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("wechat_devtools_adapter", result.stdout)

    def test_open_auto_close_pass_the_project(self):
        devtools = wechat.WechatDevtools()
        devtools.open("C:/proj/dist")
        code, output = devtools.auto("C:/proj/dist", 9420)
        self.assertEqual(code, 0, output)
        self.assertIn("auto", output)
        self.assertIn("--project C:/proj/dist", output)
        self.assertIn("--auto-port 9420", output)
        devtools.close("C:/proj/dist")

    def test_parse_ws_endpoint(self):
        self.assertEqual(
            wechat.parse_ws_endpoint("wsEndpoint: ws://127.0.0.1:9420/x"),
            "ws://127.0.0.1:9420/x",
        )
        self.assertEqual(
            wechat.parse_ws_endpoint('{"wsEndpoint":"ws://h:1/abc",}'),
            "ws://h:1/abc",
        )
        self.assertEqual(
            wechat.parse_ws_endpoint("wsEndpoint: ws://h:1/path."),
            "ws://h:1/path",
        )
        self.assertEqual(
            wechat.parse_ws_endpoint('{"wsEndpoint":"ws:\\/\\/h:1\\/abc"}'),
            "ws://h:1/abc",
        )
        self.assertEqual(
            wechat.parse_ws_endpoint("noise ws://bogus wsEndpoint: ws://real:1/x"),
            "ws://real:1/x",
        )
        with self.assertRaises(wechat.WechatDevtoolsError):
            wechat.parse_ws_endpoint("no endpoint here")

    def test_automation_session_closes_when_auto_fails(self):
        with mock.patch.dict(os.environ, {"FAKE_WX_FAIL_AUTO": "1"}):
            with self.assertRaises(wechat.WechatDevtoolsError):
                with wechat.WechatDevtools().automation_session("C:/proj/dist", 9420):
                    pass
        calls = (self.home / "calls.log").read_text(encoding="utf-8").splitlines()
        self.assertEqual(calls[-1].split()[0], "close")

    def test_automation_session_closes_on_exit(self):
        devtools = wechat.WechatDevtools()
        with devtools.automation_session("C:/proj/dist", 9420) as endpoint:
            self.assertEqual(endpoint, "ws://127.0.0.1:9420/fake")
        calls = (self.home / "calls.log").read_text(encoding="utf-8").splitlines()
        self.assertEqual(calls[0].split()[0], "close")
        self.assertIn("open", calls[1])
        self.assertIn("auto", calls[2])
        self.assertEqual(calls[-1].split()[0], "close")

    def test_project_with_spaces_is_quoted(self):
        devtools = wechat.WechatDevtools()
        _code, output = devtools.open("C:/my proj/dist")
        self.assertIn('--project "C:/my proj/dist"', output)


class MinigameLogTests(unittest.TestCase):
    """The log probe is pure path logic: it runs on every platform."""

    def _make_log(self, root: Path, appid_hash: str, text: str, stamp: float) -> Path:
        path = root / appid_hash / "usr" / "miniprogramLog" / "log1"
        path.parent.mkdir(parents=True)
        path.write_bytes(text.encode("utf-8"))  # no newline translation
        os.utime(path, (stamp, stamp))
        return path

    def test_newest_log_is_selected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "WeappSimulator" / "WeappFileSystem"
            self._make_log(root, "older", "old line\n", 1000.0)
            newer = self._make_log(root, "newer", "new line\n", 2000.0)
            self.assertEqual(wechat.find_minigame_log(tmp), newer)
            self.assertEqual(wechat.read_minigame_log(tmp), "new line\n")

    def test_missing_log(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertIsNone(wechat.find_minigame_log(tmp))
            with self.assertRaises(wechat.WechatDevtoolsError) as raised:
                wechat.read_minigame_log(tmp)
        self.assertIn("getLogManager", str(raised.exception))

    def test_read_is_bounded_to_the_tail(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "WeappSimulator" / "WeappFileSystem"
            self._make_log(root, "appid", "0123456789", 1000.0)
            self.assertEqual(wechat.read_minigame_log(tmp, max_bytes=4), "6789")

    def test_zero_and_negative_max_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "WeappSimulator" / "WeappFileSystem"
            self._make_log(root, "appid", "0123456789", 1000.0)
            self.assertEqual(wechat.read_minigame_log(tmp, max_bytes=0), "")
            with self.assertRaises(ValueError):
                wechat.read_minigame_log(tmp, max_bytes=-1)

    def test_rotated_log_files_pick_the_newest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "WeappSimulator" / "WeappFileSystem"
            self._make_log(root, "appid", "old\n", 1000.0)  # log1
            rotated = root / "appid" / "usr" / "miniprogramLog" / "log2"
            rotated.write_bytes(b"new\n")
            os.utime(rotated, (2000.0, 2000.0))
            self.assertEqual(wechat.read_minigame_log(tmp), "new\n")

    def test_mtime_tie_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "WeappSimulator" / "WeappFileSystem"
            self._make_log(root, "aaa", "a\n", 1500.0)
            self._make_log(root, "bbb", "b\n", 1500.0)
            first = wechat.find_minigame_log(tmp)
            for _ in range(3):
                self.assertEqual(wechat.find_minigame_log(tmp), first)


if __name__ == "__main__":
    unittest.main()
