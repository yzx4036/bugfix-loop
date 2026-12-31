OpenAI Codex v0.179.0
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: max
reasoning summaries: none
session id: 01a2bf8a-3313-7bd3-ba6c-97277e73e4a2
--------
user
绗洓鍗佷竷杞洖瀹★紙rev47锛夛細涓夐敾 B 鑵匡紝瀹?#31 鍓╀綑绗?5銆? 椤圭殑鏈彁浜ゆ敼鍔ㄣ€傜洿鎺ヨ宸ヤ綔鍖恒€?#31 绗?5 椤癸紙鏄惧紡妯″瀷鍚嶄笉鍙敤 / 娓呮櫚閿欒鎻愮ず锛夛細
- llm.py锛歁ODEL_ALIASES锛坰ubq / subq-savant-1.4-free -> opencode-go/subq-savant-1.4-free锛夈€丏EFAULT_MODEL_MARKERS锛坉efault/auto/server-default -> 涓嶄紶 model锛岃蛋 server 榛樿锛夛紱鏄惧紡闈炴硶妯″瀷鍚嶏紙闈?provider/model 鏍煎紡锛夋姏 ValueError锛涚┖ override 淇濈暀鍘嗗彶 config fallback锛涙柊澧?opencode_model_hint(message) 涓?404/ModelNotFoundError 杩藉姞銆宺etry / opencode service restart / BUGFIX_LLM_MODEL=default銆嶆彁绀恒€?- cli.py锛氭崟鑾峰紓甯告椂缁?opencode_model_hint 杈撳嚭銆?#31 绗?6 椤癸紙repro 缁撹鍙獙璇侊級锛?- nodes.py锛歘extract_experiment 浠?repro 杈撳嚭瑙ｆ瀽鍙€?JSON锛坒enced 鎴栫函 JSON锛変腑鐨?experiment{baseline_cmd, treatment_cmd, control_cmd, expected}锛況epro 鑺傜偣钀界洏 discrimination-matrix-<attempts>.json锛圔atchMatrix 鏍煎紡锛夊苟杩斿洖 repro_experiment 瀛楁锛沞scalate 鎶ュ憡闄?`bugfix-loop batch --matrix <path>` 涓?expected銆?- state.py锛歳epro_experiment: dict銆?- tests/test_issue31_followup.py锛? 椤瑰洖褰掞級銆?鍩虹嚎锛歅ython 鍏ㄩ噺 331 tests OK锛? skip锛夈€?鍙瘉浼垽鎹細
1. 鍒悕/榛樿鏍囪/闈炴硶妯″瀷鍚嶈涓哄繀椤诲彲璇佷吉锛涚┖ override 涓嶅緱鐮村潖 config fallback銆?2. opencode_model_hint 鍙粰 opencode 404/ModelNotFoundError 杩藉姞鎻愮ず锛屼笉姹℃煋鍏朵粬閿欒銆?3. 鏃?experiment 鐨勬櫘閫氭枃鏈?repro 杈撳嚭涓嶆姤閿欍€佷笉浜х敓鐭╅樀锛涙湁 experiment 鏃剁敓鎴愮殑鐭╅樀蹇呴』鑳借 BatchMatrix.from_file 鍔犺浇涓?entry id 鍞竴銆?4. escalate 鎶ュ憡蹇呴』閾炬帴鐢熸垚鐨勭煩闃典笌 expected锛況epro 缁撹鏈璇佹槑鍓嶄笉寰楀奖鍝嶆棦鏈?verify 闂ㄧ銆?杈撳嚭锛歏ERDICT: go | adjust | no-go锛汳UST_FIX锛坒ile:line + 鍙瘉浼垽鎹級/ OPTIONAL / NOTES銆?

