OpenAI Codex v0.179.0
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: max
reasoning summaries: none
session id: 01a2bc31-e160-7853-bcb9-ee3508dd699c
--------
user
绗洓鍗佷竴杞洖瀹★紙rev41锛夛細涓夐敾 B 鑵匡紝瀹?iter-23锛?31 缂洪櫡瀹¤锛夋湭鎻愪氦鏀瑰姩銆傜洿鎺ヨ宸ヤ綔鍖恒€?鑳屾櫙锛?31 鎸囧嚭 waca-replica 瀹炶窇闂锛歷erify 涓嶅垽鍒篃璺戞弧涓よ疆銆佽ˉ涓佽嚜鏀规祴璇曡剼鏈€乤llow_write=false 涓庡け璐ユ贩娣嗐€乵ock LLM 闈欓粯闄嶇骇銆?鏀瑰姩锛?- src/bugfix_loop/nodes.py锛?  * _test_command_targets(test_cmd, repo) 瑙ｆ瀽 test_cmd 寮曠敤鐨勮剼鏈矾寰勶紱verify 鍦?pre-patch 涔嬪墠妫€鏌?patch_files + patch_target_paths 涓庡彈淇濇姢鐩爣鏈夋棤浜ら泦锛屽懡涓垯 verify_kind="test_tampered"銆乿erify_ok=False锛岀洿鎺ユ嫆缁濄€?  * route_verify 瀵?cannot_prove / test_tampered 鐩存帴 escalate锛堜笉鍐嶆棤鎰忎箟閲嶈瘯锛夈€?  * escalate 鍖哄垎 failure_kind = write-denied锛坅llow_write=false锛? verify-failed锛屽苟鍦ㄦ姤鍛婂ご鏍囨敞 llm_provider銆乤llow_write銆乫ailure kind锛沖VERIFY_KIND_LABELS 鍔?test_tampered锛沠inalize 鎶ュ憡鍔?provider銆?- src/bugfix_loop/llm.py锛歡et_llm 鏃?provider 涓旀棤 api_key 鏃朵笉鍐嶉潤榛?mock锛屾姏 ValueError 瑕佹眰鏄惧紡 BUGFIX_LLM_PROVIDER锛涙樉寮?mock 浠嶅彲鐢ㄣ€?- src/bugfix_loop/runner.py锛歳un_task 鍦?try 鍐呮瀯閫?active_llm 骞跺啓 state["llm_provider"]锛堜繚璇?get_llm 澶辫触涔熸湁 failure snapshot锛夛紱_RESULT_FIELDS 涓嶅彉銆?- src/bugfix_loop/state.py锛氬姞 failure_kind / llm_provider銆?- tests/test_verification_integrity.py锛堟柊澧?6 椤规祴璇曪級銆?鍩虹嚎锛歅ython 鍏ㄩ噺 308 tests OK锛? skip锛夈€傛敞锛氫笂娓?loop-graph-core 鏈湴 checkout 宸叉紓绉诲埌 v0.9.0锛坰tate 鐢?envelope锛夛紝鏈粨 pyproject 浠嶉敋瀹?v0.3.5锛屽洜姝ゆ湰浠?.venv 宸查噸瑁呬负鍥哄畾 0.3.5 浠ユ仮澶嶅０鏄庣増鏈紱鏈敼涓婃父浠撳簱銆?鍙瘉浼垽鎹細
1. 琛ヤ竵淇敼 test_cmd 鐩爣鏂囦欢鏃跺繀椤昏鎷掞紙test_tampered锛夛紝涓斾笉鑳介潬绗簩娆￠噸璇曠粫杩囥€?2. _test_command_targets 涓嶅緱鎶婂弬鏁板紑鍏虫垨闈炶剼鏈枃浠惰鍒や负鍙椾繚鎶ょ洰鏍囷紱涓嶅緱鍥?./ 瑙勮寖鍖栬鍓ラ殣钘忔枃浠跺悕鍓嶇紑銆?3. 鍥炴粴 cannot_prove/test_tampered 鏃╁仠鍚庯紝route_verify 娴嬭瘯蹇呴』澶辫触銆?4. write-denied vs verify-failed 鍦?allow_write 涓ょ鍙栧€间笅姝ｇ‘锛屾姤鍛婂惈 provider銆?5. 鏈厤缃?provider 鏃?get_llm 鎶?ValueError锛涙樉寮?mock 浠嶈繑鍥?MockLLM銆?6. get_llm 鍦?try 澶栨瀯閫犱細鐮村潖澶辫触蹇収锛堝凡淇級锛屽搴旀祴璇曞繀椤讳繚缁裤€?杈撳嚭锛歏ERDICT: go | adjust | no-go锛汳UST_FIX锛坒ile:line + 鍙瘉浼垽鎹級/ OPTIONAL / NOTES銆?

codex
鎴戜細鐩存帴妫€鏌ュ伐浣滃尯 diff銆佺浉鍏宠矾鐢变笌 LLM 鏋勯€犱唬鐮侊紝鍐嶅鐓у叚鏉″彲璇佷吉鍒ゆ嵁鍜屾柊澧炴祴璇曠粰鍑哄鏌ョ粨璁恒€?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short; git diff -- src/bugfix_loop/nodes.py src/bugfix_loop/llm.py src/bugfix_loop/runner.py src/bugfix_loop/state.py tests/test_verification_integrity.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 230ms:
 M src/bugfix_loop/llm.py
 M src/bugfix_loop/nodes.py
 M src/bugfix_loop/runner.py
 M src/bugfix_loop/state.py
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV41.md
?? tests/test_verification_integrity.py
diff --git a/src/bugfix_loop/llm.py b/src/bugfix_loop/llm.py
index 586be4d..9d46f53 100644
--- a/src/bugfix_loop/llm.py
+++ b/src/bugfix_loop/llm.py
@@ -212,7 +212,14 @@ def get_llm() -> LLM:
     provider = (os.environ.get(names["provider"]) or "").strip().lower()
     api_key = (os.environ.get(names["api_key"]) or "").strip()
     if not provider:
-        provider = "openai-compatible" if api_key else "mock"
+        provider = "openai-compatible" if api_key else ""
+    if not provider:
+        # #31 item 4: never silently fall back to fixed mock responses.
+        raise ValueError(
+            "no LLM provider configured: set BUGFIX_LLM_PROVIDER "
+            "(e.g. opencode / openai-compatible) or explicitly "
+            "BUGFIX_LLM_PROVIDER=mock for offline fixtures"
+        )
     if provider == "mock":
         return MockLLM()
     if provider == "opencode":
diff --git a/src/bugfix_loop/nodes.py b/src/bugfix_loop/nodes.py
index 4a4f1e9..10c0b49 100644
--- a/src/bugfix_loop/nodes.py
+++ b/src/bugfix_loop/nodes.py
@@ -157,6 +157,45 @@ def classify(state: BugFixState) -> dict:
     }
 
 
