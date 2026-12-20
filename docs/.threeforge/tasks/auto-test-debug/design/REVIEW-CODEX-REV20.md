OpenAI Codex v0.177.4
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a2922d-6c00-7760-8c25-5ce56714a198
--------
user
绗簩鍗佽疆鍥炲锛坮ev20锛夈€傚彧璇诲鏌?E:\_Proj\LangGraphProj\bugfix-loop 鏈彁浜ゅ伐浣滃尯涓?iter-11 鐨勬敼鍔細
- dap.py锛歴end_request 鏂板 wait 鍙傛暟锛坵ait=False 鍙啓璇锋眰涓嶇瓑寰呭搷搴旓紱launch/attach 閫忎紶锛夈€?- probe.py DAPDebugAdapter.start锛歭aunch/attach 鐢?wait=False锛屼互 initialized 浜嬩欢涓烘彙鎵嬶紙debugpy 鐨?launch 鍝嶅簲瑕佺瓑 configurationDone 涔嬪悗鎵嶅洖锛屽悓姝ョ瓑寰呬細姝婚攣锛夈€?- cdp.py CDPDebugAdapter锛氭柊澧炲叕寮€ evaluate(expression) 涓?wait_paused()銆?- tests/test_probe.py锛氭柊澧?DebugpyDAPTests锛堢湡瀹?debugpy 寮傚父鏂偣锛屾湭瀹夎鍒?skip锛屾柇瑷€灞€閮ㄥ彉閲?value=42锛夈€?- tests/test_cdp.py锛氭柊澧?Edge headless 娴忚鍣?CDP 鐪熷疄浼氳瘽锛坉ebugger 鏂偣銆佷綔鐢ㄥ煙鍙橀噺銆乻tep out 鏍堟繁搴︿笅闄嶏級涓庣鍙ｅ崰鐢ㄦ姤閿欐祴璇曘€?绾︽潫锛氱绾垮熀绾垮湪鏃?debugpy/娴忚鍣ㄦ椂浠嶅繀椤荤豢锛沜redential 涓嶆秹鍙娿€?閲嶇偣锛?1. wait=False 鐨勫崗璁纭€э細杩熷埌鐨?launch 鍝嶅簲浼氫笉浼氳鍚庣画 send_request 璇秷璐规垨姘镐箙鍫嗙Н锛涢敊璇紙success=false锛変細涓嶄細琚潤榛樺悶鎺夈€?2. debugpy 娴嬭瘯鐨勭ǔ瀹氭€э紙瓒呮椂銆佽繘绋嬫竻鐞嗐€乻kip 鏉′欢锛夈€?3. 娴忚鍣ㄦ祴璇曠殑绋冲畾鎬т笌娓呯悊锛汦dge 鎵句笉鍒版椂鐨?skip銆?4. cdp.evaluate 鐨勮繑鍥炲€煎绾︿笌娼滃湪闃诲锛坋valuate 鍐呭惈 debugger 鏃朵細鎸備綇锛夈€?5. 娴嬭瘯璐ㄩ噺锛氭槸鍚︽帺鐩栭棶棰樸€佹槸鍚﹀彲璇佷吉銆?鍩虹嚎锛歅YTHONPATH=src python -m unittest discover -s tests -q 鈫?Ran 241 tests, OK锛? 涓?Windows 閿佹祴璇?skip锛夈€?杈撳嚭 VERDICT: go | adjust | no-go + MUST_FIX / OPTIONAL / NOTES锛坒ile:line + 鍙瘉浼垽鎹級銆?

hook: SessionStart
hook: SessionStart Completed
hook: UserPromptSubmit
hook: UserPromptSubmit Completed
codex
灏忚搐鍝ワ紝鎴戜細鍙妫€鏌?iter-11 鐨勫疄闄?diff 鍜岀浉鍏宠皟鐢?娴嬭瘯涓婁笅鏂囷紝閲嶇偣杩借釜 DAP 鍝嶅簲闃熷垪銆佸紓姝ユ彙鎵嬶紝浠ュ強瀛愯繘绋嬪拰娴忚鍣ㄦ竻鐞嗚矾寰勶紱涓嶄細鏀瑰伐浣滃尯銆?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short; git diff -- src tests' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 267ms:
 M src/bugfix_loop/cdp.py
 M src/bugfix_loop/dap.py
 M src/bugfix_loop/probe.py
 M tests/test_cdp.py
 M tests/test_probe.py
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV20.md
warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
warning: in the working copy of 'src/bugfix_loop/dap.py', LF will be replaced by CRLF the next time Git touches it
warning: in the working copy of 'tests/test_probe.py', LF will be replaced by CRLF the next time Git touches it
diff --git a/src/bugfix_loop/cdp.py b/src/bugfix_loop/cdp.py
index b74005e..196c552 100644
--- a/src/bugfix_loop/cdp.py
+++ b/src/bugfix_loop/cdp.py
@@ -277,6 +277,17 @@ class CDPDebugAdapter(DebugAdapter):
             "threadId": 1,
         }
 
+    def wait_paused(self) -> dict:
+        """Wait for the next ``Debugger.paused`` event (no resume sent)."""
+        return self._wait_paused()
+
+    def evaluate(self, expression: str) -> dict:
+        """Evaluate JavaScript in the target (returns the CDP result)."""
+        return self._require_client().send(
+            "Runtime.evaluate",
+            {"expression": expression, "returnByValue": True},
+        )
+
     def _release(self) -> None:
         if self._released:
             return
diff --git a/src/bugfix_loop/dap.py b/src/bugfix_loop/dap.py
index b58667c..549ca93 100644
--- a/src/bugfix_loop/dap.py
+++ b/src/bugfix_loop/dap.py
@@ -126,8 +126,21 @@ class DAPClient:
             return DAPError(f"DAP connection closed while waiting for {what}")
         return DAPError(f"timeout after {timeout:g}s waiting for {what}")
 
-    def send_request(self, command: str, arguments: dict | None = None, *, timeout: float | None = None) -> dict:
-        """Send one request and return the full (successful) response."""
+    def send_request(
+        self,
+        command: str,
+        arguments: dict | None = None,
+        *,
+        timeout: float | None = None,
+        wait: bool = True,
+    ) -> dict | None:
+        """Send one request and return the full (successful) response.
+
+        With ``wait=False`` the request is only written; the response is
+        stored for a later ``send_request`` that waits (or never consumed).
+        Some adapters (debugpy) answer ``launch`` only after
+        ``configurationDone``, so blocking on it would deadlock.
+        """
         timeout = self.timeout if timeout is None else timeout
         with self._condition:
             self._seq += 1
@@ -140,6 +153,8 @@ class DAPClient:
                 self._writer.flush()
             except OSError as exc:
                 raise DAPError(f"cannot write DAP request {command!r}: {exc}") from exc
+            if not wait:
+                return None
             deadline = time.monotonic() + timeout
             while seq not in self._responses:
                 remaining = deadline - time.monotonic()
@@ -184,11 +199,11 @@ class DAPClient:
             },
         )
 
-    def launch(self, arguments: dict) -> dict:
-        return self.send_request("launch", arguments)
+    def launch(self, arguments: dict, *, wait: bool = True) -> dict | None:
+        return self.send_request("launch", arguments, wait=wait)
 
