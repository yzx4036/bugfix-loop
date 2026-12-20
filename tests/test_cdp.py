"""Iteration #15: CDP debug adapter against a real Node inspector.

Skipped when node or websocket-client is unavailable.

    PYTHONPATH=src python -m unittest tests.test_cdp -v
"""

from __future__ import annotations

import json
import os
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import cdp, probe  # noqa: E402

NODE = shutil.which("node")

try:
    import websocket  # noqa: F401

    HAS_WEBSOCKET = True
except ModuleNotFoundError:
    HAS_WEBSOCKET = False

requires_node = unittest.skipUnless(
    NODE and HAS_WEBSOCKET, "node and websocket-client are required"
)

EDGE = next(
    (
        path
        for path in (
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        )
        if Path(path).is_file()
    ),
    None,
)

requires_browser = unittest.skipUnless(
    EDGE and HAS_WEBSOCKET, "a Chromium browser and websocket-client are required"
)


@requires_browser
class BrowserCDPTests(unittest.TestCase):
    """Real Chromium (Edge/Chrome) CDP session: breakpoint, scopes, step out."""

    def test_breakpoint_scopes_and_step_out(self):
        import urllib.request

        with tempfile.TemporaryDirectory() as tmp:
            process = subprocess.Popen(
                [
                    EDGE,
                    "--headless",
                    "--disable-gpu",
                    "--remote-debugging-port=0",
                    f"--user-data-dir={tmp}",
                    "about:blank",
                ],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.PIPE,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            adapter = None
            try:
                lines: queue.Queue = queue.Queue()

                def pump(stream):
                    for line in stream:
                        lines.put(line)

                threading.Thread(
                    target=pump, args=(process.stderr,), daemon=True
                ).start()
                port = None
                deadline = time.monotonic() + 20
                while time.monotonic() < deadline:
                    try:
                        line = lines.get(timeout=0.5)
                    except queue.Empty:
                        continue
                    match = re.search(r"ws://127\.0\.0\.1:(\d+)/", line)
                    if match:
                        port = int(match.group(1))
                        break
                self.assertIsNotNone(port, "the browser did not open a debugging port")
                with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/json/list", timeout=10
                ) as response:
                    targets = json.load(response)
                page = next(t for t in targets if t.get("type") == "page")
                adapter = cdp.CDPDebugAdapter(timeout=15)
                adapter.start(target=page["webSocketDebuggerUrl"])
                adapter.evaluate(
                    "setTimeout(function outer(){ function inner(){ "
                    "var local = 40; debugger; local + 1; } inner(); }, 0)"
                )
                adapter.wait_paused()
                before = adapter.get_stack()
                variables = {}
                for scope in adapter.get_scopes(1):
                    for var in adapter.get_variables(scope["variables_reference"]):
                        variables.setdefault(var["name"], var["value"])
                self.assertEqual(variables.get("local"), "40")
                adapter.step("out")
                after = adapter.get_stack()
                self.assertLess(len(after), len(before))
            finally:
                if adapter is not None:
                    adapter.stop()
                process.terminate()
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=5)


def start_node_inspector(script: Path, timeout: float = 20.0):
    """Spawn ``node --inspect-brk`` and return (process, ws_url)."""
    process = subprocess.Popen(
        [NODE, "--inspect-brk=127.0.0.1:0", str(script)],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    deadline = time.monotonic() + timeout
    lines = []
    while time.monotonic() < deadline:
        line = process.stderr.readline()
        if not line:
            break
        lines.append(line)
        match = re.search(r"ws://\S+", line)
        if match:
            return process, match.group(0)
    process.kill()
    process.wait(timeout=5)
    raise AssertionError("node inspector did not start:\n" + "".join(lines))


@requires_node
class CDPAdapterTests(unittest.TestCase):
    def test_breakpoint_step_and_variables(self):
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "target.js"
            script.write_text(
                "const x = 1;\n"
                "const y = x + 1;\n"
                "console.log('done', y);\n",
                encoding="utf-8",
            )
            process, ws_url = start_node_inspector(script)
            adapter = cdp.CDPDebugAdapter(timeout=15, pause_on_start=True)
            try:
                adapter.start(target=ws_url)
                adapter.set_breakpoint(file=str(script), line=2)
                adapter.continue_()
                dump = probe.collect_dump(
                    adapter,
                    target=str(script),
                    breakpoint={"file": str(script), "line": 2},
                    stopped_reason="breakpoint",
                )
                probe.validate_dump(dump)
                self.assertEqual(dump["stack"][0]["line"], 2)
                self.assertTrue(
                    dump["stack"][0]["file"].endswith("target.js"),
                    dump["stack"][0]["file"],
                )
                names = {
                    var["name"]: var["value"] for var in dump["scopes"][0]["variables"]
                }
                self.assertEqual(names.get("x"), "1")
                adapter.step("next")
                self.assertEqual(adapter.get_stack()[0]["line"], 3)
            finally:
                adapter.stop()
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    process.kill()
                    process.wait(timeout=5)

    def test_send_before_connect_is_refused(self):
        with self.assertRaises(cdp.CDPError):
            cdp.CDPClient("ws://127.0.0.1:1").send("Debugger.enable")

    def test_connection_failure_names_the_endpoint(self):
        import socket

        server = socket.socket()
        server.bind(("127.0.0.1", 0))
        server.listen(1)
        port = server.getsockname()[1]
        try:
            with self.assertRaises(cdp.CDPError) as raised:
                cdp.CDPClient(f"ws://127.0.0.1:{port}/x", timeout=1).connect()
        finally:
            server.close()
        self.assertIn(str(port), str(raised.exception))

    def test_unknown_step_kind_is_rejected(self):
        adapter = cdp.CDPDebugAdapter()
        adapter._client = object()  # bypass the connection for this check
        with self.assertRaises(ValueError):
            adapter.step("sideways")


if __name__ == "__main__":
    unittest.main()