+#: Suffixes of executable/verification scripts protected from self-modification.
+_TEST_SCRIPT_SUFFIXES = frozenset(
+    {".sh", ".bat", ".cmd", ".ps1", ".py", ".js", ".ts", ".mjs", ".cjs", ".gd", ".cs"}
+)
+
+
+def _test_command_targets(test_cmd: str, repo: str) -> set[str]:
+    """Repo-relative files referenced by ``test_cmd`` (#31, item 2).
+
+    A patch must never modify the command that verifies it: such a "fix"
+    can turn any suite green without fixing the product.
+    """
+    import shlex
+
+    try:
+        tokens = shlex.split(test_cmd or "")
+    except ValueError:
+        tokens = (test_cmd or "").split()
+    targets: set[str] = set()
+    for token in tokens:
+        cleaned = token.strip("\"'")
+        if not cleaned or cleaned.startswith("-"):
+            continue
+        normalized = cleaned.replace("\\", "/")
+        if "/" not in normalized and not Path(normalized).suffix:
+            continue
+        if Path(normalized).suffix.lower() not in _TEST_SCRIPT_SUFFIXES:
+            continue
+        try:
+            safe_repo_path(repo, normalized)
+        except ValueError:
+            continue
+        posix = Path(normalized).as_posix()
+        if posix.startswith("./"):
+            posix = posix[2:]
+        targets.add(posix)
+    return targets
+
+
 def _window_around(text: str, line: int, limit: int) -> str:
     """Slice ``text`` around ``line`` (1-based), keeping at most ``limit`` chars.
 
@@ -403,6 +442,27 @@ def verify(state: BugFixState) -> dict:
             "artifact_manifest": manifest,
         }
 
+    # #31 item 2: forbid a patch from editing the command that verifies it.
+    protected = _test_command_targets(test_cmd, repo)
+    touched = {Path(p).as_posix().replace("\\", "/") for p in (state.get("patch_files") or [])}
+    try:
+        touched.update(p.replace("\\", "/") for p in patch_target_paths(patch))
+    except ValueError:
+        pass
+    overlap = sorted(protected & touched)
+    if overlap:
+        return {
+            "verify_ok": False,
+            "verify_kind": "test_tampered",
+            "verify_output": (
+                "cannot prove fix: patch modifies verification target(s): "
+                + ", ".join(overlap)
+            ),
+            "attempts": attempts + 1,
+            "log": [f"verify: rejected self-modifying test script ({', '.join(overlap)})"],
+            "artifact_manifest": manifest,
+        }
+
     adapter_name = (state.get("adapter") or "shell").strip()
     try:
         test_adapter = get_test_adapter(adapter_name)
@@ -618,6 +678,10 @@ def verify(state: BugFixState) -> dict:
 def route_verify(state: BugFixState) -> str:
     if state.get("verify_ok"):
         return "review"
+    # #31 item 1: a non-discriminating test or a self-modifying patch cannot
+    # be fixed by another retry with the same test_cmd: stop early.
+    if state.get("verify_kind") in ("cannot_prove", "test_tampered"):
+        return "escalate"
     if state.get("attempts", 0) >= state.get("max_attempts", DEFAULT_MAX_ATTEMPTS):
         return "escalate"
     return "retry"
@@ -664,6 +728,7 @@ def finalize(state: BugFixState) -> dict:
     report = "\n".join(
         [
             f"# Bugfix report: {state.get('task_id', '?')}",
+            f"- llm provider: {state.get('llm_provider') or 'unknown'}",
             f"- category: {state.get('category', '?')} / {state.get('severity', '?')}",
             f"- attempts: {state.get('attempts', 0)}",
             f"- verify: {'ok' if state.get('verify_ok') else 'failed'}",
@@ -688,6 +753,7 @@ _VERIFY_KIND_LABELS = {
     "test_failed": "琛ヤ竵鍚庢祴璇曚粛澶辫触",
     "patch_failed": "琛ヤ竵涓嶅彲搴旂敤",
     "cannot_prove": "鏃犳硶璇佹槑淇锛堟祴璇曚笉鍖哄垎缂洪櫡鎴栫己灏?test_cmd锛?,
+    "test_tampered": "琛ヤ竵淇敼浜嗛獙璇佸懡浠ょ殑鐩爣鏂囦欢锛堣嚜鎴戦獙璇侊紝鎷掔粷锛?,
     "environment": "楠岃瘉鐜寮傚父锛堥潪浜у搧缂洪櫡锛?,
 }
 
@@ -695,8 +761,12 @@ _VERIFY_KIND_LABELS = {
 def escalate(state: BugFixState) -> dict:
     kind = state.get("verify_kind") or ""
     label = _VERIFY_KIND_LABELS.get(kind, "鏈煡锛堟棫绾跨▼鏃犲垎绫伙級")
+    allow_write = state.get("allow_write") is True
+    failure_kind = "verify-failed" if allow_write else "write-denied"
     report = (
         f"# Bugfix escalated: {state.get('task_id', '?')}\n"
+        f"- llm provider: {state.get('llm_provider') or 'unknown'}\n"
+        f"- allow_write: {str(allow_write).lower()} (failure: {failure_kind})\n"
         f"- attempts: {state.get('attempts', 0)}/{state.get('max_attempts', DEFAULT_MAX_ATTEMPTS)}\n"
         f"- verify kind: {label}" + (f" ({kind})" if kind else "") + "\n"
         f"- last verify output:\n```\n{state.get('verify_output', '')[-4000:]}\n```\n"
@@ -706,6 +776,7 @@ def escalate(state: BugFixState) -> dict:
     return {
         "status": "failed",
         "approved": False,
+        "failure_kind": failure_kind,
         "report": report,
         "artifacts": [artifact] if artifact else [],
         "log": ["escalate: retry budget exhausted"],
diff --git a/src/bugfix_loop/runner.py b/src/bugfix_loop/runner.py
index 087eb60..0d91cc4 100644
--- a/src/bugfix_loop/runner.py
+++ b/src/bugfix_loop/runner.py
@@ -672,7 +672,9 @@ def run_task(
 
         config = {"recursion_limit": _recursion_limit(state)}
         try:
-            graph = build_graph(llm or get_llm(), dag=spec.dag)
+            active_llm = llm or get_llm()
+            state["llm_provider"] = getattr(active_llm, "name", None) or type(active_llm).__name__
+            graph = build_graph(active_llm, dag=spec.dag)
             result = graph.invoke(state, config=config)
             if auto_approve and result.get("status") == "awaiting_approval":
                 result = graph.invoke({**result, "mode": "finalize"}, config=config)
diff --git a/src/bugfix_loop/state.py b/src/bugfix_loop/state.py
index bb45bc5..9361070 100644
--- a/src/bugfix_loop/state.py
+++ b/src/bugfix_loop/state.py
@@ -102,7 +102,9 @@ class BugFixState(TypedDict, total=False):
     repeat: int                    # post-patch test must pass this many times in a row
     ignore: list[str]              # extra sandbox/grep ignores (globs, project config)
     artifact_globs: list[str]      # files matched in the sandbox are archived per run
-    verify_kind: str              # ok | test_failed | patch_failed | cannot_prove | environment
+    verify_kind: str              # ok | test_failed | patch_failed | cannot_prove | test_tampered | environment
+    failure_kind: str             # write-denied | verify-failed (escalate)
+    llm_provider: str             # provider name recorded for the audit report
 
     # --- runtime control ---
     mode: str                      # "fix" | "finalize" | "rework"锛堝叆鍙ｆ帶鍒讹級

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "def (safe_repo_path|patch_target_paths)|def run_task|except Exception|failure_snapshot|_RESULT_FIELDS|get_llm|verify_kind|route_verify" src/bugfix_loop tests' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content tests/test_verification_integrity.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/nodes.py | Select-Object -Skip 360 -First 390' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV41.md' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 180ms:
tests\test_verification_integrity.py:91:        self.assertEqual(result["verify_kind"], "test_tampered")
tests\test_verification_integrity.py:93:        self.assertEqual(nodes.route_verify(result), "escalate")
tests\test_verification_integrity.py:96:    def test_route_verify_stops_on_cannot_prove(self):
tests\test_verification_integrity.py:97:        state = {"verify_ok": False, "verify_kind": "cannot_prove", "attempts": 1, "max_attempts": 3}
tests\test_verification_integrity.py:98:        self.assertEqual(nodes.route_verify(state), "escalate")
tests\test_verification_integrity.py:108:                    "verify_kind": "test_tampered",
tests\test_verification_integrity.py:126:                llm_mod.get_llm()
tests\test_verification_integrity.py:135:            llm = llm_mod.get_llm()
tests\test_bugfix_loop.py:243:    except Exception as exc:  # noqa: BLE001 - report it to the parent process
tests\test_bugfix_loop.py:1501:        with mock.patch.object(runner_mod, "get_llm", return_value=stub), \
tests\test_bugfix_loop.py:1546:            with mock.patch.object(runner_mod, "get_llm", return_value=llm), \
tests\test_bugfix_loop.py:1566:    def test_failure_snapshot_is_saved_while_lock_is_held(self):
tests\test_bugfix_loop.py:1589:        with mock.patch.object(runner_mod, "get_llm", return_value=MockLLM()), \
tests\test_opencode_config.py:259:    def test_get_llm_uses_the_local_opencode_server(self):
tests\test_opencode_config.py:272:            llm = llm_mod.get_llm()
tests\test_patch_apply.py:369:    def test_verify_kind_ok_on_red_then_green(self):
tests\test_patch_apply.py:372:        self.assertEqual(result["verify_kind"], "ok")
tests\test_patch_apply.py:380:        self.assertEqual(result["verify_kind"], "environment")
tests\test_patch_apply.py:400:        self.assertEqual(result["verify_kind"], "patch_failed")
tests\test_patch_apply.py:408:        self.assertEqual(result["verify_kind"], "environment")
tests\test_patch_apply.py:419:        self.assertEqual(result["verify_kind"], "patch_failed")
tests\test_patch_apply.py:428:                "verify_kind": "environment",
tests\test_patch_apply.py:1370:            except Exception as exc:  # noqa: BLE001 - recorded for the assertions
tests\test_adapters.py:214:            except Exception as exc:  # noqa: BLE001 - must fail the test
tests\test_engine_parity.py:37:from bugfix_loop.runner import _RESULT_FIELDS  # noqa: E402
tests\test_engine_parity.py:197:        return {field: data.get(field) for field in _RESULT_FIELDS}
src/bugfix_loop\nodes.py:427:            "verify_kind": "cannot_prove",
src/bugfix_loop\nodes.py:438:            "verify_kind": "cannot_prove",
src/bugfix_loop\nodes.py:456:            "verify_kind": "test_tampered",
src/bugfix_loop\nodes.py:472:            "verify_kind": "environment",
src/bugfix_loop\nodes.py:485:            "verify_kind": "environment",
src/bugfix_loop\nodes.py:548:                    "verify_kind": "patch_failed",
src/bugfix_loop\nodes.py:563:                    "verify_kind": "cannot_prove",
src/bugfix_loop\nodes.py:577:                    "verify_kind": "environment",
src/bugfix_loop\nodes.py:594:                    "verify_kind": "patch_failed",
src/bugfix_loop\nodes.py:613:                        "verify_kind": "test_failed",
src/bugfix_loop\nodes.py:650:                "verify_kind": "ok" if ok else "test_failed",
src/bugfix_loop\nodes.py:661:            "verify_kind": "environment",
src/bugfix_loop\nodes.py:670:            "verify_kind": "patch_failed",
src/bugfix_loop\nodes.py:678:def route_verify(state: BugFixState) -> str:
src/bugfix_loop\nodes.py:683:    if state.get("verify_kind") in ("cannot_prove", "test_tampered"):
src/bugfix_loop\nodes.py:750:#: Human labels for ``verify_kind`` in the escalation report.
src/bugfix_loop\nodes.py:762:    kind = state.get("verify_kind") or ""
src/bugfix_loop\llm.py:204:def get_llm() -> LLM:
src/bugfix_loop\llm.py:253:    "get_llm",
src/bugfix_loop\cli.py:130:    except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
src/bugfix_loop\graph.py:47:        nodes.route_verify,
src/bugfix_loop\runner.py:35:from .llm import get_llm
src/bugfix_loop\runner.py:70:_RESULT_FIELDS = (
src/bugfix_loop\runner.py:556:    return _session.project(state, _RESULT_FIELDS)
src/bugfix_loop\runner.py:566:def _save_failure_snapshot(
src/bugfix_loop\runner.py:572:    except Exception as save_exc:  # noqa: BLE001 - the original exception wins
src/bugfix_loop\runner.py:599:def run_task(
src/bugfix_loop\runner.py:675:            active_llm = llm or get_llm()
src/bugfix_loop\runner.py:681:        except Exception as exc:
src/bugfix_loop\runner.py:683:            _save_failure_snapshot(home, thread_id, state, exc)
src/bugfix_loop\runner.py:729:            graph = build_graph(llm or get_llm(), dag=_dag_from_state(state))
src/bugfix_loop\runner.py:731:        except Exception as exc:
src/bugfix_loop\runner.py:732:            _save_failure_snapshot(home, thread_id, state, exc)
src/bugfix_loop\task.py:299:    verify_kind: str = ""
src/bugfix_loop\task.py:321:            "verify_kind",
src/bugfix_loop\task.py:369:            "verify_kind": self.verify_kind,
src/bugfix_loop\state.py:105:    verify_kind: str              # ok | test_failed | patch_failed | cannot_prove | test_tampered | environment
src/bugfix_loop\probe.py:596:            except Exception:  # noqa: BLE001 - best effort cleanup
src/bugfix_loop\probe.py:600:                except Exception:  # noqa: BLE001

 succeeded in 173ms:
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


if __name__ == "__main__":
    unittest.main()

 succeeded in 221ms:
    try:
        # Same parser as verify/apply: the declared file set cannot drift from
        # the patch body (the old "+++" regex could).
        files = patch_target_paths(patch)
    except ValueError as exc:
        files = []
        note = f" (unparsable patch: {exc})"
    artifact = _write_artifact(state, f"patch-{state.get('attempts', 0)}.diff", patch)
    return {
        "patch": patch,
        "patch_files": files,
        "artifacts": [artifact] if artifact else [],
        "log": [f"fix: patch for {len(files)} file(s){note}"],
    }


def verify(state: BugFixState) -> dict:
    """Prove the fix in a throw-away copy: red before, green after.

    The real repository is never touched: it is copied with
    :func:`~bugfix_loop.tools.repo_sandbox`, the defect test must fail on the
    copy, the patch is applied there, and the test must pass afterwards.
    """
    repo = state.get("repo") or None
    patch = state.get("patch") or ""
    attempts = state.get("attempts", 0)
    build_cmd = (state.get("build_cmd") or "").strip()
    test_cmd = (state.get("test_cmd") or "").strip()

    #: Full command output is archived; only the tail goes back into state.
    output_limit = 20_000
    artifacts_dir = state.get("artifacts_dir")
    manifest: list[dict] = []

    def tail(text: str) -> str:
        return text[-output_limit:]

    def archive(name, data, kind="text", source=""):
        if not artifacts_dir:
            return
        manifest.append(
            archive_artifact(artifacts_dir, name, data, kind=kind, source=source)
        )

    def archive_globs(sandbox_root):
        for pattern in state.get("artifact_globs") or []:
            try:
                matches = sorted(Path(sandbox_root).glob(pattern))
            except (OSError, ValueError):
                continue
            for path in matches:
                if not path.is_file():
                    continue
                kind = (
                    "report"
                    if path.suffix.lower() in {".xml", ".json"}
                    else "file"
                )
                try:
                    archive(path.name, path.read_bytes(), kind, f"glob:{pattern}")
                except OSError:
                    continue

    if not repo or not patch.strip():
        return {
            "verify_ok": False,
            "verify_kind": "cannot_prove",
            "verify_output": "nothing to verify: repo or patch is empty",
            "attempts": attempts + 1,
            "log": ["verify: skipped (empty repo or patch)"],
            "artifact_manifest": manifest,
        }
    if not test_cmd:
        # No defect test means no evidence: a patch that merely keeps a green
        # suite green proves nothing.
        return {
            "verify_ok": False,
            "verify_kind": "cannot_prove",
            "verify_output": "cannot prove fix: no test_cmd configured",
            "attempts": attempts + 1,
            "log": ["verify: cannot_prove_fix (no test_cmd)"],
            "artifact_manifest": manifest,
        }

    # #31 item 2: forbid a patch from editing the command that verifies it.
    protected = _test_command_targets(test_cmd, repo)
    touched = {Path(p).as_posix().replace("\\", "/") for p in (state.get("patch_files") or [])}
    try:
        touched.update(p.replace("\\", "/") for p in patch_target_paths(patch))
    except ValueError:
        pass
    overlap = sorted(protected & touched)
    if overlap:
        return {
            "verify_ok": False,
            "verify_kind": "test_tampered",
            "verify_output": (
                "cannot prove fix: patch modifies verification target(s): "
                + ", ".join(overlap)
            ),
            "attempts": attempts + 1,
            "log": [f"verify: rejected self-modifying test script ({', '.join(overlap)})"],
            "artifact_manifest": manifest,
        }

    adapter_name = (state.get("adapter") or "shell").strip()
    try:
        test_adapter = get_test_adapter(adapter_name)
    except ValueError as exc:
        return {
            "verify_ok": False,
            "verify_kind": "environment",
            "verify_output": str(exc),
            "attempts": attempts + 1,
            "log": [f"verify: unknown test adapter {adapter_name!r}"],
            "artifact_manifest": manifest,
        }
    timeout = int(state.get("test_timeout") or DEFAULT_TIMEOUT)
    repeat = int(state.get("repeat") or 1)

    repo_path = str(Path(repo).expanduser().resolve())
    if not Path(repo_path).is_dir():
        return {
            "verify_ok": False,
            "verify_kind": "environment",
            "verify_output": f"repository is not a directory: {repo}",
            "attempts": attempts + 1,
            "log": [f"verify: repository is not a directory: {repo}"],
            "artifact_manifest": manifest,
        }
    try:
        with repo_sandbox(
            repo_path, extra_ignores=tuple(state.get("ignore") or ())
        ) as sandbox:
            sandbox_str = str(sandbox)
            # Validate every target inside the copy *before running anything*:
            # -p1-stripped header paths plus the declared patch_files.  A
            # symlinked parent that points outside the copy is refused here.
            targets = patch_target_paths(patch)
            for rel in state.get("patch_files") or []:
                rel = check_rel_path(rel)
                if rel not in targets:
                    targets.append(rel)
            for rel in targets:
                safe_repo_path(sandbox_str, rel)

            # A patch that edits a file which does not exist can only fail at
            # apply time; catch it here with a path hint instead.
            missing: list[str] = []
            for entry in parse_patch(patch):
                # Rename/copy metadata paths are already repo-relative (no -p1).
                normalize = (
                    check_rel_path
                    if entry.kind in ("rename", "copy")
                    else patch_real_path
                )
                for raw, must_exist in (
                    (entry.old_path, entry.kind != "create"),
                    (entry.new_path, False),
                ):
                    if raw is None:
                        continue
                    try:
                        rel = normalize(raw)
                    except ValueError:
                        continue  # rejected above
                    if must_exist and not (Path(sandbox_str) / rel).exists():
                        missing.append(rel)
            if missing:
                hints = []
                for rel in dict.fromkeys(missing):
                    name = Path(rel).name
                    candidates = []
                    for path in Path(sandbox_str).rglob(name):
                        if path.is_file():
                            candidates.append(path.relative_to(sandbox_str).as_posix())
                            if len(candidates) >= 3:
                                break
                    hint = (
                        f" (did you mean: {', '.join(candidates)})"
                        if candidates
                        else ""
                    )
                    hints.append(f"{rel}{hint}")
                message = "patch target does not exist: " + "; ".join(hints)
                return {
                    "verify_ok": False,
                    "verify_kind": "patch_failed",
                    "verify_output": message,
                    "attempts": attempts + 1,
                    "log": [f"verify: {message}"],
                    "artifact_manifest": manifest,
                }

            code, output = test_adapter(
                test_cmd, cwd=sandbox_str, timeout=timeout, max_output=None
            )
            archive("verify-pre-patch.log", output, source="pre-patch test")
            archive_globs(sandbox_str)
            if code == 0:
                return {
                    "verify_ok": False,
                    "verify_kind": "cannot_prove",
                    "verify_output": tail(output),
                    "attempts": attempts + 1,
                    "log": ["verify: cannot_prove_fix (defect test is green before the patch)"],
                    "artifact_manifest": manifest,
                }
            pre_code, pre_output = code, tail(output)

            patch_problem = patch_unavailable_reason()
            if patch_problem:
                # Applying the patch is the only proof of the fix: without the
                # system `patch` this is an explicit failure, never a green.
                return {
                    "verify_ok": False,
                    "verify_kind": "environment",
                    "verify_output": f"{pre_output}\ncannot prove fix: {patch_problem}",
                    "attempts": attempts + 1,
                    "log": [
                        f"verify: pre-patch red (exit={pre_code})",
                        "verify: cannot_prove_fix (patch unavailable)",
                    ],
                    "artifact_manifest": manifest,
                }

            code, apply_output = run_cmd(
                "patch -p1 --batch --forward", cwd=sandbox_str, input_text=patch
            )
            archive("verify-patch.log", apply_output, source="patch apply")
            if code != 0:
                return {
                    "verify_ok": False,
                    "verify_kind": "patch_failed",
                    "verify_output": (
                        f"{pre_output}\npatch failed (exit {code}):\n{apply_output}"
                    ),
                    "attempts": attempts + 1,
                    "log": [
                        f"verify: pre-patch red (exit={pre_code})",
                        f"verify: patch apply failed (exit={code})",
                    ],
                    "artifact_manifest": manifest,
                }

            log = [f"verify: pre-patch red (exit={pre_code})", "verify: patch applied"]
            if build_cmd:
                code, output = run_cmd(build_cmd, cwd=sandbox_str)
                archive("verify-build.log", output, source="build")
                if code != 0:
                    return {
                        "verify_ok": False,
                        "verify_kind": "test_failed",
                        "verify_output": tail(output),
                        "attempts": attempts + 1,
                        "log": log + [f"verify: post-patch build failed (exit={code})"],
                        "artifact_manifest": manifest,
                    }
            failures = 0
            for iteration in range(1, repeat + 1):
                code, output = test_adapter(
                    test_cmd, cwd=sandbox_str, timeout=timeout, max_output=None
                )
                archive(
                    f"verify-post-patch-{iteration}.log",
                    output,
                    source=f"post-patch test (iteration {iteration})",
                )
                archive_globs(sandbox_str)
                if code != 0:
                    failures = iteration
                    break
            ok = failures == 0
            if repeat > 1:
                note = (
                    f"verify: post-patch green ({repeat} runs)"
                    if ok
                    else f"verify: post-patch still failing "
                    f"(exit={code}, iteration {failures}/{repeat})"
                )
                log.append(note)
            else:
                log.append(
                    "verify: post-patch green"
                    if ok
                    else f"verify: post-patch still failing (exit={code})"
                )
            return {
                "verify_ok": ok,
                "verify_kind": "ok" if ok else "test_failed",
                "verify_output": tail(output),
                "attempts": attempts + (0 if ok else 1),
                "log": log,
                "artifact_manifest": manifest,
            }
    except OSError as exc:
        # Environment failure (disk full, permissions...): explicitly NOT a
        # product defect, so the escalation report can say so.
        return {
            "verify_ok": False,
            "verify_kind": "environment",
            "verify_output": f"verify environment failure (not a product defect): {exc}",
            "attempts": attempts + 1,
            "log": [f"verify: environment failure (not a product defect): {exc}"],
            "artifact_manifest": manifest,
        }
    except ValueError as exc:
        return {
            "verify_ok": False,
            "verify_kind": "patch_failed",
            "verify_output": f"verify failed: {exc}",
            "attempts": attempts + 1,
            "log": [f"verify: unsafe or unreadable patch/repo: {exc}"],
            "artifact_manifest": manifest,
        }


def route_verify(state: BugFixState) -> str:
    if state.get("verify_ok"):
        return "review"
    # #31 item 1: a non-discriminating test or a self-modifying patch cannot
    # be fixed by another retry with the same test_cmd: stop early.
    if state.get("verify_kind") in ("cannot_prove", "test_tampered"):
        return "escalate"
    if state.get("attempts", 0) >= state.get("max_attempts", DEFAULT_MAX_ATTEMPTS):
        return "escalate"
    return "retry"


def review(state: BugFixState) -> dict:
    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
    system = (
        "[review] You adversarially review bug-fix patches. "
        "Reply with JSON: {\"verdict\": one of [pass, warn, fail], \"notes\": str}"
    )
    user = (
        f"Bug: {state.get('bug')}\nPatch:\n{state.get('patch', '')[:6000]}\n"
        f"Verification output:\n{state.get('verify_output', '')[-3000:]}"
    )
    data = _parse_json(llm.complete(system, user, json_mode=True))
    verdict = data.get("verdict", "warn")
    return {
        "review_verdict": verdict,
        "review_notes": data.get("notes", ""),
        # A failed review consumes one attempt so the retry cycle always
        # converges to escalate instead of looping forever.
        "attempts": state.get("attempts", 0) + (1 if verdict == "fail" else 0),
        "log": [f"review: {verdict}"],
    }


def route_review(state: BugFixState) -> str:
    if state.get("review_verdict") == "fail":
        if state.get("attempts", 0) >= state.get("max_attempts", DEFAULT_MAX_ATTEMPTS):
            return "escalate"
        return "retry"
    return "gate"


def gate(state: BugFixState) -> dict:
    return {
        "status": "awaiting_approval",
        "log": ["gate: waiting for human approval (resume with --approve/--reject)"],
    }


def finalize(state: BugFixState) -> dict:
    report = "\n".join(
        [
            f"# Bugfix report: {state.get('task_id', '?')}",
            f"- llm provider: {state.get('llm_provider') or 'unknown'}",
            f"- category: {state.get('category', '?')} / {state.get('severity', '?')}",
            f"- attempts: {state.get('attempts', 0)}",
            f"- verify: {'ok' if state.get('verify_ok') else 'failed'}",
            f"- review: {state.get('review_verdict', '?')} {state.get('review_notes', '')}",
            f"- patch files: {', '.join(state.get('patch_files', [])) or 'none'}",
            f"- hypothesis: {state.get('hypothesis', '')}",
        ]
    )
    artifact = _write_artifact(state, "report.md", report)
    return {
        "status": "done",
        "approved": True,
        "report": report,
        "artifacts": [artifact] if artifact else [],
        "log": ["finalize: approved"],
    }


#: Human labels for ``verify_kind`` in the escalation report.

 succeeded in 205ms:
OpenAI Codex v0.179.0
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: max
reasoning summaries: none
session id: 01a2bc31-e160-7853-bcb9-ee3508dd699c
--------
user
缁楊剙娲撻崡浣风鏉烆喖娲栫€光槄绱檙ev41閿涘绱版稉澶愭暰 B 閼靛尅绱濈€?iter-23閿?31 缂傛椽娅＄€孤ゎ吀閿涘婀幓鎰唉閺€鐟板З閵嗗倻娲块幒銉嚢瀹搞儰缍旈崠鎭掆偓?閼冲本娅欓敍?31 閹稿洤鍤?waca-replica 鐎圭偠绐囬梻顕€顣介敍姝積rify 娑撳秴鍨介崚顐＄瘍鐠烘垶寮ф稉銈堢枂閵嗕浇藟娑撲浇鍤滈弨瑙勭ゴ鐠囨洝鍓奸張顑锯偓涔low_write=false 娑撳骸銇戠拹銉﹁穿濞ｅ棎鈧沟ock LLM 闂堟瑩绮梽宥囬獓閵?閺€鐟板З閿?- src/bugfix_loop/nodes.py閿?  * _test_command_targets(test_cmd, repo) 鐟欙絾鐎?test_cmd 瀵洜鏁ら惃鍕壖閺堫剝鐭惧鍕剁幢verify 閸?pre-patch 娑斿澧犲Λ鈧弻?patch_files + patch_target_paths 娑撳骸褰堟穱婵囧Б閻╊喗鐖ｉ張澶嬫￥娴溿倝娉﹂敍灞芥嚒娑擃厼鍨?verify_kind="test_tampered"閵嗕箍erify_ok=False閿涘瞼娲块幒銉﹀珕缂佹縿鈧?  * route_verify 鐎?cannot_prove / test_tampered 閻╁瓨甯?escalate閿涘牅绗夐崘宥嗘￥閹板繋绠熼柌宥堢槸閿涘鈧?  * escalate 閸栧搫鍨?failure_kind = write-denied閿涘潊llow_write=false閿? verify-failed閿涘苯鑻熼崷銊﹀Г閸涘﹤銇旈弽鍥ㄦ暈 llm_provider閵嗕工llow_write閵嗕公ailure kind閿涙矕VERIFY_KIND_LABELS 閸?test_tampered閿涙矤inalize 閹躲儱鎲￠崝?provider閵?- src/bugfix_loop/llm.py閿涙et_llm 閺?provider 娑撴梹妫?api_key 閺冩湹绗夐崘宥夋饯姒?mock閿涘本濮?ValueError 鐟曚焦鐪伴弰鎯х础 BUGFIX_LLM_PROVIDER閿涙稒妯夊?mock 娴犲秴褰查悽銊ｂ偓?- src/bugfix_loop/runner.py閿涙un_task 閸?try 閸愬懏鐎柅?active_llm 楠炶泛鍟?state["llm_provider"]閿涘牅绻氱拠?get_llm 婢惰精瑙︽稊鐔告箒 failure snapshot閿涘绱盻RESULT_FIELDS 娑撳秴褰夐妴?- src/bugfix_loop/state.py閿涙艾濮?failure_kind / llm_provider閵?- tests/test_verification_integrity.py閿涘牊鏌婃晶?6 妞よ绁寸拠鏇礆閵?閸╄櫣鍤庨敍姝厃thon 閸忋劑鍣?308 tests OK閿? skip閿涘鈧倹鏁為敍姘瑐濞?loop-graph-core 閺堫剙婀?checkout 瀹稿弶绱撶粔璇插煂 v0.9.0閿涘澃tate 閻?envelope閿涘绱濋張顑跨波 pyproject 娴犲秹鏁嬬€?v0.3.5閿涘苯娲滃銈嗘拱娴?.venv 瀹告煡鍣哥憗鍛礋閸ュ搫鐣?0.3.5 娴犮儲浠径宥咃紣閺勫海澧楅張顒婄幢閺堫亝鏁兼稉濠冪埗娴犳挸绨遍妴?閸欘垵鐦夋导顏勫灲閹诡噯绱?
1. 鐞涖儰绔垫穱顔芥暭 test_cmd 閻╊喗鐖ｉ弬鍥︽閺冭泛绻€妞ゆ槒顫﹂幏鎺炵礄test_tampered閿涘绱濇稉鏂剧瑝閼充粙娼粭顑跨癌濞嗭繝鍣哥拠鏇犵搏鏉╁洢鈧?2. _test_command_targets 娑撳秴绶遍幎濠傚棘閺佹澘绱戦崗铏灗闂堢偠鍓奸張顒佹瀮娴犳儼顕ら崚銈勮礋閸欐ぞ绻氶幎銈囨窗閺嶅浄绱辨稉宥呯繁閸?./ 鐟欏嫯瀵栭崠鏍嚖閸撱儵娈ｉ挊蹇旀瀮娴犺泛鎮曢崜宥囩磻閵?3. 閸ョ偞绮?cannot_prove/test_tampered 閺冣晛浠犻崥搴礉route_verify 濞村鐦箛鍛淬€忔径杈Е閵?4. write-denied vs verify-failed 閸?allow_write 娑撱倗顫掗崣鏍р偓闂寸瑓濮濓絿鈥橀敍灞惧Г閸涘﹤鎯?provider閵?5. 閺堫亪鍘ょ純?provider 閺?get_llm 閹?ValueError閿涙稒妯夊?mock 娴犲秷绻戦崶?MockLLM閵?6. get_llm 閸?try 婢舵牗鐎柅鐘辩窗閻潙娼栨径杈Е韫囶偆鍙庨敍鍫濆嚒娣囶噯绱氶敍灞筋嚠鎼存梹绁寸拠鏇炵箑妞よ绻氱紒瑁も偓?鏉堟挸鍤敍姝廍RDICT: go | adjust | no-go閿涙背UST_FIX閿涘潚ile:line + 閸欘垵鐦夋导顏勫灲閹诡噯绱? OPTIONAL / NOTES閵?

codex
閹存垳绱伴惄瀛樺复濡偓閺屻儱浼愭担婊冨隘 diff閵嗕胶娴夐崗瀹犵熅閻㈠彉绗?LLM 閺嬪嫰鈧姳鍞惍渚婄礉閸愬秴顕悡褍鍙氶弶鈥冲讲鐠囦椒鍚夐崚銈嗗祦閸滃本鏌婃晶鐐寸ゴ鐠囨洜绮伴崙鍝勵吀閺屻儳绮ㄧ拋鎭掆偓?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short; git diff -- src/bugfix_loop/nodes.py src/bugfix_loop/llm.py src/bugfix_loop/runner.py src/bugfix_loop/state.py tests/test_verification_integrity.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 230ms:
 M src/bugfix_loop/llm.py
 M src/bugfix_loop/nodes.py
 M src/bugfix_loop/runner.py
 M src/bugfix_loop/state.py
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV41.md
?? tests/test_verification_integrity.py
diff --git a/src/bugfix_loop/llm.py b/src/bugfix_loop/llm.py
index 586be4d..9d46f53 100644
--- a/src/bugfix_loop/llm.py
+++ b/src/bugfix_loop/llm.py
@@ -212,7 +212,14 @@ def get_llm() -> LLM:
     provider = (os.environ.get(names["provider"]) or "").strip().lower()
     api_key = (os.environ.get(names["api_key"]) or "").strip()
     if not provider:
-        provider = "openai-compatible" if api_key else "mock"
+        provider = "openai-compatible" if api_key else ""
+    if not provider:
+        # #31 item 4: never silently fall back to fixed mock responses.
+        raise ValueError(
+            "no LLM provider configured: set BUGFIX_LLM_PROVIDER "
+            "(e.g. opencode / openai-compatible) or explicitly "
+            "BUGFIX_LLM_PROVIDER=mock for offline fixtures"
+        )
     if provider == "mock":
         return MockLLM()
     if provider == "opencode":
diff --git a/src/bugfix_loop/nodes.py b/src/bugfix_loop/nodes.py
index 4a4f1e9..10c0b49 100644
--- a/src/bugfix_loop/nodes.py
+++ b/src/bugfix_loop/nodes.py
@@ -157,6 +157,45 @@ def classify(state: BugFixState) -> dict:
     }
 
 
+#: Suffixes of executable/verification scripts protected from self-modification.
+_TEST_SCRIPT_SUFFIXES = frozenset(
+    {".sh", ".bat", ".cmd", ".ps1", ".py", ".js", ".ts", ".mjs", ".cjs", ".gd", ".cs"}
+)
+
+
+def _test_command_targets(test_cmd: str, repo: str) -> set[str]:
+    """Repo-relative files referenced by ``test_cmd`` (#31, item 2).
+
+    A patch must never modify the command that verifies it: such a "fix"
+    can turn any suite green without fixing the product.
+    """
+    import shlex
+
+    try:
+        tokens = shlex.split(test_cmd or "")
+    except ValueError:
+        tokens = (test_cmd or "").split()
+    targets: set[str] = set()
+    for token in tokens:
+        cleaned = token.strip("\"'")
+        if not cleaned or cleaned.startswith("-"):
+            continue
+        normalized = cleaned.replace("\\", "/")
+        if "/" not in normalized and not Path(normalized).suffix:
+            continue
+        if Path(normalized).suffix.lower() not in _TEST_SCRIPT_SUFFIXES:
+            continue
+        try:
+            safe_repo_path(repo, normalized)
+        except ValueError:
+            continue
+        posix = Path(normalized).as_posix()
+        if posix.startswith("./"):
+            posix = posix[2:]
+        targets.add(posix)
+    return targets
+
+
 def _window_around(text: str, line: int, limit: int) -> str:
     """Slice ``text`` around ``line`` (1-based), keeping at most ``limit`` chars.
 
@@ -403,6 +442,27 @@ def verify(state: BugFixState) -> dict:
             "artifact_manifest": manifest,
         }
 