codex
鎴戝厛鐪嬪伐浣滃尯鐘舵€佸拰杩欏嚑澶勬湭鎻愪氦 diff锛屾寜浣犲垪鐨勫洓鏉″彲璇佷吉鍒ゆ嵁閫愰」瀹★紱杩欒疆鍙仛闈欐€佸鏌ワ紝涓嶉噸璺戞祴璇曘€?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git diff --stat' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git diff --unified=60 -- llm.py cli.py nodes.py state.py tests/test_issue31_followup.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 286ms:
 M src/bugfix_loop/cli.py
 M src/bugfix_loop/llm.py
 M src/bugfix_loop/nodes.py
 M src/bugfix_loop/state.py
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV47.md
?? tests/test_issue31_followup.py

 succeeded in 313ms:
 src/bugfix_loop/cli.py   |  5 ++--
 src/bugfix_loop/llm.py   | 44 +++++++++++++++++++++++++++-
 src/bugfix_loop/nodes.py | 76 ++++++++++++++++++++++++++++++++++++++++++++++--
 src/bugfix_loop/state.py |  1 +
 4 files changed, 120 insertions(+), 6 deletions(-)

 succeeded in 275ms:
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "class BatchMatrix|BatchMatrix|_extract_experiment|opencode_model_hint|MODEL_ALIASES|DEFAULT_MODEL_MARKERS|repro_experiment|discrimination-matrix|ModelNotFoundError" src tests' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git diff --unified=70 -- src/bugfix_loop/llm.py src/bugfix_loop/cli.py src/bugfix_loop/nodes.py src/bugfix_loop/state.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content tests/test_issue31_followup.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 258ms:
tests\test_issue31_followup.py:17:from bugfix_loop.batch import BatchMatrix  # noqa: E402
tests\test_issue31_followup.py:44:        err = 'opencode-server: HTTP 404: {"_tag":"ModelNotFoundError"}'
tests\test_issue31_followup.py:45:        self.assertIn("opencode service restart", llm_mod.opencode_model_hint(err))
tests\test_issue31_followup.py:46:        self.assertIn("BUGFIX_LLM_MODEL=default", llm_mod.opencode_model_hint(err))
tests\test_issue31_followup.py:47:        self.assertEqual(llm_mod.opencode_model_hint("some unrelated error"), "some unrelated error")
tests\test_issue31_followup.py:59:    def test_extract_experiment_requires_commands(self):
tests\test_issue31_followup.py:60:        self.assertIsNone(nodes._extract_experiment("plain text reproduction"))
tests\test_issue31_followup.py:61:        self.assertIsNone(nodes._extract_experiment('{"experiment": {}}'))
tests\test_issue31_followup.py:62:        parsed = nodes._extract_experiment(
tests\test_issue31_followup.py:94:        experiment = result["repro_experiment"]
tests\test_issue31_followup.py:97:        matrix = BatchMatrix.from_file(matrix_path)
tests\test_issue31_followup.py:110:                "repro_experiment": experiment,
src\bugfix_loop\cli.py:17:from .llm import opencode_model_hint
src\bugfix_loop\cli.py:18:from .batch import BatchMatrix, export_task, run_batch
src\bugfix_loop\cli.py:141:            matrix = BatchMatrix.from_file(args.matrix)
src\bugfix_loop\cli.py:157:        print(f"bugfix-loop: error: {opencode_model_hint(str(exc))}", file=sys.stderr)
src\bugfix_loop\cli.py:160:        print(f"bugfix-loop: error: {opencode_model_hint(str(exc))}", file=sys.stderr)
src\bugfix_loop\nodes.py:314:def _extract_experiment(text: str) -> dict | None:
src\bugfix_loop\nodes.py:369:    experiment = _extract_experiment(text)
src\bugfix_loop\nodes.py:374:            f"discrimination-matrix-{state.get('attempts', 0)}.json",
src\bugfix_loop\nodes.py:386:        out["repro_experiment"] = {
src\bugfix_loop\nodes.py:830:    experiment = state.get("repro_experiment") or {}
src\bugfix_loop\llm.py:193:MODEL_ALIASES = {
src\bugfix_loop\llm.py:200:DEFAULT_MODEL_MARKERS = frozenset({"default", "auto", "server-default"})
src\bugfix_loop\llm.py:211:    if override.lower() in DEFAULT_MODEL_MARKERS:
src\bugfix_loop\llm.py:213:    if override in MODEL_ALIASES:
src\bugfix_loop\llm.py:214:        return MODEL_ALIASES[override]
src\bugfix_loop\llm.py:219:                f"({', '.join(sorted(MODEL_ALIASES))}), or 'default': got {override!r}"
src\bugfix_loop\llm.py:230:def opencode_model_hint(message: str) -> str:
src\bugfix_loop\llm.py:233:    if "ModelNotFoundError" not in text and "404" not in text:
src\bugfix_loop\state.py:125:    repro_experiment: dict         # optional executable A/B/C discrimination matrix
tests\test_batch.py:21:class BatchMatrixTests(unittest.TestCase):
tests\test_batch.py:34:                    batch_mod.BatchMatrix.from_dict(bad)
tests\test_batch.py:39:            matrix = batch_mod.BatchMatrix.from_dict(
tests\test_batch.py:64:            matrix = batch_mod.BatchMatrix.from_dict(
tests\test_batch.py:75:            matrix = batch_mod.BatchMatrix.from_dict(
tests\test_batch.py:103:                    batch_mod.BatchMatrix.from_dict(
tests\test_batch.py:110:            matrix = batch_mod.BatchMatrix.from_dict(
src\bugfix_loop\batch.py:52:class BatchMatrix:
src\bugfix_loop\batch.py:58:    def from_dict(cls, data: object) -> "BatchMatrix":
src\bugfix_loop\batch.py:118:    def from_file(cls, path: str | Path) -> "BatchMatrix":
src\bugfix_loop\batch.py:142:    matrix: BatchMatrix,

 succeeded in 272ms:
diff --git a/src/bugfix_loop/cli.py b/src/bugfix_loop/cli.py
index 6692cda..ad52beb 100644
--- a/src/bugfix_loop/cli.py
+++ b/src/bugfix_loop/cli.py
@@ -1,161 +1,162 @@
 """Command line interface for bugfix-loop.
 
 Output contract for other agents (涓夐敾): JSON on stdout with ``indent=2``,
 errors on stderr with exit code 1, thread state under
 ``<home>/.bugfix-loop/threads/<thread_id>/state.json``.
 """
 
 from __future__ import annotations
 
 import argparse
 import json
 import sys
 import tempfile
 from pathlib import Path
 
 from . import __version__, runtime
+from .llm import opencode_model_hint
 from .batch import BatchMatrix, export_task, run_batch
 from .runner import apply as apply_thread
 from .runner import inspect as inspect_thread
 from .runner import resume as resume_thread
 from .runner import run_task, validate_thread_id
 
 
 class Parser(argparse.ArgumentParser):
     """ArgumentParser that exits 1 (not argparse's 2) on usage errors."""
 
     def error(self, message):
         self.print_usage(sys.stderr)
         print(f"{self.prog}: error: {message}", file=sys.stderr)
         raise SystemExit(1)
 
 
 def _thread_id(value: str) -> str:
     try:
         return validate_thread_id(value)
     except ValueError as exc:
         raise argparse.ArgumentTypeError(str(exc)) from exc
 
 
 def _emit(payload: dict, out: str | None = None) -> None:
     text = json.dumps(payload, ensure_ascii=False, indent=2)
     if out:  # write first: a failing --out must not print a success-looking JSON
         Path(out).write_text(text + "\n", encoding="utf-8")
     print(text)
 
 
 def build_parser() -> argparse.ArgumentParser:
     parser = Parser(
         prog="bugfix-loop",
         description="LangGraph bug-fix loop with a zero-dependency fallback engine.",
     )
     parser.add_argument(
         "--home",
         default=".",
         help="directory holding .bugfix-loop/threads (default: current directory)",
     )
     parser.add_argument("--version", action="version", version=f"bugfix-loop {__version__}")
 
     sub = parser.add_subparsers(dest="command", required=True)
 
     run = sub.add_parser("run", help="run a task file")
     run.add_argument("--task", required=True, metavar="PATH", help="task JSON file")
     run.add_argument("--thread-id", type=_thread_id, help="explicit thread id (default: generated)")
     run.add_argument("--auto-approve", action="store_true", help="skip the human gate")
     run.add_argument("--max-attempts", type=int, help="override task max_attempts")
     run.add_argument("--out", metavar="FILE", help="also write the result JSON here")
 
     resume = sub.add_parser("resume", help="approve or reject a gated thread")
     resume.add_argument("thread_id", type=_thread_id)
     decision = resume.add_mutually_exclusive_group(required=True)
     decision.add_argument("--approve", action="store_true", help="accept the patch")
     decision.add_argument("--reject", metavar="REASON", help="send the loop back for rework")
 
     inspect = sub.add_parser("inspect", help="show a thread summary")
     inspect.add_argument("thread_id", type=_thread_id)
 
     apply_cmd = sub.add_parser(
         "apply", help="preview / write / revert an approved thread's patch"
     )
     apply_cmd.add_argument("thread_id", type=_thread_id)
     apply_mode = apply_cmd.add_mutually_exclusive_group()
     apply_mode.add_argument(
         "--write", action="store_true", help="write the patch into the repo (needs allow_write)"
     )
     apply_mode.add_argument(
         "--revert", action="store_true", help="restore the repo from the backup manifest"
     )
 
     batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
     batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
     batch.add_argument("--out", metavar="DIR", help="output directory (default: system temp/bugfix-batches/<batch_id>; must be outside the target repo)")
 
     batch_export = sub.add_parser(
         "batch-export", help="export one batch entry as a bugfix-loop run task.json"
     )
     batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
     batch_export.add_argument("--entry", required=True, help="entry id")
     batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
 
     sub.add_parser("engine", help="print the active graph engine")
 
     return parser
 
 
 def main(argv=None) -> int:
     parser = build_parser()
     args = parser.parse_args(argv)
     exit_code = 0
     try:
         if args.command == "run":
             if args.max_attempts is not None and args.max_attempts < 1:
                 raise ValueError("--max-attempts must be >= 1")
             result = run_task(
                 args.task,
                 home=args.home,
                 thread_id=args.thread_id,
                 auto_approve=args.auto_approve,
                 max_attempts=args.max_attempts,
             )
             _emit(result, args.out)
         elif args.command == "resume":
             result = resume_thread(
                 args.thread_id,
                 approved=bool(args.approve),
                 reason=args.reject or "",
                 home=args.home,
             )
             _emit(result)
         elif args.command == "inspect":
             _emit(inspect_thread(args.thread_id, home=args.home))
         elif args.command == "apply":
             result = apply_thread(
                 args.thread_id,
                 home=args.home,
                 dry_run=not (args.write or args.revert),
                 revert=args.revert,
             )
             _emit(result)
         elif args.command == "batch":
             matrix = BatchMatrix.from_file(args.matrix)
             out = (
                 Path(args.out)
                 if args.out
                 else Path(tempfile.gettempdir()) / "bugfix-batches" / matrix.batch_id
             )
             result = run_batch(matrix, out_dir=out)
             _emit(result)
             exit_code = result["exit_code"]
         elif args.command == "batch-export":
             data = json.loads(Path(args.result).read_text(encoding="utf-8"))
             task = export_task(data, args.entry, out_path=args.out)
             _emit({"task": str(Path(args.out)), "task_id": task["task_id"]})
         elif args.command == "engine":
             _emit({"engine": runtime.resolve_engine()})
     except (OSError, ValueError, RuntimeError, KeyError) as exc:
-        print(f"bugfix-loop: error: {exc}", file=sys.stderr)
+        print(f"bugfix-loop: error: {opencode_model_hint(str(exc))}", file=sys.stderr)
         return 1
     except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
-        print(f"bugfix-loop: error: {exc}", file=sys.stderr)
+        print(f"bugfix-loop: error: {opencode_model_hint(str(exc))}", file=sys.stderr)
         return 1
     return exit_code
diff --git a/src/bugfix_loop/llm.py b/src/bugfix_loop/llm.py
index 9d46f53..2b1e817 100644
--- a/src/bugfix_loop/llm.py
+++ b/src/bugfix_loop/llm.py
@@ -121,136 +121,178 @@ class OpenAICompatLLM(_OpenAICompatLLM):
         return request
 
 
 class AnthropicLLM(_AnthropicLLM):
     """Anthropic provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``."""
 
     def __init__(self, *args, max_retries: int | None = None, **kwargs) -> None:
         if max_retries is None:
             max_retries = llm_max_retries(ENV_PREFIX)
         super().__init__(*args, max_retries=max_retries, **kwargs)
 
 
 def llm_timeout() -> float:
     """Single-request timeout from ``BUGFIX_LLM_TIMEOUT`` (seconds)."""
     return _framework_llm_timeout(ENV_PREFIX)
 
 
 # --------------------------------------------------------------------------- #
 # OpenCode server (subscription) plumbing
 # --------------------------------------------------------------------------- #
 
 def _service_registration() -> dict:
     """``{hostname, password}`` from OpenCode's service registration file."""
     candidates: list[Path] = []
     config_dir = os.environ.get("OPENCODE_CONFIG_DIR", "").strip()
     if config_dir:
         candidates.append(Path(config_dir) / "service.json")
     xdg = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
     candidates.append(Path(xdg) / "opencode" / "service.json")
     for path in candidates:
         if path.is_file():
             try:
                 data = json.loads(path.read_text(encoding="utf-8"))
             except (OSError, json.JSONDecodeError):
                 return {}
             return data if isinstance(data, dict) else {}
     return {}
 
 
 def _service_url() -> str:
     """Server URL printed by ``opencode service status`` (empty on failure)."""
     executable = shutil.which("opencode") or "opencode"
     try:
         proc = subprocess.run(
             [executable, "service", "status"],
             capture_output=True,
             text=True,
             timeout=30,
             encoding="utf-8",
             errors="replace",
         )
     except (OSError, subprocess.TimeoutExpired):
         return ""
     match = re.search(r"https?://\S+", proc.stdout or "")
     return match.group(0).strip() if match else ""
 
 
 def _service_auth(registration: dict | None = None) -> str:
     """Authorization header for the local server (``Basic opencode:<pw>``)."""
     explicit = (os.environ.get("LOOP_OPENCODE_AUTH") or "").strip()
     if explicit:
         return explicit
     data = _service_registration() if registration is None else registration
     password = str(data.get("password") or "")
     if not password:
         return ""
     token = base64.b64encode(f"opencode:{password}".encode("utf-8")).decode("ascii")
     return f"Basic {token}"
 
 
+#: Aliases for the subscription free model (the model id expected by the
+#: local OpenCode server is ``provider/model``).
+MODEL_ALIASES = {
+    "subq": "opencode-go/subq-savant-1.4-free",
+    "subq-savant": "opencode-go/subq-savant-1.4-free",
+    "subq-savant-1.4-free": "opencode-go/subq-savant-1.4-free",
+}
+
+#: Explicit values that mean "do not send a model field; use the server default".
+DEFAULT_MODEL_MARKERS = frozenset({"default", "auto", "server-default"})
+
+
 def _opencode_model() -> str:
-    """``provider/model`` from the bugfix env or OpenCode's own config."""
+    """``provider/model`` from the bugfix env or OpenCode's own config.
+
+    An alias (e.g. ``subq``) is expanded; ``default`` / ``auto`` leaves the
+    model out of the request so the local server chooses its own configured
+    model (#31 item 5). An empty override keeps the historical config fallback.
+    """
     override = (os.environ.get(f"{ENV_PREFIX}_MODEL") or "").strip()
+    if override.lower() in DEFAULT_MODEL_MARKERS:
+        return ""
+    if override in MODEL_ALIASES:
+        return MODEL_ALIASES[override]
     if override:
+        if override.count("/") != 1 or any(not part.strip() for part in override.split("/")):
+            raise ValueError(
+                f"BUGFIX_LLM_MODEL must be 'provider/model', an alias "
+                f"({', '.join(sorted(MODEL_ALIASES))}), or 'default': got {override!r}"
+            )
         return override
     try:
         from .opencode_config import find_config, load_json_file
 
         return str(load_json_file(find_config()).get("model") or "")
     except ValueError:
         return ""
 
 
+def opencode_model_hint(message: str) -> str:
+    """Append actionable guidance to an opencode-server model error (#31 item 5)."""
+    text = str(message or "")
+    if "ModelNotFoundError" not in text and "404" not in text:
+        return text
+    if "opencode-server" not in text and "opencode" not in text.lower():
+        return text
+    return (
+        text
+        + "\nHint: the running opencode server's model catalog may be stale. "
+        "Retry, run `opencode service restart` and confirm the id with "
+        "`opencode api get /api/model`, or set BUGFIX_LLM_MODEL=default "
+        "so the server chooses its own configured model."
+    )
+
+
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
diff --git a/src/bugfix_loop/nodes.py b/src/bugfix_loop/nodes.py
index deccb48..57be84c 100644
--- a/src/bugfix_loop/nodes.py
+++ b/src/bugfix_loop/nodes.py
@@ -244,157 +244,218 @@ def locate(state: BugFixState) -> dict:
         if _is_source_path(h["file"])
     ][:30] or [f"{h['file']}:{h['line']}: {h['text']}" for h in hits[:30]]
     # Evidence is kept in state (not only in this prompt) so the fix node can
     # read real source instead of inventing paths and hunk context (#29).
     evidence: list[dict] = []
     files = list(dict.fromkeys(h["file"] for h in hits))
     # Source files first: a thread's old patch or task JSON is not context, it
     # is the previous round's guess (rev25 root cause). Fall back to any file
     # only when the repo has no source hit at all.
     source_files = [rel for rel in files if _is_source_path(rel)]
     for raw_rel in source_files or files:
         if len(evidence) >= MAX_EVIDENCE_FILES:
             break
         rel = Path(raw_rel).as_posix()  # one separator style for the LLM
         try:
             path = safe_repo_path(repo, rel)
         except ValueError:
             continue
         hits_for_file = [h["line"] for h in hits if Path(h["file"]).as_posix() == rel]
         evidence.append(
             {
                 "file": rel,
                 "lines": hits_for_file[:5],
                 "snippet": _window_around(
                     read_text(path, 256_000),
                     hits_for_file[0] if hits_for_file else 1,
                     SNIPPET_CHARS,
                 ),
             }
         )
     blocks: list[str] = []
     used = 0
     for item in evidence:
         block = (
             f"--- {item['file']} (hits: {item['lines']}) ---\n{item['snippet']}"
         )
         remaining = MAX_EVIDENCE_CHARS - used
         if remaining <= 0:
             break
         block = block[:remaining]
         blocks.append(block)
         used += len(block)
     system = (
         "[locate] You localise bugs in a repository. "
         "Reply with JSON: {\"hypothesis\": str, \"suspects\": [relative file paths], \"evidence\": [str]}"
     )
     user = (
         f"Bug: {state.get('bug')}\nLogs: {state.get('logs', '')[:2000]}\n"
         f"Grep hits:\n" + "\n".join(evidence_lines[:30]) +
         "\n\nFile snippets:\n" + "\n\n".join(blocks)
     )
     artifacts_dir = state.get("artifacts_dir") or ""
     debug_text = debug_context(artifacts_dir) if artifacts_dir else ""
     if debug_text:
         user += f"\n\nDebug probe dumps:\n{debug_text}"
     data = _parse_json(llm.complete(system, user, json_mode=True))
     suspects = [s for s in data.get("suspects", []) if isinstance(s, str)]
     return {
         "hypothesis": data.get("hypothesis", ""),
         "suspects": suspects or state.get("suspects", []),
         "locate_evidence": evidence,
         "log": [
             f"locate: {len(hits)} grep hits"
             + (", debug dumps attached" if debug_text else "")
             + f", evidence={len(evidence)} file(s)"
             + f", suspects={suspects[:3]}"
         ],
     }
 
 
+def _extract_experiment(text: str) -> dict | None:
+    """Parse an optional structured A/B/C discriminating experiment from repro."""
+    candidate = str(text or "").strip()
+    if candidate.startswith("```"):
+        end = candidate.rfind("```")
+        if end > 3:
+            candidate = candidate[3:end].strip()
+            if candidate.lower().startswith("json"):
+                candidate = candidate[4:].strip()
+    try:
+        data = json.loads(candidate)
+    except json.JSONDecodeError:
+        return None
+    if not isinstance(data, dict):
+        return None
+    experiment = data.get("experiment")
+    if not isinstance(experiment, dict):
+        return None
+    commands = {
+        key: experiment.get(key)
+        for key in ("baseline_cmd", "treatment_cmd", "control_cmd")
+        if isinstance(experiment.get(key), str) and experiment[key].strip()
+    }
+    if not commands:
+        return None
+    return {
+        "commands": commands,
+        "expected": str(experiment.get("expected") or ""),
+        "matrix": {
+            "batch_id": "repro-discrimination",
+            "repo": ".",
+            "entries": [
+                {"id": key.replace("_cmd", ""), "cmd": cmd, "skip_if": False}
+                for key, cmd in commands.items()
+            ],
+        },
+    }
+
+
 def repro(state: BugFixState) -> dict:
     llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
     system = (
         "[repro] You write minimal reproductions for bugs. "
-        "Reply with a short fenced code block or steps that reproduce the defect."
+        "Reply with a short fenced code block or steps that reproduce the defect. "
+        "If the root cause may be test/automation rather than product code, "
+        "also include a JSON object with an 'experiment' key giving "
+        "baseline_cmd / treatment_cmd / control_cmd and expected outcomes "
+        "so the conclusion can be verified by an executable A/B/C comparison."
     )
     user = (
         f"Bug: {state.get('bug')}\nHypothesis: {state.get('hypothesis', '')}\n"
         f"Suspects: {state.get('suspects', [])}"
     )
     text = llm.complete(system, user)
     artifact = _write_artifact(state, f"repro-{state.get('attempts', 0)}.md", text)
-    return {
+    experiment = _extract_experiment(text)
+    matrix_path = None
+    if experiment is not None:
+        matrix_path = _write_artifact(
+            state,
+            f"discrimination-matrix-{state.get('attempts', 0)}.json",
+            json.dumps(experiment["matrix"], ensure_ascii=False, indent=2) + "\n",
+        )
+    out = {
         "repro": text,
         "artifacts": [artifact] if artifact else [],
-        "log": ["repro: reproduction drafted"],
+        "log": [
+            "repro: reproduction drafted"
+            + (" + discriminating experiment" if experiment else "")
+        ],
     }
+    if experiment is not None:
+        out["repro_experiment"] = {
+            "commands": experiment["commands"],
+            "expected": experiment["expected"],
+            "matrix_path": matrix_path,
+        }
+    return out
 
 
 def fix(state: BugFixState) -> dict:
     llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
     system = (
         "[fix] You are a senior game-client engineer. Produce a minimal patch. "
         "Only modify files that exist in the repository; never invent paths. "
         "Reply with one fenced ```diff block (unified diff) and nothing else."
     )
     evidence_blocks: list[str] = []
     used = 0
     for item in state.get("locate_evidence") or []:
         remaining = MAX_EVIDENCE_CHARS - used
         if remaining <= 0:
             break
         block = (
             f"--- {item.get('file')} ---\n{item.get('snippet', '')}"
         )[:remaining]
         evidence_blocks.append(block)
         used += len(block)
     evidence_text = "\n\n".join(evidence_blocks) or "(none)"
     user = (
         f"Bug: {state.get('bug')}\nHypothesis: {state.get('hypothesis', '')}\n"
         f"Repro:\n{state.get('repro', '')[:3000]}\n"
         f"Suspects: {state.get('suspects', [])}\n"
         f"Source evidence (real files):\n{evidence_text}\n"
         f"Previous verification failure:\n{state.get('verify_output', '')[-3000:]}"
     )
     text = llm.complete(system, user)
     # Unified diffs need a terminating newline (Apple patch rejects the last
     # context line otherwise); _parse_fence guarantees exactly one.
     patch = _parse_fence(text, "diff") or text
     note = ""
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
 
@@ -699,88 +760,97 @@ def review(state: BugFixState) -> dict:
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
+    experiment = state.get("repro_experiment") or {}
+    experiment_line = ""
+    if experiment.get("matrix_path"):
+        experiment_line = (
+            f"\n- discriminating experiment: "
+            f"`bugfix-loop batch --matrix {experiment['matrix_path']}`\n"
+            f"- expected: {experiment.get('expected', '')}\n"
+        )
     report = (
         f"# Bugfix escalated: {state.get('task_id', '?')}\n"
         f"- llm provider: {state.get('llm_provider') or 'unknown'}\n"
         f"- allow_write: {str(allow_write).lower()} (failure: {failure_kind})\n"
         f"- attempts: {state.get('attempts', 0)}/{state.get('max_attempts', DEFAULT_MAX_ATTEMPTS)}\n"
         f"- verify kind: {label}" + (f" ({kind})" if kind else "") + "\n"
         f"- last verify output:\n```\n{state.get('verify_output', '')[-4000:]}\n```\n"
         f"- review notes: {state.get('review_notes', '')}\n"
+        f"{experiment_line}"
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
diff --git a/src/bugfix_loop/state.py b/src/bugfix_loop/state.py
index 9361070..9213ff3 100644
--- a/src/bugfix_loop/state.py
+++ b/src/bugfix_loop/state.py
@@ -55,105 +55,106 @@ def merge_shared(current: dict | None, update: dict | None) -> dict:
                 "seq": kept[0]["seq"],
                 "node": "baseline",
                 "patch": {**folded, **kept[0]["patch"]},
             },
             *kept[1:],
         ]
     return {
         "version": version,
         "values": {**values, **patch},
         "history": history,
     }
 
 
 def replay_shared(shared: dict | None, version: int | None = None) -> dict:
     """Rebuild the blackboard at ``version`` from its history (#30 P2).
 
     Raises ``ValueError`` when the requested version was dropped by the
     history bound (see :data:`MAX_SHARED_HISTORY`).
     """
     history = (shared or {}).get("history") or []
     if version == 0:
         return {}  # the empty board is always replayable
     if version is not None and history and version < int(history[0].get("seq", 0)):
         raise ValueError(
             f"version {version} is no longer replayable "
             f"(earliest {history[0].get('seq')})"
         )
     values: dict = {}
     for entry in history:
         if version is not None and int(entry.get("seq", 0)) > version:
             break
         values.update(entry.get("patch") or {})
     return values
 
 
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
     phase: str                     # 褰撳墠鑺傜偣鍚嶏紙妗嗘灦寮曟搸璁拌处锛?     attempts: int
     thread_id: str                 # persisted thread identifier (resume / inspect)
     session_id: str                # OpenCode session that launched this run (plugin attribution)
     project_dir: str               # absolute repo path (attribution fallback for repo=".")
     artifacts_dir: str             # thread artifact directory (repro / patch / report)
 
     # --- analysis ---
     category: str                  # engine-crash | logic | asset | perf | build
     severity: str                  # low | medium | high
     suspects: list[str]            # candidate files
     locate_evidence: list[dict]    # {file, lines, snippet} read by locate, used by fix
     hypothesis: str
     repro: str                     # reproduction snippet / steps
+    repro_experiment: dict         # optional executable A/B/C discrimination matrix
 
     # --- fix ---
     patch: str                     # unified diff or full-file replacement
     patch_files: list[str]         # files touched by the patch
 
     # --- verification ---
     verify_ok: bool
     verify_output: str
 
     # --- review / gate ---
     review_verdict: str            # pass | warn | fail
     review_notes: str
     reject_reason: str
     approved: bool
 
     # --- patch application (apply subcommand, after human approval) ---
     applied: bool                  # patch written into the repo
     applied_files: list[str]       # repo-relative paths written by apply
     apply_output: str              # combined git/patch output of the last apply/revert
     backup_dir: str                # <thread_dir>/backup/<apply_id> (manifest + file copies)
 
     # --- output ---
     status: str                    # running | awaiting_approval | done | failed
     report: str
     artifacts: Annotated[list[str], operator.add]   # append-only across nodes
     artifact_manifest: Annotated[list[dict], operator.add]  # archived artifacts (path/kind/size/source)
     log: Annotated[list[str], operator.add]
     shared: Annotated[dict, merge_shared]  # 鍏变韩榛戞澘 {version, values, history}锛?30 P2锛?     # --- investigate: LLM-driven tool loop (#30 P3) ---
     investigate_max_steps: int      # tool decisions per investigate stage
     investigate_max_seconds: float  # wall-clock budget of the tool loop
     investigate_summary: str        # the loop's final answer
     tool_history: Annotated[list[dict], operator.add]  # append-only observations
     messages: list[dict]            # initial conversation for the tool loop (read-only)
     events: list[str]              # 鑺傜偣鎵ц杞ㄨ抗锛堟鏋跺紩鎿庣淮鎶わ紝鐜舰鎴柇锛?
 succeeded in 248ms:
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
        parsed = nodes._extract_experiment(
            '```json\n{"experiment": {"baseline_cmd": "echo A", '
            '"treatment_cmd": "echo B", "expected": "A fails, B passes"}}\n```'
        )
        self.assertEqual(parsed["commands"]["baseline_cmd"], "echo A")
        self.assertEqual(parsed["expected"], "A fails, B passes")
        self.assertEqual(len(parsed["matrix"]["entries"]), 2)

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

codex
鐩墠鐪嬪埌妯″瀷閫夋嫨鏀瑰姩娌℃湁纰板埌 verify 璺敱锛涙垜鍦ㄦ牳瀵?experiment 鐨勬彁鍙栬竟鐣屻€佺煩闃?schema 鍜屽疄闄呰惤鐩樿矾寰勶紝杩欏嚑澶勫喅瀹氱 6 椤硅兘涓嶈兘琚閮ㄩ噸鏀俱€?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/nodes.py | Select-Object -Skip 400 -First 250' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "BUGFIX_LLM_MODEL|_opencode_model|opencode_model_hint|repro_experiment|discrimination-matrix|ModelNotFoundError" tests src/bugfix_loop' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/nodes.py | Select-Object -Skip 300 -First 110' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n \"def _write_artifact|def verify|route_verify|verify_ok|repro\\(\" src/bugfix_loop" in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/batch.py | Select-Object -First 150' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 268ms:
tests\test_issue31_followup.py:30:                os.environ, {"BUGFIX_LLM_MODEL": raw}
tests\test_issue31_followup.py:32:                self.assertEqual(llm_mod._opencode_model(), expected)
tests\test_issue31_followup.py:37:                os.environ, {"BUGFIX_LLM_MODEL": bad}
tests\test_issue31_followup.py:40:                    llm_mod._opencode_model()
tests\test_issue31_followup.py:43:    def test_hint_only_for_opencode_model_errors(self):
tests\test_issue31_followup.py:44:        err = 'opencode-server: HTTP 404: {"_tag":"ModelNotFoundError"}'
tests\test_issue31_followup.py:45:        self.assertIn("opencode service restart", llm_mod.opencode_model_hint(err))
tests\test_issue31_followup.py:46:        self.assertIn("BUGFIX_LLM_MODEL=default", llm_mod.opencode_model_hint(err))
tests\test_issue31_followup.py:47:        self.assertEqual(llm_mod.opencode_model_hint("some unrelated error"), "some unrelated error")
tests\test_issue31_followup.py:94:        experiment = result["repro_experiment"]
tests\test_issue31_followup.py:110:                "repro_experiment": experiment,
src/bugfix_loop\llm.py:203:def _opencode_model() -> str:
src/bugfix_loop\llm.py:218:                f"BUGFIX_LLM_MODEL must be 'provider/model', an alias "
src/bugfix_loop\llm.py:230:def opencode_model_hint(message: str) -> str:
src/bugfix_loop\llm.py:233:    if "ModelNotFoundError" not in text and "404" not in text:
src/bugfix_loop\llm.py:241:        "`opencode api get /api/model`, or set BUGFIX_LLM_MODEL=default "
src/bugfix_loop\llm.py:277:            model=_opencode_model() or None,
src/bugfix_loop\nodes.py:374:            f"discrimination-matrix-{state.get('attempts', 0)}.json",
src/bugfix_loop\nodes.py:386:        out["repro_experiment"] = {
src/bugfix_loop\nodes.py:830:    experiment = state.get("repro_experiment") or {}
src/bugfix_loop\state.py:125:    repro_experiment: dict         # optional executable A/B/C discrimination matrix
src/bugfix_loop\cli.py:17:from .llm import opencode_model_hint
src/bugfix_loop\cli.py:157:        print(f"bugfix-loop: error: {opencode_model_hint(str(exc))}", file=sys.stderr)
src/bugfix_loop\cli.py:160:        print(f"bugfix-loop: error: {opencode_model_hint(str(exc))}", file=sys.stderr)
tests\test_opencode_config.py:75:                "BUGFIX_LLM_MODEL": "m1",
tests\test_opencode_config.py:198:        self.assertEqual(self.mapping()["BUGFIX_LLM_MODEL"], "m2")
tests\test_opencode_config.py:220:        self.assertEqual(values["BUGFIX_LLM_MODEL"], "m1")
tests\test_opencode_config.py:229:        values = self.mapping(env={"ALPHA_KEY": SENTINEL, "BUGFIX_LLM_MODEL": "from-env"})
tests\test_opencode_config.py:230:        self.assertEqual(values["BUGFIX_LLM_MODEL"], "from-env")

 succeeded in 318ms:
    evidence_blocks: list[str] = []
    used = 0
    for item in state.get("locate_evidence") or []:
        remaining = MAX_EVIDENCE_CHARS - used
        if remaining <= 0:
            break
        block = (
            f"--- {item.get('file')} ---\n{item.get('snippet', '')}"
        )[:remaining]
        evidence_blocks.append(block)
        used += len(block)
    evidence_text = "\n\n".join(evidence_blocks) or "(none)"
    user = (
        f"Bug: {state.get('bug')}\nHypothesis: {state.get('hypothesis', '')}\n"
        f"Repro:\n{state.get('repro', '')[:3000]}\n"
        f"Suspects: {state.get('suspects', [])}\n"
        f"Source evidence (real files):\n{evidence_text}\n"
        f"Previous verification failure:\n{state.get('verify_output', '')[-3000:]}"
    )
    text = llm.complete(system, user)
    # Unified diffs need a terminating newline (Apple patch rejects the last
    # context line otherwise); _parse_fence guarantees exactly one.
    patch = _parse_fence(text, "diff") or text
    note = ""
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


 succeeded in 255ms:
src/bugfix_loop\nodes.py:101:def _write_artifact(state: BugFixState, name: str, content: str) -> str | None:
src/bugfix_loop\nodes.py:353:def repro(state: BugFixState) -> dict:
src/bugfix_loop\nodes.py:441:def verify(state: BugFixState) -> dict:
src/bugfix_loop\nodes.py:490:            "verify_ok": False,
src/bugfix_loop\nodes.py:501:            "verify_ok": False,
src/bugfix_loop\nodes.py:519:            "verify_ok": False,
src/bugfix_loop\nodes.py:535:            "verify_ok": False,
src/bugfix_loop\nodes.py:548:            "verify_ok": False,
src/bugfix_loop\nodes.py:611:                    "verify_ok": False,
src/bugfix_loop\nodes.py:626:                    "verify_ok": False,
src/bugfix_loop\nodes.py:640:                    "verify_ok": False,
src/bugfix_loop\nodes.py:657:                    "verify_ok": False,
src/bugfix_loop\nodes.py:676:                        "verify_ok": False,
src/bugfix_loop\nodes.py:713:                "verify_ok": ok,
src/bugfix_loop\nodes.py:724:            "verify_ok": False,
src/bugfix_loop\nodes.py:733:            "verify_ok": False,
src/bugfix_loop\nodes.py:742:def route_verify(state: BugFixState) -> str:
src/bugfix_loop\nodes.py:743:    if state.get("verify_ok"):
src/bugfix_loop\nodes.py:798:            f"- verify: {'ok' if state.get('verify_ok') else 'failed'}",
src/bugfix_loop\state.py:132:    verify_ok: bool
src/bugfix_loop\graph.py:47:        nodes.route_verify,
src/bugfix_loop\runner.py:74:    "verify_ok",
src/bugfix_loop\runner.py:718:            state["verify_ok"] = False

 succeeded in 296ms:
    return {
        "hypothesis": data.get("hypothesis", ""),
        "suspects": suspects or state.get("suspects", []),
        "locate_evidence": evidence,
        "log": [
            f"locate: {len(hits)} grep hits"
            + (", debug dumps attached" if debug_text else "")
            + f", evidence={len(evidence)} file(s)"
            + f", suspects={suspects[:3]}"
        ],
    }


def _extract_experiment(text: str) -> dict | None:
    """Parse an optional structured A/B/C discriminating experiment from repro."""
    candidate = str(text or "").strip()
    if candidate.startswith("```"):
        end = candidate.rfind("```")
        if end > 3:
            candidate = candidate[3:end].strip()
            if candidate.lower().startswith("json"):
                candidate = candidate[4:].strip()
    try:
        data = json.loads(candidate)
    except json.JSONDecodeError:
        return None
    if not isinstance(data, dict):
        return None
    experiment = data.get("experiment")
    if not isinstance(experiment, dict):
        return None
    commands = {
        key: experiment.get(key)
        for key in ("baseline_cmd", "treatment_cmd", "control_cmd")
        if isinstance(experiment.get(key), str) and experiment[key].strip()
    }
    if not commands:
        return None
    return {
        "commands": commands,
        "expected": str(experiment.get("expected") or ""),
        "matrix": {
            "batch_id": "repro-discrimination",
            "repo": ".",
            "entries": [
                {"id": key.replace("_cmd", ""), "cmd": cmd, "skip_if": False}
                for key, cmd in commands.items()
            ],
        },
    }


def repro(state: BugFixState) -> dict:
    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
    system = (
        "[repro] You write minimal reproductions for bugs. "
        "Reply with a short fenced code block or steps that reproduce the defect. "
        "If the root cause may be test/automation rather than product code, "
        "also include a JSON object with an 'experiment' key giving "
        "baseline_cmd / treatment_cmd / control_cmd and expected outcomes "
        "so the conclusion can be verified by an executable A/B/C comparison."
    )
    user = (
        f"Bug: {state.get('bug')}\nHypothesis: {state.get('hypothesis', '')}\n"
        f"Suspects: {state.get('suspects', [])}"
    )
    text = llm.complete(system, user)
    artifact = _write_artifact(state, f"repro-{state.get('attempts', 0)}.md", text)
    experiment = _extract_experiment(text)
    matrix_path = None
    if experiment is not None:
        matrix_path = _write_artifact(
            state,
            f"discrimination-matrix-{state.get('attempts', 0)}.json",
            json.dumps(experiment["matrix"], ensure_ascii=False, indent=2) + "\n",
        )
    out = {
        "repro": text,
        "artifacts": [artifact] if artifact else [],
        "log": [
            "repro: reproduction drafted"
            + (" + discriminating experiment" if experiment else "")
        ],
    }
    if experiment is not None:
        out["repro_experiment"] = {
            "commands": experiment["commands"],
            "expected": experiment["expected"],
            "matrix_path": matrix_path,
        }
    return out


def fix(state: BugFixState) -> dict:
    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
    system = (
        "[fix] You are a senior game-client engineer. Produce a minimal patch. "
        "Only modify files that exist in the repository; never invent paths. "
        "Reply with one fenced ```diff block (unified diff) and nothing else."
    )
    evidence_blocks: list[str] = []
    used = 0
    for item in state.get("locate_evidence") or []:
        remaining = MAX_EVIDENCE_CHARS - used
        if remaining <= 0:
            break
        block = (
            f"--- {item.get('file')} ---\n{item.get('snippet', '')}"
        )[:remaining]
        evidence_blocks.append(block)

 succeeded in 308ms:
"""Read-only batch regression mode (#32).

``batch --matrix`` executes a list of CLI commands / probes and writes a
PASS/FAIL/SKIP matrix plus per-entry evidence.  It never generates patches and
never modifies the target repository.  A FAIL entry can be exported as a
``task.json`` for ``bugfix-loop run``.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from .adapters import get_test_adapter
from .tools import DEFAULT_TIMEOUT, archive_artifact, repo_sandbox

_SAFE_ID = re.compile(r"^[A-Za-z0-9._-]+$")

#: Adapters that must drive the live project (e.g. an open Unity editor).
#: All other adapters run inside a throw-away copy so batch is truly read-only.
LIVE_ADAPTERS = frozenset({"uloop-probe"})


@dataclass(frozen=True)
class BatchEntry:
    id: str
    cmd: str
    adapter: str = "shell"
    cwd: str = ""
    timeout: int | None = None
    bug: str = ""
    logs: str = ""
    skip_if: bool = False

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "cmd": self.cmd,
            "adapter": self.adapter,
            "cwd": self.cwd,
            "timeout": self.timeout,
            "bug": self.bug,
            "logs": self.logs,
            "skip_if": self.skip_if,
        }


@dataclass(frozen=True)
class BatchMatrix:
    batch_id: str
    repo: str
    entries: tuple[BatchEntry, ...]

    @classmethod
    def from_dict(cls, data: object) -> "BatchMatrix":
        if not isinstance(data, dict):
            raise ValueError("batch matrix must be a JSON object")
        batch_id = data.get("batch_id")
        repo = data.get("repo") or "."
        raw_entries = data.get("entries")
        if (
            not isinstance(batch_id, str)
            or ".." in batch_id
            or not _SAFE_ID.fullmatch(batch_id)
        ):
            raise ValueError(f"invalid batch_id: {batch_id!r}")
        if not isinstance(repo, str) or not repo.strip():
            raise ValueError("repo must be a non-empty string")
        if not isinstance(raw_entries, list) or not raw_entries:
            raise ValueError("entries must be a non-empty list")
        entries: list[BatchEntry] = []
        seen: set[str] = set()
        for item in raw_entries:
            if not isinstance(item, dict):
                raise ValueError("each entry must be an object")
            entry_id = item.get("id")
            cmd = item.get("cmd")
            if not isinstance(entry_id, str) or not _SAFE_ID.fullmatch(entry_id):
                raise ValueError(f"invalid entry id: {entry_id!r}")
            if entry_id in seen:
                raise ValueError(f"duplicate entry id: {entry_id!r}")
            seen.add(entry_id)
            if not isinstance(cmd, str) or not cmd.strip():
                raise ValueError(f"entry {entry_id!r}: cmd must be a non-empty string")
            adapter = item.get("adapter", "shell")
            if not isinstance(adapter, str) or not adapter.strip():
                raise ValueError(f"entry {entry_id!r}: adapter must be a string")
            timeout = item.get("timeout")
            if timeout is not None and (
                isinstance(timeout, bool) or not isinstance(timeout, int) or timeout < 1
            ):
                raise ValueError(f"entry {entry_id!r}: timeout must be an int >= 1")
            cwd = item.get("cwd", "")
            for field_name in ("cwd", "bug", "logs"):
                if item.get(field_name) is not None and not isinstance(item[field_name], str):
                    raise ValueError(f"entry {entry_id!r}: {field_name} must be a string")
            skip_if = item.get("skip_if", False)
            if not isinstance(skip_if, bool):
                raise ValueError(f"entry {entry_id!r}: skip_if must be a bool")
            entries.append(
                BatchEntry(
                    id=entry_id,
                    cmd=cmd,
                    adapter=adapter.strip(),
                    cwd=cwd or "",
                    timeout=timeout,
                    bug=item.get("bug") or "",
                    logs=item.get("logs") or "",
                    skip_if=skip_if,
                )
            )
        return cls(batch_id=batch_id.strip(), repo=repo.strip(), entries=tuple(entries))

    @classmethod
    def from_file(cls, path: str | Path) -> "BatchMatrix":
        return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))


def _markdown_summary(result: dict) -> str:
    lines = [
        f"# Batch report: {result['batch_id']}",
        "",
        f"- repo: {result['repo']}",
        f"- PASS: {result['counts']['PASS']}  FAIL: {result['counts']['FAIL']}  "
        f"SKIP: {result['counts']['SKIP']}",
        "",
        "| id | status | adapter | evidence |",
        "|----|--------|---------|----------|",
    ]
    for item in result["results"]:
        lines.append(
            f"| {item['id']} | {item['status']} | {item['adapter']} | "
            f"{item.get('artifact') or '-'} |"
        )
    return "\n".join(lines) + "\n"


def run_batch(
    matrix: BatchMatrix,
    *,
    out_dir: str | Path,
    adapter_factory: Callable[[str], Callable] = get_test_adapter,
) -> dict:
    """Run every entry read-only and write JSON + Markdown evidence.

    Non-live adapters execute inside a throw-away copy of ``repo``; a matrix
    command can therefore never modify the target repository. Live adapters

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/nodes.py | Select-Object -Skip 80 -First 45' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/tools.py | Select-Object -Skip 500 -First 120' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content tests/test_opencode_config.py | Select-Object -Skip 190 -First 70' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/graph.py | Select-Object -First 90' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/llm.py | Select-Object -First 310' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 269ms:
 succeeded in 292ms:
        data = json.loads(text)
        return data if isinstance(data, dict) else {}
    except json.JSONDecodeError:
        return {}


def _parse_fence(text: str, lang: str) -> str:
    """Extract a fenced block, keeping exactly one trailing newline.

    Unified diffs must end with a newline: ``patch`` (notably Apple patch 2.0)
    rejects a hunk whose last context line has no terminator.  ``.strip()` used
    to drop it, which only surfaced when the mock patch was applied for real.
    """
    match = re.search(rf"```(?:{lang})?\s*\n(.*?)```", text, re.S)
    if not match:
        return ""
    body = match.group(1).strip()
    return f"{body}\n" if body else ""


def _write_artifact(state: BugFixState, name: str, content: str) -> str | None:
    out_dir = state.get("artifacts_dir")
    if not out_dir:
        return None
    path = Path(out_dir) / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return str(path)


# --------------------------------------------------------------------------- #
# nodes
# --------------------------------------------------------------------------- #

def entry(state: BugFixState) -> dict:
    mode = state.get("mode") or "fix"
    return {"mode": mode, "log": [f"entry: mode={mode}"]}


def route_entry(state: BugFixState) -> str:
    return state.get("mode") or "fix"


def intake(state: BugFixState) -> dict:
    problems = []

 succeeded in 283ms:
                    "alpha": {
                        "options": {"baseURL": "https://alpha.example/v1"},
                        "models": {"m2": {}},
                    }
                },
            }
        )
        self.assertEqual(self.mapping()["BUGFIX_LLM_MODEL"], "m2")

    def test_find_config_honours_opencode_config_dir(self):
        env = {"OPENCODE_CONFIG_DIR": str(self.config_dir)}
        self.assertEqual(opencode_config.find_config(env), self.config_path)

    def test_jsonc_comments_and_trailing_commas(self):
        self.config_path.write_text(
            "// leading comment\n"
            "{\n"
            '  "model": "alpha/m1", // inline comment\n'
            "  /* block\n"
            "     comment */\n"
            '  "provider": {"alpha": {"options": {"baseURL": "https://a/v1"}}},\n'
            "}\n",
            encoding="utf-8",
        )
        values = opencode_config.opencode_llm_env(
            {"ALPHA_KEY": SENTINEL},
            config_path=self.config_path,
            auth_path=self.auth_path,
        )
        self.assertEqual(values["BUGFIX_LLM_MODEL"], "m1")

    def test_model_env_fallback(self):
        self.write_config(
            {
                "model": "alpha/",
                "provider": {"alpha": {"options": {"baseURL": "https://a/v1"}}},
            }
        )
        values = self.mapping(env={"ALPHA_KEY": SENTINEL, "BUGFIX_LLM_MODEL": "from-env"})
        self.assertEqual(values["BUGFIX_LLM_MODEL"], "from-env")

    def test_unreadable_config_reports_only_the_file_name(self):
        target = self.root / "broken" / "opencode.json"
        target.mkdir(parents=True)  # a directory: read_text raises OSError
        with self.assertRaises(ValueError) as raised:
            opencode_config.load_json_file(target)
        message = str(raised.exception)
        self.assertIn("opencode.json", message)
        self.assertNotIn(str(self.root), message)

    def test_malformed_config_types_are_rejected(self):
        cases = {
            "provider list": {"model": "alpha/m1", "provider": []},
            "options string": {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": "nope"}},
            },
            "models list": {
                "model": "alpha/m1",
                "provider": {"alpha": {"models": []}},
            },
        }
        for label, data in cases.items():
            with self.subTest(label):
                self.write_config(data)
                with self.assertRaises(ValueError):
                    self.mapping()

    def test_get_llm_uses_the_local_opencode_server(self):
        self.write_config({"model": "alpha/m1"})

 succeeded in 275ms:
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

 succeeded in 315ms:
"""LLM adapter layer (compatibility shim over ``loop_graph_core.llm``).

Three providers, selected by ``BUGFIX_LLM_PROVIDER`` (default: mock when no
API key is configured, otherwise openai-compatible):

  - ``openai-compatible``: any OpenAI-style ``/chat/completions`` endpoint
    (DeepSeek, DashScope, vLLM, LM Studio, ...) via urllib, no SDK needed.
  - ``anthropic``: Anthropic Messages API via urllib.
  - ``mock``: deterministic offline outputs so the whole graph runs with no
    network and no key.  Used for tests and demos.
  - ``opencode``: reuse the provider/model configured in OpenCode itself
    (see :mod:`bugfix_loop.opencode_config`).

Transport, error classification, retries and ``.env`` loading live in the
framework; this module keeps the project's ``BUGFIX_LLM_*`` environment prefix,
the historical class names and the business mock fixtures.

Config resolution order: environment variables > ``.env`` file in the
project root > defaults.
"""

from __future__ import annotations

import base64
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

from loop_graph_core.llm import (
    ANTHROPIC_BASE_URL,
    AnthropicLLM as _AnthropicLLM,
    ChatLLM,
    LLMError,
    LLMPermanentError,
    LLMResponseError,
    LLMTransientError,
    MockChatLLM,
    OpenAICompatLLM as _OpenAICompatLLM,
    chat_from_env,
    env_names,
    llm_max_retries,
    load_env,
    tag_of as _tag_of,
)
from loop_graph_core.llm import (
    llm_timeout as _framework_llm_timeout,
)

#: This project's environment prefix (kept for backwards compatibility).
ENV_PREFIX = "BUGFIX_LLM"

#: The node-facing interface: ``complete(system, user, *, json_mode) -> str``.
LLM = ChatLLM


class MockLLM(MockChatLLM):
    """Deterministic offline responses keyed by the node's system prompt tag."""

    # Each entry is matched by a tag the node puts at the start of its system
    # prompt, e.g. ``[classify]``.  Keeping the mapping here means the nodes
    # use exactly the same code path for mock and real models.
    _RESPONSES = {
        "classify": {
            "category": "logic",
            "severity": "medium",
            "suspects": ["src/compute.py"],
            "summary": "off-by-one in score calculation",
        },
        "locate": {
            "hypothesis": "score() indexes records without bounds check",
            "suspects": ["src/compute.py", "tests/test_compute.py"],
            "evidence": ["IndexError in stack trace", "no guard in score()"],
        },
        "repro": (
            "```python\n"
            "from src.compute import score\n"
            "assert score([1]) == 1  # raises IndexError on empty tail\n"
            "```"
        ),
        "fix": (
            "```diff\n"
            "--- a/src/compute.py\n"
            "+++ b/src/compute.py\n"
            "@@ -4,2 +4,4 @@\n"
            " def score(records):\n"
            "+    if not records:\n"
            "+        return 0\n"
            "     return records[0] + len(records[1:])\n"
            "```"
        ),
        "review": {
            "verdict": "pass",
            "notes": "guard clause addresses the IndexError; no behaviour change for non-empty input",
        },
    }

    def __init__(self) -> None:
        super().__init__(self._RESPONSES)


class OpenAICompatLLM(_OpenAICompatLLM):
    """OpenAI-compatible provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``.

    ``extra_headers`` are added to every request (the OpenCode Go gateway
    needs a browser user agent and an ``x-opencode-session`` header).
    """

    def __init__(self, *args, max_retries: int | None = None, extra_headers=None, **kwargs) -> None:
        if max_retries is None:
            max_retries = llm_max_retries(ENV_PREFIX)
        self.extra_headers = dict(extra_headers or {})
        super().__init__(*args, max_retries=max_retries, **kwargs)

    def _request(self, system: str, user: str, *, json_mode: bool, stream: bool):
        request = super()._request(system, user, json_mode=json_mode, stream=stream)
        for name, value in self.extra_headers.items():
            request.add_header(name, value)
        return request


class AnthropicLLM(_AnthropicLLM):
    """Anthropic provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``."""

    def __init__(self, *args, max_retries: int | None = None, **kwargs) -> None:
        if max_retries is None:
            max_retries = llm_max_retries(ENV_PREFIX)
        super().__init__(*args, max_retries=max_retries, **kwargs)


def llm_timeout() -> float:
    """Single-request timeout from ``BUGFIX_LLM_TIMEOUT`` (seconds)."""
    return _framework_llm_timeout(ENV_PREFIX)


# --------------------------------------------------------------------------- #
# OpenCode server (subscription) plumbing
# --------------------------------------------------------------------------- #

def _service_registration() -> dict:
    """``{hostname, password}`` from OpenCode's service registration file."""
    candidates: list[Path] = []
    config_dir = os.environ.get("OPENCODE_CONFIG_DIR", "").strip()
    if config_dir:
        candidates.append(Path(config_dir) / "service.json")
    xdg = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    candidates.append(Path(xdg) / "opencode" / "service.json")
    for path in candidates:
        if path.is_file():
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                return {}
            return data if isinstance(data, dict) else {}
    return {}


def _service_url() -> str:
    """Server URL printed by ``opencode service status`` (empty on failure)."""
    executable = shutil.which("opencode") or "opencode"
    try:
        proc = subprocess.run(
            [executable, "service", "status"],
            capture_output=True,
            text=True,
            timeout=30,
            encoding="utf-8",
            errors="replace",
        )
    except (OSError, subprocess.TimeoutExpired):
        return ""
    match = re.search(r"https?://\S+", proc.stdout or "")
    return match.group(0).strip() if match else ""


def _service_auth(registration: dict | None = None) -> str:
    """Authorization header for the local server (``Basic opencode:<pw>``)."""
    explicit = (os.environ.get("LOOP_OPENCODE_AUTH") or "").strip()
    if explicit:
        return explicit
    data = _service_registration() if registration is None else registration
    password = str(data.get("password") or "")
    if not password:
        return ""
    token = base64.b64encode(f"opencode:{password}".encode("utf-8")).decode("ascii")
    return f"Basic {token}"


#: Aliases for the subscription free model (the model id expected by the
#: local OpenCode server is ``provider/model``).
MODEL_ALIASES = {
    "subq": "opencode-go/subq-savant-1.4-free",
    "subq-savant": "opencode-go/subq-savant-1.4-free",
    "subq-savant-1.4-free": "opencode-go/subq-savant-1.4-free",
}

#: Explicit values that mean "do not send a model field; use the server default".
DEFAULT_MODEL_MARKERS = frozenset({"default", "auto", "server-default"})


def _opencode_model() -> str:
    """``provider/model`` from the bugfix env or OpenCode's own config.

    An alias (e.g. ``subq``) is expanded; ``default`` / ``auto`` leaves the
    model out of the request so the local server chooses its own configured
    model (#31 item 5). An empty override keeps the historical config fallback.
    """
    override = (os.environ.get(f"{ENV_PREFIX}_MODEL") or "").strip()
    if override.lower() in DEFAULT_MODEL_MARKERS:
        return ""
    if override in MODEL_ALIASES:
        return MODEL_ALIASES[override]
    if override:
        if override.count("/") != 1 or any(not part.strip() for part in override.split("/")):
            raise ValueError(
                f"BUGFIX_LLM_MODEL must be 'provider/model', an alias "
                f"({', '.join(sorted(MODEL_ALIASES))}), or 'default': got {override!r}"
            )
        return override
    try:
        from .opencode_config import find_config, load_json_file

        return str(load_json_file(find_config()).get("model") or "")
    except ValueError:
        return ""


def opencode_model_hint(message: str) -> str:
    """Append actionable guidance to an opencode-server model error (#31 item 5)."""
    text = str(message or "")
    if "ModelNotFoundError" not in text and "404" not in text:
        return text
    if "opencode-server" not in text and "opencode" not in text.lower():
        return text
    return (
        text
        + "\nHint: the running opencode server's model catalog may be stale. "
        "Retry, run `opencode service restart` and confirm the id with "
        "`opencode api get /api/model`, or set BUGFIX_LLM_MODEL=default "
        "so the server chooses its own configured model."
    )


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

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "def route_verify|def route_review|" src/bugfix_loop/nodes.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV47.md' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "class OpenCodeServerLLM|ModelNotFoundError|HTTP Error 404|HTTP 404" . --glob "*.py" --glob "!tests/test_issue31_followup.py"' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/nodes.py | Select-Object -Skip 735 -First 25; Get-Content src/bugfix_loop/runner.py | Select-Object -Skip 50 -First 35' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 248ms:
1:"""Graph nodes for the bugfix loop.
2:
3:Every node has the signature ``(state) -> dict`` and returns only the state
4:delta it produced.  Nodes never raise for expected failures; they record the
5:error in ``log`` so the graph can route on state instead of exceptions.
6:"""
7:
8:from __future__ import annotations
9:
10:import json
11:import re
12:from pathlib import Path
13:
14:from .adapters import get_test_adapter
15:from .llm import LLM
16:from .probe import debug_context
17:from .state import BugFixState
18:from .tools import (
19:    DEFAULT_TIMEOUT,
20:    archive_artifact,
21:    check_rel_path,
22:    extract_keywords,
23:    grep_repo,
24:    parse_patch,
25:    patch_real_path,
26:    patch_target_paths,
27:    patch_unavailable_reason,
28:    read_text,
29:    repo_sandbox,
30:    run_cmd,
31:    safe_repo_path,
32:)
33:
34:DEFAULT_MAX_ATTEMPTS = 3
35:
36:#: Bounds for the source evidence carried from locate to fix.
37:MAX_EVIDENCE_FILES = 5
38:MAX_EVIDENCE_CHARS = 12_000
39:SNIPPET_CHARS = 4_000
40:
41:#: Suffixes that count as source evidence. Historical patches, task JSON and
42:#: reports must not become "context": they carry earlier inventions forward.
43:SOURCE_SUFFIXES = frozenset(
44:    {
45:        ".py", ".pyi", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs",
46:        ".gd", ".cs", ".go", ".rs", ".java", ".kt", ".kts",
47:        ".c", ".h", ".cc", ".cpp", ".hpp", ".lua", ".sh", ".ps1",
48:        ".rb", ".php", ".swift", ".m", ".mm", ".vue", ".svelte", ".dart",
49:    }
50:)
51:
52:#: Path components that never provide source evidence.
53:NON_SOURCE_PARTS = frozenset(
54:    {".bugfix-loop", ".git", "node_modules", "__pycache__", ".venv"}
55:)
56:
57:
58:def _is_source_path(rel: str) -> bool:
59:    """True for code files outside state / VCS / dependency directories."""
60:    path = Path(rel)
61:    if any(part.lower() in NON_SOURCE_PARTS for part in path.parts[:-1]):
62:        return False
63:    return path.suffix.lower() in SOURCE_SUFFIXES
64:
65:
66:# --------------------------------------------------------------------------- #
67:# helpers
68:# --------------------------------------------------------------------------- #
69:
70:def _parse_json(text: str) -> dict:
71:    """Best-effort JSON extraction from an LLM response."""
72:    text = text.strip()
73:    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
74:    if fenced:
75:        text = fenced.group(1)
76:    else:
77:        brace = re.search(r"\{.*\}", text, re.S)
78:        if brace:
79:            text = brace.group(0)
80:    try:
81:        data = json.loads(text)
82:        return data if isinstance(data, dict) else {}
83:    except json.JSONDecodeError:
84:        return {}
85:
86:
87:def _parse_fence(text: str, lang: str) -> str:
88:    """Extract a fenced block, keeping exactly one trailing newline.
89:
90:    Unified diffs must end with a newline: ``patch`` (notably Apple patch 2.0)
91:    rejects a hunk whose last context line has no terminator.  ``.strip()` used
92:    to drop it, which only surfaced when the mock patch was applied for real.
93:    """
94:    match = re.search(rf"```(?:{lang})?\s*\n(.*?)```", text, re.S)
95:    if not match:
96:        return ""
97:    body = match.group(1).strip()
98:    return f"{body}\n" if body else ""
99:
100:
101:def _write_artifact(state: BugFixState, name: str, content: str) -> str | None:
102:    out_dir = state.get("artifacts_dir")
103:    if not out_dir:
104:        return None
105:    path = Path(out_dir) / name
106:    path.parent.mkdir(parents=True, exist_ok=True)
107:    path.write_text(content, encoding="utf-8")
108:    return str(path)
109:
110:
111:# --------------------------------------------------------------------------- #
112:# nodes
113:# --------------------------------------------------------------------------- #
114:
115:def entry(state: BugFixState) -> dict:
116:    mode = state.get("mode") or "fix"
117:    return {"mode": mode, "log": [f"entry: mode={mode}"]}
118:
119:
120:def route_entry(state: BugFixState) -> str:
121:    return state.get("mode") or "fix"
122:
123:
124:def intake(state: BugFixState) -> dict:
125:    problems = []
126:    if not state.get("bug"):
127:        problems.append("missing 'bug' description")
128:    if not state.get("repo"):
129:        problems.append("missing 'repo' path")
130:    if problems:
131:        return {"status": "failed", "log": [f"intake: {'; '.join(problems)}"]}
132:    repo = str(Path(state["repo"]).expanduser())
133:    return {
134:        "repo": repo,
135:        "attempts": state.get("attempts", 0),
136:        "max_attempts": state.get("max_attempts") or DEFAULT_MAX_ATTEMPTS,
137:        "status": "running",
138:        "log": [f"intake: task={state.get('task_id', '?')} repo={repo}"],
139:    }
140:
141:
142:def classify(state: BugFixState) -> dict:
143:    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
144:    system = (
145:        "[classify] You triage game-client bug reports. "
146:        "Reply with JSON: {\"category\": one of [engine-crash, logic, asset, perf, build], "
147:        "\"severity\": one of [low, medium, high], \"suspects\": [files], \"summary\": str}"
148:    )
149:    user = f"Bug: {state.get('bug')}\nLogs:\n{state.get('logs', '')[:4000]}"
150:    data = _parse_json(llm.complete(system, user, json_mode=True))
151:    return {
152:        "category": data.get("category", "logic"),
153:        "severity": data.get("severity", "medium"),
154:        "suspects": list(data.get("suspects", [])),
155:        "hypothesis": data.get("summary", ""),
156:        "log": [f"classify: {data.get('category', 'logic')}/{data.get('severity', 'medium')}"],
157:    }
158:
159:
160:#: Suffixes of executable/verification scripts protected from self-modification.
161:_TEST_SCRIPT_SUFFIXES = frozenset(
162:    {".sh", ".bat", ".cmd", ".ps1", ".py", ".js", ".ts", ".mjs", ".cjs", ".gd", ".cs"}
163:)
164:
165:
166:def _test_command_targets(test_cmd: str, repo: str) -> set[str]:
167:    """Repo-relative files referenced by ``test_cmd`` (#31, item 2).
168:
169:    A patch must never modify the command that verifies it: such a "fix"
170:    can turn any suite green without fixing the product.
171:    """
172:    import shlex
173:
174:    try:
175:        # posix=False preserves Windows backslashes instead of treating them
176:        # as shell escapes (rev42 M1).
177:        tokens = shlex.split(test_cmd or "", posix=False)
178:    except ValueError:
179:        tokens = (test_cmd or "").split()
180:    targets: set[str] = set()
181:    for token in tokens:
182:        cleaned = token.strip("\"'")
183:        if not cleaned or cleaned.startswith("-"):
184:            continue
185:        normalized = cleaned.replace("\\", "/")
186:        if "/" not in normalized and not Path(normalized).suffix:
187:            continue
188:        if Path(normalized).suffix.lower() not in _TEST_SCRIPT_SUFFIXES:
189:            continue
190:        try:
191:            resolved = safe_repo_path(repo, normalized)
192:        except ValueError:
193:            continue
194:        try:
195:            rel = resolved.relative_to(Path(repo).expanduser().resolve()).as_posix()
196:        except ValueError:
197:            continue
198:        targets.add(rel)
199:    return targets
200:
201:
202:def _window_around(text: str, line: int, limit: int) -> str:
203:    """Slice ``text`` around ``line`` (1-based), keeping at most ``limit`` chars.
204:
205:    Short files are returned whole; for long ones the window grows line by
206:    line around the target so the hit line (and its context) is preserved
207:    instead of the file head.
208:    """
209:    if len(text) <= limit:
210:        return text
211:    lines = text.splitlines(keepends=True)
212:    if not lines:
213:        return ""
214:    index = min(max(line - 1, 0), len(lines) - 1)
215:    begin = end = index
216:    size = len(lines[index])
217:    while True:
218:        grown = False
219:        if end + 1 < len(lines) and size + len(lines[end + 1]) <= limit:
220:            end += 1
221:            size += len(lines[end])
222:            grown = True
223:        if begin > 0 and size + len(lines[begin - 1]) <= limit:
224:            begin -= 1
225:            size += len(lines[begin])
226:            grown = True
227:        if not grown:
228:            break
229:    return "".join(lines[begin : end + 1])[:limit]
230:
231:
232:def locate(state: BugFixState) -> dict:
233:    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
234:    repo = state.get("repo", ".")
235:    keywords = extract_keywords(state.get("bug", "") + " " + state.get("logs", ""))
236:    hits: list[dict] = []
237:    for kw in keywords:
238:        hits.extend(grep_repo(repo, kw, limit=10))
239:        if len(hits) >= 30:
240:            break
241:    evidence_lines = [
242:        f"{h['file']}:{h['line']}: {h['text']}"
243:        for h in hits
244:        if _is_source_path(h["file"])
245:    ][:30] or [f"{h['file']}:{h['line']}: {h['text']}" for h in hits[:30]]
246:    # Evidence is kept in state (not only in this prompt) so the fix node can
247:    # read real source instead of inventing paths and hunk context (#29).
248:    evidence: list[dict] = []
249:    files = list(dict.fromkeys(h["file"] for h in hits))
250:    # Source files first: a thread's old patch or task JSON is not context, it
251:    # is the previous round's guess (rev25 root cause). Fall back to any file
252:    # only when the repo has no source hit at all.
253:    source_files = [rel for rel in files if _is_source_path(rel)]
254:    for raw_rel in source_files or files:
255:        if len(evidence) >= MAX_EVIDENCE_FILES:
256:            break
257:        rel = Path(raw_rel).as_posix()  # one separator style for the LLM
258:        try:
259:            path = safe_repo_path(repo, rel)
260:        except ValueError:
261:            continue
262:        hits_for_file = [h["line"] for h in hits if Path(h["file"]).as_posix() == rel]
263:        evidence.append(
264:            {
265:                "file": rel,
266:                "lines": hits_for_file[:5],
267:                "snippet": _window_around(
268:                    read_text(path, 256_000),
269:                    hits_for_file[0] if hits_for_file else 1,
270:                    SNIPPET_CHARS,
271:                ),
272:            }
273:        )
274:    blocks: list[str] = []
275:    used = 0
276:    for item in evidence:
277:        block = (
278:            f"--- {item['file']} (hits: {item['lines']}) ---\n{item['snippet']}"
279:        )
280:        remaining = MAX_EVIDENCE_CHARS - used
281:        if remaining <= 0:
282:            break
283:        block = block[:remaining]
284:        blocks.append(block)
285:        used += len(block)
286:    system = (
287:        "[locate] You localise bugs in a repository. "
288:        "Reply with JSON: {\"hypothesis\": str, \"suspects\": [relative file paths], \"evidence\": [str]}"
289:    )
290:    user = (
291:        f"Bug: {state.get('bug')}\nLogs: {state.get('logs', '')[:2000]}\n"
292:        f"Grep hits:\n" + "\n".join(evidence_lines[:30]) +
293:        "\n\nFile snippets:\n" + "\n\n".join(blocks)
294:    )
295:    artifacts_dir = state.get("artifacts_dir") or ""
296:    debug_text = debug_context(artifacts_dir) if artifacts_dir else ""
297:    if debug_text:
298:        user += f"\n\nDebug probe dumps:\n{debug_text}"
299:    data = _parse_json(llm.complete(system, user, json_mode=True))
300:    suspects = [s for s in data.get("suspects", []) if isinstance(s, str)]
301:    return {
302:        "hypothesis": data.get("hypothesis", ""),
303:        "suspects": suspects or state.get("suspects", []),
304:        "locate_evidence": evidence,
305:        "log": [
306:            f"locate: {len(hits)} grep hits"
307:            + (", debug dumps attached" if debug_text else "")
308:            + f", evidence={len(evidence)} file(s)"
309:            + f", suspects={suspects[:3]}"
310:        ],
311:    }
312:
313:
314:def _extract_experiment(text: str) -> dict | None:
315:    """Parse an optional structured A/B/C discriminating experiment from repro."""
316:    candidate = str(text or "").strip()
317:    if candidate.startswith("```"):
318:        end = candidate.rfind("```")
319:        if end > 3:
320:            candidate = candidate[3:end].strip()
321:            if candidate.lower().startswith("json"):
322:                candidate = candidate[4:].strip()
323:    try:
324:        data = json.loads(candidate)
325:    except json.JSONDecodeError:
326:        return None
327:    if not isinstance(data, dict):
328:        return None
329:    experiment = data.get("experiment")
330:    if not isinstance(experiment, dict):
331:        return None
332:    commands = {
333:        key: experiment.get(key)
334:        for key in ("baseline_cmd", "treatment_cmd", "control_cmd")
335:        if isinstance(experiment.get(key), str) and experiment[key].strip()
336:    }
337:    if not commands:
338:        return None
339:    return {
340:        "commands": commands,
341:        "expected": str(experiment.get("expected") or ""),
342:        "matrix": {
343:            "batch_id": "repro-discrimination",
344:            "repo": ".",
345:            "entries": [
346:                {"id": key.replace("_cmd", ""), "cmd": cmd, "skip_if": False}
347:                for key, cmd in commands.items()
348:            ],
349:        },
350:    }
351:
352:
353:def repro(state: BugFixState) -> dict:
354:    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
355:    system = (
356:        "[repro] You write minimal reproductions for bugs. "
357:        "Reply with a short fenced code block or steps that reproduce the defect. "
358:        "If the root cause may be test/automation rather than product code, "
359:        "also include a JSON object with an 'experiment' key giving "
360:        "baseline_cmd / treatment_cmd / control_cmd and expected outcomes "
361:        "so the conclusion can be verified by an executable A/B/C comparison."
362:    )
363:    user = (
364:        f"Bug: {state.get('bug')}\nHypothesis: {state.get('hypothesis', '')}\n"
365:        f"Suspects: {state.get('suspects', [])}"
366:    )
367:    text = llm.complete(system, user)
368:    artifact = _write_artifact(state, f"repro-{state.get('attempts', 0)}.md", text)
369:    experiment = _extract_experiment(text)
370:    matrix_path = None
371:    if experiment is not None:
372:        matrix_path = _write_artifact(
373:            state,
374:            f"discrimination-matrix-{state.get('attempts', 0)}.json",
375:            json.dumps(experiment["matrix"], ensure_ascii=False, indent=2) + "\n",
376:        )
377:    out = {
378:        "repro": text,
379:        "artifacts": [artifact] if artifact else [],
380:        "log": [
381:            "repro: reproduction drafted"
382:            + (" + discriminating experiment" if experiment else "")
383:        ],
384:    }
385:    if experiment is not None:
386:        out["repro_experiment"] = {
387:            "commands": experiment["commands"],
388:            "expected": experiment["expected"],
389:            "matrix_path": matrix_path,
390:        }
391:    return out
392:
393:
394:def fix(state: BugFixState) -> dict:
395:    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
396:    system = (
397:        "[fix] You are a senior game-client engineer. Produce a minimal patch. "
398:        "Only modify files that exist in the repository; never invent paths. "
399:        "Reply with one fenced ```diff block (unified diff) and nothing else."
400:    )
401:    evidence_blocks: list[str] = []
402:    used = 0
403:    for item in state.get("locate_evidence") or []:
404:        remaining = MAX_EVIDENCE_CHARS - used
405:        if remaining <= 0:
406:            break
407:        block = (
408:            f"--- {item.get('file')} ---\n{item.get('snippet', '')}"
409:        )[:remaining]
410:        evidence_blocks.append(block)
411:        used += len(block)
412:    evidence_text = "\n\n".join(evidence_blocks) or "(none)"
413:    user = (
414:        f"Bug: {state.get('bug')}\nHypothesis: {state.get('hypothesis', '')}\n"
415:        f"Repro:\n{state.get('repro', '')[:3000]}\n"
416:        f"Suspects: {state.get('suspects', [])}\n"
417:        f"Source evidence (real files):\n{evidence_text}\n"
418:        f"Previous verification failure:\n{state.get('verify_output', '')[-3000:]}"
419:    )
420:    text = llm.complete(system, user)
421:    # Unified diffs need a terminating newline (Apple patch rejects the last
422:    # context line otherwise); _parse_fence guarantees exactly one.
423:    patch = _parse_fence(text, "diff") or text
424:    note = ""
425:    try:
426:        # Same parser as verify/apply: the declared file set cannot drift from
427:        # the patch body (the old "+++" regex could).
428:        files = patch_target_paths(patch)
429:    except ValueError as exc:
430:        files = []
431:        note = f" (unparsable patch: {exc})"
432:    artifact = _write_artifact(state, f"patch-{state.get('attempts', 0)}.diff", patch)
433:    return {
434:        "patch": patch,
435:        "patch_files": files,
436:        "artifacts": [artifact] if artifact else [],
437:        "log": [f"fix: patch for {len(files)} file(s){note}"],
438:    }
439:
440:
441:def verify(state: BugFixState) -> dict:
442:    """Prove the fix in a throw-away copy: red before, green after.
443:
444:    The real repository is never touched: it is copied with
445:    :func:`~bugfix_loop.tools.repo_sandbox`, the defect test must fail on the
446:    copy, the patch is applied there, and the test must pass afterwards.
447:    """
448:    repo = state.get("repo") or None
449:    patch = state.get("patch") or ""
450:    attempts = state.get("attempts", 0)
451:    build_cmd = (state.get("build_cmd") or "").strip()
452:    test_cmd = (state.get("test_cmd") or "").strip()
453:
454:    #: Full command output is archived; only the tail goes back into state.
455:    output_limit = 20_000
456:    artifacts_dir = state.get("artifacts_dir")
457:    manifest: list[dict] = []
458:
459:    def tail(text: str) -> str:
460:        return text[-output_limit:]
461:
462:    def archive(name, data, kind="text", source=""):
463:        if not artifacts_dir:
464:            return
465:        manifest.append(
466:            archive_artifact(artifacts_dir, name, data, kind=kind, source=source)
467:        )
468:
469:    def archive_globs(sandbox_root):
470:        for pattern in state.get("artifact_globs") or []:
471:            try:
472:                matches = sorted(Path(sandbox_root).glob(pattern))
473:            except (OSError, ValueError):
474:                continue
475:            for path in matches:
476:                if not path.is_file():
477:                    continue
478:                kind = (
479:                    "report"
480:                    if path.suffix.lower() in {".xml", ".json"}
481:                    else "file"
482:                )
483:                try:
484:                    archive(path.name, path.read_bytes(), kind, f"glob:{pattern}")
485:                except OSError:
486:                    continue
487:
488:    if not repo or not patch.strip():
489:        return {
490:            "verify_ok": False,
491:            "verify_kind": "cannot_prove",
492:            "verify_output": "nothing to verify: repo or patch is empty",
493:            "attempts": attempts + 1,
494:            "log": ["verify: skipped (empty repo or patch)"],
495:            "artifact_manifest": manifest,
496:        }
497:    if not test_cmd:
498:        # No defect test means no evidence: a patch that merely keeps a green
499:        # suite green proves nothing.
500:        return {
501:            "verify_ok": False,
502:            "verify_kind": "cannot_prove",
503:            "verify_output": "cannot prove fix: no test_cmd configured",
504:            "attempts": attempts + 1,
505:            "log": ["verify: cannot_prove_fix (no test_cmd)"],
506:            "artifact_manifest": manifest,
507:        }
508:
509:    # #31 item 2: forbid a patch from editing the command that verifies it.
510:    protected = _test_command_targets(test_cmd, repo)
511:    touched = {Path(p).as_posix().replace("\\", "/") for p in (state.get("patch_files") or [])}
512:    try:
513:        touched.update(p.replace("\\", "/") for p in patch_target_paths(patch))
514:    except ValueError:
515:        pass
516:    overlap = sorted(protected & touched)
517:    if overlap:
518:        return {
519:            "verify_ok": False,
520:            "verify_kind": "test_tampered",
521:            "verify_output": (
522:                "cannot prove fix: patch modifies verification target(s): "
523:                + ", ".join(overlap)
524:            ),
525:            "attempts": attempts + 1,
526:            "log": [f"verify: rejected self-modifying test script ({', '.join(overlap)})"],
527:            "artifact_manifest": manifest,
528:        }
529:
530:    adapter_name = (state.get("adapter") or "shell").strip()
531:    try:
532:        test_adapter = get_test_adapter(adapter_name)
533:    except ValueError as exc:
534:        return {
535:            "verify_ok": False,
536:            "verify_kind": "environment",
537:            "verify_output": str(exc),
538:            "attempts": attempts + 1,
539:            "log": [f"verify: unknown test adapter {adapter_name!r}"],
540:            "artifact_manifest": manifest,
541:        }
542:    timeout = int(state.get("test_timeout") or DEFAULT_TIMEOUT)
543:    repeat = int(state.get("repeat") or 1)
544:
545:    repo_path = str(Path(repo).expanduser().resolve())
546:    if not Path(repo_path).is_dir():
547:        return {
548:            "verify_ok": False,
549:            "verify_kind": "environment",
550:            "verify_output": f"repository is not a directory: {repo}",
551:            "attempts": attempts + 1,
552:            "log": [f"verify: repository is not a directory: {repo}"],
553:            "artifact_manifest": manifest,
554:        }
555:    try:
556:        with repo_sandbox(
557:            repo_path, extra_ignores=tuple(state.get("ignore") or ())
558:        ) as sandbox:
559:            sandbox_str = str(sandbox)
560:            # Validate every target inside the copy *before running anything*:
561:            # -p1-stripped header paths plus the declared patch_files.  A
562:            # symlinked parent that points outside the copy is refused here.
563:            targets = patch_target_paths(patch)
564:            for rel in state.get("patch_files") or []:
565:                rel = check_rel_path(rel)
566:                if rel not in targets:
567:                    targets.append(rel)
568:            for rel in targets:
569:                safe_repo_path(sandbox_str, rel)
570:
571:            # A patch that edits a file which does not exist can only fail at
572:            # apply time; catch it here with a path hint instead.
573:            missing: list[str] = []
574:            for entry in parse_patch(patch):
575:                # Rename/copy metadata paths are already repo-relative (no -p1).
576:                normalize = (
577:                    check_rel_path
578:                    if entry.kind in ("rename", "copy")
579:                    else patch_real_path
580:                )
581:                for raw, must_exist in (
582:                    (entry.old_path, entry.kind != "create"),
583:                    (entry.new_path, False),
584:                ):
585:                    if raw is None:
586:                        continue
587:                    try:
588:                        rel = normalize(raw)
589:                    except ValueError:
590:                        continue  # rejected above
591:                    if must_exist and not (Path(sandbox_str) / rel).exists():
592:                        missing.append(rel)
593:            if missing:
594:                hints = []
595:                for rel in dict.fromkeys(missing):
596:                    name = Path(rel).name
597:                    candidates = []
598:                    for path in Path(sandbox_str).rglob(name):
599:                        if path.is_file():
600:                            candidates.append(path.relative_to(sandbox_str).as_posix())
601:                            if len(candidates) >= 3:
602:                                break
603:                    hint = (
604:                        f" (did you mean: {', '.join(candidates)})"
605:                        if candidates
606:                        else ""
607:                    )
608:                    hints.append(f"{rel}{hint}")
609:                message = "patch target does not exist: " + "; ".join(hints)
610:                return {
611:                    "verify_ok": False,
612:                    "verify_kind": "patch_failed",
613:                    "verify_output": message,
614:                    "attempts": attempts + 1,
615:                    "log": [f"verify: {message}"],
616:                    "artifact_manifest": manifest,
617:                }
618:
619:            code, output = test_adapter(
620:                test_cmd, cwd=sandbox_str, timeout=timeout, max_output=None
621:            )
622:            archive("verify-pre-patch.log", output, source="pre-patch test")
623:            archive_globs(sandbox_str)
624:            if code == 0:
625:                return {
626:                    "verify_ok": False,
627:                    "verify_kind": "cannot_prove",
628:                    "verify_output": tail(output),
629:                    "attempts": attempts + 1,
630:                    "log": ["verify: cannot_prove_fix (defect test is green before the patch)"],
631:                    "artifact_manifest": manifest,
632:                }
633:            pre_code, pre_output = code, tail(output)
634:
635:            patch_problem = patch_unavailable_reason()
636:            if patch_problem:
637:                # Applying the patch is the only proof of the fix: without the
638:                # system `patch` this is an explicit failure, never a green.
639:                return {
640:                    "verify_ok": False,
641:                    "verify_kind": "environment",
642:                    "verify_output": f"{pre_output}\ncannot prove fix: {patch_problem}",
643:                    "attempts": attempts + 1,
644:                    "log": [
645:                        f"verify: pre-patch red (exit={pre_code})",
646:                        "verify: cannot_prove_fix (patch unavailable)",
647:                    ],
648:                    "artifact_manifest": manifest,
649:                }
650:
651:            code, apply_output = run_cmd(
652:                "patch -p1 --batch --forward", cwd=sandbox_str, input_text=patch
653:            )
654:            archive("verify-patch.log", apply_output, source="patch apply")
655:            if code != 0:
656:                return {
657:                    "verify_ok": False,
658:                    "verify_kind": "patch_failed",
659:                    "verify_output": (
660:                        f"{pre_output}\npatch failed (exit {code}):\n{apply_output}"
661:                    ),
662:                    "attempts": attempts + 1,
663:                    "log": [
664:                        f"verify: pre-patch red (exit={pre_code})",
665:                        f"verify: patch apply failed (exit={code})",
666:                    ],
667:                    "artifact_manifest": manifest,
668:                }
669:
670:            log = [f"verify: pre-patch red (exit={pre_code})", "verify: patch applied"]
671:            if build_cmd:
672:                code, output = run_cmd(build_cmd, cwd=sandbox_str)
673:                archive("verify-build.log", output, source="build")
674:                if code != 0:
675:                    return {
676:                        "verify_ok": False,
677:                        "verify_kind": "test_failed",
678:                        "verify_output": tail(output),
679:                        "attempts": attempts + 1,
680:                        "log": log + [f"verify: post-patch build failed (exit={code})"],
681:                        "artifact_manifest": manifest,
682:                    }
683:            failures = 0
684:            for iteration in range(1, repeat + 1):
685:                code, output = test_adapter(
686:                    test_cmd, cwd=sandbox_str, timeout=timeout, max_output=None
687:                )
688:                archive(
689:                    f"verify-post-patch-{iteration}.log",
690:                    output,
691:                    source=f"post-patch test (iteration {iteration})",
692:                )
693:                archive_globs(sandbox_str)
694:                if code != 0:
695:                    failures = iteration
696:                    break
697:            ok = failures == 0
698:            if repeat > 1:
699:                note = (
700:                    f"verify: post-patch green ({repeat} runs)"
701:                    if ok
702:                    else f"verify: post-patch still failing "
703:                    f"(exit={code}, iteration {failures}/{repeat})"
704:                )
705:                log.append(note)
706:            else:
707:                log.append(
708:                    "verify: post-patch green"
709:                    if ok
710:                    else f"verify: post-patch still failing (exit={code})"
711:                )
712:            return {
713:                "verify_ok": ok,
714:                "verify_kind": "ok" if ok else "test_failed",
715:                "verify_output": tail(output),
716:                "attempts": attempts + (0 if ok else 1),
717:                "log": log,
718:                "artifact_manifest": manifest,
719:            }
720:    except OSError as exc:
721:        # Environment failure (disk full, permissions...): explicitly NOT a
722:        # product defect, so the escalation report can say so.
723:        return {
724:            "verify_ok": False,
725:            "verify_kind": "environment",
726:            "verify_output": f"verify environment failure (not a product defect): {exc}",
727:            "attempts": attempts + 1,
728:            "log": [f"verify: environment failure (not a product defect): {exc}"],
729:            "artifact_manifest": manifest,
730:        }
731:    except ValueError as exc:
732:        return {
733:            "verify_ok": False,
734:            "verify_kind": "patch_failed",
735:            "verify_output": f"verify failed: {exc}",
736:            "attempts": attempts + 1,
737:            "log": [f"verify: unsafe or unreadable patch/repo: {exc}"],
738:            "artifact_manifest": manifest,
739:        }
740:
741:
742:def route_verify(state: BugFixState) -> str:
743:    if state.get("verify_ok"):
744:        return "review"
745:    # #31 item 1: a non-discriminating test or a self-modifying patch cannot
746:    # be fixed by another retry with the same test_cmd: stop early.
747:    if state.get("verify_kind") in ("cannot_prove", "test_tampered"):
748:        return "escalate"
749:    if state.get("attempts", 0) >= state.get("max_attempts", DEFAULT_MAX_ATTEMPTS):
750:        return "escalate"
751:    return "retry"
752:
753:
754:def review(state: BugFixState) -> dict:
755:    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
756:    system = (
757:        "[review] You adversarially review bug-fix patches. "
758:        "Reply with JSON: {\"verdict\": one of [pass, warn, fail], \"notes\": str}"
759:    )
760:    user = (
761:        f"Bug: {state.get('bug')}\nPatch:\n{state.get('patch', '')[:6000]}\n"
762:        f"Verification output:\n{state.get('verify_output', '')[-3000:]}"
763:    )
764:    data = _parse_json(llm.complete(system, user, json_mode=True))
765:    verdict = data.get("verdict", "warn")
766:    return {
767:        "review_verdict": verdict,
768:        "review_notes": data.get("notes", ""),
769:        # A failed review consumes one attempt so the retry cycle always
770:        # converges to escalate instead of looping forever.
771:        "attempts": state.get("attempts", 0) + (1 if verdict == "fail" else 0),
772:        "log": [f"review: {verdict}"],
773:    }
774:
775:
776:def route_review(state: BugFixState) -> str:
777:    if state.get("review_verdict") == "fail":
778:        if state.get("attempts", 0) >= state.get("max_attempts", DEFAULT_MAX_ATTEMPTS):
779:            return "escalate"
780:        return "retry"
781:    return "gate"
782:
783:
784:def gate(state: BugFixState) -> dict:
785:    return {
786:        "status": "awaiting_approval",
787:        "log": ["gate: waiting for human approval (resume with --approve/--reject)"],
788:    }
789:
790:
791:def finalize(state: BugFixState) -> dict:
792:    report = "\n".join(
793:        [
794:            f"# Bugfix report: {state.get('task_id', '?')}",
795:            f"- llm provider: {state.get('llm_provider') or 'unknown'}",
796:            f"- category: {state.get('category', '?')} / {state.get('severity', '?')}",
797:            f"- attempts: {state.get('attempts', 0)}",
798:            f"- verify: {'ok' if state.get('verify_ok') else 'failed'}",
799:            f"- review: {state.get('review_verdict', '?')} {state.get('review_notes', '')}",
800:            f"- patch files: {', '.join(state.get('patch_files', [])) or 'none'}",
801:            f"- hypothesis: {state.get('hypothesis', '')}",
802:        ]
803:    )
804:    artifact = _write_artifact(state, "report.md", report)
805:    return {
806:        "status": "done",
807:        "approved": True,
808:        "report": report,
809:        "artifacts": [artifact] if artifact else [],
810:        "log": ["finalize: approved"],
811:    }
812:
813:
814:#: Human labels for ``verify_kind`` in the escalation report.
815:_VERIFY_KIND_LABELS = {
816:    "ok": "楠岃瘉閫氳繃",
817:    "test_failed": "琛ヤ竵鍚庢祴璇曚粛澶辫触",
818:    "patch_failed": "琛ヤ竵涓嶅彲搴旂敤",
819:    "cannot_prove": "鏃犳硶璇佹槑淇锛堟祴璇曚笉鍖哄垎缂洪櫡鎴栫己灏?test_cmd锛?,
820:    "test_tampered": "琛ヤ竵淇敼浜嗛獙璇佸懡浠ょ殑鐩爣鏂囦欢锛堣嚜鎴戦獙璇侊紝鎷掔粷锛?,
821:    "environment": "楠岃瘉鐜寮傚父锛堥潪浜у搧缂洪櫡锛?,
822:}
823:
824:
825:def escalate(state: BugFixState) -> dict:
826:    kind = state.get("verify_kind") or ""
827:    label = _VERIFY_KIND_LABELS.get(kind, "鏈煡锛堟棫绾跨▼鏃犲垎绫伙級")
828:    allow_write = state.get("allow_write") is True
829:    failure_kind = "verify-failed" if allow_write else "write-denied"
830:    experiment = state.get("repro_experiment") or {}
831:    experiment_line = ""
832:    if experiment.get("matrix_path"):
833:        experiment_line = (
834:            f"\n- discriminating experiment: "
835:            f"`bugfix-loop batch --matrix {experiment['matrix_path']}`\n"
836:            f"- expected: {experiment.get('expected', '')}\n"
837:        )
838:    report = (
839:        f"# Bugfix escalated: {state.get('task_id', '?')}\n"
840:        f"- llm provider: {state.get('llm_provider') or 'unknown'}\n"
841:        f"- allow_write: {str(allow_write).lower()} (failure: {failure_kind})\n"
842:        f"- attempts: {state.get('attempts', 0)}/{state.get('max_attempts', DEFAULT_MAX_ATTEMPTS)}\n"
843:        f"- verify kind: {label}" + (f" ({kind})" if kind else "") + "\n"
844:        f"- last verify output:\n```\n{state.get('verify_output', '')[-4000:]}\n```\n"
845:        f"- review notes: {state.get('review_notes', '')}\n"
846:        f"{experiment_line}"
847:    )
848:    artifact = _write_artifact(state, "escalation.md", report)
849:    return {
850:        "status": "failed",
851:        "approved": False,
852:        "failure_kind": failure_kind,
853:        "report": report,
854:        "artifacts": [artifact] if artifact else [],
855:        "log": ["escalate: retry budget exhausted"],
856:    }

 succeeded in 265ms:
.\src\bugfix_loop\llm.py:233:    if "ModelNotFoundError" not in text and "404" not in text:

 succeeded in 307ms:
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
#: reject states this project has always been able to persist.
_UNLIMITED_STATE_BYTES = sys.maxsize


#: thread ids become directory names: path-safe characters only, no ``..``.
THREAD_ID_RE = re.compile(r"[A-Za-z0-9._-]+")
THREAD_ID_MAX_LEN = 60

#: Lock file living next to ``state.json``; never part of the thread payload.
LOCK_FILENAME = _store.LOCK_FILE

#: Default upper bound (seconds) for waiting on a thread lock.
DEFAULT_THREAD_LOCK_TIMEOUT = _store.DEFAULT_LOCK_TIMEOUT_S

#: Upper bound for the in-process mutex wait (see ``file_lock``): keeps huge
#: finite timeouts from overflowing ``threading.Lock.acquire``.
_MAX_MUTEX_WAIT = 3600.0

#: Fields surfaced to CLI consumers; everything else stays in state.json.
_RESULT_FIELDS = (
    "status",
    "thread_id",
    "attempts",
    "verify_ok",
    "category",
    "severity",
    "review_verdict",
    "patch_files",
    "report",
    "artifacts",
)

#: Task fields that must be strings when present (validated in task.py).

#: Optional project-level config (task fields always win over it).

 succeeded in 480ms:
OpenAI Codex v0.179.0
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: max
reasoning summaries: none
session id: 01a2bf8a-3313-7bd3-ba6c-97277e73e4a2
--------
user
缁楊剙娲撻崡浣风鏉烆喖娲栫€光槄绱檙ev47閿涘绱版稉澶愭暰 B 閼靛尅绱濈€?#31 閸撯晙缍戠粭?5閵? 妞ゅ湱娈戦張顏呭絹娴溿倖鏁奸崝銊ｂ偓鍌滄纯閹恒儴顕板銉ょ稊閸栨亽鈧?#31 缁?5 妞ょ櫢绱欓弰鎯х础濡€崇€烽崥宥勭瑝閸欘垳鏁?/ 濞撳懏娅氶柨娆掝嚖閹绘劗銇氶敍澶涚窗
- llm.py閿涙瓉ODEL_ALIASES閿涘澃ubq / subq-savant-1.4-free -> opencode-go/subq-savant-1.4-free閿涘鈧笍EFAULT_MODEL_MARKERS閿涘潐efault/auto/server-default -> 娑撳秳绱?model閿涘矁铔?server 姒涙顓婚敍澶涚幢閺勬儳绱￠棃鐐寸《濡€崇€烽崥宥忕礄闂?provider/model 閺嶇厧绱￠敍澶嬪 ValueError閿涙稓鈹?override 娣囨繄鏆€閸樺棗褰?config fallback閿涙稒鏌婃晶?opencode_model_hint(message) 娑?404/ModelNotFoundError 鏉╄棄濮為妴瀹篹try / opencode service restart / BUGFIX_LLM_MODEL=default閵嗗秵褰佺粈鎭掆偓?- cli.py閿涙碍宕熼懢宄扮磽鐢憡妞傜紒?opencode_model_hint 鏉堟挸鍤妴?#31 缁?6 妞ょ櫢绱檙epro 缂佹捁顔戦崣顖炵崣鐠囦緤绱氶敍?- nodes.py閿涙瓨extract_experiment 娴?repro 鏉堟挸鍤憴锝嗙€介崣顖炩偓?JSON閿涘潚enced 閹存牜鍑?JSON閿涘鑵戦惃?experiment{baseline_cmd, treatment_cmd, control_cmd, expected}閿涙硜epro 閼哄倻鍋ｉ拃鐣屾磸 discrimination-matrix-<attempts>.json閿涘湐atchMatrix 閺嶇厧绱￠敍澶婅嫙鏉╂柨娲?repro_experiment 鐎涙顔岄敍娌瀞calate 閹躲儱鎲￠梽?`bugfix-loop batch --matrix <path>` 娑?expected閵?- state.py閿涙epro_experiment: dict閵?- tests/test_issue31_followup.py閿? 妞ょ懓娲栬ぐ鎺炵礆閵?閸╄櫣鍤庨敍姝厃thon 閸忋劑鍣?331 tests OK閿? skip閿涘鈧?閸欘垵鐦夋导顏勫灲閹诡噯绱?
1. 閸掝偄鎮?姒涙顓婚弽鍥唶/闂堢偞纭跺Ο鈥崇€烽崥宥堫攽娑撳搫绻€妞よ褰茬拠浣峰悏閿涙稓鈹?override 娑撳秴绶遍惍鏉戞綎 config fallback閵?2. opencode_model_hint 閸欘亞绮?opencode 404/ModelNotFoundError 鏉╄棄濮為幓鎰仛閿涘奔绗夊Ч鈩冪厠閸忔湹绮柨娆掝嚖閵?3. 閺?experiment 閻ㄥ嫭娅橀柅姘瀮閺?repro 鏉堟挸鍤稉宥嗗Г闁挎瑣鈧椒绗夋禍褏鏁撻惌鈺呮█閿涙稒婀?experiment 閺冨墎鏁撻幋鎰畱閻晠妯€韫囧懘銆忛懗鍊燁潶 BatchMatrix.from_file 閸旂姾娴囨稉?entry id 閸烆垯绔撮妴?4. escalate 閹躲儱鎲¤箛鍛淬€忛柧鐐复閻㈢喐鍨氶惃鍕叐闂冨吀绗?expected閿涙硜epro 缂佹捁顔戦張顏囶潶鐠囦焦妲戦崜宥勭瑝瀵版濂栭崫宥嗘＆閺?verify 闂傘劎顩﹂妴?鏉堟挸鍤敍姝廍RDICT: go | adjust | no-go閿涙背UST_FIX閿涘潚ile:line + 閸欘垵鐦夋导顏勫灲閹诡噯绱? OPTIONAL / NOTES閵?

codex
閹存垵鍘涢惇瀣紣娴ｆ粌灏悩鑸碘偓浣告嫲鏉╂瑥鍤戞径鍕弓閹绘劒姘?diff閿涘本瀵滄担鐘插灙閻ㄥ嫬娲撻弶鈥冲讲鐠囦椒鍚夐崚銈嗗祦闁劙銆嶇€光槄绱辨潻娆掔枂閸欘亜浠涢棃娆愨偓浣割吀閺屻儻绱濇稉宥夊櫢鐠烘垶绁寸拠鏇樷偓?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git diff --stat' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git diff --unified=60 -- llm.py cli.py nodes.py state.py tests/test_issue31_followup.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 286ms:
 M src/bugfix_loop/cli.py
 M src/bugfix_loop/llm.py
 M src/bugfix_loop/nodes.py
 M src/bugfix_loop/state.py
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV47.md
?? tests/test_issue31_followup.py

 succeeded in 313ms:
 src/bugfix_loop/cli.py   |  5 ++--
 src/bugfix_loop/llm.py   | 44 +++++++++++++++++++++++++++-
 src/bugfix_loop/nodes.py | 76 ++++++++++++++++++++++++++++++++++++++++++++++--
 src/bugfix_loop/state.py |  1 +
 4 files changed, 120 insertions(+), 6 deletions(-)

 succeeded in 275ms:
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "class BatchMatrix|BatchMatrix|_extract_experiment|opencode_model_hint|MODEL_ALIASES|DEFAULT_MODEL_MARKERS|repro_experiment|discrimination-matrix|ModelNotFoundError" src tests' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git diff --unified=70 -- src/bugfix_loop/llm.py src/bugfix_loop/cli.py src/bugfix_loop/nodes.py src/bugfix_loop/state.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content tests/test_issue31_followup.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 258ms:
tests\test_issue31_followup.py:17:from bugfix_loop.batch import BatchMatrix  # noqa: E402
tests\test_issue31_followup.py:44:        err = 'opencode-server: HTTP 404: {"_tag":"ModelNotFoundError"}'
tests\test_issue31_followup.py:45:        self.assertIn("opencode service restart", llm_mod.opencode_model_hint(err))
tests\test_issue31_followup.py:46:        self.assertIn("BUGFIX_LLM_MODEL=default", llm_mod.opencode_model_hint(err))
tests\test_issue31_followup.py:47:        self.assertEqual(llm_mod.opencode_model_hint("some unrelated error"), "some unrelated error")
tests\test_issue31_followup.py:59:    def test_extract_experiment_requires_commands(self):
tests\test_issue31_followup.py:60:        self.assertIsNone(nodes._extract_experiment("plain text reproduction"))
tests\test_issue31_followup.py:61:        self.assertIsNone(nodes._extract_experiment('{"experiment": {}}'))
tests\test_issue31_followup.py:62:        parsed = nodes._extract_experiment(
tests\test_issue31_followup.py:94:        experiment = result["repro_experiment"]
tests\test_issue31_followup.py:97:        matrix = BatchMatrix.from_file(matrix_path)
tests\test_issue31_followup.py:110:                "repro_experiment": experiment,
src\bugfix_loop\cli.py:17:from .llm import opencode_model_hint
src\bugfix_loop\cli.py:18:from .batch import BatchMatrix, export_task, run_batch
src\bugfix_loop\cli.py:141:            matrix = BatchMatrix.from_file(args.matrix)
src\bugfix_loop\cli.py:157:        print(f"bugfix-loop: error: {opencode_model_hint(str(exc))}", file=sys.stderr)
src\bugfix_loop\cli.py:160:        print(f"bugfix-loop: error: {opencode_model_hint(str(exc))}", file=sys.stderr)
src\bugfix_loop\nodes.py:314:def _extract_experiment(text: str) -> dict | None:
src\bugfix_loop\nodes.py:369:    experiment = _extract_experiment(text)
src\bugfix_loop\nodes.py:374:            f"discrimination-matrix-{state.get('attempts', 0)}.json",
src\bugfix_loop\nodes.py:386:        out["repro_experiment"] = {
src\bugfix_loop\nodes.py:830:    experiment = state.get("repro_experiment") or {}
src\bugfix_loop\llm.py:193:MODEL_ALIASES = {
src\bugfix_loop\llm.py:200:DEFAULT_MODEL_MARKERS = frozenset({"default", "auto", "server-default"})
src\bugfix_loop\llm.py:211:    if override.lower() in DEFAULT_MODEL_MARKERS:
src\bugfix_loop\llm.py:213:    if override in MODEL_ALIASES:
src\bugfix_loop\llm.py:214:        return MODEL_ALIASES[override]
src\bugfix_loop\llm.py:219:                f"({', '.join(sorted(MODEL_ALIASES))}), or 'default': got {override!r}"
src\bugfix_loop\llm.py:230:def opencode_model_hint(message: str) -> str:
src\bugfix_loop\llm.py:233:    if "ModelNotFoundError" not in text and "404" not in text:
src\bugfix_loop\state.py:125:    repro_experiment: dict         # optional executable A/B/C discrimination matrix
tests\test_batch.py:21:class BatchMatrixTests(unittest.TestCase):
tests\test_batch.py:34:                    batch_mod.BatchMatrix.from_dict(bad)
tests\test_batch.py:39:            matrix = batch_mod.BatchMatrix.from_dict(
tests\test_batch.py:64:            matrix = batch_mod.BatchMatrix.from_dict(
tests\test_batch.py:75:            matrix = batch_mod.BatchMatrix.from_dict(
tests\test_batch.py:103:                    batch_mod.BatchMatrix.from_dict(
tests\test_batch.py:110:            matrix = batch_mod.BatchMatrix.from_dict(
src\bugfix_loop\batch.py:52:class BatchMatrix:
src\bugfix_loop\batch.py:58:    def from_dict(cls, data: object) -> "BatchMatrix":
src\bugfix_loop\batch.py:118:    def from_file(cls, path: str | Path) -> "BatchMatrix":
src\bugfix_loop\batch.py:142:    matrix: BatchMatrix,

 succeeded in 272ms:
diff --git a/src/bugfix_loop/cli.py b/src/bugfix_loop/cli.py
index 6692cda..ad52beb 100644
--- a/src/bugfix_loop/cli.py
+++ b/src/bugfix_loop/cli.py
@@ -1,161 +1,162 @@
 """Command line interface for bugfix-loop.
 
 Output contract for other agents (娑撳鏁?: JSON on stdout with ``indent=2``,
 errors on stderr with exit code 1, thread state under
 ``<home>/.bugfix-loop/threads/<thread_id>/state.json``.
 """
 
 from __future__ import annotations
 
 import argparse
 import json
 import sys
 import tempfile
 from pathlib import Path
 
 from . import __version__, runtime
+from .llm import opencode_model_hint
 from .batch import BatchMatrix, export_task, run_batch
 from .runner import apply as apply_thread
 from .runner import inspect as inspect_thread
 from .runner import resume as resume_thread
 from .runner import run_task, validate_thread_id
 
 
 class Parser(argparse.ArgumentParser):
     """ArgumentParser that exits 1 (not argparse's 2) on usage errors."""
 
     def error(self, message):
         self.print_usage(sys.stderr)
         print(f"{self.prog}: error: {message}", file=sys.stderr)
         raise SystemExit(1)
 
 
 def _thread_id(value: str) -> str:
     try:
         return validate_thread_id(value)
     except ValueError as exc:
         raise argparse.ArgumentTypeError(str(exc)) from exc
 
 
 def _emit(payload: dict, out: str | None = None) -> None:
     text = json.dumps(payload, ensure_ascii=False, indent=2)
     if out:  # write first: a failing --out must not print a success-looking JSON
         Path(out).write_text(text + "\n", encoding="utf-8")
     print(text)
 
 
 def build_parser() -> argparse.ArgumentParser:
     parser = Parser(
         prog="bugfix-loop",
         description="LangGraph bug-fix loop with a zero-dependency fallback engine.",
     )
     parser.add_argument(
         "--home",
         default=".",
         help="directory holding .bugfix-loop/threads (default: current directory)",
     )
     parser.add_argument("--version", action="version", version=f"bugfix-loop {__version__}")
 
     sub = parser.add_subparsers(dest="command", required=True)
 
     run = sub.add_parser("run", help="run a task file")
     run.add_argument("--task", required=True, metavar="PATH", help="task JSON file")
     run.add_argument("--thread-id", type=_thread_id, help="explicit thread id (default: generated)")
     run.add_argument("--auto-approve", action="store_true", help="skip the human gate")
     run.add_argument("--max-attempts", type=int, help="override task max_attempts")
     run.add_argument("--out", metavar="FILE", help="also write the result JSON here")
 
     resume = sub.add_parser("resume", help="approve or reject a gated thread")
     resume.add_argument("thread_id", type=_thread_id)
     decision = resume.add_mutually_exclusive_group(required=True)
     decision.add_argument("--approve", action="store_true", help="accept the patch")
     decision.add_argument("--reject", metavar="REASON", help="send the loop back for rework")
 
     inspect = sub.add_parser("inspect", help="show a thread summary")
     inspect.add_argument("thread_id", type=_thread_id)
 
     apply_cmd = sub.add_parser(
         "apply", help="preview / write / revert an approved thread's patch"
     )
     apply_cmd.add_argument("thread_id", type=_thread_id)
     apply_mode = apply_cmd.add_mutually_exclusive_group()
     apply_mode.add_argument(
         "--write", action="store_true", help="write the patch into the repo (needs allow_write)"
     )
     apply_mode.add_argument(
         "--revert", action="store_true", help="restore the repo from the backup manifest"
     )
 
     batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
     batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
     batch.add_argument("--out", metavar="DIR", help="output directory (default: system temp/bugfix-batches/<batch_id>; must be outside the target repo)")
 
     batch_export = sub.add_parser(
         "batch-export", help="export one batch entry as a bugfix-loop run task.json"
     )
     batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
     batch_export.add_argument("--entry", required=True, help="entry id")
     batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
 
     sub.add_parser("engine", help="print the active graph engine")
 
     return parser
 
 
 def main(argv=None) -> int:
     parser = build_parser()
     args = parser.parse_args(argv)
     exit_code = 0
     try:
         if args.command == "run":
             if args.max_attempts is not None and args.max_attempts < 1:
                 raise ValueError("--max-attempts must be >= 1")
             result = run_task(
                 args.task,
                 home=args.home,
                 thread_id=args.thread_id,
                 auto_approve=args.auto_approve,
                 max_attempts=args.max_attempts,
             )
             _emit(result, args.out)
         elif args.command == "resume":
             result = resume_thread(
                 args.thread_id,
                 approved=bool(args.approve),
                 reason=args.reject or "",
                 home=args.home,
             )
             _emit(result)
         elif args.command == "inspect":
             _emit(inspect_thread(args.thread_id, home=args.home))
         elif args.command == "apply":
             result = apply_thread(
                 args.thread_id,
                 home=args.home,
                 dry_run=not (args.write or args.revert),
                 revert=args.revert,
             )
             _emit(result)
         elif args.command == "batch":
             matrix = BatchMatrix.from_file(args.matrix)
             out = (
                 Path(args.out)
                 if args.out
                 else Path(tempfile.gettempdir()) / "bugfix-batches" / matrix.batch_id
             )
             result = run_batch(matrix, out_dir=out)
             _emit(result)
             exit_code = result["exit_code"]
         elif args.command == "batch-export":
             data = json.loads(Path(args.result).read_text(encoding="utf-8"))
             task = export_task(data, args.entry, out_path=args.out)
             _emit({"task": str(Path(args.out)), "task_id": task["task_id"]})
         elif args.command == "engine":
             _emit({"engine": runtime.resolve_engine()})
     except (OSError, ValueError, RuntimeError, KeyError) as exc:
-        print(f"bugfix-loop: error: {exc}", file=sys.stderr)
+        print(f"bugfix-loop: error: {opencode_model_hint(str(exc))}", file=sys.stderr)
         return 1
     except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
-        print(f"bugfix-loop: error: {exc}", file=sys.stderr)
+        print(f"bugfix-loop: error: {opencode_model_hint(str(exc))}", file=sys.stderr)
         return 1
     return exit_code
diff --git a/src/bugfix_loop/llm.py b/src/bugfix_loop/llm.py
index 9d46f53..2b1e817 100644
--- a/src/bugfix_loop/llm.py
+++ b/src/bugfix_loop/llm.py
@@ -121,136 +121,178 @@ class OpenAICompatLLM(_OpenAICompatLLM):
         return request
 
 
 class AnthropicLLM(_AnthropicLLM):
     """Anthropic provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``."""
 
     def __init__(self, *args, max_retries: int | None = None, **kwargs) -> None:
         if max_retries is None:
             max_retries = llm_max_retries(ENV_PREFIX)
         super().__init__(*args, max_retries=max_retries, **kwargs)
 
 
 def llm_timeout() -> float:
     """Single-request timeout from ``BUGFIX_LLM_TIMEOUT`` (seconds)."""
     return _framework_llm_timeout(ENV_PREFIX)
 
 
 # --------------------------------------------------------------------------- #
 # OpenCode server (subscription) plumbing
 # --------------------------------------------------------------------------- #
 
 def _service_registration() -> dict:
     """``{hostname, password}`` from OpenCode's service registration file."""
     candidates: list[Path] = []
     config_dir = os.environ.get("OPENCODE_CONFIG_DIR", "").strip()
     if config_dir:
         candidates.append(Path(config_dir) / "service.json")
     xdg = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
     candidates.append(Path(xdg) / "opencode" / "service.json")
     for path in candidates:
         if path.is_file():
             try:
                 data = json.loads(path.read_text(encoding="utf-8"))
             except (OSError, json.JSONDecodeError):
                 return {}
             return data if isinstance(data, dict) else {}
     return {}
 
 
 def _service_url() -> str:
     """Server URL printed by ``opencode service status`` (empty on failure)."""
     executable = shutil.which("opencode") or "opencode"
     try:
         proc = subprocess.run(
             [executable, "service", "status"],
             capture_output=True,
             text=True,
             timeout=30,
             encoding="utf-8",
             errors="replace",
         )
     except (OSError, subprocess.TimeoutExpired):
         return ""
     match = re.search(r"https?://\S+", proc.stdout or "")
     return match.group(0).strip() if match else ""
 
 
 def _service_auth(registration: dict | None = None) -> str:
     """Authorization header for the local server (``Basic opencode:<pw>``)."""
     explicit = (os.environ.get("LOOP_OPENCODE_AUTH") or "").strip()
     if explicit:
         return explicit
     data = _service_registration() if registration is None else registration
     password = str(data.get("password") or "")
     if not password:
         return ""
     token = base64.b64encode(f"opencode:{password}".encode("utf-8")).decode("ascii")
     return f"Basic {token}"
 
 
+#: Aliases for the subscription free model (the model id expected by the
+#: local OpenCode server is ``provider/model``).
+MODEL_ALIASES = {
+    "subq": "opencode-go/subq-savant-1.4-free",
+    "subq-savant": "opencode-go/subq-savant-1.4-free",
+    "subq-savant-1.4-free": "opencode-go/subq-savant-1.4-free",
+}
+
+#: Explicit values that mean "do not send a model field; use the server default".
+DEFAULT_MODEL_MARKERS = frozenset({"default", "auto", "server-default"})
+
+
 def _opencode_model() -> str:
-    """``provider/model`` from the bugfix env or OpenCode's own config."""
+    """``provider/model`` from the bugfix env or OpenCode's own config.
+
+    An alias (e.g. ``subq``) is expanded; ``default`` / ``auto`` leaves the
+    model out of the request so the local server chooses its own configured
+    model (#31 item 5). An empty override keeps the historical config fallback.
+    """
     override = (os.environ.get(f"{ENV_PREFIX}_MODEL") or "").strip()
+    if override.lower() in DEFAULT_MODEL_MARKERS:
+        return ""
+    if override in MODEL_ALIASES:
+        return MODEL_ALIASES[override]
     if override:
+        if override.count("/") != 1 or any(not part.strip() for part in override.split("/")):
+            raise ValueError(
+                f"BUGFIX_LLM_MODEL must be 'provider/model', an alias "
+                f"({', '.join(sorted(MODEL_ALIASES))}), or 'default': got {override!r}"
+            )
         return override
     try:
         from .opencode_config import find_config, load_json_file
 
         return str(load_json_file(find_config()).get("model") or "")
     except ValueError:
         return ""
 
 
+def opencode_model_hint(message: str) -> str:
+    """Append actionable guidance to an opencode-server model error (#31 item 5)."""
+    text = str(message or "")
+    if "ModelNotFoundError" not in text and "404" not in text:
+        return text
+    if "opencode-server" not in text and "opencode" not in text.lower():
+        return text
+    return (
+        text
+        + "\nHint: the running opencode server's model catalog may be stale. "
+        "Retry, run `opencode service restart` and confirm the id with "
+        "`opencode api get /api/model`, or set BUGFIX_LLM_MODEL=default "
+        "so the server chooses its own configured model."
+    )
+
+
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
diff --git a/src/bugfix_loop/nodes.py b/src/bugfix_loop/nodes.py
index deccb48..57be84c 100644
--- a/src/bugfix_loop/nodes.py
+++ b/src/bugfix_loop/nodes.py
@@ -244,157 +244,218 @@ def locate(state: BugFixState) -> dict:
         if _is_source_path(h["file"])
     ][:30] or [f"{h['file']}:{h['line']}: {h['text']}" for h in hits[:30]]
     # Evidence is kept in state (not only in this prompt) so the fix node can
     # read real source instead of inventing paths and hunk context (#29).
     evidence: list[dict] = []
     files = list(dict.fromkeys(h["file"] for h in hits))
     # Source files first: a thread's old patch or task JSON is not context, it
     # is the previous round's guess (rev25 root cause). Fall back to any file
     # only when the repo has no source hit at all.
     source_files = [rel for rel in files if _is_source_path(rel)]
     for raw_rel in source_files or files:
         if len(evidence) >= MAX_EVIDENCE_FILES:
             break
         rel = Path(raw_rel).as_posix()  # one separator style for the LLM
         try:
             path = safe_repo_path(repo, rel)
         except ValueError:
             continue
         hits_for_file = [h["line"] for h in hits if Path(h["file"]).as_posix() == rel]
         evidence.append(
             {
                 "file": rel,
                 "lines": hits_for_file[:5],
                 "snippet": _window_around(
                     read_text(path, 256_000),
                     hits_for_file[0] if hits_for_file else 1,
                     SNIPPET_CHARS,
                 ),
             }
         )
     blocks: list[str] = []
     used = 0
     for item in evidence:
         block = (
             f"--- {item['file']} (hits: {item['lines']}) ---\n{item['snippet']}"
         )
         remaining = MAX_EVIDENCE_CHARS - used
         if remaining <= 0:
             break
         block = block[:remaining]
         blocks.append(block)
         used += len(block)
     system = (
         "[locate] You localise bugs in a repository. "
         "Reply with JSON: {\"hypothesis\": str, \"suspects\": [relative file paths], \"evidence\": [str]}"
     )
     user = (
         f"Bug: {state.get('bug')}\nLogs: {state.get('logs', '')[:2000]}\n"
         f"Grep hits:\n" + "\n".join(evidence_lines[:30]) +
         "\n\nFile snippets:\n" + "\n\n".join(blocks)
     )
     artifacts_dir = state.get("artifacts_dir") or ""
     debug_text = debug_context(artifacts_dir) if artifacts_dir else ""
     if debug_text:
         user += f"\n\nDebug probe dumps:\n{debug_text}"
     data = _parse_json(llm.complete(system, user, json_mode=True))
     suspects = [s for s in data.get("suspects", []) if isinstance(s, str)]
     return {
         "hypothesis": data.get("hypothesis", ""),
         "suspects": suspects or state.get("suspects", []),
         "locate_evidence": evidence,
         "log": [
             f"locate: {len(hits)} grep hits"
             + (", debug dumps attached" if debug_text else "")
             + f", evidence={len(evidence)} file(s)"
             + f", suspects={suspects[:3]}"
         ],
     }
 
 
+def _extract_experiment(text: str) -> dict | None:
+    """Parse an optional structured A/B/C discriminating experiment from repro."""
+    candidate = str(text or "").strip()
+    if candidate.startswith("```"):
+        end = candidate.rfind("```")
+        if end > 3:
+            candidate = candidate[3:end].strip()
+            if candidate.lower().startswith("json"):
+                candidate = candidate[4:].strip()
+    try:
+        data = json.loads(candidate)
+    except json.JSONDecodeError:
+        return None
+    if not isinstance(data, dict):
+        return None
+    experiment = data.get("experiment")
+    if not isinstance(experiment, dict):
+        return None
+    commands = {
+        key: experiment.get(key)
+        for key in ("baseline_cmd", "treatment_cmd", "control_cmd")
+        if isinstance(experiment.get(key), str) and experiment[key].strip()
+    }
+    if not commands:
+        return None
+    return {
+        "commands": commands,
+        "expected": str(experiment.get("expected") or ""),
+        "matrix": {
+            "batch_id": "repro-discrimination",
+            "repo": ".",
+            "entries": [
+                {"id": key.replace("_cmd", ""), "cmd": cmd, "skip_if": False}
+                for key, cmd in commands.items()
+            ],
+        },
+    }
+
+
 def repro(state: BugFixState) -> dict:
     llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
     system = (
         "[repro] You write minimal reproductions for bugs. "
-        "Reply with a short fenced code block or steps that reproduce the defect."
+        "Reply with a short fenced code block or steps that reproduce the defect. "
+        "If the root cause may be test/automation rather than product code, "
+        "also include a JSON object with an 'experiment' key giving "
+        "baseline_cmd / treatment_cmd / control_cmd and expected outcomes "
+        "so the conclusion can be verified by an executable A/B/C comparison."
     )
     user = (
         f"Bug: {state.get('bug')}\nHypothesis: {state.get('hypothesis', '')}\n"
         f"Suspects: {state.get('suspects', [])}"
     )
     text = llm.complete(system, user)
     artifact = _write_artifact(state, f"repro-{state.get('attempts', 0)}.md", text)
-    return {
+    experiment = _extract_experiment(text)
+    matrix_path = None
+    if experiment is not None:
+        matrix_path = _write_artifact(
+            state,
+            f"discrimination-matrix-{state.get('attempts', 0)}.json",
+            json.dumps(experiment["matrix"], ensure_ascii=False, indent=2) + "\n",
+        )
+    out = {
         "repro": text,
         "artifacts": [artifact] if artifact else [],
-        "log": ["repro: reproduction drafted"],
+        "log": [
+            "repro: reproduction drafted"
+            + (" + discriminating experiment" if experiment else "")
+        ],
     }
+    if experiment is not None:
+        out["repro_experiment"] = {
+            "commands": experiment["commands"],
+            "expected": experiment["expected"],
+            "matrix_path": matrix_path,
+        }
+    return out
 
 
 def fix(state: BugFixState) -> dict:
     llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
     system = (
         "[fix] You are a senior game-client engineer. Produce a minimal patch. "
         "Only modify files that exist in the repository; never invent paths. "
         "Reply with one fenced ```diff block (unified diff) and nothing else."
     )
     evidence_blocks: list[str] = []
     used = 0
     for item in state.get("locate_evidence") or []:
         remaining = MAX_EVIDENCE_CHARS - used
         if remaining <= 0:
             break
         block = (
             f"--- {item.get('file')} ---\n{item.get('snippet', '')}"
         )[:remaining]
         evidence_blocks.append(block)
         used += len(block)
     evidence_text = "\n\n".join(evidence_blocks) or "(none)"
     user = (
         f"Bug: {state.get('bug')}\nHypothesis: {state.get('hypothesis', '')}\n"
         f"Repro:\n{state.get('repro', '')[:3000]}\n"
         f"Suspects: {state.get('suspects', [])}\n"
         f"Source evidence (real files):\n{evidence_text}\n"
         f"Previous verification failure:\n{state.get('verify_output', '')[-3000:]}"
     )
     text = llm.complete(system, user)
     # Unified diffs need a terminating newline (Apple patch rejects the last
     # context line otherwise); _parse_fence guarantees exactly one.
     patch = _parse_fence(text, "diff") or text
     note = ""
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
 
@@ -699,88 +760,97 @@ def review(state: BugFixState) -> dict:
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
     "ok": "妤犲矁鐦夐柅姘崇箖",
     "test_failed": "鐞涖儰绔甸崥搴㈢ゴ鐠囨洑绮涙径杈Е",
     "patch_failed": "鐞涖儰绔垫稉宥呭讲鎼存梻鏁?,
     "cannot_prove": "閺冪姵纭剁拠浣规娣囶喖顦查敍鍫熺ゴ鐠囨洑绗夐崠鍝勫瀻缂傛椽娅￠幋鏍繁鐏?test_cmd閿?,
     "test_tampered": "鐞涖儰绔垫穱顔芥暭娴滃棝鐛欑拠浣告嚒娴犮倗娈戦惄顔界垼閺傚洣娆㈤敍鍫ｅ殰閹存垿鐛欑拠渚婄礉閹锋帞绮烽敍?,
     "environment": "妤犲矁鐦夐悳顖氼暔瀵倸鐖堕敍鍫ユ姜娴溠冩惂缂傛椽娅￠敍?,
 }
 
 
 def escalate(state: BugFixState) -> dict:
     kind = state.get("verify_kind") or ""
     label = _VERIFY_KIND_LABELS.get(kind, "閺堫亞鐓￠敍鍫熸＋缁捐法鈻奸弮鐘插瀻缁紮绱?)
     allow_write = state.get("allow_write") is True
     failure_kind = "verify-failed" if allow_write else "write-denied"
+    experiment = state.get("repro_experiment") or {}
+    experiment_line = ""
+    if experiment.get("matrix_path"):
+        experiment_line = (
+            f"\n- discriminating experiment: "
+            f"`bugfix-loop batch --matrix {experiment['matrix_path']}`\n"
+            f"- expected: {experiment.get('expected', '')}\n"
+        )
     report = (
         f"# Bugfix escalated: {state.get('task_id', '?')}\n"
         f"- llm provider: {state.get('llm_provider') or 'unknown'}\n"
         f"- allow_write: {str(allow_write).lower()} (failure: {failure_kind})\n"
         f"- attempts: {state.get('attempts', 0)}/{state.get('max_attempts', DEFAULT_MAX_ATTEMPTS)}\n"
         f"- verify kind: {label}" + (f" ({kind})" if kind else "") + "\n"
         f"- last verify output:\n```\n{state.get('verify_output', '')[-4000:]}\n```\n"
         f"- review notes: {state.get('review_notes', '')}\n"
+        f"{experiment_line}"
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
diff --git a/src/bugfix_loop/state.py b/src/bugfix_loop/state.py
index 9361070..9213ff3 100644
--- a/src/bugfix_loop/state.py
+++ b/src/bugfix_loop/state.py
@@ -55,105 +55,106 @@ def merge_shared(current: dict | None, update: dict | None) -> dict:
                 "seq": kept[0]["seq"],
                 "node": "baseline",
                 "patch": {**folded, **kept[0]["patch"]},
             },
             *kept[1:],
         ]
     return {
         "version": version,
         "values": {**values, **patch},
         "history": history,
     }
 
 
 def replay_shared(shared: dict | None, version: int | None = None) -> dict:
     """Rebuild the blackboard at ``version`` from its history (#30 P2).
 
     Raises ``ValueError`` when the requested version was dropped by the
     history bound (see :data:`MAX_SHARED_HISTORY`).
     """
     history = (shared or {}).get("history") or []
     if version == 0:
         return {}  # the empty board is always replayable
     if version is not None and history and version < int(history[0].get("seq", 0)):
         raise ValueError(
             f"version {version} is no longer replayable "
             f"(earliest {history[0].get('seq')})"
         )
     values: dict = {}
     for entry in history:
         if version is not None and int(entry.get("seq", 0)) > version:
             break
         values.update(entry.get("patch") or {})
     return values
 
 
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
     mode: str                      # "fix" | "finalize" | "rework"閿涘牆鍙嗛崣锝嗗付閸掕绱?
     phase: str                     # 瑜版挸澧犻懞鍌滃仯閸氬稄绱欏鍡樼仸瀵洘鎼哥拋鎷屽閿?     attempts: int
     thread_id: str                 # persisted thread identifier (resume / inspect)
     session_id: str                # OpenCode session that launched this run (plugin attribution)
     project_dir: str               # absolute repo path (attribution fallback for repo=".")
     artifacts_dir: str             # thread artifact directory (repro / patch / report)
 
     # --- analysis ---
     category: str                  # engine-crash | logic | asset | perf | build
     severity: str                  # low | medium | high
     suspects: list[str]            # candidate files
     locate_evidence: list[dict]    # {file, lines, snippet} read by locate, used by fix
     hypothesis: str
     repro: str                     # reproduction snippet / steps
+    repro_experiment: dict         # optional executable A/B/C discrimination matrix
 
     # --- fix ---
     patch: str                     # unified diff or full-file replacement
     patch_files: list[str]         # files touched by the patch
 
     # --- verification ---
     verify_ok: bool
     verify_output: str
 
     # --- review / gate ---
     review_verdict: str            # pass | warn | fail
     review_notes: str
     reject_reason: str
     approved: bool
 
     # --- patch application (apply subcommand, after human approval) ---
     applied: bool                  # patch written into the repo
     applied_files: list[str]       # repo-relative paths written by apply
     apply_output: str              # combined git/patch output of the last apply/revert
     backup_dir: str                # <thread_dir>/backup/<apply_id> (manifest + file copies)
 
     # --- output ---
     status: str                    # running | awaiting_approval | done | failed
     report: str
     artifacts: Annotated[list[str], operator.add]   # append-only across nodes
     artifact_manifest: Annotated[list[dict], operator.add]  # archived artifacts (path/kind/size/source)
     log: Annotated[list[str], operator.add]
     shared: Annotated[dict, merge_shared]  # 閸忓彉闊╂鎴炴緲 {version, values, history}閿?30 P2閿?     # --- investigate: LLM-driven tool loop (#30 P3) ---
     investigate_max_steps: int      # tool decisions per investigate stage
     investigate_max_seconds: float  # wall-clock budget of the tool loop
     investigate_summary: str        # the loop's final answer
     tool_history: Annotated[list[dict], operator.add]  # append-only observations
     messages: list[dict]            # initial conversation for the tool loop (read-only)
     events: list[str]              # 閼哄倻鍋ｉ幍褑顢戞潪銊ㄦ姉閿涘牊顢嬮弸璺虹穿閹垮海娣幎銈忕礉閻滎垰鑸伴幋顏呮焽閿?
 succeeded in 248ms:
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
        parsed = nodes._extract_experiment(
            '```json\n{"experiment": {"baseline_cmd": "echo A", '
            '"treatment_cmd": "echo B", "expected": "A fails, B passes"}}\n```'
        )
        self.assertEqual(parsed["commands"]["baseline_cmd"], "echo A")
        self.assertEqual(parsed["expected"], "A fails, B passes")
        self.assertEqual(len(parsed["matrix"]["entries"]), 2)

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

codex
閻╊喖澧犻惇瀣煂濡€崇€烽柅澶嬪閺€鐟板З濞屸剝婀佺喊鏉垮煂 verify 鐠侯垳鏁遍敍娑欏灉閸︺劍鐗崇€?experiment 閻ㄥ嫭褰侀崣鏍珶閻ｅ被鈧胶鐓╅梼?schema 閸滃苯鐤勯梽鍛版儰閻╂鐭惧鍕剁礉鏉╂瑥鍤戞径鍕枀鐎规氨顑?6 妞ょ鍏樻稉宥堝厴鐞氼偄顦婚柈銊╁櫢閺€淇扁偓?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/nodes.py | Select-Object -Skip 400 -First 250' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "BUGFIX_LLM_MODEL|_opencode_model|opencode_model_hint|repro_experiment|discrimination-matrix|ModelNotFoundError" tests src/bugfix_loop' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/nodes.py | Select-Object -Skip 300 -First 110' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n \"def _write_artifact|def verify|route_verify|verify_ok|repro\\(\" src/bugfix_loop" in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/batch.py | Select-Object -First 150' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 268ms:
tests\test_issue31_followup.py:30:                os.environ, {"BUGFIX_LLM_MODEL": raw}
tests\test_issue31_followup.py:32:                self.assertEqual(llm_mod._opencode_model(), expected)
tests\test_issue31_followup.py:37:                os.environ, {"BUGFIX_LLM_MODEL": bad}
tests\test_issue31_followup.py:40:                    llm_mod._opencode_model()
tests\test_issue31_followup.py:43:    def test_hint_only_for_opencode_model_errors(self):
tests\test_issue31_followup.py:44:        err = 'opencode-server: HTTP 404: {"_tag":"ModelNotFoundError"}'
tests\test_issue31_followup.py:45:        self.assertIn("opencode service restart", llm_mod.opencode_model_hint(err))
tests\test_issue31_followup.py:46:        self.assertIn("BUGFIX_LLM_MODEL=default", llm_mod.opencode_model_hint(err))
tests\test_issue31_followup.py:47:        self.assertEqual(llm_mod.opencode_model_hint("some unrelated error"), "some unrelated error")
tests\test_issue31_followup.py:94:        experiment = result["repro_experiment"]
tests\test_issue31_followup.py:110:                "repro_experiment": experiment,
src/bugfix_loop\llm.py:203:def _opencode_model() -> str:
src/bugfix_loop\llm.py:218:                f"BUGFIX_LLM_MODEL must be 'provider/model', an alias "
src/bugfix_loop\llm.py:230:def opencode_model_hint(message: str) -> str:
src/bugfix_loop\llm.py:233:    if "ModelNotFoundError" not in text and "404" not in text:
src/bugfix_loop\llm.py:241:        "`opencode api get /api/model`, or set BUGFIX_LLM_MODEL=default "
src/bugfix_loop\llm.py:277:            model=_opencode_model() or None,
src/bugfix_loop\nodes.py:374:            f"discrimination-matrix-{state.get('attempts', 0)}.json",
src/bugfix_loop\nodes.py:386:        out["repro_experiment"] = {
src/bugfix_loop\nodes.py:830:    experiment = state.get("repro_experiment") or {}
src/bugfix_loop\state.py:125:    repro_experiment: dict         # optional executable A/B/C discrimination matrix
src/bugfix_loop\cli.py:17:from .llm import opencode_model_hint
src/bugfix_loop\cli.py:157:        print(f"bugfix-loop: error: {opencode_model_hint(str(exc))}", file=sys.stderr)
src/bugfix_loop\cli.py:160:        print(f"bugfix-loop: error: {opencode_model_hint(str(exc))}", file=sys.stderr)
tests\test_opencode_config.py:75:                "BUGFIX_LLM_MODEL": "m1",
tests\test_opencode_config.py:198:        self.assertEqual(self.mapping()["BUGFIX_LLM_MODEL"], "m2")
tests\test_opencode_config.py:220:        self.assertEqual(values["BUGFIX_LLM_MODEL"], "m1")
tests\test_opencode_config.py:229:        values = self.mapping(env={"ALPHA_KEY": SENTINEL, "BUGFIX_LLM_MODEL": "from-env"})
tests\test_opencode_config.py:230:        self.assertEqual(values["BUGFIX_LLM_MODEL"], "from-env")

 succeeded in 318ms:
    evidence_blocks: list[str] = []
    used = 0
    for item in state.get("locate_evidence") or []:
        remaining = MAX_EVIDENCE_CHARS - used
        if remaining <= 0:
            break
        block = (
            f"--- {item.get('file')} ---\n{item.get('snippet', '')}"
        )[:remaining]
        evidence_blocks.append(block)
        used += len(block)
    evidence_text = "\n\n".join(evidence_blocks) or "(none)"
    user = (
        f"Bug: {state.get('bug')}\nHypothesis: {state.get('hypothesis', '')}\n"
        f"Repro:\n{state.get('repro', '')[:3000]}\n"
        f"Suspects: {state.get('suspects', [])}\n"
        f"Source evidence (real files):\n{evidence_text}\n"
        f"Previous verification failure:\n{state.get('verify_output', '')[-3000:]}"
    )
    text = llm.complete(system, user)
    # Unified diffs need a terminating newline (Apple patch rejects the last
    # context line otherwise); _parse_fence guarantees exactly one.
    patch = _parse_fence(text, "diff") or text
    note = ""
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


 succeeded in 255ms:
src/bugfix_loop\nodes.py:101:def _write_artifact(state: BugFixState, name: str, content: str) -> str | None:
src/bugfix_loop\nodes.py:353:def repro(state: BugFixState) -> dict:
src/bugfix_loop\nodes.py:441:def verify(state: BugFixState) -> dict:
src/bugfix_loop\nodes.py:490:            "verify_ok": False,
src/bugfix_loop\nodes.py:501:            "verify_ok": False,
src/bugfix_loop\nodes.py:519:            "verify_ok": False,
src/bugfix_loop\nodes.py:535:            "verify_ok": False,
src/bugfix_loop\nodes.py:548:            "verify_ok": False,
src/bugfix_loop\nodes.py:611:                    "verify_ok": False,
src/bugfix_loop\nodes.py:626:                    "verify_ok": False,
src/bugfix_loop\nodes.py:640:                    "verify_ok": False,
src/bugfix_loop\nodes.py:657:                    "verify_ok": False,
src/bugfix_loop\nodes.py:676:                        "verify_ok": False,
src/bugfix_loop\nodes.py:713:                "verify_ok": ok,
src/bugfix_loop\nodes.py:724:            "verify_ok": False,
src/bugfix_loop\nodes.py:733:            "verify_ok": False,
src/bugfix_loop\nodes.py:742:def route_verify(state: BugFixState) -> str:
src/bugfix_loop\nodes.py:743:    if state.get("verify_ok"):
src/bugfix_loop\nodes.py:798:            f"- verify: {'ok' if state.get('verify_ok') else 'failed'}",
src/bugfix_loop\state.py:132:    verify_ok: bool
src/bugfix_loop\graph.py:47:        nodes.route_verify,
src/bugfix_loop\runner.py:74:    "verify_ok",
src/bugfix_loop\runner.py:718:            state["verify_ok"] = False

 succeeded in 296ms:
    return {
        "hypothesis": data.get("hypothesis", ""),
        "suspects": suspects or state.get("suspects", []),
        "locate_evidence": evidence,
        "log": [
            f"locate: {len(hits)} grep hits"
            + (", debug dumps attached" if debug_text else "")
            + f", evidence={len(evidence)} file(s)"
            + f", suspects={suspects[:3]}"
        ],
    }


def _extract_experiment(text: str) -> dict | None:
    """Parse an optional structured A/B/C discriminating experiment from repro."""
    candidate = str(text or "").strip()
    if candidate.startswith("```"):
        end = candidate.rfind("```")
        if end > 3:
            candidate = candidate[3:end].strip()
            if candidate.lower().startswith("json"):
                candidate = candidate[4:].strip()
    try:
        data = json.loads(candidate)
    except json.JSONDecodeError:
        return None
    if not isinstance(data, dict):
        return None
    experiment = data.get("experiment")
    if not isinstance(experiment, dict):
        return None
    commands = {
        key: experiment.get(key)
        for key in ("baseline_cmd", "treatment_cmd", "control_cmd")
        if isinstance(experiment.get(key), str) and experiment[key].strip()
    }
    if not commands:
        return None
    return {
        "commands": commands,
        "expected": str(experiment.get("expected") or ""),
        "matrix": {
            "batch_id": "repro-discrimination",
            "repo": ".",
            "entries": [
                {"id": key.replace("_cmd", ""), "cmd": cmd, "skip_if": False}
                for key, cmd in commands.items()
            ],
        },
    }


def repro(state: BugFixState) -> dict:
    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
    system = (
        "[repro] You write minimal reproductions for bugs. "
        "Reply with a short fenced code block or steps that reproduce the defect. "
        "If the root cause may be test/automation rather than product code, "
        "also include a JSON object with an 'experiment' key giving "
        "baseline_cmd / treatment_cmd / control_cmd and expected outcomes "
        "so the conclusion can be verified by an executable A/B/C comparison."
    )
    user = (
        f"Bug: {state.get('bug')}\nHypothesis: {state.get('hypothesis', '')}\n"
        f"Suspects: {state.get('suspects', [])}"
    )
    text = llm.complete(system, user)
    artifact = _write_artifact(state, f"repro-{state.get('attempts', 0)}.md", text)
    experiment = _extract_experiment(text)
    matrix_path = None
    if experiment is not None:
        matrix_path = _write_artifact(
            state,
            f"discrimination-matrix-{state.get('attempts', 0)}.json",
            json.dumps(experiment["matrix"], ensure_ascii=False, indent=2) + "\n",
        )
    out = {
        "repro": text,
        "artifacts": [artifact] if artifact else [],
        "log": [
            "repro: reproduction drafted"
            + (" + discriminating experiment" if experiment else "")
        ],
    }
    if experiment is not None:
        out["repro_experiment"] = {
            "commands": experiment["commands"],
            "expected": experiment["expected"],
            "matrix_path": matrix_path,
        }
    return out


def fix(state: BugFixState) -> dict:
    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
    system = (
        "[fix] You are a senior game-client engineer. Produce a minimal patch. "
        "Only modify files that exist in the repository; never invent paths. "
        "Reply with one fenced ```diff block (unified diff) and nothing else."
    )
    evidence_blocks: list[str] = []
    used = 0
    for item in state.get("locate_evidence") or []:
        remaining = MAX_EVIDENCE_CHARS - used
        if remaining <= 0:
            break
        block = (
            f"--- {item.get('file')} ---\n{item.get('snippet', '')}"
        )[:remaining]
        evidence_blocks.append(block)

 succeeded in 308ms:
"""Read-only batch regression mode (#32).

``batch --matrix`` executes a list of CLI commands / probes and writes a
PASS/FAIL/SKIP matrix plus per-entry evidence.  It never generates patches and
never modifies the target repository.  A FAIL entry can be exported as a
``task.json`` for ``bugfix-loop run``.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from .adapters import get_test_adapter
from .tools import DEFAULT_TIMEOUT, archive_artifact, repo_sandbox

_SAFE_ID = re.compile(r"^[A-Za-z0-9._-]+$")

#: Adapters that must drive the live project (e.g. an open Unity editor).
#: All other adapters run inside a throw-away copy so batch is truly read-only.
LIVE_ADAPTERS = frozenset({"uloop-probe"})


@dataclass(frozen=True)
class BatchEntry:
    id: str
    cmd: str
    adapter: str = "shell"
    cwd: str = ""
    timeout: int | None = None
    bug: str = ""
    logs: str = ""
    skip_if: bool = False

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "cmd": self.cmd,
            "adapter": self.adapter,
            "cwd": self.cwd,
            "timeout": self.timeout,
            "bug": self.bug,
            "logs": self.logs,
            "skip_if": self.skip_if,
        }


@dataclass(frozen=True)
class BatchMatrix:
    batch_id: str
    repo: str
    entries: tuple[BatchEntry, ...]

    @classmethod
    def from_dict(cls, data: object) -> "BatchMatrix":
        if not isinstance(data, dict):
            raise ValueError("batch matrix must be a JSON object")
        batch_id = data.get("batch_id")
        repo = data.get("repo") or "."
        raw_entries = data.get("entries")
        if (
            not isinstance(batch_id, str)
            or ".." in batch_id
            or not _SAFE_ID.fullmatch(batch_id)
        ):
            raise ValueError(f"invalid batch_id: {batch_id!r}")
        if not isinstance(repo, str) or not repo.strip():
            raise ValueError("repo must be a non-empty string")
        if not isinstance(raw_entries, list) or not raw_entries:
            raise ValueError("entries must be a non-empty list")
        entries: list[BatchEntry] = []
        seen: set[str] = set()
        for item in raw_entries:
            if not isinstance(item, dict):
                raise ValueError("each entry must be an object")
            entry_id = item.get("id")
            cmd = item.get("cmd")
            if not isinstance(entry_id, str) or not _SAFE_ID.fullmatch(entry_id):
                raise ValueError(f"invalid entry id: {entry_id!r}")
            if entry_id in seen:
                raise ValueError(f"duplicate entry id: {entry_id!r}")
            seen.add(entry_id)
            if not isinstance(cmd, str) or not cmd.strip():
                raise ValueError(f"entry {entry_id!r}: cmd must be a non-empty string")
            adapter = item.get("adapter", "shell")
            if not isinstance(adapter, str) or not adapter.strip():
                raise ValueError(f"entry {entry_id!r}: adapter must be a string")
            timeout = item.get("timeout")
            if timeout is not None and (
                isinstance(timeout, bool) or not isinstance(timeout, int) or timeout < 1
            ):
                raise ValueError(f"entry {entry_id!r}: timeout must be an int >= 1")
            cwd = item.get("cwd", "")
            for field_name in ("cwd", "bug", "logs"):
                if item.get(field_name) is not None and not isinstance(item[field_name], str):
                    raise ValueError(f"entry {entry_id!r}: {field_name} must be a string")
            skip_if = item.get("skip_if", False)
            if not isinstance(skip_if, bool):
                raise ValueError(f"entry {entry_id!r}: skip_if must be a bool")
            entries.append(
                BatchEntry(
                    id=entry_id,
                    cmd=cmd,
                    adapter=adapter.strip(),
                    cwd=cwd or "",
                    timeout=timeout,
                    bug=item.get("bug") or "",
                    logs=item.get("logs") or "",
                    skip_if=skip_if,
                )
            )
        return cls(batch_id=batch_id.strip(), repo=repo.strip(), entries=tuple(entries))

    @classmethod
    def from_file(cls, path: str | Path) -> "BatchMatrix":
        return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))


def _markdown_summary(result: dict) -> str:
    lines = [
        f"# Batch report: {result['batch_id']}",
        "",
        f"- repo: {result['repo']}",
        f"- PASS: {result['counts']['PASS']}  FAIL: {result['counts']['FAIL']}  "
        f"SKIP: {result['counts']['SKIP']}",
        "",
        "| id | status | adapter | evidence |",
        "|----|--------|---------|----------|",
    ]
    for item in result["results"]:
        lines.append(
            f"| {item['id']} | {item['status']} | {item['adapter']} | "
            f"{item.get('artifact') or '-'} |"
        )
    return "\n".join(lines) + "\n"


def run_batch(
    matrix: BatchMatrix,
    *,
    out_dir: str | Path,
    adapter_factory: Callable[[str], Callable] = get_test_adapter,
) -> dict:
    """Run every entry read-only and write JSON + Markdown evidence.

    Non-live adapters execute inside a throw-away copy of ``repo``; a matrix
    command can therefore never modify the target repository. Live adapters

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/nodes.py | Select-Object -Skip 80 -First 45' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/tools.py | Select-Object -Skip 500 -First 120' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content tests/test_opencode_config.py | Select-Object -Skip 190 -First 70' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/graph.py | Select-Object -First 90' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/llm.py | Select-Object -First 310' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 269ms:
 succeeded in 292ms:
        data = json.loads(text)
        return data if isinstance(data, dict) else {}
    except json.JSONDecodeError:
        return {}


def _parse_fence(text: str, lang: str) -> str:
    """Extract a fenced block, keeping exactly one trailing newline.

    Unified diffs must end with a newline: ``patch`` (notably Apple patch 2.0)
    rejects a hunk whose last context line has no terminator.  ``.strip()` used
    to drop it, which only surfaced when the mock patch was applied for real.
    """
    match = re.search(rf"```(?:{lang})?\s*\n(.*?)```", text, re.S)
    if not match:
        return ""
    body = match.group(1).strip()
    return f"{body}\n" if body else ""


def _write_artifact(state: BugFixState, name: str, content: str) -> str | None:
    out_dir = state.get("artifacts_dir")
    if not out_dir:
        return None
    path = Path(out_dir) / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return str(path)


# --------------------------------------------------------------------------- #
# nodes
# --------------------------------------------------------------------------- #

def entry(state: BugFixState) -> dict:
    mode = state.get("mode") or "fix"
    return {"mode": mode, "log": [f"entry: mode={mode}"]}


def route_entry(state: BugFixState) -> str:
    return state.get("mode") or "fix"


def intake(state: BugFixState) -> dict:
    problems = []

 succeeded in 283ms:
                    "alpha": {
                        "options": {"baseURL": "https://alpha.example/v1"},
                        "models": {"m2": {}},
                    }
                },
            }
        )
        self.assertEqual(self.mapping()["BUGFIX_LLM_MODEL"], "m2")

    def test_find_config_honours_opencode_config_dir(self):
        env = {"OPENCODE_CONFIG_DIR": str(self.config_dir)}
        self.assertEqual(opencode_config.find_config(env), self.config_path)

    def test_jsonc_comments_and_trailing_commas(self):
        self.config_path.write_text(
            "// leading comment\n"
            "{\n"
            '  "model": "alpha/m1", // inline comment\n'
            "  /* block\n"
            "     comment */\n"
            '  "provider": {"alpha": {"options": {"baseURL": "https://a/v1"}}},\n'
            "}\n",
            encoding="utf-8",
        )
        values = opencode_config.opencode_llm_env(
            {"ALPHA_KEY": SENTINEL},
            config_path=self.config_path,
            auth_path=self.auth_path,
        )
        self.assertEqual(values["BUGFIX_LLM_MODEL"], "m1")

    def test_model_env_fallback(self):
        self.write_config(
            {
                "model": "alpha/",
                "provider": {"alpha": {"options": {"baseURL": "https://a/v1"}}},
            }
        )
        values = self.mapping(env={"ALPHA_KEY": SENTINEL, "BUGFIX_LLM_MODEL": "from-env"})
        self.assertEqual(values["BUGFIX_LLM_MODEL"], "from-env")

    def test_unreadable_config_reports_only_the_file_name(self):
        target = self.root / "broken" / "opencode.json"
        target.mkdir(parents=True)  # a directory: read_text raises OSError
        with self.assertRaises(ValueError) as raised:
            opencode_config.load_json_file(target)
        message = str(raised.exception)
        self.assertIn("opencode.json", message)
        self.assertNotIn(str(self.root), message)

    def test_malformed_config_types_are_rejected(self):
        cases = {
            "provider list": {"model": "alpha/m1", "provider": []},
            "options string": {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": "nope"}},
            },
            "models list": {
                "model": "alpha/m1",
                "provider": {"alpha": {"models": []}},
            },
        }
        for label, data in cases.items():
            with self.subTest(label):
                self.write_config(data)
                with self.assertRaises(ValueError):
                    self.mapping()

    def test_get_llm_uses_the_local_opencode_server(self):
        self.write_config({"model": "alpha/m1"})

 succeeded in 275ms:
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

 succeeded in 315ms:
"""LLM adapter layer (compatibility shim over ``loop_graph_core.llm``).

Three providers, selected by ``BUGFIX_LLM_PROVIDER`` (default: mock when no
API key is configured, otherwise openai-compatible):

  - ``openai-compatible``: any OpenAI-style ``/chat/completions`` endpoint
    (DeepSeek, DashScope, vLLM, LM Studio, ...) via urllib, no SDK needed.
  - ``anthropic``: Anthropic Messages API via urllib.
  - ``mock``: deterministic offline outputs so the whole graph runs with no
    network and no key.  Used for tests and demos.
  - ``opencode``: reuse the provider/model configured in OpenCode itself
    (see :mod:`bugfix_loop.opencode_config`).

Transport, error classification, retries and ``.env`` loading live in the
framework; this module keeps the project's ``BUGFIX_LLM_*`` environment prefix,
the historical class names and the business mock fixtures.

Config resolution order: environment variables > ``.env`` file in the
project root > defaults.
"""

from __future__ import annotations

import base64
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

from loop_graph_core.llm import (
    ANTHROPIC_BASE_URL,
    AnthropicLLM as _AnthropicLLM,
    ChatLLM,
    LLMError,
    LLMPermanentError,
    LLMResponseError,
    LLMTransientError,
    MockChatLLM,
    OpenAICompatLLM as _OpenAICompatLLM,
    chat_from_env,
    env_names,
    llm_max_retries,
    load_env,
    tag_of as _tag_of,
)
from loop_graph_core.llm import (
    llm_timeout as _framework_llm_timeout,
)

#: This project's environment prefix (kept for backwards compatibility).
ENV_PREFIX = "BUGFIX_LLM"

#: The node-facing interface: ``complete(system, user, *, json_mode) -> str``.
LLM = ChatLLM


class MockLLM(MockChatLLM):
    """Deterministic offline responses keyed by the node's system prompt tag."""

    # Each entry is matched by a tag the node puts at the start of its system
    # prompt, e.g. ``[classify]``.  Keeping the mapping here means the nodes
    # use exactly the same code path for mock and real models.
    _RESPONSES = {
        "classify": {
            "category": "logic",
            "severity": "medium",
            "suspects": ["src/compute.py"],
            "summary": "off-by-one in score calculation",
        },
        "locate": {
            "hypothesis": "score() indexes records without bounds check",
            "suspects": ["src/compute.py", "tests/test_compute.py"],
            "evidence": ["IndexError in stack trace", "no guard in score()"],
        },
        "repro": (
            "```python\n"
            "from src.compute import score\n"
            "assert score([1]) == 1  # raises IndexError on empty tail\n"
            "```"
        ),
        "fix": (
            "```diff\n"
            "--- a/src/compute.py\n"
            "+++ b/src/compute.py\n"
            "@@ -4,2 +4,4 @@\n"
            " def score(records):\n"
            "+    if not records:\n"
            "+        return 0\n"
            "     return records[0] + len(records[1:])\n"
            "```"
        ),
        "review": {
            "verdict": "pass",
            "notes": "guard clause addresses the IndexError; no behaviour change for non-empty input",
        },
    }

    def __init__(self) -> None:
        super().__init__(self._RESPONSES)


class OpenAICompatLLM(_OpenAICompatLLM):
    """OpenAI-compatible provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``.

    ``extra_headers`` are added to every request (the OpenCode Go gateway
    needs a browser user agent and an ``x-opencode-session`` header).
    """

    def __init__(self, *args, max_retries: int | None = None, extra_headers=None, **kwargs) -> None:
        if max_retries is None:
            max_retries = llm_max_retries(ENV_PREFIX)
        self.extra_headers = dict(extra_headers or {})
        super().__init__(*args, max_retries=max_retries, **kwargs)

    def _request(self, system: str, user: str, *, json_mode: bool, stream: bool):
        request = super()._request(system, user, json_mode=json_mode, stream=stream)
        for name, value in self.extra_headers.items():
            request.add_header(name, value)
        return request


class AnthropicLLM(_AnthropicLLM):
    """Anthropic provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``."""

    def __init__(self, *args, max_retries: int | None = None, **kwargs) -> None:
        if max_retries is None:
            max_retries = llm_max_retries(ENV_PREFIX)
        super().__init__(*args, max_retries=max_retries, **kwargs)


def llm_timeout() -> float:
    """Single-request timeout from ``BUGFIX_LLM_TIMEOUT`` (seconds)."""
    return _framework_llm_timeout(ENV_PREFIX)


# --------------------------------------------------------------------------- #
# OpenCode server (subscription) plumbing
# --------------------------------------------------------------------------- #

def _service_registration() -> dict:
    """``{hostname, password}`` from OpenCode's service registration file."""
    candidates: list[Path] = []
    config_dir = os.environ.get("OPENCODE_CONFIG_DIR", "").strip()
    if config_dir:
        candidates.append(Path(config_dir) / "service.json")
    xdg = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    candidates.append(Path(xdg) / "opencode" / "service.json")
    for path in candidates:
        if path.is_file():
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                return {}
            return data if isinstance(data, dict) else {}
    return {}


def _service_url() -> str:
    """Server URL printed by ``opencode service status`` (empty on failure)."""
    executable = shutil.which("opencode") or "opencode"
    try:
        proc = subprocess.run(
            [executable, "service", "status"],
            capture_output=True,
            text=True,
            timeout=30,
            encoding="utf-8",
            errors="replace",
        )
    except (OSError, subprocess.TimeoutExpired):
        return ""
    match = re.search(r"https?://\S+", proc.stdout or "")
    return match.group(0).strip() if match else ""


def _service_auth(registration: dict | None = None) -> str:
    """Authorization header for the local server (``Basic opencode:<pw>``)."""
    explicit = (os.environ.get("LOOP_OPENCODE_AUTH") or "").strip()
    if explicit:
        return explicit
    data = _service_registration() if registration is None else registration
    password = str(data.get("password") or "")
    if not password:
        return ""
    token = base64.b64encode(f"opencode:{password}".encode("utf-8")).decode("ascii")
    return f"Basic {token}"


#: Aliases for the subscription free model (the model id expected by the
#: local OpenCode server is ``provider/model``).
MODEL_ALIASES = {
    "subq": "opencode-go/subq-savant-1.4-free",
    "subq-savant": "opencode-go/subq-savant-1.4-free",
    "subq-savant-1.4-free": "opencode-go/subq-savant-1.4-free",
}

#: Explicit values that mean "do not send a model field; use the server default".
DEFAULT_MODEL_MARKERS = frozenset({"default", "auto", "server-default"})


def _opencode_model() -> str:
    """``provider/model`` from the bugfix env or OpenCode's own config.

    An alias (e.g. ``subq``) is expanded; ``default`` / ``auto`` leaves the
    model out of the request so the local server chooses its own configured
    model (#31 item 5). An empty override keeps the historical config fallback.
    """
    override = (os.environ.get(f"{ENV_PREFIX}_MODEL") or "").strip()
    if override.lower() in DEFAULT_MODEL_MARKERS:
        return ""
    if override in MODEL_ALIASES:
        return MODEL_ALIASES[override]
    if override:
        if override.count("/") != 1 or any(not part.strip() for part in override.split("/")):
            raise ValueError(
                f"BUGFIX_LLM_MODEL must be 'provider/model', an alias "
                f"({', '.join(sorted(MODEL_ALIASES))}), or 'default': got {override!r}"
            )
        return override
    try:
        from .opencode_config import find_config, load_json_file

        return str(load_json_file(find_config()).get("model") or "")
    except ValueError:
        return ""


def opencode_model_hint(message: str) -> str:
    """Append actionable guidance to an opencode-server model error (#31 item 5)."""
    text = str(message or "")
    if "ModelNotFoundError" not in text and "404" not in text:
        return text
    if "opencode-server" not in text and "opencode" not in text.lower():
        return text
    return (
        text
        + "\nHint: the running opencode server's model catalog may be stale. "
        "Retry, run `opencode service restart` and confirm the id with "
        "`opencode api get /api/model`, or set BUGFIX_LLM_MODEL=default "
        "so the server chooses its own configured model."
    )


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

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "def route_verify|def route_review|" src/bugfix_loop/nodes.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV47.md' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "class OpenCodeServerLLM|ModelNotFoundError|HTTP Error 404|HTTP 404" . --glob "*.py" --glob "!tests/test_issue31_followup.py"' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/nodes.py | Select-Object -Skip 735 -First 25; Get-Content src/bugfix_loop/runner.py | Select-Object -Skip 50 -First 35' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 248ms:
1:"""Graph nodes for the bugfix loop.
2:
3:Every node has the signature ``(state) -> dict`` and returns only the state
4:delta it produced.  Nodes never raise for expected failures; they record the
5:error in ``log`` so the graph can route on state instead of exceptions.
6:"""
7:
8:from __future__ import annotations
9:
10:import json
11:import re
12:from pathlib import Path
13:
14:from .adapters import get_test_adapter
15:from .llm import LLM
16:from .probe import debug_context
17:from .state import BugFixState
18:from .tools import (
19:    DEFAULT_TIMEOUT,
20:    archive_artifact,
21:    check_rel_path,
22:    extract_keywords,
23:    grep_repo,
24:    parse_patch,
25:    patch_real_path,
26:    patch_target_paths,
27:    patch_unavailable_reason,
28:    read_text,
29:    repo_sandbox,
30:    run_cmd,
31:    safe_repo_path,
32:)
33:
34:DEFAULT_MAX_ATTEMPTS = 3
35:
36:#: Bounds for the source evidence carried from locate to fix.
37:MAX_EVIDENCE_FILES = 5
38:MAX_EVIDENCE_CHARS = 12_000
39:SNIPPET_CHARS = 4_000
40:
41:#: Suffixes that count as source evidence. Historical patches, task JSON and
42:#: reports must not become "context": they carry earlier inventions forward.
43:SOURCE_SUFFIXES = frozenset(
44:    {
45:        ".py", ".pyi", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs",
46:        ".gd", ".cs", ".go", ".rs", ".java", ".kt", ".kts",
47:        ".c", ".h", ".cc", ".cpp", ".hpp", ".lua", ".sh", ".ps1",
48:        ".rb", ".php", ".swift", ".m", ".mm", ".vue", ".svelte", ".dart",
49:    }
50:)
51:
52:#: Path components that never provide source evidence.
53:NON_SOURCE_PARTS = frozenset(
54:    {".bugfix-loop", ".git", "node_modules", "__pycache__", ".venv"}
55:)
56:
57:
58:def _is_source_path(rel: str) -> bool:
59:    """True for code files outside state / VCS / dependency directories."""
60:    path = Path(rel)
61:    if any(part.lower() in NON_SOURCE_PARTS for part in path.parts[:-1]):
62:        return False
63:    return path.suffix.lower() in SOURCE_SUFFIXES
64:
65:
66:# --------------------------------------------------------------------------- #
67:# helpers
68:# --------------------------------------------------------------------------- #
69:
70:def _parse_json(text: str) -> dict:
71:    """Best-effort JSON extraction from an LLM response."""
72:    text = text.strip()
73:    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
74:    if fenced:
75:        text = fenced.group(1)
76:    else:
77:        brace = re.search(r"\{.*\}", text, re.S)
78:        if brace:
79:            text = brace.group(0)
80:    try:
81:        data = json.loads(text)
82:        return data if isinstance(data, dict) else {}
83:    except json.JSONDecodeError:
84:        return {}
85:
86:
87:def _parse_fence(text: str, lang: str) -> str:
88:    """Extract a fenced block, keeping exactly one trailing newline.
89:
90:    Unified diffs must end with a newline: ``patch`` (notably Apple patch 2.0)
91:    rejects a hunk whose last context line has no terminator.  ``.strip()` used
92:    to drop it, which only surfaced when the mock patch was applied for real.
93:    """
94:    match = re.search(rf"```(?:{lang})?\s*\n(.*?)```", text, re.S)
95:    if not match:
96:        return ""
97:    body = match.group(1).strip()
98:    return f"{body}\n" if body else ""
99:
100:
101:def _write_artifact(state: BugFixState, name: str, content: str) -> str | None:
102:    out_dir = state.get("artifacts_dir")
103:    if not out_dir:
104:        return None
105:    path = Path(out_dir) / name
106:    path.parent.mkdir(parents=True, exist_ok=True)
107:    path.write_text(content, encoding="utf-8")
108:    return str(path)
109:
110:
111:# --------------------------------------------------------------------------- #
112:# nodes
113:# --------------------------------------------------------------------------- #
114:
115:def entry(state: BugFixState) -> dict:
116:    mode = state.get("mode") or "fix"
117:    return {"mode": mode, "log": [f"entry: mode={mode}"]}
118:
119:
120:def route_entry(state: BugFixState) -> str:
121:    return state.get("mode") or "fix"
122:
123:
124:def intake(state: BugFixState) -> dict:
125:    problems = []
126:    if not state.get("bug"):
127:        problems.append("missing 'bug' description")
128:    if not state.get("repo"):
129:        problems.append("missing 'repo' path")
130:    if problems:
131:        return {"status": "failed", "log": [f"intake: {'; '.join(problems)}"]}
132:    repo = str(Path(state["repo"]).expanduser())
133:    return {
134:        "repo": repo,
135:        "attempts": state.get("attempts", 0),
136:        "max_attempts": state.get("max_attempts") or DEFAULT_MAX_ATTEMPTS,
137:        "status": "running",
138:        "log": [f"intake: task={state.get('task_id', '?')} repo={repo}"],
139:    }
140:
141:
142:def classify(state: BugFixState) -> dict:
143:    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
144:    system = (
145:        "[classify] You triage game-client bug reports. "
146:        "Reply with JSON: {\"category\": one of [engine-crash, logic, asset, perf, build], "
147:        "\"severity\": one of [low, medium, high], \"suspects\": [files], \"summary\": str}"
148:    )
149:    user = f"Bug: {state.get('bug')}\nLogs:\n{state.get('logs', '')[:4000]}"
150:    data = _parse_json(llm.complete(system, user, json_mode=True))
151:    return {
152:        "category": data.get("category", "logic"),
153:        "severity": data.get("severity", "medium"),
154:        "suspects": list(data.get("suspects", [])),
155:        "hypothesis": data.get("summary", ""),
156:        "log": [f"classify: {data.get('category', 'logic')}/{data.get('severity', 'medium')}"],
157:    }
158:
159:
160:#: Suffixes of executable/verification scripts protected from self-modification.
161:_TEST_SCRIPT_SUFFIXES = frozenset(
162:    {".sh", ".bat", ".cmd", ".ps1", ".py", ".js", ".ts", ".mjs", ".cjs", ".gd", ".cs"}
163:)
164:
165:
166:def _test_command_targets(test_cmd: str, repo: str) -> set[str]:
167:    """Repo-relative files referenced by ``test_cmd`` (#31, item 2).
168:
169:    A patch must never modify the command that verifies it: such a "fix"
170:    can turn any suite green without fixing the product.
171:    """
172:    import shlex
173:
174:    try:
175:        # posix=False preserves Windows backslashes instead of treating them
176:        # as shell escapes (rev42 M1).
177:        tokens = shlex.split(test_cmd or "", posix=False)
178:    except ValueError:
179:        tokens = (test_cmd or "").split()
180:    targets: set[str] = set()
181:    for token in tokens:
182:        cleaned = token.strip("\"'")
183:        if not cleaned or cleaned.startswith("-"):
184:            continue
185:        normalized = cleaned.replace("\\", "/")
186:        if "/" not in normalized and not Path(normalized).suffix:
187:            continue
188:        if Path(normalized).suffix.lower() not in _TEST_SCRIPT_SUFFIXES:
189:            continue
190:        try:
191:            resolved = safe_repo_path(repo, normalized)
192:        except ValueError:
193:            continue
194:        try:
195:            rel = resolved.relative_to(Path(repo).expanduser().resolve()).as_posix()
196:        except ValueError:
197:            continue
198:        targets.add(rel)
199:    return targets
200:
201:
202:def _window_around(text: str, line: int, limit: int) -> str:
203:    """Slice ``text`` around ``line`` (1-based), keeping at most ``limit`` chars.
204:
205:    Short files are returned whole; for long ones the window grows line by
206:    line around the target so the hit line (and its context) is preserved
207:    instead of the file head.
208:    """
209:    if len(text) <= limit:
210:        return text
211:    lines = text.splitlines(keepends=True)
212:    if not lines:
213:        return ""
214:    index = min(max(line - 1, 0), len(lines) - 1)
215:    begin = end = index
216:    size = len(lines[index])
217:    while True:
218:        grown = False
219:        if end + 1 < len(lines) and size + len(lines[end + 1]) <= limit:
220:            end += 1
221:            size += len(lines[end])
222:            grown = True
223:        if begin > 0 and size + len(lines[begin - 1]) <= limit:
224:            begin -= 1
225:            size += len(lines[begin])
226:            grown = True
227:        if not grown:
228:            break
229:    return "".join(lines[begin : end + 1])[:limit]
230:
231:
232:def locate(state: BugFixState) -> dict:
233:    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
234:    repo = state.get("repo", ".")
235:    keywords = extract_keywords(state.get("bug", "") + " " + state.get("logs", ""))
236:    hits: list[dict] = []
237:    for kw in keywords:
238:        hits.extend(grep_repo(repo, kw, limit=10))
239:        if len(hits) >= 30:
240:            break
241:    evidence_lines = [
242:        f"{h['file']}:{h['line']}: {h['text']}"
243:        for h in hits
244:        if _is_source_path(h["file"])
245:    ][:30] or [f"{h['file']}:{h['line']}: {h['text']}" for h in hits[:30]]
246:    # Evidence is kept in state (not only in this prompt) so the fix node can
247:    # read real source instead of inventing paths and hunk context (#29).
248:    evidence: list[dict] = []
249:    files = list(dict.fromkeys(h["file"] for h in hits))
250:    # Source files first: a thread's old patch or task JSON is not context, it
251:    # is the previous round's guess (rev25 root cause). Fall back to any file
252:    # only when the repo has no source hit at all.
253:    source_files = [rel for rel in files if _is_source_path(rel)]
254:    for raw_rel in source_files or files:
255:        if len(evidence) >= MAX_EVIDENCE_FILES:
256:            break
257:        rel = Path(raw_rel).as_posix()  # one separator style for the LLM
258:        try:
259:            path = safe_repo_path(repo, rel)
260:        except ValueError:
261:            continue
262:        hits_for_file = [h["line"] for h in hits if Path(h["file"]).as_posix() == rel]
263:        evidence.append(
264:            {
265:                "file": rel,
266:                "lines": hits_for_file[:5],
267:                "snippet": _window_around(
268:                    read_text(path, 256_000),
269:                    hits_for_file[0] if hits_for_file else 1,
270:                    SNIPPET_CHARS,
271:                ),
272:            }
273:        )
274:    blocks: list[str] = []
275:    used = 0
276:    for item in evidence:
277:        block = (
278:            f"--- {item['file']} (hits: {item['lines']}) ---\n{item['snippet']}"
279:        )
280:        remaining = MAX_EVIDENCE_CHARS - used
281:        if remaining <= 0:
282:            break
283:        block = block[:remaining]
284:        blocks.append(block)
285:        used += len(block)
286:    system = (
287:        "[locate] You localise bugs in a repository. "
288:        "Reply with JSON: {\"hypothesis\": str, \"suspects\": [relative file paths], \"evidence\": [str]}"
289:    )
290:    user = (
291:        f"Bug: {state.get('bug')}\nLogs: {state.get('logs', '')[:2000]}\n"
292:        f"Grep hits:\n" + "\n".join(evidence_lines[:30]) +
293:        "\n\nFile snippets:\n" + "\n\n".join(blocks)
294:    )
295:    artifacts_dir = state.get("artifacts_dir") or ""
296:    debug_text = debug_context(artifacts_dir) if artifacts_dir else ""
297:    if debug_text:
298:        user += f"\n\nDebug probe dumps:\n{debug_text}"
299:    data = _parse_json(llm.complete(system, user, json_mode=True))
300:    suspects = [s for s in data.get("suspects", []) if isinstance(s, str)]
301:    return {
302:        "hypothesis": data.get("hypothesis", ""),
303:        "suspects": suspects or state.get("suspects", []),
304:        "locate_evidence": evidence,
305:        "log": [
306:            f"locate: {len(hits)} grep hits"
307:            + (", debug dumps attached" if debug_text else "")
308:            + f", evidence={len(evidence)} file(s)"
309:            + f", suspects={suspects[:3]}"
310:        ],
311:    }
312:
313:
314:def _extract_experiment(text: str) -> dict | None:
315:    """Parse an optional structured A/B/C discriminating experiment from repro."""
316:    candidate = str(text or "").strip()
317:    if candidate.startswith("```"):
318:        end = candidate.rfind("```")
319:        if end > 3:
320:            candidate = candidate[3:end].strip()
321:            if candidate.lower().startswith("json"):
322:                candidate = candidate[4:].strip()
323:    try:
324:        data = json.loads(candidate)
325:    except json.JSONDecodeError:
326:        return None
327:    if not isinstance(data, dict):
328:        return None
329:    experiment = data.get("experiment")
330:    if not isinstance(experiment, dict):
331:        return None
332:    commands = {
333:        key: experiment.get(key)
334:        for key in ("baseline_cmd", "treatment_cmd", "control_cmd")
335:        if isinstance(experiment.get(key), str) and experiment[key].strip()
336:    }
337:    if not commands:
338:        return None
339:    return {
340:        "commands": commands,
341:        "expected": str(experiment.get("expected") or ""),
342:        "matrix": {
343:            "batch_id": "repro-discrimination",
344:            "repo": ".",
345:            "entries": [
346:                {"id": key.replace("_cmd", ""), "cmd": cmd, "skip_if": False}
347:                for key, cmd in commands.items()
348:            ],
349:        },
350:    }
351:
352:
353:def repro(state: BugFixState) -> dict:
354:    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
355:    system = (
356:        "[repro] You write minimal reproductions for bugs. "
357:        "Reply with a short fenced code block or steps that reproduce the defect. "
358:        "If the root cause may be test/automation rather than product code, "
359:        "also include a JSON object with an 'experiment' key giving "
360:        "baseline_cmd / treatment_cmd / control_cmd and expected outcomes "
361:        "so the conclusion can be verified by an executable A/B/C comparison."
362:    )
363:    user = (
364:        f"Bug: {state.get('bug')}\nHypothesis: {state.get('hypothesis', '')}\n"
365:        f"Suspects: {state.get('suspects', [])}"
366:    )
367:    text = llm.complete(system, user)
368:    artifact = _write_artifact(state, f"repro-{state.get('attempts', 0)}.md", text)
369:    experiment = _extract_experiment(text)
370:    matrix_path = None
371:    if experiment is not None:
372:        matrix_path = _write_artifact(
373:            state,
374:            f"discrimination-matrix-{state.get('attempts', 0)}.json",
375:            json.dumps(experiment["matrix"], ensure_ascii=False, indent=2) + "\n",
376:        )
377:    out = {
378:        "repro": text,
379:        "artifacts": [artifact] if artifact else [],
380:        "log": [
381:            "repro: reproduction drafted"
382:            + (" + discriminating experiment" if experiment else "")
383:        ],
384:    }
385:    if experiment is not None:
386:        out["repro_experiment"] = {
387:            "commands": experiment["commands"],
388:            "expected": experiment["expected"],
389:            "matrix_path": matrix_path,
390:        }
391:    return out
392:
393:
394:def fix(state: BugFixState) -> dict:
395:    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
396:    system = (
397:        "[fix] You are a senior game-client engineer. Produce a minimal patch. "
398:        "Only modify files that exist in the repository; never invent paths. "
399:        "Reply with one fenced ```diff block (unified diff) and nothing else."
400:    )
401:    evidence_blocks: list[str] = []
402:    used = 0
403:    for item in state.get("locate_evidence") or []:
404:        remaining = MAX_EVIDENCE_CHARS - used
405:        if remaining <= 0:
406:            break
407:        block = (
408:            f"--- {item.get('file')} ---\n{item.get('snippet', '')}"
409:        )[:remaining]
410:        evidence_blocks.append(block)
411:        used += len(block)
412:    evidence_text = "\n\n".join(evidence_blocks) or "(none)"
413:    user = (
414:        f"Bug: {state.get('bug')}\nHypothesis: {state.get('hypothesis', '')}\n"
415:        f"Repro:\n{state.get('repro', '')[:3000]}\n"
416:        f"Suspects: {state.get('suspects', [])}\n"
417:        f"Source evidence (real files):\n{evidence_text}\n"
418:        f"Previous verification failure:\n{state.get('verify_output', '')[-3000:]}"
419:    )
420:    text = llm.complete(system, user)
421:    # Unified diffs need a terminating newline (Apple patch rejects the last
422:    # context line otherwise); _parse_fence guarantees exactly one.
423:    patch = _parse_fence(text, "diff") or text
424:    note = ""
425:    try:
426:        # Same parser as verify/apply: the declared file set cannot drift from
427:        # the patch body (the old "+++" regex could).
428:        files = patch_target_paths(patch)
429:    except ValueError as exc:
430:        files = []
431:        note = f" (unparsable patch: {exc})"
432:    artifact = _write_artifact(state, f"patch-{state.get('attempts', 0)}.diff", patch)
433:    return {
434:        "patch": patch,
435:        "patch_files": files,
436:        "artifacts": [artifact] if artifact else [],
437:        "log": [f"fix: patch for {len(files)} file(s){note}"],
438:    }
439:
440:
441:def verify(state: BugFixState) -> dict:
442:    """Prove the fix in a throw-away copy: red before, green after.
443:
444:    The real repository is never touched: it is copied with
445:    :func:`~bugfix_loop.tools.repo_sandbox`, the defect test must fail on the
446:    copy, the patch is applied there, and the test must pass afterwards.
447:    """
448:    repo = state.get("repo") or None
449:    patch = state.get("patch") or ""
450:    attempts = state.get("attempts", 0)
451:    build_cmd = (state.get("build_cmd") or "").strip()
452:    test_cmd = (state.get("test_cmd") or "").strip()
453:
454:    #: Full command output is archived; only the tail goes back into state.
455:    output_limit = 20_000
456:    artifacts_dir = state.get("artifacts_dir")
457:    manifest: list[dict] = []
458:
459:    def tail(text: str) -> str:
460:        return text[-output_limit:]
461:
462:    def archive(name, data, kind="text", source=""):
463:        if not artifacts_dir:
464:            return
465:        manifest.append(
466:            archive_artifact(artifacts_dir, name, data, kind=kind, source=source)
467:        )
468:
469:    def archive_globs(sandbox_root):
470:        for pattern in state.get("artifact_globs") or []:
471:            try:
472:                matches = sorted(Path(sandbox_root).glob(pattern))
473:            except (OSError, ValueError):
474:                continue
475:            for path in matches:
476:                if not path.is_file():
477:                    continue
478:                kind = (
479:                    "report"
480:                    if path.suffix.lower() in {".xml", ".json"}
481:                    else "file"
482:                )
483:                try:
484:                    archive(path.name, path.read_bytes(), kind, f"glob:{pattern}")
485:                except OSError:
486:                    continue
487:
488:    if not repo or not patch.strip():
489:        return {
490:            "verify_ok": False,
491:            "verify_kind": "cannot_prove",
492:            "verify_output": "nothing to verify: repo or patch is empty",
493:            "attempts": attempts + 1,
494:            "log": ["verify: skipped (empty repo or patch)"],
495:            "artifact_manifest": manifest,
496:        }
497:    if not test_cmd:
498:        # No defect test means no evidence: a patch that merely keeps a green
499:        # suite green proves nothing.
500:        return {
501:            "verify_ok": False,
502:            "verify_kind": "cannot_prove",
503:            "verify_output": "cannot prove fix: no test_cmd configured",
504:            "attempts": attempts + 1,
505:            "log": ["verify: cannot_prove_fix (no test_cmd)"],
506:            "artifact_manifest": manifest,
507:        }
508:
509:    # #31 item 2: forbid a patch from editing the command that verifies it.
510:    protected = _test_command_targets(test_cmd, repo)
511:    touched = {Path(p).as_posix().replace("\\", "/") for p in (state.get("patch_files") or [])}
512:    try:
513:        touched.update(p.replace("\\", "/") for p in patch_target_paths(patch))
514:    except ValueError:
515:        pass
516:    overlap = sorted(protected & touched)
517:    if overlap:
518:        return {
519:            "verify_ok": False,
520:            "verify_kind": "test_tampered",
521:            "verify_output": (
522:                "cannot prove fix: patch modifies verification target(s): "
523:                + ", ".join(overlap)
524:            ),
525:            "attempts": attempts + 1,
526:            "log": [f"verify: rejected self-modifying test script ({', '.join(overlap)})"],
527:            "artifact_manifest": manifest,
528:        }
529:
530:    adapter_name = (state.get("adapter") or "shell").strip()
531:    try:
532:        test_adapter = get_test_adapter(adapter_name)
533:    except ValueError as exc:
534:        return {
535:            "verify_ok": False,
536:            "verify_kind": "environment",
537:            "verify_output": str(exc),
538:            "attempts": attempts + 1,
539:            "log": [f"verify: unknown test adapter {adapter_name!r}"],
540:            "artifact_manifest": manifest,
541:        }
542:    timeout = int(state.get("test_timeout") or DEFAULT_TIMEOUT)
543:    repeat = int(state.get("repeat") or 1)
544:
545:    repo_path = str(Path(repo).expanduser().resolve())
546:    if not Path(repo_path).is_dir():
547:        return {
548:            "verify_ok": False,
549:            "verify_kind": "environment",
550:            "verify_output": f"repository is not a directory: {repo}",
551:            "attempts": attempts + 1,
552:            "log": [f"verify: repository is not a directory: {repo}"],
553:            "artifact_manifest": manifest,
554:        }
555:    try:
556:        with repo_sandbox(
557:            repo_path, extra_ignores=tuple(state.get("ignore") or ())
558:        ) as sandbox:
559:            sandbox_str = str(sandbox)
560:            # Validate every target inside the copy *before running anything*:
561:            # -p1-stripped header paths plus the declared patch_files.  A
562:            # symlinked parent that points outside the copy is refused here.
563:            targets = patch_target_paths(patch)
564:            for rel in state.get("patch_files") or []:
565:                rel = check_rel_path(rel)
566:                if rel not in targets:
567:                    targets.append(rel)
568:            for rel in targets:
569:                safe_repo_path(sandbox_str, rel)
570:
571:            # A patch that edits a file which does not exist can only fail at
572:            # apply time; catch it here with a path hint instead.
573:            missing: list[str] = []
574:            for entry in parse_patch(patch):
575:                # Rename/copy metadata paths are already repo-relative (no -p1).
576:                normalize = (
577:                    check_rel_path
578:                    if entry.kind in ("rename", "copy")
579:                    else patch_real_path
580:                )
581:                for raw, must_exist in (
582:                    (entry.old_path, entry.kind != "create"),
583:                    (entry.new_path, False),
584:                ):
585:                    if raw is None:
586:                        continue
587:                    try:
588:                        rel = normalize(raw)
589:                    except ValueError:
590:                        continue  # rejected above
591:                    if must_exist and not (Path(sandbox_str) / rel).exists():
592:                        missing.append(rel)
593:            if missing:
594:                hints = []
595:                for rel in dict.fromkeys(missing):
596:                    name = Path(rel).name
597:                    candidates = []
598:                    for path in Path(sandbox_str).rglob(name):
599:                        if path.is_file():
600:                            candidates.append(path.relative_to(sandbox_str).as_posix())
601:                            if len(candidates) >= 3:
602:                                break
603:                    hint = (
604:                        f" (did you mean: {', '.join(candidates)})"
605:                        if candidates
606:                        else ""
607:                    )
608:                    hints.append(f"{rel}{hint}")
609:                message = "patch target does not exist: " + "; ".join(hints)
610:                return {
611:                    "verify_ok": False,
612:                    "verify_kind": "patch_failed",
613:                    "verify_output": message,
614:                    "attempts": attempts + 1,
615:                    "log": [f"verify: {message}"],
616:                    "artifact_manifest": manifest,
617:                }
618:
619:            code, output = test_adapter(
620:                test_cmd, cwd=sandbox_str, timeout=timeout, max_output=None
621:            )
622:            archive("verify-pre-patch.log", output, source="pre-patch test")
623:            archive_globs(sandbox_str)
624:            if code == 0:
625:                return {
626:                    "verify_ok": False,
627:                    "verify_kind": "cannot_prove",
628:                    "verify_output": tail(output),
629:                    "attempts": attempts + 1,
630:                    "log": ["verify: cannot_prove_fix (defect test is green before the patch)"],
631:                    "artifact_manifest": manifest,
632:                }
633:            pre_code, pre_output = code, tail(output)
634:
635:            patch_problem = patch_unavailable_reason()
636:            if patch_problem:
637:                # Applying the patch is the only proof of the fix: without the
638:                # system `patch` this is an explicit failure, never a green.
639:                return {
640:                    "verify_ok": False,
641:                    "verify_kind": "environment",
642:                    "verify_output": f"{pre_output}\ncannot prove fix: {patch_problem}",
643:                    "attempts": attempts + 1,
644:                    "log": [
645:                        f"verify: pre-patch red (exit={pre_code})",
646:                        "verify: cannot_prove_fix (patch unavailable)",
647:                    ],
648:                    "artifact_manifest": manifest,
649:                }
650:
651:            code, apply_output = run_cmd(
652:                "patch -p1 --batch --forward", cwd=sandbox_str, input_text=patch
653:            )
654:            archive("verify-patch.log", apply_output, source="patch apply")
655:            if code != 0:
656:                return {
657:                    "verify_ok": False,
658:                    "verify_kind": "patch_failed",
659:                    "verify_output": (
660:                        f"{pre_output}\npatch failed (exit {code}):\n{apply_output}"
661:                    ),
662:                    "attempts": attempts + 1,
663:                    "log": [
664:                        f"verify: pre-patch red (exit={pre_code})",
665:                        f"verify: patch apply failed (exit={code})",
666:                    ],
667:                    "artifact_manifest": manifest,
668:                }
669:
670:            log = [f"verify: pre-patch red (exit={pre_code})", "verify: patch applied"]
671:            if build_cmd:
672:                code, output = run_cmd(build_cmd, cwd=sandbox_str)
673:                archive("verify-build.log", output, source="build")
674:                if code != 0:
675:                    return {
676:                        "verify_ok": False,
677:                        "verify_kind": "test_failed",
678:                        "verify_output": tail(output),
679:                        "attempts": attempts + 1,
680:                        "log": log + [f"verify: post-patch build failed (exit={code})"],
681:                        "artifact_manifest": manifest,
682:                    }
683:            failures = 0
684:            for iteration in range(1, repeat + 1):
685:                code, output = test_adapter(
686:                    test_cmd, cwd=sandbox_str, timeout=timeout, max_output=None
687:                )
688:                archive(
689:                    f"verify-post-patch-{iteration}.log",
690:                    output,
691:                    source=f"post-patch test (iteration {iteration})",
692:                )
693:                archive_globs(sandbox_str)
694:                if code != 0:
695:                    failures = iteration
696:                    break
697:            ok = failures == 0
698:            if repeat > 1:
699:                note = (
700:                    f"verify: post-patch green ({repeat} runs)"
701:                    if ok
702:                    else f"verify: post-patch still failing "
703:                    f"(exit={code}, iteration {failures}/{repeat})"
704:                )
705:                log.append(note)
706:            else:
707:                log.append(
708:                    "verify: post-patch green"
709:                    if ok
710:                    else f"verify: post-patch still failing (exit={code})"
711:                )
712:            return {
713:                "verify_ok": ok,
714:                "verify_kind": "ok" if ok else "test_failed",
715:                "verify_output": tail(output),
716:                "attempts": attempts + (0 if ok else 1),
717:                "log": log,
718:                "artifact_manifest": manifest,
719:            }
720:    except OSError as exc:
721:        # Environment failure (disk full, permissions...): explicitly NOT a
722:        # product defect, so the escalation report can say so.
723:        return {
724:            "verify_ok": False,
725:            "verify_kind": "environment",
726:            "verify_output": f"verify environment failure (not a product defect): {exc}",
727:            "attempts": attempts + 1,
728:            "log": [f"verify: environment failure (not a product defect): {exc}"],
729:            "artifact_manifest": manifest,
730:        }
731:    except ValueError as exc:
732:        return {
733:            "verify_ok": False,
734:            "verify_kind": "patch_failed",
735:            "verify_output": f"verify failed: {exc}",
736:            "attempts": attempts + 1,
737:            "log": [f"verify: unsafe or unreadable patch/repo: {exc}"],
738:            "artifact_manifest": manifest,
739:        }
740:
741:
742:def route_verify(state: BugFixState) -> str:
743:    if state.get("verify_ok"):
744:        return "review"
745:    # #31 item 1: a non-discriminating test or a self-modifying patch cannot
746:    # be fixed by another retry with the same test_cmd: stop early.
747:    if state.get("verify_kind") in ("cannot_prove", "test_tampered"):
748:        return "escalate"
749:    if state.get("attempts", 0) >= state.get("max_attempts", DEFAULT_MAX_ATTEMPTS):
750:        return "escalate"
751:    return "retry"
752:
753:
754:def review(state: BugFixState) -> dict:
755:    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
756:    system = (
757:        "[review] You adversarially review bug-fix patches. "
758:        "Reply with JSON: {\"verdict\": one of [pass, warn, fail], \"notes\": str}"
759:    )
760:    user = (
761:        f"Bug: {state.get('bug')}\nPatch:\n{state.get('patch', '')[:6000]}\n"
762:        f"Verification output:\n{state.get('verify_output', '')[-3000:]}"
763:    )
764:    data = _parse_json(llm.complete(system, user, json_mode=True))
765:    verdict = data.get("verdict", "warn")
766:    return {
767:        "review_verdict": verdict,
768:        "review_notes": data.get("notes", ""),
769:        # A failed review consumes one attempt so the retry cycle always
770:        # converges to escalate instead of looping forever.
771:        "attempts": state.get("attempts", 0) + (1 if verdict == "fail" else 0),
772:        "log": [f"review: {verdict}"],
773:    }
774:
775:
776:def route_review(state: BugFixState) -> str:
777:    if state.get("review_verdict") == "fail":
778:        if state.get("attempts", 0) >= state.get("max_attempts", DEFAULT_MAX_ATTEMPTS):
779:            return "escalate"
780:        return "retry"
781:    return "gate"
782:
783:
784:def gate(state: BugFixState) -> dict:
785:    return {
786:        "status": "awaiting_approval",
787:        "log": ["gate: waiting for human approval (resume with --approve/--reject)"],
788:    }
789:
790:
791:def finalize(state: BugFixState) -> dict:
792:    report = "\n".join(
793:        [
794:            f"# Bugfix report: {state.get('task_id', '?')}",
795:            f"- llm provider: {state.get('llm_provider') or 'unknown'}",
796:            f"- category: {state.get('category', '?')} / {state.get('severity', '?')}",
797:            f"- attempts: {state.get('attempts', 0)}",
798:            f"- verify: {'ok' if state.get('verify_ok') else 'failed'}",
799:            f"- review: {state.get('review_verdict', '?')} {state.get('review_notes', '')}",
800:            f"- patch files: {', '.join(state.get('patch_files', [])) or 'none'}",
801:            f"- hypothesis: {state.get('hypothesis', '')}",
802:        ]
803:    )
804:    artifact = _write_artifact(state, "report.md", report)
805:    return {
806:        "status": "done",
807:        "approved": True,
808:        "report": report,
809:        "artifacts": [artifact] if artifact else [],
810:        "log": ["finalize: approved"],
811:    }
812:
813:
814:#: Human labels for ``verify_kind`` in the escalation report.
815:_VERIFY_KIND_LABELS = {
816:    "ok": "妤犲矁鐦夐柅姘崇箖",
817:    "test_failed": "鐞涖儰绔甸崥搴㈢ゴ鐠囨洑绮涙径杈Е",
818:    "patch_failed": "鐞涖儰绔垫稉宥呭讲鎼存梻鏁?,
819:    "cannot_prove": "閺冪姵纭剁拠浣规娣囶喖顦查敍鍫熺ゴ鐠囨洑绗夐崠鍝勫瀻缂傛椽娅￠幋鏍繁鐏?test_cmd閿?,
820:    "test_tampered": "鐞涖儰绔垫穱顔芥暭娴滃棝鐛欑拠浣告嚒娴犮倗娈戦惄顔界垼閺傚洣娆㈤敍鍫ｅ殰閹存垿鐛欑拠渚婄礉閹锋帞绮烽敍?,
821:    "environment": "妤犲矁鐦夐悳顖氼暔瀵倸鐖堕敍鍫ユ姜娴溠冩惂缂傛椽娅￠敍?,
822:}
823:
824:
825:def escalate(state: BugFixState) -> dict:
826:    kind = state.get("verify_kind") or ""
827:    label = _VERIFY_KIND_LABELS.get(kind, "閺堫亞鐓￠敍鍫熸＋缁捐法鈻奸弮鐘插瀻缁紮绱?)
828:    allow_write = state.get("allow_write") is True
829:    failure_kind = "verify-failed" if allow_write else "write-denied"
830:    experiment = state.get("repro_experiment") or {}
831:    experiment_line = ""
832:    if experiment.get("matrix_path"):
833:        experiment_line = (
834:            f"\n- discriminating experiment: "
835:            f"`bugfix-loop batch --matrix {experiment['matrix_path']}`\n"
836:            f"- expected: {experiment.get('expected', '')}\n"
837:        )
838:    report = (
839:        f"# Bugfix escalated: {state.get('task_id', '?')}\n"
840:        f"- llm provider: {state.get('llm_provider') or 'unknown'}\n"
841:        f"- allow_write: {str(allow_write).lower()} (failure: {failure_kind})\n"
842:        f"- attempts: {state.get('attempts', 0)}/{state.get('max_attempts', DEFAULT_MAX_ATTEMPTS)}\n"
843:        f"- verify kind: {label}" + (f" ({kind})" if kind else "") + "\n"
844:        f"- last verify output:\n```\n{state.get('verify_output', '')[-4000:]}\n```\n"
845:        f"- review notes: {state.get('review_notes', '')}\n"
846:        f"{experiment_line}"
847:    )
848:    artifact = _write_artifact(state, "escalation.md", report)
849:    return {
850:        "status": "failed",
851:        "approved": False,
852:        "failure_kind": failure_kind,
853:        "report": report,
854:        "artifacts": [artifact] if artifact else [],
855:        "log": ["escalate: retry budget exhausted"],
856:    }

 succeeded in 265ms:
.\src\bugfix_loop\llm.py:233:    if "ModelNotFoundError" not in text and "404" not in text:

 succeeded in 307ms:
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
#: reject states this project has always been able to persist.
_UNLIMITED_STATE_BYTES = sys.maxsize


#: thread ids become directory names: path-safe characters only, no ``..``.
THREAD_ID_RE = re.compile(r"[A-Za-z0-9._-]+")
THREAD_ID_MAX_LEN = 60

#: Lock file living next to ``state.json``; never part of the thread payload.
LOCK_FILENAME = _store.LOCK_FILE

#: Default upper bound (seconds) for waiting on a thread lock.
DEFAULT_THREAD_LOCK_TIMEOUT = _store.DEFAULT_LOCK_TIMEOUT_S

#: Upper bound for the in-process mutex wait (see ``file_lock``): keeps huge
#: finite timeouts from overflowing ``threading.Lock.acquire``.
_MAX_MUTEX_WAIT = 3600.0

#: Fields surfaced to CLI consumers; everything else stays in state.json.
_RESULT_FIELDS = (
    "status",
    "thread_id",
    "attempts",
    "verify_ok",
    "category",
    "severity",
    "review_verdict",
    "patch_files",
    "report",
    "artifacts",
)

#: Task fields that must be strings when present (validated in task.py).

#: Optional project-level config (task fields always win over it).


exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/batch.py | Select-Object -Skip 138 -First 120' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n \"def run_task|artifacts_dir|repo_path|state\\[\\\"repo\\\"\\]|\\\"repo\\\"\\s*:\" src/bugfix_loop/runner.py src/bugfix_loop/task.py" in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'python -B -c "import inspect, loop_graph_core.subscription as s; print(inspect.getsourcefile(s.OpenCodeServerLLM)); print(inspect.getsource(s.OpenCodeServerLLM))"' in E:\_Proj\LangGraphProj\bugfix-loop
 exited 1 in 221ms:
rg: regex parse error:
    (?:def run_task|artifacts_dir|repo_path|state\[\)
    ^
error: unclosed group

 succeeded in 263ms:


def run_batch(
    matrix: BatchMatrix,
    *,
    out_dir: str | Path,
    adapter_factory: Callable[[str], Callable] = get_test_adapter,
) -> dict:
    """Run every entry read-only and write JSON + Markdown evidence.

    Non-live adapters execute inside a throw-away copy of ``repo``; a matrix
    command can therefore never modify the target repository. Live adapters
    such as ``uloop-probe`` drive the real open editor without writing source.
    """
    from contextlib import ExitStack

    from .tools import safe_repo_path

    repo_root = Path(matrix.repo).expanduser().resolve()
    out = Path(out_dir).resolve()
    if out == repo_root or repo_root in out.parents:
        raise ValueError(
            f"batch output {out} must not be inside the target repository {repo_root}"
        )
    out.mkdir(parents=True, exist_ok=True)
    counts = {"PASS": 0, "FAIL": 0, "SKIP": 0}
    results: list[dict] = []
    with ExitStack() as stack:
        sandbox = stack.enter_context(repo_sandbox(repo_root))
        for entry in matrix.entries:
            live = entry.adapter in LIVE_ADAPTERS
            if live:
                workdir = str(Path(entry.cwd).resolve() if entry.cwd else repo_root)
            else:
                rel = entry.cwd or "."
                workdir = str(safe_repo_path(str(sandbox), rel))
            row = {
                "id": entry.id,
                "cmd": entry.cmd,
                "adapter": entry.adapter,
                "cwd": workdir,
                "sandbox": not live,
                "status": "SKIP",
                "exit": None,
                "output": "",
                "artifact": None,
                "bug": entry.bug,
                "logs": entry.logs,
            }
            if entry.skip_if:
                row["output"] = "skipped by explicit skip_if"
            elif not live and any(
                candidate.lower() in entry.cmd.lower()
                for candidate in (
                    str(repo_root),
                    str(repo_root).replace("\\", "/"),
                    str(repo_root).replace("/", "\\"),
                )
            ):
                # A sandbox cwd is not enough: shell=True still lets an
                # absolute path write back into the target repo (#32 rev45).
                row["status"] = "FAIL"
                row["exit"] = 1
                row["output"] = (
                    f"batch is read-only: command references the target repository "
                    f"absolute path {repo_root}; use relative paths inside the matrix"
                )
            else:
                try:
                    adapter = adapter_factory(entry.adapter)
                    code, output = adapter(
                        entry.cmd,
                        cwd=workdir,
                        timeout=entry.timeout or DEFAULT_TIMEOUT,
                        max_output=None,
                    )
                    row["exit"] = code
                    row["output"] = str(output or "")
                    row["status"] = "PASS" if code == 0 else "FAIL"
                except Exception as exc:  # noqa: BLE001 - never silently skip a broken env
                    row["status"] = "FAIL"
                    row["exit"] = 1
                    row["output"] = f"{type(exc).__name__}: {exc}"
            artifact = archive_artifact(out, f"{entry.id}.log", row["output"])
            row["artifact"] = artifact["path"]
            counts[row["status"]] += 1
            results.append(row)
    payload = {
        "batch_id": matrix.batch_id,
        "repo": matrix.repo,
        "counts": counts,
        "exit_code": 1 if counts["FAIL"] else 0,
        "results": results,
    }
    (out / "matrix.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (out / "summary.md").write_text(_markdown_summary(payload), encoding="utf-8")
    return payload


#: Adapters safe to run inside verify's isolated sandbox (no live editor).
_SANDBOX_SAFE_ADAPTERS = frozenset({"shell", "godot-headless", "playwright", "unity-batchmode"})


def export_task(matrix_result: dict, entry_id: str, *, out_path: str | Path) -> dict:
    """Turn one FAIL/PASS entry into a ``bugfix-loop run`` task file."""
    matches = [row for row in matrix_result.get("results", []) if row["id"] == entry_id]
    if not matches:
        raise ValueError(f"entry {entry_id!r} not found in batch result")
    row = matches[0]
    if row["status"] == "SKIP":
        raise ValueError(f"entry {entry_id!r} was skipped, nothing to export")
    adapter = row.get("adapter") or "shell"
    bug = row.get("bug") or f"batch entry {entry_id} failed (status={row['status']})"
    if adapter not in _SANDBOX_SAFE_ADAPTERS:
        bug += (
            f"\n[batch] original adapter={adapter!r} requires a live editor "
            "and is not used inside verify's isolated sandbox; "
            f"original command: {row['cmd']}"

 succeeded in 439ms:
E:\_Proj\LangGraphProj\loop-graph-core\src\loop_graph_core\subscription.py
class OpenCodeServerLLM:
    """`ChatLLM` 实锟街ｏ拷锟斤拷录锟斤拷证 锟斤拷 锟斤拷锟斤拷 server 锟斤拷锟缴端碉拷 锟斤拷 锟侥憋拷锟斤拷

    锟斤拷锟斤拷锟斤拷锟斤拷锟饺笔★拷锟?`env` 锟斤拷 `os.environ` 锟斤拷取锟斤拷锟斤拷

    - `base_url`锟斤拷server 锟斤拷址锟斤拷锟斤拷 `http://127.0.0.1:4096`锟斤拷锟斤拷锟斤拷式锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷
      `LOOP_OPENCODE_SERVER_URL`锟斤拷缺省为锟斤拷 锟斤拷 锟斤拷 CLI 锟斤拷锟阶★拷
    - `model`锟斤拷`ModelRef` 锟斤拷 `provider/model[#variant]` 锟街凤拷锟斤拷锟斤拷缺省锟斤拷
      `LOOP_OPENCODE_MODEL`锟斤拷锟斤拷缺省锟津不达拷 model 锟街段ｏ拷锟斤拷 server 默锟斤拷模锟酵ｏ拷锟斤拷
    - `timeout`锟斤拷锟斤拷锟斤拷时锟斤拷锟诫）锟斤拷锟斤拷锟斤拷缺省值 `60` 时锟斤拷锟斤拷 `LOOP_OPENCODE_TIMEOUT`
      锟斤拷锟角ｏ拷锟斤拷式锟斤拷锟斤拷锟斤拷锟斤拷值时锟皆诧拷锟斤拷为准锟斤拷
    - `headers`锟斤拷锟斤拷锟斤拷 HTTP 头锟斤拷只锟斤拷 HTTP 通锟斤拷锟斤拷效锟斤拷锟斤拷
    - `env`锟斤拷锟斤拷取锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷映锟戒（缺省 `os.environ`锟斤拷锟斤拷锟皆匡拷注锟诫）锟斤拷
    - `login_provider`锟斤拷锟斤拷录锟斤拷锟斤拷 provider锟斤拷缺省 `opencode-go`锟斤拷`None` 锟斤拷锟斤拷锟斤拷椋╋拷锟?
    - `backends`锟斤拷锟斤拷录锟斤拷源锟斤拷耍锟酵革拷锟斤拷锟?`require_provider_login`锟斤拷锟斤拷
    - `transport`锟斤拷HTTP 锟斤拷锟斤拷注锟斤拷 `(url, body) -> bytes`锟斤拷锟斤拷锟斤拷锟矫ｏ拷锟斤拷锟斤拷锟斤拷 urllib锟斤拷锟斤拷
    """

    name = PROVIDER_NAME

    def __init__(
        self,
        *,
        base_url: str | None = None,
        model: str | ModelRef | None = None,
        timeout: float = DEFAULT_TIMEOUT_S,
        headers: Mapping[str, str] | None = None,
        env: Mapping[str, str] | None = None,
        login_provider: str | None = DEFAULT_LOGIN_PROVIDER,
        backends: Sequence[LoginBackend] | None = None,
        transport: Callable[[str, bytes], bytes] | None = None,
    ) -> None:
        self._env: Mapping[str, str] = os.environ if env is None else env
        resolved_url = base_url if base_url else _env_value(self._env, ENV_SERVER_URL)
        self.base_url: str | None = resolved_url.rstrip("/") if resolved_url else None
        model_value = model if model is not None else _env_value(self._env, ENV_MODEL)
        self.model: ModelRef | None = None
        if model_value is not None and str(model_value).strip():
            self.model = model_value if isinstance(model_value, ModelRef) else ModelRef.parse(model_value)
        env_timeout = _env_value(self._env, ENV_TIMEOUT)
        self.timeout = _positive_timeout(
            timeout, env_timeout if timeout == DEFAULT_TIMEOUT_S else None
        )
        self._headers = dict(headers or {})
        self.login_provider = login_provider
        self._backends = None if backends is None else list(backends)
        self._transport = transport
        # 锟斤拷录锟斤拷榛猴拷锟斤拷曰锟斤拷锟街革拷锟轿拷锟斤拷锟絪elf._env 锟斤拷锟斤拷指锟斤拷杀锟斤拷 os.environ锟斤拷M7锟斤拷锟斤拷
        self._login_fingerprint: tuple[tuple[str, str], ...] | None = None

    @property
    def endpoint(self) -> str | None:
        """HTTP 锟斤拷锟缴端点；`base_url` 缺省时为 None锟斤拷锟斤拷时锟斤拷 CLI锟斤拷锟斤拷"""
        return None if self.base_url is None else f"{self.base_url}{GENERATE_PATH}"

    def complete(self, system: str, user: str, *, json_mode: bool = False) -> str:
        """锟斤拷锟斤拷一锟斤拷锟侥憋拷锟斤拷锟斤拷锟斤拷证锟斤拷录锟斤拷锟劫帮拷通锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷 `{data:{text}}`锟斤拷"""
        self._require_login()
        payload: dict[str, object] = {"prompt": _build_prompt(system, user, json_mode=json_mode)}
        if self.model is not None:
            payload["model"] = self.model.to_payload()
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        raw = self._post_http(body) if self.base_url is not None else self._post_cli(body)
        return _decode_text(raw)

    def _require_login(self) -> None:
        """锟斤拷录锟脚硷拷锟斤拷未锟斤拷录锟斤拷 `ProviderLoginError`锟斤拷锟节凤拷锟斤拷锟斤拷 / 锟斤拷锟接斤拷锟斤拷之前锟斤拷锟斤拷

        锟缴癸拷锟斤拷锟斤拷锟?*锟斤拷锟斤拷指锟斤拷**锟斤拷锟芥（G09/M7锟斤拷锟斤拷同一锟斤拷锟斤拷锟斤拷锟截革拷探锟解；`self._env` 指锟斤拷
        `os.environ` 锟斤拷锟斤拷梅锟斤拷薷锟斤拷锟?env 时锟斤拷指锟狡变化锟斤拷锟斤拷锟铰硷拷椤Ｊэ拷懿锟斤拷锟斤拷妗?
        """
        if self.login_provider is None:
            return
        fingerprint = _env_fingerprint(self._env)
        if self._login_fingerprint == fingerprint:
            return
        require_provider_login(self.login_provider, self._env, backends=self._backends)
        self._login_fingerprint = fingerprint

    def _request_headers(self) -> dict[str, str]:
        """锟较诧拷锟斤拷锟斤拷头锟斤拷同锟斤拷锟斤拷锟斤拷小写锟斤拷锟斤拷锟叫ｏ拷锟斤拷锟斤拷缺省值锟斤拷锟斤拷锟解发锟斤拷锟截革拷头锟斤拷"""
        merged: dict[str, str] = {"Content-Type": "application/json"}
        for name, value in self._headers.items():
            for existing in [key for key in merged if key.lower() == name.lower()]:
                del merged[existing]
            merged[name] = value
        return merged

    def _post_http(self, body: bytes) -> bytes:
        """HTTP 通锟斤拷锟斤拷注锟斤拷锟?transport 锟斤拷锟饺ｏ拷锟斤拷锟斤拷 urllib锟斤拷锟斤拷锟斤拷锟斤拷票锟斤拷锟斤拷唷?

        - 锟斤拷锟斤拷锟皆讹拷锟截讹拷锟斤拷`_NoRedirect`锟斤拷锟斤拷3xx 锟斤拷为锟杰控达拷锟襟，撅拷锟斤拷锟斤拷锟斤拷址锟截放ｏ拷
        - 锟斤拷锟斤拷锟斤拷也锟节憋拷锟斤拷锟斤拷围锟节ｏ拷锟角凤拷 URL / 锟斤拷锟斤拷头锟饺讹拷映锟斤拷为锟斤拷锟矫达拷锟斤拷
        - 锟斤拷锟斤拷锟解部锟届常锟斤拷锟斤拷锟斤拷锟斤拷锟睫筹拷锟斤拷锟斤拷锟斤拷 `from None` 锟叫讹拷原始锟届常锟斤拷锟斤拷
        """
        url = self.endpoint
        assert url is not None  # 只锟斤拷 base_url 锟角匡拷时锟斤拷锟斤拷
        if self._transport is not None:
            try:
                raw = self._transport(url, body)
            except urllib.error.HTTPError as exc:
                raise _http_error(exc, model=self.model) from None
            except LLMError:
                raise
            except (OSError, http.client.HTTPException) as exc:
                # URLError / 锟斤拷时 / 锟斤拷锟斤拷锟斤拷锟矫讹拷锟斤拷 OSError 锟斤拷锟洁。
                reason = getattr(exc, "reason", exc)
                raise LLMTransientError(
                    f"{PROVIDER_NAME}: 锟斤拷锟斤拷失锟杰ｏ拷{_excerpt(str(reason))}", provider=PROVIDER_NAME
                ) from None
            return _check_size(raw)
        opener = urllib.request.build_opener(_NoRedirect)
        try:
            request = urllib.request.Request(
                url, data=body, headers=self._request_headers(), method="POST"
            )
            with opener.open(request, timeout=self.timeout) as response:
                raw = response.read(MAX_RESPONSE_BYTES + 1)
        except urllib.error.HTTPError as exc:
            raise _http_error(exc, model=self.model) from None
        except http.client.InvalidURL as exc:
            raise LLMPermanentError(
                f"{PROVIDER_NAME}: 锟角凤拷 URL锟斤拷{_excerpt(str(exc))}", provider=PROVIDER_NAME
            ) from None
        except ValueError as exc:
            raise LLMPermanentError(
                f"{PROVIDER_NAME}: 锟斤拷锟斤拷锟斤拷锟矫非凤拷锟斤拷{_excerpt(str(exc))}", provider=PROVIDER_NAME
            ) from None
        except (OSError, http.client.HTTPException) as exc:
            reason = getattr(exc, "reason", exc)
            raise LLMTransientError(
                f"{PROVIDER_NAME}: 锟斤拷锟斤拷失锟杰ｏ拷{_excerpt(str(reason))}", provider=PROVIDER_NAME
            ) from None
        return _check_size(raw)

    def _post_cli(self, body: bytes) -> bytes:
        """CLI 锟斤拷锟阶ｏ拷`opencode api post <path> --data <json>`锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟街わ拷锟?

        JSON 锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟?/ PowerShell 锟斤拷片时锟斤拷锟斤拷锟斤拷前锟杰撅拷锟斤拷
        锟斤拷锟斤拷锟藉经 argv 锟斤拷锟捷ｏ拷CLI 只锟结供 `--data`锟斤拷锟斤拷锟斤拷锟斤拷 `CLI_BODY_LIMIT` 直锟接拒撅拷锟斤拷
        锟斤拷示锟斤拷锟斤拷 HTTP 通锟斤拷锟斤拷G09锟斤拷锟斤拷锟接斤拷锟斤拷锟竭癸拷锟斤拷锟斤拷锟杰匡拷执锟斤拷锟斤拷锟斤拷锟杰斤拷止时锟戒、锟叫斤拷锟斤拷锟斤拷锟?
        锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷S01/G08锟斤拷锟斤拷锟斤拷锟斤拷锟剿筹拷锟斤拷 stderr 锟斤拷锟斤拷锟斤拷锟斤拷瞬时锟斤拷锟斤拷锟矫ｏ拷G09锟斤拷锟斤拷
        """
        try:
            command = _opencode_command(self._env)
        except LoginBackendError as exc:
            raise LLMPermanentError(f"{PROVIDER_NAME}: {exc}", provider=PROVIDER_NAME) from None
        interpreter = _command_interpreter(command)
        if interpreter is not None:
            raise LLMPermanentError(
                f"{PROVIDER_NAME}: 锟杰撅拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟絳interpreter}锟斤拷锟斤拷锟斤拷 JSON锟斤拷"
                "锟斤拷锟斤拷锟?HTTP 通锟斤拷锟斤拷LOOP_OPENCODE_SERVER_URL锟斤拷锟斤拷锟斤拷锟?OPENCODE_BIN 指锟斤拷原锟斤拷 .exe锟斤拷",
                provider=PROVIDER_NAME,
            )
        text = body.decode("utf-8")
        if len(text) > CLI_BODY_LIMIT:
            raise LLMPermanentError(
                f"{PROVIDER_NAME}: 锟斤拷锟斤拷锟斤拷 {len(text)} 锟街凤拷锟斤拷锟斤拷 CLI 通锟斤拷锟斤拷锟斤拷 {CLI_BODY_LIMIT}锟斤拷"
                "锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷 HTTP 通锟斤拷锟斤拷LOOP_OPENCODE_SERVER_URL锟斤拷锟斤拷",
                provider=PROVIDER_NAME,
            )
        command += ["api", "post", GENERATE_PATH, "--data", text]
        # 锟斤拷态 body 锟斤拷锟斤拷只锟角达拷筛锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟叫ｏ拷锟斤拷锟斤拷执锟斤拷锟侥硷拷锟斤拷锟斤拷锟斤拷锟揭惨拷锟阶∑教拷锟斤拷蓿锟組6锟斤拷锟斤拷
        line_length = len(subprocess.list2cmdline([str(part) for part in command]))
        if line_length > MAX_COMMAND_LINE_CHARS:
            raise LLMPermanentError(
                f"{PROVIDER_NAME}: 锟斤拷锟斤拷锟斤拷 {line_length} 锟街凤拷锟斤拷锟斤拷锟斤拷平台锟斤拷全锟斤拷锟斤拷 "
                f"{MAX_COMMAND_LINE_CHARS}锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷 HTTP 通锟斤拷锟斤拷LOOP_OPENCODE_SERVER_URL锟斤拷锟斤拷",
                provider=PROVIDER_NAME,
            )
        try:
            result = run_process(
                command,
                # G10锟斤拷env 锟角革拷锟斤拷锟筋，锟接斤拷锟教伙拷锟斤拷 = os.environ 锟斤拷 env锟斤拷
                env={**os.environ, **self._env},
                timeout=self.timeout,
                max_output=MAX_RESPONSE_BYTES,
                merge_stderr=False,
            )
        except OSError as exc:
            raise LLMPermanentError(
                f"{PROVIDER_NAME}: 锟睫凤拷锟斤拷锟斤拷 OpenCode CLI锟斤拷{_excerpt(str(exc))}",
                provider=PROVIDER_NAME,
            ) from None
        if result.timed_out:
            # 锟斤拷锟斤拷未确锟较成癸拷锟斤拷锟斤拷锟斤拷锟斤拷芸卮锟斤拷锟剿碉拷锟斤拷锟斤拷锟斤拷锟斤拷锟街伙拷锟斤拷鸨ǜ锟斤拷锟绞碉拷锟斤拷锟?
            note = "" if result.cleanup_ok else "锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷未确锟较成癸拷锟斤拷锟斤拷锟斤拷锟叫诧拷锟斤拷锟斤拷锟教ｏ拷"
            raise LLMTransientError(
                f"{PROVIDER_NAME}: `opencode api` 锟斤拷时锟斤拷{self.timeout:g}s锟斤拷{note}",
                provider=PROVIDER_NAME,
            )
        if result.returncode != 0:
            stderr_text = result.stderr or result.output
            # CLI 没锟斤拷锟饺讹拷锟斤拷锟剿筹拷锟斤拷锟斤拷约锟斤拷锟斤拷 stderr 锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟街分ｏ拷锟斤拷锟洁按锟斤拷锟矫达拷锟斤拷G09锟斤拷锟斤拷
            transient = _cli_error_is_transient(stderr_text)
            error = LLMTransientError if transient else LLMPermanentError
            raise error(
                f"{PROVIDER_NAME}: `opencode api post` 失锟杰ｏ拷锟剿筹拷锟斤拷 {result.returncode}锟斤拷锟斤拷"
                f"{_excerpt(stderr_text)}",
                provider=PROVIDER_NAME,
            )
        return result.output.encode("utf-8")


exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "run_task|artifacts_dir|repo_path" src/bugfix_loop/runner.py src/bugfix_loop/task.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'python -B -c "import inspect, loop_graph_core.subscription as s; print(inspect.getsource(s._http_error))"' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n \"MODEL_ALIASES|DEFAULT_MODEL_MARKERS|_opencode_model\\(|opencode_model_hint|_extract_experiment|matrix_path|repro_experiment|def escalate\" src/bugfix_loop/llm.py src/bugfix_loop/nodes.py src/bugfix_loop/state.py tests/test_issue31_followup.py" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 218ms:
src/bugfix_loop/runner.py:38:from .tools import patch_unavailable_reason, safe_repo_path
src/bugfix_loop/runner.py:580:# ``run_task`` / ``resume`` stay local instead of using ``session.run_thread``
src/bugfix_loop/runner.py:599:def run_task(
src/bugfix_loop/runner.py:633:    artifacts_dir = thread_dir(home, thread_id)
src/bugfix_loop/runner.py:636:        if artifacts_dir.exists() and any(
src/bugfix_loop/runner.py:637:            child.name != LOCK_FILENAME for child in artifacts_dir.iterdir()
src/bugfix_loop/runner.py:640:                f"thread directory already exists and is not empty: {artifacts_dir}; "
src/bugfix_loop/runner.py:643:        artifacts_dir.mkdir(parents=True, exist_ok=True)
src/bugfix_loop/runner.py:650:            "artifacts_dir": str(artifacts_dir),
src/bugfix_loop/runner.py:711:        state["artifacts_dir"] = str(thread_dir(home, thread_id))
src/bugfix_loop/runner.py:913:        safe_repo_path(str(repo), rel)

 succeeded in 242ms:
src/bugfix_loop/state.py:125:    repro_experiment: dict         # optional executable A/B/C discrimination matrix
tests/test_issue31_followup.py:32:                self.assertEqual(llm_mod._opencode_model(), expected)
tests/test_issue31_followup.py:40:                    llm_mod._opencode_model()
tests/test_issue31_followup.py:45:        self.assertIn("opencode service restart", llm_mod.opencode_model_hint(err))
tests/test_issue31_followup.py:46:        self.assertIn("BUGFIX_LLM_MODEL=default", llm_mod.opencode_model_hint(err))
tests/test_issue31_followup.py:47:        self.assertEqual(llm_mod.opencode_model_hint("some unrelated error"), "some unrelated error")
tests/test_issue31_followup.py:59:    def test_extract_experiment_requires_commands(self):
tests/test_issue31_followup.py:60:        self.assertIsNone(nodes._extract_experiment("plain text reproduction"))
tests/test_issue31_followup.py:61:        self.assertIsNone(nodes._extract_experiment('{"experiment": {}}'))
tests/test_issue31_followup.py:62:        parsed = nodes._extract_experiment(
tests/test_issue31_followup.py:94:        experiment = result["repro_experiment"]
tests/test_issue31_followup.py:95:        matrix_path = Path(experiment["matrix_path"])
tests/test_issue31_followup.py:96:        self.assertTrue(matrix_path.is_file())
tests/test_issue31_followup.py:97:        matrix = BatchMatrix.from_file(matrix_path)
tests/test_issue31_followup.py:110:                "repro_experiment": experiment,
src/bugfix_loop/nodes.py:314:def _extract_experiment(text: str) -> dict | None:
src/bugfix_loop/nodes.py:369:    experiment = _extract_experiment(text)
src/bugfix_loop/nodes.py:370:    matrix_path = None
src/bugfix_loop/nodes.py:372:        matrix_path = _write_artifact(
src/bugfix_loop/nodes.py:386:        out["repro_experiment"] = {
src/bugfix_loop/nodes.py:389:            "matrix_path": matrix_path,
src/bugfix_loop/nodes.py:825:def escalate(state: BugFixState) -> dict:
src/bugfix_loop/nodes.py:830:    experiment = state.get("repro_experiment") or {}
src/bugfix_loop/nodes.py:832:    if experiment.get("matrix_path"):
src/bugfix_loop/nodes.py:835:            f"`bugfix-loop batch --matrix {experiment['matrix_path']}`\n"
src/bugfix_loop/llm.py:193:MODEL_ALIASES = {
src/bugfix_loop/llm.py:200:DEFAULT_MODEL_MARKERS = frozenset({"default", "auto", "server-default"})
src/bugfix_loop/llm.py:203:def _opencode_model() -> str:
src/bugfix_loop/llm.py:211:    if override.lower() in DEFAULT_MODEL_MARKERS:
src/bugfix_loop/llm.py:213:    if override in MODEL_ALIASES:
src/bugfix_loop/llm.py:214:        return MODEL_ALIASES[override]
src/bugfix_loop/llm.py:219:                f"({', '.join(sorted(MODEL_ALIASES))}), or 'default': got {override!r}"
src/bugfix_loop/llm.py:230:def opencode_model_hint(message: str) -> str:
src/bugfix_loop/llm.py:277:            model=_opencode_model() or None,

 succeeded in 375ms:
def _http_error(error: urllib.error.HTTPError, *, model: ModelRef | None = None) -> LLMError:
    """锟斤拷 `HTTPError` 映锟斤拷锟斤拷锟狡的达拷锟斤拷锟洁，锟斤拷锟斤拷锟斤拷锟斤拷锟睫筹拷锟斤拷锟斤拷应摘要锟斤拷

    锟斤拷取锟斤拷锟节憋拷展示锟斤拷锟睫匡拷 4 锟斤拷锟斤拷锟斤拷锟斤拷锟斤拷锟劫截断ｏ拷锟斤拷锟斤拷锟斤拷钥锟节截断边界被锟叫筹拷前缀锟斤拷
    404 锟斤拷锟斤拷锟斤拷锟侥ｏ拷锟?ref锟斤拷锟睫筹拷锟斤拷锟斤拷锟脚查建锟介：锟剿碉拷缺失锟斤拷模锟酵诧拷锟斤拷锟节讹拷锟斤拷 404锟斤拷
    """
    status = error.code
    try:
        excerpt = error.read(ERROR_EXCERPT_LIMIT * 4).decode("utf-8", "replace")
    except Exception:  # noqa: BLE001 - 摘要只锟斤拷锟斤拷希锟斤拷锟绞э拷懿锟斤拷谋锟斤拷锟斤拷锟斤拷锟?
        excerpt = ""
    finally:
        error.close()
    message = f"{PROVIDER_NAME}: HTTP {status}: {_excerpt(excerpt)}"
    error_cls = _status_error_class(status)
    if status == 404:
        message += "锟斤拷" + _not_found_hint(model)
    elif error_cls is LLMPermanentError:
        message += VERSION_GUARD_HINT
    return error_cls(message, provider=PROVIDER_NAME, status=status)


exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/runner.py | Select-Object -Skip 599 -First 90' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 242ms:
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



codex
鎴戠‘璁や簡 `BatchMatrix.from_file` 鎺ュ彈褰撳墠瀛楁缁撴瀯锛屼笖 `route_verify` 浠嶅彧鐪嬪師鏈夐獙璇佺粨鏋溿€傚彂鐜颁袱澶勪細璁╃湡瀹炵殑 repro 杈撳嚭琚紡瑙ｆ瀽锛屼互鍙婁竴澶勭煩闃垫墽琛屾椂鍙兘鎸囧悜閿欎粨搴擄紱鎴戝啀瀹氬ソ琛屽彿鍚庣粰 verdict銆?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "def test_|assertRaises|assertEqual|BatchMatrix.from_file|expected|repo" tests/test_issue31_followup.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n \"override =|if override.lower|if override in MODEL_ALIASES|if override:|def opencode_model_hint|if \\\"ModelNotFoundError\\\"|if \\\"opencode-server\\\"\" src/bugfix_loop/llm.py" in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n \"def _extract_experiment|candidate =|candidate.startswith|end =|experiment =|commands =|expected|batch_id|repo|entries|def repro|matrix_path|repro_experiment|def route_verify|if state.get\\(\\\"verify_ok\\\"\\)\" src/bugfix_loop/nodes.py" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 254ms:
21:    def test_aliases_and_default_marker(self):
22:        for raw, expected in (
32:                self.assertEqual(llm_mod._opencode_model(), expected)
34:    def test_malformed_explicit_model_fails_loudly(self):
39:                with self.assertRaises(ValueError) as ctx:
43:    def test_hint_only_for_opencode_model_errors(self):
47:        self.assertEqual(llm_mod.opencode_model_hint("some unrelated error"), "some unrelated error")
59:    def test_extract_experiment_requires_commands(self):
64:            '"treatment_cmd": "echo B", "expected": "A fails, B passes"}}\n```'
66:        self.assertEqual(parsed["commands"]["baseline_cmd"], "echo A")
67:        self.assertEqual(parsed["expected"], "A fails, B passes")
68:        self.assertEqual(len(parsed["matrix"]["entries"]), 2)
70:    def test_repro_writes_executable_matrix_and_escalate_links_it(self):
80:                            "expected": "A/C fail, B passes",
97:        matrix = BatchMatrix.from_file(matrix_path)
98:        self.assertEqual(
113:        self.assertIn("bugfix-loop batch --matrix", escalation["report"])
114:        self.assertIn("A/C fail, B passes", escalation["report"])

 exited 1 in 258ms:
rg: regex parse error:
    (?:override =|if override.lower|if override in MODEL_ALIASES|if override:|def opencode_model_hint|if \)
    ^
error: unclosed group

 exited 1 in 245ms:
rg: regex parse error:
    (?:def _extract_experiment|candidate =|candidate.startswith|end =|experiment =|commands =|expected|batch_id|repo|entries|def repro|matrix_path|repro_experiment|def route_verify|if state.get\(\)
    ^
error: unclosed group

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "_extract_experiment|candidate|experiment|commands|expected|batch_id|repo|entries|matrix_path|repro_experiment|route_verify|verify_ok" src/bugfix_loop/nodes.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "MODEL_ALIASES|DEFAULT_MODEL|_opencode_model|opencode_model_hint|_extract_experiment|matrix|repo|repro_experiment" tests/test_issue31_followup.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "MODEL_ALIASES|DEFAULT_MODEL|_opencode_model|opencode_model_hint|override" src/bugfix_loop/llm.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 247ms:
4:delta it produced.  Nodes never raise for expected failures; they record the
23:    grep_repo,
29:    repo_sandbox,
31:    safe_repo_path,
42:#: reports must not become "context": they carry earlier inventions forward.
128:    if not state.get("repo"):
129:        problems.append("missing 'repo' path")
132:    repo = str(Path(state["repo"]).expanduser())
134:        "repo": repo,
138:        "log": [f"intake: task={state.get('task_id', '?')} repo={repo}"],
145:        "[classify] You triage game-client bug reports. "
166:def _test_command_targets(test_cmd: str, repo: str) -> set[str]:
191:            resolved = safe_repo_path(repo, normalized)
195:            rel = resolved.relative_to(Path(repo).expanduser().resolve()).as_posix()
234:    repo = state.get("repo", ".")
238:        hits.extend(grep_repo(repo, kw, limit=10))
252:    # only when the repo has no source hit at all.
259:            path = safe_repo_path(repo, rel)
287:        "[locate] You localise bugs in a repository. "
314:def _extract_experiment(text: str) -> dict | None:
315:    """Parse an optional structured A/B/C discriminating experiment from repro."""
316:    candidate = str(text or "").strip()
317:    if candidate.startswith("```"):
318:        end = candidate.rfind("```")
320:            candidate = candidate[3:end].strip()
321:            if candidate.lower().startswith("json"):
322:                candidate = candidate[4:].strip()
324:        data = json.loads(candidate)
329:    experiment = data.get("experiment")
330:    if not isinstance(experiment, dict):
332:    commands = {
333:        key: experiment.get(key)
335:        if isinstance(experiment.get(key), str) and experiment[key].strip()
337:    if not commands:
340:        "commands": commands,
341:        "expected": str(experiment.get("expected") or ""),
343:            "batch_id": "repro-discrimination",
344:            "repo": ".",
345:            "entries": [
347:                for key, cmd in commands.items()
359:        "also include a JSON object with an 'experiment' key giving "
360:        "baseline_cmd / treatment_cmd / control_cmd and expected outcomes "
369:    experiment = _extract_experiment(text)
370:    matrix_path = None
371:    if experiment is not None:
372:        matrix_path = _write_artifact(
375:            json.dumps(experiment["matrix"], ensure_ascii=False, indent=2) + "\n",
382:            + (" + discriminating experiment" if experiment else "")
385:    if experiment is not None:
386:        out["repro_experiment"] = {
387:            "commands": experiment["commands"],
388:            "expected": experiment["expected"],
389:            "matrix_path": matrix_path,
398:        "Only modify files that exist in the repository; never invent paths. "
444:    The real repository is never touched: it is copied with
445:    :func:`~bugfix_loop.tools.repo_sandbox`, the defect test must fail on the
448:    repo = state.get("repo") or None
479:                    "report"
488:    if not repo or not patch.strip():
490:            "verify_ok": False,
492:            "verify_output": "nothing to verify: repo or patch is empty",
494:            "log": ["verify: skipped (empty repo or patch)"],
501:            "verify_ok": False,
510:    protected = _test_command_targets(test_cmd, repo)
519:            "verify_ok": False,
535:            "verify_ok": False,
545:    repo_path = str(Path(repo).expanduser().resolve())
546:    if not Path(repo_path).is_dir():
548:            "verify_ok": False,
550:            "verify_output": f"repository is not a directory: {repo}",
552:            "log": [f"verify: repository is not a directory: {repo}"],
556:        with repo_sandbox(
557:            repo_path, extra_ignores=tuple(state.get("ignore") or ())
569:                safe_repo_path(sandbox_str, rel)
575:                # Rename/copy metadata paths are already repo-relative (no -p1).
597:                    candidates = []
600:                            candidates.append(path.relative_to(sandbox_str).as_posix())
601:                            if len(candidates) >= 3:
604:                        f" (did you mean: {', '.join(candidates)})"
605:                        if candidates
611:                    "verify_ok": False,
626:                    "verify_ok": False,
640:                    "verify_ok": False,
657:                    "verify_ok": False,
676:                        "verify_ok": False,
713:                "verify_ok": ok,
722:        # product defect, so the escalation report can say so.
724:            "verify_ok": False,
733:            "verify_ok": False,
737:            "log": [f"verify: unsafe or unreadable patch/repo: {exc}"],
742:def route_verify(state: BugFixState) -> str:
743:    if state.get("verify_ok"):
792:    report = "\n".join(
794:            f"# Bugfix report: {state.get('task_id', '?')}",
798:            f"- verify: {'ok' if state.get('verify_ok') else 'failed'}",
804:    artifact = _write_artifact(state, "report.md", report)
808:        "report": report,
814:#: Human labels for ``verify_kind`` in the escalation report.
830:    experiment = state.get("repro_experiment") or {}
831:    experiment_line = ""
832:    if experiment.get("matrix_path"):
833:        experiment_line = (
834:            f"\n- discriminating experiment: "
835:            f"`bugfix-loop batch --matrix {experiment['matrix_path']}`\n"
836:            f"- expected: {experiment.get('expected', '')}\n"
838:    report = (
846:        f"{experiment_line}"
848:    artifact = _write_artifact(state, "escalation.md", report)
853:        "report": report,

 succeeded in 246ms:
32:                self.assertEqual(llm_mod._opencode_model(), expected)
40:                    llm_mod._opencode_model()
43:    def test_hint_only_for_opencode_model_errors(self):
45:        self.assertIn("opencode service restart", llm_mod.opencode_model_hint(err))
46:        self.assertIn("BUGFIX_LLM_MODEL=default", llm_mod.opencode_model_hint(err))
47:        self.assertEqual(llm_mod.opencode_model_hint("some unrelated error"), "some unrelated error")
59:    def test_extract_experiment_requires_commands(self):
60:        self.assertIsNone(nodes._extract_experiment("plain text reproduction"))
61:        self.assertIsNone(nodes._extract_experiment('{"experiment": {}}'))
62:        parsed = nodes._extract_experiment(
68:        self.assertEqual(len(parsed["matrix"]["entries"]), 2)
70:    def test_repro_writes_executable_matrix_and_escalate_links_it(self):
94:        experiment = result["repro_experiment"]
95:        matrix_path = Path(experiment["matrix_path"])
96:        self.assertTrue(matrix_path.is_file())
97:        matrix = BatchMatrix.from_file(matrix_path)
99:            [entry.id for entry in matrix.entries], ["baseline", "treatment", "control"]
110:                "repro_experiment": experiment,
113:        self.assertIn("bugfix-loop batch --matrix", escalation["report"])
114:        self.assertIn("A/C fail, B passes", escalation["report"])

 succeeded in 258ms:
193:MODEL_ALIASES = {
200:DEFAULT_MODEL_MARKERS = frozenset({"default", "auto", "server-default"})
203:def _opencode_model() -> str:
208:    model (#31 item 5). An empty override keeps the historical config fallback.
210:    override = (os.environ.get(f"{ENV_PREFIX}_MODEL") or "").strip()
211:    if override.lower() in DEFAULT_MODEL_MARKERS:
213:    if override in MODEL_ALIASES:
214:        return MODEL_ALIASES[override]
215:    if override:
216:        if override.count("/") != 1 or any(not part.strip() for part in override.split("/")):
219:                f"({', '.join(sorted(MODEL_ALIASES))}), or 'default': got {override!r}"
221:        return override
230:def opencode_model_hint(message: str) -> str:
277:            model=_opencode_model() or None,

codex
VERDICT: adjust

## MUST_FIX

- [nodes.py](E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/nodes.py:316)锛氬彧鍦ㄦ暣娈靛洖澶嶄互 fence 寮€澶存椂灏濊瘯瑙ｆ瀽锛岃€屼笖鎶婇涓?fence 鍒版渶鍚庝竴涓?fence 涔嬮棿鐨勫唴瀹规暣浣撲氦缁?JSON 瑙ｆ瀽銆傚父瑙佺殑鈥渞epro 浠ｇ爜鍧?+ 鍚庣画 fenced JSON鈥濇垨鈥滆鏄庢枃瀛?+ fenced JSON鈥濅細琚紡鎺夛紝鍥犺€屼笉鐢熸垚鐭╅樀銆傚彲璇佷吉杈撳叆锛氬厛缁欎竴娈?repro锛屽啀闄?` ```json ` 鍖呰９鐨勬湁鏁?experiment锛涘綋鍓嶆彁鍙栫粨鏋滀负 `None`銆傝繚鍙嶅垽鎹?3銆?
- [nodes.py](E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/nodes.py:332)锛氱洰鍓嶅彧瑕佹眰鑷冲皯涓€涓懡浠わ紝`expected` 缂哄け鏃朵篃浼氱敓鎴?experiment锛涘崟鐙竴涓?`baseline_cmd` 灏变細鐢熸垚鍗曢」鐭╅樀骞跺湪鎶ュ憡涓暀涓嬬┖ expected銆傝繖鏍风殑鐭╅樀涓嶈兘鍋氬尯鍒嗗疄楠屻€傚彲璇佷吉杈撳叆锛氫粎鎻愪緵 `baseline_cmd`銆佷笉鎻愪緵 expected锛涘綋鍓嶄粛浼氫骇鍑虹煩闃点€傝嚦灏戝簲瑕佹眰 baseline銆乼reatment 鍜岄潪绌?expected銆?
- [nodes.py](E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/nodes.py:344)锛氱煩闃靛浐瀹氬啓鍏?`"repo": "."`锛屾病鏈夌粦瀹氳繍琛屼换鍔＄殑浠撳簱銆備换鍔＄殑 `repo` 涓庢墽琛?`bugfix-loop batch` 鏃剁殑褰撳墠鐩綍涓嶅悓鏃讹紝鍛戒护浼氬湪閿欒浠撳簱涓婇獙璇併€傚彲璇佷吉鏂瑰紡锛氱敤涓€涓笉鍚屼簬褰撳墠鐩綍鐨?`repo` 杩愯浠诲姟锛屽啀鎵ц鎶ュ憡涓殑 batch 鍛戒护锛屾鏌ョ煩闃垫槸鍚︿粛鎸囧悜浠诲姟浠撳簱銆?
## OPTIONAL

- [test_issue31_followup.py](E:/_Proj/LangGraphProj/bugfix-loop/tests/test_issue31_followup.py:21)锛氬綋鍓嶆病鏈夎鐩栫┖ `BUGFIX_LLM_MODEL` 鏃剁户缁鍙?OpenCode config 鐨勫洖褰掓祴璇曪紱浠ｇ爜璺緞鐪嬭捣鏉ヤ繚鐣欎簡鏃?fallback銆?- [test_issue31_followup.py](E:/_Proj/LangGraphProj/bugfix-loop/tests/test_issue31_followup.py:43)锛歨int 娴嬭瘯鍙鐩栦簡鏅€氭棤鍏抽敊璇紝寤鸿琛ヤ笂鈥滈潪 OpenCode 鐨?404 / ModelNotFoundError 涓嶅姞鎻愮ず鈥濊礋渚嬨€?- [test_issue31_followup.py](E:/_Proj/LangGraphProj/bugfix-loop/tests/test_issue31_followup.py:59)锛氭櫘閫氭枃鏈彧娴嬩簡鎻愬彇 helper锛涘彲鍐嶆祴 `repro()` 鏈韩涓嶅啓鐭╅樀 artifact銆?
## NOTES

- `route_verify` 浠嶅彧鏍规嵁鏃㈡湁 verify 鐘舵€佽矾鐢憋紝repro experiment 娌℃湁杩涘叆 verify 闂ㄧ锛屽垽鎹?4 鐨勯棬绂侀儴鍒嗛€氳繃銆俒nodes.py](E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/nodes.py:742)
- 妯″瀷鍒悕銆侀粯璁ゆ爣璁般€侀潪娉?slash 鏍煎紡鍜岄敊璇彁绀虹殑涓昏鍒嗘敮绗﹀悎棰勬湡锛涚┖ override 鐨?fallback 閫昏緫涔熶粛鍦ㄣ€?- 鎸変綘鎻愪緵鐨勫熀绾胯褰曚负 331 tests OK銆? skip锛涙湰杞彧鍋氶潤鎬佸鏌ワ紝娌℃湁閲嶈窇娴嬭瘯銆傚伐浣滃尯鍙︽湁鏈窡韪枃浠?[REVIEW-CODEX-REV47.md](E:/_Proj/LangGraphProj/bugfix-loop/docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV47.md)锛屾湭绾冲叆涓婅堪浠ｇ爜鍒ゆ嵁銆?tokens used
67,112
VERDICT: adjust

## MUST_FIX

- [nodes.py](E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/nodes.py:316)锛氬彧鍦ㄦ暣娈靛洖澶嶄互 fence 寮€澶存椂灏濊瘯瑙ｆ瀽锛岃€屼笖鎶婇涓?fence 鍒版渶鍚庝竴涓?fence 涔嬮棿鐨勫唴瀹规暣浣撲氦缁?JSON 瑙ｆ瀽銆傚父瑙佺殑鈥渞epro 浠ｇ爜鍧?+ 鍚庣画 fenced JSON鈥濇垨鈥滆鏄庢枃瀛?+ fenced JSON鈥濅細琚紡鎺夛紝鍥犺€屼笉鐢熸垚鐭╅樀銆傚彲璇佷吉杈撳叆锛氬厛缁欎竴娈?repro锛屽啀闄?` ```json ` 鍖呰９鐨勬湁鏁?experiment锛涘綋鍓嶆彁鍙栫粨鏋滀负 `None`銆傝繚鍙嶅垽鎹?3銆?
- [nodes.py](E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/nodes.py:332)锛氱洰鍓嶅彧瑕佹眰鑷冲皯涓€涓懡浠わ紝`expected` 缂哄け鏃朵篃浼氱敓鎴?experiment锛涘崟鐙竴涓?`baseline_cmd` 灏变細鐢熸垚鍗曢」鐭╅樀骞跺湪鎶ュ憡涓暀涓嬬┖ expected銆傝繖鏍风殑鐭╅樀涓嶈兘鍋氬尯鍒嗗疄楠屻€傚彲璇佷吉杈撳叆锛氫粎鎻愪緵 `baseline_cmd`銆佷笉鎻愪緵 expected锛涘綋鍓嶄粛浼氫骇鍑虹煩闃点€傝嚦灏戝簲瑕佹眰 baseline銆乼reatment 鍜岄潪绌?expected銆?
- [nodes.py](E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/nodes.py:344)锛氱煩闃靛浐瀹氬啓鍏?`"repo": "."`锛屾病鏈夌粦瀹氳繍琛屼换鍔＄殑浠撳簱銆備换鍔＄殑 `repo` 涓庢墽琛?`bugfix-loop batch` 鏃剁殑褰撳墠鐩綍涓嶅悓鏃讹紝鍛戒护浼氬湪閿欒浠撳簱涓婇獙璇併€傚彲璇佷吉鏂瑰紡锛氱敤涓€涓笉鍚屼簬褰撳墠鐩綍鐨?`repo` 杩愯浠诲姟锛屽啀鎵ц鎶ュ憡涓殑 batch 鍛戒护锛屾鏌ョ煩闃垫槸鍚︿粛鎸囧悜浠诲姟浠撳簱銆?
## OPTIONAL

- [test_issue31_followup.py](E:/_Proj/LangGraphProj/bugfix-loop/tests/test_issue31_followup.py:21)锛氬綋鍓嶆病鏈夎鐩栫┖ `BUGFIX_LLM_MODEL` 鏃剁户缁鍙?OpenCode config 鐨勫洖褰掓祴璇曪紱浠ｇ爜璺緞鐪嬭捣鏉ヤ繚鐣欎簡鏃?fallback銆?- [test_issue31_followup.py](E:/_Proj/LangGraphProj/bugfix-loop/tests/test_issue31_followup.py:43)锛歨int 娴嬭瘯鍙鐩栦簡鏅€氭棤鍏抽敊璇紝寤鸿琛ヤ笂鈥滈潪 OpenCode 鐨?404 / ModelNotFoundError 涓嶅姞鎻愮ず鈥濊礋渚嬨€?- [test_issue31_followup.py](E:/_Proj/LangGraphProj/bugfix-loop/tests/test_issue31_followup.py:59)锛氭櫘閫氭枃鏈彧娴嬩簡鎻愬彇 helper锛涘彲鍐嶆祴 `repro()` 鏈韩涓嶅啓鐭╅樀 artifact銆?
## NOTES

- `route_verify` 浠嶅彧鏍规嵁鏃㈡湁 verify 鐘舵€佽矾鐢憋紝repro experiment 娌℃湁杩涘叆 verify 闂ㄧ锛屽垽鎹?4 鐨勯棬绂侀儴鍒嗛€氳繃銆俒nodes.py](E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/nodes.py:742)
- 妯″瀷鍒悕銆侀粯璁ゆ爣璁般€侀潪娉?slash 鏍煎紡鍜岄敊璇彁绀虹殑涓昏鍒嗘敮绗﹀悎棰勬湡锛涚┖ override 鐨?fallback 閫昏緫涔熶粛鍦ㄣ€?- 鎸変綘鎻愪緵鐨勫熀绾胯褰曚负 331 tests OK銆? skip锛涙湰杞彧鍋氶潤鎬佸鏌ワ紝娌℃湁閲嶈窇娴嬭瘯銆傚伐浣滃尯鍙︽湁鏈窡韪枃浠?[REVIEW-CODEX-REV47.md](E:/_Proj/LangGraphProj/bugfix-loop/docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV47.md)锛屾湭绾冲叆涓婅堪浠ｇ爜鍒ゆ嵁銆?
