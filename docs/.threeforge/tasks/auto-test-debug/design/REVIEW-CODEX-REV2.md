WARNING: This thread is configured to ask a human for approval. `codex exec` runs non-interactively and immediately rejects approval requests it receives.
- To review requests yourself, run this turn from the TUI.
- To change the thread's saved reviewer, pass `--config 'approvals_reviewer="auto_review"'` to `codex exec resume`.
- To disable approval prompts for this and future turns, pass `--config 'approval_policy="never"'` to `codex exec resume`.
OpenAI Codex v0.177.4
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: on-request
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a289a4-85c3-7fa3-bb16-7a2a6b4b0aea
--------
user
杩欐槸绗簩杞洖瀹★紙rev2锛夈€傜涓€杞綘缁欏嚭 VERDICT: adjust锛岀幇閫愭潯璇存槑淇锛岃澶嶆牳鏄惁鐪熸鍏抽棴銆佹槸鍚﹀紩鍏ユ柊闂銆?
## 宸蹭慨椤癸紙璇烽€愭潯楠岃瘉锛?
1. dap.py read_message锛歨eader 宸插紑濮嬩絾 EOF 鏃舵姏 DAPError锛堟柊澧炴祴璇?"truncated header": b"Content-Length: 3"锛夈€?2. probe.py collect_dump锛氭柊澧?MAX_SCOPES=10锛宻cope 瓒呴檺鏍囪 truncated锛堟柊澧炴祴璇?test_collect_dump_caps_scopes锛夈€?   - 鍏充簬銆寁alidate_dump 鎷掔粷瓒呴暱鍊笺€嶏細鏈噰绾崇‖涓婇檺鏍￠獙锛岀悊鐢憋細validate 璐熻矗缁撴瀯濂戠害锛岄暱搴︿笂闄愬湪閲囬泦绔紙collect_dump/_bounded锛夊凡寮哄埗鎵ц锛涙湰鍦?dump 鏄彲淇′骇鐗╋紝纭牎楠屼細璇嫆鍚堟硶闀胯矾寰勩€傝璇勪及璇ョ悊鐢辨槸鍚︽垚绔嬨€?3. probe.py DAPDebugAdapter锛歴tart 鎻℃墜澶辫触鏃惰皟鐢?stop() 娓呯悊锛泂top() 缁堟骞剁瓑寰呰繘绋嬨€佸叧闂閬撱€乯oin reader 绾跨▼锛堟柊澧炴祴璇?test_dap_start_failure_cleans_up_the_process锛夈€?4. tools.py .bugfixignore锛氬惈 "/" 鐨勬ā寮忔寜浠撳簱鐩稿璺緞鍖归厤锛坙ogs/*.log锛夛紝涓嶅惈 "/" 鐨勬寜璺緞缁勪欢鍖归厤锛泂andbox 涓?grep_repo 璇箟涓€鑷达紙鏂板娴嬭瘯 test_bugfixignore_matches_directory_globs锛夈€?5. README锛氳ˉ artifact_manifest锛坕nspect锛変笌 artifact_globs锛堜换鍔″瓧娈碉級銆?6. uloop.py锛歊eady 蹇呴』鏄弗鏍煎竷灏?true锛堟柊澧炴祴璇?test_string_ready_is_not_accepted锛夈€?7. test_engine_parity.py锛歘TIMING_RE 鏀剁獎涓哄彧娓呮礂 unittest 鐨?"Ran N tests in X.XXs"锛堟柊澧炴祴璇?test_timing_normalisation_only_touches_unittest_timings锛夈€?
## 褰撳墠鍩虹嚎

`PYTHONPATH=src python -m unittest discover -s tests -q` 鈫?Ran 164 tests, OK锛堜粎 2 涓?Windows 閿佹祴璇?skip锛夈€?宸ヤ綔鍖轰粛鏈彁浜わ紝瀹℃煡鑼冨洿鍚?rev1銆?
## 杈撳嚭鏍煎紡

浠嶆寜 VERDICT: go | adjust | no-go + MUST_FIX / OPTIONAL / NOTES锛屾瘡鏉″甫 file:line 涓庡彲璇佷吉鍒ゆ嵁銆?

hook: SessionStart
hook: SessionStart Completed
hook: UserPromptSubmit
hook: UserPromptSubmit Completed
codex
灏忚搐鍝ワ紝鎴戝厛璇诲彇浠撳簱鐨勪换鍔℃ˉ鎺?鑷姩鍖栫姸鎬佸拰鍙樻洿宸紓锛屽啀閫愭潯鏍稿淇涓庢柊澧炴祴璇曪紱鎸変綘鐨勫熀绾垮仛鍙澶嶆牳锛屼笉鏀瑰伐浣滃尯銆?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '& "$env:USERPROFILE'"\\.codex\\hooks\\run-ruoxi-brain.cmd\"; rg --files -g 'AGENTS.md' -g 'docs/.hermes/tasks/**/task.json' -g 'docs/.hermes/tasks/**/status.json' -g 'docs/.hermes/context.md'; git status --short --branch; git diff --stat; git diff --name-only" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 605ms:
warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
## main...origin/main
 M README.md
 M src/bugfix_loop/nodes.py
 M src/bugfix_loop/runner.py
 M src/bugfix_loop/state.py
 M src/bugfix_loop/tools.py
 M tests/test_bugfix_loop.py
 M tests/test_engine_parity.py
 M tests/test_patch_apply.py
?? docs/.threeforge/tasks/auto-test-debug/
?? src/bugfix_loop/adapters.py
?? src/bugfix_loop/dap.py
?? src/bugfix_loop/probe.py
?? src/bugfix_loop/uloop.py
?? tests/fake_dap_adapter.py
?? tests/fake_uloop.py
?? tests/test_probe.py
?? tests/test_uloop.py
 README.md                   |  26 ++++-
 src/bugfix_loop/nodes.py    | 124 ++++++++++++++++++++---
 src/bugfix_loop/runner.py   | 119 +++++++++++++++++++++-
 src/bugfix_loop/state.py    |   6 ++
 src/bugfix_loop/tools.py    | 118 ++++++++++++++++++++--
 tests/test_bugfix_loop.py   | 233 ++++++++++++++++++++++++++++++++++++++++++++
 tests/test_engine_parity.py |  16 ++-
 tests/test_patch_apply.py   |  11 ++-
 8 files changed, 623 insertions(+), 30 deletions(-)
README.md
src/bugfix_loop/nodes.py
src/bugfix_loop/runner.py
src/bugfix_loop/state.py
src/bugfix_loop/tools.py
tests/test_bugfix_loop.py
tests/test_engine_parity.py
tests/test_patch_apply.py

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git diff -- README.md src/bugfix_loop/tools.py tests/test_engine_parity.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-ChildItem -Force docs; Get-ChildItem -Force docs/.threeforge/tasks/auto-test-debug -ErrorAction SilentlyContinue | Select-Object Name,Length; rg --files -g 'AGENTS.md' -g 'task.json' -g 'status.json' -g 'context.md' docs" in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "read_message|MAX_SCOPES|collect_dump|validate_dump|class DAPDebugAdapter|def start|def stop|artifact_manifest|artifact_globs|Ready|_TIMING_RE|bugfixignore|directory_globs|truncated header|caps_scopes|string_ready|timing_normalisation" src tests README.md' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 255ms:
diff --git a/README.md b/README.md
index aa8ba18..51c5bed 100644
--- a/README.md
+++ b/README.md
@@ -87,7 +87,7 @@ CLI 鍛戒护锛堝叏灞€ `--home DIR` 鎸囧畾鐘舵€佹牴鐩綍锛岄粯璁ゅ綋鍓嶇洰褰曪紝
 |------|------|
 | `bugfix-loop run --task PATH [--thread-id ID] [--auto-approve] [--max-attempts N] [--out FILE]` | 璺戜竴涓换鍔★紝鍋滃湪闂ㄧ鎴栫粓鎬?|
 | `bugfix-loop resume THREAD_ID (--approve \| --reject REASON)` | 浜哄伐瀹℃壒锛氶€氳繃 鈫?finalize锛岄┏鍥?鈫?鍥炲埌 locate |
-| `bugfix-loop inspect THREAD_ID` | 绾跨▼鎽樿锛坰tatus/attempts/category/review_verdict/report/artifacts/log 灏鹃儴 10 鏉★級 |
+| `bugfix-loop inspect THREAD_ID` | 绾跨▼鎽樿锛坰tatus/attempts/category/review_verdict/report/artifacts/artifact_manifest/log 灏鹃儴 10 鏉★級 |
 | `bugfix-loop apply THREAD_ID [--write \| --revert]` | 瀵瑰凡鎵瑰噯绾跨▼鐨勮ˉ涓侊細榛樿棰勮锛堟牎楠?+ dry-run锛夛紝`--write` 钀界洏锛堥渶 `allow_write`锛夛紝`--revert` 浠庡浠芥竻鍗曟仮澶?|
 | `bugfix-loop engine` | 鎵撳嵃褰撳墠寮曟搸 `{"engine": "minigraph" \| "langgraph"}` |
 
@@ -113,6 +113,30 @@ review_verdict, patch_files, report, artifacts
 
 宸茬煡闄愬埗锛氬苟鍙?`resume` / `run` 鍚屼竴绾跨▼鐢辩嚎绋嬮攣锛坄<thread_dir>/.lock`锛変覆琛屽寲锛涚瓑閿佽秴鏃惰 `BUGFIX_THREAD_LOCK_TIMEOUT`锛堥粯璁?10 绉掞紝瓒呮椂鎸夎繍琛岄敊璇€€鍑虹爜 1锛夈€俙inspect` 鏄函璇伙紝涓嶅弬涓庡姞閿併€傝法鏈哄櫒鍏变韩鐩綍锛圢FS 绛夛級涓婄殑閿佽涔変笉鍋氫繚璇併€俉indows 鐨?`msvcrt` 閿佸垎鏀敱 `windows-latest` CI 鐪熻窇锛圥ython 3.12锛夛紱琚寔鏈夌殑閿佹枃浠跺湪 Windows 涓婃棤娉曞垹闄わ紝绌虹嚎绋嬬洰褰曟竻鐞嗘槸 best-effort銆? 
+## 浠诲姟瀛楁涓庨」鐩厤缃?+
+`task.json` 闄?`task_id / repo / bug / logs / test_cmd / build_cmd / max_attempts / allow_write` 澶栵紝杩樻敮鎸侊細
+
+| 瀛楁 | 璇存槑 |
+|------|------|
+| `adapter` | 娴嬭瘯鎵ц adapter 鍚嶏紙榛樿 `shell`锛涘紩鎿?娴忚鍣?璁惧 adapter 鐢卞悗缁凯浠ｆ敞鍐岋級 |
+| `test_timeout` | 鍗曟娴嬭瘯鍛戒护瓒呮椂绉掓暟锛堥粯璁?300锛?|
+| `repeat` | 鎵撹ˉ涓佸悗娴嬭瘯闇€杩炵画閫氳繃 N 娆℃墠绠楃豢锛堥粯璁?1锛涗换涓€澶辫触鍗崇孩锛?|
+| `ignore` | 棰濆娌欑/鎼滅储鎺掗櫎 glob锛堜笌 `.bugfixignore` 鍚堝苟锛?|
+| `artifact_globs` | 姣忔娴嬭瘯鍚庡湪娌欑鍐呭尮閰嶈繖浜?glob 鐨勬枃浠讹紝褰掓。鍒扮嚎绋?`artifacts/`锛堟棩蹇?XML 鎶ュ憡/trace/鎴浘锛夛紝manifest 瑙?`inspect` 鐨?`artifact_manifest` |
+
+椤圭洰绾ч粯璁ゅ€煎啓鍦ㄤ粨搴撴牴鐨?`.bugfix-loop.toml`锛堜换鍔″瓧娈典紭鍏堬紱TOML 闇€瑕?Python 3.11+锛夛細
+
+```toml
+[test]
+timeout = 600
+repeat = 3
+adapter = "shell"
+ignore = ["Library", "Temp", "node_modules"]
+```
+
+`.bugfixignore`锛氫竴琛屼竴涓?glob锛坄#` 娉ㄩ噴锛宍dir/` 绛変环 `dir`锛夛紝鍚屾椂浣滅敤浜?verify 娌欑澶嶅埗涓?locate 鐨勪粨搴撴悳绱€?+
 ## LLM 閰嶇疆
 
 `llm.py` 鎸夌幆澧冨彉閲?> `.env` > 榛樿鍊艰В鏋愩€傞粯璁ゆ棤 key 鏃剁敤 `mock`锛堢‘瀹氭€х绾胯緭鍑猴紝娴嬭瘯涓庢紨绀虹敤锛夈€?diff --git a/src/bugfix_loop/tools.py b/src/bugfix_loop/tools.py
index 16daa10..3e6b2db 100644
--- a/src/bugfix_loop/tools.py
+++ b/src/bugfix_loop/tools.py
@@ -7,6 +7,7 @@ throw-away repository sandbox used to verify patches in isolation.
 
 from __future__ import annotations
 
+import fnmatch
 import re
 import shutil
 import subprocess
@@ -21,6 +22,12 @@ MAX_READ_BYTES = 64_000
 MAX_GREP_BYTES = 1_000_000
 SKIP_DIRS = {".git", ".venv", "node_modules", "__pycache__", "Library", "Temp", "obj", "bin"}
 
+#: Project-level ignore file (one glob per line, ``#`` comments, ``dir/`` ok).
+BUGFIXIGNORE_FILENAME = ".bugfixignore"
+
+#: Always excluded from the verification sandbox, regardless of the project.
+_DEFAULT_SANDBOX_IGNORES = (".git", ".bugfix-loop", "__pycache__", "*.pyc")
+
 #: A Windows drive prefix ("C:", "c:") is never a safe relative path.
 _DRIVE_RE = re.compile(r"^[A-Za-z]:")
 