+    # #31 item 2: forbid a patch from editing the command that verifies it.
+    protected = _test_command_targets(test_cmd, repo)
+    touched = {Path(p).as_posix().replace("\\", "/") for p in (state.get("patch_files") or [])}
+    try:
+        touched.update(p.replace("\\", "/") for p in patch_target_paths(patch))
+    except ValueError:
+        pass
+    overlap = sorted(protected & touched)
+    if overlap:
+        return {
+            "verify_ok": False,
+            "verify_kind": "test_tampered",
+            "verify_output": (
+                "cannot prove fix: patch modifies verification target(s): "
+                + ", ".join(overlap)
+            ),
+            "attempts": attempts + 1,
+            "log": [f"verify: rejected self-modifying test script ({', '.join(overlap)})"],
+            "artifact_manifest": manifest,
+        }
+
     adapter_name = (state.get("adapter") or "shell").strip()
     try:
         test_adapter = get_test_adapter(adapter_name)
@@ -618,6 +678,10 @@ def verify(state: BugFixState) -> dict:
 def route_verify(state: BugFixState) -> str:
     if state.get("verify_ok"):
         return "review"
+    # #31 item 1: a non-discriminating test or a self-modifying patch cannot
+    # be fixed by another retry with the same test_cmd: stop early.
+    if state.get("verify_kind") in ("cannot_prove", "test_tampered"):
+        return "escalate"
     if state.get("attempts", 0) >= state.get("max_attempts", DEFAULT_MAX_ATTEMPTS):
         return "escalate"
     return "retry"