-    def attach(self, arguments: dict) -> dict:
-        return self.send_request("attach", arguments)
+    def attach(self, arguments: dict, *, wait: bool = True) -> dict | None:
+        return self.send_request("attach", arguments, wait=wait)
 
     def set_breakpoints(self, source: str, breakpoints: list[dict]) -> dict:
         return self.send_request(
diff --git a/src/bugfix_loop/probe.py b/src/bugfix_loop/probe.py
index 4db26e8..43dd207 100644
--- a/src/bugfix_loop/probe.py
+++ b/src/bugfix_loop/probe.py
@@ -458,9 +458,11 @@ class DAPDebugAdapter(DebugAdapter):
             self._client.start()
             self._client.initialize()
             if self.attach_args:
-                self._client.attach({**self.attach_args, "target": target})
+                self._client.attach({**self.attach_args, "target": target}, wait=False)
             else:
-                self._client.launch({"program": target, **self.launch_args})
+                # debugpy answers launch only after configurationDone: do not
+                # block here, the initialized event is the real handshake.
+                self._client.launch({"program": target, **self.launch_args}, wait=False)
             self._client.wait_event("initialized")
         except BaseException:
             # A failed handshake must not leave the adapter process running.
diff --git a/tests/test_cdp.py b/tests/test_cdp.py
index aab23a1..b4d70bc 100644
--- a/tests/test_cdp.py
+++ b/tests/test_cdp.py
@@ -7,6 +7,7 @@ Skipped when node or websocket-client is unavailable.
 
 from __future__ import annotations
 
+import json
 import os
 import re
 import shutil
@@ -34,6 +35,91 @@ requires_node = unittest.skipUnless(
     NODE and HAS_WEBSOCKET, "node and websocket-client are required"
 )
 
+EDGE = next(
+    (
+        path
+        for path in (
+            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
+            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
+            r"C:\Program Files\Google\Chrome\Application\chrome.exe",
+        )
+        if Path(path).is_file()
+    ),
+    None,
+)
+
+requires_browser = unittest.skipUnless(
+    EDGE and HAS_WEBSOCKET, "a Chromium browser and websocket-client are required"
+)
+
+
+@requires_browser
+class BrowserCDPTests(unittest.TestCase):
+    """Real Chromium (Edge/Chrome) CDP session: breakpoint, scopes, step out."""
+
+    def test_breakpoint_scopes_and_step_out(self):
+        import urllib.request
+
+        with tempfile.TemporaryDirectory() as tmp:
+            process = subprocess.Popen(
+                [
+                    EDGE,
+                    "--headless",
+                    "--disable-gpu",
+                    "--remote-debugging-port=0",
+                    f"--user-data-dir={tmp}",
+                    "about:blank",
+                ],
+                stdout=subprocess.DEVNULL,
+                stderr=subprocess.PIPE,
+                text=True,
+                encoding="utf-8",
+                errors="replace",
+            )
+            adapter = None
+            try:
+                port = None
+                deadline = time.monotonic() + 20
+                while time.monotonic() < deadline:
+                    line = process.stderr.readline()
+                    if not line:
+                        break
+                    match = re.search(r"ws://127\.0\.0\.1:(\d+)/", line)
+                    if match:
+                        port = int(match.group(1))
+                        break
+                self.assertIsNotNone(port, "the browser did not open a debugging port")
+                with urllib.request.urlopen(
+                    f"http://127.0.0.1:{port}/json/list", timeout=10
+                ) as response:
+                    targets = json.load(response)
+                page = next(t for t in targets if t.get("type") == "page")
+                adapter = cdp.CDPDebugAdapter(timeout=15)
+                adapter.start(target=page["webSocketDebuggerUrl"])
+                adapter.evaluate(
+                    "setTimeout(function outer(){ function inner(){ "
+                    "var local = 40; debugger; local + 1; } inner(); }, 0)"
+                )
+                adapter.wait_paused()
+                before = adapter.get_stack()
+                variables = {}
+                for scope in adapter.get_scopes(1):
+                    for var in adapter.get_variables(scope["variables_reference"]):
+                        variables.setdefault(var["name"], var["value"])
+                self.assertEqual(variables.get("local"), "40")
+                adapter.step("out")
+                after = adapter.get_stack()
+                self.assertLess(len(after), len(before))
+            finally:
+                if adapter is not None:
+                    adapter.stop()
+                process.terminate()
+                try:
+                    process.wait(timeout=10)
+                except subprocess.TimeoutExpired:
+                    process.kill()
+                    process.wait(timeout=5)
+
 
 def start_node_inspector(script: Path, timeout: float = 20.0):
     """Spawn ``node --inspect-brk`` and return (process, ws_url)."""
@@ -107,6 +193,20 @@ class CDPAdapterTests(unittest.TestCase):
         with self.assertRaises(cdp.CDPError):
             cdp.CDPClient("ws://127.0.0.1:1").send("Debugger.enable")
 
+    def test_connection_refused_names_the_endpoint(self):
+        import socket
+
+        server = socket.socket()
+        server.bind(("127.0.0.1", 0))
+        server.listen(1)
+        port = server.getsockname()[1]
+        try:
+            with self.assertRaises(cdp.CDPError) as raised:
+                cdp.CDPClient(f"ws://127.0.0.1:{port}/x", timeout=1).connect()
+        finally:
+            server.close()
+        self.assertIn(str(port), str(raised.exception))
+
     def test_unknown_step_kind_is_rejected(self):
         adapter = cdp.CDPDebugAdapter()
         adapter._client = object()  # bypass the connection for this check
diff --git a/tests/test_probe.py b/tests/test_probe.py
index 6872af9..c123098 100644
--- a/tests/test_probe.py
+++ b/tests/test_probe.py
@@ -239,6 +239,62 @@ class DAPClientTests(unittest.TestCase):
             adapter.stop()
 
 
+try:
+    import debugpy  # noqa: F401
+
+    HAS_DEBUGPY = True
+except ModuleNotFoundError:
+    HAS_DEBUGPY = False
+
+requires_debugpy = unittest.skipUnless(HAS_DEBUGPY, "debugpy is required")
+
+
+@requires_debugpy
+class DebugpyDAPTests(unittest.TestCase):
+    """#20: a real debugpy DAP session (not only the fake adapter)."""
+
+    def test_exception_breakpoint_reports_stack_and_locals(self):
+        with tempfile.TemporaryDirectory() as tmp:
+            script = Path(tmp) / "boom.py"
+            script.write_text(
+                "def fail(n):\n"
+                "    value = n * 2\n"
+                "    raise ValueError('boom')\n"
+                "\n"
+                "fail(21)\n",
+                encoding="utf-8",
+            )
+            adapter = probe.DAPDebugAdapter(
+                [sys.executable, "-m", "debugpy.adapter"],
+                launch_args={
+                    "program": str(script),
+                    "justMyCode": True,
+                    "console": "internalConsole",
+                },
+                timeout=30,
+            )
+            try:
+                adapter.start(target=str(script))
+                adapter.set_breakpoint(exception="uncaught")
+                adapter.continue_()
+                dump = probe.collect_dump(
+                    adapter,
+                    target=str(script),
+                    breakpoint={"exception": "uncaught"},
+                    stopped_reason="exception",
+                )
+                probe.validate_dump(dump)
+                self.assertTrue(dump["stack"])
+                names = {
+                    var["name"]: var["value"]
+                    for scope in dump["scopes"]
+                    for var in scope["variables"]
+                }
+                self.assertEqual(names.get("value"), "42")
+            finally:
+                adapter.stop()
+
+
 class LocateDumpIntegrationTests(unittest.TestCase):
     """#20: locate() must actually quote debug probe dumps in its prompt."""
 

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'tests/test_probe.py'; "'$a=Get-Content $p; for($i=1;$i -le 330;$i++){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] }; $p='"'tests/test_cdp.py'; "'$a=Get-Content $p; for($i=1;$i -le 260;$i++){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/probe.py'; "'$a=Get-Content $p; for($i=420;$i -le 560;$i++){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/dap.py'; "'$a=Get-Content $p; for($i=1;$i -le $a.Length;$i++){ if($i -ge 1 -and $i -le 255){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] }}' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/cdp.py'; "'$a=Get-Content $p; for($i=1;$i -le $a.Length;$i++){ if($i -ge 1 -and $i -le 360){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] }}' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 190ms:
 420:     def __init__(
 421:         self,
 422:         command: list[str],
 423:         *,
 424:         launch_args: dict | None = None,
 425:         attach_args: dict | None = None,
 426:         cwd: str | None = None,
 427:         timeout: float = 10.0,
 428:     ):
 429:         self.command = list(command)
 430:         self.launch_args = dict(launch_args or {})
 431:         self.attach_args = dict(attach_args or {})
 432:         self.cwd = cwd
 433:         self.timeout = timeout
 434:         self._process = None
 435:         self._client = None
 436:         self._configured = False
 437:         self._thread_id = None
 438:         self._stopped: dict = {}
 439: 
 440:     def _require_client(self) -> DAPClient:
 441:         if self._client is None:
 442:             raise DebugAdapterError("DAP adapter is not started; call start() first")
 443:         return self._client
 444: 
 445:     def start(self, *, target: str) -> None:
 446:         if self._client is not None:
 447:             raise DebugAdapterError("DAP adapter is already started")
 448:         self._process = subprocess.Popen(
 449:             self.command,
 450:             stdin=subprocess.PIPE,
 451:             stdout=subprocess.PIPE,
 452:             cwd=self.cwd,
 453:         )
 454:         try:
 455:             self._client = DAPClient(
 456:                 self._process.stdout, self._process.stdin, timeout=self.timeout
 457:             )
 458:             self._client.start()
 459:             self._client.initialize()
 460:             if self.attach_args:
 461:                 self._client.attach({**self.attach_args, "target": target}, wait=False)
 462:             else:
 463:                 # debugpy answers launch only after configurationDone: do not
 464:                 # block here, the initialized event is the real handshake.
 465:                 self._client.launch({"program": target, **self.launch_args}, wait=False)
 466:             self._client.wait_event("initialized")
 467:         except BaseException:
 468:             # A failed handshake must not leave the adapter process running.
 469:             self.stop()
 470:             raise
 471: 
 472:     def set_breakpoint(
 473:         self,
 474:         *,
 475:         file: str | None = None,
 476:         line: int | None = None,
 477:         exception: str | None = None,
 478:         condition: str | None = None,
 479:     ) -> None:
 480:         client = self._require_client()
 481:         if exception:
 482:             client.set_exception_breakpoints([exception])
 483:             return
 484:         if not file or line is None:
 485:             raise DebugAdapterError("a source breakpoint needs both file and line")
 486:         breakpoint = {"line": int(line)}
 487:         if condition:
 488:             breakpoint["condition"] = condition
 489:         body = client.set_breakpoints(file, [breakpoint])
 490:         verified = [bp for bp in body.get("breakpoints") or [] if bp.get("verified")]
 491:         if not verified:
 492:             raise DebugAdapterError(f"DAP adapter rejected the breakpoint at {file}:{line}")
 493: 
 494:     def _ensure_configuration_done(self) -> None:
 495:         if not self._configured:
 496:             self._require_client().configuration_done()
 497:             self._configured = True
 498: 
 499:     def _wait_stopped(self) -> dict:
 500:         event = self._require_client().wait_event("stopped")
 501:         self._stopped = event.get("body") or {}
 502:         thread_id = self._stopped.get("threadId")
 503:         if thread_id is not None:
 504:             self._thread_id = thread_id
 505:         return self._stopped
 506: 
 507:     def continue_(self) -> dict:
 508:         self._ensure_configuration_done()
 509:         self._require_client().continue_(self._thread_id or 1)
 510:         return self._wait_stopped()
 511: 
 512:     def step(self, kind: str = "next") -> dict:
 513:         client = self._require_client()
 514:         self._ensure_configuration_done()
 515:         methods = {"next": client.next_, "in": client.step_in, "out": client.step_out}
 516:         try:
 517:             method = methods[kind]
 518:         except KeyError:
 519:             raise ValueError(
 520:                 f"unknown step kind: {kind!r} (expected next/in/out)"
 521:             ) from None
 522:         method(self._thread_id or 1)
 523:         return self._wait_stopped()
 524: 
 525:     def get_stack(self) -> list[dict]:
 526:         body = self._require_client().stack_trace(self._thread_id or 1)
 527:         frames = []
 528:         for frame in body.get("stackFrames") or []:
 529:             source = frame.get("source") or {}
 530:             frames.append(
 531:                 {
 532:                     "frame_id": frame.get("id"),
 533:                     "name": frame.get("name"),
 534:                     "file": source.get("path") or source.get("name"),
 535:                     "line": frame.get("line"),
 536:                 }
 537:             )
 538:         return frames
 539: 
 540:     def get_scopes(self, frame_id: int) -> list[dict]:
 541:         body = self._require_client().scopes(frame_id)
 542:         return [
 543:             {
 544:                 "name": scope.get("name"),
 545:                 "variables_reference": scope.get("variablesReference", 0),
 546:             }
 547:             for scope in body.get("scopes") or []
 548:         ]
 549: 
 550:     def get_variables(self, variables_reference: int) -> list[dict]:
 551:         if not variables_reference:
 552:             return []
 553:         body = self._require_client().variables(variables_reference)
 554:         return [
 555:             {"name": var.get("name"), "type": var.get("type"), "value": var.get("value")}
 556:             for var in body.get("variables") or []
 557:         ]
 558: 
 559:     def stop(self) -> None:
 560:         client, process = self._client, self._process

 succeeded in 241ms:
   1: """Iteration #14: debug probe framework (dump schema, summaries, VS Code configs).
   2: 
   3:     PYTHONPATH=src python -m unittest tests.test_probe -v
   4: """
   5: 
   6: from __future__ import annotations
   7: 
   8: import io
   9: import json
  10: import os
  11: import sys
  12: import tempfile
  13: import unittest
  14: from pathlib import Path
  15: from unittest import mock
  16: 
  17: sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
  18: 
  19: from bugfix_loop import dap, probe  # noqa: E402
  20: 
  21: 
  22: class FakeAdapter(probe.DebugAdapter):
  23:     name = "fake"
  24: 
  25:     def __init__(self, frames=(), scopes=(), variables=()):
  26:         self.frames = list(frames)
  27:         self.scopes = list(scopes)
  28:         self.variables = list(variables)
  29: 
  30:     def get_stack(self):
  31:         return self.frames
  32: 
  33:     def get_scopes(self, frame_id):
  34:         return self.scopes
  35: 
  36:     def get_variables(self, variables_reference):
  37:         return self.variables
  38: 
  39: 
  40: class ProbeDumpTests(unittest.TestCase):
  41:     def test_null_adapter_is_explicit(self):
  42:         adapter = probe.get_debug_adapter()
  43:         self.assertIsInstance(adapter, probe.NullDebugAdapter)
  44:         with self.assertRaises(probe.DebugAdapterError):
  45:             adapter.start(target="x")
  46: 
  47:     def test_registry(self):
  48:         probe.register_debug_adapter("fake-test", FakeAdapter)
  49:         try:
  50:             self.assertIsInstance(probe.get_debug_adapter("fake-test"), FakeAdapter)
  51:             self.assertIn("fake-test", probe.adapter_names())
  52:         finally:
  53:             probe._ADAPTERS.pop("fake-test", None)
  54:         with self.assertRaises(ValueError):
  55:             probe.get_debug_adapter("nope")
  56: 
  57:     def test_collect_dump_caps_and_marks_truncated(self):
  58:         frames = [
  59:             {"frame_id": i, "name": f"f{i}", "file": "a.py", "line": i}
  60:             for i in range(probe.MAX_FRAMES + 5)
  61:         ]
  62:         scopes = [{"name": "locals", "variables_reference": 1}]
  63:         variables = [
  64:             {"name": f"v{i}", "type": "int", "value": str(i)}
  65:             for i in range(probe.MAX_VARIABLES_PER_SCOPE + 5)
  66:         ]
  67:         dump = probe.collect_dump(
  68:             FakeAdapter(frames, scopes, variables),
  69:             target="game",
  70:             breakpoint={"file": "a.py", "line": 3},
  71:             stopped_reason="exception",
  72:         )
  73:         self.assertEqual(len(dump["stack"]), probe.MAX_FRAMES)
  74:         self.assertEqual(
  75:             len(dump["scopes"][0]["variables"]), probe.MAX_VARIABLES_PER_SCOPE
  76:         )
  77:         self.assertTrue(dump["truncated"])
  78:         probe.validate_dump(dump)
  79: 
  80:     def test_collect_dump_caps_scopes(self):
  81:         scopes = [
  82:             {"name": f"s{i}", "variables_reference": i}
  83:             for i in range(probe.MAX_SCOPES + 5)
  84:         ]
  85:         dump = probe.collect_dump(
  86:             FakeAdapter([{"frame_id": 1, "name": "f", "file": "a.py", "line": 1}], scopes, []),
  87:             target="game",
  88:             breakpoint={},
  89:         )
  90:         self.assertEqual(len(dump["scopes"]), probe.MAX_SCOPES)
  91:         self.assertTrue(dump["truncated"])
  92: 
  93:     def test_validate_dump_rejects_bad_shape(self):
  94:         good = probe.make_dump(
  95:             adapter="fake", target="t", breakpoint={}, stack=[], scopes=[]
  96:         )
  97:         probe.validate_dump(good)
  98:         mutators = {
  99:             "missing field": lambda d: d.pop("stack"),
 100:             "newer version": lambda d: d.update(schema_version=99),
 101:             "wrong type": lambda d: d.update(adapter=1),
 102:             "bool as int": lambda d: d.update(schema_version=True),
 103:             "int as bool": lambda d: d.update(truncated=1),
 104:             "bad frame": lambda d: d.update(stack=[{"name": "no-id"}]),
 105:             "bad scope": lambda d: d.update(scopes=[{"name": "x"}]),
 106:         }
 107:         for label, mutate in mutators.items():
 108:             with self.subTest(label):
 109:                 bad = json.loads(json.dumps(good))
 110:                 mutate(bad)
 111:                 with self.assertRaises(ValueError):
 112:                     probe.validate_dump(bad)
 113: 
 114:     def test_field_limits_are_enforced_on_write_and_read(self):
 115:         dump = probe.make_dump(
 116:             adapter="a" * 500,
 117:             target="t",
 118:             breakpoint={"condition": "c" * 5000},
 119:             stack=[],
 120:             scopes=[],
 121:         )
 122:         self.assertEqual(len(dump["adapter"]), probe.FIELD_LIMITS["adapter"])
 123:         self.assertEqual(
 124:             len(dump["breakpoint"]["condition"]),
 125:             probe.FIELD_LIMITS["breakpoint.condition"],
 126:         )
 127:         probe.validate_dump(dump)
 128:         tampered = json.loads(json.dumps(dump))
 129:         tampered["adapter"] = "a" * (probe.FIELD_LIMITS["adapter"] + 1)
 130:         with self.assertRaises(ValueError):
 131:             probe.validate_dump(tampered)
 132: 
 133:     def test_write_and_load_roundtrip(self):
 134:         with tempfile.TemporaryDirectory() as tmp:
 135:             first = probe.make_dump(
 136:                 adapter="fake", target="t", breakpoint={}, stack=[], scopes=[]
 137:             )
 138:             second = probe.make_dump(
 139:                 adapter="fake", target="t2", breakpoint={}, stack=[], scopes=[]
 140:             )
 141:             path = probe.write_dump(tmp, first)
 142:             probe.write_dump(tmp, second)
 143:             self.assertTrue(path.is_file())
 144:             loaded = probe.load_debug_dumps(tmp)
 145:             self.assertEqual([dump["target"] for dump in loaded], ["t", "t2"])
 146: 
 147:     def test_corrupt_dump_is_ignored(self):
 148:         with tempfile.TemporaryDirectory() as tmp:
 149:             directory = probe.debug_dir(tmp)
 150:             directory.mkdir(parents=True)
 151:             (directory / "dump-1.json").write_text("{not json", encoding="utf-8")
 152:             (directory / "dump-2.json").write_text(
 153:                 json.dumps({"schema_version": probe.DUMP_SCHEMA_VERSION}),
 154:                 encoding="utf-8",
 155:             )
 156:             self.assertEqual(probe.load_debug_dumps(tmp), [])
 157: 
 158:     def test_summarize_is_bounded_and_mentions_top_frame(self):
 159:         dump = probe.make_dump(
 160:             adapter="fake",
 161:             target="game.exe",
 162:             stopped_reason="exception",
 163:             breakpoint={"file": "a.py", "line": 3},
 164:             stack=[{"frame_id": 1, "name": "boom", "file": "a.py", "line": 3}],
 165:             scopes=[
 166:                 {
 167:                     "name": "locals",
 168:                     "variables": [{"name": "x", "type": "int", "value": "1"}],
 169:                 }
 170:             ],
 171:         )
 172:         text = probe.summarize_dump(dump, max_chars=120)
 173:         self.assertLessEqual(len(text), 120)
 174:         self.assertIn("boom", text)
 175: 
 176:     def test_debug_context_is_empty_without_dumps(self):
 177:         with tempfile.TemporaryDirectory() as tmp:
 178:             self.assertEqual(probe.debug_context(tmp), "")
 179: 
 180: 
 181: class DAPClientTests(unittest.TestCase):
 182:     def test_message_roundtrip(self):
 183:         payload = {"seq": 1, "type": "request", "command": "initialize"}
 184:         raw = dap.encode_message(payload)
 185:         self.assertTrue(raw.startswith(b"Content-Length: "))
 186:         self.assertEqual(dap.read_message(io.BytesIO(raw)), payload)
 187: 
 188:     def test_eof_and_malformed_frames(self):
 189:         self.assertIsNone(dap.read_message(io.BytesIO(b"")))
 190:         cases = {
 191:             "missing length": b"X: 1\r\n\r\n{}",
 192:             "bad length": b"Content-Length: nope\r\n\r\n{}",
 193:             "truncated header": b"Content-Length: 3",
 194:             "truncated body": b"Content-Length: 10\r\n\r\n{}",
 195:             "invalid json": b"Content-Length: 4\r\n\r\nnope",
 196:             "not an object": b"Content-Length: 2\r\n\r\n[]",
 197:         }
 198:         for label, raw in cases.items():
 199:             with self.subTest(label), self.assertRaises(dap.DAPError):
 200:                 dap.read_message(io.BytesIO(raw))
 201: 
 202:     def test_dap_start_failure_cleans_up_the_process(self):
 203:         command = [
 204:             sys.executable,
 205:             str(Path(__file__).with_name("fake_dap_adapter.py")),
 206:         ]
 207:         adapter = probe.DAPDebugAdapter(command, timeout=0.3)
 208:         with mock.patch.dict(os.environ, {"FAKE_DAP_SILENT": "1"}):
 209:             with self.assertRaises(dap.DAPError):
 210:                 adapter.start(target="game.py")
 211:         self.assertIsNone(adapter._process)
 212:         self.assertIsNone(adapter._client)
 213: 
 214:     def test_dap_adapter_session(self):
 215:         command = [
 216:             sys.executable,
 217:             str(Path(__file__).with_name("fake_dap_adapter.py")),
 218:         ]
 219:         adapter = probe.DAPDebugAdapter(command, timeout=10)
 220:         try:
 221:             adapter.start(target="game.py")
 222:             adapter.set_breakpoint(file="game.py", line=3)
 223:             stopped = adapter.continue_()
 224:             self.assertEqual(stopped["reason"], "breakpoint")
 225:             dump = probe.collect_dump(
 226:                 adapter,
 227:                 target="game.py",
 228:                 breakpoint={"file": "game.py", "line": 3},
 229:                 stopped_reason=stopped["reason"],
 230:             )
 231:             probe.validate_dump(dump)
 232:             self.assertEqual(dump["stack"][0]["name"], "boom")
 233:             self.assertEqual(dump["scopes"][0]["variables"][0]["value"], "42")
 234:             before = adapter.get_stack()[0]["line"]
 235:             stepped = adapter.step()
 236:             self.assertEqual(stepped["reason"], "step")
 237:             self.assertEqual(adapter.get_stack()[0]["line"], before + 1)
 238:         finally:
 239:             adapter.stop()
 240: 
 241: 
 242: try:
 243:     import debugpy  # noqa: F401
 244: 
 245:     HAS_DEBUGPY = True
 246: except ModuleNotFoundError:
 247:     HAS_DEBUGPY = False
 248: 
 249: requires_debugpy = unittest.skipUnless(HAS_DEBUGPY, "debugpy is required")
 250: 
 251: 
 252: @requires_debugpy
 253: class DebugpyDAPTests(unittest.TestCase):
 254:     """#20: a real debugpy DAP session (not only the fake adapter)."""
 255: 
 256:     def test_exception_breakpoint_reports_stack_and_locals(self):
 257:         with tempfile.TemporaryDirectory() as tmp:
 258:             script = Path(tmp) / "boom.py"
 259:             script.write_text(
 260:                 "def fail(n):\n"
 261:                 "    value = n * 2\n"
 262:                 "    raise ValueError('boom')\n"
 263:                 "\n"
 264:                 "fail(21)\n",
 265:                 encoding="utf-8",
 266:             )
 267:             adapter = probe.DAPDebugAdapter(
 268:                 [sys.executable, "-m", "debugpy.adapter"],
 269:                 launch_args={
 270:                     "program": str(script),
 271:                     "justMyCode": True,
 272:                     "console": "internalConsole",
 273:                 },
 274:                 timeout=30,
 275:             )
 276:             try:
 277:                 adapter.start(target=str(script))
 278:                 adapter.set_breakpoint(exception="uncaught")
 279:                 adapter.continue_()
 280:                 dump = probe.collect_dump(
 281:                     adapter,
 282:                     target=str(script),
 283:                     breakpoint={"exception": "uncaught"},
 284:                     stopped_reason="exception",
 285:                 )
 286:                 probe.validate_dump(dump)
 287:                 self.assertTrue(dump["stack"])
 288:                 names = {
 289:                     var["name"]: var["value"]
 290:                     for scope in dump["scopes"]
 291:                     for var in scope["variables"]
 292:                 }
 293:                 self.assertEqual(names.get("value"), "42")
 294:             finally:
 295:                 adapter.stop()
 296: 
 297: 
 298: class LocateDumpIntegrationTests(unittest.TestCase):
 299:     """#20: locate() must actually quote debug probe dumps in its prompt."""
 300: 
 301:     def test_locate_prompt_includes_debug_dump(self):
 302:         from bugfix_loop import nodes
 303: 
 304:         with tempfile.TemporaryDirectory() as tmp:
 305:             dump = probe.make_dump(
 306:                 adapter="fake",
 307:                 target="game.py",
 308:                 stopped_reason="exception",
 309:                 breakpoint={"file": "a.py", "line": 3},
 310:                 stack=[{"frame_id": 1, "name": "boom", "file": "a.py", "line": 3}],
 311:                 scopes=[
 312:                     {
 313:                         "name": "locals",
 314:                         "variables": [{"name": "hp", "type": "int", "value": "0"}],
 315:                     }
 316:                 ],
 317:             )
 318:             probe.write_dump(tmp, dump)
 319:             captured = {}
 320: 
 321:             class RecordingLLM:
 322:                 def complete(self, system, user, *, json_mode=False):
 323:                     captured["user"] = user
 324:                     return '{"hypothesis": "h", "suspects": ["a.py"]}'
 325: 
 326:             result = nodes.locate(
 327:                 {
 328:                     "repo": tmp,
 329:                     "bug": "crash",
 330:                     "logs": "trace",
   1: """Iteration #15: CDP debug adapter against a real Node inspector.
   2: 
   3: Skipped when node or websocket-client is unavailable.
   4: 
   5:     PYTHONPATH=src python -m unittest tests.test_cdp -v
   6: """
   7: 
   8: from __future__ import annotations
   9: 
  10: import json
  11: import os
  12: import re
  13: import shutil
  14: import subprocess
  15: import sys
  16: import tempfile
  17: import time
  18: import unittest
  19: from pathlib import Path
  20: 
  21: sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
  22: 
  23: from bugfix_loop import cdp, probe  # noqa: E402
  24: 
  25: NODE = shutil.which("node")
  26: 
  27: try:
  28:     import websocket  # noqa: F401
  29: 
  30:     HAS_WEBSOCKET = True
  31: except ModuleNotFoundError:
  32:     HAS_WEBSOCKET = False
  33: 
  34: requires_node = unittest.skipUnless(
  35:     NODE and HAS_WEBSOCKET, "node and websocket-client are required"
  36: )
  37: 
  38: EDGE = next(
  39:     (
  40:         path
  41:         for path in (
  42:             r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
  43:             r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
  44:             r"C:\Program Files\Google\Chrome\Application\chrome.exe",
  45:         )
  46:         if Path(path).is_file()
  47:     ),
  48:     None,
  49: )
  50: 
  51: requires_browser = unittest.skipUnless(
  52:     EDGE and HAS_WEBSOCKET, "a Chromium browser and websocket-client are required"
  53: )
  54: 
  55: 
  56: @requires_browser
  57: class BrowserCDPTests(unittest.TestCase):
  58:     """Real Chromium (Edge/Chrome) CDP session: breakpoint, scopes, step out."""
  59: 
  60:     def test_breakpoint_scopes_and_step_out(self):
  61:         import urllib.request
  62: 
  63:         with tempfile.TemporaryDirectory() as tmp:
  64:             process = subprocess.Popen(
  65:                 [
  66:                     EDGE,
  67:                     "--headless",
  68:                     "--disable-gpu",
  69:                     "--remote-debugging-port=0",
  70:                     f"--user-data-dir={tmp}",
  71:                     "about:blank",
  72:                 ],
  73:                 stdout=subprocess.DEVNULL,
  74:                 stderr=subprocess.PIPE,
  75:                 text=True,
  76:                 encoding="utf-8",
  77:                 errors="replace",
  78:             )
  79:             adapter = None
  80:             try:
  81:                 port = None
  82:                 deadline = time.monotonic() + 20
  83:                 while time.monotonic() < deadline:
  84:                     line = process.stderr.readline()
  85:                     if not line:
  86:                         break
  87:                     match = re.search(r"ws://127\.0\.0\.1:(\d+)/", line)
  88:                     if match:
  89:                         port = int(match.group(1))
  90:                         break
  91:                 self.assertIsNotNone(port, "the browser did not open a debugging port")
  92:                 with urllib.request.urlopen(
  93:                     f"http://127.0.0.1:{port}/json/list", timeout=10
  94:                 ) as response:
  95:                     targets = json.load(response)
  96:                 page = next(t for t in targets if t.get("type") == "page")
  97:                 adapter = cdp.CDPDebugAdapter(timeout=15)
  98:                 adapter.start(target=page["webSocketDebuggerUrl"])
  99:                 adapter.evaluate(
 100:                     "setTimeout(function outer(){ function inner(){ "
 101:                     "var local = 40; debugger; local + 1; } inner(); }, 0)"
 102:                 )
 103:                 adapter.wait_paused()
 104:                 before = adapter.get_stack()
 105:                 variables = {}
 106:                 for scope in adapter.get_scopes(1):
 107:                     for var in adapter.get_variables(scope["variables_reference"]):
 108:                         variables.setdefault(var["name"], var["value"])
 109:                 self.assertEqual(variables.get("local"), "40")
 110:                 adapter.step("out")
 111:                 after = adapter.get_stack()
 112:                 self.assertLess(len(after), len(before))
 113:             finally:
 114:                 if adapter is not None:
 115:                     adapter.stop()
 116:                 process.terminate()
 117:                 try:
 118:                     process.wait(timeout=10)
 119:                 except subprocess.TimeoutExpired:
 120:                     process.kill()
 121:                     process.wait(timeout=5)
 122: 
 123: 
 124: def start_node_inspector(script: Path, timeout: float = 20.0):
 125:     """Spawn ``node --inspect-brk`` and return (process, ws_url)."""
 126:     process = subprocess.Popen(
 127:         [NODE, "--inspect-brk=127.0.0.1:0", str(script)],
 128:         stdout=subprocess.PIPE,
 129:         stderr=subprocess.PIPE,
 130:         text=True,
 131:         encoding="utf-8",
 132:         errors="replace",
 133:     )
 134:     deadline = time.monotonic() + timeout
 135:     lines = []
 136:     while time.monotonic() < deadline:
 137:         line = process.stderr.readline()
 138:         if not line:
 139:             break
 140:         lines.append(line)
 141:         match = re.search(r"ws://\S+", line)
 142:         if match:
 143:             return process, match.group(0)
 144:     process.kill()
 145:     process.wait(timeout=5)
 146:     raise AssertionError("node inspector did not start:\n" + "".join(lines))
 147: 
 148: 
 149: @requires_node
 150: class CDPAdapterTests(unittest.TestCase):
 151:     def test_breakpoint_step_and_variables(self):
 152:         with tempfile.TemporaryDirectory() as tmp:
 153:             script = Path(tmp) / "target.js"
 154:             script.write_text(
 155:                 "const x = 1;\n"
 156:                 "const y = x + 1;\n"
 157:                 "console.log('done', y);\n",
 158:                 encoding="utf-8",
 159:             )
 160:             process, ws_url = start_node_inspector(script)
 161:             adapter = cdp.CDPDebugAdapter(timeout=15, pause_on_start=True)
 162:             try:
 163:                 adapter.start(target=ws_url)
 164:                 adapter.set_breakpoint(file=str(script), line=2)
 165:                 adapter.continue_()
 166:                 dump = probe.collect_dump(
 167:                     adapter,
 168:                     target=str(script),
 169:                     breakpoint={"file": str(script), "line": 2},
 170:                     stopped_reason="breakpoint",
 171:                 )
 172:                 probe.validate_dump(dump)
 173:                 self.assertEqual(dump["stack"][0]["line"], 2)
 174:                 self.assertTrue(
 175:                     dump["stack"][0]["file"].endswith("target.js"),
 176:                     dump["stack"][0]["file"],
 177:                 )
 178:                 names = {
 179:                     var["name"]: var["value"] for var in dump["scopes"][0]["variables"]
 180:                 }
 181:                 self.assertEqual(names.get("x"), "1")
 182:                 adapter.step("next")
 183:                 self.assertEqual(adapter.get_stack()[0]["line"], 3)
 184:             finally:
 185:                 adapter.stop()
 186:                 try:
 187:                     process.wait(timeout=10)
 188:                 except subprocess.TimeoutExpired:
 189:                     process.kill()
 190:                     process.wait(timeout=5)
 191: 
 192:     def test_send_before_connect_is_refused(self):
 193:         with self.assertRaises(cdp.CDPError):
 194:             cdp.CDPClient("ws://127.0.0.1:1").send("Debugger.enable")
 195: 
 196:     def test_connection_refused_names_the_endpoint(self):
 197:         import socket
 198: 
 199:         server = socket.socket()
 200:         server.bind(("127.0.0.1", 0))
 201:         server.listen(1)
 202:         port = server.getsockname()[1]
 203:         try:
 204:             with self.assertRaises(cdp.CDPError) as raised:
 205:                 cdp.CDPClient(f"ws://127.0.0.1:{port}/x", timeout=1).connect()
 206:         finally:
 207:             server.close()
 208:         self.assertIn(str(port), str(raised.exception))
 209: 
 210:     def test_unknown_step_kind_is_rejected(self):
 211:         adapter = cdp.CDPDebugAdapter()
 212:         adapter._client = object()  # bypass the connection for this check
 213:         with self.assertRaises(ValueError):
 214:             adapter.step("sideways")
 215: 
 216: 
 217: if __name__ == "__main__":
 218:     unittest.main()
 219: 
 220: 
 221: 
 222: 
 223: 
 224: 
 225: 
 226: 
 227: 
 228: 
 229: 
 230: 
 231: 
 232: 
 233: 
 234: 
 235: 
 236: 
 237: 
 238: 
 239: 
 240: 
 241: 
 242: 
 243: 
 244: 
 245: 
 246: 
 247: 
 248: 
 249: 
 250: 
 251: 
 252: 
 253: 
 254: 
 255: 
 256: 
 257: 
 258: 
 259: 
 260: 

 succeeded in 237ms:
   1: """Minimal Debug Adapter Protocol (DAP) client.
   2: 
   3: DAP is JSON over a byte stream framed with ``Content-Length`` headers.
   4: The client is transport-agnostic: it reads and writes binary file objects,
   5: so a subprocess' pipes (real adapters such as debugpy) and in-memory
   6: buffers (tests) work the same way.
   7: 
   8: Only the client side is implemented here; the adapter class that maps DAP
   9: onto the probe interface lives in :mod:`bugfix_loop.probe`.
  10: """
  11: 
  12: from __future__ import annotations
  13: 
  14: import json
  15: import threading
  16: import time
  17: 
  18: 
  19: class DAPError(RuntimeError):
  20:     """The adapter sent garbage, failed a request, or stopped responding."""
  21: 
  22: 
  23: def encode_message(payload: dict) -> bytes:
  24:     """Frame one DAP message with its ``Content-Length`` header."""
  25:     body = json.dumps(payload).encode("utf-8")
  26:     return b"Content-Length: " + str(len(body)).encode("ascii") + b"\r\n\r\n" + body
  27: 
  28: 
  29: def read_message(stream) -> dict | None:
  30:     """Read one framed message from a binary stream.
  31: 
  32:     Returns ``None`` on a clean EOF, raises :class:`DAPError` on a malformed
  33:     header, a truncated body or a non-object JSON payload.
  34:     """
  35:     headers: dict[str, str] = {}
  36:     started = False
  37:     while True:
  38:         line = stream.readline()
  39:         if not line:
  40:             if started:
  41:                 raise DAPError("DAP stream ended in the middle of a header")
  42:             return None
  43:         if line in (b"\r\n", b"\n"):
  44:             break
  45:         started = True
  46:         try:
  47:             name, _, value = line.decode("ascii").partition(":")
  48:         except UnicodeDecodeError as exc:
  49:             raise DAPError(f"non-ASCII DAP header: {line!r}") from exc
  50:         headers[name.strip().lower()] = value.strip()
  51:     length = headers.get("content-length")
  52:     if length is None:
  53:         raise DAPError(f"DAP message without Content-Length header: {headers}")
  54:     try:
  55:         size = int(length)
  56:     except ValueError:
  57:         raise DAPError(f"invalid Content-Length: {length!r}") from None
  58:     if size < 0:
  59:         raise DAPError(f"invalid Content-Length: {length!r}")
  60:     body = stream.read(size)
  61:     while len(body) < size:
  62:         chunk = stream.read(size - len(body))
  63:         if not chunk:
  64:             raise DAPError("DAP stream ended in the middle of a message")
  65:         body += chunk
  66:     try:
  67:         message = json.loads(body.decode("utf-8"))
  68:     except (UnicodeDecodeError, json.JSONDecodeError) as exc:
  69:         raise DAPError(f"invalid DAP payload: {exc}") from exc
  70:     if not isinstance(message, dict):
  71:         raise DAPError(f"DAP payload is not a JSON object: {message!r}")
  72:     return message
  73: 
  74: 
  75: class DAPClient:
  76:     """Synchronous request/response client over a background reader thread.
  77: 
  78:     ``reader`` and ``writer`` are binary file objects (e.g.
  79:     ``process.stdout`` / ``process.stdin``).  Responses are matched by
  80:     ``request_seq``; events are queued and consumed by :meth:`wait_event`.
  81:     """
  82: 
  83:     def __init__(self, reader, writer, *, timeout: float = 10.0):
  84:         self._reader = reader
  85:         self._writer = writer
  86:         self.timeout = timeout
  87:         self._seq = 0
  88:         self._condition = threading.Condition()
  89:         self._responses: dict[int, dict] = {}
  90:         self._events: list[dict] = []
  91:         self._closed = False
  92:         self._error: BaseException | None = None
  93:         self._thread = threading.Thread(target=self._read_loop, daemon=True)
  94: 
  95:     # -- plumbing -------------------------------------------------------
  96: 
  97:     def start(self) -> None:
  98:         self._thread.start()
  99: 
 100:     def _read_loop(self) -> None:
 101:         try:
 102:             while True:
 103:                 message = read_message(self._reader)
 104:                 if message is None:
 105:                     break
 106:                 with self._condition:
 107:                     kind = message.get("type")
 108:                     if kind == "response":
 109:                         self._responses[message.get("request_seq")] = message
 110:                     elif kind == "event":
 111:                         self._events.append(message)
 112:                     self._condition.notify_all()
 113:         except BaseException as exc:  # noqa: BLE001 - surfaced to requesters
 114:             with self._condition:
 115:                 self._error = exc
 116:                 self._condition.notify_all()
 117:         finally:
 118:             with self._condition:
 119:                 self._closed = True
 120:                 self._condition.notify_all()
 121: 
 122:     def _deadline_error(self, what: str, timeout: float) -> DAPError:
 123:         if self._error is not None:
 124:             return DAPError(f"DAP reader failed: {self._error}")
 125:         if self._closed:
 126:             return DAPError(f"DAP connection closed while waiting for {what}")
 127:         return DAPError(f"timeout after {timeout:g}s waiting for {what}")
 128: 
 129:     def send_request(
 130:         self,
 131:         command: str,
 132:         arguments: dict | None = None,
 133:         *,
 134:         timeout: float | None = None,
 135:         wait: bool = True,
 136:     ) -> dict | None:
 137:         """Send one request and return the full (successful) response.
 138: 
 139:         With ``wait=False`` the request is only written; the response is
 140:         stored for a later ``send_request`` that waits (or never consumed).
 141:         Some adapters (debugpy) answer ``launch`` only after
 142:         ``configurationDone``, so blocking on it would deadlock.
 143:         """
 144:         timeout = self.timeout if timeout is None else timeout
 145:         with self._condition:
 146:             self._seq += 1
 147:             seq = self._seq
 148:             message = {"seq": seq, "type": "request", "command": command}
 149:             if arguments:
 150:                 message["arguments"] = arguments
 151:             try:
 152:                 self._writer.write(encode_message(message))
 153:                 self._writer.flush()
 154:             except OSError as exc:
 155:                 raise DAPError(f"cannot write DAP request {command!r}: {exc}") from exc
 156:             if not wait:
 157:                 return None
 158:             deadline = time.monotonic() + timeout
 159:             while seq not in self._responses:
 160:                 remaining = deadline - time.monotonic()
 161:                 if remaining <= 0 or self._closed or self._error is not None:
 162:                     raise self._deadline_error(f"DAP response to {command!r}", timeout)
 163:                 self._condition.wait(remaining)
 164:             response = self._responses.pop(seq)
 165:         if not response.get("success", False):
 166:             raise DAPError(
 167:                 f"DAP request {command!r} failed: "
 168:                 f"{response.get('message') or response.get('body') or response}"
 169:             )
 170:         return response
 171: 
 172:     def wait_event(self, event_name: str, *, timeout: float | None = None) -> dict:
 173:         """Wait for (and consume) the next event named ``event_name``."""
 174:         timeout = self.timeout if timeout is None else timeout
 175:         deadline = time.monotonic() + timeout
 176:         with self._condition:
 177:             while True:
 178:                 for index, event in enumerate(self._events):
 179:                     if event.get("event") == event_name:
 180:                         return self._events.pop(index)
 181:                 remaining = deadline - time.monotonic()
 182:                 if remaining <= 0 or self._closed or self._error is not None:
 183:                     raise self._deadline_error(f"DAP event {event_name!r}", timeout)
 184:                 self._condition.wait(remaining)
 185: 
 186:     # -- protocol helpers ----------------------------------------------
 187: 
 188:     def initialize(self, *, adapter_id: str = "bugfix-loop", **capabilities) -> dict:
 189:         return self.send_request(
 190:             "initialize",
 191:             {
 192:                 "clientID": "bugfix-loop",
 193:                 "clientName": "bugfix-loop",
 194:                 "adapterID": adapter_id,
 195:                 "linesStartAt1": True,
 196:                 "columnsStartAt1": True,
 197:                 "pathFormat": "path",
 198:                 **capabilities,
 199:             },
 200:         )
 201: 
 202:     def launch(self, arguments: dict, *, wait: bool = True) -> dict | None:
 203:         return self.send_request("launch", arguments, wait=wait)
 204: 
 205:     def attach(self, arguments: dict, *, wait: bool = True) -> dict | None:
 206:         return self.send_request("attach", arguments, wait=wait)
 207: 
 208:     def set_breakpoints(self, source: str, breakpoints: list[dict]) -> dict:
 209:         return self.send_request(
 210:             "setBreakpoints",
 211:             {"source": {"path": source}, "breakpoints": breakpoints},
 212:         ).get("body", {})
 213: 
 214:     def set_exception_breakpoints(self, filters: list[str]) -> dict:
 215:         return self.send_request("setExceptionBreakpoints", {"filters": filters})
 216: 
 217:     def configuration_done(self) -> dict:
 218:         return self.send_request("configurationDone")
 219: 
 220:     def continue_(self, thread_id: int) -> dict:
 221:         return self.send_request("continue", {"threadId": thread_id}).get("body", {})
 222: 
 223:     def next_(self, thread_id: int) -> dict:
 224:         return self.send_request("next", {"threadId": thread_id})
 225: 
 226:     def step_in(self, thread_id: int) -> dict:
 227:         return self.send_request("stepIn", {"threadId": thread_id})
 228: 
 229:     def step_out(self, thread_id: int) -> dict:
 230:         return self.send_request("stepOut", {"threadId": thread_id})
 231: 
 232:     def stack_trace(self, thread_id: int) -> dict:
 233:         return self.send_request("stackTrace", {"threadId": thread_id}).get("body", {})
 234: 
 235:     def scopes(self, frame_id: int) -> dict:
 236:         return self.send_request("scopes", {"frameId": frame_id}).get("body", {})
 237: 
 238:     def variables(self, variables_reference: int) -> dict:
 239:         return self.send_request(
 240:             "variables", {"variablesReference": variables_reference}
 241:         ).get("body", {})
 242: 
 243:     def disconnect(
 244:         self, *, terminate_debuggee: bool = True, timeout: float | None = None
 245:     ) -> dict:
 246:         try:
 247:             return self.send_request(
 248:                 "disconnect",
 249:                 {"terminateDebuggee": terminate_debuggee},
 250:                 timeout=timeout,
 251:             )
 252:         except (DAPError, OSError):
 253:             return {}
 254: 
 255:     def join(self, timeout: float = 2.0) -> bool:

 succeeded in 229ms:
   1: """Chrome DevTools Protocol (CDP) client and debug adapter.
   2: 
   3: CDP is JSON-RPC over a WebSocket: this module uses the optional
   4: ``websocket-client`` dependency (``pip install -e ".[cdp]"``).  It drives
   5: Node's inspector (``node --inspect-brk``) and Chromium-based browsers
   6: equally -- both speak the same protocol.
   7: 
   8: The adapter maps CDP onto the probe interface: ``Debugger.paused`` events
   9: provide the call stack, scope chain and (through ``Runtime.getProperties``)
  10: variables.
  11: """
  12: 
  13: from __future__ import annotations
  14: 
  15: import json
  16: import threading
  17: import time
  18: 
  19: from .probe import DebugAdapter, DebugAdapterError, register_debug_adapter
  20: 
  21: 
  22: class CDPError(DebugAdapterError):
  23:     """The endpoint refused the connection or answered with an error."""
  24: 
  25: 
  26: def _require_websocket():
  27:     try:
  28:         import websocket
  29:     except ModuleNotFoundError:  # pragma: no cover - depends on the environment
  30:         raise CDPError(
  31:             'websocket-client is required for CDP support: pip install -e ".[cdp]"'
  32:         ) from None
  33:     return websocket
  34: 
  35: 
  36: class CDPClient:
  37:     """Synchronous CDP client: requests by id, events queued for later.
  38: 
  39:     Calls are serialised by one lock: concurrent callers take turns instead of
  40:     stealing each other's WebSocket frames.  There is no concurrent I/O.
  41:     """
  42: 
  43:     def __init__(self, ws_url: str, *, timeout: float = 10.0):
  44:         self.ws_url = ws_url
  45:         self.timeout = timeout
  46:         self._ws = None
  47:         self._seq = 0
  48:         self._events: list[dict] = []
  49:         self._lock = threading.RLock()
  50: 
  51:     def connect(self) -> None:
  52:         websocket = _require_websocket()
  53:         with self._lock:
  54:             try:
  55:                 self._ws = websocket.create_connection(self.ws_url, timeout=self.timeout)
  56:             except (OSError, websocket.WebSocketException) as exc:
  57:                 raise CDPError(
  58:                     f"cannot connect to CDP endpoint {self.ws_url}: {exc}"
  59:                 ) from exc
  60: 
  61:     def close(self) -> None:
  62:         with self._lock:
  63:             if self._ws is not None:
  64:                 try:
  65:                     self._ws.close()
  66:                 except OSError:
  67:                     pass
  68:                 self._ws = None
  69: 
  70:     def _recv(self, deadline: float, what: str) -> dict:
  71:         if self._ws is None:
  72:             raise CDPError("CDP client is not connected")
  73:         remaining = deadline - time.monotonic()
  74:         if remaining <= 0:
  75:             raise CDPError(f"timeout waiting for {what}")
  76:         websocket = _require_websocket()
  77:         try:
  78:             self._ws.settimeout(remaining)
  79:             raw = self._ws.recv()
  80:         except websocket.WebSocketTimeoutException:
  81:             raise CDPError(f"timeout waiting for {what}") from None
  82:         except (OSError, websocket.WebSocketException) as exc:
  83:             raise CDPError(f"CDP connection failed while waiting for {what}: {exc}") from exc
  84:         try:
  85:             message = json.loads(raw)
  86:         except json.JSONDecodeError as exc:
  87:             raise CDPError(f"invalid CDP payload: {exc}") from exc
  88:         if not isinstance(message, dict):
  89:             raise CDPError(f"CDP payload is not a JSON object: {message!r}")
  90:         return message
  91: 
  92:     def send(self, method: str, params: dict | None = None, *, timeout: float | None = None) -> dict:
  93:         """Send one command and return its ``result`` (events are queued)."""
  94:         with self._lock:
  95:             if self._ws is None:
  96:                 raise CDPError("CDP client is not connected")
  97:             self._seq += 1
  98:             seq = self._seq
  99:             # The deadline covers the write as well as the response.
 100:             deadline = time.monotonic() + (self.timeout if timeout is None else timeout)
 101:             remaining = deadline - time.monotonic()
 102:             if remaining <= 0:
 103:                 raise CDPError(f"timeout waiting for CDP response to {method!r}")
 104:             websocket = _require_websocket()
 105:             try:
 106:                 self._ws.settimeout(remaining)  # also bounds a blocking write
 107:                 self._ws.send(
 108:                     json.dumps({"id": seq, "method": method, "params": params or {}})
 109:                 )
 110:             except websocket.WebSocketTimeoutException:
 111:                 raise CDPError(
 112:                     f"timeout waiting for CDP response to {method!r}"
 113:                 ) from None
 114:             except (OSError, websocket.WebSocketException) as exc:
 115:                 raise CDPError(f"cannot send CDP command {method!r}: {exc}") from exc
 116:             while True:
 117:                 message = self._recv(deadline, f"CDP response to {method!r}")
 118:                 if message.get("id") == seq:
 119:                     if "error" in message:
 120:                         raise CDPError(f"CDP command {method!r} failed: {message['error']}")
 121:                     return message.get("result") or {}
 122:                 if "method" in message:
 123:                     self._events.append(message)
 124: 
 125:     def wait_event(self, method: str, *, timeout: float | None = None) -> dict:
 126:         """Wait for (and consume) the next event named ``method``."""
 127:         with self._lock:
 128:             deadline = time.monotonic() + (
 129:                 self.timeout if timeout is None else timeout
 130:             )
 131:             while True:
 132:                 for index, event in enumerate(self._events):
 133:                     if event.get("method") == method:
 134:                         return self._events.pop(index)
 135:                 message = self._recv(deadline, f"CDP event {method!r}")
 136:                 if "method" in message:
 137:                     self._events.append(message)
 138: 
 139:     def pop_event(self, method: str) -> dict | None:
 140:         """Consume an already-received event without waiting."""
 141:         with self._lock:
 142:             for index, event in enumerate(self._events):
 143:                 if event.get("method") == method:
 144:                     return self._events.pop(index)
 145:             return None
 146: 
 147: 
 148: class CDPDebugAdapter(DebugAdapter):
 149:     """Debug adapter for any CDP endpoint (Node inspector, Chrome, Edge...).
 150: 
 151:     ``target`` is the WebSocket URL.  ``pause_on_start`` consumes the initial
 152:     ``Debugger.paused`` that ``--inspect-brk``-style targets emit.
 153:     """
 154: 
 155:     name = "cdp"
 156: 
 157:     def __init__(self, *, timeout: float = 10.0, pause_on_start: bool = False):
 158:         self.timeout = timeout
 159:         self.pause_on_start = pause_on_start
 160:         self._client: CDPClient | None = None
 161:         self._paused: dict = {}
 162:         self._scope_objects: dict[int, str] = {}
 163:         self._next_scope_ref = 1
 164:         self._script_urls: dict[str, str] = {}
 165:         self._released = False
 166:         self._pending_breakpoints: list[dict] = []
 167: 
 168:     def _require_client(self) -> CDPClient:
 169:         if self._client is None:
 170:             raise DebugAdapterError("CDP adapter is not started; call start() first")
 171:         return self._client
 172: 
 173:     def start(self, *, target: str) -> None:
 174:         if self._client is not None:
 175:             raise DebugAdapterError("CDP adapter is already started")
 176:         self._client = CDPClient(target, timeout=self.timeout)
 177:         self._client.connect()
 178:         self._client.send("Debugger.enable")
 179:         self._client.send("Runtime.enable")
 180:         # ``Runtime.runIfWaitingForDebugger`` is deliberately NOT sent here:
 181:         # a --inspect-brk target must stay parked until breakpoints are set.
 182:         self._released = False
 183:         self._drain_scripts()
 184: 
 185:     def _drain_scripts(self) -> None:
 186:         """Collect Debugger.scriptParsed events: scriptId -> url."""
 187:         if self._client is None:
 188:             return
 189:         while True:
 190:             event = self._client.pop_event("Debugger.scriptParsed")
 191:             if event is None:
 192:                 return
 193:             params = event.get("params") or {}
 194:             script_id = params.get("scriptId")
 195:             url = params.get("url")
 196:             if script_id is not None and url:
 197:                 self._script_urls[str(script_id)] = url
 198: 
 199:     @staticmethod
 200:     def _normalise(url_or_path: str) -> str:
 201:         from urllib.parse import unquote
 202: 
 203:         text = url_or_path.strip()
 204:         if text.startswith("file://"):
 205:             text = unquote(text[len("file://"):])
 206:         return text.replace("\\", "/").lower()
 207: 
 208:     def _resolve_url(self, file: str) -> str | None:
 209:         """Map a source path to the exact script URL the target reported.
 210: 
 211:         Exact matches win; otherwise the path-suffix match is used.  An
 212:         ambiguous match fails closed.  ``None`` means nothing matched yet.
 213:         """
 214:         self._drain_scripts()
 215:         wanted = self._normalise(file)
 216:         exact: list[str] = []
 217:         suffix: list[str] = []
 218:         for url in self._script_urls.values():
 219:             normalised = self._normalise(url)
 220:             if normalised == wanted:
 221:                 exact.append(url)
 222:             elif normalised.endswith("/" + wanted.lstrip("/")):
 223:                 suffix.append(url)
 224:         candidates = exact or suffix
 225:         unique = sorted(set(candidates))
 226:         if len(unique) > 1:
 227:             raise DebugAdapterError(
 228:                 f"ambiguous script URL for {file!r}: {unique}"
 229:             )
 230:         return unique[0] if unique else None
 231: 
 232:     def set_breakpoint(
 233:         self,
 234:         *,
 235:         file: str | None = None,
 236:         line: int | None = None,
 237:         exception: str | None = None,
 238:         condition: str | None = None,
 239:     ) -> None:
 240:         client = self._require_client()
 241:         if exception:
 242:             state = "uncaught" if exception in ("uncaught", "exception") else exception
 243:             client.send("Debugger.setPauseOnExceptions", {"state": state})
 244:             return
 245:         if not file or line is None:
 246:             raise DebugAdapterError("a CDP breakpoint needs both file and line")
 247:         url = self._resolve_url(file)
 248:         if url is None:
 249:             # No parsed script matches (yet): a --inspect-brk target is parked
 250:             # before loading its scripts, so defer until continue_() releases it.
 251:             self._pending_breakpoints.append(
 252:                 {"file": file, "line": int(line), "condition": condition or ""}
 253:             )
 254:             return
 255:         self._apply_breakpoint(url, int(line), condition or "")
 256: 
 257:     def _apply_breakpoint(self, url: str, line: int, condition: str) -> None:
 258:         result = self._require_client().send(
 259:             "Debugger.setBreakpointByUrl",
 260:             {
 261:                 "url": url,
 262:                 "lineNumber": line - 1,  # CDP is 0-based
 263:                 "condition": condition,
 264:             },
 265:         )
 266:         if not result.get("breakpointId"):
 267:             raise DebugAdapterError(f"CDP adapter rejected the breakpoint at {url}:{line}")
 268: 
 269:     def _wait_paused(self) -> dict:
 270:         event = self._require_client().wait_event("Debugger.paused")
 271:         self._paused = event.get("params") or {}
 272:         # Scope references belong to one pause: stale objectIds are refused
 273:         # instead of being queried after the target resumed.
 274:         self._scope_objects = {}
 275:         return {
 276:             "reason": self._paused.get("reason", ""),
 277:             "threadId": 1,
 278:         }
 279: 
 280:     def wait_paused(self) -> dict:
 281:         """Wait for the next ``Debugger.paused`` event (no resume sent)."""
 282:         return self._wait_paused()
 283: 
 284:     def evaluate(self, expression: str) -> dict:
 285:         """Evaluate JavaScript in the target (returns the CDP result)."""
 286:         return self._require_client().send(
 287:             "Runtime.evaluate",
 288:             {"expression": expression, "returnByValue": True},
 289:         )
 290: 
 291:     def _release(self) -> None:
 292:         if self._released:
 293:             return
 294:         self._require_client().send("Runtime.runIfWaitingForDebugger")
 295:         self._released = True
 296:         if self.pause_on_start:
 297:             self._wait_paused()  # consume the startup break
 298: 
 299:     def continue_(self) -> dict:
 300:         self._release()
 301:         # Deferred breakpoints can be resolved now that the target has
 302:         # loaded its scripts (the startup pause is consumed by _release).
 303:         for pending in self._pending_breakpoints:
 304:             self._apply_breakpoint(
 305:                 self._resolve_url(pending["file"]) or pending["file"],
 306:                 pending["line"],
 307:                 pending["condition"],
 308:             )
 309:         self._pending_breakpoints = []
 310:         self._require_client().send("Debugger.resume")
 311:         return self._wait_paused()
 312: 
 313:     def step(self, kind: str = "next") -> dict:
 314:         methods = {
 315:             "next": "Debugger.stepOver",
 316:             "in": "Debugger.stepInto",
 317:             "out": "Debugger.stepOut",
 318:         }
 319:         try:
 320:             method = methods[kind]
 321:         except KeyError:
 322:             raise ValueError(f"unknown step kind: {kind!r} (expected next/in/out)") from None
 323:         if not self._paused:
 324:             raise DebugAdapterError("not paused; cannot step")
 325:         self._require_client().send(method)
 326:         return self._wait_paused()
 327: 
 328:     def _frame(self, frame_id: int) -> dict:
 329:         frames = self._paused.get("callFrames") or []
 330:         if not 1 <= frame_id <= len(frames):
 331:             raise DebugAdapterError(f"unknown frame id: {frame_id} (have {len(frames)})")
 332:         return frames[frame_id - 1]
 333: 
 334:     def get_stack(self) -> list[dict]:
 335:         frames = []
 336:         for index, frame in enumerate(self._paused.get("callFrames") or []):
 337:             location = frame.get("location") or {}
 338:             frames.append(
 339:                 {
 340:                     "frame_id": index + 1,
 341:                     "name": frame.get("functionName") or "<anonymous>",
 342:                     "file": frame.get("url")
 343:                     or self._script_urls.get(str(location.get("scriptId")), ""),
 344:                     "line": (location.get("lineNumber") or 0) + 1,
 345:                 }
 346:             )
 347:         return frames
 348: 
 349:     def get_scopes(self, frame_id: int) -> list[dict]:
 350:         frame = self._frame(frame_id)
 351:         scopes = []
 352:         for scope in frame.get("scopeChain") or []:
 353:             object_id = (scope.get("object") or {}).get("objectId")
 354:             if not object_id:
 355:                 scopes.append({"name": scope.get("type"), "variables_reference": 0})
 356:                 continue
 357:             reference = self._next_scope_ref
 358:             self._next_scope_ref += 1
 359:             self._scope_objects[reference] = object_id
 360:             scopes.append({"name": scope.get("type"), "variables_reference": reference})

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/probe.py'; "'$a=Get-Content $p; for($i=559;$i -le 620;$i++){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] }; $p='"'src/bugfix_loop/cdp.py'; "'$a=Get-Content $p; for($i=35;$i -le 340;$i++){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] };' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 186ms:
 559:     def stop(self) -> None:
 560:         client, process = self._client, self._process
 561:         self._client = None
 562:         self._process = None
 563:         self._configured = False
 564:         self._thread_id = None
 565:         self._stopped = {}
 566:         if client is not None:
 567:             client.disconnect(terminate_debuggee=True, timeout=2.0)
 568:         if process is not None:
 569:             try:
 570:                 process.terminate()
 571:                 process.wait(timeout=5)
 572:             except Exception:  # noqa: BLE001 - best effort cleanup
 573:                 try:
 574:                     process.kill()
 575:                     process.wait(timeout=5)
 576:                 except Exception:  # noqa: BLE001
 577:                     pass
 578:             for stream in (process.stdin, process.stdout):
 579:                 try:
 580:                     if stream is not None:
 581:                         stream.close()
 582:                 except OSError:
 583:                     pass
 584:         if client is not None:
 585:             client.join(timeout=2)
 586: 
 587: 
 588: register_debug_adapter("dap", DAPDebugAdapter)
 589: 
 590: 
 591: # --------------------------------------------------------------------------- #
 592: # IDE (VS Code) configuration generation
 593: # --------------------------------------------------------------------------- #
 594: 
 595: #: Per-adapter launch configuration templates.
 596: _LAUNCH_TEMPLATES = {
 597:     "null": [
 598:         {
 599:             "name": "bugfix-loop: attach (manual)",
 600:             "type": "node",
 601:             "request": "attach",
 602:             "port": 9229,
 603:         }
 604:     ],
 605:     "dap-python": [
 606:         {
 607:             "name": "bugfix-loop: Python",
 608:             "type": "debugpy",
 609:             "request": "launch",
 610:             "program": "${file}",
 611:             "console": "integratedTerminal",
 612:         }
 613:     ],
 614:     "cdp-browser": [
 615:         {
 616:             "name": "bugfix-loop: Browser",
 617:             "type": "chrome",
 618:             "request": "launch",
 619:             "url": "http://localhost:8080",
 620:         }
  35: 
  36: class CDPClient:
  37:     """Synchronous CDP client: requests by id, events queued for later.
  38: 
  39:     Calls are serialised by one lock: concurrent callers take turns instead of
  40:     stealing each other's WebSocket frames.  There is no concurrent I/O.
  41:     """
  42: 
  43:     def __init__(self, ws_url: str, *, timeout: float = 10.0):
  44:         self.ws_url = ws_url
  45:         self.timeout = timeout
  46:         self._ws = None
  47:         self._seq = 0
  48:         self._events: list[dict] = []
  49:         self._lock = threading.RLock()
  50: 
  51:     def connect(self) -> None:
  52:         websocket = _require_websocket()
  53:         with self._lock:
  54:             try:
  55:                 self._ws = websocket.create_connection(self.ws_url, timeout=self.timeout)
  56:             except (OSError, websocket.WebSocketException) as exc:
  57:                 raise CDPError(
  58:                     f"cannot connect to CDP endpoint {self.ws_url}: {exc}"
  59:                 ) from exc
  60: 
  61:     def close(self) -> None:
  62:         with self._lock:
  63:             if self._ws is not None:
  64:                 try:
  65:                     self._ws.close()
  66:                 except OSError:
  67:                     pass
  68:                 self._ws = None
  69: 
  70:     def _recv(self, deadline: float, what: str) -> dict:
  71:         if self._ws is None:
  72:             raise CDPError("CDP client is not connected")
  73:         remaining = deadline - time.monotonic()
  74:         if remaining <= 0:
  75:             raise CDPError(f"timeout waiting for {what}")
  76:         websocket = _require_websocket()
  77:         try:
  78:             self._ws.settimeout(remaining)
  79:             raw = self._ws.recv()
  80:         except websocket.WebSocketTimeoutException:
  81:             raise CDPError(f"timeout waiting for {what}") from None
  82:         except (OSError, websocket.WebSocketException) as exc:
  83:             raise CDPError(f"CDP connection failed while waiting for {what}: {exc}") from exc
  84:         try:
  85:             message = json.loads(raw)
  86:         except json.JSONDecodeError as exc:
  87:             raise CDPError(f"invalid CDP payload: {exc}") from exc
  88:         if not isinstance(message, dict):
  89:             raise CDPError(f"CDP payload is not a JSON object: {message!r}")
  90:         return message
  91: 
  92:     def send(self, method: str, params: dict | None = None, *, timeout: float | None = None) -> dict:
  93:         """Send one command and return its ``result`` (events are queued)."""
  94:         with self._lock:
  95:             if self._ws is None:
  96:                 raise CDPError("CDP client is not connected")
  97:             self._seq += 1
  98:             seq = self._seq
  99:             # The deadline covers the write as well as the response.
 100:             deadline = time.monotonic() + (self.timeout if timeout is None else timeout)
 101:             remaining = deadline - time.monotonic()
 102:             if remaining <= 0:
 103:                 raise CDPError(f"timeout waiting for CDP response to {method!r}")
 104:             websocket = _require_websocket()
 105:             try:
 106:                 self._ws.settimeout(remaining)  # also bounds a blocking write
 107:                 self._ws.send(
 108:                     json.dumps({"id": seq, "method": method, "params": params or {}})
 109:                 )
 110:             except websocket.WebSocketTimeoutException:
 111:                 raise CDPError(
 112:                     f"timeout waiting for CDP response to {method!r}"
 113:                 ) from None
 114:             except (OSError, websocket.WebSocketException) as exc:
 115:                 raise CDPError(f"cannot send CDP command {method!r}: {exc}") from exc
 116:             while True:
 117:                 message = self._recv(deadline, f"CDP response to {method!r}")
 118:                 if message.get("id") == seq:
 119:                     if "error" in message:
 120:                         raise CDPError(f"CDP command {method!r} failed: {message['error']}")
 121:                     return message.get("result") or {}
 122:                 if "method" in message:
 123:                     self._events.append(message)
 124: 
 125:     def wait_event(self, method: str, *, timeout: float | None = None) -> dict:
 126:         """Wait for (and consume) the next event named ``method``."""
 127:         with self._lock:
 128:             deadline = time.monotonic() + (
 129:                 self.timeout if timeout is None else timeout
 130:             )
 131:             while True:
 132:                 for index, event in enumerate(self._events):
 133:                     if event.get("method") == method:
 134:                         return self._events.pop(index)
 135:                 message = self._recv(deadline, f"CDP event {method!r}")
 136:                 if "method" in message:
 137:                     self._events.append(message)
 138: 
 139:     def pop_event(self, method: str) -> dict | None:
 140:         """Consume an already-received event without waiting."""
 141:         with self._lock:
 142:             for index, event in enumerate(self._events):
 143:                 if event.get("method") == method:
 144:                     return self._events.pop(index)
 145:             return None
 146: 
 147: 
 148: class CDPDebugAdapter(DebugAdapter):
 149:     """Debug adapter for any CDP endpoint (Node inspector, Chrome, Edge...).
 150: 
 151:     ``target`` is the WebSocket URL.  ``pause_on_start`` consumes the initial
 152:     ``Debugger.paused`` that ``--inspect-brk``-style targets emit.
 153:     """
 154: 
 155:     name = "cdp"
 156: 
 157:     def __init__(self, *, timeout: float = 10.0, pause_on_start: bool = False):
 158:         self.timeout = timeout
 159:         self.pause_on_start = pause_on_start
 160:         self._client: CDPClient | None = None
 161:         self._paused: dict = {}
 162:         self._scope_objects: dict[int, str] = {}
 163:         self._next_scope_ref = 1
 164:         self._script_urls: dict[str, str] = {}
 165:         self._released = False
 166:         self._pending_breakpoints: list[dict] = []
 167: 
 168:     def _require_client(self) -> CDPClient:
 169:         if self._client is None:
 170:             raise DebugAdapterError("CDP adapter is not started; call start() first")
 171:         return self._client
 172: 
 173:     def start(self, *, target: str) -> None:
 174:         if self._client is not None:
 175:             raise DebugAdapterError("CDP adapter is already started")
 176:         self._client = CDPClient(target, timeout=self.timeout)
 177:         self._client.connect()
 178:         self._client.send("Debugger.enable")
 179:         self._client.send("Runtime.enable")
 180:         # ``Runtime.runIfWaitingForDebugger`` is deliberately NOT sent here:
 181:         # a --inspect-brk target must stay parked until breakpoints are set.
 182:         self._released = False
 183:         self._drain_scripts()
 184: 
 185:     def _drain_scripts(self) -> None:
 186:         """Collect Debugger.scriptParsed events: scriptId -> url."""
 187:         if self._client is None:
 188:             return
 189:         while True:
 190:             event = self._client.pop_event("Debugger.scriptParsed")
 191:             if event is None:
 192:                 return
 193:             params = event.get("params") or {}
 194:             script_id = params.get("scriptId")
 195:             url = params.get("url")
 196:             if script_id is not None and url:
 197:                 self._script_urls[str(script_id)] = url
 198: 
 199:     @staticmethod
 200:     def _normalise(url_or_path: str) -> str:
 201:         from urllib.parse import unquote
 202: 
 203:         text = url_or_path.strip()
 204:         if text.startswith("file://"):
 205:             text = unquote(text[len("file://"):])
 206:         return text.replace("\\", "/").lower()
 207: 
 208:     def _resolve_url(self, file: str) -> str | None:
 209:         """Map a source path to the exact script URL the target reported.
 210: 
 211:         Exact matches win; otherwise the path-suffix match is used.  An
 212:         ambiguous match fails closed.  ``None`` means nothing matched yet.
 213:         """
 214:         self._drain_scripts()
 215:         wanted = self._normalise(file)
 216:         exact: list[str] = []
 217:         suffix: list[str] = []
 218:         for url in self._script_urls.values():
 219:             normalised = self._normalise(url)
 220:             if normalised == wanted:
 221:                 exact.append(url)
 222:             elif normalised.endswith("/" + wanted.lstrip("/")):
 223:                 suffix.append(url)
 224:         candidates = exact or suffix
 225:         unique = sorted(set(candidates))
 226:         if len(unique) > 1:
 227:             raise DebugAdapterError(
 228:                 f"ambiguous script URL for {file!r}: {unique}"
 229:             )
 230:         return unique[0] if unique else None
 231: 
 232:     def set_breakpoint(
 233:         self,
 234:         *,
 235:         file: str | None = None,
 236:         line: int | None = None,
 237:         exception: str | None = None,
 238:         condition: str | None = None,
 239:     ) -> None:
 240:         client = self._require_client()
 241:         if exception:
 242:             state = "uncaught" if exception in ("uncaught", "exception") else exception
 243:             client.send("Debugger.setPauseOnExceptions", {"state": state})
 244:             return
 245:         if not file or line is None:
 246:             raise DebugAdapterError("a CDP breakpoint needs both file and line")
 247:         url = self._resolve_url(file)
 248:         if url is None:
 249:             # No parsed script matches (yet): a --inspect-brk target is parked
 250:             # before loading its scripts, so defer until continue_() releases it.
 251:             self._pending_breakpoints.append(
 252:                 {"file": file, "line": int(line), "condition": condition or ""}
 253:             )
 254:             return
 255:         self._apply_breakpoint(url, int(line), condition or "")
 256: 
 257:     def _apply_breakpoint(self, url: str, line: int, condition: str) -> None:
 258:         result = self._require_client().send(
 259:             "Debugger.setBreakpointByUrl",
 260:             {
 261:                 "url": url,
 262:                 "lineNumber": line - 1,  # CDP is 0-based
 263:                 "condition": condition,
 264:             },
 265:         )
 266:         if not result.get("breakpointId"):
 267:             raise DebugAdapterError(f"CDP adapter rejected the breakpoint at {url}:{line}")
 268: 
 269:     def _wait_paused(self) -> dict:
 270:         event = self._require_client().wait_event("Debugger.paused")
 271:         self._paused = event.get("params") or {}
 272:         # Scope references belong to one pause: stale objectIds are refused
 273:         # instead of being queried after the target resumed.
 274:         self._scope_objects = {}
 275:         return {
 276:             "reason": self._paused.get("reason", ""),
 277:             "threadId": 1,
 278:         }
 279: 
 280:     def wait_paused(self) -> dict:
 281:         """Wait for the next ``Debugger.paused`` event (no resume sent)."""
 282:         return self._wait_paused()
 283: 
 284:     def evaluate(self, expression: str) -> dict:
 285:         """Evaluate JavaScript in the target (returns the CDP result)."""
 286:         return self._require_client().send(
 287:             "Runtime.evaluate",
 288:             {"expression": expression, "returnByValue": True},
 289:         )
 290: 
 291:     def _release(self) -> None:
 292:         if self._released:
 293:             return
 294:         self._require_client().send("Runtime.runIfWaitingForDebugger")
 295:         self._released = True
 296:         if self.pause_on_start:
 297:             self._wait_paused()  # consume the startup break
 298: 
 299:     def continue_(self) -> dict:
 300:         self._release()
 301:         # Deferred breakpoints can be resolved now that the target has
 302:         # loaded its scripts (the startup pause is consumed by _release).
 303:         for pending in self._pending_breakpoints:
 304:             self._apply_breakpoint(
 305:                 self._resolve_url(pending["file"]) or pending["file"],
 306:                 pending["line"],
 307:                 pending["condition"],
 308:             )
 309:         self._pending_breakpoints = []
 310:         self._require_client().send("Debugger.resume")
 311:         return self._wait_paused()
 312: 
 313:     def step(self, kind: str = "next") -> dict:
 314:         methods = {
 315:             "next": "Debugger.stepOver",
 316:             "in": "Debugger.stepInto",
 317:             "out": "Debugger.stepOut",
 318:         }
 319:         try:
 320:             method = methods[kind]
 321:         except KeyError:
 322:             raise ValueError(f"unknown step kind: {kind!r} (expected next/in/out)") from None
 323:         if not self._paused:
 324:             raise DebugAdapterError("not paused; cannot step")
 325:         self._require_client().send(method)
 326:         return self._wait_paused()
 327: 
 328:     def _frame(self, frame_id: int) -> dict:
 329:         frames = self._paused.get("callFrames") or []
 330:         if not 1 <= frame_id <= len(frames):
 331:             raise DebugAdapterError(f"unknown frame id: {frame_id} (have {len(frames)})")
 332:         return frames[frame_id - 1]
 333: 
 334:     def get_stack(self) -> list[dict]:
 335:         frames = []
 336:         for index, frame in enumerate(self._paused.get("callFrames") or []):
 337:             location = frame.get("location") or {}
 338:             frames.append(
 339:                 {
 340:                     "frame_id": index + 1,

codex
VERDICT: **adjust**

MUST_FIX

- **杩熷埌鐨?DAP 鍝嶅簲娌℃湁鍙敤鐨勬秷璐硅矾寰勶紝澶辫触鍝嶅簲浼氳蹇界暐銆?* [`dap.py:139`](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/dap.py:139) 璇村搷搴斿彲鐢卞悗缁瓑寰呰姹傛秷璐癸紝浣?[`dap.py:159`](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/dap.py:159) 鍙寜鏂拌姹傜殑 `seq` 绛夊緟锛涘悗缁姹備笉浼氬彇鍑?launch 鐨勫搷搴斻€傚搷搴斾細鐣欏湪 `_responses`锛屽叾涓?`success=false` 涔熶笉浼氳Е鍙戦敊璇€俙start()` 鍙瓑 `initialized`锛屾病鏈夊啀妫€鏌?launch 鍝嶅簲锛圼`probe.py:460`](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/probe.py:460)锛夈€? 
  **鍙瘉浼垽鎹細** 鐢ㄥ亣 DAP adapter 杩斿洖 `initialized`锛岄殢鍚庡 launch 杩斿洖 `success=false`锛涜嫢 `start()` 鎴愬姛杩斿洖涓旀病鏈夋毚闇?launch 閿欒锛屽嵆璇佸疄璇ラ棶棰樸€傚簲淇濆瓨寰呭鐞嗚姹傚簭鍙凤紝骞舵彁渚涚瓑寰?妫€鏌ヨ搴忓彿鍝嶅簲鐨勮矾寰勶紱閰嶇疆瀹屾垚鍚庢鏌?launch 缁撴灉銆?
- **娴忚鍣ㄦ祴璇曠殑鍚姩瓒呮椂涓嶈兘闄愬埗闃诲璇诲彇銆?* [`test_cdp.py:83`](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_cdp.py:83) 鏈?20 绉?deadline锛屼絾 [`test_cdp.py:84`](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_cdp.py:84) 鐨?`stderr.readline()` 鍙棤闄愮瓑寰咃紝鍥犳浠ｇ爜鍙兘姘歌繙鍒颁笉浜嗘柇瑷€鍜?`finally` 娓呯悊銆? 
  **鍙瘉浼垽鎹細** 鍚姩涓€涓繚鎸佽繍琛屻€佷絾涓嶅悜 stderr 鍐欐崲琛岀殑瀛愯繘绋嬶紱鑻ヨ杞瓒呰繃 20 绉掍粛涓嶉€€鍑猴紝灏辫瘉瀹炶秴鏃舵棤鏁堛€傞渶瑕佺敤鏈夌晫璇诲彇鎴栧叾浠栨湁鐣岀瓑寰呮柟寮忔敹闆?DevTools 鍦板潃銆?
OPTIONAL

- **缂哄皯 `wait=False` 鐨勫崗璁洖褰掓祴璇曘€?* 鏂板娴嬭瘯娌℃湁瑕嗙洊杩熷埌鍝嶅簲涓庡叾浠栬姹傚搷搴斾氦閿欙紝涔熸病鏈夎鐩栧紓姝?launch 澶辫触銆傝ˉ涓婅繖绫绘祴璇曡兘璇佹槑鍝嶅簲鎸?`request_seq` 褰掑睘锛屽苟楠岃瘉澶辫触鍝嶅簲涓嶄細琚悶銆?- **娴忚鍣ㄥ瓙杩涚▼娓呯悊鍙兘涓嶅畬鏁淬€?* [`test_cdp.py:116`](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_cdp.py:116) 鍙粓姝?`Popen` 杩斿洖鐨勬祻瑙堝櫒杩涚▼锛涜嫢骞冲彴涓婂畠娲剧敓鐨勫瓙杩涚▼鏈殢涓昏繘绋嬮€€鍑猴紝涓存椂 profile 鍙兘浠嶈鍗犵敤銆傚彲璇佷吉鍒ゆ嵁鏄祴璇曞悗浠嶆湁瀵瑰簲娴忚鍣ㄨ繘绋嬫寔鏈変复鏃?profile銆傚缓璁‘璁ょ洰鏍囧钩鍙颁笂鐨勬竻鐞嗚涓猴紝蹇呰鏃舵竻鐞嗚繘绋嬫爲銆?- **绔彛娴嬭瘯鍚嶇О涓庡疄闄呰矾寰勪笉绗︺€?* [`test_cdp.py:196`](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_cdp.py:196) 寤虹珛浜嗙洃鍚?socket锛屽嵈涓嶆帴鍙?WebSocket 鎻℃墜锛涜繖鏇村彲鑳芥祴鍒拌繛鎺ヨ秴鏃讹紝鑰岄潪绔彛鎷掔粷鎴?adapter 鐨勨€滅鍙ｅ崰鐢ㄢ€濇姤閿欍€傚彲璇佷吉鍒ゆ嵁鏄瀵熷紓甯告槸鍚︽潵鑷繛鎺ヨ秴鏃讹紱鑻ユ槸锛岃娴嬭瘯涓嶈兘璇佹槑鐩爣閿欒璺緞銆?
NOTES

- `wait_paused()` 涓?`evaluate()` 鐨勫叕寮€鎺ュ彛宸叉帴鍏?CDP client銆俙evaluate()` 杩斿洖 CDP 鐨勭粨鏋滃瓧鍏革紱JavaScript 寮傚父閫氬父浼氬嚭鐜板湪 `exceptionDetails` 涓紝璋冪敤鏂归渶鑷妫€鏌ャ€傛墽琛屽悓姝ヤ笖浼氬仠鍦?`debugger` 鐨勮〃杈惧紡鍙兘闃诲鍒?CDP 璇锋眰瓒呮椂锛涙祻瑙堝櫒娴嬭瘯閫氳繃 `setTimeout` 寮傛瑙﹀彂鏂偣锛岄伩鍏嶄簡杩欎竴璺緞銆?- debugpy 娴嬭瘯鎸?`debugpy` 鏄惁鍙鍏ユ潵 skip锛涢€傞厤鍣ㄨ姹傛湁 30 绉掕秴鏃讹紝骞跺湪 `finally` 璋冪敤 `adapter.stop()`銆傚熀浜庝唬鐮佹鏌ワ紝绂荤嚎渚濊禆缂哄け鏃朵細 skip锛涙垜娌℃湁閲嶈窇鍩虹嚎锛屾部鐢ㄤ綘缁欏嚭鐨?241 tests 缁撴灉銆?hook: Stop
hook: Stop Failed
VERDICT: **adjust**

MUST_FIX

- **杩熷埌鐨?DAP 鍝嶅簲娌℃湁鍙敤鐨勬秷璐硅矾寰勶紝澶辫触鍝嶅簲浼氳蹇界暐銆?* [`dap.py:139`](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/dap.py:139) 璇村搷搴斿彲鐢卞悗缁瓑寰呰姹傛秷璐癸紝浣?[`dap.py:159`](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/dap.py:159) 鍙寜鏂拌姹傜殑 `seq` 绛夊緟锛涘悗缁姹備笉浼氬彇鍑?launch 鐨勫搷搴斻€傚搷搴斾細鐣欏湪 `_responses`锛屽叾涓?`success=false` 涔熶笉浼氳Е鍙戦敊璇€俙start()` 鍙瓑 `initialized`锛屾病鏈夊啀妫€鏌?launch 鍝嶅簲锛圼`probe.py:460`](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/probe.py:460)锛夈€? 
  **鍙瘉浼垽鎹細** 鐢ㄥ亣 DAP adapter 杩斿洖 `initialized`锛岄殢鍚庡 launch 杩斿洖 `success=false`锛涜嫢 `start()` 鎴愬姛杩斿洖涓旀病鏈夋毚闇?launch 閿欒锛屽嵆璇佸疄璇ラ棶棰樸€傚簲淇濆瓨寰呭鐞嗚姹傚簭鍙凤紝骞舵彁渚涚瓑寰?妫€鏌ヨ搴忓彿鍝嶅簲鐨勮矾寰勶紱閰嶇疆瀹屾垚鍚庢鏌?launch 缁撴灉銆?
tokens used
27,296
- **娴忚鍣ㄦ祴璇曠殑鍚姩瓒呮椂涓嶈兘闄愬埗闃诲璇诲彇銆?* [`test_cdp.py:83`](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_cdp.py:83) 鏈?20 绉?deadline锛屼絾 [`test_cdp.py:84`](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_cdp.py:84) 鐨?`stderr.readline()` 鍙棤闄愮瓑寰咃紝鍥犳浠ｇ爜鍙兘姘歌繙鍒颁笉浜嗘柇瑷€鍜?`finally` 娓呯悊銆? 
  **鍙瘉浼垽鎹細** 鍚姩涓€涓繚鎸佽繍琛屻€佷絾涓嶅悜 stderr 鍐欐崲琛岀殑瀛愯繘绋嬶紱鑻ヨ杞瓒呰繃 20 绉掍粛涓嶉€€鍑猴紝灏辫瘉瀹炶秴鏃舵棤鏁堛€傞渶瑕佺敤鏈夌晫璇诲彇鎴栧叾浠栨湁鐣岀瓑寰呮柟寮忔敹闆?DevTools 鍦板潃銆?
OPTIONAL

- **缂哄皯 `wait=False` 鐨勫崗璁洖褰掓祴璇曘€?* 鏂板娴嬭瘯娌℃湁瑕嗙洊杩熷埌鍝嶅簲涓庡叾浠栬姹傚搷搴斾氦閿欙紝涔熸病鏈夎鐩栧紓姝?launch 澶辫触銆傝ˉ涓婅繖绫绘祴璇曡兘璇佹槑鍝嶅簲鎸?`request_seq` 褰掑睘锛屽苟楠岃瘉澶辫触鍝嶅簲涓嶄細琚悶銆?- **娴忚鍣ㄥ瓙杩涚▼娓呯悊鍙兘涓嶅畬鏁淬€?* [`test_cdp.py:116`](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_cdp.py:116) 鍙粓姝?`Popen` 杩斿洖鐨勬祻瑙堝櫒杩涚▼锛涜嫢骞冲彴涓婂畠娲剧敓鐨勫瓙杩涚▼鏈殢涓昏繘绋嬮€€鍑猴紝涓存椂 profile 鍙兘浠嶈鍗犵敤銆傚彲璇佷吉鍒ゆ嵁鏄祴璇曞悗浠嶆湁瀵瑰簲娴忚鍣ㄨ繘绋嬫寔鏈変复鏃?profile銆傚缓璁‘璁ょ洰鏍囧钩鍙颁笂鐨勬竻鐞嗚涓猴紝蹇呰鏃舵竻鐞嗚繘绋嬫爲銆?- **绔彛娴嬭瘯鍚嶇О涓庡疄闄呰矾寰勪笉绗︺€?* [`test_cdp.py:196`](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_cdp.py:196) 寤虹珛浜嗙洃鍚?socket锛屽嵈涓嶆帴鍙?WebSocket 鎻℃墜锛涜繖鏇村彲鑳芥祴鍒拌繛鎺ヨ秴鏃讹紝鑰岄潪绔彛鎷掔粷鎴?adapter 鐨勨€滅鍙ｅ崰鐢ㄢ€濇姤閿欍€傚彲璇佷吉鍒ゆ嵁鏄瀵熷紓甯告槸鍚︽潵鑷繛鎺ヨ秴鏃讹紱鑻ユ槸锛岃娴嬭瘯涓嶈兘璇佹槑鐩爣閿欒璺緞銆?
NOTES

- `wait_paused()` 涓?`evaluate()` 鐨勫叕寮€鎺ュ彛宸叉帴鍏?CDP client銆俙evaluate()` 杩斿洖 CDP 鐨勭粨鏋滃瓧鍏革紱JavaScript 寮傚父閫氬父浼氬嚭鐜板湪 `exceptionDetails` 涓紝璋冪敤鏂归渶鑷妫€鏌ャ€傛墽琛屽悓姝ヤ笖浼氬仠鍦?`debugger` 鐨勮〃杈惧紡鍙兘闃诲鍒?CDP 璇锋眰瓒呮椂锛涙祻瑙堝櫒娴嬭瘯閫氳繃 `setTimeout` 寮傛瑙﹀彂鏂偣锛岄伩鍏嶄簡杩欎竴璺緞銆?- debugpy 娴嬭瘯鎸?`debugpy` 鏄惁鍙鍏ユ潵 skip锛涢€傞厤鍣ㄨ姹傛湁 30 绉掕秴鏃讹紝骞跺湪 `finally` 璋冪敤 `adapter.stop()`銆傚熀浜庝唬鐮佹鏌ワ紝绂荤嚎渚濊禆缂哄け鏃朵細 skip锛涙垜娌℃湁閲嶈窇鍩虹嚎锛屾部鐢ㄤ綘缁欏嚭鐨?241 tests 缁撴灉銆?
