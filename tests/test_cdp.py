"""Iteration #15: CDP debug adapter against a real Node inspector.

Skipped when node or websocket-client is unavailable.

    PYTHONPATH=src python -m unittest tests.test_cdp -v
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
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

    def test_unknown_step_kind_is_rejected(self):
        adapter = cdp.CDPDebugAdapter()
        adapter._client = object()  # bypass the connection for this check
        with self.assertRaises(ValueError):
            adapter.step("sideways")


if __name__ == "__main__":
    unittest.main()