@@ -664,6 +728,7 @@ def finalize(state: BugFixState) -> dict:
     report = "\n".join(
         [
             f"# Bugfix report: {state.get('task_id', '?')}",
+            f"- llm provider: {state.get('llm_provider') or 'unknown'}",
             f"- category: {state.get('category', '?')} / {state.get('severity', '?')}",
             f"- attempts: {state.get('attempts', 0)}",
             f"- verify: {'ok' if state.get('verify_ok') else 'failed'}",
@@ -688,6 +753,7 @@ _VERIFY_KIND_LABELS = {
     "test_failed": "鐞涖儰绔甸崥搴㈢ゴ鐠囨洑绮涙径杈Е",
     "patch_failed": "鐞涖儰绔垫稉宥呭讲鎼存梻鏁?,
     "cannot_prove": "閺冪姵纭剁拠浣规娣囶喖顦查敍鍫熺ゴ鐠囨洑绗夐崠鍝勫瀻缂傛椽娅￠幋鏍繁鐏?test_cmd閿?,
+    "test_tampered": "鐞涖儰绔垫穱顔芥暭娴滃棝鐛欑拠浣告嚒娴犮倗娈戦惄顔界垼閺傚洣娆㈤敍鍫ｅ殰閹存垿鐛欑拠渚婄礉閹锋帞绮烽敍?,
     "environment": "妤犲矁鐦夐悳顖氼暔瀵倸鐖堕敍鍫ユ姜娴溠冩惂缂傛椽娅￠敍?,
 }
 
@@ -695,8 +761,12 @@ _VERIFY_KIND_LABELS = {
 def escalate(state: BugFixState) -> dict:
     kind = state.get("verify_kind") or ""
     label = _VERIFY_KIND_LABELS.get(kind, "閺堫亞鐓￠敍鍫熸＋缁捐法鈻奸弮鐘插瀻缁紮绱?)
+    allow_write = state.get("allow_write") is True
+    failure_kind = "verify-failed" if allow_write else "write-denied"
     report = (
         f"# Bugfix escalated: {state.get('task_id', '?')}\n"
+        f"- llm provider: {state.get('llm_provider') or 'unknown'}\n"
+        f"- allow_write: {str(allow_write).lower()} (failure: {failure_kind})\n"
         f"- attempts: {state.get('attempts', 0)}/{state.get('max_attempts', DEFAULT_MAX_ATTEMPTS)}\n"
         f"- verify kind: {label}" + (f" ({kind})" if kind else "") + "\n"
         f"- last verify output:\n```\n{state.get('verify_output', '')[-4000:]}\n```\n"
@@ -706,6 +776,7 @@ def escalate(state: BugFixState) -> dict:
     return {
         "status": "failed",
         "approved": False,
+        "failure_kind": failure_kind,
         "report": report,
         "artifacts": [artifact] if artifact else [],
         "log": ["escalate: retry budget exhausted"],
diff --git a/src/bugfix_loop/runner.py b/src/bugfix_loop/runner.py
index 087eb60..0d91cc4 100644
--- a/src/bugfix_loop/runner.py
+++ b/src/bugfix_loop/runner.py
@@ -672,7 +672,9 @@ def run_task(
 
         config = {"recursion_limit": _recursion_limit(state)}
         try:
-            graph = build_graph(llm or get_llm(), dag=spec.dag)
+            active_llm = llm or get_llm()
+            state["llm_provider"] = getattr(active_llm, "name", None) or type(active_llm).__name__
+            graph = build_graph(active_llm, dag=spec.dag)
             result = graph.invoke(state, config=config)
             if auto_approve and result.get("status") == "awaiting_approval":
                 result = graph.invoke({**result, "mode": "finalize"}, config=config)
diff --git a/src/bugfix_loop/state.py b/src/bugfix_loop/state.py
index bb45bc5..9361070 100644
--- a/src/bugfix_loop/state.py
+++ b/src/bugfix_loop/state.py
@@ -102,7 +102,9 @@ class BugFixState(TypedDict, total=False):
     repeat: int                    # post-patch test must pass this many times in a row
     ignore: list[str]              # extra sandbox/grep ignores (globs, project config)
     artifact_globs: list[str]      # files matched in the sandbox are archived per run
-    verify_kind: str              # ok | test_failed | patch_failed | cannot_prove | environment
+    verify_kind: str              # ok | test_failed | patch_failed | cannot_prove | test_tampered | environment
+    failure_kind: str             # write-denied | verify-failed (escalate)
+    llm_provider: str             # provider name recorded for the audit report
 
     # --- runtime control ---
     mode: str                      # "fix" | "finalize" | "rework"閿涘牆鍙嗛崣锝嗗付閸掕绱?

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "def (safe_repo_path|patch_target_paths)|def run_task|except Exception|failure_snapshot|_RESULT_FIELDS|get_llm|verify_kind|route_verify" src/bugfix_loop tests' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content tests/test_verification_integrity.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/nodes.py | Select-Object -Skip 360 -First 390' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV41.md' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 180ms:
tests\test_verification_integrity.py:91:        self.assertEqual(result["verify_kind"], "test_tampered")
tests\test_verification_integrity.py:93:        self.assertEqual(nodes.route_verify(result), "escalate")
tests\test_verification_integrity.py:96:    def test_route_verify_stops_on_cannot_prove(self):
tests\test_verification_integrity.py:97:        state = {"verify_ok": False, "verify_kind": "cannot_prove", "attempts": 1, "max_attempts": 3}
tests\test_verification_integrity.py:98:        self.assertEqual(nodes.route_verify(state), "escalate")
tests\test_verification_integrity.py:108:                    "verify_kind": "test_tampered",
tests\test_verification_integrity.py:126:                llm_mod.get_llm()
tests\test_verification_integrity.py:135:            llm = llm_mod.get_llm()
tests\test_bugfix_loop.py:243:    except Exception as exc:  # noqa: BLE001 - report it to the parent process
tests\test_bugfix_loop.py:1501:        with mock.patch.object(runner_mod, "get_llm", return_value=stub), \
tests\test_bugfix_loop.py:1546:            with mock.patch.object(runner_mod, "get_llm", return_value=llm), \
tests\test_bugfix_loop.py:1566:    def test_failure_snapshot_is_saved_while_lock_is_held(self):
tests\test_bugfix_loop.py:1589:        with mock.patch.object(runner_mod, "get_llm", return_value=MockLLM()), \
tests\test_opencode_config.py:259:    def test_get_llm_uses_the_local_opencode_server(self):
tests\test_opencode_config.py:272:            llm = llm_mod.get_llm()
tests\test_patch_apply.py:369:    def test_verify_kind_ok_on_red_then_green(self):
tests\test_patch_apply.py:372:        self.assertEqual(result["verify_kind"], "ok")
tests\test_patch_apply.py:380:        self.assertEqual(result["verify_kind"], "environment")
tests\test_patch_apply.py:400:        self.assertEqual(result["verify_kind"], "patch_failed")
tests\test_patch_apply.py:408:        self.assertEqual(result["verify_kind"], "environment")
tests\test_patch_apply.py:419:        self.assertEqual(result["verify_kind"], "patch_failed")
tests\test_patch_apply.py:428:                "verify_kind": "environment",
tests\test_patch_apply.py:1370:            except Exception as exc:  # noqa: BLE001 - recorded for the assertions
tests\test_adapters.py:214:            except Exception as exc:  # noqa: BLE001 - must fail the test
tests\test_engine_parity.py:37:from bugfix_loop.runner import _RESULT_FIELDS  # noqa: E402
tests\test_engine_parity.py:197:        return {field: data.get(field) for field in _RESULT_FIELDS}
src/bugfix_loop\nodes.py:427:            "verify_kind": "cannot_prove",
src/bugfix_loop\nodes.py:438:            "verify_kind": "cannot_prove",
src/bugfix_loop\nodes.py:456:            "verify_kind": "test_tampered",
src/bugfix_loop\nodes.py:472:            "verify_kind": "environment",
src/bugfix_loop\nodes.py:485:            "verify_kind": "environment",
src/bugfix_loop\nodes.py:548:                    "verify_kind": "patch_failed",
src/bugfix_loop\nodes.py:563:                    "verify_kind": "cannot_prove",
src/bugfix_loop\nodes.py:577:                    "verify_kind": "environment",
src/bugfix_loop\nodes.py:594:                    "verify_kind": "patch_failed",
src/bugfix_loop\nodes.py:613:                        "verify_kind": "test_failed",
src/bugfix_loop\nodes.py:650:                "verify_kind": "ok" if ok else "test_failed",
src/bugfix_loop\nodes.py:661:            "verify_kind": "environment",
src/bugfix_loop\nodes.py:670:            "verify_kind": "patch_failed",
src/bugfix_loop\nodes.py:678:def route_verify(state: BugFixState) -> str:
src/bugfix_loop\nodes.py:683:    if state.get("verify_kind") in ("cannot_prove", "test_tampered"):
src/bugfix_loop\nodes.py:750:#: Human labels for ``verify_kind`` in the escalation report.
src/bugfix_loop\nodes.py:762:    kind = state.get("verify_kind") or ""
src/bugfix_loop\llm.py:204:def get_llm() -> LLM:
src/bugfix_loop\llm.py:253:    "get_llm",
src/bugfix_loop\cli.py:130:    except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
src/bugfix_loop\graph.py:47:        nodes.route_verify,
src/bugfix_loop\runner.py:35:from .llm import get_llm
src/bugfix_loop\runner.py:70:_RESULT_FIELDS = (
src/bugfix_loop\runner.py:556:    return _session.project(state, _RESULT_FIELDS)
src/bugfix_loop\runner.py:566:def _save_failure_snapshot(
src/bugfix_loop\runner.py:572:    except Exception as save_exc:  # noqa: BLE001 - the original exception wins
src/bugfix_loop\runner.py:599:def run_task(
src/bugfix_loop\runner.py:675:            active_llm = llm or get_llm()
src/bugfix_loop\runner.py:681:        except Exception as exc:
src/bugfix_loop\runner.py:683:            _save_failure_snapshot(home, thread_id, state, exc)
src/bugfix_loop\runner.py:729:            graph = build_graph(llm or get_llm(), dag=_dag_from_state(state))
src/bugfix_loop\runner.py:731:        except Exception as exc:
src/bugfix_loop\runner.py:732:            _save_failure_snapshot(home, thread_id, state, exc)
src/bugfix_loop\task.py:299:    verify_kind: str = ""
src/bugfix_loop\task.py:321:            "verify_kind",
src/bugfix_loop\task.py:369:            "verify_kind": self.verify_kind,
src/bugfix_loop\state.py:105:    verify_kind: str              # ok | test_failed | patch_failed | cannot_prove | test_tampered | environment
src/bugfix_loop\probe.py:596:            except Exception:  # noqa: BLE001 - best effort cleanup
src/bugfix_loop\probe.py:600:                except Exception:  # noqa: BLE001

 succeeded in 173ms:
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


if __name__ == "__main__":
    unittest.main()


exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/llm.py | Select-Object -Skip 185 -First 85; Get-Content tests/test_verification_integrity.py | Select-Object -Skip 110 -First 75' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/runner.py | Select-Object -Skip 540 -First 220' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "def (safe_repo_path|patch_target_paths|check_rel_path|patch_real_path)" src/bugfix_loop; Get-Content src/bugfix_loop/tools.py | Select-Object -Skip 1 -First 160' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/graph.py; Get-Content src/bugfix_loop/nodes.py | Select-Object -Skip 690 -First 110' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 230ms:
        return ""
    token = base64.b64encode(f"opencode:{password}".encode("utf-8")).decode("ascii")
    return f"Basic {token}"


def _opencode_model() -> str:
    """``provider/model`` from the bugfix env or OpenCode's own config."""
    override = (os.environ.get(f"{ENV_PREFIX}_MODEL") or "").strip()
    if override:
        return override
    try:
        from .opencode_config import find_config, load_json_file

        return str(load_json_file(find_config()).get("model") or "")
    except ValueError:
        return ""


def get_llm() -> LLM:
    """Build the LLM from the environment (see module docstring).

    The mock provider keeps this project's business fixtures: a bare framework
    mock would return free text and the nodes expect structured JSON.
    """
    load_env()
    names = env_names(ENV_PREFIX)
    provider = (os.environ.get(names["provider"]) or "").strip().lower()
    api_key = (os.environ.get(names["api_key"]) or "").strip()
    if not provider:
        provider = "openai-compatible" if api_key else ""
    if not provider:
        # #31 item 4: never silently fall back to fixed mock responses.
        raise ValueError(
            "no LLM provider configured: set BUGFIX_LLM_PROVIDER "
            "(e.g. opencode / openai-compatible) or explicitly "
            "BUGFIX_LLM_PROVIDER=mock for offline fixtures"
        )
    if provider == "mock":
        return MockLLM()
    if provider == "opencode":
        # Subscription model through the local OpenCode server: the login
        # check and the generate endpoint live in the framework.
        from loop_graph_core.subscription import OpenCodeServerLLM

        registration = _service_registration()
        base_url = (os.environ.get("LOOP_OPENCODE_SERVER_URL") or "").strip() or _service_url()
        auth = _service_auth(registration)
        return OpenCodeServerLLM(
            base_url=base_url or None,
            model=_opencode_model() or None,
            headers={"Authorization": auth} if auth else {},
        )
    return chat_from_env(prefix=ENV_PREFIX)


__all__ = [
    "ANTHROPIC_BASE_URL",
    "ENV_PREFIX",
    "LLM",
    "LLMError",
    "LLMPermanentError",
    "LLMResponseError",
    "LLMTransientError",
    "AnthropicLLM",
    "MockLLM",
    "OpenAICompatLLM",
    "env_names",
    "get_llm",
    "llm_timeout",
    "load_env",
]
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


if __name__ == "__main__":
    unittest.main()

 succeeded in 219ms:
            )
        migrated = step(migrated)
        version += 1
    migrated["schema_version"] = STATE_SCHEMA_VERSION
    # Older checkpoints have no blackboard: a node's first patch must still go
    # through merge_shared (size limit, versioning), not a raw assignment.
    migrated.setdefault("shared", {"version": 0, "values": {}, "history": []})
    return migrated


# --------------------------------------------------------------------------- #
# runner
# --------------------------------------------------------------------------- #

def to_result(state: dict) -> dict:
    return _session.project(state, _RESULT_FIELDS)


def _failed_snapshot(state: dict, exc: BaseException) -> dict:
    """State persisted when the graph (or its setup) blows up mid-run."""
    log = list(state.get("log") or [])
    log.append(f"invoke_error: {type(exc).__name__}: {exc}")
    return {**state, "status": "failed", "log": log}


def _save_failure_snapshot(
    home: str | Path, thread_id: str, state: dict, exc: BaseException
) -> None:
    """Best-effort snapshot; a failing save must never mask the original error."""
    try:
        save_state(home, thread_id, _failed_snapshot(state, exc))
    except Exception as save_exc:  # noqa: BLE001 - the original exception wins
        print(
            f"bugfix-loop: error: could not persist the failure snapshot for "
            f"thread {thread_id!r}: {save_exc}",
            file=sys.stderr,
        )


# ``run_task`` / ``resume`` stay local instead of using ``session.run_thread``
# / ``resume_thread``: this project's human gate is the ``mode`` field (fix /
# finalize / rework) rather than ``entry_mode``, the failure snapshot keeps its
# ``invoke_error`` audit line, and a thread conflict must stay a ``ValueError``
# -- all part of the CLI/state contract.  The reusable pieces (persistable
# view, result projection, thread lock, atomic state writes) are the
# framework's.

def _opencode_session_id() -> str:
    """Session id injected by OpenCode's shell tool (empty outside OpenCode)."""
    return (os.environ.get("OPENCODE_SESSION_ID") or "").strip()


def _dag_from_state(state: dict):
    """The DAG persisted in a thread's state (None = the default graph)."""
    raw = state.get("dag")
    return DagSpec.from_dict(raw) if raw else None


def run_task(
    task_path: str | Path,
    home: str | Path = ".",
    thread_id: str | None = None,
    auto_approve: bool = False,
    max_attempts: int | None = None,
    llm=None,
    session_id: str | None = None,
) -> dict:
    """Run one task to a terminal state (or the human gate) and persist it.

    ``session_id`` records the OpenCode session that launched the run so the
    TUI plugin can attribute the thread (default: ``OPENCODE_SESSION_ID``).
    """
    task = load_task(task_path)
    task = _apply_project_config(task, load_project_config(task.get("repo") or "."))
    _check_task_types(task)
    spec = TaskSpec.from_task_dict(task)
    # The state keeps the resolved budget (load_task no longer injects it, so
    # the explicit flag stays truthful -- rev32 M3).
    task.setdefault("max_attempts", spec.max_attempts)
    if spec.dag is not None:
        # Fail before opening a thread: a bad DAG is a task error, not a run.
        # A cyclic DAG needs an explicit retry budget (rev31 M3).
        validate_dag(
            spec.dag,
            max_attempts=spec.max_attempts if spec.max_attempts_explicit else None,
            router_targets=router_targets(),
        )
    if max_attempts is not None:
        if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
            raise ValueError(f"max_attempts must be an int >= 1, got {max_attempts!r}")
        task["max_attempts"] = max_attempts
    thread_id = validate_thread_id(thread_id or new_thread_id(task))
    artifacts_dir = thread_dir(home, thread_id)
    with thread_lock(home, thread_id):
        # ``.lock`` itself lives in this directory and must not count as payload.
        if artifacts_dir.exists() and any(
            child.name != LOCK_FILENAME for child in artifacts_dir.iterdir()
        ):
            raise ValueError(
                f"thread directory already exists and is not empty: {artifacts_dir}; "
                "pick another thread id"
            )
        artifacts_dir.mkdir(parents=True, exist_ok=True)

        state = {
            **task,
            "mode": "fix",
            "attempts": 0,
            "thread_id": thread_id,
            "artifacts_dir": str(artifacts_dir),
            "artifacts": [],
            "log": [],
        }
        # Attribution is written from trusted sources only: a task.json field
        # must never impersonate an OpenCode session (review rev22, M1).
        state.pop("session_id", None)
        # A task.json cannot pre-seed the blackboard either (rev31 M5): the
        # initial board is always empty, so every write goes through the reducer.
        state.pop("shared", None)
        state["shared"] = {"version": 0, "values": {}, "history": []}
        recorded_session = _opencode_session_id() if session_id is None else session_id.strip()
        if recorded_session:
            state["session_id"] = recorded_session
        if spec.dag is not None:
            # Persist the actual DAG so inspect / resume use the same graph.
            state["dag"] = spec.dag.to_dict()
        # The plugin compares this absolute path; task repo may stay "." (M5).
        state["project_dir"] = str(Path(task.get("repo") or ".").expanduser().resolve())
        # Checkpoint the thread before the graph runs so a crash mid-invoke
        # still leaves something on disk (overwritten by the failure snapshot).
        save_state(home, thread_id, state)

        config = {"recursion_limit": _recursion_limit(state)}
        try:
            active_llm = llm or get_llm()
            state["llm_provider"] = getattr(active_llm, "name", None) or type(active_llm).__name__
            graph = build_graph(active_llm, dag=spec.dag)
            result = graph.invoke(state, config=config)
            if auto_approve and result.get("status") == "awaiting_approval":
                result = graph.invoke({**result, "mode": "finalize"}, config=config)
        except Exception as exc:
            # The snapshot save happens while the thread lock is still held.
            _save_failure_snapshot(home, thread_id, state, exc)
            raise

        save_state(home, thread_id, result)
    return to_result(result)


def resume(
    thread_id: str,
    approved: bool,
    reason: str = "",
    home: str | Path = ".",
    llm=None,
) -> dict:
    """Human decision on a gated thread: approve 鈫?finalize, reject 鈫?rework."""
    thread_id = validate_thread_id(thread_id)
    # The existence decision lives inside the lock: a concurrent ``run`` may
    # still be initialising this thread (lock held, state not yet written).
    # ``cleanup_if_unused`` removes a freshly created empty thread dir again
    # when there turns out to be no state to resume.
    with thread_lock(home, thread_id, cleanup_if_unused=True):
        state = load_state(home, thread_id)
        if state.get("status") != "awaiting_approval":
            raise ValueError(
                f"thread {thread_id!r} is not awaiting approval "
                f"(status={state.get('status')!r}); nothing to resume"
            )
        # Never trust the persisted path: it may come from another machine/home.
        state["artifacts_dir"] = str(thread_dir(home, thread_id))
        if approved:
            state["mode"] = "finalize"
        else:
            state["mode"] = "rework"
            state["attempts"] = int(state.get("attempts", 0)) + 1
            state["reject_reason"] = reason
            state["verify_ok"] = False
            state["review_verdict"] = ""
            state["review_notes"] = ""
            note = f"rejected by reviewer: {reason}" if reason else "rejected by reviewer"
            previous = str(state.get("verify_output") or "")
            state["verify_output"] = f"{previous}\n{note}".strip()
            # Append-only audit trail; ``reject_reason`` only keeps the latest.
            state["log"] = [*(state.get("log") or []), f"resume: {note}"]

        config = {"recursion_limit": _recursion_limit(state)}
        try:
            graph = build_graph(llm or get_llm(), dag=_dag_from_state(state))
            result = graph.invoke(state, config=config)
        except Exception as exc:
            _save_failure_snapshot(home, thread_id, state, exc)
            raise

        save_state(home, thread_id, result)
    return to_result(result)


def inspect(thread_id: str, home: str | Path = ".") -> dict:
    """Compact thread summary (status + last 10 log lines)."""
    thread_id = validate_thread_id(thread_id)
    state = load_state(home, thread_id)
    log = state.get("log") or []
    return {
        "thread_id": thread_id,
        "status": state.get("status"),
        "attempts": state.get("attempts"),
        "category": state.get("category"),
        "review_verdict": state.get("review_verdict"),
        "report": state.get("report"),
        "artifacts": state.get("artifacts"),
        "artifact_manifest": state.get("artifact_manifest") or [],
        "log": log[-10:],
    }


# --------------------------------------------------------------------------- #
# patch application (apply subcommand)
# --------------------------------------------------------------------------- #
#

 succeeded in 217ms:
"""Graph assembly for the bugfix loop.

The graph is deliberately flat: the only cycles are the retry edges from
``verify`` / ``review`` back to ``locate``.  Human approval is a *state*
(``status == "awaiting_approval"``) instead of a LangGraph ``interrupt`` so a
run can be resumed from a JSON checkpoint in a different process.

Since the loop-graph-core migration the graph is declared once as a framework
``GraphSpec`` and compiled by ``loop_graph_core.graph.compile_graph``:
LangGraph when installed, the zero-dependency minigraph otherwise.  The
framework owns the ``phase`` / ``events`` bookkeeping, so the entry control
field is ``mode`` (fix / finalize / rework).

Since #30 P1 the stage graph comes from :mod:`bugfix_loop.task`'s ``DagSpec``
(``DEFAULT_DAG`` reproduces the historical graph exactly).
"""

from __future__ import annotations

from loop_graph_core.graph import END, GraphSpec, compile_graph, extract_reducers

from . import nodes, runtime
from .state import BugFixState
from .task import DEFAULT_DAG, DagSpec, validate_dag
from .tool_agent import investigate_node

#: Step budget when the caller does not pass ``recursion_limit`` in config.
_MAX_STEPS = 512


def _bind(fn, llm):
    def inner(state):
        return fn({**state, "_llm": llm})

    return inner


def _route_intake(state: BugFixState) -> str:
    return "end" if state.get("status") == "failed" else "classify"


#: Stages with a conditional router: stage -> (router, target mapping).
#: The mapping covers every possible router result (END included).
STAGE_ROUTERS = {
    "intake": (_route_intake, {"end": END, "classify": "classify"}),
    "verify": (
        nodes.route_verify,
        {"review": "review", "retry": "locate", "escalate": "escalate"},
    ),
    "review": (
        nodes.route_review,
        {"gate": "gate", "retry": "locate", "escalate": "escalate"},
    ),
}


#: Stages implemented outside ``nodes`` (the tool loop, #30 P3).
STAGE_IMPLS = {"investigate": investigate_node}


def router_targets() -> dict[str, tuple[str, ...]]:
    """Non-END targets of every router (used by DAG validation)."""
    return {
        stage: tuple(target for target in mapping.values() if target not in ("__end__", END))
        for stage, (_, mapping) in STAGE_ROUTERS.items()
    }


def _mapped(router, mapping: dict[str, str]):
    """Adapt a ``(router, path_map)`` pair to a framework router.

    The framework router returns the next node name (or ``END``) directly, so
    the historical path-map indirection is resolved here; an unmapped target is
    a hard error instead of a silent stop.
    """

    def route(state):
        target = router(state)
        if target not in mapping:
            raise KeyError(f"unmapped conditional target: {target!r}")
        value = mapping[target]
        return END if value in ("__end__", END) else value

    return route


def _entry_router(dag: DagSpec):
    """``mode`` -> entry stage (finalize / rework fall back when absent)."""

    def route(state):
        mode = state.get("mode") or "fix"
        if mode == "finalize":
            if not dag.node("finalize"):
                raise ValueError("mode='finalize' needs a 'finalize' stage in the dag")
            return "finalize"
        if mode == "rework":
            if not dag.node("locate"):
                raise ValueError("mode='rework' needs a 'locate' stage in the dag")
            return "locate"
        return dag.entry

    return route


def build_graph(llm, dag: DagSpec | None = None):
    """Assemble and compile the bug-fix loop for a given LLM instance."""
    dag = dag or DEFAULT_DAG
    validate_dag(dag, max_attempts=1, router_targets=router_targets())
    graph_nodes = {"entry": _bind(nodes.entry, llm)}
    edges: dict[str, str] = {}
    conditional_edges = {"entry": _entry_router(dag)}
    for node in dag.nodes:
        impl = STAGE_IMPLS.get(node.stage) or getattr(nodes, node.stage)
        graph_nodes[node.stage] = _bind(impl, llm)
        router = STAGE_ROUTERS.get(node.stage)
        if router is not None:
            router_fn, mapping = router
            conditional_edges[node.stage] = _mapped(router_fn, mapping)
        elif node.next:
            edges[node.stage] = node.next[0]
        else:
            edges[node.stage] = END
    spec = GraphSpec(
        entry="entry",
        nodes=graph_nodes,
        edges=edges,
        conditional_edges=conditional_edges,
    )
    return compile_graph(
        spec,
        max_steps=_MAX_STEPS,
        engine=runtime.resolve_engine(),
        # Annotated reducers锛坅rtifacts / log / artifact_manifest 杩藉姞鍨嬶級銆?
        reducers=extract_reducers(BugFixState),
    )
    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
    system = (
        "[review] You adversarially review bug-fix patches. "
        "Reply with JSON: {\"verdict\": one of [pass, warn, fail], \"notes\": str}"
    )
    user = (
        f"Bug: {state.get('bug')}\nPatch:\n{state.get('patch', '')[:6000]}\n"
        f"Verification output:\n{state.get('verify_output', '')[-3000:]}"
    )
    data = _parse_json(llm.complete(system, user, json_mode=True))
    verdict = data.get("verdict", "warn")
    return {
        "review_verdict": verdict,
        "review_notes": data.get("notes", ""),
        # A failed review consumes one attempt so the retry cycle always
        # converges to escalate instead of looping forever.
        "attempts": state.get("attempts", 0) + (1 if verdict == "fail" else 0),
        "log": [f"review: {verdict}"],
    }


def route_review(state: BugFixState) -> str:
    if state.get("review_verdict") == "fail":
        if state.get("attempts", 0) >= state.get("max_attempts", DEFAULT_MAX_ATTEMPTS):
            return "escalate"
        return "retry"
    return "gate"


def gate(state: BugFixState) -> dict:
    return {
        "status": "awaiting_approval",
        "log": ["gate: waiting for human approval (resume with --approve/--reject)"],
    }


def finalize(state: BugFixState) -> dict:
    report = "\n".join(
        [
            f"# Bugfix report: {state.get('task_id', '?')}",
            f"- llm provider: {state.get('llm_provider') or 'unknown'}",
            f"- category: {state.get('category', '?')} / {state.get('severity', '?')}",
            f"- attempts: {state.get('attempts', 0)}",
            f"- verify: {'ok' if state.get('verify_ok') else 'failed'}",
            f"- review: {state.get('review_verdict', '?')} {state.get('review_notes', '')}",
            f"- patch files: {', '.join(state.get('patch_files', [])) or 'none'}",
            f"- hypothesis: {state.get('hypothesis', '')}",
        ]
    )
    artifact = _write_artifact(state, "report.md", report)
    return {
        "status": "done",
        "approved": True,
        "report": report,
        "artifacts": [artifact] if artifact else [],
        "log": ["finalize: approved"],
    }


#: Human labels for ``verify_kind`` in the escalation report.
_VERIFY_KIND_LABELS = {
    "ok": "楠岃瘉閫氳繃",
    "test_failed": "琛ヤ竵鍚庢祴璇曚粛澶辫触",
    "patch_failed": "琛ヤ竵涓嶅彲搴旂敤",
    "cannot_prove": "鏃犳硶璇佹槑淇锛堟祴璇曚笉鍖哄垎缂洪櫡鎴栫己灏?test_cmd锛?,
    "test_tampered": "琛ヤ竵淇敼浜嗛獙璇佸懡浠ょ殑鐩爣鏂囦欢锛堣嚜鎴戦獙璇侊紝鎷掔粷锛?,
    "environment": "楠岃瘉鐜寮傚父锛堥潪浜у搧缂洪櫡锛?,
}


def escalate(state: BugFixState) -> dict:
    kind = state.get("verify_kind") or ""
    label = _VERIFY_KIND_LABELS.get(kind, "鏈煡锛堟棫绾跨▼鏃犲垎绫伙級")
    allow_write = state.get("allow_write") is True
    failure_kind = "verify-failed" if allow_write else "write-denied"
    report = (
        f"# Bugfix escalated: {state.get('task_id', '?')}\n"
        f"- llm provider: {state.get('llm_provider') or 'unknown'}\n"
        f"- allow_write: {str(allow_write).lower()} (failure: {failure_kind})\n"
        f"- attempts: {state.get('attempts', 0)}/{state.get('max_attempts', DEFAULT_MAX_ATTEMPTS)}\n"
        f"- verify kind: {label}" + (f" ({kind})" if kind else "") + "\n"
        f"- last verify output:\n```\n{state.get('verify_output', '')[-4000:]}\n```\n"
        f"- review notes: {state.get('review_notes', '')}\n"
    )
    artifact = _write_artifact(state, "escalation.md", report)
    return {
        "status": "failed",
        "approved": False,
        "failure_kind": failure_kind,
        "report": report,
        "artifacts": [artifact] if artifact else [],
        "log": ["escalate: retry budget exhausted"],
    }

 succeeded in 279ms:

The general-purpose pieces live in ``loop_graph_core.toolkit`` and are
re-exported here under their historical names (``process`` / ``repo`` /
``patch``).  Only the bugfix-loop specific extensions stay local:

- ``run_cmd`` adds the ``max_output`` knob: ``None`` asks for the full text,
  which the upstream command cannot return (it always caps at ``MAX_OUTPUT``);
- ``repo_sandbox`` / ``grep_repo`` honour the project's ``.bugfixignore``
  (repo-relative globs -- the upstream ``ignore=`` matches bare names only and
  its grep only takes directory names), and the sandbox keeps the
  ``bugfix-sandbox-`` temp prefix that verify output is normalised against;
- ``archive_artifact`` is this project's artifact archiver.
"""

from __future__ import annotations

import fnmatch
import os
import re
import shutil
import subprocess
import tempfile
from contextlib import contextmanager
from pathlib import Path

from loop_graph_core.toolkit import process as _process
from loop_graph_core.toolkit import repo as _repo
from loop_graph_core.toolkit.patch import (
    PatchEntry,
    check_rel_path,
    find_patch,
    parse_patch,
    patch_real_path,
    patch_target_paths,
    patch_unavailable_reason,
)

DEFAULT_TIMEOUT = _process.DEFAULT_TIMEOUT
MAX_READ_BYTES = _repo.MAX_READ_BYTES
MAX_GREP_BYTES = _repo.MAX_GREP_BYTES
SKIP_DIRS = _repo.SKIP_DIRS

#: Directories grep_repo never descends into: VCS/deps (SKIP_DIRS) plus this
#: project's own state, virtualenv and build output. Thread artifacts contain
#: old patches; searching them feeds hallucinations into the next round.
_GREP_SKIP_DIRS = frozenset(
    os.path.normcase(name)
    for name in {
        *SKIP_DIRS,
        ".git",
        ".bugfix-loop",
        ".venv",
        "venv",
        "node_modules",
        "__pycache__",
        "dist",
        "build",
        ".cache",
    }
)

#: Upstream helpers re-exported under the names this project has always used.
read_text = _repo.read_text
safe_repo_path = _repo.safe_repo_path
extract_keywords = _repo.extract_keywords

#: Project-level ignore file (one glob per line, ``#`` comments, ``dir/`` ok).
BUGFIXIGNORE_FILENAME = ".bugfixignore"

#: Always excluded from the verification sandbox, regardless of the project.
_DEFAULT_SANDBOX_IGNORES = (".git", ".bugfix-loop", "__pycache__", "*.pyc")

#: Binary suffixes the grepper skips.
_BINARY_SUFFIXES = frozenset(
    {".png", ".jpg", ".jpeg", ".gif", ".webp", ".fbx", ".wav", ".mp3", ".zip"}
)


def run_cmd(
    cmd: str,
    cwd: str | None = None,
    timeout: int = DEFAULT_TIMEOUT,
    input_text: str | None = None,
    max_output: int | None = 20_000,
) -> tuple[int, str]:
    """Run a shell command, returning (exit_code, combined_output).

    Thin wrapper over ``loop_graph_core.toolkit.process.run_cmd``;
    ``input_text`` is fed to the command on stdin (used to pipe a patch into
    ``patch`` / ``git apply``).  ``max_output`` is the local extension: it
    keeps the tail of the output, and ``None`` (or a cap above the upstream
    ``MAX_OUTPUT``) needs the uncapped local call below.
    """
    if max_output is not None and 0 < max_output <= _process.MAX_OUTPUT:
        code, output = _process.run_cmd(
            cmd, cwd=cwd, timeout=timeout, input_text=input_text
        )
        return code, output[-max_output:]
    code, output = _run_cmd_full(cmd, cwd=cwd, timeout=timeout, input_text=input_text)
    if max_output is not None:
        output = output[-max_output:] if max_output else output
    return code, output


def _run_cmd_full(
    cmd: str,
    cwd: str | None = None,
    timeout: int = DEFAULT_TIMEOUT,
    input_text: str | None = None,
) -> tuple[int, str]:
    """Uncapped ``run_cmd`` (the upstream helper always truncates at 20k)."""
    try:
        proc = subprocess.run(
            cmd,
            shell=True,
            cwd=cwd,
            capture_output=True,
            input=input_text,
            text=True,
            timeout=timeout,
            encoding="utf-8",
            errors="replace",
        )
        return proc.returncode, (proc.stdout or "") + (proc.stderr or "")
    except subprocess.TimeoutExpired:
        return 124, f"timeout after {timeout}s: {cmd}"
    except OSError as exc:
        return 127, f"failed to run {cmd!r}: {exc}"


@contextmanager
def repo_sandbox(repo: str | Path, extra_ignores=()):
    """Yield a throw-away copy of ``repo`` and always clean it up.

    ``.git`` is not copied (the copy is not a git worktree: verification uses
    ``patch``), nor is the bugfix-loop state or byte-code caches.  Names are
    excluded when they match the project's ``.bugfixignore`` (globs, one per
    line) or ``extra_ignores`` (task/config level).  Symlinks are preserved as
    links; callers must reject links that point outside the copy.
    """
    source = Path(repo).expanduser().resolve()
    if not source.is_dir():
        raise ValueError(f"repository is not a directory: {source}")
    patterns = [*_DEFAULT_SANDBOX_IGNORES, *load_bugfixignore(source), *extra_ignores]
    ignore = _ignore_matcher(patterns, source)
    sandbox = Path(tempfile.mkdtemp(prefix="bugfix-sandbox-"))
    try:
        shutil.copytree(
            source,
            sandbox,
            symlinks=True,
            dirs_exist_ok=True,
            ignore=ignore,
        )
        yield sandbox
    finally:
        shutil.rmtree(sandbox, ignore_errors=True)


def load_bugfixignore(root: str | Path) -> list[str]:

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content tests/test_bugfix_loop.py | Select-Object -Skip 1545 -First 85' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "def safe_repo_path|def patch_target_paths|def check_rel_path|def patch_real_path" .venv/Lib/site-packages/loop_graph_core' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 180ms:
            with mock.patch.object(runner_mod, "get_llm", return_value=llm), \
                    mock.patch.object(_lg_llm, "_sleep", lambda _delay: None), \
                    contextlib.redirect_stdout(stdout), \
                    contextlib.redirect_stderr(stderr):
                code = cli.main(
                    ["--home", str(self.home), "run", "--task", self.write_task()]
                )
            self.assertEqual(server.requests, 1)
        self.assertEqual(code, 1)
        self.assertEqual(stdout.getvalue(), "")
        self.assertNotIn("Traceback", stderr.getvalue())
        state = self._single_thread_state()
        self.assertEqual(state["status"], "failed")
        self.assertTrue(
            any(
                "invoke_error" in line and "401" in line
                for line in state["log"]
            )
        )

    def test_failure_snapshot_is_saved_while_lock_is_held(self):
        observed = []
        real_save = runner_mod.save_state

        def probing_save(home, thread_id, state):
            held = _lock_is_held(runner_mod.thread_lock_path(home, thread_id))
            observed.append((state.get("status"), held))
            return real_save(home, thread_id, state)

        with mock.patch.object(runner_mod, "save_state", probing_save):
            with self.assertRaises(LLMTransientError):
                run_task(self.write_task(), home=self.home, llm=_AlwaysTransientLLM())
        failed_saves = [held for status, held in observed if status == "failed"]
        self.assertTrue(failed_saves, observed)
        self.assertTrue(all(failed_saves), observed)

    def test_verify_failure_cli_exit_0(self):
        from bugfix_loop import cli

        stdout = io.StringIO()
        task = self.write_task(
            test_cmd=f'"{sys.executable}" -c "import sys; sys.exit(1)"', max_attempts=1
        )
        with mock.patch.object(runner_mod, "get_llm", return_value=MockLLM()), \
                contextlib.redirect_stdout(stdout):
            code = cli.main(["--home", str(self.home), "run", "--task", task])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(stdout.getvalue())["status"], "failed")

    # -- iteration 01: LLM retry / classification (local stub) ----------

    def _openai_llm(self, base):
        return OpenAICompatLLM(
            base_url=base + "/v1", api_key="k", model="m", timeout=5
        )

    def test_retry_on_500_then_success(self):
        openai_body = json.dumps({"choices": [{"message": {"content": "hello"}}]})
        anthropic_body = json.dumps({"content": [{"type": "text", "text": "hello"}]})
        for provider, ok_body in (("openai", openai_body), ("anthropic", anthropic_body)):
            with self.subTest(provider=provider), stub_llm_server(
                [{"status": 500, "body": "boom"}, {"status": 200, "body": ok_body}]
            ) as (server, base):
                sleeps = []
                with mock.patch.object(_lg_llm, "_sleep", sleeps.append):
                    if provider == "openai":
                        llm = self._openai_llm(base)
                    else:
                        llm = AnthropicLLM(
                            api_key="k", model="m", timeout=5, base_url=base
                        )
                    self.assertEqual(llm.complete("s", "u"), "hello")
                self.assertEqual(server.requests, 2)
                self.assertEqual(len(sleeps), 1)

    def test_retry_after_header_is_honoured(self):
        ok_body = json.dumps({"choices": [{"message": {"content": "ok"}}]})
        with stub_llm_server(
            [
                {"status": 429, "body": "slow down", "headers": {"Retry-After": "0"}},
                {"status": 200, "body": ok_body},
            ]
        ) as (server, base):
            sleeps = []
            with mock.patch.object(_lg_llm, "_sleep", sleeps.append):

 succeeded in 164ms:
.venv/Lib/site-packages/loop_graph_core\toolkit\repo.py:30:def safe_repo_path(root: str | Path, rel: str) -> Path:
.venv/Lib/site-packages/loop_graph_core\toolkit\patch.py:385:def patch_real_path(header: str) -> str:
.venv/Lib/site-packages/loop_graph_core\toolkit\patch.py:413:def patch_target_paths(patch: str) -> list[str]:
.venv/Lib/site-packages/loop_graph_core\toolkit\patch.py:431:def check_rel_path(rel: str) -> str:

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "allow_write|write-denied|failure_kind" src tests docs' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content .venv/Lib/site-packages/loop_graph_core/toolkit/repo.py | Select-Object -First 80; Get-Content .venv/Lib/site-packages/loop_graph_core/toolkit/patch.py | Select-Object -Skip 375 -First 85' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n 'test_cmd.*(pytest|python|npm|dotnet|cargo|./|\\\\.\\\\)' tests docs README.md" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 181ms:
tests\test_verification_integrity.py:101:        for allow, expected in ((False, "write-denied"), (True, "verify-failed")):
tests\test_verification_integrity.py:102:            with self.subTest(allow_write=allow):
tests\test_verification_integrity.py:105:                    "allow_write": allow,
tests\test_verification_integrity.py:114:                self.assertEqual(result["failure_kind"], expected)
tests\test_task_spec.py:27:        self.assertFalse(spec.allow_write)
tests\test_task_spec.py:36:        for bad in ({"bug": 1}, {"max_attempts": 0}, {"allow_write": "yes"}, {"ignore": "x"}):
src\bugfix_loop\runner.py:454:    data.setdefault("allow_write", False)
src\bugfix_loop\runner.py:857:        allow_write=state.get("allow_write") is True,
src\bugfix_loop\runner.py:900:    if not dry_run and state.get("allow_write") is not True:
src\bugfix_loop\runner.py:902:            f"allow_write is not enabled for thread {thread_id!r}; refusing to write"
src\bugfix_loop\nodes.py:764:    allow_write = state.get("allow_write") is True
src\bugfix_loop\nodes.py:765:    failure_kind = "verify-failed" if allow_write else "write-denied"
src\bugfix_loop\nodes.py:769:        f"- allow_write: {str(allow_write).lower()} (failure: {failure_kind})\n"
src\bugfix_loop\nodes.py:779:        "failure_kind": failure_kind,
src\bugfix_loop\task.py:59:    if not isinstance(data.get("allow_write"), bool):
src\bugfix_loop\task.py:61:            f"task field 'allow_write' must be a bool, got {data.get('allow_write')!r}"
src\bugfix_loop\task.py:293:    allow_write: bool = False
src\bugfix_loop\task.py:315:            "allow_write",
src\bugfix_loop\task.py:335:        prepared.setdefault("allow_write", False)
src\bugfix_loop\task.py:365:            "allow_write": self.allow_write,
tests\test_bugfix_loop.py:343:            "allow_write": False,
tests\test_bugfix_loop.py:971:            run_task(self.write_task(allow_write="yes"), home=self.home, llm=self.llm)
tests\test_bugfix_loop.py:1033:            self.write_task(allow_write=True),
tests\test_patch_apply.py:422:    def test_escalation_report_names_the_failure_kind(self):
tests\test_patch_apply.py:644:            "allow_write": True,
tests\test_patch_apply.py:1273:    def test_write_requires_allow_write(self):
tests\test_patch_apply.py:1275:        thread = self.make_thread(patch=MODIFY_A, patch_files=["a.txt"], allow_write=False)
tests\test_patch_apply.py:1281:        self.assertIn("allow_write", err)
src\bugfix_loop\state.py:99:    allow_write: bool              # write patch files into the repo
src\bugfix_loop\state.py:106:    failure_kind: str             # write-denied | verify-failed (escalate)
src\bugfix_loop\cli.py:81:        "--write", action="store_true", help="write the patch into the repo (needs allow_write)"
tests\test_engine_parity.py:150:            "allow_write": False,
docs\threeforge-integration.md:21: "allow_write":false}
docs\threeforge-integration.md:34:bugfix-loop apply <id> --write       # 鍐欏叆锛堜换鍔℃枃浠?allow_write=true锛?

 succeeded in 170ms:
README.md:119:`task.json` 闄?`task_id / repo / bug / logs / test_cmd / build_cmd / max_attempts / allow_write` 澶栵紝杩樻敮鎸侊細
README.md:177:- `test_cmd` / `build_cmd` 鏉ヨ嚜浠诲姟鏂囦欢锛岄€氳繃 shell 鎵ц锛氫换鍔℃枃浠跺繀椤绘潵鑷彲淇℃潵婧愶紙涓夐敾鐨勫娲炬彁绀烘垨浣犺嚜宸憋級銆?
README.md:178:- `verify` 鍦ㄤ竴娆℃€ч殧绂诲壇鏈噷楠岃瘉锛氬厛瑕佹眰缂洪櫡娴嬭瘯涓虹孩锛屽簲鐢ㄨˉ涓佸悗瑕佹眰娴嬭瘯涓虹豢锛堟棤 `test_cmd` 鎴栬ˉ涓佸墠宸茬豢 鈫?`cannot_prove_fix`锛屼笉杩涗汉宸ラ棬绂侊級銆傚師浠撳簱鍙?git 宸ヤ綔鏍?绱㈠紩鍦ㄩ獙璇佸墠鍚庝笉鍙樸€?
docs\threeforge-integration.md:20: "test_cmd":"PYTHONPATH=src python3 -m unittest discover -s tests -q",
docs\adapters.md:5:- **娴嬭瘯 adapter**锛坄test_cmd` / `build_cmd` 鐨勬墽琛岀瓥鐣ワ紝`bugfix_loop/adapters.py`锛?
tests\test_verification_integrity.py:47:            "test_cmd": f'"{sys.executable}" scripts/check.py',
tests\test_verification_integrity.py:82:            "test_cmd": f'"{sys.executable}" scripts/check.py',

 succeeded in 193ms:
"""浠撳簱璇诲啓鍔╂墜锛氳矾寰勭害鏉熴€佹湁鐣岃鍙栥€乬rep 涓庝竴娆℃€ф矙绠卞壇鏈€?

鎻愬彇鑷?bugfix-loop `tools.py`锛坄safe_repo_path` / `read_text` / `grep_repo` /
`extract_keywords` / `repo_sandbox`锛夛紝鍘绘帀瀵瑰叿浣撲笟鍔＄洰褰曞悕鐨勭‖缂栫爜銆?
"""

from __future__ import annotations

import re
import shutil
import tempfile
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from pathlib import Path

#: 鍗曟璇诲彇涓婇檺锛堝瓧鑺傦級銆?
MAX_READ_BYTES = 64_000
#: grep 鍗曟枃浠朵笂闄愶紙瀛楄妭锛夈€?
MAX_GREP_BYTES = 1_000_000
#: grep 缂虹渷璺宠繃鐨勭洰褰曞悕锛堜綆浜庝粨搴撴牴銆佹寜鐩稿璺緞缁勪欢鍖归厤锛夈€?
SKIP_DIRS = frozenset(
    {".git", ".venv", "node_modules", "__pycache__", "Library", "Temp", "obj", "bin"}
)
#: grep 璺宠繃鐨勪簩杩涘埗鎵╁睍鍚嶃€?
_BINARY_SUFFIXES = frozenset(
    {".png", ".jpg", ".jpeg", ".gif", ".webp", ".fbx", ".wav", ".mp3", ".zip"}
)


def safe_repo_path(root: str | Path, rel: str) -> Path:
    """鎶?`rel` 瑙ｆ瀽鍒?`root` 鍐咃紱閫冨嚭鏍圭洰褰曪紙鍚鍙烽摼鎺ヨВ鏋愬悗锛夊嵆 `ValueError`銆?""
    base = Path(root).resolve()
    target = (base / rel).resolve()
    if base != target and base not in target.parents:
        raise ValueError(f"path escapes repository root: {rel}")
    return target


def read_text(path: str | Path, limit: int = MAX_READ_BYTES) -> str:
    """鏈夌晫璇诲彇鏂囨湰锛氬厛鎸夊瓧鑺傛埅鏂啀瑙ｇ爜锛堢粷涓嶆暣鏂囦欢璇诲叆锛夛紝闈炴硶瀛楄妭鏇挎崲銆?""
    p = Path(path)
    if not p.is_file():
        return ""
    with p.open("rb") as handle:
        data = handle.read(limit)
    return data.decode("utf-8", errors="replace")


def grep_repo(
    root: str | Path,
    pattern: str,
    limit: int = 40,
    *,
    skip_dirs: Iterable[str] = SKIP_DIRS,
) -> list[dict]:
    """鍦?`root` 涓嬪仛澶у皬鍐欎笉鏁忔劅鐨勬鍒欐悳绱紝杩斿洖 `{file, line, text}` 鍒楄〃銆?""
    try:
        rx = re.compile(pattern, re.IGNORECASE)
    except re.error:
        rx = re.compile(re.escape(pattern), re.IGNORECASE)
    hits: list[dict] = []
    base = Path(root)
    base_resolved = base.resolve()
    skipped = set(skip_dirs)
    for path in base.rglob("*"):
        if len(hits) >= limit:
            break
        if not path.is_file():
            continue
        # 鍙烦杩囦粨搴撴牴涔嬩笅鐨勭洰褰曪細SKIP_DIRS 涓嶅緱璇激浠撳簱鑷韩鐨勭鍏堣矾寰勩€?
        if any(part in skipped for part in path.relative_to(base).parts):
            continue
        # 鎷掔粷鎸囧悜浠撳簱澶栫殑绗﹀彿閾炬帴銆?
        resolved = path.resolve()
        if base_resolved != resolved and base_resolved not in resolved.parents:
            continue
        if path.suffix.lower() in _BINARY_SUFFIXES:
            continue
        try:
            if path.stat().st_size > MAX_GREP_BYTES:
                cur = {}
            first, second = _split_binary_paths(line[len("Binary files "):])
            cur["raw_old"], cur["raw_new"], cur["kind"] = first, second, "binary"
            flush()
            continue
    flush()
    return entries


def patch_real_path(header: str) -> str:
    """琛ヤ竵澶磋矾寰勫湪 ``patch -p1`` 涓嬬殑鐪熷疄鐩爣銆?

    涓?``patch -p1`` 鍚岃涔夛細缁濆璺緞銆乄indows 鐩樼涓庝换浣?``..`` 缁勪欢鍦ㄥ墺绂讳箣鍓?
    灏辨嫆缁濓紱鐒跺悗鍘绘帀绗竴娈碉紙Git diff 鐨?``a/`` / ``b/``锛屾垨浠绘剰鍏跺畠鍓嶇紑锛夈€?
    绌虹粨鏋滃悓鏍锋嫆缁濄€?
    """
    if not isinstance(header, str) or not header.strip():
        raise ValueError(f"unsafe patch path: {header!r} (empty)")
    path = header.strip()
    if path.startswith('"'):
        path = _unquote_c(path)
    if path.startswith("/") or _DRIVE_RE.match(path):
        raise ValueError(f"unsafe patch path: {header!r} (absolute or drive path)")
    parts = path.split("/")
    if any(part == ".." for part in parts):
        raise ValueError(f"unsafe patch path: {header!r} (contains '..')")
    # patch -p1 鍏堝幓鎺夌涓€娈碉紱鍙湁鍓╀綑閮ㄥ垎鎵嶆姌鍙犵┖娈?/ "."锛?./x" -> "x"锛夈€?
    remainder = [part for part in parts[1:] if part not in ("", ".")]
    if not remainder:
        raise ValueError(f"unsafe patch path: {header!r} (nothing left after -p1 strip)")
    real = "/".join(remainder)
    # 澶嶆煡 -p1 涔嬪悗鐨勭粨鏋滐細``a/C:/x`` 浼氬墺鎴愮洏绗﹁矾寰勩€?
    if _DRIVE_RE.match(real):
        raise ValueError(f"unsafe patch path: {header!r} (drive path after -p1 strip)")
    return real


def patch_target_paths(patch: str) -> list[str]:
    """``patch`` 鐨勭湡瀹炵洰鏍囪矾寰勶紙鏃х + 鏂扮锛宍`/dev/null`` 涓㈠純锛夈€?

    rename/copy 鍏冩暟鎹矾寰勫凡鏄粨搴撶浉瀵硅矾寰勶紝鍘熸牱鏍￠獙锛泆nified diff 澶磋矾寰勮蛋
    ``-p1`` 鍓ョ銆?
    """
    targets: list[str] = []
    for entry in parse_patch(patch):
        normalize = check_rel_path if entry.kind in ("rename", "copy") else patch_real_path
        for raw in (entry.old_path, entry.new_path):
            if raw is None:
                continue
            rel = normalize(raw)
            if rel not in targets:
                targets.append(rel)
    return targets


def check_rel_path(rel: str) -> str:
    """鏍￠獙涓€涓凡鏄牴鐩稿璺緞鐨勫瓧绗︿覆锛堟澶勪笉鍐嶅墺绂?``-p1``锛夈€?

    鎷掔粷绌轰覆銆佺粷瀵硅矾寰勩€乄indows 鐩樼涓庝换浣?``..`` 缁勪欢锛涜繑鍥炶鑼冨寲鐨?``a/b`` 褰㈠紡銆?
    """
    if not isinstance(rel, str) or not rel.strip():
        raise ValueError(f"unsafe relative path: {rel!r} (empty)")
    path = rel.strip()
    if path.startswith("/") or _DRIVE_RE.match(path):
        raise ValueError(f"unsafe relative path: {rel!r} (absolute or drive path)")
    parts = [part for part in path.split("/") if part not in ("", ".")]
    if any(part == ".." for part in parts):
        raise ValueError(f"unsafe relative path: {rel!r} (contains '..')")
    if not parts:
        raise ValueError(f"unsafe relative path: {rel!r} (empty)")
    return "/".join(parts)

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "_test_command_targets|touched =|posix =|route_verify|failure_kind =|active_llm =|llm_provider|test_no_provider_fails_loudly|test_explicit_mock_still_works" src/bugfix_loop/nodes.py src/bugfix_loop/runner.py src/bugfix_loop/llm.py tests/test_verification_integrity.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content tests/test_patch_apply.py | Select-Object -Skip 405 -First 45; Get-Content src/bugfix_loop/runner.py | Select-Object -Skip 840 -First 78' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content docs/threeforge-integration.md | Select-Object -First 50; Get-Content src/bugfix_loop/state.py | Select-Object -Skip 88 -First 25' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 340ms:
tests/test_verification_integrity.py:73:    def test_test_command_targets(self):
tests/test_verification_integrity.py:74:        targets = nodes._test_command_targets(
tests/test_verification_integrity.py:93:        self.assertEqual(nodes.route_verify(result), "escalate")
tests/test_verification_integrity.py:96:    def test_route_verify_stops_on_cannot_prove(self):
tests/test_verification_integrity.py:98:        self.assertEqual(nodes.route_verify(state), "escalate")
tests/test_verification_integrity.py:111:                    "llm_provider": "mock",
tests/test_verification_integrity.py:120:    def test_no_provider_fails_loudly(self):
tests/test_verification_integrity.py:129:    def test_explicit_mock_still_works(self):
src/bugfix_loop/nodes.py:166:def _test_command_targets(test_cmd: str, repo: str) -> set[str]:
src/bugfix_loop/nodes.py:192:        posix = Path(normalized).as_posix()
src/bugfix_loop/nodes.py:194:            posix = posix[2:]
src/bugfix_loop/nodes.py:446:    protected = _test_command_targets(test_cmd, repo)
src/bugfix_loop/nodes.py:447:    touched = {Path(p).as_posix().replace("\\", "/") for p in (state.get("patch_files") or [])}
src/bugfix_loop/nodes.py:678:def route_verify(state: BugFixState) -> str:
src/bugfix_loop/nodes.py:731:            f"- llm provider: {state.get('llm_provider') or 'unknown'}",
src/bugfix_loop/nodes.py:765:    failure_kind = "verify-failed" if allow_write else "write-denied"
src/bugfix_loop/nodes.py:768:        f"- llm provider: {state.get('llm_provider') or 'unknown'}\n"
src/bugfix_loop/runner.py:675:            active_llm = llm or get_llm()
src/bugfix_loop/runner.py:676:            state["llm_provider"] = getattr(active_llm, "name", None) or type(active_llm).__name__

 succeeded in 325ms:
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
        self.assertIn("楠岃瘉鐜寮傚父", result["report"])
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
    if backup_dir != backup_root and backup_root not in backup_dir.parents:
        raise ValueError(
            f"backup_dir escapes the thread backup root: {backup_dir} "
            f"(expected under {backup_root})"
        )
    manifest_path = backup_dir / _patch_apply.MANIFEST_FILE
    if not manifest_path.is_file():
        raise ValueError(f"backup manifest not found: {manifest_path}")

    result = _patch_apply.revert_patch(
        repo,
        # Address exactly ``backup_dir/manifest.json`` (already vetted above);
        # the upstream helper takes a root plus an apply id.
        backup_root=backup_dir.parent,
        apply_id=backup_dir.name,
        dry_run=dry_run,
        allow_write=state.get("allow_write") is True,
    )
    if dry_run:
        return {
            "thread_id": thread_id,
            "applied": bool(state.get("applied")),
            "dry_run": True,
            "files": list(result.files),
            "output": result.output,
        }

    state = dict(state)
    state["applied"] = False
    state["applied_files"] = []
    state["apply_output"] = result.output
    save_state(home, thread_id, state)
    return {
        "thread_id": thread_id,
        "applied": False,
        "dry_run": False,
        "files": list(result.files),
        "output": result.output,
    }


def _apply_locked(
    thread_id: str,
    home: str | Path,
    state: dict,
    repo: Path,
    *,
    dry_run: bool,
    revert: bool,
) -> dict:
    if state.get("status") != "done":
        raise ValueError(
            f"thread {thread_id!r} is not done (status={state.get('status')!r}); "
            "only approved, finished threads can be applied"
        )
    if state.get("approved") is not True:
        raise ValueError(
            f"thread {thread_id!r} is not approved (approved={state.get('approved')!r})"
        )
    if not dry_run and state.get("allow_write") is not True:
        raise ValueError(
            f"allow_write is not enabled for thread {thread_id!r}; refusing to write"
        )
    if revert:
        return _revert_locked(thread_id, home, state, repo, dry_run)

    patch = state.get("patch") or ""
    if not patch.strip():
        raise ValueError(f"thread {thread_id!r} has no patch to apply")
    parsed = _validate_patch_for_apply(patch, state.get("patch_files"))
    files = sorted(parsed)
    for rel in files:
        safe_repo_path(str(repo), rel)
        _assert_no_symlink(repo, rel)

    check_cmd, real_cmd, is_git = _patch_commands(repo)
    if not is_git:
        patch_problem = patch_unavailable_reason()

 succeeded in 214ms:
# 涓夐敾鎺ュ叆锛氱己闄疯嚜鎰堥€氶亾

> 鍏ㄥ眬 skill锛歚~/riven-core-opencode/skills/bugfix-loop/SKILL.md`
> 缂栨帓渚у畾浣嶅凡鍐欏叆 `code-pipeline-orchestrator`锛坴2.1.0锛夈€岀己闄疯嚜鎰堥€氶亾銆嶄竴鑺傘€?

涓夐敾 = `A coder 缂栫爜 鈫?B Codex 瀵规姉 鈫?C main 楠屾敹`銆傛湰椤圭洰鍦ㄥ叾涓殑瀹氫綅锛?

| 閿?| 瑙掕壊 | 鍋氫粈涔?| 涓嶅仛浠€涔?|
|---|---|---|---|
| A | 鑷姩杩斿伐鍔╂墜 | 娴嬭瘯绾㈠悗鐢熸垚鍊欓€夎ˉ涓?| 涓嶈惤鍦般€佷笉鏇夸唬 coder 鐨勬暣鏀?|
| B | 锛堜笉鍙橈級瀵规姉瀹℃煡 | 瀹″€欓€夎ˉ涓?| 鈥?|
| C | 琛ヤ竵钀藉湴宸ュ叿 | 浜哄鍚庡啓鍏ヤ粨搴?/ 鍥炴粴 | 涓嶇粫杩囦汉瀹°€佷笉鐢?coder/Codex 鎵ц `--write` |

## A 娈碉細鑷姩杩斿伐

```bash
cat > /tmp/bf-task.json <<EOF
{"task_id":"ci-red","repo":"$PWD","bug":"<涓€琛屾憳瑕?",
 "logs":"$(PYTHONPATH=src python3 -m unittest discover -s tests -q 2>&1 | tail -c 4000)",
 "test_cmd":"PYTHONPATH=src python3 -m unittest discover -s tests -q",
 "allow_write":false}
EOF
bugfix-loop run --task /tmp/bf-task.json
# 鈫?status=awaiting_approval锛屽€欓€夎ˉ涓侊細<home>/.bugfix-loop/threads/<id>/patch-<n>.diff
```

鍊欓€夎ˉ涓佸繀椤讳氦 B 娈靛鎶楀鏌ワ紝**涓嶅緱鐩存帴 apply**銆?

## C 娈碉細琛ヤ竵钀藉湴

```bash
bugfix-loop resume <id> --approve     # 浜哄閫氳繃 鈫?status=done
bugfix-loop apply <id>               # 棰勮锛堥粯璁?dry-run锛?
bugfix-loop apply <id> --write       # 鍐欏叆锛堜换鍔℃枃浠?allow_write=true锛?
bugfix-loop apply <id> --revert      # 鍥炴粴
```

## 鍒よ

- `cannot_prove_fix`锛氱己闄锋祴璇曞湪琛ヤ竵鍓嶅氨鏄豢鐨?鈫?鍏堜慨娴嬭瘯锛屼笉鏄慨浠ｇ爜銆?
- verify 鐨勭豢鍙湪闅旂鍓湰鍐呮垚绔嬶紝鍘熶粨搴撲笉鍙橈紱銆寁erify 缁裤€嶁墵銆屽凡淇ソ銆嶃€?
- apply 鎷掔粷锛氳矾寰勯€冮€搞€佺洰鏍?鐖剁骇 symlink銆乨elete/rename/copy銆乵ode 鍙樻洿銆乻ymlink/submodule/binary 琛ヤ竵銆?

class BugFixState(TypedDict, total=False):
    # --- task input (from task.json) ---
    task_id: str
    repo: str                      # repository root to inspect
    bug: str                       # defect description
    logs: str                      # crash log / stack trace
    test_cmd: str                  # command used to verify the fix
    build_cmd: str                 # optional build command
    max_attempts: int
    allow_write: bool              # write patch files into the repo
    adapter: str                   # test adapter name (default: shell)
    test_timeout: int              # seconds per test command (default: tools.DEFAULT_TIMEOUT)
    repeat: int                    # post-patch test must pass this many times in a row
    ignore: list[str]              # extra sandbox/grep ignores (globs, project config)
    artifact_globs: list[str]      # files matched in the sandbox are archived per run
    verify_kind: str              # ok | test_failed | patch_failed | cannot_prove | test_tampered | environment
    failure_kind: str             # write-denied | verify-failed (escalate)
    llm_provider: str             # provider name recorded for the audit report

    # --- runtime control ---
    mode: str                      # "fix" | "finalize" | "rework"锛堝叆鍙ｆ帶鍒讹級
    phase: str                     # 褰撳墠鑺傜偣鍚嶏紙妗嗘灦寮曟搸璁拌处锛?
    attempts: int
    thread_id: str                 # persisted thread identifier (resume / inspect)

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n \"class (MockLLM|OpenAICompatLLM|AnthropicLLM)|name\\s*=|def name\" src/bugfix_loop/llm.py .venv/Lib/site-packages/loop_graph_core" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 191ms:
src/bugfix_loop/llm.py:59:class MockLLM(MockChatLLM):
src/bugfix_loop/llm.py:104:class OpenAICompatLLM(_OpenAICompatLLM):
src/bugfix_loop/llm.py:124:class AnthropicLLM(_AnthropicLLM):
.venv/Lib/site-packages/loop_graph_core\tool_loop.py:89:    def names(self) -> tuple[str, ...]:
.venv/Lib/site-packages/loop_graph_core\tool_loop.py:182:        self.name = name
.venv/Lib/site-packages/loop_graph_core\tool_loop.py:306:            display_name = _safe_tool_name(choice.tool)
.venv/Lib/site-packages/loop_graph_core\toolkit\apply.py:94:    if os.name == "nt":  # pragma: no cover - 鏈満 POSIX锛學indows 鍒嗘敮鍙繚璇佸彲绉绘鎬?
.venv/Lib/site-packages/loop_graph_core\toolkit\apply.py:277:    fd, tmp_name = tempfile.mkstemp(
.venv/Lib/site-packages/loop_graph_core\store.py:238:    if os.name == "nt":  # pragma: no cover - 鏈満鏄?POSIX锛學indows 鍒嗘敮鐢?CI 鐪熻窇
.venv/Lib/site-packages/loop_graph_core\store.py:264:    if os.name == "nt":  # pragma: no cover - Windows 鍒嗘敮鐢?CI 鐪熻窇
.venv/Lib/site-packages/loop_graph_core\store.py:411:    fd, tmp_name = tempfile.mkstemp(prefix=".state-", suffix=".tmp", dir=directory)
.venv/Lib/site-packages/loop_graph_core\store.py:481:            name = f"{prefix}{entry.name}"
.venv/Lib/site-packages/loop_graph_core\store.py:538:    staging_name = f"{node}-{os.getpid()}-{next(_STAGING_SEQUENCE)}"
.venv/Lib/site-packages/loop_graph_core\store.py:606:    fd, tmp_name = tempfile.mkstemp(prefix=f".{target.name}-", suffix=".tmp", dir=target.parent)
.venv/Lib/site-packages/loop_graph_core\graph\engine.py:61:    name = engine or resolve_engine()
.venv/Lib/site-packages/loop_graph_core\graph\engine.py:62:    if name == "langgraph":
.venv/Lib/site-packages/loop_graph_core\graph\engine.py:71:    if name == "minigraph":
.venv/Lib/site-packages/loop_graph_core\config.py:251:            if item.name == "extra":
.venv/Lib/site-packages/loop_graph_core\config.py:320:            if item.name == "extra":
.venv/Lib/site-packages/loop_graph_core\config.py:357:            if item.name == "extra":
.venv/Lib/site-packages/loop_graph_core\config.py:362:            (_field_default(item) for item in declared if item.name == "extra"), _NO_DEFAULT
.venv/Lib/site-packages/loop_graph_core\testing.py:52:                if alias.name == "*":
.venv/Lib/site-packages/loop_graph_core\provider_login.py:15:锛坄name="opencode"`锛岃 `opencode auth list`锛夛紱涓嬫父鍙?`register_backend()`
.venv/Lib/site-packages/loop_graph_core\provider_login.py:163:    name = "opencode"
.venv/Lib/site-packages/loop_graph_core\provider_login.py:194:    if os.name == "nt":
.venv/Lib/site-packages/loop_graph_core\provider_login.py:431:    if os.name == "nt":
.venv/Lib/site-packages/loop_graph_core\subscription.py:152:    if os.name == "nt":
.venv/Lib/site-packages/loop_graph_core\subscription.py:293:    name = os.path.basename(command[0]).lower()
.venv/Lib/site-packages/loop_graph_core\subscription.py:319:    name = PROVIDER_NAME
.venv/Lib/site-packages/loop_graph_core\llm.py:185:class MockLLM:
.venv/Lib/site-packages/loop_graph_core\llm.py:618:class OpenAICompatLLM:
.venv/Lib/site-packages/loop_graph_core\llm.py:621:    name = "openai-compatible"
.venv/Lib/site-packages/loop_graph_core\llm.py:684:class AnthropicLLM:
.venv/Lib/site-packages/loop_graph_core\llm.py:687:    name = "anthropic"
.venv/Lib/site-packages/loop_graph_core\llm.py:753:    name = "mock"
.venv/Lib/site-packages/loop_graph_core\graph\dag.py:181:        type_name = _require_name(item.get("type"), f"nodes[{index}].type锛坽node_id!r}锛?)
.venv/Lib/site-packages/loop_graph_core\graph\dag.py:514:    def names(self) -> tuple[str, ...]:
.venv/Lib/site-packages/loop_graph_core\debug\cdp.py:258:        threading.Thread(target=run, name="cdp-close", daemon=True).start()
.venv/Lib/site-packages/loop_graph_core\debug\dap.py:67:        name = name.strip().lower()
.venv/Lib/site-packages/loop_graph_core\debug\dap.py:69:        if name == "content-length" and name in headers:
.venv/Lib/site-packages/loop_graph_core\debug\dap.py:135:        self._thread = threading.Thread(target=self._read_loop, name="dap-reader", daemon=True)
.venv/Lib/site-packages/loop_graph_core\debug\dap.py:424:        thread = threading.Thread(target=run, name="dap-disconnect", daemon=True)

codex
鎴戝凡缁忕湅鍒颁袱涓渶瑕佹牳瀵圭殑杈圭晫锛氱洰鏍囪矾寰勬瘮杈冩槸鍚︾湡鐨勫綊涓€鍖栧埌浠撳簱鐩稿璺緞锛屼互鍙婃柊澧炴祴璇曟槸鍚﹁鐩栦簡鈥淟LM 鏋勯€犲け璐ユ椂淇濆瓨蹇収鈥濄€傛垜鍐嶅畾浣嶅叿浣撹鍙凤紝骞舵鏌?`allow_write` 鍦ㄩ」鐩噷鐨勫疄闄呰涔夈€?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$files = @('"'src/bugfix_loop/nodes.py','src/bugfix_loop/runner.py','tests/test_verification_integrity.py','src/bugfix_loop/state.py'); foreach ("'$f in $files) { Write-Output "--- $f ---"; $i = 0; Get-Content $f | ForEach-Object { $i++; if (($f -like '"'*nodes.py' -and "'$i -ge 166 -and $i -le 198) -or ($f -like '"'*nodes.py' -and "'$i -ge 760 -and $i -le 781) -or ($f -like '"'*runner.py' -and "'$i -ge 669 -and $i -le 686) -or ($f -like '"'*test_verification_integrity.py' -and "'$i -ge 68 -and $i -le 145) -or ($f -like '"'*state.py' -and "'$i -ge 96 -and $i -le 108)) { '"'{0,4}: {1}' -f "'$i, $_ } } }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 295ms:
--- src/bugfix_loop/nodes.py ---
 166: def _test_command_targets(test_cmd: str, repo: str) -> set[str]:
 167:     """Repo-relative files referenced by ``test_cmd`` (#31, item 2).
 168: 
 169:     A patch must never modify the command that verifies it: such a "fix"
 170:     can turn any suite green without fixing the product.
 171:     """
 172:     import shlex
 173: 
 174:     try:
 175:         tokens = shlex.split(test_cmd or "")
 176:     except ValueError:
 177:         tokens = (test_cmd or "").split()
 178:     targets: set[str] = set()
 179:     for token in tokens:
 180:         cleaned = token.strip("\"'")
 181:         if not cleaned or cleaned.startswith("-"):
 182:             continue
 183:         normalized = cleaned.replace("\\", "/")
 184:         if "/" not in normalized and not Path(normalized).suffix:
 185:             continue
 186:         if Path(normalized).suffix.lower() not in _TEST_SCRIPT_SUFFIXES:
 187:             continue
 188:         try:
 189:             safe_repo_path(repo, normalized)
 190:         except ValueError:
 191:             continue
 192:         posix = Path(normalized).as_posix()
 193:         if posix.startswith("./"):
 194:             posix = posix[2:]
 195:         targets.add(posix)
 196:     return targets
 197: 
 198: 
 760: 
 761: def escalate(state: BugFixState) -> dict:
 762:     kind = state.get("verify_kind") or ""
 763:     label = _VERIFY_KIND_LABELS.get(kind, "鏈煡锛堟棫绾跨▼鏃犲垎绫伙級")
 764:     allow_write = state.get("allow_write") is True
 765:     failure_kind = "verify-failed" if allow_write else "write-denied"
 766:     report = (
 767:         f"# Bugfix escalated: {state.get('task_id', '?')}\n"
 768:         f"- llm provider: {state.get('llm_provider') or 'unknown'}\n"
 769:         f"- allow_write: {str(allow_write).lower()} (failure: {failure_kind})\n"
 770:         f"- attempts: {state.get('attempts', 0)}/{state.get('max_attempts', DEFAULT_MAX_ATTEMPTS)}\n"
 771:         f"- verify kind: {label}" + (f" ({kind})" if kind else "") + "\n"
 772:         f"- last verify output:\n```\n{state.get('verify_output', '')[-4000:]}\n```\n"
 773:         f"- review notes: {state.get('review_notes', '')}\n"
 774:     )
 775:     artifact = _write_artifact(state, "escalation.md", report)
 776:     return {
 777:         "status": "failed",
 778:         "approved": False,
 779:         "failure_kind": failure_kind,
 780:         "report": report,
 781:         "artifacts": [artifact] if artifact else [],
--- src/bugfix_loop/runner.py ---
 669:         # Checkpoint the thread before the graph runs so a crash mid-invoke
 670:         # still leaves something on disk (overwritten by the failure snapshot).
 671:         save_state(home, thread_id, state)
 672: 
 673:         config = {"recursion_limit": _recursion_limit(state)}
 674:         try:
 675:             active_llm = llm or get_llm()
 676:             state["llm_provider"] = getattr(active_llm, "name", None) or type(active_llm).__name__
 677:             graph = build_graph(active_llm, dag=spec.dag)
 678:             result = graph.invoke(state, config=config)
 679:             if auto_approve and result.get("status") == "awaiting_approval":
 680:                 result = graph.invoke({**result, "mode": "finalize"}, config=config)
 681:         except Exception as exc:
 682:             # The snapshot save happens while the thread lock is still held.
 683:             _save_failure_snapshot(home, thread_id, state, exc)
 684:             raise
 685: 
 686:         save_state(home, thread_id, result)
--- tests/test_verification_integrity.py ---
  68:                     "```"
  69:                 )
  70: 
  71:         return PatchingLLM()
  72: 
  73:     def test_test_command_targets(self):
  74:         targets = nodes._test_command_targets(
  75:             f'"{sys.executable}" scripts/check.py', str(self.repo)
  76:         )
  77:         self.assertEqual(targets, {"scripts/check.py"})
  78: 
  79:     def test_self_modifying_patch_is_rejected_and_does_not_retry(self):
  80:         state = {
  81:             "repo": str(self.repo),
  82:             "test_cmd": f'"{sys.executable}" scripts/check.py',
  83:             "patch": (
  84:                 "--- a/scripts/check.py\n+++ b/scripts/check.py\n"
  85:                 "@@ -1 +1 @@\n-import sys\n+import os\n"
  86:             ),
  87:             "patch_files": ["scripts/check.py"],
  88:             "attempts": 0,
  89:         }
  90:         result = nodes.verify(state)
  91:         self.assertEqual(result["verify_kind"], "test_tampered")
  92:         self.assertFalse(result["verify_ok"])
  93:         self.assertEqual(nodes.route_verify(result), "escalate")
  94:         self.assertIn("self-modifying", " ".join(result["log"]))
  95: 
  96:     def test_route_verify_stops_on_cannot_prove(self):
  97:         state = {"verify_ok": False, "verify_kind": "cannot_prove", "attempts": 1, "max_attempts": 3}
  98:         self.assertEqual(nodes.route_verify(state), "escalate")
  99: 
 100:     def test_escalate_distinguishes_write_denied_from_verify_failed(self):
 101:         for allow, expected in ((False, "write-denied"), (True, "verify-failed")):
 102:             with self.subTest(allow_write=allow):
 103:                 state = {
 104:                     "task_id": "integrity",
 105:                     "allow_write": allow,
 106:                     "attempts": 2,
 107:                     "max_attempts": 2,
 108:                     "verify_kind": "test_tampered",
 109:                     "verify_output": "",
 110:                     "review_notes": "",
 111:                     "llm_provider": "mock",
 112:                 }
 113:                 result = nodes.escalate(state)
 114:                 self.assertEqual(result["failure_kind"], expected)
 115:                 self.assertIn(f"failure: {expected}", result["report"])
 116:                 self.assertIn("llm provider: mock", result["report"])
 117: 
 118: 
 119: class MockFallbackTests(unittest.TestCase):
 120:     def test_no_provider_fails_loudly(self):
 121:         clean = {k: v for k, v in os.environ.items() if not k.startswith("BUGFIX_LLM_")}
 122:         with mock.patch.object(llm_mod, "load_env", lambda: None), mock.patch.dict(
 123:             os.environ, clean, clear=True
 124:         ):
 125:             with self.assertRaises(ValueError) as ctx:
 126:                 llm_mod.get_llm()
 127:         self.assertIn("no LLM provider configured", str(ctx.exception))
 128: 
 129:     def test_explicit_mock_still_works(self):
 130:         clean = {k: v for k, v in os.environ.items() if not k.startswith("BUGFIX_LLM_")}
 131:         clean["BUGFIX_LLM_PROVIDER"] = "mock"
 132:         with mock.patch.object(llm_mod, "load_env", lambda: None), mock.patch.dict(
 133:             os.environ, clean, clear=True
 134:         ):
 135:             llm = llm_mod.get_llm()
 136:         self.assertEqual(type(llm).__name__, "MockLLM")
 137: 
 138: 
 139: if __name__ == "__main__":
 140:     unittest.main()
--- src/bugfix_loop/state.py ---
  96:     test_cmd: str                  # command used to verify the fix
  97:     build_cmd: str                 # optional build command
  98:     max_attempts: int
  99:     allow_write: bool              # write patch files into the repo
 100:     adapter: str                   # test adapter name (default: shell)
 101:     test_timeout: int              # seconds per test command (default: tools.DEFAULT_TIMEOUT)
 102:     repeat: int                    # post-patch test must pass this many times in a row
 103:     ignore: list[str]              # extra sandbox/grep ignores (globs, project config)
 104:     artifact_globs: list[str]      # files matched in the sandbox are archived per run
 105:     verify_kind: str              # ok | test_failed | patch_failed | cannot_prove | test_tampered | environment
 106:     failure_kind: str             # write-denied | verify-failed (escalate)
 107:     llm_provider: str             # provider name recorded for the audit report
 108: 

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "python -c \"import shlex; print(shlex.split(r'python .\\\\scripts\\\\check.py')); print(shlex.split(r'python C:\\\\repo\\\\scripts\\\\check.py'))\"" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 188ms:
['python', '.\\scripts\\check.py']
['python', 'C:\\repo\\scripts\\check.py']

codex
VERDICT: adjust

MUST_FIX

- [nodes.py:189](E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/nodes.py:189) 鈥?`safe_repo_path` 鍙仛鏍￠獙锛岃繑鍥炵殑瑙勮寖璺緞琚涪寮冿紱鍚庣画鎶婂師濮?token 鏀捐繘 `protected`銆備緥濡?`test_cmd` 鐢ㄤ粨搴撳唴鑴氭湰鐨勭粷瀵硅矾寰勶紝琛ヤ竵鐩爣鍗存槸鐩稿璺緞 `scripts/check.py`锛屼袱鑰呬笉鐩镐氦锛岃ˉ涓佷粛鑳戒慨鏀规祴璇曡剼鏈苟缁х画楠岃瘉銆傚簲鎶婂懡浠ょ洰鏍囧綊涓€鍖栨垚涓庤ˉ涓佺洰鏍囩浉鍚岀殑浠撳簱鐩稿璺緞锛屽苟琛ョ粷瀵硅矾寰勫拰 `..` 鍒悕鍥炲綊鐢ㄤ緥銆傝繚鍙嶅垽鎹?1銆?
- [test_verification_integrity.py:119](E:/_Proj/LangGraphProj/bugfix-loop/tests/test_verification_integrity.py:119) 鈥?鏂版祴璇曢獙璇佷簡 `get_llm()` 浼氭姏閿欙紝浣嗘病鏈夐獙璇?`run_task()` 鍦?LLM 鏋勯€犲け璐ユ椂淇濆瓨 failure snapshot銆傜幇鏈夌殑閿佸唴蹇収娴嬭瘯瑕嗙洊鐨勬槸 LLM 宸叉瀯閫犲悗鎵ц澶辫触锛屼笉鑳借瘉鏄庤繖娆℃妸 `get_llm()` 绉诲叆 `try` 鐨勬敼鍔ㄣ€傚垽鎹?6 瑕佹眰瀵瑰簲娴嬭瘯瑕嗙洊璇ヨ矾寰勩€?
OPTIONAL

- [test_verification_integrity.py:73](E:/_Proj/LangGraphProj/bugfix-loop/tests/test_verification_integrity.py:73) 鐩墠鍙祴浜嗘櫘閫氱浉瀵硅剼鏈矾寰勩€傚彲琛ュ弬鏁板紑鍏炽€侀潪鑴氭湰鏂囦欢銆乣./.hidden/check.py` 鐨勭敤渚嬶紝閿佷綇鍒ゆ嵁 2 鐨勮竟鐣岃涓恒€?
NOTES

- `cannot_prove` 鍜?`test_tampered` 鏃╁仠銆佹樉寮?`mock` 涓庢湭閰嶇疆 provider 鐨勫鐞嗭紝闈欐€佹鏌ョ鍚堟弿杩般€?- 鏈疆鏈繍琛屾祴璇曪紱308 passed銆? skipped 鏄部鐢ㄤ綘鎻愪緵鐨勫熀绾裤€?tokens used
65,959
VERDICT: adjust

MUST_FIX

- [nodes.py:189](E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/nodes.py:189) 鈥?`safe_repo_path` 鍙仛鏍￠獙锛岃繑鍥炵殑瑙勮寖璺緞琚涪寮冿紱鍚庣画鎶婂師濮?token 鏀捐繘 `protected`銆備緥濡?`test_cmd` 鐢ㄤ粨搴撳唴鑴氭湰鐨勭粷瀵硅矾寰勶紝琛ヤ竵鐩爣鍗存槸鐩稿璺緞 `scripts/check.py`锛屼袱鑰呬笉鐩镐氦锛岃ˉ涓佷粛鑳戒慨鏀规祴璇曡剼鏈苟缁х画楠岃瘉銆傚簲鎶婂懡浠ょ洰鏍囧綊涓€鍖栨垚涓庤ˉ涓佺洰鏍囩浉鍚岀殑浠撳簱鐩稿璺緞锛屽苟琛ョ粷瀵硅矾寰勫拰 `..` 鍒悕鍥炲綊鐢ㄤ緥銆傝繚鍙嶅垽鎹?1銆?
- [test_verification_integrity.py:119](E:/_Proj/LangGraphProj/bugfix-loop/tests/test_verification_integrity.py:119) 鈥?鏂版祴璇曢獙璇佷簡 `get_llm()` 浼氭姏閿欙紝浣嗘病鏈夐獙璇?`run_task()` 鍦?LLM 鏋勯€犲け璐ユ椂淇濆瓨 failure snapshot銆傜幇鏈夌殑閿佸唴蹇収娴嬭瘯瑕嗙洊鐨勬槸 LLM 宸叉瀯閫犲悗鎵ц澶辫触锛屼笉鑳借瘉鏄庤繖娆℃妸 `get_llm()` 绉诲叆 `try` 鐨勬敼鍔ㄣ€傚垽鎹?6 瑕佹眰瀵瑰簲娴嬭瘯瑕嗙洊璇ヨ矾寰勩€?
OPTIONAL

- [test_verification_integrity.py:73](E:/_Proj/LangGraphProj/bugfix-loop/tests/test_verification_integrity.py:73) 鐩墠鍙祴浜嗘櫘閫氱浉瀵硅剼鏈矾寰勩€傚彲琛ュ弬鏁板紑鍏炽€侀潪鑴氭湰鏂囦欢銆乣./.hidden/check.py` 鐨勭敤渚嬶紝閿佷綇鍒ゆ嵁 2 鐨勮竟鐣岃涓恒€?
NOTES

- `cannot_prove` 鍜?`test_tampered` 鏃╁仠銆佹樉寮?`mock` 涓庢湭閰嶇疆 provider 鐨勫鐞嗭紝闈欐€佹鏌ョ鍚堟弿杩般€?- 鏈疆鏈繍琛屾祴璇曪紱308 passed銆? skipped 鏄部鐢ㄤ綘鎻愪緵鐨勫熀绾裤€?