@@ -36,11 +43,13 @@ def run_cmd(
     cwd: str | None = None,
     timeout: int = DEFAULT_TIMEOUT,
     input_text: str | None = None,
+    max_output: int | None = 20_000,
 ) -> tuple[int, str]:
     """Run a shell command, returning (exit_code, combined_output).
 
     ``input_text`` is fed to the command on stdin (used to pipe a patch into
-    ``patch`` / ``git apply``).
+    ``patch`` / ``git apply``).  ``max_output`` keeps the tail of the output;
+    pass ``None`` for the full text (callers that archive it).
     """
     try:
         proc = subprocess.run(
@@ -55,7 +64,9 @@ def run_cmd(
             errors="replace",
         )
         output = (proc.stdout or "") + (proc.stderr or "")
-        return proc.returncode, output[-20_000:]
+        if max_output is not None:
+            output = output[-max_output:]
+        return proc.returncode, output
     except subprocess.TimeoutExpired:
         return 124, f"timeout after {timeout}s: {cmd}"
     except OSError as exc:
@@ -506,16 +517,20 @@ def check_rel_path(rel: str) -> str:
 
 
 @contextmanager
-def repo_sandbox(repo: str | Path):
+def repo_sandbox(repo: str | Path, extra_ignores=()):
     """Yield a throw-away copy of ``repo`` and always clean it up.
 
     ``.git`` is not copied (the copy is not a git worktree: verification uses
-    ``patch``), nor is the bugfix-loop state or byte-code caches.  Symlinks are
-    preserved as links; callers must reject links that point outside the copy.
+    ``patch``), nor is the bugfix-loop state or byte-code caches.  Names are
+    excluded when they match the project's ``.bugfixignore`` (globs, one per
+    line) or ``extra_ignores`` (task/config level).  Symlinks are preserved as
+    links; callers must reject links that point outside the copy.
     """
     source = Path(repo).expanduser().resolve()
     if not source.is_dir():
         raise ValueError(f"repository is not a directory: {source}")
+    patterns = [*_DEFAULT_SANDBOX_IGNORES, *load_bugfixignore(source), *extra_ignores]
+    ignore = _ignore_matcher(patterns, source)
     sandbox = Path(tempfile.mkdtemp(prefix="bugfix-sandbox-"))
     try:
         shutil.copytree(
@@ -523,13 +538,93 @@ def repo_sandbox(repo: str | Path):
             sandbox,
             symlinks=True,
             dirs_exist_ok=True,
-            ignore=shutil.ignore_patterns(".git", ".bugfix-loop", "__pycache__", "*.pyc"),
+            ignore=ignore,
         )
         yield sandbox
     finally:
         shutil.rmtree(sandbox, ignore_errors=True)
 
 
+def load_bugfixignore(root: str | Path) -> list[str]:
+    """Patterns from ``<root>/.bugfixignore`` (blank lines and ``#`` skipped)."""
+    path = Path(root) / BUGFIXIGNORE_FILENAME
+    if not path.is_file():
+        return []
+    patterns: list[str] = []
+    for line in path.read_text(encoding="utf-8").splitlines():
+        line = line.strip()
+        if line and not line.startswith("#"):
+            patterns.append(line)
+    return patterns
+
+
+def _matches_ignore(name: str, patterns) -> bool:
+    """Glob match for one repo-relative path (or a bare file name).
+
+    A pattern containing ``/`` is matched against the whole relative path
+    (``logs/*.log``); any other pattern is matched against every path
+    component (``build``, ``*.log``).  ``dir/`` is treated as ``dir``.
+    """
+    path = str(name).replace("\\", "/").strip("/")
+    parts = [part for part in path.split("/") if part]
+    for pattern in patterns:
+        pattern = pattern.rstrip("/")
+        if not pattern:
+            continue
+        if "/" in pattern:
+            if fnmatch.fnmatch(path, pattern):
+                return True
+        elif any(fnmatch.fnmatch(part, pattern) for part in parts):
+            return True
+    return False
+
+
+def _ignore_matcher(patterns, root):
+    """``shutil.copytree`` ignore callback for repo-relative glob patterns."""
+    root_path = Path(root).resolve()
+
+    def _ignore(directory, names):
+        try:
+            rel_parent = Path(directory).resolve().relative_to(root_path)
+        except ValueError:  # pragma: no cover - copytree always passes children
+            rel_parent = Path()
+        return {
+            name
+            for name in names
+            if _matches_ignore((rel_parent / name).as_posix(), patterns)
+        }
+
+    return _ignore
+
+
+def archive_artifact(
+    artifacts_dir: str | Path,
+    name: str,
+    data,
+    *,
+    kind: str = "file",
+    source: str = "",
+) -> dict:
+    """Write one artifact under ``<artifacts_dir>/artifacts/`` and describe it.
+
+    ``data`` is ``bytes`` or ``str`` (UTF-8).  Colliding names get a numeric
+    suffix, so repeated archives never overwrite each other.  The returned
+    manifest entry is ``{"path", "kind", "size", "source"}``.
+    """
+    base = Path(artifacts_dir) / "artifacts"
+    base.mkdir(parents=True, exist_ok=True)
+    safe = re.sub(r"[^A-Za-z0-9._-]+", "-", Path(name).name) or "artifact"
+    target = base / safe
+    counter = 1
+    while target.exists():
+        counter += 1
+        target = base / f"{Path(safe).stem}-{counter}{Path(safe).suffix}"
+    if isinstance(data, str):
+        data = data.encode("utf-8")
+    target.write_bytes(data)
+    return {"path": str(target), "kind": kind, "size": len(data), "source": source}
+
+
 def read_text(path: str | Path, limit: int = MAX_READ_BYTES) -> str:
     p = Path(path)
     if not p.is_file():
@@ -540,7 +635,10 @@ def read_text(path: str | Path, limit: int = MAX_READ_BYTES) -> str:
 
 
 def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
-    """Case-insensitive regex search across text files under ``root``."""
+    """Case-insensitive regex search across text files under ``root``.
+
+    ``SKIP_DIRS`` and the project's ``.bugfixignore`` globs are both honoured.
+    """
     try:
         rx = re.compile(pattern, re.IGNORECASE)
     except re.error:
@@ -548,6 +646,7 @@ def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
     hits: list[dict] = []
     base = Path(root)
     base_resolved = base.resolve()
+    ignores = load_bugfixignore(base)
     for path in base.rglob("*"):
         if len(hits) >= limit:
             break
@@ -555,7 +654,10 @@ def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
             continue
         # Only skip directories that are actually *below* root: SKIP_DIRS
         # must not match ancestors of the repo itself.
-        if any(part in SKIP_DIRS for part in path.relative_to(base).parts):
+        parts = path.relative_to(base).parts
+        if any(part in SKIP_DIRS for part in parts):
+            continue
+        if ignores and _matches_ignore(path.relative_to(base).as_posix(), ignores):
             continue
         # Refuse symlinks that point outside the repository.
         resolved = path.resolve()
diff --git a/tests/test_engine_parity.py b/tests/test_engine_parity.py
index 0b42539..f2fbee3 100644
--- a/tests/test_engine_parity.py
+++ b/tests/test_engine_parity.py
@@ -85,6 +85,8 @@ _KNOWN_DIVERGENCES = {("RuntimeError", "GraphRecursionError")}
 
 #: Transient sandbox path embedded in verify output / escalate reports.
 _SANDBOX_PATH_RE = re.compile(r"bugfix-sandbox-[A-Za-z0-9_.-]+")
+#: unittest prints wall-clock timings that differ between two engine runs.
+_TIMING_RE = re.compile(r"(Ran \d+ tests? in )\d+(?:\.\d+)?s")
 
 
 class _LoopState(TypedDict):
@@ -186,11 +188,12 @@ class EngineParityTests(unittest.TestCase):
         """Drop per-run fields and keep the CLI result contract.
 
         ``verify_output`` (embedded in the escalate report) contains the
-        random ``bugfix-sandbox-*`` path of the throw-away verification copy;
-        it is scrubbed so the two engines can be compared field by field.
+        random ``bugfix-sandbox-*`` path of the throw-away verification copy
+        and subprocess timings; both are scrubbed so the two engines can be
+        compared field by field.
         """
         data = {
-            key: _SANDBOX_PATH_RE.sub("bugfix-sandbox-<tmp>", value)
+            key: _TIMING_RE.sub(r"\1<t>s", _SANDBOX_PATH_RE.sub("bugfix-sandbox-<tmp>", value))
             if isinstance(value, str)
             else value
             for key, value in state.items()
@@ -287,6 +290,13 @@ class EngineParityTests(unittest.TestCase):
 
     # -- the single top-level test -------------------------------------
 
+    def test_timing_normalisation_only_touches_unittest_timings(self):
+        text = "Ran 2 tests in 0.001s\ncompleted in 3s"
+        self.assertEqual(
+            _TIMING_RE.sub(r"\1<t>s", text),
+            "Ran 2 tests in <t>s\ncompleted in 3s",
+        )
+
     @unittest.skipUnless(runtime.HAS_LANGGRAPH, "langgraph not installed")
     @requires_patch
     def test_engine_parity(self):

 succeeded in 208ms:
README.md:90:| `bugfix-loop inspect THREAD_ID` | 绾跨▼鎽樿锛坰tatus/attempts/category/review_verdict/report/artifacts/artifact_manifest/log 灏鹃儴 10 鏉★級 |
README.md:125:| `ignore` | 棰濆娌欑/鎼滅储鎺掗櫎 glob锛堜笌 `.bugfixignore` 鍚堝苟锛?|
README.md:126:| `artifact_globs` | 姣忔娴嬭瘯鍚庡湪娌欑鍐呭尮閰嶈繖浜?glob 鐨勬枃浠讹紝褰掓。鍒扮嚎绋?`artifacts/`锛堟棩蹇?XML 鎶ュ憡/trace/鎴浘锛夛紝manifest 瑙?`inspect` 鐨?`artifact_manifest` |
README.md:138:`.bugfixignore`锛氫竴琛屼竴涓?glob锛坄#` 娉ㄩ噴锛宍dir/` 绛変环 `dir`锛夛紝鍚屾椂浣滅敤浜?verify 娌欑澶嶅埗涓?locate 鐨勪粨搴撴悳绱€?
tests\test_bugfix_loop.py:417:    def test_bugfixignore_excludes_from_sandbox(self):
tests\test_bugfix_loop.py:421:        (self.repo / ".bugfixignore").write_text(
tests\test_bugfix_loop.py:429:    def test_sandbox_without_bugfixignore_keeps_dirs(self):
tests\test_bugfix_loop.py:435:    def test_grep_repo_honours_bugfixignore(self):
tests\test_bugfix_loop.py:441:        (self.repo / ".bugfixignore").write_text("generated\n", encoding="utf-8")
tests\test_bugfix_loop.py:445:    def test_bugfixignore_matches_directory_globs(self):
tests\test_bugfix_loop.py:449:        (self.repo / ".bugfixignore").write_text("logs/*.log\n", encoding="utf-8")
tests\test_bugfix_loop.py:556:            artifact_globs=["results.xml"],
tests\test_bugfix_loop.py:562:        manifest = state.get("artifact_manifest") or []
tests\test_bugfix_loop.py:573:            [entry["path"] for entry in summary["artifact_manifest"]],
tests\test_bugfix_loop.py:809:                "artifact_manifest",
tests\test_engine_parity.py:89:_TIMING_RE = re.compile(r"(Ran \d+ tests? in )\d+(?:\.\d+)?s")
tests\test_engine_parity.py:196:            key: _TIMING_RE.sub(r"\1<t>s", _SANDBOX_PATH_RE.sub("bugfix-sandbox-<tmp>", value))
tests\test_engine_parity.py:293:    def test_timing_normalisation_only_touches_unittest_timings(self):
tests\test_engine_parity.py:296:            _TIMING_RE.sub(r"\1<t>s", text),
src\bugfix_loop\runner.py:374:    for key in ("ignore", "artifact_globs"):
src\bugfix_loop\runner.py:706:        "artifact_manifest": state.get("artifact_manifest") or [],
tests\fake_dap_adapter.py:16:def read_message(stream):
tests\fake_dap_adapter.py:45:        while read_message(sys.stdin.buffer) is not None:
tests\fake_dap_adapter.py:51:        message = read_message(sys.stdin.buffer)
src\bugfix_loop\state.py:28:    artifact_globs: list[str]      # files matched in the sandbox are archived per run
src\bugfix_loop\state.py:67:    artifact_manifest: Annotated[list[dict], operator.add]  # archived artifacts (path/kind/size/source)
src\bugfix_loop\nodes.py:242:        for pattern in state.get("artifact_globs") or []:
src\bugfix_loop\nodes.py:266:            "artifact_manifest": manifest,
src\bugfix_loop\nodes.py:276:            "artifact_manifest": manifest,
src\bugfix_loop\nodes.py:288:            "artifact_manifest": manifest,
src\bugfix_loop\nodes.py:321:                    "artifact_manifest": manifest,
src\bugfix_loop\nodes.py:337:                    "artifact_manifest": manifest,
src\bugfix_loop\nodes.py:355:                    "artifact_manifest": manifest,
src\bugfix_loop\nodes.py:368:                        "artifact_manifest": manifest,
src\bugfix_loop\nodes.py:404:                "artifact_manifest": manifest,
src\bugfix_loop\nodes.py:412:            "artifact_manifest": manifest,
src\bugfix_loop\tools.py:26:BUGFIXIGNORE_FILENAME = ".bugfixignore"
src\bugfix_loop\tools.py:525:    excluded when they match the project's ``.bugfixignore`` (globs, one per
src\bugfix_loop\tools.py:532:    patterns = [*_DEFAULT_SANDBOX_IGNORES, *load_bugfixignore(source), *extra_ignores]
src\bugfix_loop\tools.py:548:def load_bugfixignore(root: str | Path) -> list[str]:
src\bugfix_loop\tools.py:549:    """Patterns from ``<root>/.bugfixignore`` (blank lines and ``#`` skipped)."""
src\bugfix_loop\tools.py:640:    ``SKIP_DIRS`` and the project's ``.bugfixignore`` globs are both honoured.
src\bugfix_loop\tools.py:649:    ignores = load_bugfixignore(base)
tests\test_uloop.py:27:        self.assertTrue(status["Ready"])
tests\test_uloop.py:79:    def test_string_ready_is_not_accepted(self):
tests\test_uloop.py:80:        # A JSON string "false" is truthy: Ready must be a real boolean.
tests\test_uloop.py:92:        dump = probe.collect_dump(
tests\test_uloop.py:98:        probe.validate_dump(dump)
tests\test_probe.py:57:    def test_collect_dump_caps_and_marks_truncated(self):
tests\test_probe.py:67:        dump = probe.collect_dump(
tests\test_probe.py:78:        probe.validate_dump(dump)
tests\test_probe.py:80:    def test_collect_dump_caps_scopes(self):
tests\test_probe.py:83:            for i in range(probe.MAX_SCOPES + 5)
tests\test_probe.py:85:        dump = probe.collect_dump(
tests\test_probe.py:90:        self.assertEqual(len(dump["scopes"]), probe.MAX_SCOPES)
tests\test_probe.py:93:    def test_validate_dump_rejects_bad_shape(self):
tests\test_probe.py:97:        probe.validate_dump(good)
tests\test_probe.py:112:                    probe.validate_dump(bad)
tests\test_probe.py:167:        self.assertEqual(dap.read_message(io.BytesIO(raw)), payload)
tests\test_probe.py:170:        self.assertIsNone(dap.read_message(io.BytesIO(b"")))
tests\test_probe.py:174:            "truncated header": b"Content-Length: 3",
tests\test_probe.py:181:                dap.read_message(io.BytesIO(raw))
tests\test_probe.py:206:            dump = probe.collect_dump(
tests\test_probe.py:212:            probe.validate_dump(dump)
tests\fake_uloop.py:28:    print(json.dumps({"State": "READY" if ready is True else "OFFLINE", "Ready": ready, "IsPlaying": False}))
src\bugfix_loop\dap.py:29:def read_message(stream) -> dict | None:
src\bugfix_loop\dap.py:97:    def start(self) -> None:
src\bugfix_loop\dap.py:103:                message = read_message(self._reader)
src\bugfix_loop\dap.py:246:__all__ = ["DAPClient", "DAPError", "encode_message", "read_message"]
src\bugfix_loop\probe.py:9:- the versioned dump schema (:func:`make_dump` / :func:`validate_dump`),
src\bugfix_loop\probe.py:35:MAX_SCOPES = 10
src\bugfix_loop\probe.py:54:    def start(self, *, target: str) -> None:
src\bugfix_loop\probe.py:82:    def stop(self) -> None:
src\bugfix_loop\probe.py:187:def validate_dump(dump: dict) -> dict:
src\bugfix_loop\probe.py:217:def collect_dump(
src\bugfix_loop\probe.py:238:        if len(raw_scopes) > MAX_SCOPES:
src\bugfix_loop\probe.py:240:            raw_scopes = raw_scopes[:MAX_SCOPES]
src\bugfix_loop\probe.py:288:    validate_dump(dump)
src\bugfix_loop\probe.py:307:            dumps.append(validate_dump(json.loads(path.read_text(encoding="utf-8"))))
src\bugfix_loop\probe.py:360:class DAPDebugAdapter(DebugAdapter):
src\bugfix_loop\probe.py:397:    def start(self, *, target: str) -> None:
src\bugfix_loop\probe.py:509:    def stop(self) -> None:
src\bugfix_loop\probe.py:664:    "collect_dump",
src\bugfix_loop\probe.py:673:    "validate_dump",
src\bugfix_loop\uloop.py:117:    def start(self, *, target: str) -> None:
src\bugfix_loop\uloop.py:119:        if status.get("Ready") is not True:

 exited 1 in 297ms:

    鐩綍:E:\_Proj\LangGraphProj\bugfix-loop\docs

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d----          2026/12/17    10:30                .threeforge
-a---          2026/12/17    10:30           1838 threeforge-integration.md

Name   : design
Length : 



codex
浠撳簱娌℃湁 `docs/.hermes` 妗ユ帴鏂囦欢锛涙柊澧炵殑 `.threeforge` 鐩綍鐩墠鍙湁 `design` 瀛愮洰褰曘€傚彉鏇村寘鍚竴鎵规湭璺熻釜鐨勬柊妯″潡锛屽洜姝ゆ垜浼氭妸瀹冧滑涔熺撼鍏ュ鏌ワ紝涓嶅彧鐪?Git 宸茶窡韪枃浠剁殑 diff銆?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/dap.py'; "'$n=1; Get-Content -Encoding UTF8 $p | ForEach-Object { '"'{0,4}: {1}' -f "'$n++, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git diff -- src/bugfix_loop/nodes.py src/bugfix_loop/runner.py src/bugfix_loop/state.py tests/test_bugfix_loop.py tests/test_patch_apply.py; Get-ChildItem -Recurse -Force docs/.threeforge/tasks/auto-test-debug | Select-Object FullName,Length' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/probe.py'; "'$lines=Get-Content -Encoding UTF8 $p; $ranges=@(@(1,320),@(350,550)); foreach($r in $ranges){for($i=$r[0]-1;$i -lt [Math]::Min($r[1],$lines.Length);$i++){ '"'{0,4}: {1}' -f ("'$i+1),$lines[$i] }}' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/uloop.py'; "'$n=1; Get-Content -Encoding UTF8 $p | ForEach-Object { '"'{0,4}: {1}' -f "'$n++, $_ }; $p='"'tests/test_probe.py'; "'$lines=Get-Content -Encoding UTF8 $p; for($i=0;$i -lt $lines.Length;$i++){ '"'{0,4}: {1}' -f ("'$i+1),$lines[$i] }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 309ms:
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
 129:     def send_request(self, command: str, arguments: dict | None = None, *, timeout: float | None = None) -> dict:
 130:         """Send one request and return the full (successful) response."""
 131:         timeout = self.timeout if timeout is None else timeout
 132:         with self._condition:
 133:             self._seq += 1
 134:             seq = self._seq
 135:             message = {"seq": seq, "type": "request", "command": command}
 136:             if arguments:
 137:                 message["arguments"] = arguments
 138:             try:
 139:                 self._writer.write(encode_message(message))
 140:                 self._writer.flush()
 141:             except OSError as exc:
 142:                 raise DAPError(f"cannot write DAP request {command!r}: {exc}") from exc
 143:             deadline = time.monotonic() + timeout
 144:             while seq not in self._responses:
 145:                 remaining = deadline - time.monotonic()
 146:                 if remaining <= 0 or self._closed or self._error is not None:
 147:                     raise self._deadline_error(f"DAP response to {command!r}", timeout)
 148:                 self._condition.wait(remaining)
 149:             response = self._responses.pop(seq)
 150:         if not response.get("success", False):
 151:             raise DAPError(
 152:                 f"DAP request {command!r} failed: "
 153:                 f"{response.get('message') or response.get('body') or response}"
 154:             )
 155:         return response
 156: 
 157:     def wait_event(self, event_name: str, *, timeout: float | None = None) -> dict:
 158:         """Wait for (and consume) the next event named ``event_name``."""
 159:         timeout = self.timeout if timeout is None else timeout
 160:         deadline = time.monotonic() + timeout
 161:         with self._condition:
 162:             while True:
 163:                 for index, event in enumerate(self._events):
 164:                     if event.get("event") == event_name:
 165:                         return self._events.pop(index)
 166:                 remaining = deadline - time.monotonic()
 167:                 if remaining <= 0 or self._closed or self._error is not None:
 168:                     raise self._deadline_error(f"DAP event {event_name!r}", timeout)
 169:                 self._condition.wait(remaining)
 170: 
 171:     # -- protocol helpers ----------------------------------------------
 172: 
 173:     def initialize(self, *, adapter_id: str = "bugfix-loop", **capabilities) -> dict:
 174:         return self.send_request(
 175:             "initialize",
 176:             {
 177:                 "clientID": "bugfix-loop",
 178:                 "clientName": "bugfix-loop",
 179:                 "adapterID": adapter_id,
 180:                 "linesStartAt1": True,
 181:                 "columnsStartAt1": True,
 182:                 "pathFormat": "path",
 183:                 **capabilities,
 184:             },
 185:         )
 186: 
 187:     def launch(self, arguments: dict) -> dict:
 188:         return self.send_request("launch", arguments)
 189: 
 190:     def attach(self, arguments: dict) -> dict:
 191:         return self.send_request("attach", arguments)
 192: 
 193:     def set_breakpoints(self, source: str, breakpoints: list[dict]) -> dict:
 194:         return self.send_request(
 195:             "setBreakpoints",
 196:             {"source": {"path": source}, "breakpoints": breakpoints},
 197:         ).get("body", {})
 198: 
 199:     def set_exception_breakpoints(self, filters: list[str]) -> dict:
 200:         return self.send_request("setExceptionBreakpoints", {"filters": filters})
 201: 
 202:     def configuration_done(self) -> dict:
 203:         return self.send_request("configurationDone")
 204: 
 205:     def continue_(self, thread_id: int) -> dict:
 206:         return self.send_request("continue", {"threadId": thread_id}).get("body", {})
 207: 
 208:     def next_(self, thread_id: int) -> dict:
 209:         return self.send_request("next", {"threadId": thread_id})
 210: 
 211:     def step_in(self, thread_id: int) -> dict:
 212:         return self.send_request("stepIn", {"threadId": thread_id})
 213: 
 214:     def step_out(self, thread_id: int) -> dict:
 215:         return self.send_request("stepOut", {"threadId": thread_id})
 216: 
 217:     def stack_trace(self, thread_id: int) -> dict:
 218:         return self.send_request("stackTrace", {"threadId": thread_id}).get("body", {})
 219: 
 220:     def scopes(self, frame_id: int) -> dict:
 221:         return self.send_request("scopes", {"frameId": frame_id}).get("body", {})
 222: 
 223:     def variables(self, variables_reference: int) -> dict:
 224:         return self.send_request(
 225:             "variables", {"variablesReference": variables_reference}
 226:         ).get("body", {})
 227: 
 228:     def disconnect(
 229:         self, *, terminate_debuggee: bool = True, timeout: float | None = None
 230:     ) -> dict:
 231:         try:
 232:             return self.send_request(
 233:                 "disconnect",
 234:                 {"terminateDebuggee": terminate_debuggee},
 235:                 timeout=timeout,
 236:             )
 237:         except (DAPError, OSError):
 238:             return {}
 239: 
 240:     def join(self, timeout: float = 2.0) -> bool:
 241:         """Wait for the reader thread; True when it finished."""
 242:         self._thread.join(timeout)
 243:         return not self._thread.is_alive()
 244: 
 245: 
 246: __all__ = ["DAPClient", "DAPError", "encode_message", "read_message"]

 succeeded in 292ms:
   1: """Debug probe framework.
   2: 
   3: A *probe session* drives a debug adapter to a breakpoint and captures a
   4: structured dump (call stack + scopes + variables).  Adapters (DAP, CDP,
   5: Unity uloop, ...) implement :class:`DebugAdapter`; this module owns the
   6: provider-independent parts:
   7: 
   8: - the adapter registry (:func:`register_debug_adapter`),
   9: - the versioned dump schema (:func:`make_dump` / :func:`validate_dump`),
  10: - persistence under ``<thread>/artifacts/debug/`` (:func:`write_dump`),
  11: - bounded summaries for the LLM (:func:`summarize_dump`),
  12: - VS Code launch/tasks config generation (:func:`write_vscode_configs`).
  13: 
  14: Everything here is deterministic and offline: adapters are the only part
  15: that talks to a real debugger.
  16: """
  17: 
  18: from __future__ import annotations
  19: 
  20: import json
  21: import subprocess
  22: import time
  23: from pathlib import Path
  24: 
  25: from .dap import DAPClient
  26: 
  27: #: Version of the dump JSON schema (see ``make_dump``).
  28: DUMP_SCHEMA_VERSION = 1
  29: 
  30: #: Directory (under a thread dir) holding debug dumps.
  31: DEBUG_DIRNAME = "debug"
  32: 
  33: #: Hard caps applied while collecting a dump.
  34: MAX_FRAMES = 20
  35: MAX_SCOPES = 10
  36: MAX_VARIABLES_PER_SCOPE = 50
  37: MAX_VALUE_CHARS = 500
  38: 
  39: 
  40: class DebugAdapterError(RuntimeError):
  41:     """The adapter could not start, attach or answer a request."""
  42: 
  43: 
  44: class DebugAdapter:
  45:     """Minimal debugger interface implemented by every adapter.
  46: 
  47:     A real adapter maps these calls onto its protocol (DAP requests, CDP
  48:     commands, uloop CLI calls).  ``get_stack`` / ``get_scopes`` /
  49:     ``get_variables`` return plain JSON-able structures (see ``make_dump``).
  50:     """
  51: 
  52:     name = "null"
  53: 
  54:     def start(self, *, target: str) -> None:
  55:         raise DebugAdapterError("no debug adapter registered")
  56: 
  57:     def set_breakpoint(
  58:         self,
  59:         *,
  60:         file: str | None = None,
  61:         line: int | None = None,
  62:         exception: str | None = None,
  63:         condition: str | None = None,
  64:     ) -> None:
  65:         raise DebugAdapterError("no debug adapter registered")
  66: 
  67:     def continue_(self) -> dict:
  68:         raise DebugAdapterError("no debug adapter registered")
  69: 
  70:     def step(self, kind: str = "next") -> dict:
  71:         raise DebugAdapterError("no debug adapter registered")
  72: 
  73:     def get_stack(self) -> list[dict]:
  74:         raise DebugAdapterError("no debug adapter registered")
  75: 
  76:     def get_scopes(self, frame_id: int) -> list[dict]:
  77:         raise DebugAdapterError("no debug adapter registered")
  78: 
  79:     def get_variables(self, variables_reference: int) -> list[dict]:
  80:         raise DebugAdapterError("no debug adapter registered")
  81: 
  82:     def stop(self) -> None:
  83:         pass
  84: 
  85: 
  86: class NullDebugAdapter(DebugAdapter):
  87:     """Explicit placeholder: every request fails with a clear message."""
  88: 
  89:     name = "null"
  90: 
  91: 
  92: _ADAPTERS: dict[str, type[DebugAdapter]] = {"null": NullDebugAdapter}
  93: 
  94: 
  95: def register_debug_adapter(name: str, adapter_cls: type[DebugAdapter]) -> None:
  96:     """Register a debug adapter class under ``name``."""
  97:     if not isinstance(name, str) or not name.strip():
  98:         raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
  99:     if not (isinstance(adapter_cls, type) and issubclass(adapter_cls, DebugAdapter)):
 100:         raise ValueError(f"adapter {name!r} must be a DebugAdapter subclass")
 101:     _ADAPTERS[name.strip()] = adapter_cls
 102: 
 103: 
 104: def get_debug_adapter(name: str = "null") -> DebugAdapter:
 105:     """Instantiate a registered adapter; unknown names raise ``ValueError``."""
 106:     try:
 107:         adapter_cls = _ADAPTERS[name]
 108:     except KeyError:
 109:         known = ", ".join(sorted(_ADAPTERS))
 110:         raise ValueError(
 111:             f"unknown debug adapter: {name!r} (registered: {known})"
 112:         ) from None
 113:     return adapter_cls()
 114: 
 115: 
 116: def adapter_names() -> list[str]:
 117:     return sorted(_ADAPTERS)
 118: 
 119: 
 120: # --------------------------------------------------------------------------- #
 121: # dump schema
 122: # --------------------------------------------------------------------------- #
 123: 
 124: def _bounded(value, limit: int = MAX_VALUE_CHARS) -> str:
 125:     text = "" if value is None else str(value)
 126:     return text[:limit]
 127: 
 128: 
 129: def make_dump(
 130:     *,
 131:     adapter: str,
 132:     target: str,
 133:     breakpoint: dict,
 134:     stack: list[dict],
 135:     scopes: list[dict],
 136:     stopped_reason: str = "",
 137:     truncated: bool = False,
 138: ) -> dict:
 139:     """Build a versioned dump.
 140: 
 141:     Shape::
 142: 
 143:         {
 144:           "schema_version": 1,
 145:           "adapter": "dap-python",
 146:           "target": "...",
 147:           "created_at": "2026-12-18T09:00:00Z",
 148:           "stopped_reason": "exception",
 149:           "breakpoint": {"file", "line", "exception", "condition"},
 150:           "stack": [{"frame_id", "name", "file", "line"}],
 151:           "scopes": [{"name", "variables": [{"name", "type", "value"}]}],
 152:           "truncated": false
 153:         }
 154:     """
 155:     return {
 156:         "schema_version": DUMP_SCHEMA_VERSION,
 157:         "adapter": adapter,
 158:         "target": _bounded(target, 1000),
 159:         "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
 160:         "stopped_reason": _bounded(stopped_reason, 200),
 161:         "breakpoint": {
 162:             "file": breakpoint.get("file"),
 163:             "line": breakpoint.get("line"),
 164:             "exception": breakpoint.get("exception"),
 165:             "condition": breakpoint.get("condition"),
 166:         },
 167:         "stack": stack,
 168:         "scopes": scopes,
 169:         "truncated": bool(truncated),
 170:     }
 171: 
 172: 
 173: #: Required top-level fields and their expected Python types.
 174: _DUMP_FIELDS = {
 175:     "schema_version": int,
 176:     "adapter": str,
 177:     "target": str,
 178:     "created_at": str,
 179:     "stopped_reason": str,
 180:     "breakpoint": dict,
 181:     "stack": list,
 182:     "scopes": list,
 183:     "truncated": bool,
 184: }
 185: 
 186: 
 187: def validate_dump(dump: dict) -> dict:
 188:     """Raise ``ValueError`` unless ``dump`` matches the schema; else return it."""
 189:     if not isinstance(dump, dict):
 190:         raise ValueError(f"debug dump must be a JSON object, got {type(dump).__name__}")
 191:     for field, expected in _DUMP_FIELDS.items():
 192:         if field not in dump:
 193:             raise ValueError(f"debug dump is missing field {field!r}")
 194:         value = dump[field]
 195:         # bool is an int subclass: reject it where an int is expected.
 196:         if expected is int and isinstance(value, bool):
 197:             raise ValueError(f"debug dump field {field!r} has the wrong type: bool")
 198:         if not isinstance(value, expected):
 199:             raise ValueError(
 200:                 f"debug dump field {field!r} has the wrong type: "
 201:                 f"{type(value).__name__} (expected {expected.__name__})"
 202:             )
 203:     if dump["schema_version"] != DUMP_SCHEMA_VERSION:
 204:         raise ValueError(
 205:             f"unsupported debug dump schema_version: {dump['schema_version']} "
 206:             f"(this build supports {DUMP_SCHEMA_VERSION})"
 207:         )
 208:     for frame in dump["stack"]:
 209:         if not isinstance(frame, dict) or "frame_id" not in frame:
 210:             raise ValueError(f"malformed stack frame: {frame!r}")
 211:     for scope in dump["scopes"]:
 212:         if not isinstance(scope, dict) or not isinstance(scope.get("variables"), list):
 213:             raise ValueError(f"malformed scope: {scope!r}")
 214:     return dump
 215: 
 216: 
 217: def collect_dump(
 218:     adapter: DebugAdapter,
 219:     *,
 220:     target: str,
 221:     breakpoint: dict,
 222:     stopped_reason: str = "",
 223:     max_frames: int = MAX_FRAMES,
 224:     max_variables: int = MAX_VARIABLES_PER_SCOPE,
 225: ) -> dict:
 226:     """Drive ``adapter`` (already stopped at a breakpoint) into a dump.
 227: 
 228:     Stack frames and per-scope variables are capped; the dump records
 229:     ``truncated`` when anything was dropped.
 230:     """
 231:     stack = list(adapter.get_stack())
 232:     truncated = len(stack) > max_frames
 233:     stack = stack[:max_frames]
 234:     scopes: list[dict] = []
 235:     top = stack[0]["frame_id"] if stack else None
 236:     if top is not None:
 237:         raw_scopes = list(adapter.get_scopes(top))
 238:         if len(raw_scopes) > MAX_SCOPES:
 239:             truncated = True
 240:             raw_scopes = raw_scopes[:MAX_SCOPES]
 241:         for scope in raw_scopes:
 242:             variables = list(adapter.get_variables(scope.get("variables_reference", 0)))
 243:             if len(variables) > max_variables:
 244:                 truncated = True
 245:                 variables = variables[:max_variables]
 246:             scopes.append(
 247:                 {
 248:                     "name": _bounded(scope.get("name"), 100),
 249:                     "variables": [
 250:                         {
 251:                             "name": _bounded(var.get("name"), 100),
 252:                             "type": _bounded(var.get("type"), 100),
 253:                             "value": _bounded(var.get("value")),
 254:                         }
 255:                         for var in variables
 256:                     ],
 257:                 }
 258:             )
 259:     return make_dump(
 260:         adapter=adapter.name,
 261:         target=target,
 262:         breakpoint=breakpoint,
 263:         stack=[
 264:             {
 265:                 "frame_id": frame.get("frame_id"),
 266:                 "name": _bounded(frame.get("name"), 200),
 267:                 "file": _bounded(frame.get("file"), 500),
 268:                 "line": frame.get("line"),
 269:             }
 270:             for frame in stack
 271:         ],
 272:         scopes=scopes,
 273:         stopped_reason=stopped_reason,
 274:         truncated=truncated,
 275:     )
 276: 
 277: 
 278: # --------------------------------------------------------------------------- #
 279: # persistence + summaries
 280: # --------------------------------------------------------------------------- #
 281: 
 282: def debug_dir(artifacts_dir: str | Path) -> Path:
 283:     return Path(artifacts_dir) / "artifacts" / DEBUG_DIRNAME
 284: 
 285: 
 286: def write_dump(artifacts_dir: str | Path, dump: dict) -> Path:
 287:     """Validate and persist one dump; returns the written path."""
 288:     validate_dump(dump)
 289:     directory = debug_dir(artifacts_dir)
 290:     directory.mkdir(parents=True, exist_ok=True)
 291:     stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
 292:     path = directory / f"dump-{stamp}-{len(list(directory.glob('dump-*.json')))}.json"
 293:     path.write_text(
 294:         json.dumps(dump, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
 295:     )
 296:     return path
 297: 
 298: 
 299: def load_debug_dumps(artifacts_dir: str | Path) -> list[dict]:
 300:     """All valid dumps under ``<artifacts_dir>/artifacts/debug``, oldest first."""
 301:     directory = debug_dir(artifacts_dir)
 302:     if not directory.is_dir():
 303:         return []
 304:     dumps: list[dict] = []
 305:     for path in sorted(directory.glob("dump-*.json")):
 306:         try:
 307:             dumps.append(validate_dump(json.loads(path.read_text(encoding="utf-8"))))
 308:         except (OSError, ValueError):
 309:             continue  # a corrupt dump must not abort the run
 310:     return dumps
 311: 
 312: 
 313: def summarize_dump(dump: dict, max_chars: int = 2000) -> str:
 314:     """Compact, LLM-oriented rendering of one dump (always bounded)."""
 315:     lines = [
 316:         f"adapter={dump.get('adapter')} stopped={dump.get('stopped_reason') or '-'} "
 317:         f"target={_bounded(dump.get('target'), 200)}"
 318:     ]
 319:     bp = dump.get("breakpoint") or {}
 320:     lines.append(
 350:     if not dumps:
 351:         return ""
 352:     blocks = [summarize_dump(dump) for dump in dumps]
 353:     return ("\n\n".join(blocks))[:max_chars]
 354: 
 355: 
 356: # --------------------------------------------------------------------------- #
 357: # DAP adapter (drives an external Debug Adapter Protocol process)
 358: # --------------------------------------------------------------------------- #
 359: 
 360: class DAPDebugAdapter(DebugAdapter):
 361:     """Drive an external DAP adapter process (debugpy, netcoredbg, ...).
 362: 
 363:     ``command`` is the adapter executable.  ``launch_args`` / ``attach_args``
 364:     are merged into the ``launch`` / ``attach`` request; when ``attach_args``
 365:     is non-empty an ``attach`` request is sent instead of ``launch``.
 366:     Breakpoints must be set before the first continue/step: DAP requires
 367:     ``configurationDone`` after breakpoints, so it is sent lazily.
 368:     """
 369: 
 370:     name = "dap"
 371: 
 372:     def __init__(
 373:         self,
 374:         command: list[str],
 375:         *,
 376:         launch_args: dict | None = None,
 377:         attach_args: dict | None = None,
 378:         cwd: str | None = None,
 379:         timeout: float = 10.0,
 380:     ):
 381:         self.command = list(command)
 382:         self.launch_args = dict(launch_args or {})
 383:         self.attach_args = dict(attach_args or {})
 384:         self.cwd = cwd
 385:         self.timeout = timeout
 386:         self._process = None
 387:         self._client = None
 388:         self._configured = False
 389:         self._thread_id = None
 390:         self._stopped: dict = {}
 391: 
 392:     def _require_client(self) -> DAPClient:
 393:         if self._client is None:
 394:             raise DebugAdapterError("DAP adapter is not started; call start() first")
 395:         return self._client
 396: 
 397:     def start(self, *, target: str) -> None:
 398:         if self._client is not None:
 399:             raise DebugAdapterError("DAP adapter is already started")
 400:         self._process = subprocess.Popen(
 401:             self.command,
 402:             stdin=subprocess.PIPE,
 403:             stdout=subprocess.PIPE,
 404:             cwd=self.cwd,
 405:         )
 406:         try:
 407:             self._client = DAPClient(
 408:                 self._process.stdout, self._process.stdin, timeout=self.timeout
 409:             )
 410:             self._client.start()
 411:             self._client.initialize()
 412:             if self.attach_args:
 413:                 self._client.attach({**self.attach_args, "target": target})
 414:             else:
 415:                 self._client.launch({"program": target, **self.launch_args})
 416:             self._client.wait_event("initialized")
 417:         except BaseException:
 418:             # A failed handshake must not leave the adapter process running.
 419:             self.stop()
 420:             raise
 421: 
 422:     def set_breakpoint(
 423:         self,
 424:         *,
 425:         file: str | None = None,
 426:         line: int | None = None,
 427:         exception: str | None = None,
 428:         condition: str | None = None,
 429:     ) -> None:
 430:         client = self._require_client()
 431:         if exception:
 432:             client.set_exception_breakpoints([exception])
 433:             return
 434:         if not file or line is None:
 435:             raise DebugAdapterError("a source breakpoint needs both file and line")
 436:         breakpoint = {"line": int(line)}
 437:         if condition:
 438:             breakpoint["condition"] = condition
 439:         body = client.set_breakpoints(file, [breakpoint])
 440:         verified = [bp for bp in body.get("breakpoints") or [] if bp.get("verified")]
 441:         if not verified:
 442:             raise DebugAdapterError(f"DAP adapter rejected the breakpoint at {file}:{line}")
 443: 
 444:     def _ensure_configuration_done(self) -> None:
 445:         if not self._configured:
 446:             self._require_client().configuration_done()
 447:             self._configured = True
 448: 
 449:     def _wait_stopped(self) -> dict:
 450:         event = self._require_client().wait_event("stopped")
 451:         self._stopped = event.get("body") or {}
 452:         thread_id = self._stopped.get("threadId")
 453:         if thread_id is not None:
 454:             self._thread_id = thread_id
 455:         return self._stopped
 456: 
 457:     def continue_(self) -> dict:
 458:         self._ensure_configuration_done()
 459:         self._require_client().continue_(self._thread_id or 1)
 460:         return self._wait_stopped()
 461: 
 462:     def step(self, kind: str = "next") -> dict:
 463:         client = self._require_client()
 464:         self._ensure_configuration_done()
 465:         methods = {"next": client.next_, "in": client.step_in, "out": client.step_out}
 466:         try:
 467:             method = methods[kind]
 468:         except KeyError:
 469:             raise ValueError(
 470:                 f"unknown step kind: {kind!r} (expected next/in/out)"
 471:             ) from None
 472:         method(self._thread_id or 1)
 473:         return self._wait_stopped()
 474: 
 475:     def get_stack(self) -> list[dict]:
 476:         body = self._require_client().stack_trace(self._thread_id or 1)
 477:         frames = []
 478:         for frame in body.get("stackFrames") or []:
 479:             source = frame.get("source") or {}
 480:             frames.append(
 481:                 {
 482:                     "frame_id": frame.get("id"),
 483:                     "name": frame.get("name"),
 484:                     "file": source.get("path") or source.get("name"),
 485:                     "line": frame.get("line"),
 486:                 }
 487:             )
 488:         return frames
 489: 
 490:     def get_scopes(self, frame_id: int) -> list[dict]:
 491:         body = self._require_client().scopes(frame_id)
 492:         return [
 493:             {
 494:                 "name": scope.get("name"),
 495:                 "variables_reference": scope.get("variablesReference", 0),
 496:             }
 497:             for scope in body.get("scopes") or []
 498:         ]
 499: 
 500:     def get_variables(self, variables_reference: int) -> list[dict]:
 501:         if not variables_reference:
 502:             return []
 503:         body = self._require_client().variables(variables_reference)
 504:         return [
 505:             {"name": var.get("name"), "type": var.get("type"), "value": var.get("value")}
 506:             for var in body.get("variables") or []
 507:         ]
 508: 
 509:     def stop(self) -> None:
 510:         client, process = self._client, self._process
 511:         self._client = None
 512:         self._process = None
 513:         self._configured = False
 514:         self._thread_id = None
 515:         self._stopped = {}
 516:         if client is not None:
 517:             client.disconnect(terminate_debuggee=True, timeout=2.0)
 518:         if process is not None:
 519:             try:
 520:                 process.terminate()
 521:                 process.wait(timeout=5)
 522:             except Exception:  # noqa: BLE001 - best effort cleanup
 523:                 try:
 524:                     process.kill()
 525:                     process.wait(timeout=5)
 526:                 except Exception:  # noqa: BLE001
 527:                     pass
 528:             for stream in (process.stdin, process.stdout):
 529:                 try:
 530:                     if stream is not None:
 531:                         stream.close()
 532:                 except OSError:
 533:                     pass
 534:         if client is not None:
 535:             client.join(timeout=2)
 536: 
 537: 
 538: register_debug_adapter("dap", DAPDebugAdapter)
 539: 
 540: 
 541: # --------------------------------------------------------------------------- #
 542: # IDE (VS Code) configuration generation
 543: # --------------------------------------------------------------------------- #
 544: 
 545: #: Per-adapter launch configuration templates.
 546: _LAUNCH_TEMPLATES = {
 547:     "null": [
 548:         {
 549:             "name": "bugfix-loop: attach (manual)",
 550:             "type": "node",

 succeeded in 307ms:
   1: """Unity Editor automation through the third-party uloop CLI.
   2: 
   3: uloop (Unity package ``io.github.hatayama.uloopmcp`` plus a CLI) talks to the
   4: editor's CLI Loop Server.  This module wraps it for the debug probe:
   5: 
   6: - :class:`UloopClient` - a thin, injectable subprocess wrapper that parses
   7:   uloop's JSON replies and fails loudly on ``Success != true``;
   8: - :class:`UloopDebugAdapter` - maps pause points, stepping and watch values
   9:   onto the :class:`~bugfix_loop.probe.DebugAdapter` interface.
  10: 
  11: The Unity editor must already be open with the target project loaded;
  12: ``project_path`` points at that project (not at a verification sandbox).
  13: """
  14: 
  15: from __future__ import annotations
  16: 
  17: import json
  18: import os
  19: import re
  20: import subprocess
  21: 
  22: from .probe import DebugAdapter, DebugAdapterError, register_debug_adapter
  23: 
  24: #: Environment variable overriding the uloop executable (or command prefix).
  25: ULOOP_ENV = "ULOOP_EXECUTABLE"
  26: 
  27: _ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")
  28: 
  29: 
  30: class UloopError(DebugAdapterError):
  31:     """uloop is missing, failed, timed out or returned malformed output."""
  32: 
  33: 
  34: def _parse_json(text: str) -> dict:
  35:     """Extract the first JSON object from possibly noisy uloop output."""
  36:     text = _ANSI_RE.sub("", text)
  37:     start, end = text.find("{"), text.rfind("}")
  38:     if start < 0 or end <= start:
  39:         raise UloopError(f"uloop returned no JSON: {text[-2000:]}")
  40:     try:
  41:         data = json.loads(text[start : end + 1])
  42:     except json.JSONDecodeError as exc:
  43:         raise UloopError(f"uloop returned invalid JSON: {exc}: {text[-2000:]}") from exc
  44:     if not isinstance(data, dict):
  45:         raise UloopError(f"uloop returned a non-object JSON payload: {data!r}")
  46:     return data
  47: 
  48: 
  49: class UloopClient:
  50:     """Run uloop commands and parse their JSON replies.
  51: 
  52:     ``executable`` is a command prefix: a string (``"uloop"``) or a list
  53:     (tests use ``[python, fake_uloop.py]``).  Defaults to ``$ULOOP_EXECUTABLE``
  54:     then ``uloop`` on PATH.
  55:     """
  56: 
  57:     def __init__(self, executable=None, *, project_path=None, timeout: float = 120):
  58:         if executable is None:
  59:             executable = os.environ.get(ULOOP_ENV) or "uloop"
  60:         self.command = [executable] if isinstance(executable, str) else list(executable)
  61:         self.project_path = project_path
  62:         self.timeout = timeout
  63: 
  64:     def run(self, *args, timeout: float | None = None) -> dict:
  65:         command = [*self.command, *[str(arg) for arg in args]]
  66:         if self.project_path:
  67:             command += ["--project-path", str(self.project_path)]
  68:         try:
  69:             proc = subprocess.run(
  70:                 command,
  71:                 capture_output=True,
  72:                 text=True,
  73:                 timeout=timeout or self.timeout,
  74:                 encoding="utf-8",
  75:                 errors="replace",
  76:             )
  77:         except (OSError, subprocess.TimeoutExpired) as exc:
  78:             raise UloopError(f"cannot run uloop {args}: {exc}") from exc
  79:         output = (proc.stdout or "") + (proc.stderr or "")
  80:         if proc.returncode != 0:
  81:             raise UloopError(
  82:                 f"uloop {' '.join(str(arg) for arg in args)} failed "
  83:                 f"(exit {proc.returncode}): {output[-2000:]}"
  84:             )
  85:         data = _parse_json(output)
  86:         if "Success" in data and data["Success"] is not True:
  87:             raise UloopError(
  88:                 f"uloop {' '.join(str(arg) for arg in args)} reported failure: "
  89:                 f"{data.get('Error') or data.get('ErrorMessage') or data}"
  90:             )
  91:         return data
  92: 
  93:     def status(self) -> dict:
  94:         return self.run("status")
  95: 
  96: 
  97: class UloopDebugAdapter(DebugAdapter):
  98:     """Probe adapter backed by uloop pause points and watch expressions.
  99: 
 100:     Not DAP: there is no full locals protocol.  Variables come from the watch
 101:     expressions registered in ``start`` (the ``watch`` scope), and the call
 102:     stack from ``execute-dynamic-code``.
 103:     """
 104: 
 105:     name = "uloop-unity"
 106: 
 107:     #: Cap on dynamic-code output kept in the dump (the probe caps again).
 108:     MAX_STACK_CHARS = 20_000
 109: 
 110:     def __init__(self, client: UloopClient | None = None, *, watch_expressions=None):
 111:         self.client = client or UloopClient()
 112:         self.watch_expressions = list(watch_expressions or [])
 113:         self._armed = False
 114:         self._paused = False
 115:         self._watch_ids: list[str] = []
 116: 
 117:     def start(self, *, target: str) -> None:
 118:         status = self.client.status()
 119:         if status.get("Ready") is not True:
 120:             raise DebugAdapterError(
 121:                 f"Unity editor is not ready for uloop (status={status}); "
 122:                 "open the project in Unity first"
 123:             )
 124:         for index, expression in enumerate(self.watch_expressions):
 125:             watch_id = f"bugfix-watch-{index}"
 126:             self.client.run("enable-watch", "--expression", expression, "--id", watch_id)
 127:             self._watch_ids.append(watch_id)
 128:         self._armed = False
 129:         self._paused = False
 130: 
 131:     def set_breakpoint(
 132:         self,
 133:         *,
 134:         file: str | None = None,
 135:         line: int | None = None,
 136:         exception: str | None = None,
 137:         condition: str | None = None,
 138:     ) -> None:
 139:         if exception:
 140:             raise DebugAdapterError(
 141:                 "the uloop adapter does not support exception breakpoints"
 142:             )
 143:         if not file or line is None:
 144:             raise DebugAdapterError("a uloop pause point needs both file and line")
 145:         args = ["enable-pause-point", "--file", file, "--line", str(line)]
 146:         if condition:
 147:             args += ["--hit-when", condition]
 148:         self.client.run(*args)
 149:         self._armed = True
 150:         self._paused = False
 151: 
 152:     def continue_(self) -> dict:
 153:         if not self._armed:
 154:             raise DebugAdapterError("no pause point armed; call set_breakpoint first")
 155:         self.client.run("await-pause-point")
 156:         self._paused = True
 157:         return {"reason": "pause-point", "threadId": 1}
 158: 
 159:     def step(self, kind: str = "next") -> dict:
 160:         if not self._paused:
 161:             raise DebugAdapterError("not paused; cannot step")
 162:         if kind not in ("next", "in", "out"):
 163:             raise ValueError(f"unknown step kind: {kind!r} (expected next/in/out)")
 164:         # Unity's Play Mode offers a single frame step; all kinds map to it.
 165:         self.client.run("control-play-mode", "--action", "Step")
 166:         return {"reason": "step", "threadId": 1}
 167: 
 168:     def get_stack(self) -> list[dict]:
 169:         data = self.client.run(
 170:             "execute-dynamic-code", "--code", "return System.Environment.StackTrace;"
 171:         )
 172:         text = str(data.get("Result") or "")[: self.MAX_STACK_CHARS]
 173:         frames: list[dict] = []
 174:         for raw in text.splitlines():
 175:             line = raw.strip()
 176:             if not line.startswith("at "):
 177:                 continue
 178:             location = line[3:]
 179:             file_name, number = None, None
 180:             match = re.search(r"\bin ([^()]+?):(\d+)$", location) or re.search(
 181:                 r"\(([^()]+?):(\d+)\)$", location
 182:             )
 183:             if match:
 184:                 file_name, number = match.group(1), int(match.group(2))
 185:             frames.append(
 186:                 {
 187:                     "frame_id": len(frames) + 1,
 188:                     "name": location,
 189:                     "file": file_name,
 190:                     "line": number,
 191:                 }
 192:             )
 193:         return frames
 194: 
 195:     def get_scopes(self, frame_id: int) -> list[dict]:
 196:         if not self._watch_ids:
 197:             return []
 198:         return [{"name": "watch", "variables_reference": 1}]
 199: 
 200:     def get_variables(self, variables_reference: int) -> list[dict]:
 201:         if variables_reference != 1 or not self._watch_ids:
 202:             return []
 203:         data = self.client.run("get-watch-values")
 204:         variables = []
 205:         for item in data.get("Values") or data.get("Watches") or []:
 206:             if not isinstance(item, dict):
 207:                 continue
 208:             variables.append(
 209:                 {
 210:                     "name": str(item.get("Id") or item.get("Expression") or "watch"),
 211:                     "type": str(item.get("Type") or ""),
 212:                     "value": str(item.get("Value")),
 213:                 }
 214:             )
 215:         return variables
 216: 
 217: 
 218: register_debug_adapter("uloop-unity", UloopDebugAdapter)
 219: 
 220: __all__ = ["ULOOP_ENV", "UloopClient", "UloopDebugAdapter", "UloopError"]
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
 114:     def test_write_and_load_roundtrip(self):
 115:         with tempfile.TemporaryDirectory() as tmp:
 116:             first = probe.make_dump(
 117:                 adapter="fake", target="t", breakpoint={}, stack=[], scopes=[]
 118:             )
 119:             second = probe.make_dump(
 120:                 adapter="fake", target="t2", breakpoint={}, stack=[], scopes=[]
 121:             )
 122:             path = probe.write_dump(tmp, first)
 123:             probe.write_dump(tmp, second)
 124:             self.assertTrue(path.is_file())
 125:             loaded = probe.load_debug_dumps(tmp)
 126:             self.assertEqual([dump["target"] for dump in loaded], ["t", "t2"])
 127: 
 128:     def test_corrupt_dump_is_ignored(self):
 129:         with tempfile.TemporaryDirectory() as tmp:
 130:             directory = probe.debug_dir(tmp)
 131:             directory.mkdir(parents=True)
 132:             (directory / "dump-1.json").write_text("{not json", encoding="utf-8")
 133:             (directory / "dump-2.json").write_text(
 134:                 json.dumps({"schema_version": probe.DUMP_SCHEMA_VERSION}),
 135:                 encoding="utf-8",
 136:             )
 137:             self.assertEqual(probe.load_debug_dumps(tmp), [])
 138: 
 139:     def test_summarize_is_bounded_and_mentions_top_frame(self):
 140:         dump = probe.make_dump(
 141:             adapter="fake",
 142:             target="game.exe",
 143:             stopped_reason="exception",
 144:             breakpoint={"file": "a.py", "line": 3},
 145:             stack=[{"frame_id": 1, "name": "boom", "file": "a.py", "line": 3}],
 146:             scopes=[
 147:                 {
 148:                     "name": "locals",
 149:                     "variables": [{"name": "x", "type": "int", "value": "1"}],
 150:                 }
 151:             ],
 152:         )
 153:         text = probe.summarize_dump(dump, max_chars=120)
 154:         self.assertLessEqual(len(text), 120)
 155:         self.assertIn("boom", text)
 156: 
 157:     def test_debug_context_is_empty_without_dumps(self):
 158:         with tempfile.TemporaryDirectory() as tmp:
 159:             self.assertEqual(probe.debug_context(tmp), "")
 160: 
 161: 
 162: class DAPClientTests(unittest.TestCase):
 163:     def test_message_roundtrip(self):
 164:         payload = {"seq": 1, "type": "request", "command": "initialize"}
 165:         raw = dap.encode_message(payload)
 166:         self.assertTrue(raw.startswith(b"Content-Length: "))
 167:         self.assertEqual(dap.read_message(io.BytesIO(raw)), payload)
 168: 
 169:     def test_eof_and_malformed_frames(self):
 170:         self.assertIsNone(dap.read_message(io.BytesIO(b"")))
 171:         cases = {
 172:             "missing length": b"X: 1\r\n\r\n{}",
 173:             "bad length": b"Content-Length: nope\r\n\r\n{}",
 174:             "truncated header": b"Content-Length: 3",
 175:             "truncated body": b"Content-Length: 10\r\n\r\n{}",
 176:             "invalid json": b"Content-Length: 4\r\n\r\nnope",
 177:             "not an object": b"Content-Length: 2\r\n\r\n[]",
 178:         }
 179:         for label, raw in cases.items():
 180:             with self.subTest(label), self.assertRaises(dap.DAPError):
 181:                 dap.read_message(io.BytesIO(raw))
 182: 
 183:     def test_dap_start_failure_cleans_up_the_process(self):
 184:         command = [
 185:             sys.executable,
 186:             str(Path(__file__).with_name("fake_dap_adapter.py")),
 187:         ]
 188:         adapter = probe.DAPDebugAdapter(command, timeout=0.3)
 189:         with mock.patch.dict(os.environ, {"FAKE_DAP_SILENT": "1"}):
 190:             with self.assertRaises(dap.DAPError):
 191:                 adapter.start(target="game.py")
 192:         self.assertIsNone(adapter._process)
 193:         self.assertIsNone(adapter._client)
 194: 
 195:     def test_dap_adapter_session(self):
 196:         command = [
 197:             sys.executable,
 198:             str(Path(__file__).with_name("fake_dap_adapter.py")),
 199:         ]
 200:         adapter = probe.DAPDebugAdapter(command, timeout=10)
 201:         try:
 202:             adapter.start(target="game.py")
 203:             adapter.set_breakpoint(file="game.py", line=3)
 204:             stopped = adapter.continue_()
 205:             self.assertEqual(stopped["reason"], "breakpoint")
 206:             dump = probe.collect_dump(
 207:                 adapter,
 208:                 target="game.py",
 209:                 breakpoint={"file": "game.py", "line": 3},
 210:                 stopped_reason=stopped["reason"],
 211:             )
 212:             probe.validate_dump(dump)
 213:             self.assertEqual(dump["stack"][0]["name"], "boom")
 214:             self.assertEqual(dump["scopes"][0]["variables"][0]["value"], "42")
 215:             before = adapter.get_stack()[0]["line"]
 216:             stepped = adapter.step()
 217:             self.assertEqual(stepped["reason"], "step")
 218:             self.assertEqual(adapter.get_stack()[0]["line"], before + 1)
 219:         finally:
 220:             adapter.stop()
 221: 
 222: 
 223: class VscodeConfigTests(unittest.TestCase):
 224:     def test_creates_both_files(self):
 225:         with tempfile.TemporaryDirectory() as tmp:
 226:             paths = probe.write_vscode_configs(tmp, adapter="dap-python")
 227:             self.assertTrue(all(Path(path).is_file() for path in paths))
 228:             launch = json.loads(
 229:                 (Path(tmp) / ".vscode" / "launch.json").read_text(encoding="utf-8")
 230:             )
 231:             self.assertEqual(launch["version"], "0.2.0")
 232:             self.assertIn(
 233:                 "bugfix-loop: Python",
 234:                 [config["name"] for config in launch["configurations"]],
 235:             )
 236:             tasks = json.loads(
 237:                 (Path(tmp) / ".vscode" / "tasks.json").read_text(encoding="utf-8")
 238:             )
 239:             self.assertIn(
 240:                 "bugfix-loop: run task", [task["label"] for task in tasks["tasks"]]
 241:             )
 242:             self.assertTrue(
 243:                 any(item.get("id") == "bugfixTask" for item in tasks["inputs"])
 244:             )
 245: 
 246:     def test_merges_and_is_idempotent(self):
 247:         with tempfile.TemporaryDirectory() as tmp:
 248:             vscode = Path(tmp) / ".vscode"
 249:             vscode.mkdir()
 250:             (vscode / "launch.json").write_text(
 251:                 json.dumps(
 252:                     {"version": "0.2.0", "configurations": [{"name": "mine"}]}
 253:                 ),
 254:                 encoding="utf-8",
 255:             )
 256:             probe.write_vscode_configs(tmp)
 257:             probe.write_vscode_configs(tmp)
 258:             launch = json.loads((vscode / "launch.json").read_text(encoding="utf-8"))
 259:             names = [config["name"] for config in launch["configurations"]]
 260:             self.assertEqual(names[0], "mine")
 261:             self.assertEqual(len(names), len(set(names)))
 262:             tasks = json.loads((vscode / "tasks.json").read_text(encoding="utf-8"))
 263:             labels = [task["label"] for task in tasks["tasks"]]
 264:             self.assertEqual(len(labels), len(set(labels)))
 265: 
 266:     def test_invalid_existing_json_fails_loudly(self):
 267:         with tempfile.TemporaryDirectory() as tmp:
 268:             vscode = Path(tmp) / ".vscode"
 269:             vscode.mkdir()
 270:             (vscode / "launch.json").write_text("not json", encoding="utf-8")
 271:             with self.assertRaises(ValueError):
 272:                 probe.write_vscode_configs(tmp)
 273:             # The broken file is left untouched instead of being overwritten.
 274:             self.assertEqual(
 275:                 (vscode / "launch.json").read_text(encoding="utf-8"), "not json"
 276:             )
 277: 
 278: 
 279: if __name__ == "__main__":
 280:     unittest.main()

 succeeded in 365ms:
diff --git a/src/bugfix_loop/nodes.py b/src/bugfix_loop/nodes.py
index 460136e..0d3dce3 100644
--- a/src/bugfix_loop/nodes.py
+++ b/src/bugfix_loop/nodes.py
@@ -11,9 +11,13 @@ import json
 import re
 from pathlib import Path
 
+from .adapters import get_test_adapter
 from .llm import LLM
+from .probe import debug_context
 from .state import BugFixState
 from .tools import (
+    DEFAULT_TIMEOUT,
+    archive_artifact,
     check_rel_path,
     extract_keywords,
     grep_repo,
@@ -139,12 +143,20 @@ def locate(state: BugFixState) -> dict:
         f"Grep hits:\n" + "\n".join(evidence_lines[:30]) +
         "\n\nFile snippets:\n" + "\n\n".join(snippets)[:12_000]
     )
+    artifacts_dir = state.get("artifacts_dir") or ""
+    debug_text = debug_context(artifacts_dir) if artifacts_dir else ""
+    if debug_text:
+        user += f"\n\nDebug probe dumps:\n{debug_text}"
     data = _parse_json(llm.complete(system, user, json_mode=True))
     suspects = [s for s in data.get("suspects", []) if isinstance(s, str)]
     return {
         "hypothesis": data.get("hypothesis", ""),
         "suspects": suspects or state.get("suspects", []),
-        "log": [f"locate: {len(hits)} grep hits, suspects={suspects[:3]}"],
+        "log": [
+            f"locate: {len(hits)} grep hits"
+            + (", debug dumps attached" if debug_text else "")
+            + f", suspects={suspects[:3]}"
+        ],
     }
 
 
@@ -211,12 +223,47 @@ def verify(state: BugFixState) -> dict:
     build_cmd = (state.get("build_cmd") or "").strip()
     test_cmd = (state.get("test_cmd") or "").strip()
 
+    #: Full command output is archived; only the tail goes back into state.
+    output_limit = 20_000
+    artifacts_dir = state.get("artifacts_dir")
+    manifest: list[dict] = []
+
+    def tail(text: str) -> str:
+        return text[-output_limit:]
+
+    def archive(name, data, kind="text", source=""):
+        if not artifacts_dir:
+            return
+        manifest.append(
+            archive_artifact(artifacts_dir, name, data, kind=kind, source=source)
+        )
+
+    def archive_globs(sandbox_root):
+        for pattern in state.get("artifact_globs") or []:
+            try:
+                matches = sorted(Path(sandbox_root).glob(pattern))
+            except (OSError, ValueError):
+                continue
+            for path in matches:
+                if not path.is_file():
+                    continue
+                kind = (
+                    "report"
+                    if path.suffix.lower() in {".xml", ".json"}
+                    else "file"
+                )
+                try:
+                    archive(path.name, path.read_bytes(), kind, f"glob:{pattern}")
+                except OSError:
+                    continue
+
     if not repo or not patch.strip():
         return {
             "verify_ok": False,
             "verify_output": "nothing to verify: repo or patch is empty",
             "attempts": attempts + 1,
             "log": ["verify: skipped (empty repo or patch)"],
+            "artifact_manifest": manifest,
         }
     if not test_cmd:
         # No defect test means no evidence: a patch that merely keeps a green
@@ -226,11 +273,28 @@ def verify(state: BugFixState) -> dict:
             "verify_output": "cannot prove fix: no test_cmd configured",
             "attempts": attempts + 1,
             "log": ["verify: cannot_prove_fix (no test_cmd)"],
+            "artifact_manifest": manifest,
         }
 
+    adapter_name = (state.get("adapter") or "shell").strip()
+    try:
+        test_adapter = get_test_adapter(adapter_name)
+    except ValueError as exc:
+        return {
+            "verify_ok": False,
+            "verify_output": str(exc),
+            "attempts": attempts + 1,
+            "log": [f"verify: unknown test adapter {adapter_name!r}"],
+            "artifact_manifest": manifest,
+        }
+    timeout = int(state.get("test_timeout") or DEFAULT_TIMEOUT)
+    repeat = int(state.get("repeat") or 1)
+
     repo_path = str(Path(repo).expanduser().resolve())
     try:
-        with repo_sandbox(repo_path) as sandbox:
+        with repo_sandbox(
+            repo_path, extra_ignores=tuple(state.get("ignore") or ())
+        ) as sandbox:
             sandbox_str = str(sandbox)
             # Validate every target inside the copy *before running anything*:
             # -p1-stripped header paths plus the declared patch_files.  A
@@ -243,15 +307,20 @@ def verify(state: BugFixState) -> dict:
             for rel in targets:
                 safe_repo_path(sandbox_str, rel)
 
-            code, output = run_cmd(test_cmd, cwd=sandbox_str)
+            code, output = test_adapter(
+                test_cmd, cwd=sandbox_str, timeout=timeout, max_output=None
+            )
+            archive("verify-pre-patch.log", output, source="pre-patch test")
+            archive_globs(sandbox_str)
             if code == 0:
                 return {
                     "verify_ok": False,
-                    "verify_output": output,
+                    "verify_output": tail(output),
                     "attempts": attempts + 1,
                     "log": ["verify: cannot_prove_fix (defect test is green before the patch)"],
+                    "artifact_manifest": manifest,
                 }
-            pre_code, pre_output = code, output
+            pre_code, pre_output = code, tail(output)
 
             patch_problem = patch_unavailable_reason()
             if patch_problem:
@@ -265,11 +334,13 @@ def verify(state: BugFixState) -> dict:
                         f"verify: pre-patch red (exit={pre_code})",
                         "verify: cannot_prove_fix (patch unavailable)",
                     ],
+                    "artifact_manifest": manifest,
                 }
 
             code, apply_output = run_cmd(
                 "patch -p1 --batch --forward", cwd=sandbox_str, input_text=patch
             )
+            archive("verify-patch.log", apply_output, source="patch apply")
             if code != 0:
                 return {
                     "verify_ok": False,
@@ -281,28 +352,56 @@ def verify(state: BugFixState) -> dict:
                         f"verify: pre-patch red (exit={pre_code})",
                         f"verify: patch apply failed (exit={code})",
                     ],
+                    "artifact_manifest": manifest,
                 }
 
             log = [f"verify: pre-patch red (exit={pre_code})", "verify: patch applied"]
             if build_cmd:
                 code, output = run_cmd(build_cmd, cwd=sandbox_str)
+                archive("verify-build.log", output, source="build")
                 if code != 0:
                     return {
                         "verify_ok": False,
-                        "verify_output": output,
+                        "verify_output": tail(output),
                         "attempts": attempts + 1,
                         "log": log + [f"verify: post-patch build failed (exit={code})"],
+                        "artifact_manifest": manifest,
                     }
-            code, output = run_cmd(test_cmd, cwd=sandbox_str)
-            ok = code == 0
-            log.append(
-                "verify: post-patch green" if ok else f"verify: post-patch still failing (exit={code})"
-            )
+            failures = 0
+            for iteration in range(1, repeat + 1):
+                code, output = test_adapter(
+                    test_cmd, cwd=sandbox_str, timeout=timeout, max_output=None
+                )
+                archive(
+                    f"verify-post-patch-{iteration}.log",
+                    output,
+                    source=f"post-patch test (iteration {iteration})",
+                )
+                archive_globs(sandbox_str)
+                if code != 0:
+                    failures = iteration
+                    break
+            ok = failures == 0
+            if repeat > 1:
+                note = (
+                    f"verify: post-patch green ({repeat} runs)"
+                    if ok
+                    else f"verify: post-patch still failing "
+                    f"(exit={code}, iteration {failures}/{repeat})"
+                )
+                log.append(note)
+            else:
+                log.append(
+                    "verify: post-patch green"
+                    if ok
+                    else f"verify: post-patch still failing (exit={code})"
+                )
             return {
                 "verify_ok": ok,
-                "verify_output": output,
+                "verify_output": tail(output),
                 "attempts": attempts + (0 if ok else 1),
                 "log": log,
+                "artifact_manifest": manifest,
             }
     except (OSError, ValueError) as exc:
         return {
@@ -310,6 +409,7 @@ def verify(state: BugFixState) -> dict:
             "verify_output": f"verify failed: {exc}",
             "attempts": attempts + 1,
             "log": [f"verify: unsafe or unreadable patch/repo: {exc}"],
+            "artifact_manifest": manifest,
         }
 
 
diff --git a/src/bugfix_loop/runner.py b/src/bugfix_loop/runner.py
index d651d96..cfc0a8e 100644
--- a/src/bugfix_loop/runner.py
+++ b/src/bugfix_loop/runner.py
@@ -38,6 +38,14 @@ from .tools import (
 
 THREADS_DIRNAME = ".bugfix-loop"
 
+#: Version of the on-disk ``state.json`` schema.  Threads written before the
+#: field existed are treated as version 1.  Bump this whenever a persisted
+#: field changes shape and register a migration step below.
+STATE_SCHEMA_VERSION = 1
+
+#: Migration steps keyed by the version they upgrade *from* (v -> v + 1).
+_STATE_MIGRATIONS: dict[int, object] = {}
+
 #: thread ids become directory names: path-safe characters only, no ``..``.
 THREAD_ID_RE = re.compile(r"[A-Za-z0-9._-]+")
 THREAD_ID_MAX_LEN = 60
@@ -67,7 +75,10 @@ _RESULT_FIELDS = (
 )
 
 #: Task fields that must be strings when present.
-_STR_TASK_FIELDS = ("bug", "repo", "test_cmd", "build_cmd")
+_STR_TASK_FIELDS = ("bug", "repo", "test_cmd", "build_cmd", "adapter")
+
+#: Optional project-level config (task fields always win over it).
+PROJECT_CONFIG_FILENAME = ".bugfix-loop.toml"
 
 
 # --------------------------------------------------------------------------- #
@@ -355,6 +366,71 @@ def _check_task_types(data: dict) -> None:
         raise ValueError(
             f"task field 'allow_write' must be a bool, got {data.get('allow_write')!r}"
         )
+    for key in ("test_timeout", "repeat"):
+        if key in data:
+            value = data[key]
+            if isinstance(value, bool) or not isinstance(value, int) or value < 1:
+                raise ValueError(f"task field {key!r} must be an int >= 1, got {value!r}")
+    for key in ("ignore", "artifact_globs"):
+        value = data.get(key)
+        if value is not None and (
+            not isinstance(value, list)
+            or not all(isinstance(item, str) for item in value)
+        ):
+            raise ValueError(
+                f"task field {key!r} must be a list of strings, got {value!r}"
+            )
+
+
+def load_project_config(repo: str | Path) -> dict:
+    """Read ``<repo>/.bugfix-loop.toml`` into task-field-shaped defaults.
+
+    Recognised keys (all optional)::
+
+        [test]
+        timeout = 600        # -> test_timeout
+        repeat = 3           # -> repeat
+        adapter = "shell"    # -> adapter
+        ignore = ["Library", "Temp"]  # -> ignore
+
+    Task fields always win over these defaults.  On Python 3.10 (no
+    ``tomllib``) the config is skipped with a stderr warning instead of
+    failing the run.
+    """
+    path = Path(repo).expanduser() / PROJECT_CONFIG_FILENAME
+    if not path.is_file():
+        return {}
+    try:
+        import tomllib
+    except ModuleNotFoundError:  # Python 3.10: no stdlib TOML parser
+        print(
+            f"bugfix-loop: warning: {PROJECT_CONFIG_FILENAME} ignored "
+            "(TOML config needs Python 3.11+)",
+            file=sys.stderr,
+        )
+        return {}
+    try:
+        data = tomllib.loads(path.read_text(encoding="utf-8"))
+    except (OSError, ValueError) as exc:
+        raise ValueError(f"cannot read {path}: {exc}") from exc
+    test = data.get("test") or {}
+    if not isinstance(test, dict):
+        raise ValueError(f"{path}: [test] must be a table")
+    config: dict = {}
+    for key, field in (("timeout", "test_timeout"), ("repeat", "repeat"), ("adapter", "adapter")):
+        if key in test:
+            config[field] = test[key]
+    if "ignore" in test:
+        config["ignore"] = test["ignore"]
+    return config
+
+
+def _apply_project_config(task: dict, config: dict) -> dict:
+    """Fill task fields from project config (explicit task fields win)."""
+    merged = dict(task)
+    for key, value in config.items():
+        merged.setdefault(key, value)
+    return merged
 
 
 def load_task(path: str | Path) -> dict:
@@ -418,6 +494,7 @@ def save_state(home: str | Path, thread_id: str, state: dict) -> Path:
         if not _json_safe(value):
             raise ValueError(f"state field {key!r} is not JSON-serialisable")
         clean[key] = value
+    clean["schema_version"] = STATE_SCHEMA_VERSION
     path = state_path(home, thread_id)
     path.parent.mkdir(parents=True, exist_ok=True)
     tmp = path.with_name(path.name + ".tmp")
@@ -440,7 +517,42 @@ def load_state(home: str | Path, thread_id: str) -> dict:
     path = state_path(home, thread_id)
     if not path.is_file():
         raise _thread_not_found(home, thread_id)
-    return json.loads(path.read_text(encoding="utf-8"))
+    state = json.loads(path.read_text(encoding="utf-8"))
+    if not isinstance(state, dict):
+        raise ValueError(f"thread {thread_id!r} state is not a JSON object: {path}")
+    return migrate_state(state, thread_id)
+
+
+def migrate_state(state: dict, thread_id: str = "?") -> dict:
+    """Upgrade ``state`` to :data:`STATE_SCHEMA_VERSION`, or refuse loudly.
+
+    A missing version means a legacy thread (version 1).  Newer versions are
+    rejected instead of being silently misread, and every downgrade step must
+    exist in ``_STATE_MIGRATIONS``.
+    """
+    version = state.get("schema_version", 1)
+    if isinstance(version, bool) or not isinstance(version, int) or version < 1:
+        raise ValueError(
+            f"thread {thread_id!r} has an invalid schema_version: {version!r}"
+        )
+    if version > STATE_SCHEMA_VERSION:
+        raise ValueError(
+            f"thread {thread_id!r} was written by a newer bugfix-loop "
+            f"(schema_version={version}, this build supports up to "
+            f"{STATE_SCHEMA_VERSION}); upgrade the CLI to open it"
+        )
+    migrated = dict(state)
+    while version < STATE_SCHEMA_VERSION:
+        step = _STATE_MIGRATIONS.get(version)
+        if step is None:
+            raise ValueError(
+                f"thread {thread_id!r} has schema_version={version} but no "
+                f"migration step to {version + 1} is registered"
+            )
+        migrated = step(migrated)
+        version += 1
+    migrated["schema_version"] = STATE_SCHEMA_VERSION
+    return migrated
 
 
 # --------------------------------------------------------------------------- #
@@ -482,6 +594,8 @@ def run_task(
 ) -> dict:
     """Run one task to a terminal state (or the human gate) and persist it."""
     task = load_task(task_path)
+    task = _apply_project_config(task, load_project_config(task.get("repo") or "."))
+    _check_task_types(task)
     if max_attempts is not None:
         if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
             raise ValueError(f"max_attempts must be an int >= 1, got {max_attempts!r}")
@@ -589,6 +703,7 @@ def inspect(thread_id: str, home: str | Path = ".") -> dict:
         "review_verdict": state.get("review_verdict"),
         "report": state.get("report"),
         "artifacts": state.get("artifacts"),
+        "artifact_manifest": state.get("artifact_manifest") or [],
         "log": log[-10:],
     }
 
diff --git a/src/bugfix_loop/state.py b/src/bugfix_loop/state.py
index dedf487..752c670 100644
--- a/src/bugfix_loop/state.py
+++ b/src/bugfix_loop/state.py
@@ -21,6 +21,11 @@ class BugFixState(TypedDict, total=False):
     build_cmd: str                 # optional build command
     max_attempts: int
     allow_write: bool              # write patch files into the repo
+    adapter: str                   # test adapter name (default: shell)
+    test_timeout: int              # seconds per test command (default: tools.DEFAULT_TIMEOUT)
+    repeat: int                    # post-patch test must pass this many times in a row
+    ignore: list[str]              # extra sandbox/grep ignores (globs, project config)
+    artifact_globs: list[str]      # files matched in the sandbox are archived per run
 
     # --- runtime control ---
     phase: str                     # "fix" | "finalize" | "rework"
@@ -59,4 +64,5 @@ class BugFixState(TypedDict, total=False):
     status: str                    # running | awaiting_approval | done | failed
     report: str
     artifacts: Annotated[list[str], operator.add]   # append-only across nodes
+    artifact_manifest: Annotated[list[dict], operator.add]  # archived artifacts (path/kind/size/source)
     log: Annotated[list[str], operator.add]
diff --git a/tests/test_bugfix_loop.py b/tests/test_bugfix_loop.py
index faaf66e..d014084 100644
--- a/tests/test_bugfix_loop.py
+++ b/tests/test_bugfix_loop.py
@@ -30,7 +30,9 @@ from unittest import mock
 sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
 
 from bugfix_loop import llm as llm_mod  # noqa: E402
+from bugfix_loop import adapters as adapters_mod  # noqa: E402
 from bugfix_loop import runner as runner_mod  # noqa: E402
+from bugfix_loop import tools as tools_mod  # noqa: E402
 from bugfix_loop.llm import (  # noqa: E402
     AnthropicLLM,
     LLMPermanentError,
@@ -350,6 +352,236 @@ class BugFixLoopTests(unittest.TestCase):
         state_file = self.home / ".bugfix-loop" / "threads" / result["thread_id"] / "state.json"
         self.assertTrue(state_file.is_file())
 
+    # -- iteration 05: state schema versioning -------------------------
+
+    def _write_raw_state(self, thread_id, state):
+        path = runner_mod.state_path(self.home, thread_id)
+        path.parent.mkdir(parents=True, exist_ok=True)
+        path.write_text(json.dumps(state), encoding="utf-8")
+
+    def test_legacy_state_without_version_is_migrated(self):
+        self._write_raw_state("legacy", {"status": "done", "log": []})
+        state = load_state(self.home, "legacy")
+        self.assertEqual(state["schema_version"], runner_mod.STATE_SCHEMA_VERSION)
+
+    def test_newer_state_version_is_rejected(self):
+        future = runner_mod.STATE_SCHEMA_VERSION + 1
+        self._write_raw_state("future", {"schema_version": future})
+        with self.assertRaises(ValueError) as raised:
+            load_state(self.home, "future")
+        self.assertIn(str(future), str(raised.exception))
+        self.assertIn(str(runner_mod.STATE_SCHEMA_VERSION), str(raised.exception))
+
+    def test_invalid_state_version_is_rejected(self):
+        for bad in (0, -1, "2", True):
+            with self.subTest(bad=bad):
+                self._write_raw_state("bad", {"schema_version": bad})
+                with self.assertRaises(ValueError):
+                    load_state(self.home, "bad")
+
+    def test_migration_steps_run_in_order(self):
+        self._write_raw_state("mig", {"schema_version": 1, "trace": []})
+        calls = []
+
+        def step_one(state):
+            calls.append(1)
+            return {**state, "trace": [*state["trace"], "one"]}
+
+        def step_two(state):
+            calls.append(2)
+            return {**state, "trace": [*state["trace"], "two"]}
+
+        with mock.patch.object(runner_mod, "STATE_SCHEMA_VERSION", 3), \
+                mock.patch.dict(runner_mod._STATE_MIGRATIONS, {1: step_one, 2: step_two}):
+            state = load_state(self.home, "mig")
+        self.assertEqual(calls, [1, 2])
+        self.assertEqual(state["trace"], ["one", "two"])
+        self.assertEqual(state["schema_version"], 3)
+
+    def test_missing_migration_step_is_an_error(self):
+        self._write_raw_state("gap", {"schema_version": 1})
+        with mock.patch.object(runner_mod, "STATE_SCHEMA_VERSION", 2):
+            with self.assertRaises(ValueError) as raised:
+                load_state(self.home, "gap")
+        self.assertIn("no migration step", str(raised.exception))
+
+    def test_save_state_stamps_version(self):
+        runner_mod.save_state(self.home, "stamped", {"status": "running"})
+        raw = json.loads(
+            runner_mod.state_path(self.home, "stamped").read_text(encoding="utf-8")
+        )
+        self.assertEqual(raw["schema_version"], runner_mod.STATE_SCHEMA_VERSION)
+
+    # -- iteration 05: adapters, sandbox ignores, timeout, repeat -------
+
+    def test_bugfixignore_excludes_from_sandbox(self):
+        (self.repo / "build").mkdir()
+        (self.repo / "build" / "junk.bin").write_text("x", encoding="utf-8")
+        (self.repo / "keep.log").write_text("x", encoding="utf-8")
+        (self.repo / ".bugfixignore").write_text(
+            "# comment\nbuild/\n*.log\n", encoding="utf-8"
+        )
+        with tools_mod.repo_sandbox(self.repo) as sandbox:
+            self.assertFalse((sandbox / "build").exists())
+            self.assertFalse((sandbox / "keep.log").exists())
+            self.assertTrue((sandbox / "src" / "compute.py").exists())
+
+    def test_sandbox_without_bugfixignore_keeps_dirs(self):
+        (self.repo / "build").mkdir()
+        (self.repo / "build" / "junk.bin").write_text("x", encoding="utf-8")
+        with tools_mod.repo_sandbox(self.repo) as sandbox:
+            self.assertTrue((sandbox / "build" / "junk.bin").exists())
+
+    def test_grep_repo_honours_bugfixignore(self):
+        (self.repo / "generated").mkdir()
+        (self.repo / "generated" / "gen.py").write_text("NEEDLE = 1\n", encoding="utf-8")
+        (self.repo / "src" / "compute.py").write_text("NEEDLE = 2\n", encoding="utf-8")
+        before = {Path(hit["file"]).as_posix() for hit in tools_mod.grep_repo(self.repo, "NEEDLE")}
+        self.assertIn("generated/gen.py", before)
+        (self.repo / ".bugfixignore").write_text("generated\n", encoding="utf-8")
+        after = {Path(hit["file"]).as_posix() for hit in tools_mod.grep_repo(self.repo, "NEEDLE")}
+        self.assertEqual(after, {"src/compute.py"})
+
+    def test_bugfixignore_matches_directory_globs(self):
+        (self.repo / "logs").mkdir()
+        (self.repo / "logs" / "a.log").write_text("x", encoding="utf-8")
+        (self.repo / "logs" / "keep.txt").write_text("x", encoding="utf-8")
+        (self.repo / ".bugfixignore").write_text("logs/*.log\n", encoding="utf-8")
+        with tools_mod.repo_sandbox(self.repo) as sandbox:
+            self.assertFalse((sandbox / "logs" / "a.log").exists())
+            self.assertTrue((sandbox / "logs" / "keep.txt").exists())
+
+    @requires_patch
+    def test_test_timeout_is_enforced(self):
+        task = self.write_task(
+            test_cmd=f'"{sys.executable}" -c "import time; time.sleep(5)"',
+            test_timeout=1,
+            max_attempts=1,
+        )
+        result = run_task(task, home=self.home, llm=self.llm)
+        self.assertEqual(result["status"], "failed")
+        state = self.thread_state(result["thread_id"])
+        self.assertIn("timeout after 1s", state.get("verify_output") or "")
+
+    @requires_patch
+    def test_repeat_requires_consecutive_green(self):
+        (self.repo / "flaky.py").write_text(
+            "import pathlib, sys\n"
+            "p = pathlib.Path('count.txt')\n"
+            "n = int(p.read_text()) if p.exists() else 0\n"
+            "p.write_text(str(n + 1))\n"
+            "sys.exit(1 if (n + 1) % 2 == 1 else 0)\n",
+            encoding="utf-8",
+        )
+        test_cmd = f'"{sys.executable}" flaky.py'
+        # odd run = red, even run = green: pre-patch(1) red, post-patch(2) green,
+        # post-patch(3) red -> repeat=2 must fail on the second iteration.
+        result = run_task(
+            self.write_task(test_cmd=test_cmd, repeat=2, max_attempts=1),
+            home=self.home,
+            llm=self.llm,
+        )
+        self.assertEqual(result["status"], "failed")
+        state = self.thread_state(result["thread_id"])
+        self.assertTrue(
+            any("iteration 2/2" in line for line in state.get("log") or []),
+            state.get("log"),
+        )
+        # Control: one run is enough when repeat is unset.
+        control = run_task(
+            self.write_task(test_cmd=test_cmd, max_attempts=1),
+            home=self.home,
+            llm=self.llm,
+        )
+        self.assertEqual(control["status"], "awaiting_approval")
+
+    def test_project_config_fills_defaults_and_task_wins(self):
+        if sys.version_info < (3, 11):
+            self.skipTest("TOML config needs Python 3.11+")
+        (self.repo / ".bugfix-loop.toml").write_text(
+            "[test]\nrepeat = 2\ntimeout = 600\nignore = [\"Library\"]\n",
+            encoding="utf-8",
+        )
+        config = runner_mod.load_project_config(self.repo)
+        self.assertEqual(
+            config,
+            {"repeat": 2, "test_timeout": 600, "ignore": ["Library"]},
+        )
+        merged = runner_mod._apply_project_config({"repeat": 1}, config)
+        self.assertEqual(merged["repeat"], 1)          # task field wins
+        self.assertEqual(merged["test_timeout"], 600)  # config fills the gap
+
+    def test_adapter_registry(self):
+        calls = []
+
+        def fake(cmd, *, cwd, timeout, max_output=20_000):
+            calls.append((cmd, cwd, timeout))
+            return 0, "ok"
+
+        adapters_mod.register_test_adapter("fake-test", fake)
+        try:
+            self.assertIs(adapters_mod.get_test_adapter("fake-test"), fake)
+            self.assertIn("fake-test", adapters_mod.adapter_names())
+        finally:
+            adapters_mod._ADAPTERS.pop("fake-test", None)
+        with self.assertRaises(ValueError) as raised:
+            adapters_mod.get_test_adapter("nope")
+        self.assertIn("registered", str(raised.exception))
+
+    @requires_patch
+    def test_unknown_adapter_fails_verify(self):
+        result = run_task(
+            self.write_task(adapter="nope", max_attempts=1),
+            home=self.home,
+            llm=self.llm,
+        )
+        self.assertEqual(result["status"], "failed")
+        state = self.thread_state(result["thread_id"])
+        self.assertTrue(
+            any("unknown test adapter" in line for line in state.get("log") or []),
+            state.get("log"),
+        )
+
+    @requires_patch
+    def test_artifacts_archived_and_manifest_in_inspect(self):
+        (self.repo / "emit.py").write_text(
+            "import pathlib, sys\n"
+            "pathlib.Path('results.xml').write_text('<testsuite/>')\n"
+            "print('x' * 30000)\n"
+            "sys.exit(1)\n",
+            encoding="utf-8",
+        )
+        task = self.write_task(
+            test_cmd=f'"{sys.executable}" emit.py',
+            artifact_globs=["results.xml"],
+            max_attempts=1,
+        )
+        result = run_task(task, home=self.home, llm=self.llm)
+        self.assertEqual(result["status"], "failed")
+        state = self.thread_state(result["thread_id"])
+        manifest = state.get("artifact_manifest") or []
+        kinds = {entry["kind"] for entry in manifest}
+        self.assertIn("text", kinds)
+        self.assertIn("report", kinds)
+        big = [entry for entry in manifest if entry["size"] > 20_000]
+        self.assertTrue(big, manifest)
+        self.assertTrue(Path(big[0]["path"]).is_file())
+        self.assertGreater(Path(big[0]["path"]).stat().st_size, 20_000)
+        self.assertLessEqual(len(state.get("verify_output") or ""), 20_000)
+        summary = inspect_thread(result["thread_id"], home=self.home)
+        self.assertEqual(
+            [entry["path"] for entry in summary["artifact_manifest"]],
+            [entry["path"] for entry in manifest],
+        )
+
+    def test_task_numeric_fields_are_validated(self):
+        from bugfix_loop.runner import load_task
+
+        for field, bad in (("test_timeout", 0), ("repeat", -1), ("repeat", True)):
+            with self.subTest(field=field, bad=bad):
+                with self.assertRaises(ValueError):
+                    load_task(self.write_task(**{field: bad}))
+
     @requires_patch
     def test_approve_finalizes(self):
         first = run_task(self.write_task(), home=self.home, llm=self.llm)
@@ -574,6 +806,7 @@ class BugFixLoopTests(unittest.TestCase):
                 "review_verdict",
                 "report",
                 "artifacts",
+                "artifact_manifest",
                 "log",
             },
         )
diff --git a/tests/test_patch_apply.py b/tests/test_patch_apply.py
index c7443ed..c39cfab 100644
--- a/tests/test_patch_apply.py
+++ b/tests/test_patch_apply.py
@@ -27,6 +27,7 @@ from unittest import mock
 sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
 
 from bugfix_loop import cli, nodes, runner as runner_mod, tools  # noqa: E402
+from bugfix_loop import adapters as adapters_mod  # noqa: E402
 from bugfix_loop.tools import (  # noqa: E402
     check_rel_path,
     parse_patch,
@@ -386,15 +387,17 @@ class VerifySandboxTests(unittest.TestCase):
         empty_bin = self.root / "empty-bin"
         empty_bin.mkdir()
         calls = []
-        real_run = nodes.run_cmd
+        real_run = tools.run_cmd
 
-        def recording(cmd, *args, **kwargs):
+        def recording(cmd, *, cwd, timeout, max_output=20_000):
             calls.append(cmd)
-            return real_run(cmd, *args, **kwargs)
+            return real_run(cmd, cwd=cwd, timeout=timeout, max_output=max_output)
 
         # PATH masking (not a mock): `patch` really is unresolvable here.
+        # The shell adapter is swapped in the registry: that is the seam
+        # verify() resolves its test command through.
         with mock.patch.dict(os.environ, {"PATH": str(empty_bin)}), \
-                mock.patch.object(nodes, "run_cmd", side_effect=recording):
+                mock.patch.dict(adapters_mod._ADAPTERS, {"shell": recording}):
             result = self.verify_state()
         self.assertFalse(result["verify_ok"])
         self.assertEqual(result["attempts"], 1)

FullName                                                                                                     Length
--------                                                                                                     ------
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\auto-test-debug\design                             
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\auto-test-debug\design\00-iteration-map.md         5447
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\auto-test-debug\design\codex-review-prompt-rev2.md 1831
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\auto-test-debug\design\codex-review-prompt.md      2224
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\auto-test-debug\design\REVIEW-CODEX-REV2.md        0
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\auto-test-debug\design\REVIEW-CODEX.md             478539


exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/uloop.py'; "'$lines=Get-Content -Encoding UTF8 $p; for($i=90;$i -lt $lines.Length;$i++){ '"'{0,4}: {1}' -f ("'$i+1),$lines[$i] }; $p='"'tests/test_uloop.py'; "'$lines=Get-Content -Encoding UTF8 $p; for($i=0;$i -lt $lines.Length;$i++){ '"'{0,4}: {1}' -f ("'$i+1),$lines[$i] }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'tests/test_probe.py'; "'$lines=Get-Content -Encoding UTF8 $p; foreach($range in @(@(45,125),@(150,235))){for($i=$range[0]-1;$i -lt $range[1];$i++){ '"'{0,4}: {1}' -f ("'$i+1),$lines[$i] }}; Get-Content -Raw -Encoding UTF8 docs/.threeforge/tasks/auto-test-debug/design/codex-review-prompt-rev2.md' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/tools.py'; "'$lines=Get-Content -Encoding UTF8 $p; foreach($range in @(@(517,620),@(640,690))){for($i=$range[0]-1;$i -lt $range[1];$i++){ '"'{0,4}: {1}' -f ("'$i+1),$lines[$i] }};' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/probe.py'; "'$lines=Get-Content -Encoding UTF8 $p; foreach($range in @(@(187,290),@(350,535))){for($i=$range[0]-1;$i -lt $range[1];$i++){ '"'{0,4}: {1}' -f ("'$i+1),$lines[$i] }}' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 303ms:
  91:         return data
  92: 
  93:     def status(self) -> dict:
  94:         return self.run("status")
  95: 
  96: 
  97: class UloopDebugAdapter(DebugAdapter):
  98:     """Probe adapter backed by uloop pause points and watch expressions.
  99: 
 100:     Not DAP: there is no full locals protocol.  Variables come from the watch
 101:     expressions registered in ``start`` (the ``watch`` scope), and the call
 102:     stack from ``execute-dynamic-code``.
 103:     """
 104: 
 105:     name = "uloop-unity"
 106: 
 107:     #: Cap on dynamic-code output kept in the dump (the probe caps again).
 108:     MAX_STACK_CHARS = 20_000
 109: 
 110:     def __init__(self, client: UloopClient | None = None, *, watch_expressions=None):
 111:         self.client = client or UloopClient()
 112:         self.watch_expressions = list(watch_expressions or [])
 113:         self._armed = False
 114:         self._paused = False
 115:         self._watch_ids: list[str] = []
 116: 
 117:     def start(self, *, target: str) -> None:
 118:         status = self.client.status()
 119:         if status.get("Ready") is not True:
 120:             raise DebugAdapterError(
 121:                 f"Unity editor is not ready for uloop (status={status}); "
 122:                 "open the project in Unity first"
 123:             )
 124:         for index, expression in enumerate(self.watch_expressions):
 125:             watch_id = f"bugfix-watch-{index}"
 126:             self.client.run("enable-watch", "--expression", expression, "--id", watch_id)
 127:             self._watch_ids.append(watch_id)
 128:         self._armed = False
 129:         self._paused = False
 130: 
 131:     def set_breakpoint(
 132:         self,
 133:         *,
 134:         file: str | None = None,
 135:         line: int | None = None,
 136:         exception: str | None = None,
 137:         condition: str | None = None,
 138:     ) -> None:
 139:         if exception:
 140:             raise DebugAdapterError(
 141:                 "the uloop adapter does not support exception breakpoints"
 142:             )
 143:         if not file or line is None:
 144:             raise DebugAdapterError("a uloop pause point needs both file and line")
 145:         args = ["enable-pause-point", "--file", file, "--line", str(line)]
 146:         if condition:
 147:             args += ["--hit-when", condition]
 148:         self.client.run(*args)
 149:         self._armed = True
 150:         self._paused = False
 151: 
 152:     def continue_(self) -> dict:
 153:         if not self._armed:
 154:             raise DebugAdapterError("no pause point armed; call set_breakpoint first")
 155:         self.client.run("await-pause-point")
 156:         self._paused = True
 157:         return {"reason": "pause-point", "threadId": 1}
 158: 
 159:     def step(self, kind: str = "next") -> dict:
 160:         if not self._paused:
 161:             raise DebugAdapterError("not paused; cannot step")
 162:         if kind not in ("next", "in", "out"):
 163:             raise ValueError(f"unknown step kind: {kind!r} (expected next/in/out)")
 164:         # Unity's Play Mode offers a single frame step; all kinds map to it.
 165:         self.client.run("control-play-mode", "--action", "Step")
 166:         return {"reason": "step", "threadId": 1}
 167: 
 168:     def get_stack(self) -> list[dict]:
 169:         data = self.client.run(
 170:             "execute-dynamic-code", "--code", "return System.Environment.StackTrace;"
 171:         )
 172:         text = str(data.get("Result") or "")[: self.MAX_STACK_CHARS]
 173:         frames: list[dict] = []
 174:         for raw in text.splitlines():
 175:             line = raw.strip()
 176:             if not line.startswith("at "):
 177:                 continue
 178:             location = line[3:]
 179:             file_name, number = None, None
 180:             match = re.search(r"\bin ([^()]+?):(\d+)$", location) or re.search(
 181:                 r"\(([^()]+?):(\d+)\)$", location
 182:             )
 183:             if match:
 184:                 file_name, number = match.group(1), int(match.group(2))
 185:             frames.append(
 186:                 {
 187:                     "frame_id": len(frames) + 1,
 188:                     "name": location,
 189:                     "file": file_name,
 190:                     "line": number,
 191:                 }
 192:             )
 193:         return frames
 194: 
 195:     def get_scopes(self, frame_id: int) -> list[dict]:
 196:         if not self._watch_ids:
 197:             return []
 198:         return [{"name": "watch", "variables_reference": 1}]
 199: 
 200:     def get_variables(self, variables_reference: int) -> list[dict]:
 201:         if variables_reference != 1 or not self._watch_ids:
 202:             return []
 203:         data = self.client.run("get-watch-values")
 204:         variables = []
 205:         for item in data.get("Values") or data.get("Watches") or []:
 206:             if not isinstance(item, dict):
 207:                 continue
 208:             variables.append(
 209:                 {
 210:                     "name": str(item.get("Id") or item.get("Expression") or "watch"),
 211:                     "type": str(item.get("Type") or ""),
 212:                     "value": str(item.get("Value")),
 213:                 }
 214:             )
 215:         return variables
 216: 
 217: 
 218: register_debug_adapter("uloop-unity", UloopDebugAdapter)
 219: 
 220: __all__ = ["ULOOP_ENV", "UloopClient", "UloopDebugAdapter", "UloopError"]
   1: """Iteration #16: Unity uloop debug adapter (driven by a fake uloop CLI).
   2: 
   3:     PYTHONPATH=src python -m unittest tests.test_uloop -v
   4: """
   5: 
   6: from __future__ import annotations
   7: 
   8: import json
   9: import os
  10: import sys
  11: import tempfile
  12: import unittest
  13: from pathlib import Path
  14: from unittest import mock
  15: 
  16: sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
  17: 
  18: from bugfix_loop import probe, uloop  # noqa: E402
  19: 
  20: FAKE = [sys.executable, str(Path(__file__).with_name("fake_uloop.py"))]
  21: 
  22: 
  23: class UloopClientTests(unittest.TestCase):
  24:     def test_status_is_parsed(self):
  25:         client = uloop.UloopClient(FAKE)
  26:         status = client.status()
  27:         self.assertTrue(status["Ready"])
  28: 
  29:     def test_failure_exit_code_raises(self):
  30:         client = uloop.UloopClient(FAKE)
  31:         with self.assertRaises(uloop.UloopError):
  32:             client.run("nope")
  33: 
  34:     def test_no_json_raises(self):
  35:         with tempfile.TemporaryDirectory() as tmp:
  36:             script = Path(tmp) / "noisy.py"
  37:             script.write_text("print('Unity server is starting')\n", encoding="utf-8")
  38:             client = uloop.UloopClient([sys.executable, str(script)])
  39:             with self.assertRaises(uloop.UloopError):
  40:                 client.status()
  41: 
  42:     def test_missing_executable_raises(self):
  43:         client = uloop.UloopClient(["definitely-not-a-real-uloop-binary"])
  44:         with self.assertRaises(uloop.UloopError):
  45:             client.status()
  46: 
  47: 
  48: class UloopDebugAdapterTests(unittest.TestCase):
  49:     def setUp(self):
  50:         self._tmp = tempfile.TemporaryDirectory()
  51:         self.record = Path(self._tmp.name) / "calls.jsonl"
  52:         self._env = mock.patch.dict(os.environ, {"FAKE_ULOOP_RECORD": str(self.record)})
  53:         self._env.start()
  54: 
  55:     def tearDown(self):
  56:         self._env.stop()
  57:         self._tmp.cleanup()
  58: 
  59:     def adapter(self, watches=("hp",)):
  60:         return uloop.UloopDebugAdapter(
  61:             uloop.UloopClient(FAKE, project_path="E:/Proj/UnityGame"),
  62:             watch_expressions=list(watches),
  63:         )
  64: 
  65:     def calls(self):
  66:         if not self.record.exists():
  67:             return []
  68:         return [
  69:             json.loads(line)
  70:             for line in self.record.read_text(encoding="utf-8").splitlines()
  71:         ]
  72: 
  73:     def test_start_requires_ready_editor(self):
  74:         with mock.patch.dict(os.environ, {"FAKE_ULOOP_STATE": "notready"}):
  75:             with self.assertRaises(probe.DebugAdapterError) as raised:
  76:                 self.adapter().start(target="game")
  77:         self.assertIn("not ready", str(raised.exception))
  78: 
  79:     def test_string_ready_is_not_accepted(self):
  80:         # A JSON string "false" is truthy: Ready must be a real boolean.
  81:         with mock.patch.dict(os.environ, {"FAKE_ULOOP_STATE": "stringfalse"}):
  82:             with self.assertRaises(probe.DebugAdapterError):
  83:                 self.adapter().start(target="game")
  84: 
  85:     def test_full_session(self):
  86:         adapter = self.adapter()
  87:         adapter.start(target="game")
  88:         adapter.set_breakpoint(file="Assets/Game.cs", line=3, condition="hp < 10")
  89:         stopped = adapter.continue_()
  90:         self.assertEqual(stopped["reason"], "pause-point")
  91: 
  92:         dump = probe.collect_dump(
  93:             adapter,
  94:             target="game",
  95:             breakpoint={"file": "Assets/Game.cs", "line": 3},
  96:             stopped_reason=stopped["reason"],
  97:         )
  98:         probe.validate_dump(dump)
  99:         self.assertEqual(dump["stack"][0]["name"], "Game.Boom () in E:\\\\proj\\\\game.cs:3")
 100:         self.assertEqual(dump["stack"][0]["line"], 3)
 101:         self.assertEqual(dump["scopes"][0]["name"], "watch")
 102:         self.assertEqual(
 103:             dump["scopes"][0]["variables"],
 104:             [{"name": "bugfix-watch-0", "type": "int", "value": "42"}],
 105:         )
 106: 
 107:         adapter.step()
 108:         executed = [" ".join(call) for call in self.calls()]
 109:         self.assertTrue(
 110:             any("enable-pause-point" in call and "--hit-when hp < 10" in call for call in executed),
 111:             executed,
 112:         )
 113:         self.assertTrue(any("control-play-mode --action Step" in call for call in executed))
 114:         self.assertTrue(all("--project-path E:/Proj/UnityGame" in call for call in executed))
 115: 
 116:     def test_step_before_pause_is_refused(self):
 117:         adapter = self.adapter(watches=())
 118:         adapter.start(target="game")
 119:         with self.assertRaises(probe.DebugAdapterError):
 120:             adapter.step()
 121: 
 122:     def test_exception_breakpoints_are_unsupported(self):
 123:         adapter = self.adapter()
 124:         adapter.start(target="game")
 125:         with self.assertRaises(probe.DebugAdapterError):
 126:             adapter.set_breakpoint(exception="uncaught")
 127: 
 128:     def test_no_watch_expressions_means_no_scope(self):
 129:         adapter = self.adapter(watches=())
 130:         adapter.start(target="game")
 131:         self.assertEqual(adapter.get_scopes(1), [])
 132:         self.assertEqual(adapter.get_variables(1), [])
 133: 
 134: 
 135: if __name__ == "__main__":
 136:     unittest.main()

 succeeded in 275ms:
 517: 
 518: 
 519: @contextmanager
 520: def repo_sandbox(repo: str | Path, extra_ignores=()):
 521:     """Yield a throw-away copy of ``repo`` and always clean it up.
 522: 
 523:     ``.git`` is not copied (the copy is not a git worktree: verification uses
 524:     ``patch``), nor is the bugfix-loop state or byte-code caches.  Names are
 525:     excluded when they match the project's ``.bugfixignore`` (globs, one per
 526:     line) or ``extra_ignores`` (task/config level).  Symlinks are preserved as
 527:     links; callers must reject links that point outside the copy.
 528:     """
 529:     source = Path(repo).expanduser().resolve()
 530:     if not source.is_dir():
 531:         raise ValueError(f"repository is not a directory: {source}")
 532:     patterns = [*_DEFAULT_SANDBOX_IGNORES, *load_bugfixignore(source), *extra_ignores]
 533:     ignore = _ignore_matcher(patterns, source)
 534:     sandbox = Path(tempfile.mkdtemp(prefix="bugfix-sandbox-"))
 535:     try:
 536:         shutil.copytree(
 537:             source,
 538:             sandbox,
 539:             symlinks=True,
 540:             dirs_exist_ok=True,
 541:             ignore=ignore,
 542:         )
 543:         yield sandbox
 544:     finally:
 545:         shutil.rmtree(sandbox, ignore_errors=True)
 546: 
 547: 
 548: def load_bugfixignore(root: str | Path) -> list[str]:
 549:     """Patterns from ``<root>/.bugfixignore`` (blank lines and ``#`` skipped)."""
 550:     path = Path(root) / BUGFIXIGNORE_FILENAME
 551:     if not path.is_file():
 552:         return []
 553:     patterns: list[str] = []
 554:     for line in path.read_text(encoding="utf-8").splitlines():
 555:         line = line.strip()
 556:         if line and not line.startswith("#"):
 557:             patterns.append(line)
 558:     return patterns
 559: 
 560: 
 561: def _matches_ignore(name: str, patterns) -> bool:
 562:     """Glob match for one repo-relative path (or a bare file name).
 563: 
 564:     A pattern containing ``/`` is matched against the whole relative path
 565:     (``logs/*.log``); any other pattern is matched against every path
 566:     component (``build``, ``*.log``).  ``dir/`` is treated as ``dir``.
 567:     """
 568:     path = str(name).replace("\\", "/").strip("/")
 569:     parts = [part for part in path.split("/") if part]
 570:     for pattern in patterns:
 571:         pattern = pattern.rstrip("/")
 572:         if not pattern:
 573:             continue
 574:         if "/" in pattern:
 575:             if fnmatch.fnmatch(path, pattern):
 576:                 return True
 577:         elif any(fnmatch.fnmatch(part, pattern) for part in parts):
 578:             return True
 579:     return False
 580: 
 581: 
 582: def _ignore_matcher(patterns, root):
 583:     """``shutil.copytree`` ignore callback for repo-relative glob patterns."""
 584:     root_path = Path(root).resolve()
 585: 
 586:     def _ignore(directory, names):
 587:         try:
 588:             rel_parent = Path(directory).resolve().relative_to(root_path)
 589:         except ValueError:  # pragma: no cover - copytree always passes children
 590:             rel_parent = Path()
 591:         return {
 592:             name
 593:             for name in names
 594:             if _matches_ignore((rel_parent / name).as_posix(), patterns)
 595:         }
 596: 
 597:     return _ignore
 598: 
 599: 
 600: def archive_artifact(
 601:     artifacts_dir: str | Path,
 602:     name: str,
 603:     data,
 604:     *,
 605:     kind: str = "file",
 606:     source: str = "",
 607: ) -> dict:
 608:     """Write one artifact under ``<artifacts_dir>/artifacts/`` and describe it.
 609: 
 610:     ``data`` is ``bytes`` or ``str`` (UTF-8).  Colliding names get a numeric
 611:     suffix, so repeated archives never overwrite each other.  The returned
 612:     manifest entry is ``{"path", "kind", "size", "source"}``.
 613:     """
 614:     base = Path(artifacts_dir) / "artifacts"
 615:     base.mkdir(parents=True, exist_ok=True)
 616:     safe = re.sub(r"[^A-Za-z0-9._-]+", "-", Path(name).name) or "artifact"
 617:     target = base / safe
 618:     counter = 1
 619:     while target.exists():
 620:         counter += 1
 640:     ``SKIP_DIRS`` and the project's ``.bugfixignore`` globs are both honoured.
 641:     """
 642:     try:
 643:         rx = re.compile(pattern, re.IGNORECASE)
 644:     except re.error:
 645:         rx = re.compile(re.escape(pattern), re.IGNORECASE)
 646:     hits: list[dict] = []
 647:     base = Path(root)
 648:     base_resolved = base.resolve()
 649:     ignores = load_bugfixignore(base)
 650:     for path in base.rglob("*"):
 651:         if len(hits) >= limit:
 652:             break
 653:         if not path.is_file():
 654:             continue
 655:         # Only skip directories that are actually *below* root: SKIP_DIRS
 656:         # must not match ancestors of the repo itself.
 657:         parts = path.relative_to(base).parts
 658:         if any(part in SKIP_DIRS for part in parts):
 659:             continue
 660:         if ignores and _matches_ignore(path.relative_to(base).as_posix(), ignores):
 661:             continue
 662:         # Refuse symlinks that point outside the repository.
 663:         resolved = path.resolve()
 664:         if base_resolved != resolved and base_resolved not in resolved.parents:
 665:             continue
 666:         if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".fbx", ".wav", ".mp3", ".zip"}:
 667:             continue
 668:         try:
 669:             if path.stat().st_size > MAX_GREP_BYTES:
 670:                 continue
 671:             text = read_text(path, limit=MAX_GREP_BYTES)
 672:         except OSError:
 673:             continue
 674:         for lineno, line in enumerate(text.splitlines(), 1):
 675:             if rx.search(line):
 676:                 hits.append(
 677:                     {
 678:                         "file": str(path.relative_to(base)),
 679:                         "line": lineno,
 680:                         "text": line.strip()[:200],
 681:                     }
 682:                 )
 683:                 if len(hits) >= limit:
 684:                     break
 685:     return hits
 686: 
 687: 
 688: def extract_keywords(text: str, limit: int = 6) -> list[str]:
 689:     """Pull identifier-ish tokens out of a bug description for grep."""
 690:     tokens = re.findall(r"[A-Za-z_][A-Za-z0-9_]{2,}", text or "")

 succeeded in 300ms:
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
 114:     def test_write_and_load_roundtrip(self):
 115:         with tempfile.TemporaryDirectory() as tmp:
 116:             first = probe.make_dump(
 117:                 adapter="fake", target="t", breakpoint={}, stack=[], scopes=[]
 118:             )
 119:             second = probe.make_dump(
 120:                 adapter="fake", target="t2", breakpoint={}, stack=[], scopes=[]
 121:             )
 122:             path = probe.write_dump(tmp, first)
 123:             probe.write_dump(tmp, second)
 124:             self.assertTrue(path.is_file())
 125:             loaded = probe.load_debug_dumps(tmp)
 150:                 }
 151:             ],
 152:         )
 153:         text = probe.summarize_dump(dump, max_chars=120)
 154:         self.assertLessEqual(len(text), 120)
 155:         self.assertIn("boom", text)
 156: 
 157:     def test_debug_context_is_empty_without_dumps(self):
 158:         with tempfile.TemporaryDirectory() as tmp:
 159:             self.assertEqual(probe.debug_context(tmp), "")
 160: 
 161: 
 162: class DAPClientTests(unittest.TestCase):
 163:     def test_message_roundtrip(self):
 164:         payload = {"seq": 1, "type": "request", "command": "initialize"}
 165:         raw = dap.encode_message(payload)
 166:         self.assertTrue(raw.startswith(b"Content-Length: "))
 167:         self.assertEqual(dap.read_message(io.BytesIO(raw)), payload)
 168: 
 169:     def test_eof_and_malformed_frames(self):
 170:         self.assertIsNone(dap.read_message(io.BytesIO(b"")))
 171:         cases = {
 172:             "missing length": b"X: 1\r\n\r\n{}",
 173:             "bad length": b"Content-Length: nope\r\n\r\n{}",
 174:             "truncated header": b"Content-Length: 3",
 175:             "truncated body": b"Content-Length: 10\r\n\r\n{}",
 176:             "invalid json": b"Content-Length: 4\r\n\r\nnope",
 177:             "not an object": b"Content-Length: 2\r\n\r\n[]",
 178:         }
 179:         for label, raw in cases.items():
 180:             with self.subTest(label), self.assertRaises(dap.DAPError):
 181:                 dap.read_message(io.BytesIO(raw))
 182: 
 183:     def test_dap_start_failure_cleans_up_the_process(self):
 184:         command = [
 185:             sys.executable,
 186:             str(Path(__file__).with_name("fake_dap_adapter.py")),
 187:         ]
 188:         adapter = probe.DAPDebugAdapter(command, timeout=0.3)
 189:         with mock.patch.dict(os.environ, {"FAKE_DAP_SILENT": "1"}):
 190:             with self.assertRaises(dap.DAPError):
 191:                 adapter.start(target="game.py")
 192:         self.assertIsNone(adapter._process)
 193:         self.assertIsNone(adapter._client)
 194: 
 195:     def test_dap_adapter_session(self):
 196:         command = [
 197:             sys.executable,
 198:             str(Path(__file__).with_name("fake_dap_adapter.py")),
 199:         ]
 200:         adapter = probe.DAPDebugAdapter(command, timeout=10)
 201:         try:
 202:             adapter.start(target="game.py")
 203:             adapter.set_breakpoint(file="game.py", line=3)
 204:             stopped = adapter.continue_()
 205:             self.assertEqual(stopped["reason"], "breakpoint")
 206:             dump = probe.collect_dump(
 207:                 adapter,
 208:                 target="game.py",
 209:                 breakpoint={"file": "game.py", "line": 3},
 210:                 stopped_reason=stopped["reason"],
 211:             )
 212:             probe.validate_dump(dump)
 213:             self.assertEqual(dump["stack"][0]["name"], "boom")
 214:             self.assertEqual(dump["scopes"][0]["variables"][0]["value"], "42")
 215:             before = adapter.get_stack()[0]["line"]
 216:             stepped = adapter.step()
 217:             self.assertEqual(stepped["reason"], "step")
 218:             self.assertEqual(adapter.get_stack()[0]["line"], before + 1)
 219:         finally:
 220:             adapter.stop()
 221: 
 222: 
 223: class VscodeConfigTests(unittest.TestCase):
 224:     def test_creates_both_files(self):
 225:         with tempfile.TemporaryDirectory() as tmp:
 226:             paths = probe.write_vscode_configs(tmp, adapter="dap-python")
 227:             self.assertTrue(all(Path(path).is_file() for path in paths))
 228:             launch = json.loads(
 229:                 (Path(tmp) / ".vscode" / "launch.json").read_text(encoding="utf-8")
 230:             )
 231:             self.assertEqual(launch["version"], "0.2.0")
 232:             self.assertIn(
 233:                 "bugfix-loop: Python",
 234:                 [config["name"] for config in launch["configurations"]],
 235:             )
杩欐槸绗簩杞洖瀹★紙rev2锛夈€傜涓€杞綘缁欏嚭 VERDICT: adjust锛岀幇閫愭潯璇存槑淇锛岃澶嶆牳鏄惁鐪熸鍏抽棴銆佹槸鍚﹀紩鍏ユ柊闂銆?
## 宸蹭慨椤癸紙璇烽€愭潯楠岃瘉锛?
1. dap.py read_message锛歨eader 宸插紑濮嬩絾 EOF 鏃舵姏 DAPError锛堟柊澧炴祴璇?"truncated header": b"Content-Length: 3"锛夈€?2. probe.py collect_dump锛氭柊澧?MAX_SCOPES=10锛宻cope 瓒呴檺鏍囪 truncated锛堟柊澧炴祴璇?test_collect_dump_caps_scopes锛夈€?   - 鍏充簬銆寁alidate_dump 鎷掔粷瓒呴暱鍊笺€嶏細鏈噰绾崇‖涓婇檺鏍￠獙锛岀悊鐢憋細validate 璐熻矗缁撴瀯濂戠害锛岄暱搴︿笂闄愬湪閲囬泦绔紙collect_dump/_bounded锛夊凡寮哄埗鎵ц锛涙湰鍦?dump 鏄彲淇′骇鐗╋紝纭牎楠屼細璇嫆鍚堟硶闀胯矾寰勩€傝璇勪及璇ョ悊鐢辨槸鍚︽垚绔嬨€?3. probe.py DAPDebugAdapter锛歴tart 鎻℃墜澶辫触鏃惰皟鐢?stop() 娓呯悊锛泂top() 缁堟骞剁瓑寰呰繘绋嬨€佸叧闂閬撱€乯oin reader 绾跨▼锛堟柊澧炴祴璇?test_dap_start_failure_cleans_up_the_process锛夈€?4. tools.py .bugfixignore锛氬惈 "/" 鐨勬ā寮忔寜浠撳簱鐩稿璺緞鍖归厤锛坙ogs/*.log锛夛紝涓嶅惈 "/" 鐨勬寜璺緞缁勪欢鍖归厤锛泂andbox 涓?grep_repo 璇箟涓€鑷达紙鏂板娴嬭瘯 test_bugfixignore_matches_directory_globs锛夈€?5. README锛氳ˉ artifact_manifest锛坕nspect锛変笌 artifact_globs锛堜换鍔″瓧娈碉級銆?6. uloop.py锛歊eady 蹇呴』鏄弗鏍煎竷灏?true锛堟柊澧炴祴璇?test_string_ready_is_not_accepted锛夈€?7. test_engine_parity.py锛歘TIMING_RE 鏀剁獎涓哄彧娓呮礂 unittest 鐨?"Ran N tests in X.XXs"锛堟柊澧炴祴璇?test_timing_normalisation_only_touches_unittest_timings锛夈€?
## 褰撳墠鍩虹嚎

`PYTHONPATH=src python -m unittest discover -s tests -q` 鈫?Ran 164 tests, OK锛堜粎 2 涓?Windows 閿佹祴璇?skip锛夈€?宸ヤ綔鍖轰粛鏈彁浜わ紝瀹℃煡鑼冨洿鍚?rev1銆?
## 杈撳嚭鏍煎紡

浠嶆寜 VERDICT: go | adjust | no-go + MUST_FIX / OPTIONAL / NOTES锛屾瘡鏉″甫 file:line 涓庡彲璇佷吉鍒ゆ嵁銆?

 succeeded in 318ms:
 187: def validate_dump(dump: dict) -> dict:
 188:     """Raise ``ValueError`` unless ``dump`` matches the schema; else return it."""
 189:     if not isinstance(dump, dict):
 190:         raise ValueError(f"debug dump must be a JSON object, got {type(dump).__name__}")
 191:     for field, expected in _DUMP_FIELDS.items():
 192:         if field not in dump:
 193:             raise ValueError(f"debug dump is missing field {field!r}")
 194:         value = dump[field]
 195:         # bool is an int subclass: reject it where an int is expected.
 196:         if expected is int and isinstance(value, bool):
 197:             raise ValueError(f"debug dump field {field!r} has the wrong type: bool")
 198:         if not isinstance(value, expected):
 199:             raise ValueError(
 200:                 f"debug dump field {field!r} has the wrong type: "
 201:                 f"{type(value).__name__} (expected {expected.__name__})"
 202:             )
 203:     if dump["schema_version"] != DUMP_SCHEMA_VERSION:
 204:         raise ValueError(
 205:             f"unsupported debug dump schema_version: {dump['schema_version']} "
 206:             f"(this build supports {DUMP_SCHEMA_VERSION})"
 207:         )
 208:     for frame in dump["stack"]:
 209:         if not isinstance(frame, dict) or "frame_id" not in frame:
 210:             raise ValueError(f"malformed stack frame: {frame!r}")
 211:     for scope in dump["scopes"]:
 212:         if not isinstance(scope, dict) or not isinstance(scope.get("variables"), list):
 213:             raise ValueError(f"malformed scope: {scope!r}")
 214:     return dump
 215: 
 216: 
 217: def collect_dump(
 218:     adapter: DebugAdapter,
 219:     *,
 220:     target: str,
 221:     breakpoint: dict,
 222:     stopped_reason: str = "",
 223:     max_frames: int = MAX_FRAMES,
 224:     max_variables: int = MAX_VARIABLES_PER_SCOPE,
 225: ) -> dict:
 226:     """Drive ``adapter`` (already stopped at a breakpoint) into a dump.
 227: 
 228:     Stack frames and per-scope variables are capped; the dump records
 229:     ``truncated`` when anything was dropped.
 230:     """
 231:     stack = list(adapter.get_stack())
 232:     truncated = len(stack) > max_frames
 233:     stack = stack[:max_frames]
 234:     scopes: list[dict] = []
 235:     top = stack[0]["frame_id"] if stack else None
 236:     if top is not None:
 237:         raw_scopes = list(adapter.get_scopes(top))
 238:         if len(raw_scopes) > MAX_SCOPES:
 239:             truncated = True
 240:             raw_scopes = raw_scopes[:MAX_SCOPES]
 241:         for scope in raw_scopes:
 242:             variables = list(adapter.get_variables(scope.get("variables_reference", 0)))
 243:             if len(variables) > max_variables:
 244:                 truncated = True
 245:                 variables = variables[:max_variables]
 246:             scopes.append(
 247:                 {
 248:                     "name": _bounded(scope.get("name"), 100),
 249:                     "variables": [
 250:                         {
 251:                             "name": _bounded(var.get("name"), 100),
 252:                             "type": _bounded(var.get("type"), 100),
 253:                             "value": _bounded(var.get("value")),
 254:                         }
 255:                         for var in variables
 256:                     ],
 257:                 }
 258:             )
 259:     return make_dump(
 260:         adapter=adapter.name,
 261:         target=target,
 262:         breakpoint=breakpoint,
 263:         stack=[
 264:             {
 265:                 "frame_id": frame.get("frame_id"),
 266:                 "name": _bounded(frame.get("name"), 200),
 267:                 "file": _bounded(frame.get("file"), 500),
 268:                 "line": frame.get("line"),
 269:             }
 270:             for frame in stack
 271:         ],
 272:         scopes=scopes,
 273:         stopped_reason=stopped_reason,
 274:         truncated=truncated,
 275:     )
 276: 
 277: 
 278: # --------------------------------------------------------------------------- #
 279: # persistence + summaries
 280: # --------------------------------------------------------------------------- #
 281: 
 282: def debug_dir(artifacts_dir: str | Path) -> Path:
 283:     return Path(artifacts_dir) / "artifacts" / DEBUG_DIRNAME
 284: 
 285: 
 286: def write_dump(artifacts_dir: str | Path, dump: dict) -> Path:
 287:     """Validate and persist one dump; returns the written path."""
 288:     validate_dump(dump)
 289:     directory = debug_dir(artifacts_dir)
 290:     directory.mkdir(parents=True, exist_ok=True)
 350:     if not dumps:
 351:         return ""
 352:     blocks = [summarize_dump(dump) for dump in dumps]
 353:     return ("\n\n".join(blocks))[:max_chars]
 354: 
 355: 
 356: # --------------------------------------------------------------------------- #
 357: # DAP adapter (drives an external Debug Adapter Protocol process)
 358: # --------------------------------------------------------------------------- #
 359: 
 360: class DAPDebugAdapter(DebugAdapter):
 361:     """Drive an external DAP adapter process (debugpy, netcoredbg, ...).
 362: 
 363:     ``command`` is the adapter executable.  ``launch_args`` / ``attach_args``
 364:     are merged into the ``launch`` / ``attach`` request; when ``attach_args``
 365:     is non-empty an ``attach`` request is sent instead of ``launch``.
 366:     Breakpoints must be set before the first continue/step: DAP requires
 367:     ``configurationDone`` after breakpoints, so it is sent lazily.
 368:     """
 369: 
 370:     name = "dap"
 371: 
 372:     def __init__(
 373:         self,
 374:         command: list[str],
 375:         *,
 376:         launch_args: dict | None = None,
 377:         attach_args: dict | None = None,
 378:         cwd: str | None = None,
 379:         timeout: float = 10.0,
 380:     ):
 381:         self.command = list(command)
 382:         self.launch_args = dict(launch_args or {})
 383:         self.attach_args = dict(attach_args or {})
 384:         self.cwd = cwd
 385:         self.timeout = timeout
 386:         self._process = None
 387:         self._client = None
 388:         self._configured = False
 389:         self._thread_id = None
 390:         self._stopped: dict = {}
 391: 
 392:     def _require_client(self) -> DAPClient:
 393:         if self._client is None:
 394:             raise DebugAdapterError("DAP adapter is not started; call start() first")
 395:         return self._client
 396: 
 397:     def start(self, *, target: str) -> None:
 398:         if self._client is not None:
 399:             raise DebugAdapterError("DAP adapter is already started")
 400:         self._process = subprocess.Popen(
 401:             self.command,
 402:             stdin=subprocess.PIPE,
 403:             stdout=subprocess.PIPE,
 404:             cwd=self.cwd,
 405:         )
 406:         try:
 407:             self._client = DAPClient(
 408:                 self._process.stdout, self._process.stdin, timeout=self.timeout
 409:             )
 410:             self._client.start()
 411:             self._client.initialize()
 412:             if self.attach_args:
 413:                 self._client.attach({**self.attach_args, "target": target})
 414:             else:
 415:                 self._client.launch({"program": target, **self.launch_args})
 416:             self._client.wait_event("initialized")
 417:         except BaseException:
 418:             # A failed handshake must not leave the adapter process running.
 419:             self.stop()
 420:             raise
 421: 
 422:     def set_breakpoint(
 423:         self,
 424:         *,
 425:         file: str | None = None,
 426:         line: int | None = None,
 427:         exception: str | None = None,
 428:         condition: str | None = None,
 429:     ) -> None:
 430:         client = self._require_client()
 431:         if exception:
 432:             client.set_exception_breakpoints([exception])
 433:             return
 434:         if not file or line is None:
 435:             raise DebugAdapterError("a source breakpoint needs both file and line")
 436:         breakpoint = {"line": int(line)}
 437:         if condition:
 438:             breakpoint["condition"] = condition
 439:         body = client.set_breakpoints(file, [breakpoint])
 440:         verified = [bp for bp in body.get("breakpoints") or [] if bp.get("verified")]
 441:         if not verified:
 442:             raise DebugAdapterError(f"DAP adapter rejected the breakpoint at {file}:{line}")
 443: 
 444:     def _ensure_configuration_done(self) -> None:
 445:         if not self._configured:
 446:             self._require_client().configuration_done()
 447:             self._configured = True
 448: 
 449:     def _wait_stopped(self) -> dict:
 450:         event = self._require_client().wait_event("stopped")
 451:         self._stopped = event.get("body") or {}
 452:         thread_id = self._stopped.get("threadId")
 453:         if thread_id is not None:
 454:             self._thread_id = thread_id
 455:         return self._stopped
 456: 
 457:     def continue_(self) -> dict:
 458:         self._ensure_configuration_done()
 459:         self._require_client().continue_(self._thread_id or 1)
 460:         return self._wait_stopped()
 461: 
 462:     def step(self, kind: str = "next") -> dict:
 463:         client = self._require_client()
 464:         self._ensure_configuration_done()
 465:         methods = {"next": client.next_, "in": client.step_in, "out": client.step_out}
 466:         try:
 467:             method = methods[kind]
 468:         except KeyError:
 469:             raise ValueError(
 470:                 f"unknown step kind: {kind!r} (expected next/in/out)"
 471:             ) from None
 472:         method(self._thread_id or 1)
 473:         return self._wait_stopped()
 474: 
 475:     def get_stack(self) -> list[dict]:
 476:         body = self._require_client().stack_trace(self._thread_id or 1)
 477:         frames = []
 478:         for frame in body.get("stackFrames") or []:
 479:             source = frame.get("source") or {}
 480:             frames.append(
 481:                 {
 482:                     "frame_id": frame.get("id"),
 483:                     "name": frame.get("name"),
 484:                     "file": source.get("path") or source.get("name"),
 485:                     "line": frame.get("line"),
 486:                 }
 487:             )
 488:         return frames
 489: 
 490:     def get_scopes(self, frame_id: int) -> list[dict]:
 491:         body = self._require_client().scopes(frame_id)
 492:         return [
 493:             {
 494:                 "name": scope.get("name"),
 495:                 "variables_reference": scope.get("variablesReference", 0),
 496:             }
 497:             for scope in body.get("scopes") or []
 498:         ]
 499: 
 500:     def get_variables(self, variables_reference: int) -> list[dict]:
 501:         if not variables_reference:
 502:             return []
 503:         body = self._require_client().variables(variables_reference)
 504:         return [
 505:             {"name": var.get("name"), "type": var.get("type"), "value": var.get("value")}
 506:             for var in body.get("variables") or []
 507:         ]
 508: 
 509:     def stop(self) -> None:
 510:         client, process = self._client, self._process
 511:         self._client = None
 512:         self._process = None
 513:         self._configured = False
 514:         self._thread_id = None
 515:         self._stopped = {}
 516:         if client is not None:
 517:             client.disconnect(terminate_debuggee=True, timeout=2.0)
 518:         if process is not None:
 519:             try:
 520:                 process.terminate()
 521:                 process.wait(timeout=5)
 522:             except Exception:  # noqa: BLE001 - best effort cleanup
 523:                 try:
 524:                     process.kill()
 525:                     process.wait(timeout=5)
 526:                 except Exception:  # noqa: BLE001
 527:                     pass
 528:             for stream in (process.stdin, process.stdout):
 529:                 try:
 530:                     if stream is not None:
 531:                         stream.close()
 532:                 except OSError:
 533:                     pass
 534:         if client is not None:
 535:             client.join(timeout=2)

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "VERDICT|MUST_FIX|validate_dump|闀垮害|涓婇檺|MAX_SCOPES|read_message|DAPDebugAdapter|bugfixignore|Ready|TIMING_RE" docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md docs/.threeforge/tasks/auto-test-debug/design/codex-review-prompt.md; $p='"'src/bugfix_loop/probe.py'; "'$lines=Get-Content -Encoding UTF8 $p; for($i=129;$i -lt 173;$i++){ '"'{0,4}: {1}' -f ("'$i+1),$lines[$i] }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 269ms:
docs/.threeforge/tasks/auto-test-debug/design/codex-review-prompt.md:18:   - tools.py 鐨?.bugfixignore 鍖归厤锛坈opytree ignore 鍥炶皟銆乬rep_repo 璺宠繃閫昏緫锛夈€乤rchive_artifact 鍛藉悕鍐茬獊銆乺un_cmd max_output 榛樿鍊笺€?docs/.threeforge/tasks/auto-test-debug/design/codex-review-prompt.md:19:   - probe.py 鐨?dump 鏍￠獙涓?collect_dump 涓婇檺锛沝ap.py 鐨勫抚瑙ｆ瀽锛堢煭璇汇€丒OF銆佽秴鏃躲€佺嚎绋嬬粓姝級锛泆loop.py 鐨?JSON 瀹归敊涓?ANSI 娓呮礂銆?docs/.threeforge/tasks/auto-test-debug/design/codex-review-prompt.md:22:4. 瀹夊叏锛歛rtifact 鏂囦欢鍚嶈矾寰勯€冮€搞€乨ump 閲岀殑鍊奸暱搴︿笂闄愩€佸瓙杩涚▼娓呯悊锛圖AP/uloop锛夈€?docs/.threeforge/tasks/auto-test-debug/design/codex-review-prompt.md:26:鍏堢粰缁撹琛岋細`VERDICT: go | adjust | no-go`
docs/.threeforge/tasks/auto-test-debug/design/codex-review-prompt.md:28:- MUST_FIX锛氭瘡鏉″惈 file:line銆侀棶棰樸€佹湡鏈涜涓恒€侀獙璇佹柟娉曘€佸彲鍚﹁瘉浼殑鍒ゆ嵁
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:23:1. 闁槒绶?鏉堝湱鏅?楠炶泛褰傞敍?   - runner.py 閻?schema 鏉╀胶些娑?load_state 婢惰精瑙︾捄顖氱窞閿涙硞ave_state 閻╂牜鐝烽弰顖氭儊閺堝澹囨担婊呮暏閵?   - adapters.py 濞夈劌鍞界悰?+ nodes.verify 閻?adapter 鐟欙絾鐎介敍鍫熸弓閻?adapter閵嗕浇绉撮弮韬测偓涔篹peat 鐠囶厺绠熼敍澶堚偓?   - tools.py 閻?.bugfixignore 閸栧綊鍘ら敍鍧坥pytree ignore 閸ョ偠鐨熼妴涔瑀ep_repo 鐠哄疇绻冮柅鏄忕帆閿涘鈧工rchive_artifact 閸涜棄鎮曢崘鑼崐閵嗕购un_cmd max_output 姒涙顓婚崐绗衡偓?   - probe.py 閻?dump 閺嶏繝鐛欐稉?collect_dump 娑撳﹪妾洪敍娌漚p.py 閻ㄥ嫬鎶氱憴锝嗙€介敍鍫㈢叚鐠囨眹鈧笒OF閵嗕浇绉撮弮韬测偓浣哄殠缁嬪绮撳顫礆閿涙硢loop.py 閻?JSON 鐎瑰綊鏁婃稉?ANSI 濞撳懏绀傞妴?2. 濞村鐦拹銊╁櫤閿涙碍妲搁崥锔芥箒閹衡晝娲婄紓娲閻ㄥ嫭鏌囩懛鈧妴浣规Ц閸氾附濡告稉宥団€樼€规岸鍣洪敍鍫熸闂?缁旑垰褰?鐠侯垰绶為敍澶婂晸鏉╂稑顕В鏂烩偓浣界儲鏉╁洩鐭惧鍕Ц閸氾箒顔€閺傜増绁寸拠鏇炶埌閸氬矁娅勭拋淇扁偓?3. 娑撳孩妫﹂張澶婎殩缁撅妇娈戦崑蹇曨瀲閿涙tate.json 鐎涙顔屽鏃囩箻閵嗕耿RESULT_FIELDS 娑撳秴褰夐妴涔畁spect 閺傛澘顤冪€涙顔岄弰顖氭儊閺?README 閸氬本顒為妴?4. 鐎瑰鍙忛敍姝況tifact 閺傚洣娆㈤崥宥堢熅瀵板嫰鈧啴鈧悶鈧龚ump 闁插瞼娈戦崐濂告毐鎼达缚绗傞梽鎰┾偓浣哥摍鏉╂稓鈻煎〒鍛倞閿涘湒AP/uloop閿涘鈧?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:26:閸忓牏绮扮紒鎾诡啈鐞涘矉绱癭VERDICT: go | adjust | no-go`
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:28:- MUST_FIX閿涙碍鐦￠弶鈥虫儓 file:line閵嗕線妫舵０妯糕偓浣规埂閺堟稖顢戞稉鎭掆偓渚€鐛欑拠浣规煙濞夋洏鈧礁褰查崥锕佺槈娴碱亞娈戦崚銈嗗祦
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:140:+| `ignore` | 妫版繂顦诲▽娆戭唸/閹兼粎鍌ㄩ幒鎺楁珟 glob閿涘牅绗?`.bugfixignore` 閸氬牆鑻熼敍?|
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:152:+`.bugfixignore`閿涙矮绔寸悰灞肩娑?glob閿涘潉#` 濞夈劑鍣撮敍瀹峝ir/` 缁涘鐜?`dir`閿涘绱濋崥灞炬娴ｆ粎鏁ゆ禍?verify 濞屾瑧顔堟径宥呭煑娑?locate 閻ㄥ嫪绮ㄦ惔鎾存偝缁鳖潿鈧?+
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:594:+BUGFIXIGNORE_FILENAME = ".bugfixignore"
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:640:+    excluded when they match the project's ``.bugfixignore`` (globs, one per
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:647:+    patterns = [*_DEFAULT_SANDBOX_IGNORES, *load_bugfixignore(source), *extra_ignores]
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:664:+def load_bugfixignore(root: str | Path) -> list[str]:
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:665:+    """Patterns from ``<root>/.bugfixignore`` (blank lines and ``#`` skipped)."""
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:732:+    ``SKIP_DIRS`` and the project's ``.bugfixignore`` globs are both honoured.
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:741:+    ignores = load_bugfixignore(base)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:837:+    def test_bugfixignore_excludes_from_sandbox(self):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:841:+        (self.repo / ".bugfixignore").write_text(
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:849:+    def test_sandbox_without_bugfixignore_keeps_dirs(self):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:855:+    def test_grep_repo_honours_bugfixignore(self):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:861:+        (self.repo / ".bugfixignore").write_text("generated\n", encoding="utf-8")
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1016:+_TIMING_RE = re.compile(r"\bin \d+(?:\.\d+)?s\b")
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1032:+            key: _TIMING_RE.sub("in <t>s", _SANDBOX_PATH_RE.sub("bugfix-sandbox-<tmp>", value))
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1099:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:23:1. 闂侇偅妲掔欢?閺夊牆婀遍弲?妤犵偠娉涜ぐ鍌炴晬?   - runner.py 闁?schema 閺夆晙鑳朵簺濞?load_state 濠㈡儼绮剧憴锔炬崉椤栨氨绐為柨娑欑ave_state 闁烩晜鐗滈悵鐑藉及椤栨碍鍎婇柡鍫濐槸婢瑰洦鎷呭鍛殢闁?   - adapters.py 婵炲鍔岄崬鐣屾偘?+ nodes.verify 闁?adapter 閻熸瑱绲鹃悗浠嬫晬閸喐寮撻柣?adapter闁靛棔娴囩粔鎾籍闊祴鍋撴稊绡筽eat 閻犲浂鍘虹粻鐔兼晬婢跺牃鍋?   - tools.py 闁?.bugfixignore 闁告牕缍婇崢銈夋晬閸у潵pytree ignore 闁搞儳鍋犻惃鐔煎Υ娑旂憖ep_repo 閻犲搫鐤囩换鍐焻閺勫繒甯嗛柨娑橆槶閳ь兛宸chive_artifact 闁告稖妫勯幃鏇㈠礃閼碱剛宕愰柕鍡曡喘un_cmd max_output 濮掓稒顭堥濠氬磹缁楄　鍋?   - probe.py 闁?dump 闁哄稄绻濋悰娆愮▔?collect_dump 濞戞挸锕娲晬濞屾細p.py 闁汇劌瀚幎姘辨喆閿濆棛鈧粙鏁嶉崼銏㈠彋閻犲洦鐪归埀顑跨瑨OF闁靛棔娴囩粔鎾籍闊祴鍋撴担鍝勬疇缂佸顑囩划鎾愁潰椤喚绀嗛柨娑欑、loop.py 闁?JSON 閻庣懓缍婇弫濠冪▔?ANSI 婵炴挸鎳忕粈鍌炲Υ?2. 婵炴潙顑堥惁顖滄嫻閵娾晛娅ら柨娑欑濡叉悂宕ラ敂鑺ョ畳闁硅　鏅濆ú濠勭磽濞差亝顏為柣銊ュ閺屽洨鎳涢埀顒勫Υ娴ｈ笑闁告熬闄勬俊鍛婄▔瀹ュ洠鈧鈧宀搁崳娲晬閸喐顦ч梻?缂佹棏鍨拌ぐ?閻犱警鍨扮欢鐐烘晬婢跺﹤鏅搁弶鈺傜☉椤曨喖袙閺傜儵鍋撴担鐣屽劜閺夆晛娲╅惌鎯ь嚗閸曨剚笑闁告熬绠掗鈧柡鍌滃缁佸鎷犻弴鐐跺煂闁告艾鐭佸▍鍕媼娣囨墎鍋?3. 濞戞挸瀛╁Λ锕傚嫉婢跺娈╃紒鎾呭濞堟垿宕戣箛鏇ㄧ€查柨娑欘劖tate.json 閻庢稒顨嗛灞筋煶閺冨洨绠婚柕鍡曡€縍ESULT_FIELDS 濞戞挸绉磋ぐ澶愬Υ娑旂晛spect 闁哄倹婢橀·鍐偓娑欘殕椤斿矂寮伴姘剨闁?README 闁告艾鏈鐐哄Υ?4. 閻庣懓顦崣蹇涙晬濮濇硜tifact 闁哄倸娲ｅ▎銏ゅ触瀹ュ牏鐔呯€垫澘瀚伴埀顒€鍟撮埀顒佹偠閳ь兛榫歶mp 闂佹彃鐬煎▓鎴﹀磹婵傚憡姣愰幖杈剧細缁楀倿姊介幇鈹惧亾娴ｅ摜鎽嶉弶鈺傜〒閳荤厧銆掗崨顖涘€為柨娑樻箳AP/uloop闁挎稑顦埀?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1102:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:26:闁稿繐鐗忕划鎵磼閹捐鍟堥悶娑樼焿缁辩櫗VERDICT: go | adjust | no-go`
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1104:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:28:- MUST_FIX闁挎稒纰嶉惁锟犲级閳ヨ櫕鍎?file:line闁靛棔绶氬Λ鑸碉紣濡硶鍋撴担瑙勫焸闁哄牊绋栭、鎴炵▔閹巻鍋撴笟鈧悰娆戞嫚娴ｈ鐓欐繛澶嬫磸閳ь兛绀佽ぐ鏌ュ触閿曚胶妲堝ù纰变簽濞堟垿宕氶妶鍡楃ウ
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1216:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:140:+| `ignore` | 濡増绻傞ˇ璇测柦濞嗘埈鍞?闁瑰吋绮庨崒銊╁箳閹烘鐝?glob闁挎稑鐗呯粭?`.bugfixignore` 闁告艾鐗嗛懟鐔兼晬?|
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1228:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:152:+`.bugfixignore`闁挎稒鐭粩瀵告偘鐏炶偐顏卞☉?glob闁挎稑娼?` 婵炲鍔戦崳鎾晬鐎瑰碀ir/` 缂佹稑顦悳?`dir`闁挎稑顧€缁辨繈宕ョ仦鐐槯濞达絾绮庨弫銈嗙?verify 婵炲本鐟ч鍫熷緞瀹ュ懎鐓戝☉?locate 闁汇劌瀚划銊︽償閹惧瓨鍋濈紒槌栨娇閳?+
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1670:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:594:+BUGFIXIGNORE_FILENAME = ".bugfixignore"
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1716:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:640:+    excluded when they match the project's ``.bugfixignore`` (globs, one per
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1723:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:647:+    patterns = [*_DEFAULT_SANDBOX_IGNORES, *load_bugfixignore(source), *extra_ignores]
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1740:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:664:+def load_bugfixignore(root: str | Path) -> list[str]:
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1741:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:665:+    """Patterns from ``<root>/.bugfixignore`` (blank lines and ``#`` skipped)."""
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1808:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:732:+    ``SKIP_DIRS`` and the project's ``.bugfixignore`` globs are both honoured.
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1817:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:741:+    ignores = load_bugfixignore(base)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1913:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:837:+    def test_bugfixignore_excludes_from_sandbox(self):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1917:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:841:+        (self.repo / ".bugfixignore").write_text(
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1925:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:849:+    def test_sandbox_without_bugfixignore_keeps_dirs(self):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1931:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:855:+    def test_grep_repo_honours_bugfixignore(self):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1937:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:861:+        (self.repo / ".bugfixignore").write_text("generated\n", encoding="utf-8")
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2092:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1016:+_TIMING_RE = re.compile(r"\bin \d+(?:\.\d+)?s\b")
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2108:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1032:+            key: _TIMING_RE.sub("in <t>s", _SANDBOX_PATH_RE.sub("bugfix-sandbox-<tmp>", value))
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2157:docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:15:1. 闁槒绶?鏉堝湱鏅?楠炶泛褰傞敍?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:16:   - runner.py 閻?schema 鏉╀胶些娑?load_state 婢惰精瑙︾捄顖氱窞閿涙硞ave_state 閻╂牜鐝烽弰顖氭儊閺堝澹囨担婊呮暏閵?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:17:   - adapters.py 濞夈劌鍞界悰?+ nodes.verify 閻?adapter 鐟欙絾鐎介敍鍫熸弓閻?adapter閵嗕浇绉撮弮韬测偓涔篹peat 鐠囶厺绠熼敍澶堚偓?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:18:   - tools.py 閻?.bugfixignore 閸栧綊鍘ら敍鍧坥pytree ignore 閸ョ偠鐨熼妴涔瑀ep_repo 鐠哄疇绻冮柅鏄忕帆閿涘鈧工rchive_artifact 閸涜棄鎮曢崘鑼崐閵嗕购un_cmd max_output 姒涙顓婚崐绗衡偓?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:19:   - probe.py 閻?dump 閺嶏繝鐛欐稉?collect_dump 娑撳﹪妾洪敍娌漚p.py 閻ㄥ嫬鎶氱憴锝嗙€介敍鍫㈢叚鐠囨眹鈧笒OF閵嗕浇绉撮弮韬测偓浣哄殠缁嬪绮撳顫礆閿涙硢loop.py 閻?JSON 鐎瑰綊鏁婃稉?ANSI 濞撳懏绀傞妴?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:20:2. 濞村鐦拹銊╁櫤閿涙碍妲搁崥锔芥箒閹衡晝娲婄紓娲閻ㄥ嫭鏌囩懛鈧妴浣规Ц閸氾附濡告稉宥団€樼€规岸鍣洪敍鍫熸闂?缁旑垰褰?鐠侯垰绶為敍澶婂晸鏉╂稑顕В鏂烩偓浣界儲鏉╁洩鐭惧鍕Ц閸氾箒顔€閺傜増绁寸拠鏇炶埌閸氬矁娅勭拋淇扁偓?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:21:3. 娑撳孩妫﹂張澶婎殩缁撅妇娈戦崑蹇曨瀲閿涙tate.json 鐎涙顔屽鏃囩箻閵嗕耿RESULT_FIELDS 娑撳秴褰夐妴涔畁spect 閺傛澘顤冪€涙顔岄弰顖氭儊閺?README 閸氬本顒為妴?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:22:4. 鐎瑰鍙忛敍姝況tifact 閺傚洣娆㈤崥宥堢熅瀵板嫰鈧啴鈧悶鈧龚ump 闁插瞼娈戦崐濂告毐鎼达缚绗傞梽鎰┾偓浣哥摍鏉╂稓鈻煎〒鍛倞閿涘湒AP/uloop閿涘鈧?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:23:
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2160:docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:26:閸忓牏绮扮紒鎾诡啈鐞涘矉绱癭VERDICT: go | adjust | no-go`
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2162:docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:28:- MUST_FIX閿涙碍鐦￠弶鈥虫儓 file:line閵嗕線妫舵０妯糕偓浣规埂閺堟稖顢戞稉鎭掆偓渚€鐛欑拠浣规煙濞夋洏鈧礁褰查崥锕佺槈娴碱亞娈戦崚銈嗗祦
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2211:docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:55:| iter-05 | 閸╄櫣顢呯拋鐐煢 | #7 閳?#8 閳?#9 | schema 鏉╀胶些濞村鐦紒鍖＄幢`.bugfixignore`/鐡掑懏妞?repeat 閻㈢喐鏅ラ敍娑楅獓閻椻晛缍婂锝呭讲閸?inspect 閻鍩?|
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2402:  29: def read_message(stream) -> dict | None:
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2472:  99:                 message = read_message(self._reader)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2606: 233: __all__ = ["DAPClient", "DAPError", "encode_message", "read_message"]
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2616:   9: - the versioned dump schema (:func:`make_dump` / :func:`validate_dump`),
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2793: 186: def validate_dump(dump: dict) -> dict:
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2890: 283:     validate_dump(dump)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2909: 302:             dumps.append(validate_dump(json.loads(path.read_text(encoding="utf-8"))))
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2962: 355: class DAPDebugAdapter(DebugAdapter):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:3127: 520: register_debug_adapter("dap", DAPDebugAdapter)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:3250: 643:     "DAPDebugAdapter",
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:3262: 655:     "validate_dump",
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:3385: 119:         if not status.get("Ready"):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:3513:  26: BUGFIXIGNORE_FILENAME = ".bugfixignore"
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:4012: 525:     excluded when they match the project's ``.bugfixignore`` (globs, one per
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:4019: 532:     patterns = [*_DEFAULT_SANDBOX_IGNORES, *load_bugfixignore(source), *extra_ignores]
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:4035: 548: def load_bugfixignore(root: str | Path) -> list[str]:
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:4036: 549:     """Patterns from ``<root>/.bugfixignore`` (blank lines and ``#`` skipped)."""
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:4105: 618:     ``SKIP_DIRS`` and the project's ``.bugfixignore`` globs are both honoured.
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:4114: 627:     ignores = load_bugfixignore(base)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:5500:  77:         probe.validate_dump(dump)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:5502:  79:     def test_validate_dump_rejects_bad_shape(self):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:5506:  83:         probe.validate_dump(good)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:5521:  98:                     probe.validate_dump(bad)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:5576: 153:         self.assertEqual(dap.read_message(io.BytesIO(raw)), payload)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:5579: 156:         self.assertIsNone(dap.read_message(io.BytesIO(b"")))
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:5589: 166:                 dap.read_message(io.BytesIO(raw))
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:5596: 173:         adapter = probe.DAPDebugAdapter(command, timeout=10)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:5608: 185:             probe.validate_dump(dump)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:5704:  27:         self.assertTrue(status["Ready"])
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:5769:  92:         probe.validate_dump(dump)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:5823:  15: def read_message(stream):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:5853:  45:         message = read_message(sys.stdin.buffer)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:5945:  25:     print(json.dumps({"State": "READY" if ready else "OFFLINE", "Ready": ready, "IsPlaying": False}))
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:6036: 186: def validate_dump(dump: dict) -> dict:
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:6133: 283:     validate_dump(dump)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:6152: 302:             dumps.append(validate_dump(json.loads(path.read_text(encoding="utf-8"))))
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:6205: 355: class DAPDebugAdapter(DebugAdapter):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:6400: 119:         if not status.get("Ready"):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:6506: 233: __all__ = ["DAPClient", "DAPError", "encode_message", "read_message"]
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:6533:  26: BUGFIXIGNORE_FILENAME = ".bugfixignore"
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:6689: 525:     excluded when they match the project's ``.bugfixignore`` (globs, one per
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:6696: 532:     patterns = [*_DEFAULT_SANDBOX_IGNORES, *load_bugfixignore(source), *extra_ignores]
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:6712: 548: def load_bugfixignore(root: str | Path) -> list[str]:
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:6713: 549:     """Patterns from ``<root>/.bugfixignore`` (blank lines and ``#`` skipped)."""
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:6782: 618:     ``SKIP_DIRS`` and the project's ``.bugfixignore`` globs are both honoured.
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:6791: 627:     ignores = load_bugfixignore(base)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:7247: 355: class DAPDebugAdapter(DebugAdapter):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:7412: 520: register_debug_adapter("dap", DAPDebugAdapter)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:7483: 119:         if not status.get("Ready"):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:7611:  26: BUGFIXIGNORE_FILENAME = ".bugfixignore"
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:7712: 525:     excluded when they match the project's ``.bugfixignore`` (globs, one per
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:7719: 532:     patterns = [*_DEFAULT_SANDBOX_IGNORES, *load_bugfixignore(source), *extra_ignores]
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:7735: 548: def load_bugfixignore(root: str | Path) -> list[str]:
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:7736: 549:     """Patterns from ``<root>/.bugfixignore`` (blank lines and ``#`` skipped)."""
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:7805: 618:     ``SKIP_DIRS`` and the project's ``.bugfixignore`` globs are both honoured.
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:7814: 627:     ignores = load_bugfixignore(base)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8077:  77:         probe.validate_dump(dump)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8079:  79:     def test_validate_dump_rejects_bad_shape(self):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8083:  83:         probe.validate_dump(good)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8098:  98:                     probe.validate_dump(bad)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8239:"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n \"inspect|artifact_manifest|_RESULT_FIELDS|JSON|schema_version|artifacts\" README.md src/bugfix_loop/runner.py; rg -n \"collect_dump|validate_dump|Content-Length|timeout|stop\\(\" tests/test_probe.py tests/test_uloop.py tests/fake_dap_adapter.py tests/fake_uloop.py; rg -n \"def _ignore|def archive_artifact|def run_cmd|def load_bugfixignore|def grep_repo\" src/bugfix_loop/tools.py" in E:\_Proj\LangGraphProj\bugfix-loop
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8275:tests/test_uloop.py:92:        probe.validate_dump(dump)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8279:tests/test_probe.py:77:        probe.validate_dump(dump)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8280:tests/test_probe.py:79:    def test_validate_dump_rejects_bad_shape(self):
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8281:tests/test_probe.py:83:        probe.validate_dump(good)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8282:tests/test_probe.py:98:                    probe.validate_dump(bad)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8288:tests/test_probe.py:173:        adapter = probe.DAPDebugAdapter(command, timeout=10)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8290:tests/test_probe.py:185:            probe.validate_dump(dump)
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8293:548:def load_bugfixignore(root: str | Path) -> list[str]:
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8300:VERDICT: adjust
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8302:## MUST_FIX
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8304:- `src/bugfix_loop/dap.py:37-41` 閳?**娑撳秴鐣弫瀵告畱 DAP header EOF 鐞氼偄缍嬮幋鎰劀鐢?EOF閵?* 閼汇儲绁︾拠璇插煂 `Content-Length: 3` 閸氬海娲块幒銉х波閺夌噦绱漙read_message` 鏉╂柨娲?`None`閿涘矁鈧奔绗夐弰顖涘Г閸涘﹥鍩呴弬顓炴姎閿涙稖鐨熼悽銊︽煙娴兼碍濡搁幑鐔锋綎濞戝牊浼呰ぐ鎾茬稊鏉╃偞甯村锝呯埗閸忔娊妫撮妴?*閺堢喐婀滅悰灞艰礋閿?*娴犲懎婀亸姘弓鐠囪鍩屾禒璁崇秿 header 鐎涙濡弮鑸靛复閸欐鍏遍崙鈧?EOF閿涙波eader 瀹告彃绱戞慨瀣╃稻閺堫亜鐣幋鎰閹舵稑鍤?`DAPError`閵?*妤犲矁鐦夐弬瑙勭《閿?*閺傛澘顤?`read_message(io.BytesIO(b"Content-Length: 3"))` 閻ㄥ嫭鏌囩懛鈧妴?*閸欘垵鐦夋导顏勫灲閹诡噯绱?*鐠囥儴绶崗銉ㄥ鏉╂柨娲?`None`閿涘矂妫舵０妯圭矝鐎涙ê婀敍娑滃閹舵稑鍤?`DAPError`閿涘苯鍨銈夈€嶅韫叏婢跺秲鈧?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8305:- `src/bugfix_loop/probe.py:186-213, 230-253` 閳?**dump 閺嶏繝鐛欓崪灞炬暪闂嗗棙鐥呴張澶庮洬閻╂牕鐣弫瀵告畱婢堆冪毈鏉堝湱鏅妴?* `validate_dump` 閸欘亝顥呴弻銉ョ唨閺堫剛琚崹瀣嫲闁劌鍨庡畵灞筋殰缂佹挻鐎敍娌梬rite_dump` 閸ョ姵顒濋崣顖涘复閸欐绉撮梹鍨偓鍏煎灗鐡掑懎銇囬崚妤勩€冮妴淇檆ollect_dump` 闂勬劕鍩楁禍鍡楁姎閺佹澘鎷板В蹇庨嚋 scope 閻ㄥ嫬褰夐柌蹇旀殶閿涘苯宓堝▽鈩冩箒闂勬劕鍩?scope 閹粯鏆熼妴?*閺堢喐婀滅悰灞艰礋閿?*閺嶏繝鐛欓幏鎺旂卜鐡掑懎鍤痪锕€鐣鹃梹鍨/閺佷即鍣洪惃?dump閿涘本鏁归梿鍡氱箖缁嬪绡冮梽鎰煑 scope 閺佷即鍣洪獮鑸电垼鐠?`truncated`閵?*妤犲矁鐦夐弬瑙勭《閿?*閸掑棗鍩嗛悽銊ㄧТ闂€鍨綁闁插繐鈧偐娲块幒銉ㄧ殶閻?`write_dump`閿涘奔浜掗崣濠勬暏鏉╂柨娲栨径褔鍣?scopes 閻ㄥ嫬浜?adapter 鐠嬪啰鏁?`collect_dump`閵?*閸欘垵鐦夋导顏勫灲閹诡噯绱?*閼汇儴绉撮梽鎰殶閹诡喕绮涚悮顐ｅ瘮娑斿懎瀵查敍灞惧灗婢堆囧櫤 scopes 閺堫亜褰堥梽鎰瑬閺堫亝鐖ｇ拋鐗堝焻閺傤叏绱濆銈夈€嶉幋鎰彌閵?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8307:- `src/bugfix_loop/tools.py:548-575, 627-639` 閳?**`.bugfixignore` 娑撳秷鍏橀崠褰掑帳鐢妇娲拌ぐ鏇犳畱 glob閵?* 閸栧綊鍘ら崳銊┾偓鎰嚋濮ｆ棁绶濈捄顖氱窞缂佸嫪娆㈤敍灞芥礈濮?`logs/*.log` 濮樻瓕绻欐稉宥勭窗閸栧綊鍘ょ紒鍕 `a.log`閿涙稑鎮撴稉鈧崶鐐剁殶娑旂喎鎷烽悾?`directory` 閸欏倹鏆熼敍灞炬￥濞夋洘瀵滄禒鎾崇氨閻╃顕捄顖氱窞鐟欙綁鍣村Ο鈥崇础閵嗕縼EADME 閹佃儻顕惃鍕Ц glob閿涘奔绲鹃弬鏉款杻濞村鐦崣顏囶洬閻?`build/` 閸滃本妫ら惄顔肩秿閻?`*.log`閵?*閺堢喐婀滅悰灞艰礋閿?*閺€顖涘瘮 README 閹碘偓閹稿洨娈戞禒鎾崇氨閻╃顕?glob閿涘苯鑻熺拋?sandbox 婢跺秴鍩楁稉?`grep_repo` 娴ｈ法鏁ゆ稉鈧懛瀵哥波閺嬫嚎鈧?*妤犲矁鐦夐弬瑙勭《閿?*濞ｈ濮?`logs/*.log`閿涘瞼鈥樼拋?`logs/a.log` 鐞氼偉鐑︽潻鍥风礉閼板苯鍙炬禒鏍窗瑜版洜娈戦弬鍥︽閹稿膩瀵繗顫夐崚娆庣箽閻ｆ瑣鈧?*閸欘垵鐦夋导顏勫灲閹诡噯绱?*閼汇儴顕氬Ο鈥崇础閸︺劌顦查崚鑸靛灗閹兼粎鍌ㄦ稉顓濈矝閸栧綊鍘ゆ稉宥呭煂閻╊喗鐖ｉ弬鍥︽閿涘本顒濇い瑙勫灇缁斿鈧?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8311:- `src/bugfix_loop/uloop.py:34-45, 117-122` 閳?`_parse_json` 閼冲€熜掗弸鎰嚠鐠炩槄绱濇担鍡樼梾閺堝鐗庢?`Ready` 韫囧懘銆忛弰顖氱鐏忔柨鈧》绱盽"Ready": "false"` 娴兼俺顫﹁ぐ鎾茬稊閻喎鈧》绱濈€佃壈鍤?adapter 鐠囶垰鍨?Unity 瀹告彃姘ㄧ紒顏傗偓鍌氱紦鐠侇喖顕悩鑸碘偓浣哥摟濞堥潧浠涚猾璇茬€烽弽锟犵崣閵?*閺堢喐婀滅悰灞艰礋閿?*娴犲懏甯撮崣妤佹绾喚娈?JSON 鐢啫鐨?`true`閵?*妤犲矁鐦夐弬瑙勭《閿?*閸?CLI 鏉╂柨娲栫€涙顑佹稉?`"false"`閿涘瞼鈥樼拋?`start()` 閹锋帞绮风紒褏鐢婚妴?*閸欘垵鐦夋导顏勫灲閹诡噯绱?*閼汇儴顕氶崫宥呯安娴犲秷鍏橀柅姘崇箖 ready 濡偓閺屻儻绱濆銈夈€嶉幋鎰彌閵?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8312:- `tests/test_engine_parity.py:87-88, 191` 閳?`_TIMING_RE` 娴兼艾鍨归梽銈嗗閺堝灏柊?`in <閺佹澘鐡?s` 閻ㄥ嫭鏋冮張顒婄礉娑撳秹妾烘禍?unittest 鐠佲剝妞傞敍灞藉讲閼宠姤濡搁惇鐔风杽鏉堟挸鍤顔肩磽娑旂喎缍婃稉鈧崠鏍ㄥ竴閵嗗倸缂撶拋顔藉Ω濞撳懏绀傞梽鎰煑閸︺劍妲戠涵顔炬畱 unittest timing 鐞涘被鈧?*閺堢喐婀滅悰灞艰礋閿?*閸欘亜鎷烽悾銉ョ穿閹垮氦绻嶇悰灞奸獓閻㈢喓娈戦棃鐐碘€樼€规碍妞傞梻鏉戠摟濞堢偣鈧?*妤犲矁鐦夐弬瑙勭《閿?*濮ｆ棁绶濇稉鈧▓闈涘瘶閸氼偅婀侀幇蹇庣疅閺傚洦婀?`completed in 3s` 閻ㄥ嫯绶崙鐚寸礉绾喛顓荤€瑰啩绗夋导姘愁潶濞撳懏绀傞妴?*閸欘垵鐦夋导顏勫灲閹诡噯绱?*閼汇儴顕氶弬鍥ㄦ拱鐞氼偅娴涢幑銏″灇 `in <t>s`閿涘本顒濇い瑙勫灇缁斿鈧?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8319:VERDICT: adjust
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8321:## MUST_FIX
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8323:- `src/bugfix_loop/dap.py:37-41` 閳?**娑撳秴鐣弫瀵告畱 DAP header EOF 鐞氼偄缍嬮幋鎰劀鐢?EOF閵?* 閼汇儲绁︾拠璇插煂 `Content-Length: 3` 閸氬海娲块幒銉х波閺夌噦绱漙read_message` 鏉╂柨娲?`None`閿涘矁鈧奔绗夐弰顖涘Г閸涘﹥鍩呴弬顓炴姎閿涙稖鐨熼悽銊︽煙娴兼碍濡搁幑鐔锋綎濞戝牊浼呰ぐ鎾茬稊鏉╃偞甯村锝呯埗閸忔娊妫撮妴?*閺堢喐婀滅悰灞艰礋閿?*娴犲懎婀亸姘弓鐠囪鍩屾禒璁崇秿 header 鐎涙濡弮鑸靛复閸欐鍏遍崙鈧?EOF閿涙波eader 瀹告彃绱戞慨瀣╃稻閺堫亜鐣幋鎰閹舵稑鍤?`DAPError`閵?*妤犲矁鐦夐弬瑙勭《閿?*閺傛澘顤?`read_message(io.BytesIO(b"Content-Length: 3"))` 閻ㄥ嫭鏌囩懛鈧妴?*閸欘垵鐦夋导顏勫灲閹诡噯绱?*鐠囥儴绶崗銉ㄥ鏉╂柨娲?`None`閿涘矂妫舵０妯圭矝鐎涙ê婀敍娑滃閹舵稑鍤?`DAPError`閿涘苯鍨銈夈€嶅韫叏婢跺秲鈧?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8324:- `src/bugfix_loop/probe.py:186-213, 230-253` 閳?**dump 閺嶏繝鐛欓崪灞炬暪闂嗗棙鐥呴張澶庮洬閻╂牕鐣弫瀵告畱婢堆冪毈鏉堝湱鏅妴?* `validate_dump` 閸欘亝顥呴弻銉ョ唨閺堫剛琚崹瀣嫲闁劌鍨庡畵灞筋殰缂佹挻鐎敍娌梬rite_dump` 閸ョ姵顒濋崣顖涘复閸欐绉撮梹鍨偓鍏煎灗鐡掑懎銇囬崚妤勩€冮妴淇檆ollect_dump` 闂勬劕鍩楁禍鍡楁姎閺佹澘鎷板В蹇庨嚋 scope 閻ㄥ嫬褰夐柌蹇旀殶閿涘苯宓堝▽鈩冩箒闂勬劕鍩?scope 閹粯鏆熼妴?*閺堢喐婀滅悰灞艰礋閿?*閺嶏繝鐛欓幏鎺旂卜鐡掑懎鍤痪锕€鐣鹃梹鍨/閺佷即鍣洪惃?dump閿涘本鏁归梿鍡氱箖缁嬪绡冮梽鎰煑 scope 閺佷即鍣洪獮鑸电垼鐠?`truncated`閵?*妤犲矁鐦夐弬瑙勭《閿?*閸掑棗鍩嗛悽銊ㄧТ闂€鍨綁闁插繐鈧偐娲块幒銉ㄧ殶閻?`write_dump`閿涘奔浜掗崣濠勬暏鏉╂柨娲栨径褔鍣?scopes 閻ㄥ嫬浜?adapter 鐠嬪啰鏁?`collect_dump`閵?*閸欘垵鐦夋导顏勫灲閹诡噯绱?*閼汇儴绉撮梽鎰殶閹诡喕绮涚悮顐ｅ瘮娑斿懎瀵查敍灞惧灗婢堆囧櫤 scopes 閺堫亜褰堥梽鎰瑬閺堫亝鐖ｇ拋鐗堝焻閺傤叏绱濆銈夈€嶉幋鎰彌閵?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8326:- `src/bugfix_loop/tools.py:548-575, 627-639` 閳?**`.bugfixignore` 娑撳秷鍏橀崠褰掑帳鐢妇娲拌ぐ鏇犳畱 glob閵?* 閸栧綊鍘ら崳銊┾偓鎰嚋濮ｆ棁绶濈捄顖氱窞缂佸嫪娆㈤敍灞芥礈濮?`logs/*.log` 濮樻瓕绻欐稉宥勭窗閸栧綊鍘ょ紒鍕 `a.log`閿涙稑鎮撴稉鈧崶鐐剁殶娑旂喎鎷烽悾?`directory` 閸欏倹鏆熼敍灞炬￥濞夋洘瀵滄禒鎾崇氨閻╃顕捄顖氱窞鐟欙綁鍣村Ο鈥崇础閵嗕縼EADME 閹佃儻顕惃鍕Ц glob閿涘奔绲鹃弬鏉款杻濞村鐦崣顏囶洬閻?`build/` 閸滃本妫ら惄顔肩秿閻?`*.log`閵?*閺堢喐婀滅悰灞艰礋閿?*閺€顖涘瘮 README 閹碘偓閹稿洨娈戞禒鎾崇氨閻╃顕?glob閿涘苯鑻熺拋?sandbox 婢跺秴鍩楁稉?`grep_repo` 娴ｈ法鏁ゆ稉鈧懛瀵哥波閺嬫嚎鈧?*妤犲矁鐦夐弬瑙勭《閿?*濞ｈ濮?`logs/*.log`閿涘瞼鈥樼拋?`logs/a.log` 鐞氼偉鐑︽潻鍥风礉閼板苯鍙炬禒鏍窗瑜版洜娈戦弬鍥︽閹稿膩瀵繗顫夐崚娆庣箽閻ｆ瑣鈧?*閸欘垵鐦夋导顏勫灲閹诡噯绱?*閼汇儴顕氬Ο鈥崇础閸︺劌顦查崚鑸靛灗閹兼粎鍌ㄦ稉顓濈矝閸栧綊鍘ゆ稉宥呭煂閻╊喗鐖ｉ弬鍥︽閿涘本顒濇い瑙勫灇缁斿鈧?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8330:- `src/bugfix_loop/uloop.py:34-45, 117-122` 閳?`_parse_json` 閼冲€熜掗弸鎰嚠鐠炩槄绱濇担鍡樼梾閺堝鐗庢?`Ready` 韫囧懘銆忛弰顖氱鐏忔柨鈧》绱盽"Ready": "false"` 娴兼俺顫﹁ぐ鎾茬稊閻喎鈧》绱濈€佃壈鍤?adapter 鐠囶垰鍨?Unity 瀹告彃姘ㄧ紒顏傗偓鍌氱紦鐠侇喖顕悩鑸碘偓浣哥摟濞堥潧浠涚猾璇茬€烽弽锟犵崣閵?*閺堢喐婀滅悰灞艰礋閿?*娴犲懏甯撮崣妤佹绾喚娈?JSON 鐢啫鐨?`true`閵?*妤犲矁鐦夐弬瑙勭《閿?*閸?CLI 鏉╂柨娲栫€涙顑佹稉?`"false"`閿涘瞼鈥樼拋?`start()` 閹锋帞绮风紒褏鐢婚妴?*閸欘垵鐦夋导顏勫灲閹诡噯绱?*閼汇儴顕氶崫宥呯安娴犲秷鍏橀柅姘崇箖 ready 濡偓閺屻儻绱濆銈夈€嶉幋鎰彌閵?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8331:- `tests/test_engine_parity.py:87-88, 191` 閳?`_TIMING_RE` 娴兼艾鍨归梽銈嗗閺堝灏柊?`in <閺佹澘鐡?s` 閻ㄥ嫭鏋冮張顒婄礉娑撳秹妾烘禍?unittest 鐠佲剝妞傞敍灞藉讲閼宠姤濡搁惇鐔风杽鏉堟挸鍤顔肩磽娑旂喎缍婃稉鈧崠鏍ㄥ竴閵嗗倸缂撶拋顔藉Ω濞撳懏绀傞梽鎰煑閸︺劍妲戠涵顔炬畱 unittest timing 鐞涘被鈧?*閺堢喐婀滅悰灞艰礋閿?*閸欘亜鎷烽悾銉ョ穿閹垮氦绻嶇悰灞奸獓閻㈢喓娈戦棃鐐碘€樼€规碍妞傞梻鏉戠摟濞堢偣鈧?*妤犲矁鐦夐弬瑙勭《閿?*濮ｆ棁绶濇稉鈧▓闈涘瘶閸氼偅婀侀幇蹇庣疅閺傚洦婀?`completed in 3s` 閻ㄥ嫯绶崙鐚寸礉绾喛顓荤€瑰啩绗夋导姘愁潶濞撳懏绀傞妴?*閸欘垵鐦夋导顏勫灲閹诡噯绱?*閼汇儴顕氶弬鍥ㄦ拱鐞氼偅娴涢幑銏″灇 `in <t>s`閿涘本顒濇い瑙勫灇缁斿鈧?
 130:     *,
 131:     adapter: str,
 132:     target: str,
 133:     breakpoint: dict,
 134:     stack: list[dict],
 135:     scopes: list[dict],
 136:     stopped_reason: str = "",
 137:     truncated: bool = False,
 138: ) -> dict:
 139:     """Build a versioned dump.
 140: 
 141:     Shape::
 142: 
 143:         {
 144:           "schema_version": 1,
 145:           "adapter": "dap-python",
 146:           "target": "...",
 147:           "created_at": "2026-12-18T09:00:00Z",
 148:           "stopped_reason": "exception",
 149:           "breakpoint": {"file", "line", "exception", "condition"},
 150:           "stack": [{"frame_id", "name", "file", "line"}],
 151:           "scopes": [{"name", "variables": [{"name", "type", "value"}]}],
 152:           "truncated": false
 153:         }
 154:     """
 155:     return {
 156:         "schema_version": DUMP_SCHEMA_VERSION,
 157:         "adapter": adapter,
 158:         "target": _bounded(target, 1000),
 159:         "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
 160:         "stopped_reason": _bounded(stopped_reason, 200),
 161:         "breakpoint": {
 162:             "file": breakpoint.get("file"),
 163:             "line": breakpoint.get("line"),
 164:             "exception": breakpoint.get("exception"),
 165:             "condition": breakpoint.get("condition"),
 166:         },
 167:         "stack": stack,
 168:         "scopes": scopes,
 169:         "truncated": bool(truncated),
 170:     }
 171: 
 172: 
 173: #: Required top-level fields and their expected Python types.

codex
VERDICT: adjust

## MUST_FIX

- `src/bugfix_loop/probe.py:161`銆乣src/bugfix_loop/probe.py:187` 鈥?**dump 闀垮害闄愬埗灏氭湭褰㈡垚瀹屾暣濂戠害銆?* `collect_dump` 宸查檺鍒?scope 鏁伴噺鍙婂彉閲忓€奸暱搴︼紝浣?`make_dump` 浠嶅師鏍蜂繚瀛?`adapter` 鍜?`breakpoint` 瀛楁锛涚洿鎺ヤ紶鍏ラ暱鍊煎悗锛宍write_dump` 鐨?`validate_dump` 涔熶細鎺ュ彈骞舵寔涔呭寲銆傞伩鍏嶈鎷掑悎娉曢暱璺緞鐨勭悊鐢憋紝瀵硅矾寰勫瓧娈垫湁閬撶悊锛屼絾涓嶈冻浠ヨ瘉鏄庢墍鏈?dump 鍊奸兘鏈変笂闄愩€? 
  **鍙瘉浼垽鎹細** 鐢ㄨ秴闀?`breakpoint.condition` 鎴?`adapter` 璋冪敤 `make_dump`銆乣write_dump`锛涜嫢浠嶈兘閫氳繃鏍￠獙骞跺啓鍏ワ紝闀垮害杈圭晫浠嶆湭鍏抽棴銆傚缓璁寜瀛楁璁鹃檺鎴栨槑纭帓闄よ矾寰勫瓧娈碉紝骞惰鐩栫洿鎺ユ瀯閫?dump 鐨勬祴璇曘€?
## OPTIONAL

- `tests/test_engine_parity.py:89` 鈥?`_TIMING_RE` 宸插彧鍖归厤 鈥淩an N test(s) in 鈥鈥?杩欎竴鏍煎紡锛屼慨澶嶄簡浠绘剰 `in Ns` 琚竻娲楃殑闂锛涗絾鐩墠娌℃湁琛岄/琛屽熬閿氬畾锛屼换鎰忚緭鍑烘枃鏈腑鍙鍖呭惈璇ョ墖娈典粛浼氳鏇挎崲銆? 
  **鍙瘉浼垽鎹細** 瀵?`app output: Ran 2 tests in 3s` 褰掍竴鍖栧悗鑻ュ彂鐢熷彉鍖栵紝灏辫鏄庝粛浼氳娓呮礂闈?unittest 杈撳嚭銆傚彲鑰冭檻闄愬畾瀹屾暣杈撳嚭琛屻€?- `src/bugfix_loop/probe.py:237` 鈥?scope 鏁伴噺闄愬埗鏄湪 `list(adapter.get_scopes(top))` 瀹屾暣鍙栧洖鍚庢墠鎴柇銆傝緭鍑烘暟閲忓彈闄愬苟姝ｇ‘鏍囪 `truncated`锛屼絾瓒呭ぇ鍝嶅簲浠嶄細鍏堣瀹屾暣鐗╁寲銆? 
  **鍙瘉浼垽鎹細** 鑻ラ€傞厤鍣ㄨ繑鍥炴瀬澶ч噺 scopes锛岄噰闆嗛樁娈典粛浼氬厛鍒嗛厤瀹屾暣鍒楄〃锛涘彲閫氳繃鍒嗛〉/鍗忚绔暟閲忛檺鍒舵垨涓撻棬鐨勫ぇ鍝嶅簲娴嬭瘯鍐冲畾鏄惁闇€瑕佽皟鏁淬€?
## NOTES

- `src/bugfix_loop/dap.py:37` 鈥?**宸插叧闂細** header 寮€濮嬪悗 EOF 浼氭姏 `DAPError`锛涙柊澧炴埅鏂?header 鐢ㄤ緥瑕嗙洊璇ヨ矾寰勩€?- `src/bugfix_loop/probe.py:35`銆乣src/bugfix_loop/probe.py:237` 鈥?**宸插叧闂細** scope 鏁伴噺闄愬埗涓?`MAX_SCOPES`锛岃秴闄愪細璁剧疆 `truncated`銆?- `src/bugfix_loop/probe.py:417`銆乣src/bugfix_loop/probe.py:509` 鈥?**宸插叧闂細** 鎻℃墜寮傚父瑙﹀彂娓呯悊锛沗stop()` 浼氱粓姝㈠苟绛夊緟杩涚▼銆佸叧闂閬撳苟 join reader 绾跨▼銆傛柊澧炴祴璇曡鐩栨彙鎵嬪け璐ュ悗鐨勮繘绋嬫竻鐞嗐€?- `src/bugfix_loop/tools.py:561`銆乣src/bugfix_loop/tools.py:649` 鈥?**宸插叧闂細** 鍚?`/` 鐨勬ā寮忔寜鐩稿璺緞鍖归厤锛屼笉鍚?`/` 鐨勬ā寮忔寜璺緞缁勪欢鍖归厤锛泂andbox 涓?`grep_repo` 鍏辩敤鍖归厤閫昏緫銆傛柊澧炵洰褰?glob 娴嬭瘯瑕嗙洊 `logs/*.log`銆?- `README.md:90`銆乣README.md:126` 鈥?**宸插叧闂細** 鏂囨。琛ュ厖浜?`inspect.artifact_manifest` 鍜屼换鍔″瓧娈?`artifact_globs`銆?- `src/bugfix_loop/uloop.py:119` 鈥?**宸插叧闂細** 浠呮帴鍙?`Ready is True`锛屽瓧绗︿覆 `"false"` 涓嶄細閫氳繃妫€鏌ワ紱鏂板娴嬭瘯瑕嗙洊銆?- 娴嬭瘯缁撴灉閲囩敤浣犳彁渚涚殑鍩虹嚎锛?64 tests锛? 涓?Windows 閿佹祴璇曡烦杩囷級锛涙湰杞湭鐙珛閲嶈窇銆?hook: Stop
hook: Stop Failed
tokens used
55,096
VERDICT: adjust

## MUST_FIX

- `src/bugfix_loop/probe.py:161`銆乣src/bugfix_loop/probe.py:187` 鈥?**dump 闀垮害闄愬埗灏氭湭褰㈡垚瀹屾暣濂戠害銆?* `collect_dump` 宸查檺鍒?scope 鏁伴噺鍙婂彉閲忓€奸暱搴︼紝浣?`make_dump` 浠嶅師鏍蜂繚瀛?`adapter` 鍜?`breakpoint` 瀛楁锛涚洿鎺ヤ紶鍏ラ暱鍊煎悗锛宍write_dump` 鐨?`validate_dump` 涔熶細鎺ュ彈骞舵寔涔呭寲銆傞伩鍏嶈鎷掑悎娉曢暱璺緞鐨勭悊鐢憋紝瀵硅矾寰勫瓧娈垫湁閬撶悊锛屼絾涓嶈冻浠ヨ瘉鏄庢墍鏈?dump 鍊奸兘鏈変笂闄愩€? 
  **鍙瘉浼垽鎹細** 鐢ㄨ秴闀?`breakpoint.condition` 鎴?`adapter` 璋冪敤 `make_dump`銆乣write_dump`锛涜嫢浠嶈兘閫氳繃鏍￠獙骞跺啓鍏ワ紝闀垮害杈圭晫浠嶆湭鍏抽棴銆傚缓璁寜瀛楁璁鹃檺鎴栨槑纭帓闄よ矾寰勫瓧娈碉紝骞惰鐩栫洿鎺ユ瀯閫?dump 鐨勬祴璇曘€?
## OPTIONAL

- `tests/test_engine_parity.py:89` 鈥?`_TIMING_RE` 宸插彧鍖归厤 鈥淩an N test(s) in 鈥鈥?杩欎竴鏍煎紡锛屼慨澶嶄簡浠绘剰 `in Ns` 琚竻娲楃殑闂锛涗絾鐩墠娌℃湁琛岄/琛屽熬閿氬畾锛屼换鎰忚緭鍑烘枃鏈腑鍙鍖呭惈璇ョ墖娈典粛浼氳鏇挎崲銆? 
  **鍙瘉浼垽鎹細** 瀵?`app output: Ran 2 tests in 3s` 褰掍竴鍖栧悗鑻ュ彂鐢熷彉鍖栵紝灏辫鏄庝粛浼氳娓呮礂闈?unittest 杈撳嚭銆傚彲鑰冭檻闄愬畾瀹屾暣杈撳嚭琛屻€?- `src/bugfix_loop/probe.py:237` 鈥?scope 鏁伴噺闄愬埗鏄湪 `list(adapter.get_scopes(top))` 瀹屾暣鍙栧洖鍚庢墠鎴柇銆傝緭鍑烘暟閲忓彈闄愬苟姝ｇ‘鏍囪 `truncated`锛屼絾瓒呭ぇ鍝嶅簲浠嶄細鍏堣瀹屾暣鐗╁寲銆? 
  **鍙瘉浼垽鎹細** 鑻ラ€傞厤鍣ㄨ繑鍥炴瀬澶ч噺 scopes锛岄噰闆嗛樁娈典粛浼氬厛鍒嗛厤瀹屾暣鍒楄〃锛涘彲閫氳繃鍒嗛〉/鍗忚绔暟閲忛檺鍒舵垨涓撻棬鐨勫ぇ鍝嶅簲娴嬭瘯鍐冲畾鏄惁闇€瑕佽皟鏁淬€?
## NOTES

- `src/bugfix_loop/dap.py:37` 鈥?**宸插叧闂細** header 寮€濮嬪悗 EOF 浼氭姏 `DAPError`锛涙柊澧炴埅鏂?header 鐢ㄤ緥瑕嗙洊璇ヨ矾寰勩€?- `src/bugfix_loop/probe.py:35`銆乣src/bugfix_loop/probe.py:237` 鈥?**宸插叧闂細** scope 鏁伴噺闄愬埗涓?`MAX_SCOPES`锛岃秴闄愪細璁剧疆 `truncated`銆?- `src/bugfix_loop/probe.py:417`銆乣src/bugfix_loop/probe.py:509` 鈥?**宸插叧闂細** 鎻℃墜寮傚父瑙﹀彂娓呯悊锛沗stop()` 浼氱粓姝㈠苟绛夊緟杩涚▼銆佸叧闂閬撳苟 join reader 绾跨▼銆傛柊澧炴祴璇曡鐩栨彙鎵嬪け璐ュ悗鐨勮繘绋嬫竻鐞嗐€?- `src/bugfix_loop/tools.py:561`銆乣src/bugfix_loop/tools.py:649` 鈥?**宸插叧闂細** 鍚?`/` 鐨勬ā寮忔寜鐩稿璺緞鍖归厤锛屼笉鍚?`/` 鐨勬ā寮忔寜璺緞缁勪欢鍖归厤锛泂andbox 涓?`grep_repo` 鍏辩敤鍖归厤閫昏緫銆傛柊澧炵洰褰?glob 娴嬭瘯瑕嗙洊 `logs/*.log`銆?- `README.md:90`銆乣README.md:126` 鈥?**宸插叧闂細** 鏂囨。琛ュ厖浜?`inspect.artifact_manifest` 鍜屼换鍔″瓧娈?`artifact_globs`銆?- `src/bugfix_loop/uloop.py:119` 鈥?**宸插叧闂細** 浠呮帴鍙?`Ready is True`锛屽瓧绗︿覆 `"false"` 涓嶄細閫氳繃妫€鏌ワ紱鏂板娴嬭瘯瑕嗙洊銆?- 娴嬭瘯缁撴灉閲囩敤浣犳彁渚涚殑鍩虹嚎锛?64 tests锛? 涓?Windows 閿佹祴璇曡烦杩囷級锛涙湰杞湭鐙珛閲嶈窇銆?
