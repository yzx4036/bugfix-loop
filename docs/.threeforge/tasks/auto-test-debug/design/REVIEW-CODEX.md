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
session id: 01a2899e-3189-78e0-9d53-c4a960ecf0fd
--------
user
浣犳槸瀵规姉瀹℃煡鑰咃紙涓夐敾鐨?Codex 鑵匡級銆傚彧璇诲鏌?E:\_Proj\LangGraphProj\bugfix-loop 褰撳墠**鏈彁浜ょ殑宸ヤ綔鍖?*锛?`git status --short` 鍒楀嚭鐨勪慨鏀规枃浠?+ 鏈窡韪殑鏂版枃浠讹紙adapters.py / dap.py / probe.py / uloop.py / tests/test_probe.py / tests/test_uloop.py / tests/fake_dap_adapter.py / tests/fake_uloop.py锛夈€?鍩虹嚎锛氭渶杩戜竴娆℃彁浜わ紙ec6a5a1锛夈€?
## 鑳屾櫙涓庣害鏉?
- 椤圭洰锛歜ugfix-loop锛孡angGraph 浼樺厛銆乵inigraph 闆朵緷璧栧厹搴曪紙runtime.py 鑷姩閫夋嫨锛夈€?- 鏈疆瀵瑰簲 GitHub issue #7 #8 #9 #14锛屼互鍙?#15/#16 鐨勪竴閮ㄥ垎銆?- 纭害鏉燂紙README 濂戠害锛夛細CLI 瀛愬懡浠や笌 JSON 瀛楁涓嶅洖褰掞紱閫€鍑虹爜濂戠害涓嶅彉锛涚绾块浂渚濊禆鍙窇锛涘弻寮曟搸琛屼负涓€鑷达紱涓嶅緱涓鸿繃闂ㄥ垹鏀规祴璇曞垽鎹€?- 楠屾敹鍩虹嚎鍛戒护锛圵indows锛宲atch 闇€鍦?PATH锛夛細
  `PYTHONPATH=src python -m unittest discover -s tests -q` 鈫?鏈熸湜 OK锛堜粎 2 涓?Windows 閿佹祴璇?skip锛夈€?
## 瀹℃煡閲嶇偣

1. 閫昏緫/杈圭晫/骞跺彂锛?   - runner.py 鐨?schema 杩佺Щ涓?load_state 澶辫触璺緞锛泂ave_state 鐩栫珷鏄惁鏈夊壇浣滅敤銆?   - adapters.py 娉ㄥ唽琛?+ nodes.verify 鐨?adapter 瑙ｆ瀽锛堟湭鐭?adapter銆佽秴鏃躲€乺epeat 璇箟锛夈€?   - tools.py 鐨?.bugfixignore 鍖归厤锛坈opytree ignore 鍥炶皟銆乬rep_repo 璺宠繃閫昏緫锛夈€乤rchive_artifact 鍛藉悕鍐茬獊銆乺un_cmd max_output 榛樿鍊笺€?   - probe.py 鐨?dump 鏍￠獙涓?collect_dump 涓婇檺锛沝ap.py 鐨勫抚瑙ｆ瀽锛堢煭璇汇€丒OF銆佽秴鏃躲€佺嚎绋嬬粓姝級锛泆loop.py 鐨?JSON 瀹归敊涓?ANSI 娓呮礂銆?2. 娴嬭瘯璐ㄩ噺锛氭槸鍚︽湁鎺╃洊缂洪櫡鐨勬柇瑷€銆佹槸鍚︽妸涓嶇‘瀹氶噺锛堟椂闂?绔彛/璺緞锛夊啓杩涘姣斻€佽烦杩囪矾寰勬槸鍚﹁鏂版祴璇曞舰鍚岃櫄璁俱€?3. 涓庢棦鏈夊绾︾殑鍋忕锛歴tate.json 瀛楁婕旇繘銆乢RESULT_FIELDS 涓嶅彉銆乮nspect 鏂板瀛楁鏄惁鏈?README 鍚屾銆?4. 瀹夊叏锛歛rtifact 鏂囦欢鍚嶈矾寰勯€冮€搞€乨ump 閲岀殑鍊奸暱搴︿笂闄愩€佸瓙杩涚▼娓呯悊锛圖AP/uloop锛夈€?
## 杈撳嚭鏍煎紡锛堝繀椤伙級

鍏堢粰缁撹琛岋細`VERDICT: go | adjust | no-go`
鐒跺悗鍒嗕笁鑺傦細
- MUST_FIX锛氭瘡鏉″惈 file:line銆侀棶棰樸€佹湡鏈涜涓恒€侀獙璇佹柟娉曘€佸彲鍚﹁瘉浼殑鍒ゆ嵁
- OPTIONAL锛氬悓涓婁絾闈為樆濉?- NOTES锛氳瀵?璧炴壃/鍚庣画寤鸿
涓嶈淇敼浠讳綍涓氬姟浠ｇ爜锛涗笉瑕?git 鎿嶄綔銆?

hook: SessionStart
hook: SessionStart Completed
hook: UserPromptSubmit
hook: UserPromptSubmit Completed
codex
灏忚搐鍝ワ紝鎴戜細鎸夊彧璇绘柟寮忓厛璇诲彇鍗忎綔瑙勫垯銆佹ˉ鎺ヤ换鍔¤鏄庡拰 Git 宸ヤ綔鍖虹姸鎬侊紝鍐嶅鐓?`ec6a5a1` 瀹℃煡鎸囧畾鏀瑰姩涓庣浉鍏虫祴璇曪紱涓嶄細鏀规枃浠舵垨杩愯 Git 鍐欐搷浣溿€?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '& "$env:USERPROFILE'"\\.codex\\hooks\\run-ruoxi-brain.cmd\"; rg --files -g 'AGENTS.md' -g 'docs/.hermes/context.md' -g 'docs/.hermes/tasks/**/task.json' -g 'docs/.hermes/tasks/**/status.json' -g '"'!**/.git/**'"'; git status --short; git diff --stat ec6a5a1; git diff --name-status ec6a5a1" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 593ms:
warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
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
warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
 README.md                   |  23 +++++
 src/bugfix_loop/nodes.py    | 124 +++++++++++++++++++++---
 src/bugfix_loop/runner.py   | 119 ++++++++++++++++++++++-
 src/bugfix_loop/state.py    |   6 ++
 src/bugfix_loop/tools.py    |  96 +++++++++++++++++--
 tests/test_bugfix_loop.py   | 224 ++++++++++++++++++++++++++++++++++++++++++++
 tests/test_engine_parity.py |   9 +-
 tests/test_patch_apply.py   |  11 ++-
 8 files changed, 583 insertions(+), 29 deletions(-)
warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
M	README.md
M	src/bugfix_loop/nodes.py
M	src/bugfix_loop/runner.py
M	src/bugfix_loop/state.py
M	src/bugfix_loop/tools.py
M	tests/test_bugfix_loop.py
M	tests/test_engine_parity.py
M	tests/test_patch_apply.py

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-ChildItem -Force; rg --files -g 'AGENTS.md' -g 'docs/.threeforge/**' -g 'src/bugfix_loop/*.py' -g 'tests/*.py' -g 'README.md' -g '"'!**/.git/**'"'; git diff -- README.md src/bugfix_loop/nodes.py src/bugfix_loop/runner.py src/bugfix_loop/state.py src/bugfix_loop/tools.py tests/test_bugfix_loop.py tests/test_engine_parity.py tests/test_patch_apply.py" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 320ms:

    鐩綍:E:\_Proj\LangGraphProj\bugfix-loop

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d--h-          2026/12/18    18:03                .git
d----          2026/12/17    10:30                .github
d----          2026/12/17    10:35                .venv
d----          2026/12/17    10:30                docs
d----          2026/12/17    10:30                examples
d----          2026/12/18    22:46                logs
d----          2026/12/17    10:35                scripts
d----          2026/12/17    10:35                src
d----          2026/12/18    18:02                tests
-a---          2026/12/17    10:35            484 .env
-a---          2026/12/17    10:30            484 .env.example
-a---          2026/12/17    10:30             67 .gitignore
-a---          2026/12/17    10:30           1082 LICENSE
-a---          2026/12/17    10:50            463 pyproject.toml
-a---          2026/12/18    17:40           9638 README.md
tests\test_uloop.py
tests\test_probe.py
tests\test_patch_apply.py
tests\test_engine_parity.py
tests\test_bugfix_loop.py
tests\fake_uloop.py
tests\fake_dap_adapter.py
src\bugfix_loop\__main__.py
src\bugfix_loop\__init__.py
src\bugfix_loop\uloop.py
src\bugfix_loop\tools.py
src\bugfix_loop\state.py
src\bugfix_loop\runtime.py
src\bugfix_loop\runner.py
src\bugfix_loop\probe.py
src\bugfix_loop\nodes.py
src\bugfix_loop\minigraph.py
src\bugfix_loop\llm.py
src\bugfix_loop\graph.py
src\bugfix_loop\dap.py
src\bugfix_loop\cli.py
src\bugfix_loop\adapters.py
README.md
diff --git a/README.md b/README.md
index aa8ba18..af55149 100644
--- a/README.md
+++ b/README.md
@@ -113,6 +113,29 @@ review_verdict, patch_files, report, artifacts
 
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
 
 `llm.py` 鎸夌幆澧冨彉閲?> `.env` > 榛樿鍊艰В鏋愩€傞粯璁ゆ棤 key 鏃剁敤 `mock`锛堢‘瀹氭€х绾胯緭鍑猴紝娴嬭瘯涓庢紨绀虹敤锛夈€?diff --git a/src/bugfix_loop/nodes.py b/src/bugfix_loop/nodes.py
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
diff --git a/src/bugfix_loop/tools.py b/src/bugfix_loop/tools.py
index 16daa10..3515c9a 100644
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
+    ignore = _ignore_matcher(patterns)
     sandbox = Path(tempfile.mkdtemp(prefix="bugfix-sandbox-"))
     try:
         shutil.copytree(
@@ -523,13 +538,71 @@ def repo_sandbox(repo: str | Path):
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
+    """Name-level glob match (``dir/`` is treated as ``dir``)."""
+    for pattern in patterns:
+        pattern = pattern.rstrip("/")
+        if pattern and fnmatch.fnmatch(name, pattern):
+            return True
+    return False
+
+
+def _ignore_matcher(patterns):
+    """``shutil.copytree`` ignore callback for name-level glob patterns."""
+    def _ignore(directory, names):
+        return {name for name in names if _matches_ignore(name, patterns)}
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
@@ -540,7 +613,10 @@ def read_text(path: str | Path, limit: int = MAX_READ_BYTES) -> str:
 
 
 def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
-    """Case-insensitive regex search across text files under ``root``."""
+    """Case-insensitive regex search across text files under ``root``.
+
+    ``SKIP_DIRS`` and the project's ``.bugfixignore`` globs are both honoured.
+    """
     try:
         rx = re.compile(pattern, re.IGNORECASE)
     except re.error:
@@ -548,6 +624,7 @@ def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
     hits: list[dict] = []
     base = Path(root)
     base_resolved = base.resolve()
+    ignores = load_bugfixignore(base)
     for path in base.rglob("*"):
         if len(hits) >= limit:
             break
@@ -555,7 +632,10 @@ def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
             continue
         # Only skip directories that are actually *below* root: SKIP_DIRS
         # must not match ancestors of the repo itself.
-        if any(part in SKIP_DIRS for part in path.relative_to(base).parts):
+        parts = path.relative_to(base).parts
+        if any(part in SKIP_DIRS for part in parts):
+            continue
+        if ignores and any(_matches_ignore(part, ignores) for part in parts):
             continue
         # Refuse symlinks that point outside the repository.
         resolved = path.resolve()
diff --git a/tests/test_bugfix_loop.py b/tests/test_bugfix_loop.py
index faaf66e..dbadbc2 100644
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
@@ -350,6 +352,227 @@ class BugFixLoopTests(unittest.TestCase):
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
@@ -574,6 +797,7 @@ class BugFixLoopTests(unittest.TestCase):
                 "review_verdict",
                 "report",
                 "artifacts",
+                "artifact_manifest",
                 "log",
             },
         )
diff --git a/tests/test_engine_parity.py b/tests/test_engine_parity.py
index 0b42539..27a7e08 100644
--- a/tests/test_engine_parity.py
+++ b/tests/test_engine_parity.py
@@ -85,6 +85,8 @@ _KNOWN_DIVERGENCES = {("RuntimeError", "GraphRecursionError")}
 
 #: Transient sandbox path embedded in verify output / escalate reports.
 _SANDBOX_PATH_RE = re.compile(r"bugfix-sandbox-[A-Za-z0-9_.-]+")
+#: unittest prints wall-clock timings that differ between two engine runs.
+_TIMING_RE = re.compile(r"\bin \d+(?:\.\d+)?s\b")
 
 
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
+            key: _TIMING_RE.sub("in <t>s", _SANDBOX_PATH_RE.sub("bugfix-sandbox-<tmp>", value))
             if isinstance(value, str)
             else value
             for key, value in state.items()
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


codex
鎴戠湅鍒版湰娆″伐浣滃尯闄や唬鐮佸杩樻柊澧炰簡 `docs/.threeforge/tasks/auto-test-debug/`锛涜繖涓嶅湪浣犲垪鍑虹殑鏂板鏂囦欢娓呭崟閲屻€傛垜浼氳鍙栧叾浠诲姟鍏冩暟鎹互纭瀹℃煡杈圭晫锛屽悓鏃堕噸鐐硅拷鏌ヨ秴鏃舵竻鐞嗐€佸拷鐣ヨ鍒欍€乤rtifact 璺緞涓?dump 鏍￠獙杩欎簺杈圭晫銆?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-ChildItem -LiteralPath docs -Recurse -Force | Select-Object FullName,Length; Get-ChildItem -LiteralPath docs/.threeforge/tasks/auto-test-debug -Force | Select-Object Name,Length; rg -n "''^(#|##)|" docs/.threeforge/tasks/auto-test-debug -g '"'*.json' -g '*.md'" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 290ms:

docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1:WARNING: This thread is configured to ask a human for approval. `codex exec` runs non-interactively and immediately rejects approval requests it receives.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:2:- To review requests yourself, run this turn from the TUI.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:3:- To change the thread's saved reviewer, pass `--config 'approvals_reviewer="auto_review"'` to `codex exec resume`.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:4:- To disable approval prompts for this and future turns, pass `--config 'approval_policy="never"'` to `codex exec resume`.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:5:OpenAI Codex v0.177.4
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:6:--------
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:7:workdir: E:\_Proj\LangGraphProj\bugfix-loop
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:8:model: gpt-6-luna
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:9:provider: openai
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:10:approval: on-request
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:11:sandbox: read-only
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:12:reasoning effort: high
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:13:reasoning summaries: none
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:14:session id: 01a2899e-3189-78e0-9d53-c4a960ecf0fd
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:15:--------
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:16:user
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:17:娴ｇ姵妲哥€佃濮夌€光剝鐓￠懓鍜冪礄娑撳鏁鹃惃?Codex 閼靛尅绱氶妴鍌氬涧鐠囪顓搁弻?E:\_Proj\LangGraphProj\bugfix-loop 瑜版挸澧?*閺堫亝褰佹禍銈囨畱瀹搞儰缍旈崠?*閿?`git status --short` 閸掓鍤惃鍕叏閺€瑙勬瀮娴?+ 閺堫亣绐￠煪顏嗘畱閺傜増鏋冩禒璁圭礄adapters.py / dap.py / probe.py / uloop.py / tests/test_probe.py / tests/test_uloop.py / tests/fake_dap_adapter.py / tests/fake_uloop.py閿涘鈧?閸╄櫣鍤庨敍姘付鏉╂垳绔村▎鈩冨絹娴溿倧绱檈c6a5a1閿涘鈧?
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:18:## 閼冲本娅欐稉搴ｅ閺?
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:19:- 妞ゅ湱娲伴敍姝渦gfix-loop閿涘angGraph 娴兼ê鍘涢妴涔礽nigraph 闂嗘湹绶风挧鏍у幑鎼存洩绱檙untime.py 閼奉亜濮╅柅澶嬪閿涘鈧?- 閺堫剝鐤嗙€电懓绨?GitHub issue #7 #8 #9 #14閿涘奔浜掗崣?#15/#16 閻ㄥ嫪绔撮柈銊ュ瀻閵?- 绾剛瀹抽弶鐕傜礄README 婵傛垹瀹抽敍澶涚窗CLI 鐎涙劕鎳℃禒銈勭瑢 JSON 鐎涙顔屾稉宥呮礀瑜版帪绱遍柅鈧崙铏圭垳婵傛垹瀹虫稉宥呭綁閿涙稓顬囩痪鍧楁祩娓氭繆绂嗛崣顖濈獓閿涙稑寮诲鏇熸惛鐞涘奔璐熸稉鈧懛杈剧幢娑撳秴绶辨稉楦跨箖闂傘劌鍨归弨瑙勭ゴ鐠囨洖鍨介幑顔衡偓?- 妤犲本鏁归崺铏瑰殠閸涙垝鎶ら敍鍦礽ndows閿涘atch 闂団偓閸?PATH閿涘绱?
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:20:  `PYTHONPATH=src python -m unittest discover -s tests -q` 閳?閺堢喐婀?OK閿涘牅绮?2 娑?Windows 闁夸焦绁寸拠?skip閿涘鈧?
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:21:## 鐎光剝鐓￠柌宥囧仯
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:22:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:23:1. 闁槒绶?鏉堝湱鏅?楠炶泛褰傞敍?   - runner.py 閻?schema 鏉╀胶些娑?load_state 婢惰精瑙︾捄顖氱窞閿涙硞ave_state 閻╂牜鐝烽弰顖氭儊閺堝澹囨担婊呮暏閵?   - adapters.py 濞夈劌鍞界悰?+ nodes.verify 閻?adapter 鐟欙絾鐎介敍鍫熸弓閻?adapter閵嗕浇绉撮弮韬测偓涔篹peat 鐠囶厺绠熼敍澶堚偓?   - tools.py 閻?.bugfixignore 閸栧綊鍘ら敍鍧坥pytree ignore 閸ョ偠鐨熼妴涔瑀ep_repo 鐠哄疇绻冮柅鏄忕帆閿涘鈧工rchive_artifact 閸涜棄鎮曢崘鑼崐閵嗕购un_cmd max_output 姒涙顓婚崐绗衡偓?   - probe.py 閻?dump 閺嶏繝鐛欐稉?collect_dump 娑撳﹪妾洪敍娌漚p.py 閻ㄥ嫬鎶氱憴锝嗙€介敍鍫㈢叚鐠囨眹鈧笒OF閵嗕浇绉撮弮韬测偓浣哄殠缁嬪绮撳顫礆閿涙硢loop.py 閻?JSON 鐎瑰綊鏁婃稉?ANSI 濞撳懏绀傞妴?2. 濞村鐦拹銊╁櫤閿涙碍妲搁崥锔芥箒閹衡晝娲婄紓娲閻ㄥ嫭鏌囩懛鈧妴浣规Ц閸氾附濡告稉宥団€樼€规岸鍣洪敍鍫熸闂?缁旑垰褰?鐠侯垰绶為敍澶婂晸鏉╂稑顕В鏂烩偓浣界儲鏉╁洩鐭惧鍕Ц閸氾箒顔€閺傜増绁寸拠鏇炶埌閸氬矁娅勭拋淇扁偓?3. 娑撳孩妫﹂張澶婎殩缁撅妇娈戦崑蹇曨瀲閿涙tate.json 鐎涙顔屽鏃囩箻閵嗕耿RESULT_FIELDS 娑撳秴褰夐妴涔畁spect 閺傛澘顤冪€涙顔岄弰顖氭儊閺?README 閸氬本顒為妴?4. 鐎瑰鍙忛敍姝況tifact 閺傚洣娆㈤崥宥堢熅瀵板嫰鈧啴鈧悶鈧龚ump 闁插瞼娈戦崐濂告毐鎼达缚绗傞梽鎰┾偓浣哥摍鏉╂稓鈻煎〒鍛倞閿涘湒AP/uloop閿涘鈧?
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:24:## 鏉堟挸鍤弽鐓庣础閿涘牆绻€妞や紮绱?
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:25:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:26:閸忓牏绮扮紒鎾诡啈鐞涘矉绱癭VERDICT: go | adjust | no-go`
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:27:閻掕泛鎮楅崚鍡曠瑏閼哄偊绱?
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:28:- MUST_FIX閿涙碍鐦￠弶鈥虫儓 file:line閵嗕線妫舵０妯糕偓浣规埂閺堟稖顢戞稉鎭掆偓渚€鐛欑拠浣规煙濞夋洏鈧礁褰查崥锕佺槈娴碱亞娈戦崚銈嗗祦
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:29:- OPTIONAL閿涙艾鎮撴稉濠佺稻闂堢偤妯嗘繅?- NOTES閿涙俺顫囩€?鐠х偞澹?閸氬海鐢诲楦款唴
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:30:娑撳秷顩︽穱顔芥暭娴犺缍嶆稉姘娴狅絿鐖滈敍娑楃瑝鐟?git 閹垮秳缍旈妴?
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:31:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:32:hook: SessionStart
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:33:hook: SessionStart Completed
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:34:hook: UserPromptSubmit
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:35:hook: UserPromptSubmit Completed
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:36:codex
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:37:鐏忓繗鎼愰崫銉礉閹存垳绱伴幐澶婂涧鐠囩粯鏌熷蹇撳帥鐠囪褰囬崡蹇庣稊鐟欏嫬鍨妴浣顾夐幒銉ゆ崲閸斅ゎ嚛閺勫骸鎷?Git 瀹搞儰缍旈崠铏瑰Ц閹緤绱濋崘宥咁嚠閻?`ec6a5a1` 鐎光剝鐓￠幐鍥х暰閺€鐟板З娑撳海娴夐崗铏ゴ鐠囨洩绱辨稉宥勭窗閺€瑙勬瀮娴犺埖鍨ㄦ潻鎰攽 Git 閸愭瑦鎼锋担婧库偓?exec
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:38:"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '& "$env:USERPROFILE'"\\.codex\\hooks\\run-ruoxi-brain.cmd\"; rg --files -g 'AGENTS.md' -g 'docs/.hermes/context.md' -g 'docs/.hermes/tasks/**/task.json' -g 'docs/.hermes/tasks/**/status.json' -g '"'!**/.git/**'"'; git status --short; git diff --stat ec6a5a1; git diff --name-status ec6a5a1" in E:\_Proj\LangGraphProj\bugfix-loop
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:39: succeeded in 593ms:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:40:warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:41:warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:42: M README.md
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:43: M src/bugfix_loop/nodes.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:44: M src/bugfix_loop/runner.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:45: M src/bugfix_loop/state.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:46: M src/bugfix_loop/tools.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:47: M tests/test_bugfix_loop.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:48: M tests/test_engine_parity.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:49: M tests/test_patch_apply.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:50:?? docs/.threeforge/tasks/auto-test-debug/
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:51:?? src/bugfix_loop/adapters.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:52:?? src/bugfix_loop/dap.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:53:?? src/bugfix_loop/probe.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:54:?? src/bugfix_loop/uloop.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:55:?? tests/fake_dap_adapter.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:56:?? tests/fake_uloop.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:57:?? tests/test_probe.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:58:?? tests/test_uloop.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:59:warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:60: README.md                   |  23 +++++
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:61: src/bugfix_loop/nodes.py    | 124 +++++++++++++++++++++---
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:62: src/bugfix_loop/runner.py   | 119 ++++++++++++++++++++++-
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:63: src/bugfix_loop/state.py    |   6 ++
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:64: src/bugfix_loop/tools.py    |  96 +++++++++++++++++--
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:65: tests/test_bugfix_loop.py   | 224 ++++++++++++++++++++++++++++++++++++++++++++
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:66: tests/test_engine_parity.py |   9 +-
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:67: tests/test_patch_apply.py   |  11 ++-
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:68: 8 files changed, 583 insertions(+), 29 deletions(-)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:69:warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:70:M	README.md
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:71:M	src/bugfix_loop/nodes.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:72:M	src/bugfix_loop/runner.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:73:M	src/bugfix_loop/state.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:74:M	src/bugfix_loop/tools.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:75:M	tests/test_bugfix_loop.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:76:M	tests/test_engine_parity.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:77:M	tests/test_patch_apply.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:78:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:79:exec
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:80:"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-ChildItem -Force; rg --files -g 'AGENTS.md' -g 'docs/.threeforge/**' -g 'src/bugfix_loop/*.py' -g 'tests/*.py' -g 'README.md' -g '"'!**/.git/**'"'; git diff -- README.md src/bugfix_loop/nodes.py src/bugfix_loop/runner.py src/bugfix_loop/state.py src/bugfix_loop/tools.py tests/test_bugfix_loop.py tests/test_engine_parity.py tests/test_patch_apply.py" in E:\_Proj\LangGraphProj\bugfix-loop
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:81: succeeded in 320ms:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:82:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:83:    閻╊喖缍?E:\_Proj\LangGraphProj\bugfix-loop
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:84:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:85:Mode                 LastWriteTime         Length Name
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:86:----                 -------------         ------ ----
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:87:d--h-          2026/12/18    18:03                .git
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:88:d----          2026/12/17    10:30                .github
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:89:d----          2026/12/17    10:35                .venv
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:90:d----          2026/12/17    10:30                docs
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:91:d----          2026/12/17    10:30                examples
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:92:d----          2026/12/18    22:46                logs
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:93:d----          2026/12/17    10:35                scripts
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:94:d----          2026/12/17    10:35                src
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:95:d----          2026/12/18    18:02                tests
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:96:-a---          2026/12/17    10:35            484 .env
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:97:-a---          2026/12/17    10:30            484 .env.example
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:98:-a---          2026/12/17    10:30             67 .gitignore
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:99:-a---          2026/12/17    10:30           1082 LICENSE
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:100:-a---          2026/12/17    10:50            463 pyproject.toml
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:101:-a---          2026/12/18    17:40           9638 README.md
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:102:tests\test_uloop.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:103:tests\test_probe.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:104:tests\test_patch_apply.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:105:tests\test_engine_parity.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:106:tests\test_bugfix_loop.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:107:tests\fake_uloop.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:108:tests\fake_dap_adapter.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:109:src\bugfix_loop\__main__.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:110:src\bugfix_loop\__init__.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:111:src\bugfix_loop\uloop.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:112:src\bugfix_loop\tools.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:113:src\bugfix_loop\state.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:114:src\bugfix_loop\runtime.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:115:src\bugfix_loop\runner.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:116:src\bugfix_loop\probe.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:117:src\bugfix_loop\nodes.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:118:src\bugfix_loop\minigraph.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:119:src\bugfix_loop\llm.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:120:src\bugfix_loop\graph.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:121:src\bugfix_loop\dap.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:122:src\bugfix_loop\cli.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:123:src\bugfix_loop\adapters.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:124:README.md
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:125:diff --git a/README.md b/README.md
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:126:index aa8ba18..af55149 100644
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:127:--- a/README.md
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:128:+++ b/README.md
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:129:@@ -113,6 +113,29 @@ review_verdict, patch_files, report, artifacts
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:130: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:131: 瀹歌尙鐓￠梽鎰煑閿涙艾鑻熼崣?`resume` / `run` 閸氬奔绔寸痪璺ㄢ柤閻㈣京鍤庣粙瀣敚閿涘潉<thread_dir>/.lock`閿涘瑕嗙悰灞藉閿涙稓鐡戦柨浣界Т閺冩儼顫?`BUGFIX_THREAD_LOCK_TIMEOUT`閿涘牓绮拋?10 缁夋帪绱濈搾鍛閹稿绻嶇悰宀勬晩鐠囶垶鈧偓閸戣櫣鐖?1閿涘鈧繖inspect` 閺勵垳鍑界拠浼欑礉娑撳秴寮稉搴″闁夸降鈧倽娉曢張鍝勬珤閸忓彉闊╅惄顔肩秿閿涘湤FS 缁涘绱氭稉濠勬畱闁夸浇顕㈡稊澶夌瑝閸嬫矮绻氱拠浣碘偓淇塱ndows 閻?`msvcrt` 闁夸礁鍨庨弨顖滄暠 `windows-latest` CI 閻喕绐囬敍鍦thon 3.12閿涘绱辩悮顐ｅ瘮閺堝娈戦柨浣规瀮娴犺泛婀?Windows 娑撳﹥妫ゅ▔鏇炲灩闂勩倧绱濈粚铏瑰殠缁嬪娲拌ぐ鏇熺閻炲棙妲?best-effort閵? 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:132:+## 娴犺濮熺€涙顔屾稉搴ㄣ€嶉惄顕€鍘ょ純?+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:133:+`task.json` 闂?`task_id / repo / bug / logs / test_cmd / build_cmd / max_attempts / allow_write` 婢舵牭绱濇潻妯绘暜閹镐緤绱?
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:134:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:135:+| 鐎涙顔?| 鐠囧瓨妲?|
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:136:+|------|------|
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:137:+| `adapter` | 濞村鐦幍褑顢?adapter 閸氬稄绱欐妯款吇 `shell`閿涙稑绱╅幙?濞村繗顫嶉崳?鐠佹儳顦?adapter 閻㈠崬鎮楃紒顓″嚡娴狅絾鏁為崘宀嬬礆 |
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:138:+| `test_timeout` | 閸楁洘顐煎ù瀣槸閸涙垝鎶ょ搾鍛缁夋帗鏆熼敍鍫ョ帛鐠?300閿?|
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:139:+| `repeat` | 閹垫捁藟娑撲礁鎮楀ù瀣槸闂団偓鏉╃偟鐢婚柅姘崇箖 N 濞嗏剝澧犵粻妤冭雹閿涘牓绮拋?1閿涙稐鎹㈡稉鈧径杈Е閸楀磭瀛╅敍?|
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:140:+| `ignore` | 妫版繂顦诲▽娆戭唸/閹兼粎鍌ㄩ幒鎺楁珟 glob閿涘牅绗?`.bugfixignore` 閸氬牆鑻熼敍?|
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:141:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:142:+妞ゅ湱娲扮痪褔绮拋銈呪偓鐓庡晸閸︺劋绮ㄦ惔鎾寸壌閻?`.bugfix-loop.toml`閿涘牅鎹㈤崝鈥崇摟濞堝吀绱崗鍫幢TOML 闂団偓鐟?Python 3.11+閿涘绱?
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:143:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:144:+```toml
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:145:+[test]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:146:+timeout = 600
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:147:+repeat = 3
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:148:+adapter = "shell"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:149:+ignore = ["Library", "Temp", "node_modules"]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:150:+```
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:151:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:152:+`.bugfixignore`閿涙矮绔寸悰灞肩娑?glob閿涘潉#` 濞夈劑鍣撮敍瀹峝ir/` 缁涘鐜?`dir`閿涘绱濋崥灞炬娴ｆ粎鏁ゆ禍?verify 濞屾瑧顔堟径宥呭煑娑?locate 閻ㄥ嫪绮ㄦ惔鎾存偝缁鳖潿鈧?+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:153: ## LLM 闁板秶鐤?
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:154: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:155: `llm.py` 閹稿骞嗘晶鍐ㄥ綁闁?> `.env` > 姒涙顓婚崐鑹靶掗弸鎰┾偓鍌炵帛鐠併倖妫?key 閺冨墎鏁?`mock`閿涘牏鈥樼€规碍鈧咁瀲缁捐儻绶崙鐚寸礉濞村鐦稉搴㈢川缁€铏规暏閿涘鈧?diff --git a/src/bugfix_loop/nodes.py b/src/bugfix_loop/nodes.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:156:index 460136e..0d3dce3 100644
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:157:--- a/src/bugfix_loop/nodes.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:158:+++ b/src/bugfix_loop/nodes.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:159:@@ -11,9 +11,13 @@ import json
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:160: import re
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:161: from pathlib import Path
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:162: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:163:+from .adapters import get_test_adapter
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:164: from .llm import LLM
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:165:+from .probe import debug_context
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:166: from .state import BugFixState
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:167: from .tools import (
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:168:+    DEFAULT_TIMEOUT,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:169:+    archive_artifact,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:170:     check_rel_path,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:171:     extract_keywords,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:172:     grep_repo,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:173:@@ -139,12 +143,20 @@ def locate(state: BugFixState) -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:174:         f"Grep hits:\n" + "\n".join(evidence_lines[:30]) +
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:175:         "\n\nFile snippets:\n" + "\n\n".join(snippets)[:12_000]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:176:     )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:177:+    artifacts_dir = state.get("artifacts_dir") or ""
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:178:+    debug_text = debug_context(artifacts_dir) if artifacts_dir else ""
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:179:+    if debug_text:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:180:+        user += f"\n\nDebug probe dumps:\n{debug_text}"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:181:     data = _parse_json(llm.complete(system, user, json_mode=True))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:182:     suspects = [s for s in data.get("suspects", []) if isinstance(s, str)]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:183:     return {
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:184:         "hypothesis": data.get("hypothesis", ""),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:185:         "suspects": suspects or state.get("suspects", []),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:186:-        "log": [f"locate: {len(hits)} grep hits, suspects={suspects[:3]}"],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:187:+        "log": [
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:188:+            f"locate: {len(hits)} grep hits"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:189:+            + (", debug dumps attached" if debug_text else "")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:190:+            + f", suspects={suspects[:3]}"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:191:+        ],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:192:     }
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:193: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:194: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:195:@@ -211,12 +223,47 @@ def verify(state: BugFixState) -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:196:     build_cmd = (state.get("build_cmd") or "").strip()
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:197:     test_cmd = (state.get("test_cmd") or "").strip()
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:198: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:199:+    #: Full command output is archived; only the tail goes back into state.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:200:+    output_limit = 20_000
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:201:+    artifacts_dir = state.get("artifacts_dir")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:202:+    manifest: list[dict] = []
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:203:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:204:+    def tail(text: str) -> str:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:205:+        return text[-output_limit:]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:206:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:207:+    def archive(name, data, kind="text", source=""):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:208:+        if not artifacts_dir:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:209:+            return
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:210:+        manifest.append(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:211:+            archive_artifact(artifacts_dir, name, data, kind=kind, source=source)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:212:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:213:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:214:+    def archive_globs(sandbox_root):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:215:+        for pattern in state.get("artifact_globs") or []:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:216:+            try:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:217:+                matches = sorted(Path(sandbox_root).glob(pattern))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:218:+            except (OSError, ValueError):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:219:+                continue
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:220:+            for path in matches:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:221:+                if not path.is_file():
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:222:+                    continue
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:223:+                kind = (
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:224:+                    "report"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:225:+                    if path.suffix.lower() in {".xml", ".json"}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:226:+                    else "file"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:227:+                )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:228:+                try:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:229:+                    archive(path.name, path.read_bytes(), kind, f"glob:{pattern}")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:230:+                except OSError:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:231:+                    continue
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:232:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:233:     if not repo or not patch.strip():
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:234:         return {
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:235:             "verify_ok": False,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:236:             "verify_output": "nothing to verify: repo or patch is empty",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:237:             "attempts": attempts + 1,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:238:             "log": ["verify: skipped (empty repo or patch)"],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:239:+            "artifact_manifest": manifest,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:240:         }
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:241:     if not test_cmd:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:242:         # No defect test means no evidence: a patch that merely keeps a green
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:243:@@ -226,11 +273,28 @@ def verify(state: BugFixState) -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:244:             "verify_output": "cannot prove fix: no test_cmd configured",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:245:             "attempts": attempts + 1,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:246:             "log": ["verify: cannot_prove_fix (no test_cmd)"],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:247:+            "artifact_manifest": manifest,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:248:         }
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:249: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:250:+    adapter_name = (state.get("adapter") or "shell").strip()
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:251:+    try:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:252:+        test_adapter = get_test_adapter(adapter_name)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:253:+    except ValueError as exc:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:254:+        return {
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:255:+            "verify_ok": False,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:256:+            "verify_output": str(exc),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:257:+            "attempts": attempts + 1,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:258:+            "log": [f"verify: unknown test adapter {adapter_name!r}"],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:259:+            "artifact_manifest": manifest,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:260:+        }
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:261:+    timeout = int(state.get("test_timeout") or DEFAULT_TIMEOUT)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:262:+    repeat = int(state.get("repeat") or 1)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:263:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:264:     repo_path = str(Path(repo).expanduser().resolve())
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:265:     try:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:266:-        with repo_sandbox(repo_path) as sandbox:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:267:+        with repo_sandbox(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:268:+            repo_path, extra_ignores=tuple(state.get("ignore") or ())
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:269:+        ) as sandbox:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:270:             sandbox_str = str(sandbox)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:271:             # Validate every target inside the copy *before running anything*:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:272:             # -p1-stripped header paths plus the declared patch_files.  A
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:273:@@ -243,15 +307,20 @@ def verify(state: BugFixState) -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:274:             for rel in targets:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:275:                 safe_repo_path(sandbox_str, rel)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:276: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:277:-            code, output = run_cmd(test_cmd, cwd=sandbox_str)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:278:+            code, output = test_adapter(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:279:+                test_cmd, cwd=sandbox_str, timeout=timeout, max_output=None
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:280:+            )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:281:+            archive("verify-pre-patch.log", output, source="pre-patch test")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:282:+            archive_globs(sandbox_str)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:283:             if code == 0:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:284:                 return {
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:285:                     "verify_ok": False,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:286:-                    "verify_output": output,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:287:+                    "verify_output": tail(output),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:288:                     "attempts": attempts + 1,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:289:                     "log": ["verify: cannot_prove_fix (defect test is green before the patch)"],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:290:+                    "artifact_manifest": manifest,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:291:                 }
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:292:-            pre_code, pre_output = code, output
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:293:+            pre_code, pre_output = code, tail(output)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:294: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:295:             patch_problem = patch_unavailable_reason()
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:296:             if patch_problem:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:297:@@ -265,11 +334,13 @@ def verify(state: BugFixState) -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:298:                         f"verify: pre-patch red (exit={pre_code})",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:299:                         "verify: cannot_prove_fix (patch unavailable)",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:300:                     ],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:301:+                    "artifact_manifest": manifest,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:302:                 }
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:303: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:304:             code, apply_output = run_cmd(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:305:                 "patch -p1 --batch --forward", cwd=sandbox_str, input_text=patch
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:306:             )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:307:+            archive("verify-patch.log", apply_output, source="patch apply")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:308:             if code != 0:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:309:                 return {
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:310:                     "verify_ok": False,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:311:@@ -281,28 +352,56 @@ def verify(state: BugFixState) -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:312:                         f"verify: pre-patch red (exit={pre_code})",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:313:                         f"verify: patch apply failed (exit={code})",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:314:                     ],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:315:+                    "artifact_manifest": manifest,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:316:                 }
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:317: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:318:             log = [f"verify: pre-patch red (exit={pre_code})", "verify: patch applied"]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:319:             if build_cmd:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:320:                 code, output = run_cmd(build_cmd, cwd=sandbox_str)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:321:+                archive("verify-build.log", output, source="build")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:322:                 if code != 0:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:323:                     return {
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:324:                         "verify_ok": False,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:325:-                        "verify_output": output,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:326:+                        "verify_output": tail(output),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:327:                         "attempts": attempts + 1,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:328:                         "log": log + [f"verify: post-patch build failed (exit={code})"],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:329:+                        "artifact_manifest": manifest,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:330:                     }
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:331:-            code, output = run_cmd(test_cmd, cwd=sandbox_str)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:332:-            ok = code == 0
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:333:-            log.append(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:334:-                "verify: post-patch green" if ok else f"verify: post-patch still failing (exit={code})"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:335:-            )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:336:+            failures = 0
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:337:+            for iteration in range(1, repeat + 1):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:338:+                code, output = test_adapter(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:339:+                    test_cmd, cwd=sandbox_str, timeout=timeout, max_output=None
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:340:+                )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:341:+                archive(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:342:+                    f"verify-post-patch-{iteration}.log",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:343:+                    output,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:344:+                    source=f"post-patch test (iteration {iteration})",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:345:+                )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:346:+                archive_globs(sandbox_str)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:347:+                if code != 0:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:348:+                    failures = iteration
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:349:+                    break
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:350:+            ok = failures == 0
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:351:+            if repeat > 1:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:352:+                note = (
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:353:+                    f"verify: post-patch green ({repeat} runs)"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:354:+                    if ok
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:355:+                    else f"verify: post-patch still failing "
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:356:+                    f"(exit={code}, iteration {failures}/{repeat})"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:357:+                )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:358:+                log.append(note)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:359:+            else:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:360:+                log.append(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:361:+                    "verify: post-patch green"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:362:+                    if ok
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:363:+                    else f"verify: post-patch still failing (exit={code})"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:364:+                )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:365:             return {
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:366:                 "verify_ok": ok,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:367:-                "verify_output": output,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:368:+                "verify_output": tail(output),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:369:                 "attempts": attempts + (0 if ok else 1),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:370:                 "log": log,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:371:+                "artifact_manifest": manifest,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:372:             }
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:373:     except (OSError, ValueError) as exc:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:374:         return {
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:375:@@ -310,6 +409,7 @@ def verify(state: BugFixState) -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:376:             "verify_output": f"verify failed: {exc}",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:377:             "attempts": attempts + 1,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:378:             "log": [f"verify: unsafe or unreadable patch/repo: {exc}"],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:379:+            "artifact_manifest": manifest,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:380:         }
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:381: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:382: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:383:diff --git a/src/bugfix_loop/runner.py b/src/bugfix_loop/runner.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:384:index d651d96..cfc0a8e 100644
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:385:--- a/src/bugfix_loop/runner.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:386:+++ b/src/bugfix_loop/runner.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:387:@@ -38,6 +38,14 @@ from .tools import (
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:388: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:389: THREADS_DIRNAME = ".bugfix-loop"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:390: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:391:+#: Version of the on-disk ``state.json`` schema.  Threads written before the
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:392:+#: field existed are treated as version 1.  Bump this whenever a persisted
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:393:+#: field changes shape and register a migration step below.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:394:+STATE_SCHEMA_VERSION = 1
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:395:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:396:+#: Migration steps keyed by the version they upgrade *from* (v -> v + 1).
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:397:+_STATE_MIGRATIONS: dict[int, object] = {}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:398:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:399: #: thread ids become directory names: path-safe characters only, no ``..``.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:400: THREAD_ID_RE = re.compile(r"[A-Za-z0-9._-]+")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:401: THREAD_ID_MAX_LEN = 60
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:402:@@ -67,7 +75,10 @@ _RESULT_FIELDS = (
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:403: )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:404: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:405: #: Task fields that must be strings when present.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:406:-_STR_TASK_FIELDS = ("bug", "repo", "test_cmd", "build_cmd")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:407:+_STR_TASK_FIELDS = ("bug", "repo", "test_cmd", "build_cmd", "adapter")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:408:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:409:+#: Optional project-level config (task fields always win over it).
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:410:+PROJECT_CONFIG_FILENAME = ".bugfix-loop.toml"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:411: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:412: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:413: # --------------------------------------------------------------------------- #
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:414:@@ -355,6 +366,71 @@ def _check_task_types(data: dict) -> None:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:415:         raise ValueError(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:416:             f"task field 'allow_write' must be a bool, got {data.get('allow_write')!r}"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:417:         )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:418:+    for key in ("test_timeout", "repeat"):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:419:+        if key in data:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:420:+            value = data[key]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:421:+            if isinstance(value, bool) or not isinstance(value, int) or value < 1:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:422:+                raise ValueError(f"task field {key!r} must be an int >= 1, got {value!r}")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:423:+    for key in ("ignore", "artifact_globs"):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:424:+        value = data.get(key)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:425:+        if value is not None and (
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:426:+            not isinstance(value, list)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:427:+            or not all(isinstance(item, str) for item in value)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:428:+        ):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:429:+            raise ValueError(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:430:+                f"task field {key!r} must be a list of strings, got {value!r}"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:431:+            )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:432:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:433:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:434:+def load_project_config(repo: str | Path) -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:435:+    """Read ``<repo>/.bugfix-loop.toml`` into task-field-shaped defaults.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:436:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:437:+    Recognised keys (all optional)::
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:438:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:439:+        [test]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:440:+        timeout = 600        # -> test_timeout
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:441:+        repeat = 3           # -> repeat
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:442:+        adapter = "shell"    # -> adapter
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:443:+        ignore = ["Library", "Temp"]  # -> ignore
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:444:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:445:+    Task fields always win over these defaults.  On Python 3.10 (no
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:446:+    ``tomllib``) the config is skipped with a stderr warning instead of
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:447:+    failing the run.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:448:+    """
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:449:+    path = Path(repo).expanduser() / PROJECT_CONFIG_FILENAME
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:450:+    if not path.is_file():
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:451:+        return {}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:452:+    try:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:453:+        import tomllib
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:454:+    except ModuleNotFoundError:  # Python 3.10: no stdlib TOML parser
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:455:+        print(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:456:+            f"bugfix-loop: warning: {PROJECT_CONFIG_FILENAME} ignored "
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:457:+            "(TOML config needs Python 3.11+)",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:458:+            file=sys.stderr,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:459:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:460:+        return {}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:461:+    try:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:462:+        data = tomllib.loads(path.read_text(encoding="utf-8"))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:463:+    except (OSError, ValueError) as exc:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:464:+        raise ValueError(f"cannot read {path}: {exc}") from exc
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:465:+    test = data.get("test") or {}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:466:+    if not isinstance(test, dict):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:467:+        raise ValueError(f"{path}: [test] must be a table")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:468:+    config: dict = {}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:469:+    for key, field in (("timeout", "test_timeout"), ("repeat", "repeat"), ("adapter", "adapter")):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:470:+        if key in test:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:471:+            config[field] = test[key]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:472:+    if "ignore" in test:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:473:+        config["ignore"] = test["ignore"]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:474:+    return config
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:475:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:476:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:477:+def _apply_project_config(task: dict, config: dict) -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:478:+    """Fill task fields from project config (explicit task fields win)."""
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:479:+    merged = dict(task)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:480:+    for key, value in config.items():
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:481:+        merged.setdefault(key, value)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:482:+    return merged
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:483: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:484: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:485: def load_task(path: str | Path) -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:486:@@ -418,6 +494,7 @@ def save_state(home: str | Path, thread_id: str, state: dict) -> Path:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:487:         if not _json_safe(value):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:488:             raise ValueError(f"state field {key!r} is not JSON-serialisable")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:489:         clean[key] = value
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:490:+    clean["schema_version"] = STATE_SCHEMA_VERSION
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:491:     path = state_path(home, thread_id)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:492:     path.parent.mkdir(parents=True, exist_ok=True)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:493:     tmp = path.with_name(path.name + ".tmp")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:494:@@ -440,7 +517,42 @@ def load_state(home: str | Path, thread_id: str) -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:495:     path = state_path(home, thread_id)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:496:     if not path.is_file():
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:497:         raise _thread_not_found(home, thread_id)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:498:-    return json.loads(path.read_text(encoding="utf-8"))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:499:+    state = json.loads(path.read_text(encoding="utf-8"))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:500:+    if not isinstance(state, dict):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:501:+        raise ValueError(f"thread {thread_id!r} state is not a JSON object: {path}")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:502:+    return migrate_state(state, thread_id)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:503:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:504:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:505:+def migrate_state(state: dict, thread_id: str = "?") -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:506:+    """Upgrade ``state`` to :data:`STATE_SCHEMA_VERSION`, or refuse loudly.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:507:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:508:+    A missing version means a legacy thread (version 1).  Newer versions are
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:509:+    rejected instead of being silently misread, and every downgrade step must
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:510:+    exist in ``_STATE_MIGRATIONS``.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:511:+    """
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:512:+    version = state.get("schema_version", 1)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:513:+    if isinstance(version, bool) or not isinstance(version, int) or version < 1:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:514:+        raise ValueError(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:515:+            f"thread {thread_id!r} has an invalid schema_version: {version!r}"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:516:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:517:+    if version > STATE_SCHEMA_VERSION:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:518:+        raise ValueError(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:519:+            f"thread {thread_id!r} was written by a newer bugfix-loop "
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:520:+            f"(schema_version={version}, this build supports up to "
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:521:+            f"{STATE_SCHEMA_VERSION}); upgrade the CLI to open it"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:522:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:523:+    migrated = dict(state)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:524:+    while version < STATE_SCHEMA_VERSION:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:525:+        step = _STATE_MIGRATIONS.get(version)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:526:+        if step is None:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:527:+            raise ValueError(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:528:+                f"thread {thread_id!r} has schema_version={version} but no "
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:529:+                f"migration step to {version + 1} is registered"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:530:+            )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:531:+        migrated = step(migrated)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:532:+        version += 1
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:533:+    migrated["schema_version"] = STATE_SCHEMA_VERSION
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:534:+    return migrated
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:535: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:536: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:537: # --------------------------------------------------------------------------- #
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:538:@@ -482,6 +594,8 @@ def run_task(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:539: ) -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:540:     """Run one task to a terminal state (or the human gate) and persist it."""
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:541:     task = load_task(task_path)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:542:+    task = _apply_project_config(task, load_project_config(task.get("repo") or "."))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:543:+    _check_task_types(task)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:544:     if max_attempts is not None:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:545:         if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:546:             raise ValueError(f"max_attempts must be an int >= 1, got {max_attempts!r}")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:547:@@ -589,6 +703,7 @@ def inspect(thread_id: str, home: str | Path = ".") -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:548:         "review_verdict": state.get("review_verdict"),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:549:         "report": state.get("report"),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:550:         "artifacts": state.get("artifacts"),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:551:+        "artifact_manifest": state.get("artifact_manifest") or [],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:552:         "log": log[-10:],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:553:     }
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:554: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:555:diff --git a/src/bugfix_loop/state.py b/src/bugfix_loop/state.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:556:index dedf487..752c670 100644
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:557:--- a/src/bugfix_loop/state.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:558:+++ b/src/bugfix_loop/state.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:559:@@ -21,6 +21,11 @@ class BugFixState(TypedDict, total=False):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:560:     build_cmd: str                 # optional build command
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:561:     max_attempts: int
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:562:     allow_write: bool              # write patch files into the repo
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:563:+    adapter: str                   # test adapter name (default: shell)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:564:+    test_timeout: int              # seconds per test command (default: tools.DEFAULT_TIMEOUT)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:565:+    repeat: int                    # post-patch test must pass this many times in a row
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:566:+    ignore: list[str]              # extra sandbox/grep ignores (globs, project config)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:567:+    artifact_globs: list[str]      # files matched in the sandbox are archived per run
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:568: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:569:     # --- runtime control ---
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:570:     phase: str                     # "fix" | "finalize" | "rework"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:571:@@ -59,4 +64,5 @@ class BugFixState(TypedDict, total=False):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:572:     status: str                    # running | awaiting_approval | done | failed
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:573:     report: str
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:574:     artifacts: Annotated[list[str], operator.add]   # append-only across nodes
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:575:+    artifact_manifest: Annotated[list[dict], operator.add]  # archived artifacts (path/kind/size/source)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:576:     log: Annotated[list[str], operator.add]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:577:diff --git a/src/bugfix_loop/tools.py b/src/bugfix_loop/tools.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:578:index 16daa10..3515c9a 100644
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:579:--- a/src/bugfix_loop/tools.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:580:+++ b/src/bugfix_loop/tools.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:581:@@ -7,6 +7,7 @@ throw-away repository sandbox used to verify patches in isolation.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:582: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:583: from __future__ import annotations
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:584: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:585:+import fnmatch
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:586: import re
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:587: import shutil
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:588: import subprocess
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:589:@@ -21,6 +22,12 @@ MAX_READ_BYTES = 64_000
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:590: MAX_GREP_BYTES = 1_000_000
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:591: SKIP_DIRS = {".git", ".venv", "node_modules", "__pycache__", "Library", "Temp", "obj", "bin"}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:592: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:593:+#: Project-level ignore file (one glob per line, ``#`` comments, ``dir/`` ok).
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:594:+BUGFIXIGNORE_FILENAME = ".bugfixignore"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:595:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:596:+#: Always excluded from the verification sandbox, regardless of the project.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:597:+_DEFAULT_SANDBOX_IGNORES = (".git", ".bugfix-loop", "__pycache__", "*.pyc")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:598:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:599: #: A Windows drive prefix ("C:", "c:") is never a safe relative path.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:600: _DRIVE_RE = re.compile(r"^[A-Za-z]:")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:601: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:602:@@ -36,11 +43,13 @@ def run_cmd(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:603:     cwd: str | None = None,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:604:     timeout: int = DEFAULT_TIMEOUT,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:605:     input_text: str | None = None,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:606:+    max_output: int | None = 20_000,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:607: ) -> tuple[int, str]:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:608:     """Run a shell command, returning (exit_code, combined_output).
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:609: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:610:     ``input_text`` is fed to the command on stdin (used to pipe a patch into
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:611:-    ``patch`` / ``git apply``).
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:612:+    ``patch`` / ``git apply``).  ``max_output`` keeps the tail of the output;
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:613:+    pass ``None`` for the full text (callers that archive it).
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:614:     """
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:615:     try:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:616:         proc = subprocess.run(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:617:@@ -55,7 +64,9 @@ def run_cmd(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:618:             errors="replace",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:619:         )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:620:         output = (proc.stdout or "") + (proc.stderr or "")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:621:-        return proc.returncode, output[-20_000:]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:622:+        if max_output is not None:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:623:+            output = output[-max_output:]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:624:+        return proc.returncode, output
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:625:     except subprocess.TimeoutExpired:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:626:         return 124, f"timeout after {timeout}s: {cmd}"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:627:     except OSError as exc:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:628:@@ -506,16 +517,20 @@ def check_rel_path(rel: str) -> str:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:629: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:630: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:631: @contextmanager
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:632:-def repo_sandbox(repo: str | Path):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:633:+def repo_sandbox(repo: str | Path, extra_ignores=()):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:634:     """Yield a throw-away copy of ``repo`` and always clean it up.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:635: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:636:     ``.git`` is not copied (the copy is not a git worktree: verification uses
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:637:-    ``patch``), nor is the bugfix-loop state or byte-code caches.  Symlinks are
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:638:-    preserved as links; callers must reject links that point outside the copy.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:639:+    ``patch``), nor is the bugfix-loop state or byte-code caches.  Names are
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:640:+    excluded when they match the project's ``.bugfixignore`` (globs, one per
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:641:+    line) or ``extra_ignores`` (task/config level).  Symlinks are preserved as
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:642:+    links; callers must reject links that point outside the copy.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:643:     """
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:644:     source = Path(repo).expanduser().resolve()
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:645:     if not source.is_dir():
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:646:         raise ValueError(f"repository is not a directory: {source}")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:647:+    patterns = [*_DEFAULT_SANDBOX_IGNORES, *load_bugfixignore(source), *extra_ignores]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:648:+    ignore = _ignore_matcher(patterns)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:649:     sandbox = Path(tempfile.mkdtemp(prefix="bugfix-sandbox-"))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:650:     try:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:651:         shutil.copytree(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:652:@@ -523,13 +538,71 @@ def repo_sandbox(repo: str | Path):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:653:             sandbox,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:654:             symlinks=True,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:655:             dirs_exist_ok=True,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:656:-            ignore=shutil.ignore_patterns(".git", ".bugfix-loop", "__pycache__", "*.pyc"),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:657:+            ignore=ignore,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:658:         )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:659:         yield sandbox
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:660:     finally:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:661:         shutil.rmtree(sandbox, ignore_errors=True)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:662: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:663: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:664:+def load_bugfixignore(root: str | Path) -> list[str]:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:665:+    """Patterns from ``<root>/.bugfixignore`` (blank lines and ``#`` skipped)."""
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:666:+    path = Path(root) / BUGFIXIGNORE_FILENAME
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:667:+    if not path.is_file():
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:668:+        return []
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:669:+    patterns: list[str] = []
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:670:+    for line in path.read_text(encoding="utf-8").splitlines():
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:671:+        line = line.strip()
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:672:+        if line and not line.startswith("#"):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:673:+            patterns.append(line)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:674:+    return patterns
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:675:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:676:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:677:+def _matches_ignore(name: str, patterns) -> bool:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:678:+    """Name-level glob match (``dir/`` is treated as ``dir``)."""
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:679:+    for pattern in patterns:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:680:+        pattern = pattern.rstrip("/")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:681:+        if pattern and fnmatch.fnmatch(name, pattern):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:682:+            return True
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:683:+    return False
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:684:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:685:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:686:+def _ignore_matcher(patterns):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:687:+    """``shutil.copytree`` ignore callback for name-level glob patterns."""
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:688:+    def _ignore(directory, names):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:689:+        return {name for name in names if _matches_ignore(name, patterns)}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:690:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:691:+    return _ignore
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:692:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:693:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:694:+def archive_artifact(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:695:+    artifacts_dir: str | Path,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:696:+    name: str,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:697:+    data,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:698:+    *,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:699:+    kind: str = "file",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:700:+    source: str = "",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:701:+) -> dict:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:702:+    """Write one artifact under ``<artifacts_dir>/artifacts/`` and describe it.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:703:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:704:+    ``data`` is ``bytes`` or ``str`` (UTF-8).  Colliding names get a numeric
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:705:+    suffix, so repeated archives never overwrite each other.  The returned
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:706:+    manifest entry is ``{"path", "kind", "size", "source"}``.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:707:+    """
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:708:+    base = Path(artifacts_dir) / "artifacts"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:709:+    base.mkdir(parents=True, exist_ok=True)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:710:+    safe = re.sub(r"[^A-Za-z0-9._-]+", "-", Path(name).name) or "artifact"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:711:+    target = base / safe
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:712:+    counter = 1
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:713:+    while target.exists():
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:714:+        counter += 1
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:715:+        target = base / f"{Path(safe).stem}-{counter}{Path(safe).suffix}"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:716:+    if isinstance(data, str):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:717:+        data = data.encode("utf-8")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:718:+    target.write_bytes(data)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:719:+    return {"path": str(target), "kind": kind, "size": len(data), "source": source}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:720:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:721:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:722: def read_text(path: str | Path, limit: int = MAX_READ_BYTES) -> str:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:723:     p = Path(path)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:724:     if not p.is_file():
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:725:@@ -540,7 +613,10 @@ def read_text(path: str | Path, limit: int = MAX_READ_BYTES) -> str:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:726: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:727: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:728: def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:729:-    """Case-insensitive regex search across text files under ``root``."""
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:730:+    """Case-insensitive regex search across text files under ``root``.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:731:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:732:+    ``SKIP_DIRS`` and the project's ``.bugfixignore`` globs are both honoured.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:733:+    """
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:734:     try:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:735:         rx = re.compile(pattern, re.IGNORECASE)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:736:     except re.error:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:737:@@ -548,6 +624,7 @@ def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:738:     hits: list[dict] = []
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:739:     base = Path(root)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:740:     base_resolved = base.resolve()
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:741:+    ignores = load_bugfixignore(base)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:742:     for path in base.rglob("*"):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:743:         if len(hits) >= limit:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:744:             break
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:745:@@ -555,7 +632,10 @@ def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:746:             continue
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:747:         # Only skip directories that are actually *below* root: SKIP_DIRS
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:748:         # must not match ancestors of the repo itself.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:749:-        if any(part in SKIP_DIRS for part in path.relative_to(base).parts):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:750:+        parts = path.relative_to(base).parts
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:751:+        if any(part in SKIP_DIRS for part in parts):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:752:+            continue
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:753:+        if ignores and any(_matches_ignore(part, ignores) for part in parts):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:754:             continue
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:755:         # Refuse symlinks that point outside the repository.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:756:         resolved = path.resolve()
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:757:diff --git a/tests/test_bugfix_loop.py b/tests/test_bugfix_loop.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:758:index faaf66e..dbadbc2 100644
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:759:--- a/tests/test_bugfix_loop.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:760:+++ b/tests/test_bugfix_loop.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:761:@@ -30,7 +30,9 @@ from unittest import mock
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:762: sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:763: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:764: from bugfix_loop import llm as llm_mod  # noqa: E402
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:765:+from bugfix_loop import adapters as adapters_mod  # noqa: E402
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:766: from bugfix_loop import runner as runner_mod  # noqa: E402
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:767:+from bugfix_loop import tools as tools_mod  # noqa: E402
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:768: from bugfix_loop.llm import (  # noqa: E402
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:769:     AnthropicLLM,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:770:     LLMPermanentError,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:771:@@ -350,6 +352,227 @@ class BugFixLoopTests(unittest.TestCase):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:772:         state_file = self.home / ".bugfix-loop" / "threads" / result["thread_id"] / "state.json"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:773:         self.assertTrue(state_file.is_file())
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:774: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:775:+    # -- iteration 05: state schema versioning -------------------------
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:776:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:777:+    def _write_raw_state(self, thread_id, state):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:778:+        path = runner_mod.state_path(self.home, thread_id)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:779:+        path.parent.mkdir(parents=True, exist_ok=True)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:780:+        path.write_text(json.dumps(state), encoding="utf-8")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:781:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:782:+    def test_legacy_state_without_version_is_migrated(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:783:+        self._write_raw_state("legacy", {"status": "done", "log": []})
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:784:+        state = load_state(self.home, "legacy")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:785:+        self.assertEqual(state["schema_version"], runner_mod.STATE_SCHEMA_VERSION)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:786:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:787:+    def test_newer_state_version_is_rejected(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:788:+        future = runner_mod.STATE_SCHEMA_VERSION + 1
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:789:+        self._write_raw_state("future", {"schema_version": future})
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:790:+        with self.assertRaises(ValueError) as raised:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:791:+            load_state(self.home, "future")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:792:+        self.assertIn(str(future), str(raised.exception))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:793:+        self.assertIn(str(runner_mod.STATE_SCHEMA_VERSION), str(raised.exception))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:794:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:795:+    def test_invalid_state_version_is_rejected(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:796:+        for bad in (0, -1, "2", True):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:797:+            with self.subTest(bad=bad):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:798:+                self._write_raw_state("bad", {"schema_version": bad})
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:799:+                with self.assertRaises(ValueError):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:800:+                    load_state(self.home, "bad")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:801:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:802:+    def test_migration_steps_run_in_order(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:803:+        self._write_raw_state("mig", {"schema_version": 1, "trace": []})
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:804:+        calls = []
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:805:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:806:+        def step_one(state):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:807:+            calls.append(1)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:808:+            return {**state, "trace": [*state["trace"], "one"]}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:809:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:810:+        def step_two(state):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:811:+            calls.append(2)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:812:+            return {**state, "trace": [*state["trace"], "two"]}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:813:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:814:+        with mock.patch.object(runner_mod, "STATE_SCHEMA_VERSION", 3), \
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:815:+                mock.patch.dict(runner_mod._STATE_MIGRATIONS, {1: step_one, 2: step_two}):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:816:+            state = load_state(self.home, "mig")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:817:+        self.assertEqual(calls, [1, 2])
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:818:+        self.assertEqual(state["trace"], ["one", "two"])
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:819:+        self.assertEqual(state["schema_version"], 3)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:820:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:821:+    def test_missing_migration_step_is_an_error(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:822:+        self._write_raw_state("gap", {"schema_version": 1})
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:823:+        with mock.patch.object(runner_mod, "STATE_SCHEMA_VERSION", 2):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:824:+            with self.assertRaises(ValueError) as raised:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:825:+                load_state(self.home, "gap")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:826:+        self.assertIn("no migration step", str(raised.exception))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:827:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:828:+    def test_save_state_stamps_version(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:829:+        runner_mod.save_state(self.home, "stamped", {"status": "running"})
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:830:+        raw = json.loads(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:831:+            runner_mod.state_path(self.home, "stamped").read_text(encoding="utf-8")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:832:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:833:+        self.assertEqual(raw["schema_version"], runner_mod.STATE_SCHEMA_VERSION)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:834:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:835:+    # -- iteration 05: adapters, sandbox ignores, timeout, repeat -------
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:836:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:837:+    def test_bugfixignore_excludes_from_sandbox(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:838:+        (self.repo / "build").mkdir()
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:839:+        (self.repo / "build" / "junk.bin").write_text("x", encoding="utf-8")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:840:+        (self.repo / "keep.log").write_text("x", encoding="utf-8")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:841:+        (self.repo / ".bugfixignore").write_text(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:842:+            "# comment\nbuild/\n*.log\n", encoding="utf-8"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:843:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:844:+        with tools_mod.repo_sandbox(self.repo) as sandbox:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:845:+            self.assertFalse((sandbox / "build").exists())
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:846:+            self.assertFalse((sandbox / "keep.log").exists())
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:847:+            self.assertTrue((sandbox / "src" / "compute.py").exists())
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:848:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:849:+    def test_sandbox_without_bugfixignore_keeps_dirs(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:850:+        (self.repo / "build").mkdir()
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:851:+        (self.repo / "build" / "junk.bin").write_text("x", encoding="utf-8")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:852:+        with tools_mod.repo_sandbox(self.repo) as sandbox:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:853:+            self.assertTrue((sandbox / "build" / "junk.bin").exists())
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:854:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:855:+    def test_grep_repo_honours_bugfixignore(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:856:+        (self.repo / "generated").mkdir()
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:857:+        (self.repo / "generated" / "gen.py").write_text("NEEDLE = 1\n", encoding="utf-8")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:858:+        (self.repo / "src" / "compute.py").write_text("NEEDLE = 2\n", encoding="utf-8")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:859:+        before = {Path(hit["file"]).as_posix() for hit in tools_mod.grep_repo(self.repo, "NEEDLE")}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:860:+        self.assertIn("generated/gen.py", before)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:861:+        (self.repo / ".bugfixignore").write_text("generated\n", encoding="utf-8")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:862:+        after = {Path(hit["file"]).as_posix() for hit in tools_mod.grep_repo(self.repo, "NEEDLE")}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:863:+        self.assertEqual(after, {"src/compute.py"})
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:864:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:865:+    @requires_patch
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:866:+    def test_test_timeout_is_enforced(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:867:+        task = self.write_task(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:868:+            test_cmd=f'"{sys.executable}" -c "import time; time.sleep(5)"',
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:869:+            test_timeout=1,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:870:+            max_attempts=1,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:871:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:872:+        result = run_task(task, home=self.home, llm=self.llm)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:873:+        self.assertEqual(result["status"], "failed")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:874:+        state = self.thread_state(result["thread_id"])
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:875:+        self.assertIn("timeout after 1s", state.get("verify_output") or "")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:876:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:877:+    @requires_patch
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:878:+    def test_repeat_requires_consecutive_green(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:879:+        (self.repo / "flaky.py").write_text(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:880:+            "import pathlib, sys\n"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:881:+            "p = pathlib.Path('count.txt')\n"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:882:+            "n = int(p.read_text()) if p.exists() else 0\n"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:883:+            "p.write_text(str(n + 1))\n"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:884:+            "sys.exit(1 if (n + 1) % 2 == 1 else 0)\n",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:885:+            encoding="utf-8",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:886:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:887:+        test_cmd = f'"{sys.executable}" flaky.py'
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:888:+        # odd run = red, even run = green: pre-patch(1) red, post-patch(2) green,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:889:+        # post-patch(3) red -> repeat=2 must fail on the second iteration.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:890:+        result = run_task(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:891:+            self.write_task(test_cmd=test_cmd, repeat=2, max_attempts=1),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:892:+            home=self.home,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:893:+            llm=self.llm,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:894:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:895:+        self.assertEqual(result["status"], "failed")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:896:+        state = self.thread_state(result["thread_id"])
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:897:+        self.assertTrue(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:898:+            any("iteration 2/2" in line for line in state.get("log") or []),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:899:+            state.get("log"),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:900:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:901:+        # Control: one run is enough when repeat is unset.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:902:+        control = run_task(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:903:+            self.write_task(test_cmd=test_cmd, max_attempts=1),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:904:+            home=self.home,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:905:+            llm=self.llm,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:906:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:907:+        self.assertEqual(control["status"], "awaiting_approval")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:908:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:909:+    def test_project_config_fills_defaults_and_task_wins(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:910:+        if sys.version_info < (3, 11):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:911:+            self.skipTest("TOML config needs Python 3.11+")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:912:+        (self.repo / ".bugfix-loop.toml").write_text(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:913:+            "[test]\nrepeat = 2\ntimeout = 600\nignore = [\"Library\"]\n",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:914:+            encoding="utf-8",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:915:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:916:+        config = runner_mod.load_project_config(self.repo)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:917:+        self.assertEqual(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:918:+            config,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:919:+            {"repeat": 2, "test_timeout": 600, "ignore": ["Library"]},
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:920:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:921:+        merged = runner_mod._apply_project_config({"repeat": 1}, config)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:922:+        self.assertEqual(merged["repeat"], 1)          # task field wins
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:923:+        self.assertEqual(merged["test_timeout"], 600)  # config fills the gap
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:924:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:925:+    def test_adapter_registry(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:926:+        calls = []
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:927:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:928:+        def fake(cmd, *, cwd, timeout, max_output=20_000):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:929:+            calls.append((cmd, cwd, timeout))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:930:+            return 0, "ok"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:931:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:932:+        adapters_mod.register_test_adapter("fake-test", fake)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:933:+        try:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:934:+            self.assertIs(adapters_mod.get_test_adapter("fake-test"), fake)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:935:+            self.assertIn("fake-test", adapters_mod.adapter_names())
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:936:+        finally:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:937:+            adapters_mod._ADAPTERS.pop("fake-test", None)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:938:+        with self.assertRaises(ValueError) as raised:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:939:+            adapters_mod.get_test_adapter("nope")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:940:+        self.assertIn("registered", str(raised.exception))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:941:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:942:+    @requires_patch
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:943:+    def test_unknown_adapter_fails_verify(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:944:+        result = run_task(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:945:+            self.write_task(adapter="nope", max_attempts=1),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:946:+            home=self.home,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:947:+            llm=self.llm,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:948:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:949:+        self.assertEqual(result["status"], "failed")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:950:+        state = self.thread_state(result["thread_id"])
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:951:+        self.assertTrue(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:952:+            any("unknown test adapter" in line for line in state.get("log") or []),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:953:+            state.get("log"),
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:954:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:955:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:956:+    @requires_patch
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:957:+    def test_artifacts_archived_and_manifest_in_inspect(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:958:+        (self.repo / "emit.py").write_text(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:959:+            "import pathlib, sys\n"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:960:+            "pathlib.Path('results.xml').write_text('<testsuite/>')\n"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:961:+            "print('x' * 30000)\n"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:962:+            "sys.exit(1)\n",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:963:+            encoding="utf-8",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:964:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:965:+        task = self.write_task(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:966:+            test_cmd=f'"{sys.executable}" emit.py',
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:967:+            artifact_globs=["results.xml"],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:968:+            max_attempts=1,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:969:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:970:+        result = run_task(task, home=self.home, llm=self.llm)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:971:+        self.assertEqual(result["status"], "failed")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:972:+        state = self.thread_state(result["thread_id"])
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:973:+        manifest = state.get("artifact_manifest") or []
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:974:+        kinds = {entry["kind"] for entry in manifest}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:975:+        self.assertIn("text", kinds)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:976:+        self.assertIn("report", kinds)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:977:+        big = [entry for entry in manifest if entry["size"] > 20_000]
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:978:+        self.assertTrue(big, manifest)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:979:+        self.assertTrue(Path(big[0]["path"]).is_file())
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:980:+        self.assertGreater(Path(big[0]["path"]).stat().st_size, 20_000)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:981:+        self.assertLessEqual(len(state.get("verify_output") or ""), 20_000)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:982:+        summary = inspect_thread(result["thread_id"], home=self.home)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:983:+        self.assertEqual(
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:984:+            [entry["path"] for entry in summary["artifact_manifest"]],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:985:+            [entry["path"] for entry in manifest],
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:986:+        )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:987:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:988:+    def test_task_numeric_fields_are_validated(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:989:+        from bugfix_loop.runner import load_task
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:990:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:991:+        for field, bad in (("test_timeout", 0), ("repeat", -1), ("repeat", True)):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:992:+            with self.subTest(field=field, bad=bad):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:993:+                with self.assertRaises(ValueError):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:994:+                    load_task(self.write_task(**{field: bad}))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:995:+
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:996:     @requires_patch
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:997:     def test_approve_finalizes(self):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:998:         first = run_task(self.write_task(), home=self.home, llm=self.llm)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:999:@@ -574,6 +797,7 @@ class BugFixLoopTests(unittest.TestCase):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1000:                 "review_verdict",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1001:                 "report",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1002:                 "artifacts",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1003:+                "artifact_manifest",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1004:                 "log",
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1005:             },
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1006:         )
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1007:diff --git a/tests/test_engine_parity.py b/tests/test_engine_parity.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1008:index 0b42539..27a7e08 100644
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1009:--- a/tests/test_engine_parity.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1010:+++ b/tests/test_engine_parity.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1011:@@ -85,6 +85,8 @@ _KNOWN_DIVERGENCES = {("RuntimeError", "GraphRecursionError")}
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1012: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1013: #: Transient sandbox path embedded in verify output / escalate reports.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1014: _SANDBOX_PATH_RE = re.compile(r"bugfix-sandbox-[A-Za-z0-9_.-]+")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1015:+#: unittest prints wall-clock timings that differ between two engine runs.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1016:+_TIMING_RE = re.compile(r"\bin \d+(?:\.\d+)?s\b")
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1017: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1018: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1019: class _LoopState(TypedDict):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1020:@@ -186,11 +188,12 @@ class EngineParityTests(unittest.TestCase):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1021:         """Drop per-run fields and keep the CLI result contract.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1022: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1023:         ``verify_output`` (embedded in the escalate report) contains the
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1024:-        random ``bugfix-sandbox-*`` path of the throw-away verification copy;
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1025:-        it is scrubbed so the two engines can be compared field by field.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1026:+        random ``bugfix-sandbox-*`` path of the throw-away verification copy
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1027:+        and subprocess timings; both are scrubbed so the two engines can be
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1028:+        compared field by field.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1029:         """
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1030:         data = {
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1031:-            key: _SANDBOX_PATH_RE.sub("bugfix-sandbox-<tmp>", value)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1032:+            key: _TIMING_RE.sub("in <t>s", _SANDBOX_PATH_RE.sub("bugfix-sandbox-<tmp>", value))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1033:             if isinstance(value, str)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1034:             else value
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1035:             for key, value in state.items()
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1036:diff --git a/tests/test_patch_apply.py b/tests/test_patch_apply.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1037:index c7443ed..c39cfab 100644
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1038:--- a/tests/test_patch_apply.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1039:+++ b/tests/test_patch_apply.py
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1040:@@ -27,6 +27,7 @@ from unittest import mock
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1041: sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1042: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1043: from bugfix_loop import cli, nodes, runner as runner_mod, tools  # noqa: E402
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1044:+from bugfix_loop import adapters as adapters_mod  # noqa: E402
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1045: from bugfix_loop.tools import (  # noqa: E402
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1046:     check_rel_path,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1047:     parse_patch,
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1048:@@ -386,15 +387,17 @@ class VerifySandboxTests(unittest.TestCase):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1049:         empty_bin = self.root / "empty-bin"
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1050:         empty_bin.mkdir()
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1051:         calls = []
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1052:-        real_run = nodes.run_cmd
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1053:+        real_run = tools.run_cmd
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1054: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1055:-        def recording(cmd, *args, **kwargs):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1056:+        def recording(cmd, *, cwd, timeout, max_output=20_000):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1057:             calls.append(cmd)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1058:-            return real_run(cmd, *args, **kwargs)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1059:+            return real_run(cmd, cwd=cwd, timeout=timeout, max_output=max_output)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1060: 
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1061:         # PATH masking (not a mock): `patch` really is unresolvable here.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1062:+        # The shell adapter is swapped in the registry: that is the seam
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1063:+        # verify() resolves its test command through.
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1064:         with mock.patch.dict(os.environ, {"PATH": str(empty_bin)}), \
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1065:-                mock.patch.object(nodes, "run_cmd", side_effect=recording):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1066:+                mock.patch.dict(adapters_mod._ADAPTERS, {"shell": recording}):
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1067:             result = self.verify_state()
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1068:         self.assertFalse(result["verify_ok"])
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1069:         self.assertEqual(result["attempts"], 1)
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1070:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1071:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1072:codex
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1073:閹存垹婀呴崚鐗堟拱濞嗏€充紣娴ｆ粌灏梽銈勫敩閻礁顦绘潻妯绘煀婢х偘绨?`docs/.threeforge/tasks/auto-test-debug/`閿涙稖绻栨稉宥呮躬娴ｇ姴鍨崙铏规畱閺傛澘顤冮弬鍥︽濞撳懎宕熼柌灞烩偓鍌涘灉娴兼俺顕伴崣鏍у従娴犺濮熼崗鍐╂殶閹诡喕浜掔涵顔款吇鐎光剝鐓℃潏鍦櫕閿涘苯鎮撻弮鍫曞櫢閻愮鎷烽弻銉ㄧТ閺冭埖绔婚悶鍡愨偓浣告嫹閻ｃ儴顫夐崚娆嶁偓涔tifact 鐠侯垰绶炴稉?dump 閺嶏繝鐛欐潻娆庣昂鏉堝湱鏅妴?exec
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:1074:"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-ChildItem -LiteralPath docs -Recurse -Force | Select-Object FullName,Length; Get-ChildItem -LiteralPath docs/.threeforge/tasks/auto-test-debug -Force | Select-Object Name,Length; rg -n "''^(#|##)|" docs/.threeforge/tasks/auto-test-debug -g '"'*.json' -g '*.md'" in E:\_Proj\LangGraphProj\bugfix-loop
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:1:浣犳槸瀵规姉瀹℃煡鑰咃紙涓夐敾鐨?Codex 鑵匡級銆傚彧璇诲鏌?E:\_Proj\LangGraphProj\bugfix-loop 褰撳墠**鏈彁浜ょ殑宸ヤ綔鍖?*锛?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:2:`git status --short` 鍒楀嚭鐨勪慨鏀规枃浠?+ 鏈窡韪殑鏂版枃浠讹紙adapters.py / dap.py / probe.py / uloop.py / tests/test_probe.py / tests/test_uloop.py / tests/fake_dap_adapter.py / tests/fake_uloop.py锛夈€?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:3:鍩虹嚎锛氭渶杩戜竴娆℃彁浜わ紙ec6a5a1锛夈€?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:4:
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:5:## 鑳屾櫙涓庣害鏉?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:6:
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:7:- 椤圭洰锛歜ugfix-loop锛孡angGraph 浼樺厛銆乵inigraph 闆朵緷璧栧厹搴曪紙runtime.py 鑷姩閫夋嫨锛夈€?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:8:- 鏈疆瀵瑰簲 GitHub issue #7 #8 #9 #14锛屼互鍙?#15/#16 鐨勪竴閮ㄥ垎銆?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:9:- 纭害鏉燂紙README 濂戠害锛夛細CLI 瀛愬懡浠や笌 JSON 瀛楁涓嶅洖褰掞紱閫€鍑虹爜濂戠害涓嶅彉锛涚绾块浂渚濊禆鍙窇锛涘弻寮曟搸琛屼负涓€鑷达紱涓嶅緱涓鸿繃闂ㄥ垹鏀规祴璇曞垽鎹€?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:10:- 楠屾敹鍩虹嚎鍛戒护锛圵indows锛宲atch 闇€鍦?PATH锛夛細
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:11:  `PYTHONPATH=src python -m unittest discover -s tests -q` 鈫?鏈熸湜 OK锛堜粎 2 涓?Windows 閿佹祴璇?skip锛夈€?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:12:
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:13:## 瀹℃煡閲嶇偣
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:14:
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:15:1. 閫昏緫/杈圭晫/骞跺彂锛?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:16:   - runner.py 鐨?schema 杩佺Щ涓?load_state 澶辫触璺緞锛泂ave_state 鐩栫珷鏄惁鏈夊壇浣滅敤銆?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:17:   - adapters.py 娉ㄥ唽琛?+ nodes.verify 鐨?adapter 瑙ｆ瀽锛堟湭鐭?adapter銆佽秴鏃躲€乺epeat 璇箟锛夈€?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:18:   - tools.py 鐨?.bugfixignore 鍖归厤锛坈opytree ignore 鍥炶皟銆乬rep_repo 璺宠繃閫昏緫锛夈€乤rchive_artifact 鍛藉悕鍐茬獊銆乺un_cmd max_output 榛樿鍊笺€?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:19:   - probe.py 鐨?dump 鏍￠獙涓?collect_dump 涓婇檺锛沝ap.py 鐨勫抚瑙ｆ瀽锛堢煭璇汇€丒OF銆佽秴鏃躲€佺嚎绋嬬粓姝級锛泆loop.py 鐨?JSON 瀹归敊涓?ANSI 娓呮礂銆?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:20:2. 娴嬭瘯璐ㄩ噺锛氭槸鍚︽湁鎺╃洊缂洪櫡鐨勬柇瑷€銆佹槸鍚︽妸涓嶇‘瀹氶噺锛堟椂闂?绔彛/璺緞锛夊啓杩涘姣斻€佽烦杩囪矾寰勬槸鍚﹁鏂版祴璇曞舰鍚岃櫄璁俱€?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:21:3. 涓庢棦鏈夊绾︾殑鍋忕锛歴tate.json 瀛楁婕旇繘銆乢RESULT_FIELDS 涓嶅彉銆乮nspect 鏂板瀛楁鏄惁鏈?README 鍚屾銆?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:22:4. 瀹夊叏锛歛rtifact 鏂囦欢鍚嶈矾寰勯€冮€搞€乨ump 閲岀殑鍊奸暱搴︿笂闄愩€佸瓙杩涚▼娓呯悊锛圖AP/uloop锛夈€?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:23:
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:24:## 杈撳嚭鏍煎紡锛堝繀椤伙級
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:25:
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:26:鍏堢粰缁撹琛岋細`VERDICT: go | adjust | no-go`
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:27:鐒跺悗鍒嗕笁鑺傦細
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:28:- MUST_FIX锛氭瘡鏉″惈 file:line銆侀棶棰樸€佹湡鏈涜涓恒€侀獙璇佹柟娉曘€佸彲鍚﹁瘉浼殑鍒ゆ嵁
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:29:- OPTIONAL锛氬悓涓婁絾闈為樆濉?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:30:- NOTES锛氳瀵?璧炴壃/鍚庣画寤鸿
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:31:涓嶈淇敼浠讳綍涓氬姟浠ｇ爜锛涗笉瑕?git 鎿嶄綔銆?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:1:# 杩唬鍦板浘锛氳嚜鍔ㄥ寲娴嬭瘯涓庤皟璇曡兘鍔涳紙iter-05 璧凤級
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:2:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:3:> 鏉ユ簮锛?026-12-18 涓庡皬璐ゅ摜鐨勯渶姹傝璁猴紙鑷姩鍖栨祴璇曟柟鍚?+ 娓告垙椤圭洰鑷姩鍖栬皟璇曪級銆?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:4:> 鐪熸簮锛氫粨鍐?`README.md`锛涙湰鎵逛笉鎺ㄧ炕鏃㈡湁濂戠害锛圕LI 瀛愬懡浠ゃ€丣SON 瀛楁銆侀€€鍑虹爜銆佺绾块浂渚濊禆銆佸弻寮曟搸涓€鑷达級銆?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:5:> 鍓嶅簭锛歩ter-split 鐨?#1-#6 宸插叏閮?CLOSED锛坋xec/iter-01..04锛夈€?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:6:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:7:## 1. Issue 娓呭崟锛?1 绁級
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:8:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:9:| 缂栧彿 | 鏍囬 | 瑙勬ā | 鏍囩 | 渚濊禆 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:10:|------|------|------|------|------|
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:11:| #7 | 鎶€鏈€猴細state schema 鐗堟湰鍖栦笌杩佺Щ | S | tech-debt | 鏃?|
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:12:| #8 | 澧炲己锛氬彲鎻掓嫈娴嬭瘯 adapter 妗嗘灦涓庨」鐩厤缃紙娌欑鎺掗櫎 / 瓒呮椂 / 閲嶅杩愯锛?| XL | enhancement, testing | #7 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:13:| #9 | 澧炲己锛氭祴璇曚骇鐗╁綊妗ｄ笌 inspect 灞曠ず | L | enhancement | #7 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:14:| #10 | 娴嬭瘯锛歐eb/娴忚鍣ㄦ祴璇?adapter锛圥laywright锛屽惈 Cocos web 棰勮锛?| L | testing | #8, #9 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:15:| #11 | 娴嬭瘯锛欸odot headless 娴嬭瘯 adapter锛圙UT / gdUnit4锛?| M | testing | #8, #9 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:16:| #12 | 娴嬭瘯锛歎nity 缂栬緫鍣ㄦ祴璇?adapter锛坆atchmode 鍩虹嚎 + uloop 缂栬緫鍣ㄥ唴锛?| XL | testing | #8, #9 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:17:| #13 | 娴嬭瘯锛氱Щ鍔ㄨ澶囨祴璇?adapter锛坅db + hdc锛?| XL | testing | #8, #9 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:18:| #14 | 澧炲己锛歞ebug probe 妗嗘灦涓?locate 闆嗘垚锛堝惈 VS Code 鍚姩閰嶇疆鐢熸垚锛?| L | enhancement | #7 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:19:| #15 | 澧炲己锛氳皟璇?adapter 绗竴鎵癸紙DAP锛歅ython debugpy / Node锛汣DP锛氭祻瑙堝櫒锛?| XL | enhancement | #14 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:20:| #16 | 澧炲己锛歎nity uloop 璋冭瘯 adapter锛坧ause-point / watch / dynamic code锛?| L | enhancement | #14, #12 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:21:| #17 | 鏂囨。锛歛dapter 寮€鍙戜笌寮曟搸鎺ュ叆鎸囧崡锛堝惈 JetBrains ACP 杈圭晫锛?| M | documentation | #10-#16 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:22:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:23:## 2. 銆岄澶栨敮鎸併€嶅垎鏋愶紙涓轰粈涔堣繖 4 绁ㄥ繀椤诲厛鏈夛級
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:24:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:25:闇€姹傝璁洪噷鏄惧紡鎻愬嚭鐨勬槸 7 涓姛鑳芥柟鍚戯紝浣嗚璁╁畠浠湡姝ｅ彲钀藉湴锛岃繕缂?4 椤规敮鎾戯細
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:26:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:27:| 鏀拺绁?| 涓嶅仛鐨勫悗鏋?|
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:28:|--------|-----------|
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:29:| #7 schema 鐗堟湰鍖?| 鏂板瓧娈碉紙adapter/artifacts/debug锛変竴钀藉湴锛屾棫绾跨▼ state.json 灏变笉鍙鎴栬璇?|
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:30:| #8 adapter 妗嗘灦涓庨厤缃?| 寮曟搸椤圭洰娌欑鏁存嫹 `Library/`銆?00s 鍥哄畾瓒呮椂銆佹姈鍔ㄦ祴璇曟病鏈夐噸澶嶇瓥鐣ワ紝浠讳綍涓€涓兘浼氳寮曟搸鎺ュ叆绗竴姝ュけ璐?|
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:31:| #9 浜х墿褰掓。 | 璁惧/寮曟搸鏃ュ織銆乺esults.xml銆乼race銆佹埅鍥捐 20k 鎴柇涓㈠純锛屼汉宸ラ棬绂佸鎵规棤璇佹嵁鍙湅 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:32:| #17 鏂囨。 | adapter 鍙兘浣滆€呰嚜宸变細鐢紱IDE 鍗忚锛圖AP vs ACP锛夎竟鐣屼笉鍐欐竻浼氳璇綋鎴愬彲鑷姩鍖栭」 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:33:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:34:## 3. 渚濊禆鍥撅紙鏃犵幆锛?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:35:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:36:```text
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:37:#7 schema
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:38: 鈹溾攢鈹€鈻?#8 adapter 妗嗘灦 鈹€鈹€鈻?#10 Web/Playwright
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:39: 鈹?                   鈹溾攢鈹€鈻?#11 Godot
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:40: 鈹?                   鈹溾攢鈹€鈻?#12 Unity 娴嬭瘯 鈹€鈹€鈻?#16 Unity uloop 璋冭瘯
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:41: 鈹?                   鈹斺攢鈹€鈻?#13 adb/hdc
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:42: 鈹溾攢鈹€鈻?#9 浜х墿褰掓。 鈹€鈹€锛?10~#13 鍏辩敤锛?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:43: 鈹斺攢鈹€鈻?#14 debug probe 妗嗘灦 鈹€鈹€鈻?#15 DAP/CDP 璋冭瘯 adapter
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:44:                                  鈹斺攢鈹€锛堜笌 #16 鍚屽睘璋冭瘯杞級
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:45:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:46:#17 鏂囨。 渚濊禆 #10-#16 钀藉湴鍐呭
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:47:```
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:48:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:49:鎷撴墤搴忥細`#7, #8, #9, #14, #10, #11, #12, #13, #15, #16, #17`锛堜换涓€鍚堟硶锛夈€?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:50:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:51:## 4. 杩唬閲嶆帓锛坕ter-05 ~ iter-08锛?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:52:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:53:| 杩唬 | 涓婚 | 绁?| 鍑鸿疆鍒ゆ嵁 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:54:|------|------|----|----------|
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:55:| iter-05 | 鍩虹璁炬柦 | #7 鈫?#8 鈭?#9 | schema 杩佺Щ娴嬭瘯缁匡紱`.bugfixignore`/瓒呮椂/repeat 鐢熸晥锛涗骇鐗╁綊妗ｅ彲鍦?inspect 鐪嬪埌 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:56:| iter-06 | 娴嬭瘯 adapter 绗竴鎵癸紙杞伙級 | #10 鈭?#11 | 涓や釜寮曟搸绀轰緥鍚勮嚜绾?鈫?缁匡紱鏃犱緷璧栫幆澧?skip 涓斿熀绾跨豢 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:57:| iter-07 | 璋冭瘯鎺㈤拡 | #14 鈫?#15 | locate 鑳藉紩鐢?dump锛涗笁涓?adapter 瀵煎嚭缁熶竴鏍煎紡 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:58:| iter-08 | 閲嶇洰鏍?+ 鏀跺彛 | #12 鈭?#13 鈭?#16锛岀劧鍚?#17 | Unity/璁惧閫傞厤瀹屾垚锛涙枃妗ｅ懡浠ゅ疄娴嬮€氳繃 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:59:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:60:鎺掑簭鐞嗙敱锛?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:61:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:62:- 鍏堝熀纭€鍚?adapter锛氭病鏈?#7/#8/#9锛屽悗闈㈡瘡绁ㄩ兘瑕佽繑宸ャ€?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:63:- 杞荤洰鏍囧厛楠岃瘉娴佺▼锛圥laywright/Godot 纭畾鎬ф渶濂斤級锛岄噸鐩爣锛圲nity 瀹炰緥閿併€佺湡鏈轰覆琛屽寲锛夋斁鏈€鍚庛€?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:64:- 璋冭瘯杞ㄧ嫭绔嬩簬娴嬭瘯杞紝鍙湪 iter-06 涔嬪悗浠绘剰鏃堕棿鎻掑叆锛?16 蹇呴』绛?#12 鐨?uloop 鍓嶇疆妫€鏌ャ€?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:65:- #17 鏀炬渶鍚庯紝淇濊瘉鏂囨。鍐欑殑鏄凡钀藉湴鐨勫懡浠ゃ€?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:66:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:67:## 5. 骞惰杞ㄩ亾
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:68:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:69:```text
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:70:Track A 娴嬭瘯鎺ュ叆:  #10 鈹€鈹€鈻?#12 鈹€鈹€鈻?#16锛堣皟璇曚晶姹囧悎锛?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:71:                   #11
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:72:                   #13
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:73:Track B 璋冭瘯鎺㈤拡:  #14 鈹€鈹€鈻?#15
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:74:Track C 鍩虹璁炬柦:  #7 鈹€鈹€鈻?#8 鈹€鈹€鈻?#9
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:75:Track D 鏂囨。:      #17锛堟湯杞級
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:76:```
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:77:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:78:## 6. 缁熶竴绾︽潫锛堟瘡绁ㄩ€傜敤锛?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:79:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:80:- 涓嶆帹缈?README 濂戠害锛涙柊澧?CLI 瀛楁/瀛愬懡浠ゅ繀椤诲悓姝?README 涓庢祴璇曘€?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:81:- 闇€瑕佸閮ㄦ潯浠讹紙璁惧銆佸紩鎿庛€佹祻瑙堝櫒銆佽皟璇曞櫒渚濊禆锛夌殑绁細涓嶅彲鐢ㄦ椂 skip锛岀绾垮熀绾垮繀椤讳繚鎸佺豢銆?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:82:- 楠屾敹鍒ゆ嵁涓€寰嬨€屽懡浠?+ 鏈熸湜杈撳嚭銆嶆垨鍏蜂綋鏂█锛涗笉寰椾负杩囬棬鍒犲垽鎹€?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:83:- 鐪熸満/缂栬緫鍣ㄧ被娴嬭瘯蹇呴』涓茶鍖栧苟娓呯悊鐜板満锛堝け璐ヨ矾寰勪篃娓呯悊锛夈€?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:84:- 浠诲姟鏂囦欢涓?`test_cmd` 鏉ヨ嚜鍙俊鏉ユ簮鐨勫墠鎻愪笉鍙橈紙README銆屽畨鍏ㄤ笌杈圭晫銆嶏級銆?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:85:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:86:## 7. 楠屾敹璁″垝绁紙#18 ~ #21锛?docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:87:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:88:| 缂栧彿 | 楠屾敹鑼冨洿 | 鍑哄彛 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:89:|------|----------|------|
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:90:| #18 | 鍩虹璁炬柦锛?7 #8 #9锛?| iter-05 鍑鸿疆 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:91:| #19 | 娴嬭瘯 adapter锛?10 #11 #12 #13锛?| #10/#11 鈫?iter-06锛?12/#13 鈫?iter-08 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:92:| #20 | 璋冭瘯鎺㈤拡锛?14 #15 #16锛?| #14/#15 鈫?iter-07锛?16 鈫?iter-08 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:93:| #21 | 绔埌绔笌浜や粯锛?17 + 鍏ㄧ郴缁燂級 | iter-08 鏀跺彛 |
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:94:
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:95:瑙勫垯锛氭瘡杞嚭杞墠锛屽搴旈獙鏀剁エ蹇呴』鍏ㄧ豢骞堕檮銆屽懡浠?+ 瀹為檯杈撳嚭銆嶈瘉鎹紱涓嶅厑璁镐互鍒犻櫎鍒ゆ嵁鐨勬柟寮忚繃闂ㄣ€?FullName                                                                                                        Length
--------                                                                                                        ------
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge                                                             
E:\_Proj\LangGraphProj\bugfix-loop\docs\threeforge-integration.md                                               1838
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks                                                       
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\auto-test-debug                                       
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split                                            
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\win-linux                                             
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\auto-test-debug\design                                
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\auto-test-debug\design\00-iteration-map.md            5447
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\auto-test-debug\design\codex-review-prompt.md         2224
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\auto-test-debug\design\REVIEW-CODEX.md                0
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\design                                     
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec                                       
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\requirements.md                            9157
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\rev1-task.md                               8088
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\rev2-task.md                               4129
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\status.json                                31
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\task.json                                  232
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\design\00-iteration-map.md                 5736
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\design\design-freeze.md                    4797
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\design\issue-01-thread-state-robustness.md 12515
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\design\issue-02-ci-and-engine-parity.md    9719
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\design\issue-03-patch-verify-and-apply.md  14996
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\design\REVIEW-CODEX-REV1.md                11569
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\design\REVIEW-CODEX-REV2.md                5859
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\design\REVIEW-CODEX.md                     12521
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-01                               
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-02                               
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-03                               
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-04                               
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-01\coding-result.md              10526
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-01\fix-notes.md                  9303
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-01\review-result-rev1.md         4400
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-01\review-result-rev2.md         2130
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-01\review-result.md              14924
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-01\task-brief.md                 2306
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-01\verdict-rev1.json             166
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-01\verdict-rev2.json             141
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-01\verdict.json                  170
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-02\coding-result.md              7973
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-02\fix-notes.md                  1044
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-02\review-result.md              11310
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-02\task-brief.md                 2516
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-02\verdict.json                  148
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-03\coding-result.md              12741
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-03\fix-notes.md                  15844
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-03\review-result-rev1.md         6693
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-03\review-result.md              15375
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-03\task-brief.md                 2155
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-03\verdict-rev1.json             178
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-03\verdict.json                  210
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-04\coding-result.md              9367
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\iter-split\exec\iter-04\fix-notes.md                  10187
E:\_Proj\LangGraphProj\bugfix-loop\docs\.threeforge\tasks\win-linux\requirements.md                             4059
                                                                                                                


exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$files = @('"'src/bugfix_loop/adapters.py','src/bugfix_loop/dap.py','src/bugfix_loop/probe.py','src/bugfix_loop/uloop.py','src/bugfix_loop/tools.py','src/bugfix_loop/runner.py','tests/test_probe.py','tests/test_uloop.py','tests/fake_dap_adapter.py','tests/fake_uloop.py'); foreach ("'$f in $files) { Write-Output "===== $f"; $i=0; Get-Content -Encoding UTF8 $f | ForEach-Object { $i++; '"'{0,4}: {1}' -f "'$i,$_ } }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 524ms:
===== src/bugfix_loop/adapters.py
   1: """Test adapter registry.
   2: 
   3: A *test adapter* is the execution strategy for ``test_cmd`` / ``build_cmd``:
   4: the built-in ``shell`` adapter keeps the historical behaviour
   5: (``subprocess`` with ``shell=True``), and engine/browser/device adapters
   6: (registered by later iterations) can add preparation, cleanup or device
   7: locking around the same interface.
   8: 
   9: Adapter signature::
  10: 
  11:     adapter(cmd: str, *, cwd: str, timeout: int,
  12:             max_output: int | None = 20_000) -> tuple[int, str]
  13: 
  14: returning ``(exit_code, combined_output)`` exactly like
  15: :func:`bugfix_loop.tools.run_cmd`.  ``max_output=None`` asks for the full
  16: output (the verify node archives it and keeps only the tail in state).
  17: """
  18: 
  19: from __future__ import annotations
  20: 
  21: from typing import Callable
  22: 
  23: from .tools import DEFAULT_TIMEOUT, run_cmd
  24: 
  25: TestAdapter = Callable[..., "tuple[int, str]"]
  26: 
  27: _ADAPTERS: dict[str, TestAdapter] = {}
  28: 
  29: 
  30: def register_test_adapter(name: str, adapter: TestAdapter) -> None:
  31:     """Register (or replace) an adapter under ``name``."""
  32:     if not isinstance(name, str) or not name.strip():
  33:         raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
  34:     if not callable(adapter):
  35:         raise ValueError(f"adapter {name!r} is not callable")
  36:     _ADAPTERS[name.strip()] = adapter
  37: 
  38: 
  39: def get_test_adapter(name: str) -> TestAdapter:
  40:     """Look up an adapter by name; unknown names raise ``ValueError``."""
  41:     try:
  42:         return _ADAPTERS[name]
  43:     except KeyError:
  44:         known = ", ".join(sorted(_ADAPTERS)) or "<none>"
  45:         raise ValueError(
  46:             f"unknown test adapter: {name!r} (registered: {known})"
  47:         ) from None
  48: 
  49: 
  50: def adapter_names() -> list[str]:
  51:     return sorted(_ADAPTERS)
  52: 
  53: 
  54: def run_shell_adapter(
  55:     cmd: str,
  56:     *,
  57:     cwd: str,
  58:     timeout: int = DEFAULT_TIMEOUT,
  59:     max_output: int | None = 20_000,
  60: ):
  61:     """The built-in adapter: plain shell execution (historical behaviour)."""
  62:     return run_cmd(cmd, cwd=cwd, timeout=timeout, max_output=max_output)
  63: 
  64: 
  65: register_test_adapter("shell", run_shell_adapter)
  66: 
  67: __all__ = [
  68:     "TestAdapter",
  69:     "adapter_names",
  70:     "get_test_adapter",
  71:     "register_test_adapter",
  72:     "run_shell_adapter",
  73: ]
===== src/bugfix_loop/dap.py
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
  36:     while True:
  37:         line = stream.readline()
  38:         if not line:
  39:             return None
  40:         if line in (b"\r\n", b"\n"):
  41:             break
  42:         try:
  43:             name, _, value = line.decode("ascii").partition(":")
  44:         except UnicodeDecodeError as exc:
  45:             raise DAPError(f"non-ASCII DAP header: {line!r}") from exc
  46:         headers[name.strip().lower()] = value.strip()
  47:     length = headers.get("content-length")
  48:     if length is None:
  49:         raise DAPError(f"DAP message without Content-Length header: {headers}")
  50:     try:
  51:         size = int(length)
  52:     except ValueError:
  53:         raise DAPError(f"invalid Content-Length: {length!r}") from None
  54:     if size < 0:
  55:         raise DAPError(f"invalid Content-Length: {length!r}")
  56:     body = stream.read(size)
  57:     while len(body) < size:
  58:         chunk = stream.read(size - len(body))
  59:         if not chunk:
  60:             raise DAPError("DAP stream ended in the middle of a message")
  61:         body += chunk
  62:     try:
  63:         message = json.loads(body.decode("utf-8"))
  64:     except (UnicodeDecodeError, json.JSONDecodeError) as exc:
  65:         raise DAPError(f"invalid DAP payload: {exc}") from exc
  66:     if not isinstance(message, dict):
  67:         raise DAPError(f"DAP payload is not a JSON object: {message!r}")
  68:     return message
  69: 
  70: 
  71: class DAPClient:
  72:     """Synchronous request/response client over a background reader thread.
  73: 
  74:     ``reader`` and ``writer`` are binary file objects (e.g.
  75:     ``process.stdout`` / ``process.stdin``).  Responses are matched by
  76:     ``request_seq``; events are queued and consumed by :meth:`wait_event`.
  77:     """
  78: 
  79:     def __init__(self, reader, writer, *, timeout: float = 10.0):
  80:         self._reader = reader
  81:         self._writer = writer
  82:         self.timeout = timeout
  83:         self._seq = 0
  84:         self._condition = threading.Condition()
  85:         self._responses: dict[int, dict] = {}
  86:         self._events: list[dict] = []
  87:         self._closed = False
  88:         self._error: BaseException | None = None
  89:         self._thread = threading.Thread(target=self._read_loop, daemon=True)
  90: 
  91:     # -- plumbing -------------------------------------------------------
  92: 
  93:     def start(self) -> None:
  94:         self._thread.start()
  95: 
  96:     def _read_loop(self) -> None:
  97:         try:
  98:             while True:
  99:                 message = read_message(self._reader)
 100:                 if message is None:
 101:                     break
 102:                 with self._condition:
 103:                     kind = message.get("type")
 104:                     if kind == "response":
 105:                         self._responses[message.get("request_seq")] = message
 106:                     elif kind == "event":
 107:                         self._events.append(message)
 108:                     self._condition.notify_all()
 109:         except BaseException as exc:  # noqa: BLE001 - surfaced to requesters
 110:             with self._condition:
 111:                 self._error = exc
 112:                 self._condition.notify_all()
 113:         finally:
 114:             with self._condition:
 115:                 self._closed = True
 116:                 self._condition.notify_all()
 117: 
 118:     def _deadline_error(self, what: str, timeout: float) -> DAPError:
 119:         if self._error is not None:
 120:             return DAPError(f"DAP reader failed: {self._error}")
 121:         if self._closed:
 122:             return DAPError(f"DAP connection closed while waiting for {what}")
 123:         return DAPError(f"timeout after {timeout:g}s waiting for {what}")
 124: 
 125:     def send_request(self, command: str, arguments: dict | None = None, *, timeout: float | None = None) -> dict:
 126:         """Send one request and return the full (successful) response."""
 127:         timeout = self.timeout if timeout is None else timeout
 128:         with self._condition:
 129:             self._seq += 1
 130:             seq = self._seq
 131:             message = {"seq": seq, "type": "request", "command": command}
 132:             if arguments:
 133:                 message["arguments"] = arguments
 134:             try:
 135:                 self._writer.write(encode_message(message))
 136:                 self._writer.flush()
 137:             except OSError as exc:
 138:                 raise DAPError(f"cannot write DAP request {command!r}: {exc}") from exc
 139:             deadline = time.monotonic() + timeout
 140:             while seq not in self._responses:
 141:                 remaining = deadline - time.monotonic()
 142:                 if remaining <= 0 or self._closed or self._error is not None:
 143:                     raise self._deadline_error(f"DAP response to {command!r}", timeout)
 144:                 self._condition.wait(remaining)
 145:             response = self._responses.pop(seq)
 146:         if not response.get("success", False):
 147:             raise DAPError(
 148:                 f"DAP request {command!r} failed: "
 149:                 f"{response.get('message') or response.get('body') or response}"
 150:             )
 151:         return response
 152: 
 153:     def wait_event(self, event_name: str, *, timeout: float | None = None) -> dict:
 154:         """Wait for (and consume) the next event named ``event_name``."""
 155:         timeout = self.timeout if timeout is None else timeout
 156:         deadline = time.monotonic() + timeout
 157:         with self._condition:
 158:             while True:
 159:                 for index, event in enumerate(self._events):
 160:                     if event.get("event") == event_name:
 161:                         return self._events.pop(index)
 162:                 remaining = deadline - time.monotonic()
 163:                 if remaining <= 0 or self._closed or self._error is not None:
 164:                     raise self._deadline_error(f"DAP event {event_name!r}", timeout)
 165:                 self._condition.wait(remaining)
 166: 
 167:     # -- protocol helpers ----------------------------------------------
 168: 
 169:     def initialize(self, *, adapter_id: str = "bugfix-loop", **capabilities) -> dict:
 170:         return self.send_request(
 171:             "initialize",
 172:             {
 173:                 "clientID": "bugfix-loop",
 174:                 "clientName": "bugfix-loop",
 175:                 "adapterID": adapter_id,
 176:                 "linesStartAt1": True,
 177:                 "columnsStartAt1": True,
 178:                 "pathFormat": "path",
 179:                 **capabilities,
 180:             },
 181:         )
 182: 
 183:     def launch(self, arguments: dict) -> dict:
 184:         return self.send_request("launch", arguments)
 185: 
 186:     def attach(self, arguments: dict) -> dict:
 187:         return self.send_request("attach", arguments)
 188: 
 189:     def set_breakpoints(self, source: str, breakpoints: list[dict]) -> dict:
 190:         return self.send_request(
 191:             "setBreakpoints",
 192:             {"source": {"path": source}, "breakpoints": breakpoints},
 193:         ).get("body", {})
 194: 
 195:     def set_exception_breakpoints(self, filters: list[str]) -> dict:
 196:         return self.send_request("setExceptionBreakpoints", {"filters": filters})
 197: 
 198:     def configuration_done(self) -> dict:
 199:         return self.send_request("configurationDone")
 200: 
 201:     def continue_(self, thread_id: int) -> dict:
 202:         return self.send_request("continue", {"threadId": thread_id}).get("body", {})
 203: 
 204:     def next_(self, thread_id: int) -> dict:
 205:         return self.send_request("next", {"threadId": thread_id})
 206: 
 207:     def step_in(self, thread_id: int) -> dict:
 208:         return self.send_request("stepIn", {"threadId": thread_id})
 209: 
 210:     def step_out(self, thread_id: int) -> dict:
 211:         return self.send_request("stepOut", {"threadId": thread_id})
 212: 
 213:     def stack_trace(self, thread_id: int) -> dict:
 214:         return self.send_request("stackTrace", {"threadId": thread_id}).get("body", {})
 215: 
 216:     def scopes(self, frame_id: int) -> dict:
 217:         return self.send_request("scopes", {"frameId": frame_id}).get("body", {})
 218: 
 219:     def variables(self, variables_reference: int) -> dict:
 220:         return self.send_request(
 221:             "variables", {"variablesReference": variables_reference}
 222:         ).get("body", {})
 223: 
 224:     def disconnect(self, *, terminate_debuggee: bool = True) -> dict:
 225:         try:
 226:             return self.send_request(
 227:                 "disconnect", {"terminateDebuggee": terminate_debuggee}
 228:             )
 229:         except (DAPError, OSError):
 230:             return {}
 231: 
 232: 
 233: __all__ = ["DAPClient", "DAPError", "encode_message", "read_message"]
===== src/bugfix_loop/probe.py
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
  35: MAX_VARIABLES_PER_SCOPE = 50
  36: MAX_VALUE_CHARS = 500
  37: 
  38: 
  39: class DebugAdapterError(RuntimeError):
  40:     """The adapter could not start, attach or answer a request."""
  41: 
  42: 
  43: class DebugAdapter:
  44:     """Minimal debugger interface implemented by every adapter.
  45: 
  46:     A real adapter maps these calls onto its protocol (DAP requests, CDP
  47:     commands, uloop CLI calls).  ``get_stack`` / ``get_scopes`` /
  48:     ``get_variables`` return plain JSON-able structures (see ``make_dump``).
  49:     """
  50: 
  51:     name = "null"
  52: 
  53:     def start(self, *, target: str) -> None:
  54:         raise DebugAdapterError("no debug adapter registered")
  55: 
  56:     def set_breakpoint(
  57:         self,
  58:         *,
  59:         file: str | None = None,
  60:         line: int | None = None,
  61:         exception: str | None = None,
  62:         condition: str | None = None,
  63:     ) -> None:
  64:         raise DebugAdapterError("no debug adapter registered")
  65: 
  66:     def continue_(self) -> dict:
  67:         raise DebugAdapterError("no debug adapter registered")
  68: 
  69:     def step(self, kind: str = "next") -> dict:
  70:         raise DebugAdapterError("no debug adapter registered")
  71: 
  72:     def get_stack(self) -> list[dict]:
  73:         raise DebugAdapterError("no debug adapter registered")
  74: 
  75:     def get_scopes(self, frame_id: int) -> list[dict]:
  76:         raise DebugAdapterError("no debug adapter registered")
  77: 
  78:     def get_variables(self, variables_reference: int) -> list[dict]:
  79:         raise DebugAdapterError("no debug adapter registered")
  80: 
  81:     def stop(self) -> None:
  82:         pass
  83: 
  84: 
  85: class NullDebugAdapter(DebugAdapter):
  86:     """Explicit placeholder: every request fails with a clear message."""
  87: 
  88:     name = "null"
  89: 
  90: 
  91: _ADAPTERS: dict[str, type[DebugAdapter]] = {"null": NullDebugAdapter}
  92: 
  93: 
  94: def register_debug_adapter(name: str, adapter_cls: type[DebugAdapter]) -> None:
  95:     """Register a debug adapter class under ``name``."""
  96:     if not isinstance(name, str) or not name.strip():
  97:         raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
  98:     if not (isinstance(adapter_cls, type) and issubclass(adapter_cls, DebugAdapter)):
  99:         raise ValueError(f"adapter {name!r} must be a DebugAdapter subclass")
 100:     _ADAPTERS[name.strip()] = adapter_cls
 101: 
 102: 
 103: def get_debug_adapter(name: str = "null") -> DebugAdapter:
 104:     """Instantiate a registered adapter; unknown names raise ``ValueError``."""
 105:     try:
 106:         adapter_cls = _ADAPTERS[name]
 107:     except KeyError:
 108:         known = ", ".join(sorted(_ADAPTERS))
 109:         raise ValueError(
 110:             f"unknown debug adapter: {name!r} (registered: {known})"
 111:         ) from None
 112:     return adapter_cls()
 113: 
 114: 
 115: def adapter_names() -> list[str]:
 116:     return sorted(_ADAPTERS)
 117: 
 118: 
 119: # --------------------------------------------------------------------------- #
 120: # dump schema
 121: # --------------------------------------------------------------------------- #
 122: 
 123: def _bounded(value, limit: int = MAX_VALUE_CHARS) -> str:
 124:     text = "" if value is None else str(value)
 125:     return text[:limit]
 126: 
 127: 
 128: def make_dump(
 129:     *,
 130:     adapter: str,
 131:     target: str,
 132:     breakpoint: dict,
 133:     stack: list[dict],
 134:     scopes: list[dict],
 135:     stopped_reason: str = "",
 136:     truncated: bool = False,
 137: ) -> dict:
 138:     """Build a versioned dump.
 139: 
 140:     Shape::
 141: 
 142:         {
 143:           "schema_version": 1,
 144:           "adapter": "dap-python",
 145:           "target": "...",
 146:           "created_at": "2026-12-18T09:00:00Z",
 147:           "stopped_reason": "exception",
 148:           "breakpoint": {"file", "line", "exception", "condition"},
 149:           "stack": [{"frame_id", "name", "file", "line"}],
 150:           "scopes": [{"name", "variables": [{"name", "type", "value"}]}],
 151:           "truncated": false
 152:         }
 153:     """
 154:     return {
 155:         "schema_version": DUMP_SCHEMA_VERSION,
 156:         "adapter": adapter,
 157:         "target": _bounded(target, 1000),
 158:         "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
 159:         "stopped_reason": _bounded(stopped_reason, 200),
 160:         "breakpoint": {
 161:             "file": breakpoint.get("file"),
 162:             "line": breakpoint.get("line"),
 163:             "exception": breakpoint.get("exception"),
 164:             "condition": breakpoint.get("condition"),
 165:         },
 166:         "stack": stack,
 167:         "scopes": scopes,
 168:         "truncated": bool(truncated),
 169:     }
 170: 
 171: 
 172: #: Required top-level fields and their expected Python types.
 173: _DUMP_FIELDS = {
 174:     "schema_version": int,
 175:     "adapter": str,
 176:     "target": str,
 177:     "created_at": str,
 178:     "stopped_reason": str,
 179:     "breakpoint": dict,
 180:     "stack": list,
 181:     "scopes": list,
 182:     "truncated": bool,
 183: }
 184: 
 185: 
 186: def validate_dump(dump: dict) -> dict:
 187:     """Raise ``ValueError`` unless ``dump`` matches the schema; else return it."""
 188:     if not isinstance(dump, dict):
 189:         raise ValueError(f"debug dump must be a JSON object, got {type(dump).__name__}")
 190:     for field, expected in _DUMP_FIELDS.items():
 191:         if field not in dump:
 192:             raise ValueError(f"debug dump is missing field {field!r}")
 193:         value = dump[field]
 194:         # bool is an int subclass: reject it where an int is expected.
 195:         if expected is int and isinstance(value, bool):
 196:             raise ValueError(f"debug dump field {field!r} has the wrong type: bool")
 197:         if not isinstance(value, expected):
 198:             raise ValueError(
 199:                 f"debug dump field {field!r} has the wrong type: "
 200:                 f"{type(value).__name__} (expected {expected.__name__})"
 201:             )
 202:     if dump["schema_version"] != DUMP_SCHEMA_VERSION:
 203:         raise ValueError(
 204:             f"unsupported debug dump schema_version: {dump['schema_version']} "
 205:             f"(this build supports {DUMP_SCHEMA_VERSION})"
 206:         )
 207:     for frame in dump["stack"]:
 208:         if not isinstance(frame, dict) or "frame_id" not in frame:
 209:             raise ValueError(f"malformed stack frame: {frame!r}")
 210:     for scope in dump["scopes"]:
 211:         if not isinstance(scope, dict) or not isinstance(scope.get("variables"), list):
 212:             raise ValueError(f"malformed scope: {scope!r}")
 213:     return dump
 214: 
 215: 
 216: def collect_dump(
 217:     adapter: DebugAdapter,
 218:     *,
 219:     target: str,
 220:     breakpoint: dict,
 221:     stopped_reason: str = "",
 222:     max_frames: int = MAX_FRAMES,
 223:     max_variables: int = MAX_VARIABLES_PER_SCOPE,
 224: ) -> dict:
 225:     """Drive ``adapter`` (already stopped at a breakpoint) into a dump.
 226: 
 227:     Stack frames and per-scope variables are capped; the dump records
 228:     ``truncated`` when anything was dropped.
 229:     """
 230:     stack = list(adapter.get_stack())
 231:     truncated = len(stack) > max_frames
 232:     stack = stack[:max_frames]
 233:     scopes: list[dict] = []
 234:     top = stack[0]["frame_id"] if stack else None
 235:     if top is not None:
 236:         for scope in adapter.get_scopes(top):
 237:             variables = list(adapter.get_variables(scope.get("variables_reference", 0)))
 238:             if len(variables) > max_variables:
 239:                 truncated = True
 240:                 variables = variables[:max_variables]
 241:             scopes.append(
 242:                 {
 243:                     "name": _bounded(scope.get("name"), 100),
 244:                     "variables": [
 245:                         {
 246:                             "name": _bounded(var.get("name"), 100),
 247:                             "type": _bounded(var.get("type"), 100),
 248:                             "value": _bounded(var.get("value")),
 249:                         }
 250:                         for var in variables
 251:                     ],
 252:                 }
 253:             )
 254:     return make_dump(
 255:         adapter=adapter.name,
 256:         target=target,
 257:         breakpoint=breakpoint,
 258:         stack=[
 259:             {
 260:                 "frame_id": frame.get("frame_id"),
 261:                 "name": _bounded(frame.get("name"), 200),
 262:                 "file": _bounded(frame.get("file"), 500),
 263:                 "line": frame.get("line"),
 264:             }
 265:             for frame in stack
 266:         ],
 267:         scopes=scopes,
 268:         stopped_reason=stopped_reason,
 269:         truncated=truncated,
 270:     )
 271: 
 272: 
 273: # --------------------------------------------------------------------------- #
 274: # persistence + summaries
 275: # --------------------------------------------------------------------------- #
 276: 
 277: def debug_dir(artifacts_dir: str | Path) -> Path:
 278:     return Path(artifacts_dir) / "artifacts" / DEBUG_DIRNAME
 279: 
 280: 
 281: def write_dump(artifacts_dir: str | Path, dump: dict) -> Path:
 282:     """Validate and persist one dump; returns the written path."""
 283:     validate_dump(dump)
 284:     directory = debug_dir(artifacts_dir)
 285:     directory.mkdir(parents=True, exist_ok=True)
 286:     stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
 287:     path = directory / f"dump-{stamp}-{len(list(directory.glob('dump-*.json')))}.json"
 288:     path.write_text(
 289:         json.dumps(dump, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
 290:     )
 291:     return path
 292: 
 293: 
 294: def load_debug_dumps(artifacts_dir: str | Path) -> list[dict]:
 295:     """All valid dumps under ``<artifacts_dir>/artifacts/debug``, oldest first."""
 296:     directory = debug_dir(artifacts_dir)
 297:     if not directory.is_dir():
 298:         return []
 299:     dumps: list[dict] = []
 300:     for path in sorted(directory.glob("dump-*.json")):
 301:         try:
 302:             dumps.append(validate_dump(json.loads(path.read_text(encoding="utf-8"))))
 303:         except (OSError, ValueError):
 304:             continue  # a corrupt dump must not abort the run
 305:     return dumps
 306: 
 307: 
 308: def summarize_dump(dump: dict, max_chars: int = 2000) -> str:
 309:     """Compact, LLM-oriented rendering of one dump (always bounded)."""
 310:     lines = [
 311:         f"adapter={dump.get('adapter')} stopped={dump.get('stopped_reason') or '-'} "
 312:         f"target={_bounded(dump.get('target'), 200)}"
 313:     ]
 314:     bp = dump.get("breakpoint") or {}
 315:     lines.append(
 316:         "breakpoint="
 317:         + ",".join(
 318:             f"{key}:{bp.get(key)}" for key in ("file", "line", "exception", "condition")
 319:             if bp.get(key) is not None
 320:         )
 321:     )
 322:     stack = dump.get("stack") or []
 323:     for frame in stack[:5]:
 324:         lines.append(
 325:             f"  at {frame.get('name')} ({frame.get('file')}:{frame.get('line')})"
 326:         )
 327:     if len(stack) > 5:
 328:         lines.append(f"  ... {len(stack) - 5} more frame(s)")
 329:     for scope in (dump.get("scopes") or [])[:3]:
 330:         lines.append(f"  [{scope.get('name')}]")
 331:         for var in (scope.get("variables") or [])[:10]:
 332:             lines.append(f"    {var.get('name')}: {var.get('type')} = {var.get('value')}")
 333:         extra = len(scope.get("variables") or []) - 10
 334:         if extra > 0:
 335:             lines.append(f"    ... {extra} more variable(s)")
 336:     if dump.get("truncated"):
 337:         lines.append("  (truncated by the probe)")
 338:     text = "\n".join(lines)
 339:     return text[:max_chars]
 340: 
 341: 
 342: def debug_context(artifacts_dir: str | Path, max_chars: int = 4000) -> str:
 343:     """Summaries of all dumps, bounded as a block (for the locate prompt)."""
 344:     dumps = load_debug_dumps(artifacts_dir)
 345:     if not dumps:
 346:         return ""
 347:     blocks = [summarize_dump(dump) for dump in dumps]
 348:     return ("\n\n".join(blocks))[:max_chars]
 349: 
 350: 
 351: # --------------------------------------------------------------------------- #
 352: # DAP adapter (drives an external Debug Adapter Protocol process)
 353: # --------------------------------------------------------------------------- #
 354: 
 355: class DAPDebugAdapter(DebugAdapter):
 356:     """Drive an external DAP adapter process (debugpy, netcoredbg, ...).
 357: 
 358:     ``command`` is the adapter executable.  ``launch_args`` / ``attach_args``
 359:     are merged into the ``launch`` / ``attach`` request; when ``attach_args``
 360:     is non-empty an ``attach`` request is sent instead of ``launch``.
 361:     Breakpoints must be set before the first continue/step: DAP requires
 362:     ``configurationDone`` after breakpoints, so it is sent lazily.
 363:     """
 364: 
 365:     name = "dap"
 366: 
 367:     def __init__(
 368:         self,
 369:         command: list[str],
 370:         *,
 371:         launch_args: dict | None = None,
 372:         attach_args: dict | None = None,
 373:         cwd: str | None = None,
 374:         timeout: float = 10.0,
 375:     ):
 376:         self.command = list(command)
 377:         self.launch_args = dict(launch_args or {})
 378:         self.attach_args = dict(attach_args or {})
 379:         self.cwd = cwd
 380:         self.timeout = timeout
 381:         self._process = None
 382:         self._client = None
 383:         self._configured = False
 384:         self._thread_id = None
 385:         self._stopped: dict = {}
 386: 
 387:     def _require_client(self) -> DAPClient:
 388:         if self._client is None:
 389:             raise DebugAdapterError("DAP adapter is not started; call start() first")
 390:         return self._client
 391: 
 392:     def start(self, *, target: str) -> None:
 393:         if self._client is not None:
 394:             raise DebugAdapterError("DAP adapter is already started")
 395:         self._process = subprocess.Popen(
 396:             self.command,
 397:             stdin=subprocess.PIPE,
 398:             stdout=subprocess.PIPE,
 399:             cwd=self.cwd,
 400:         )
 401:         self._client = DAPClient(
 402:             self._process.stdout, self._process.stdin, timeout=self.timeout
 403:         )
 404:         self._client.start()
 405:         self._client.initialize()
 406:         if self.attach_args:
 407:             self._client.attach({**self.attach_args, "target": target})
 408:         else:
 409:             self._client.launch({"program": target, **self.launch_args})
 410:         self._client.wait_event("initialized")
 411: 
 412:     def set_breakpoint(
 413:         self,
 414:         *,
 415:         file: str | None = None,
 416:         line: int | None = None,
 417:         exception: str | None = None,
 418:         condition: str | None = None,
 419:     ) -> None:
 420:         client = self._require_client()
 421:         if exception:
 422:             client.set_exception_breakpoints([exception])
 423:             return
 424:         if not file or line is None:
 425:             raise DebugAdapterError("a source breakpoint needs both file and line")
 426:         breakpoint = {"line": int(line)}
 427:         if condition:
 428:             breakpoint["condition"] = condition
 429:         body = client.set_breakpoints(file, [breakpoint])
 430:         verified = [bp for bp in body.get("breakpoints") or [] if bp.get("verified")]
 431:         if not verified:
 432:             raise DebugAdapterError(f"DAP adapter rejected the breakpoint at {file}:{line}")
 433: 
 434:     def _ensure_configuration_done(self) -> None:
 435:         if not self._configured:
 436:             self._require_client().configuration_done()
 437:             self._configured = True
 438: 
 439:     def _wait_stopped(self) -> dict:
 440:         event = self._require_client().wait_event("stopped")
 441:         self._stopped = event.get("body") or {}
 442:         thread_id = self._stopped.get("threadId")
 443:         if thread_id is not None:
 444:             self._thread_id = thread_id
 445:         return self._stopped
 446: 
 447:     def continue_(self) -> dict:
 448:         self._ensure_configuration_done()
 449:         self._require_client().continue_(self._thread_id or 1)
 450:         return self._wait_stopped()
 451: 
 452:     def step(self, kind: str = "next") -> dict:
 453:         client = self._require_client()
 454:         self._ensure_configuration_done()
 455:         methods = {"next": client.next_, "in": client.step_in, "out": client.step_out}
 456:         try:
 457:             method = methods[kind]
 458:         except KeyError:
 459:             raise ValueError(
 460:                 f"unknown step kind: {kind!r} (expected next/in/out)"
 461:             ) from None
 462:         method(self._thread_id or 1)
 463:         return self._wait_stopped()
 464: 
 465:     def get_stack(self) -> list[dict]:
 466:         body = self._require_client().stack_trace(self._thread_id or 1)
 467:         frames = []
 468:         for frame in body.get("stackFrames") or []:
 469:             source = frame.get("source") or {}
 470:             frames.append(
 471:                 {
 472:                     "frame_id": frame.get("id"),
 473:                     "name": frame.get("name"),
 474:                     "file": source.get("path") or source.get("name"),
 475:                     "line": frame.get("line"),
 476:                 }
 477:             )
 478:         return frames
 479: 
 480:     def get_scopes(self, frame_id: int) -> list[dict]:
 481:         body = self._require_client().scopes(frame_id)
 482:         return [
 483:             {
 484:                 "name": scope.get("name"),
 485:                 "variables_reference": scope.get("variablesReference", 0),
 486:             }
 487:             for scope in body.get("scopes") or []
 488:         ]
 489: 
 490:     def get_variables(self, variables_reference: int) -> list[dict]:
 491:         if not variables_reference:
 492:             return []
 493:         body = self._require_client().variables(variables_reference)
 494:         return [
 495:             {"name": var.get("name"), "type": var.get("type"), "value": var.get("value")}
 496:             for var in body.get("variables") or []
 497:         ]
 498: 
 499:     def stop(self) -> None:
 500:         if self._client is not None:
 501:             self._client.disconnect(terminate_debuggee=True)
 502:         process = self._process
 503:         if process is not None:
 504:             try:
 505:                 process.terminate()
 506:                 process.wait(timeout=5)
 507:             except Exception:  # noqa: BLE001 - best effort cleanup
 508:                 try:
 509:                     process.kill()
 510:                 except Exception:  # noqa: BLE001
 511:                     pass
 512:             for stream in (process.stdin, process.stdout):
 513:                 try:
 514:                     if stream is not None:
 515:                         stream.close()
 516:                 except OSError:
 517:                     pass
 518: 
 519: 
 520: register_debug_adapter("dap", DAPDebugAdapter)
 521: 
 522: 
 523: # --------------------------------------------------------------------------- #
 524: # IDE (VS Code) configuration generation
 525: # --------------------------------------------------------------------------- #
 526: 
 527: #: Per-adapter launch configuration templates.
 528: _LAUNCH_TEMPLATES = {
 529:     "null": [
 530:         {
 531:             "name": "bugfix-loop: attach (manual)",
 532:             "type": "node",
 533:             "request": "attach",
 534:             "port": 9229,
 535:         }
 536:     ],
 537:     "dap-python": [
 538:         {
 539:             "name": "bugfix-loop: Python",
 540:             "type": "debugpy",
 541:             "request": "launch",
 542:             "program": "${file}",
 543:             "console": "integratedTerminal",
 544:         }
 545:     ],
 546:     "cdp-browser": [
 547:         {
 548:             "name": "bugfix-loop: Browser",
 549:             "type": "chrome",
 550:             "request": "launch",
 551:             "url": "http://localhost:8080",
 552:         }
 553:     ],
 554:     "uloop-unity": [
 555:         {
 556:             "name": "bugfix-loop: Unity",
 557:             "type": "vstuc",
 558:             "request": "attach",
 559:             "endPoint": "127.0.0.1:56000",
 560:         }
 561:     ],
 562: }
 563: 
 564: 
 565: def launch_configurations(adapter: str = "null") -> list[dict]:
 566:     return [dict(item) for item in _LAUNCH_TEMPLATES.get(adapter, _LAUNCH_TEMPLATES["null"])]
 567: 
 568: 
 569: def _merge_named(existing: list, additions: list, key: str = "name") -> list:
 570:     """Append additions whose ``key`` value is not present yet (order kept)."""
 571:     seen = {item.get(key) for item in existing if isinstance(item, dict)}
 572:     merged = list(existing)
 573:     for item in additions:
 574:         if item.get(key) not in seen:
 575:             merged.append(item)
 576:             seen.add(item.get(key))
 577:     return merged
 578: 
 579: 
 580: def write_vscode_configs(
 581:     repo: str | Path, *, adapter: str = "null", command: str = "bugfix-loop"
 582: ) -> list[str]:
 583:     """Create/merge ``.vscode/launch.json`` and ``.vscode/tasks.json``.
 584: 
 585:     Existing configurations/tasks are preserved; only missing entries are
 586:     appended (idempotent).  A file that is not valid JSON aborts with
 587:     ``ValueError`` instead of being overwritten.  Returns the written paths.
 588:     """
 589:     vscode = Path(repo) / ".vscode"
 590:     vscode.mkdir(parents=True, exist_ok=True)
 591: 
 592:     launch_path = vscode / "launch.json"
 593:     if launch_path.is_file():
 594:         launch = json.loads(launch_path.read_text(encoding="utf-8"))
 595:         if not isinstance(launch, dict):
 596:             raise ValueError(f"{launch_path} must contain a JSON object")
 597:     else:
 598:         launch = {"version": "0.2.0", "configurations": []}
 599:     launch["configurations"] = _merge_named(
 600:         list(launch.get("configurations") or []), launch_configurations(adapter)
 601:     )
 602:     launch_path.write_text(
 603:         json.dumps(launch, ensure_ascii=False, indent=4) + "\n", encoding="utf-8"
 604:     )
 605: 
 606:     tasks_path = vscode / "tasks.json"
 607:     if tasks_path.is_file():
 608:         tasks = json.loads(tasks_path.read_text(encoding="utf-8"))
 609:         if not isinstance(tasks, dict):
 610:             raise ValueError(f"{tasks_path} must contain a JSON object")
 611:     else:
 612:         tasks = {"version": "2.0.0", "tasks": []}
 613:     additions = [
 614:         {
 615:             "label": "bugfix-loop: run task",
 616:             "type": "shell",
 617:             "command": f"{command} run --task ${{input:bugfixTask}}",
 618:             "problemMatcher": [],
 619:         }
 620:     ]
 621:     tasks["tasks"] = _merge_named(list(tasks.get("tasks") or []), additions, key="label")
 622:     inputs = list(tasks.get("inputs") or [])
 623:     if not any(item.get("id") == "bugfixTask" for item in inputs if isinstance(item, dict)):
 624:         inputs.append(
 625:             {
 626:                 "id": "bugfixTask",
 627:                 "type": "promptString",
 628:                 "description": "Path to the bugfix task JSON",
 629:             }
 630:         )
 631:     tasks["inputs"] = inputs
 632:     tasks_path.write_text(
 633:         json.dumps(tasks, ensure_ascii=False, indent=4) + "\n", encoding="utf-8"
 634:     )
 635:     return [str(launch_path), str(tasks_path)]
 636: 
 637: 
 638: __all__ = [
 639:     "DEBUG_DIRNAME",
 640:     "DUMP_SCHEMA_VERSION",
 641:     "DebugAdapter",
 642:     "DebugAdapterError",
 643:     "DAPDebugAdapter",
 644:     "NullDebugAdapter",
 645:     "adapter_names",
 646:     "collect_dump",
 647:     "debug_context",
 648:     "debug_dir",
 649:     "get_debug_adapter",
 650:     "launch_configurations",
 651:     "load_debug_dumps",
 652:     "make_dump",
 653:     "register_debug_adapter",
 654:     "summarize_dump",
 655:     "validate_dump",
 656:     "write_dump",
 657:     "write_vscode_configs",
 658: ]
===== src/bugfix_loop/uloop.py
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
 119:         if not status.get("Ready"):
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
===== src/bugfix_loop/tools.py
   1: """Small deterministic helpers used by graph nodes.
   2: 
   3: These are intentionally boring and dependency-free: subprocess execution,
   4: repository grep, bounded file reads, path containment, patch parsing and the
   5: throw-away repository sandbox used to verify patches in isolation.
   6: """
   7: 
   8: from __future__ import annotations
   9: 
  10: import fnmatch
  11: import re
  12: import shutil
  13: import subprocess
  14: import sys
  15: import tempfile
  16: from contextlib import contextmanager
  17: from dataclasses import dataclass
  18: from pathlib import Path
  19: 
  20: DEFAULT_TIMEOUT = 300
  21: MAX_READ_BYTES = 64_000
  22: MAX_GREP_BYTES = 1_000_000
  23: SKIP_DIRS = {".git", ".venv", "node_modules", "__pycache__", "Library", "Temp", "obj", "bin"}
  24: 
  25: #: Project-level ignore file (one glob per line, ``#`` comments, ``dir/`` ok).
  26: BUGFIXIGNORE_FILENAME = ".bugfixignore"
  27: 
  28: #: Always excluded from the verification sandbox, regardless of the project.
  29: _DEFAULT_SANDBOX_IGNORES = (".git", ".bugfix-loop", "__pycache__", "*.pyc")
  30: 
  31: #: A Windows drive prefix ("C:", "c:") is never a safe relative path.
  32: _DRIVE_RE = re.compile(r"^[A-Za-z]:")
  33: 
  34: #: Unified-diff hunk header: ``@@ -old_start[,old_count] +new_start[,new_count] @@``.
  35: _HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
  36: 
  37: #: Sentinel for "this header field was not present" (``None`` means /dev/null).
  38: _ABSENT = object()
  39: 
  40: 
  41: def run_cmd(
  42:     cmd: str,
  43:     cwd: str | None = None,
  44:     timeout: int = DEFAULT_TIMEOUT,
  45:     input_text: str | None = None,
  46:     max_output: int | None = 20_000,
  47: ) -> tuple[int, str]:
  48:     """Run a shell command, returning (exit_code, combined_output).
  49: 
  50:     ``input_text`` is fed to the command on stdin (used to pipe a patch into
  51:     ``patch`` / ``git apply``).  ``max_output`` keeps the tail of the output;
  52:     pass ``None`` for the full text (callers that archive it).
  53:     """
  54:     try:
  55:         proc = subprocess.run(
  56:             cmd,
  57:             shell=True,
  58:             cwd=cwd,
  59:             capture_output=True,
  60:             input=input_text,
  61:             text=True,
  62:             timeout=timeout,
  63:             encoding="utf-8",
  64:             errors="replace",
  65:         )
  66:         output = (proc.stdout or "") + (proc.stderr or "")
  67:         if max_output is not None:
  68:             output = output[-max_output:]
  69:         return proc.returncode, output
  70:     except subprocess.TimeoutExpired:
  71:         return 124, f"timeout after {timeout}s: {cmd}"
  72:     except OSError as exc:
  73:         return 127, f"failed to run {cmd!r}: {exc}"
  74: 
  75: 
  76: def find_patch() -> str | None:
  77:     """Path of the system ``patch`` executable, or ``None`` when unavailable."""
  78:     return shutil.which("patch")
  79: 
  80: 
  81: def patch_unavailable_reason() -> str | None:
  82:     """``None`` when ``patch`` is on PATH, else a platform-aware failure hint.
  83: 
  84:     ``verify`` (and ``apply`` on non-git repositories) shells out to the
  85:     system ``patch``.  Without it the run must fail closed with an explicit
  86:     message instead of a generic shell error code (or, worse, a green result).
  87:     """
  88:     if find_patch():
  89:         return None
  90:     if sys.platform == "win32":
  91:         hint = (
  92:             "install it first: Git for Windows ships patch (add its usr/bin "
  93:             "to PATH) or install GNU patch (GnuWin32/MSYS2) and add it to PATH"
  94:         )
  95:     elif sys.platform == "darwin":
  96:         hint = (
  97:             "install it first: 'xcode-select --install' "
  98:             "(Apple ships patch with the Command Line Tools)"
  99:         )
 100:     else:
 101:         hint = (
 102:             "install it first with your package manager "
 103:             "(e.g. 'apt install patch' or 'dnf install patch')"
 104:         )
 105:     return (
 106:         f"the system 'patch' command was not found on PATH "
 107:         f"(platform: {sys.platform}); {hint}"
 108:     )
 109: 
 110: 
 111: def safe_repo_path(root: str, rel: str) -> Path:
 112:     """Resolve ``rel`` under ``root`` and refuse escapes."""
 113:     base = Path(root).resolve()
 114:     target = (base / rel).resolve()
 115:     if base != target and base not in target.parents:
 116:         raise ValueError(f"path escapes repository root: {rel}")
 117:     return target
 118: 
 119: 
 120: # --------------------------------------------------------------------------- #
 121: # unified-diff parsing (shared by the verify node and the apply subcommand)
 122: # --------------------------------------------------------------------------- #
 123: 
 124: 
 125: @dataclass(frozen=True)
 126: class PatchEntry:
 127:     """One file entry of a unified diff, normalised across header styles.
 128: 
 129:     ``old_path`` / ``new_path`` are the raw header paths (``None`` for
 130:     ``/dev/null``); ``kind`` is one of ``modify`` / ``create`` / ``delete`` /
 131:     ``rename`` / ``copy`` / ``mode`` / ``binary``; ``mode`` is the Git mode of
 132:     the result side (e.g. ``"100644"``) when the patch declares one.
 133:     """
 134: 
 135:     old_path: str | None
 136:     new_path: str | None
 137:     kind: str
 138:     mode: str | None = None
 139: 
 140: 
 141: def _unquote_c(text: str) -> str:
 142:     """Decode a Git C-style quoted path (``"a/b\\tc"``) into plain text."""
 143:     escapes = {
 144:         "a": "\a", "b": "\b", "f": "\f", "n": "\n", "r": "\r",
 145:         "t": "\t", "v": "\v", '"': '"', "\\": "\\",
 146:     }
 147:     out: list[str] = []
 148:     i = 1  # skip the opening quote
 149:     while i < len(text):
 150:         ch = text[i]
 151:         if ch == '"':
 152:             break
 153:         if ch == "\\" and i + 1 < len(text):
 154:             nxt = text[i + 1]
 155:             octal = re.match(r"[0-7]{1,3}", text[i + 1:])
 156:             if octal:
 157:                 out.append(chr(int(octal.group(0), 8)))
 158:                 i += 1 + len(octal.group(0))
 159:                 continue
 160:             out.append(escapes.get(nxt, nxt))
 161:             i += 2
 162:             continue
 163:         out.append(ch)
 164:         i += 1
 165:     return "".join(out)
 166: 
 167: 
 168: def _take_quoted(text: str) -> tuple[str, str]:
 169:     """Pop one C-style quoted path: returns ``(decoded, rest)``."""
 170:     if not text.startswith('"'):
 171:         raise ValueError(f"expected a quoted path: {text!r}")
 172:     i = 1
 173:     while i < len(text):
 174:         if text[i] == "\\":
 175:             i += 2
 176:             continue
 177:         if text[i] == '"':
 178:             return _unquote_c(text[: i + 1]), text[i + 1:]
 179:         i += 1
 180:     raise ValueError(f"unterminated quoted path: {text!r}")
 181: 
 182: 
 183: def _header_path(rest: str) -> str | None:
 184:     """Extract the path from a ``---`` / ``+++`` header tail.
 185: 
 186:     A tab starts the optional timestamp; ordinary spaces belong to the file
 187:     name (``git diff`` writes ``--- a/foo bar.txt\\t`` for ``foo bar.txt``).
 188:     A C-style quoted name is decoded instead.
 189:     """
 190:     rest = rest.rstrip("\r")
 191:     if not rest:
 192:         return None
 193:     if rest.startswith('"'):
 194:         return _unquote_c(rest)
 195:     return rest.split("\t", 1)[0] or None
 196: 
 197: 
 198: def _meta_path(rest: str) -> str | None:
 199:     """Path from a rename/copy metadata line (already repository-relative)."""
 200:     rest = rest.rstrip("\r")
 201:     if not rest:
 202:         return None
 203:     if rest.startswith('"'):
 204:         return _unquote_c(rest)
 205:     return rest
 206: 
 207: 
 208: def _split_git_diff_paths(text: str) -> tuple[str, str]:
 209:     """Split the two paths of a ``diff --git`` line.
 210: 
 211:     Quoted paths are exact; unquoted paths are separated by matching the
 212:     ``a/<p> b/<p>`` mirror form.  Anything that cannot be split unambiguously
 213:     raises ``ValueError`` (fail closed instead of guessing a wrong target).
 214:     """
 215:     text = text.strip()
 216:     if not text:
 217:         raise ValueError("empty diff --git header")
 218:     if text.startswith('"'):
 219:         first, rest = _take_quoted(text)
 220:         rest = rest.lstrip()
 221:         second, tail = _take_quoted(rest)
 222:         if tail.strip():
 223:             raise ValueError(f"trailing garbage in diff --git header: {text!r}")
 224:         return first, second
 225:     candidates: list[tuple[str, str]] = []
 226:     start = 0
 227:     while True:
 228:         index = text.find(" b/", start)
 229:         if index < 0:
 230:             break
 231:         left, right = text[:index], text[index + 1:]
 232:         if left.startswith("a/") and right.startswith("b/") and left[2:] == right[2:]:
 233:             candidates.append((left, right))
 234:         start = index + 1
 235:     if len(candidates) == 1:
 236:         return candidates[0]
 237:     raise ValueError(f"ambiguous diff --git paths: {text!r}")
 238: 
 239: 
 240: def _split_binary_paths(body: str) -> tuple[str, str]:
 241:     """Split ``a/x and b/x`` from a ``Binary files ... differ`` line."""
 242:     body = body.rstrip()
 243:     if body.endswith(" differ"):
 244:         body = body[: -len(" differ")]
 245:     if body.startswith('"'):
 246:         first, rest = _take_quoted(body)
 247:         rest = rest.lstrip()
 248:         if rest.startswith("and "):
 249:             rest = rest[len("and "):].lstrip()
 250:         second, _ = _take_quoted(rest)
 251:         return first, second
 252:     occurrences = []
 253:     start = 0
 254:     while True:
 255:         index = body.find(" and ", start)
 256:         if index < 0:
 257:             break
 258:         occurrences.append(index)
 259:         start = index + 1
 260:     if not occurrences:
 261:         raise ValueError(f"cannot parse Binary files header: {body!r}")
 262:     candidates = []
 263:     for index in occurrences:
 264:         left, right = body[:index], body[index + len(" and "):]
 265:         if left.startswith("a/") and right.startswith("b/") and left[2:] == right[2:]:
 266:             candidates.append((left, right))
 267:     if len(candidates) == 1:
 268:         return candidates[0]
 269:     if len(occurrences) == 1:
 270:         index = occurrences[0]
 271:         return body[:index], body[index + len(" and "):]
 272:     raise ValueError(f"ambiguous Binary files header: {body!r}")
 273: 
 274: 
 275: def parse_patch(patch: str) -> list[PatchEntry]:
 276:     """Parse a unified diff into :class:`PatchEntry` items.
 277: 
 278:     Understands the plain ``---`` / ``+++`` form plus the Git extended headers
 279:     (``new file mode``, ``deleted file mode``, ``rename`` / ``copy``,
 280:     ``old mode`` / ``new mode``, binary patches).  Hunk bodies are consumed by
 281:     their declared line counts so content lines that look like headers (e.g. a
 282:     removed ``-- foo`` line) are never mistaken for a new file section.
 283:     """
 284:     if not isinstance(patch, str) or not patch.strip():
 285:         return []
 286:     entries: list[PatchEntry] = []
 287:     cur: dict | None = None
 288:     old_remaining = new_remaining = 0
 289: 
 290:     def flush() -> None:
 291:         nonlocal cur
 292:         if cur is None:
 293:             return
 294:         kind = cur.get("kind")
 295:         raw_old = cur.get("raw_old", _ABSENT)
 296:         raw_new = cur.get("raw_new", _ABSENT)
 297:         meta_old = cur.get("meta_old", _ABSENT)
 298:         meta_new = cur.get("meta_new", _ABSENT)
 299:         git_raw = cur.get("git_raw")
 300:         if (
 301:             raw_old is _ABSENT
 302:             and raw_new is _ABSENT
 303:             and meta_old is _ABSENT
 304:             and meta_new is _ABSENT
 305:             and not kind
 306:             and git_raw is None
 307:         ):
 308:             cur = None
 309:             return
 310:         if kind in ("rename", "copy"):
 311:             # Rename/copy metadata is already repository-relative.  When a hunk
 312:             # follows, its ---/+++ headers describe the same file: they must
 313:             # neither split the entry nor override the metadata paths.
 314:             old = None if meta_old is _ABSENT else meta_old
 315:             new = None if meta_new is _ABSENT else meta_new
 316:         else:
 317:             git_old = git_new = _ABSENT
 318:             if git_raw is not None and (raw_old is _ABSENT or raw_new is _ABSENT):
 319:                 git_old, git_new = _split_git_diff_paths(git_raw)
 320:             old = (
 321:                 raw_old
 322:                 if raw_old is not _ABSENT
 323:                 else (meta_old if meta_old is not _ABSENT else git_old)
 324:             )
 325:             new = (
 326:                 raw_new
 327:                 if raw_new is not _ABSENT
 328:                 else (meta_new if meta_new is not _ABSENT else git_new)
 329:             )
 330:             old = None if old is _ABSENT else old
 331:             new = None if new is _ABSENT else new
 332:             if kind is None:
 333:                 if old is None:
 334:                     kind = "create"
 335:                 elif new is None:
 336:                     kind = "delete"
 337:                 else:
 338:                     kind = "modify"
 339:         entries.append(PatchEntry(old, new, kind, cur.get("mode")))
 340:         cur = None
 341: 
 342:     for line in patch.splitlines():
 343:         if cur is not None and cur.get("binary_body"):
 344:             if line.startswith("diff --git "):
 345:                 cur["binary_body"] = False
 346:             else:
 347:                 continue
 348:         if old_remaining > 0 or new_remaining > 0:
 349:             if line.startswith("\\"):  # "\ No newline at end of file"
 350:                 continue
 351:             if line.startswith("+"):
 352:                 new_remaining -= 1
 353:                 continue
 354:             if line.startswith("-"):
 355:                 old_remaining -= 1
 356:                 continue
 357:             if line.startswith(" ") or line == "":
 358:                 old_remaining -= 1
 359:                 new_remaining -= 1
 360:                 continue
 361:             # Malformed count: fall through and treat it as a header again.
 362: 
 363:         hunk = _HUNK_RE.match(line)
 364:         if hunk:
 365:             old_remaining = int(hunk.group(2)) if hunk.group(2) is not None else 1
 366:             new_remaining = int(hunk.group(4)) if hunk.group(4) is not None else 1
 367:             continue
 368:         if line.startswith("diff --git "):
 369:             flush()
 370:             cur = {}
 371:             cur["git_raw"] = line[len("diff --git "):]
 372:             continue
 373:         if line.startswith("--- "):
 374:             if cur is not None and ("raw_old" in cur or "raw_new" in cur):
 375:                 flush()
 376:             if cur is None:
 377:                 cur = {}
 378:             raw = _header_path(line[4:])
 379:             cur["raw_old"] = None if raw == "/dev/null" else raw
 380:             continue
 381:         if line.startswith("+++ "):
 382:             if cur is None:
 383:                 cur = {}
 384:             raw = _header_path(line[4:])
 385:             cur["raw_new"] = None if raw == "/dev/null" else raw
 386:             continue
 387:         extended = next(
 388:             (
 389:                 (prefix.strip(), line[len(prefix):].strip())
 390:                 for prefix in ("new file mode ", "deleted file mode ", "old mode ", "new mode ")
 391:                 if line.startswith(prefix)
 392:             ),
 393:             None,
 394:         )
 395:         if extended is not None:
 396:             # Concatenated diffs may omit "diff --git": an extended header
 397:             # after a finished ---/+++ section starts a new entry.
 398:             if cur is not None and ("raw_old" in cur or "raw_new" in cur):
 399:                 flush()
 400:             if cur is None:
 401:                 cur = {}
 402:             key, value = extended
 403:             if key == "new file mode":
 404:                 cur["mode"] = value
 405:                 cur["kind"] = cur.get("kind") or "create"
 406:             elif key == "deleted file mode":
 407:                 cur["mode"] = value
 408:                 cur["kind"] = "delete"
 409:             elif key == "old mode":
 410:                 cur["kind"] = cur.get("kind") or "mode"
 411:             else:  # "new mode"
 412:                 cur["mode"] = value
 413:                 cur["kind"] = cur.get("kind") or "mode"
 414:             continue
 415:         if line.startswith("rename from "):
 416:             if cur is None:
 417:                 cur = {}
 418:             cur["meta_old"], cur["kind"] = _meta_path(line[len("rename from "):]), "rename"
 419:             continue
 420:         if line.startswith("rename to "):
 421:             if cur is None:
 422:                 cur = {}
 423:             cur["meta_new"], cur["kind"] = _meta_path(line[len("rename to "):]), "rename"
 424:             continue
 425:         if line.startswith("copy from "):
 426:             if cur is None:
 427:                 cur = {}
 428:             cur["meta_old"], cur["kind"] = _meta_path(line[len("copy from "):]), "copy"
 429:             continue
 430:         if line.startswith("copy to "):
 431:             if cur is None:
 432:                 cur = {}
 433:             cur["meta_new"], cur["kind"] = _meta_path(line[len("copy to "):]), "copy"
 434:             continue
 435:         if line.startswith("GIT binary patch"):
 436:             if cur is None:
 437:                 cur = {}
 438:             cur["kind"] = "binary"
 439:             cur["binary_body"] = True
 440:             continue
 441:         if line.startswith("Binary files "):
 442:             if cur is None:
 443:                 cur = {}
 444:             first, second = _split_binary_paths(line[len("Binary files "):])
 445:             cur["raw_old"], cur["raw_new"], cur["kind"] = first, second, "binary"
 446:             flush()
 447:             continue
 448:     flush()
 449:     return entries
 450: 
 451: 
 452: def patch_real_path(header: str) -> str:
 453:     """Return the real target of a patch header path under ``patch -p1``.
 454: 
 455:     Same semantics as ``patch -p1``: absolute paths, Windows drive prefixes
 456:     and any ``..`` component are refused *before* stripping, then the first
 457:     path component is removed (``a/`` / ``b/`` for Git diffs, any other prefix
 458:     alike).  An empty result is refused too.
 459:     """
 460:     if not isinstance(header, str) or not header.strip():
 461:         raise ValueError(f"unsafe patch path: {header!r} (empty)")
 462:     path = header.strip()
 463:     if path.startswith('"'):
 464:         path = _unquote_c(path)
 465:     if path.startswith("/") or _DRIVE_RE.match(path):
 466:         raise ValueError(f"unsafe patch path: {header!r} (absolute or drive path)")
 467:     parts = path.split("/")
 468:     if any(part == ".." for part in parts):
 469:         raise ValueError(f"unsafe patch path: {header!r} (contains '..')")
 470:     # patch -p1 removes the first component first; only the remainder has its
 471:     # empty / "." components collapsed ("./x" -> "x", "a/./x" -> "x").
 472:     remainder = [part for part in parts[1:] if part not in ("", ".")]
 473:     if not remainder:
 474:         raise ValueError(f"unsafe patch path: {header!r} (nothing left after -p1 strip)")
 475:     real = "/".join(remainder)
 476:     # Re-check what -p1 leaves behind: "a/C:/x" strips to a drive path.
 477:     if _DRIVE_RE.match(real):
 478:         raise ValueError(f"unsafe patch path: {header!r} (drive path after -p1 strip)")
 479:     return real
 480: 
 481: 
 482: def patch_target_paths(patch: str) -> list[str]:
 483:     """Real target paths of ``patch`` (old/new ends, ``/dev/null`` dropped).
 484: 
 485:     Rename/copy metadata paths are already repository-relative and are
 486:     validated as-is; unified-diff header paths go through the ``-p1`` strip.
 487:     """
 488:     targets: list[str] = []
 489:     for entry in parse_patch(patch):
 490:         normalize = check_rel_path if entry.kind in ("rename", "copy") else patch_real_path
 491:         for raw in (entry.old_path, entry.new_path):
 492:             if raw is None:
 493:                 continue
 494:             rel = normalize(raw)
 495:             if rel not in targets:
 496:                 targets.append(rel)
 497:     return targets
 498: 
 499: 
 500: def check_rel_path(rel: str) -> str:
 501:     """Validate an already root-relative path (no ``-p1`` stripping here).
 502: 
 503:     Refuses empty paths, absolute paths, Windows drive prefixes and any
 504:     ``..`` component; returns the normalised ``a/b`` form.
 505:     """
 506:     if not isinstance(rel, str) or not rel.strip():
 507:         raise ValueError(f"unsafe relative path: {rel!r} (empty)")
 508:     path = rel.strip()
 509:     if path.startswith("/") or _DRIVE_RE.match(path):
 510:         raise ValueError(f"unsafe relative path: {rel!r} (absolute or drive path)")
 511:     parts = [part for part in path.split("/") if part not in ("", ".")]
 512:     if any(part == ".." for part in parts):
 513:         raise ValueError(f"unsafe relative path: {rel!r} (contains '..')")
 514:     if not parts:
 515:         raise ValueError(f"unsafe relative path: {rel!r} (empty)")
 516:     return "/".join(parts)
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
 533:     ignore = _ignore_matcher(patterns)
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
 562:     """Name-level glob match (``dir/`` is treated as ``dir``)."""
 563:     for pattern in patterns:
 564:         pattern = pattern.rstrip("/")
 565:         if pattern and fnmatch.fnmatch(name, pattern):
 566:             return True
 567:     return False
 568: 
 569: 
 570: def _ignore_matcher(patterns):
 571:     """``shutil.copytree`` ignore callback for name-level glob patterns."""
 572:     def _ignore(directory, names):
 573:         return {name for name in names if _matches_ignore(name, patterns)}
 574: 
 575:     return _ignore
 576: 
 577: 
 578: def archive_artifact(
 579:     artifacts_dir: str | Path,
 580:     name: str,
 581:     data,
 582:     *,
 583:     kind: str = "file",
 584:     source: str = "",
 585: ) -> dict:
 586:     """Write one artifact under ``<artifacts_dir>/artifacts/`` and describe it.
 587: 
 588:     ``data`` is ``bytes`` or ``str`` (UTF-8).  Colliding names get a numeric
 589:     suffix, so repeated archives never overwrite each other.  The returned
 590:     manifest entry is ``{"path", "kind", "size", "source"}``.
 591:     """
 592:     base = Path(artifacts_dir) / "artifacts"
 593:     base.mkdir(parents=True, exist_ok=True)
 594:     safe = re.sub(r"[^A-Za-z0-9._-]+", "-", Path(name).name) or "artifact"
 595:     target = base / safe
 596:     counter = 1
 597:     while target.exists():
 598:         counter += 1
 599:         target = base / f"{Path(safe).stem}-{counter}{Path(safe).suffix}"
 600:     if isinstance(data, str):
 601:         data = data.encode("utf-8")
 602:     target.write_bytes(data)
 603:     return {"path": str(target), "kind": kind, "size": len(data), "source": source}
 604: 
 605: 
 606: def read_text(path: str | Path, limit: int = MAX_READ_BYTES) -> str:
 607:     p = Path(path)
 608:     if not p.is_file():
 609:         return ""
 610:     with p.open("rb") as fh:
 611:         data = fh.read(limit)  # truncate before decoding, never load the whole file
 612:     return data.decode("utf-8", errors="replace")
 613: 
 614: 
 615: def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
 616:     """Case-insensitive regex search across text files under ``root``.
 617: 
 618:     ``SKIP_DIRS`` and the project's ``.bugfixignore`` globs are both honoured.
 619:     """
 620:     try:
 621:         rx = re.compile(pattern, re.IGNORECASE)
 622:     except re.error:
 623:         rx = re.compile(re.escape(pattern), re.IGNORECASE)
 624:     hits: list[dict] = []
 625:     base = Path(root)
 626:     base_resolved = base.resolve()
 627:     ignores = load_bugfixignore(base)
 628:     for path in base.rglob("*"):
 629:         if len(hits) >= limit:
 630:             break
 631:         if not path.is_file():
 632:             continue
 633:         # Only skip directories that are actually *below* root: SKIP_DIRS
 634:         # must not match ancestors of the repo itself.
 635:         parts = path.relative_to(base).parts
 636:         if any(part in SKIP_DIRS for part in parts):
 637:             continue
 638:         if ignores and any(_matches_ignore(part, ignores) for part in parts):
 639:             continue
 640:         # Refuse symlinks that point outside the repository.
 641:         resolved = path.resolve()
 642:         if base_resolved != resolved and base_resolved not in resolved.parents:
 643:             continue
 644:         if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".fbx", ".wav", ".mp3", ".zip"}:
 645:             continue
 646:         try:
 647:             if path.stat().st_size > MAX_GREP_BYTES:
 648:                 continue
 649:             text = read_text(path, limit=MAX_GREP_BYTES)
 650:         except OSError:
 651:             continue
 652:         for lineno, line in enumerate(text.splitlines(), 1):
 653:             if rx.search(line):
 654:                 hits.append(
 655:                     {
 656:                         "file": str(path.relative_to(base)),
 657:                         "line": lineno,
 658:                         "text": line.strip()[:200],
 659:                     }
 660:                 )
 661:                 if len(hits) >= limit:
 662:                     break
 663:     return hits
 664: 
 665: 
 666: def extract_keywords(text: str, limit: int = 6) -> list[str]:
 667:     """Pull identifier-ish tokens out of a bug description for grep."""
 668:     tokens = re.findall(r"[A-Za-z_][A-Za-z0-9_]{2,}", text or "")
 669:     stop = {"the", "and", "for", "with", "that", "this", "from", "when", "error", "exception"}
 670:     seen: list[str] = []
 671:     for token in tokens:
 672:         low = token.lower()
 673:         if low in stop or low in seen:
 674:             continue
 675:         seen.append(low)
 676:         if len(seen) >= limit:
 677:             break
 678:     return seen
===== src/bugfix_loop/runner.py
   1: """Thread persistence and the high-level task runner.
   2: 
   3: A *thread* is one bug-fix run.  Its full state lives in
   4: ``<home>/.bugfix-loop/threads/<thread_id>/state.json``; that file is the
   5: cross-process checkpoint shared by ``run`` / ``resume`` / ``inspect``, which
   6: is what lets human approval live in the CLI instead of a graph interrupt.
   7: """
   8: 
   9: from __future__ import annotations
  10: 
  11: import hashlib
  12: import json
  13: import math
  14: import os
  15: import re
  16: import shutil
  17: import stat
  18: import sys
  19: import tempfile
  20: import threading
  21: import time
  22: import uuid
  23: from contextlib import ExitStack, contextmanager
  24: from pathlib import Path
  25: 
  26: from .graph import build_graph
  27: from .llm import get_llm
  28: from .nodes import DEFAULT_MAX_ATTEMPTS
  29: from .tools import (
  30:     check_rel_path,
  31:     parse_patch,
  32:     patch_real_path,
  33:     patch_unavailable_reason,
  34:     repo_sandbox,
  35:     run_cmd,
  36:     safe_repo_path,
  37: )
  38: 
  39: THREADS_DIRNAME = ".bugfix-loop"
  40: 
  41: #: Version of the on-disk ``state.json`` schema.  Threads written before the
  42: #: field existed are treated as version 1.  Bump this whenever a persisted
  43: #: field changes shape and register a migration step below.
  44: STATE_SCHEMA_VERSION = 1
  45: 
  46: #: Migration steps keyed by the version they upgrade *from* (v -> v + 1).
  47: _STATE_MIGRATIONS: dict[int, object] = {}
  48: 
  49: #: thread ids become directory names: path-safe characters only, no ``..``.
  50: THREAD_ID_RE = re.compile(r"[A-Za-z0-9._-]+")
  51: THREAD_ID_MAX_LEN = 60
  52: 
  53: #: Lock file living next to ``state.json``; never part of the thread payload.
  54: LOCK_FILENAME = ".lock"
  55: 
  56: #: Default upper bound (seconds) for waiting on a thread lock.
  57: DEFAULT_THREAD_LOCK_TIMEOUT = 10.0
  58: 
  59: #: Upper bound for the in-process mutex wait (see ``file_lock``): keeps huge
  60: #: finite timeouts from overflowing ``threading.Lock.acquire``.
  61: _MAX_MUTEX_WAIT = 3600.0
  62: 
  63: #: Fields surfaced to CLI consumers; everything else stays in state.json.
  64: _RESULT_FIELDS = (
  65:     "status",
  66:     "thread_id",
  67:     "attempts",
  68:     "verify_ok",
  69:     "category",
  70:     "severity",
  71:     "review_verdict",
  72:     "patch_files",
  73:     "report",
  74:     "artifacts",
  75: )
  76: 
  77: #: Task fields that must be strings when present.
  78: _STR_TASK_FIELDS = ("bug", "repo", "test_cmd", "build_cmd", "adapter")
  79: 
  80: #: Optional project-level config (task fields always win over it).
  81: PROJECT_CONFIG_FILENAME = ".bugfix-loop.toml"
  82: 
  83: 
  84: # --------------------------------------------------------------------------- #
  85: # paths
  86: # --------------------------------------------------------------------------- #
  87: 
  88: def threads_root(home: str | Path) -> Path:
  89:     return Path(home).expanduser() / THREADS_DIRNAME / "threads"
  90: 
  91: 
  92: def validate_thread_id(thread_id: str) -> str:
  93:     """Reject thread ids that could escape the threads directory or overflow it."""
  94:     if (
  95:         not isinstance(thread_id, str)
  96:         or not THREAD_ID_RE.fullmatch(thread_id)
  97:         or ".." in thread_id
  98:     ):
  99:         raise ValueError(
 100:             f"invalid thread id: {thread_id!r} "
 101:             "(allowed: letters, digits, '.', '_', '-'; '..' is forbidden)"
 102:         )
 103:     if len(thread_id) > THREAD_ID_MAX_LEN:
 104:         raise ValueError(
 105:             f"invalid thread id: {len(thread_id)} characters exceeds the limit of "
 106:             f"{THREAD_ID_MAX_LEN}"
 107:         )
 108:     return thread_id
 109: 
 110: 
 111: def thread_dir(home: str | Path, thread_id: str) -> Path:
 112:     return threads_root(home) / validate_thread_id(thread_id)
 113: 
 114: 
 115: def state_path(home: str | Path, thread_id: str) -> Path:
 116:     return thread_dir(home, thread_id) / "state.json"
 117: 
 118: 
 119: def thread_lock_path(home: str | Path, thread_id: str) -> Path:
 120:     return thread_dir(home, thread_id) / LOCK_FILENAME
 121: 
 122: 
 123: # --------------------------------------------------------------------------- #
 124: # cross-process thread lock
 125: # --------------------------------------------------------------------------- #
 126: #
 127: # ``state.json`` writes are atomic, but every read-modify-write (resume, run)
 128: # still needs mutual exclusion.  The lock is an advisory OS lock on
 129: # ``<thread_dir>/.lock``: released automatically when the process dies, so a
 130: # crashed holder never leaves a stale lock behind.
 131: 
 132: if os.name == "nt":  # Windows branch: exercised by the windows-latest CI job
 133:     import msvcrt
 134: 
 135:     _LOCK_IMPL = "msvcrt"
 136: 
 137:     def _try_lock(fd: int) -> None:
 138:         os.lseek(fd, 0, os.SEEK_SET)
 139:         msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
 140: 
 141:     def _release_lock(fd: int) -> None:
 142:         os.lseek(fd, 0, os.SEEK_SET)
 143:         msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
 144: 
 145: else:
 146:     import fcntl
 147: 
 148:     _LOCK_IMPL = "fcntl"
 149: 
 150:     def _try_lock(fd: int) -> None:
 151:         fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
 152: 
 153:     def _release_lock(fd: int) -> None:
 154:         fcntl.flock(fd, fcntl.LOCK_UN)
 155: 
 156: 
 157: def _coerce_timeout(
 158:     value, default: float = DEFAULT_THREAD_LOCK_TIMEOUT
 159: ) -> float:
 160:     """Accept only finite, non-negative timeouts; anything else falls back."""
 161:     try:
 162:         number = float(value)
 163:     except (TypeError, ValueError):
 164:         return default
 165:     return number if math.isfinite(number) and number >= 0 else default
 166: 
 167: 
 168: def _thread_lock_timeout() -> float:
 169:     raw = os.environ.get("BUGFIX_THREAD_LOCK_TIMEOUT", "").strip()
 170:     return _coerce_timeout(raw or None, DEFAULT_THREAD_LOCK_TIMEOUT)
 171: 
 172: 
 173: #: Per-path mutexes serialising threads of *this* process.  OS advisory locks
 174: #: alone are not a reliable intra-process mutex: ``flock`` is per open file
 175: #: description and Windows ``msvcrt`` byte-range locks are granted per handle,
 176: #: so two threads opening the same lock file can both believe they hold it.
 177: #: Keys are normalised paths; the dict is bounded by the number of distinct
 178: #: lock files a process ever touches.
 179: _process_locks: dict[str, threading.Lock] = {}
 180: _process_locks_guard = threading.Lock()
 181: 
 182: 
 183: def _process_lock_for(path: Path) -> threading.Lock:
 184:     """One mutex per lock-file path (case-insensitive on Windows)."""
 185:     key = os.path.normcase(os.path.abspath(os.fspath(path)))
 186:     with _process_locks_guard:
 187:         lock = _process_locks.get(key)
 188:         if lock is None:
 189:             lock = _process_locks[key] = threading.Lock()
 190:         return lock
 191: 
 192: 
 193: def _same_inode(fd: int, path: Path) -> bool:
 194:     """True when the open ``fd`` still refers to the file at ``path``."""
 195:     try:
 196:         on_disk = os.stat(path)
 197:     except FileNotFoundError:
 198:         return False
 199:     held = os.fstat(fd)
 200:     return (on_disk.st_dev, on_disk.st_ino) == (held.st_dev, held.st_ino)
 201: 
 202: 
 203: def _acquire_lock(path: Path, *, timeout: float) -> int:
 204:     """Open and lock ``path``, retrying across concurrent directory cleanup.
 205: 
 206:     The parent directory is (re)created on every attempt: an empty-thread
 207:     cleanup may remove it between our ``mkdir`` and ``os.open``, or even
 208:     between ``os.mkdir``'s ``EEXIST`` and pathlib's ``is_dir()`` confirmation
 209:     (which surfaces as ``FileExistsError``).  Both races are retried within
 210:     the same finite deadline instead of leaking a non-deadline exception; a
 211:     lock file unlinked while we waited is detected by the inode re-check.
 212:     """
 213:     deadline = time.monotonic() + timeout
 214:     delay = 0.01
 215:     while True:
 216:         try:
 217:             path.parent.mkdir(parents=True, exist_ok=True)
 218:             fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
 219:         except (FileNotFoundError, FileExistsError):
 220:             remaining = deadline - time.monotonic()
 221:             if remaining <= 0:
 222:                 raise TimeoutError(
 223:                     f"timed out after {timeout:g}s waiting for the file lock: {path}"
 224:                 ) from None
 225:             time.sleep(min(delay, remaining))
 226:             delay = min(0.2, delay * 2)
 227:             continue
 228:         try:
 229:             while True:
 230:                 try:
 231:                     _try_lock(fd)
 232:                     break
 233:                 except OSError:
 234:                     remaining = deadline - time.monotonic()
 235:                     if remaining <= 0:
 236:                         raise TimeoutError(
 237:                             f"timed out after {timeout:g}s waiting for the file "
 238:                             f"lock: {path}"
 239:                         ) from None
 240:                     time.sleep(min(delay, remaining))
 241:                     delay = min(0.2, delay * 2)
 242:             if _same_inode(fd, path):
 243:                 return fd
 244:         except BaseException:
 245:             os.close(fd)
 246:             raise
 247:         # The lock file was removed while we waited (empty-thread cleanup):
 248:         # retry on whatever now lives at the path instead of a stale inode.
 249:         _release_lock(fd)
 250:         os.close(fd)
 251:         if time.monotonic() >= deadline:
 252:             raise TimeoutError(
 253:                 f"timed out after {timeout:g}s waiting for the file lock: {path}"
 254:             )
 255: 
 256: 
 257: @contextmanager
 258: def file_lock(path: str | Path, *, timeout: float = DEFAULT_THREAD_LOCK_TIMEOUT):
 259:     """Hold an exclusive advisory lock on ``path`` for the duration of the block.
 260: 
 261:     Takes a process-wide mutex for the path first (OS locks do not reliably
 262:     exclude threads of one process, see ``_process_lock_for``), then polls a
 263:     non-blocking OS lock (``fcntl.flock`` on POSIX, ``msvcrt.locking`` on
 264:     Windows).  Raises ``TimeoutError`` once ``timeout`` seconds elapse.
 265:     """
 266:     path = Path(path)
 267:     timeout = _coerce_timeout(timeout, DEFAULT_THREAD_LOCK_TIMEOUT)
 268:     deadline = time.monotonic() + timeout
 269:     mutex = _process_lock_for(path)
 270:     # The mutex only spans a short critical section, and Lock.acquire()
 271:     # overflows on huge finite timeouts (it converts them to a platform
 272:     # timestamp), so the wait is clamped instead of unbounded.
 273:     if not mutex.acquire(timeout=min(timeout, _MAX_MUTEX_WAIT)):
 274:         raise TimeoutError(
 275:             f"timed out after {timeout:g}s waiting for the file lock: {path}"
 276:         )
 277:     try:
 278:         fd = _acquire_lock(path, timeout=max(0.0, deadline - time.monotonic()))
 279:         try:
 280:             yield path
 281:         finally:
 282:             _release_lock(fd)
 283:             os.close(fd)
 284:     finally:
 285:         mutex.release()
 286: 
 287: 
 288: def _remove_unused_thread_dir(lock_path: Path) -> None:
 289:     """Drop ``<thread_dir>/.lock`` + the dir when no state was ever written.
 290: 
 291:     Runs while the lock is still held: waiters notice the unlinked inode and
 292:     retry on the fresh path (see ``_acquire_lock``), so the lock cannot split
 293:     into two independent inodes.  Best effort: on Windows an open lock file
 294:     cannot be deleted.
 295:     """
 296:     directory = lock_path.parent
 297:     try:
 298:         if (directory / "state.json").exists():
 299:             return
 300:         if any(child.name != LOCK_FILENAME for child in directory.iterdir()):
 301:             return
 302:         try:
 303:             lock_path.unlink()
 304:         except OSError:
 305:             return
 306:         directory.rmdir()
 307:     except OSError:
 308:         pass
 309: 
 310: 
 311: @contextmanager
 312: def thread_lock(
 313:     home: str | Path,
 314:     thread_id: str,
 315:     *,
 316:     timeout: float | None = None,
 317:     cleanup_if_unused: bool = False,
 318: ):
 319:     """Serialise read-modify-write access to one thread's state.
 320: 
 321:     ``timeout`` defaults to ``BUGFIX_THREAD_LOCK_TIMEOUT`` (seconds, default 10);
 322:     non-finite or negative values fall back to the default.  With
 323:     ``cleanup_if_unused`` the thread directory is removed again when the block
 324:     ends without a ``state.json`` (so probing a missing thread leaves no
 325:     ``<thread_id>/.lock`` behind).
 326:     """
 327:     thread_id = validate_thread_id(thread_id)
 328:     lock_timeout = (
 329:         _thread_lock_timeout()
 330:         if timeout is None
 331:         else _coerce_timeout(timeout, DEFAULT_THREAD_LOCK_TIMEOUT)
 332:     )
 333:     path = thread_lock_path(home, thread_id)
 334:     with ExitStack() as stack:
 335:         try:
 336:             stack.enter_context(file_lock(path, timeout=lock_timeout))
 337:         except TimeoutError as exc:
 338:             raise TimeoutError(
 339:                 f"timed out after {lock_timeout:g}s waiting for thread "
 340:                 f"{thread_id!r} lock: {path}"
 341:             ) from exc
 342:         try:
 343:             yield path
 344:         finally:
 345:             if cleanup_if_unused:
 346:                 _remove_unused_thread_dir(path)
 347: 
 348: 
 349: # --------------------------------------------------------------------------- #
 350: # task input / thread ids
 351: # --------------------------------------------------------------------------- #
 352: 
 353: def _check_task_types(data: dict) -> None:
 354:     """Validate field types so a malformed task fails loudly, not mid-graph."""
 355:     for key in _STR_TASK_FIELDS:
 356:         if key in data and not isinstance(data[key], str):
 357:             raise ValueError(
 358:                 f"task field {key!r} must be a string, got {type(data[key]).__name__}"
 359:             )
 360:     max_attempts = data.get("max_attempts")
 361:     if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
 362:         raise ValueError(
 363:             f"task field 'max_attempts' must be an int >= 1, got {max_attempts!r}"
 364:         )
 365:     if not isinstance(data.get("allow_write"), bool):
 366:         raise ValueError(
 367:             f"task field 'allow_write' must be a bool, got {data.get('allow_write')!r}"
 368:         )
 369:     for key in ("test_timeout", "repeat"):
 370:         if key in data:
 371:             value = data[key]
 372:             if isinstance(value, bool) or not isinstance(value, int) or value < 1:
 373:                 raise ValueError(f"task field {key!r} must be an int >= 1, got {value!r}")
 374:     for key in ("ignore", "artifact_globs"):
 375:         value = data.get(key)
 376:         if value is not None and (
 377:             not isinstance(value, list)
 378:             or not all(isinstance(item, str) for item in value)
 379:         ):
 380:             raise ValueError(
 381:                 f"task field {key!r} must be a list of strings, got {value!r}"
 382:             )
 383: 
 384: 
 385: def load_project_config(repo: str | Path) -> dict:
 386:     """Read ``<repo>/.bugfix-loop.toml`` into task-field-shaped defaults.
 387: 
 388:     Recognised keys (all optional)::
 389: 
 390:         [test]
 391:         timeout = 600        # -> test_timeout
 392:         repeat = 3           # -> repeat
 393:         adapter = "shell"    # -> adapter
 394:         ignore = ["Library", "Temp"]  # -> ignore
 395: 
 396:     Task fields always win over these defaults.  On Python 3.10 (no
 397:     ``tomllib``) the config is skipped with a stderr warning instead of
 398:     failing the run.
 399:     """
 400:     path = Path(repo).expanduser() / PROJECT_CONFIG_FILENAME
 401:     if not path.is_file():
 402:         return {}
 403:     try:
 404:         import tomllib
 405:     except ModuleNotFoundError:  # Python 3.10: no stdlib TOML parser
 406:         print(
 407:             f"bugfix-loop: warning: {PROJECT_CONFIG_FILENAME} ignored "
 408:             "(TOML config needs Python 3.11+)",
 409:             file=sys.stderr,
 410:         )
 411:         return {}
 412:     try:
 413:         data = tomllib.loads(path.read_text(encoding="utf-8"))
 414:     except (OSError, ValueError) as exc:
 415:         raise ValueError(f"cannot read {path}: {exc}") from exc
 416:     test = data.get("test") or {}
 417:     if not isinstance(test, dict):
 418:         raise ValueError(f"{path}: [test] must be a table")
 419:     config: dict = {}
 420:     for key, field in (("timeout", "test_timeout"), ("repeat", "repeat"), ("adapter", "adapter")):
 421:         if key in test:
 422:             config[field] = test[key]
 423:     if "ignore" in test:
 424:         config["ignore"] = test["ignore"]
 425:     return config
 426: 
 427: 
 428: def _apply_project_config(task: dict, config: dict) -> dict:
 429:     """Fill task fields from project config (explicit task fields win)."""
 430:     merged = dict(task)
 431:     for key, value in config.items():
 432:         merged.setdefault(key, value)
 433:     return merged
 434: 
 435: 
 436: def load_task(path: str | Path) -> dict:
 437:     """Read a task JSON file, fill defaults and validate field types.
 438: 
 439:     ``bug`` is only type-checked here; its *presence* is validated by the
 440:     intake node rather than here: an invalid task still opens a thread and
 441:     ends with ``status == "failed"`` (with the reason in ``log``) instead of
 442:     crashing.
 443:     """
 444:     path = Path(path)
 445:     data = json.loads(path.read_text(encoding="utf-8"))
 446:     if not isinstance(data, dict):
 447:         raise ValueError(f"task file must contain a JSON object: {path}")
 448:     data.setdefault("repo", ".")
 449:     data.setdefault("max_attempts", DEFAULT_MAX_ATTEMPTS)
 450:     data.setdefault("allow_write", False)
 451:     _check_task_types(data)
 452:     return data
 453: 
 454: 
 455: def _sanitize_component(value: str) -> str:
 456:     """Turn arbitrary text into one safe thread-id component."""
 457:     cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", value)
 458:     cleaned = re.sub(r"\.{2,}", "-", cleaned)  # '..' would read as a path escape
 459:     return cleaned[:THREAD_ID_MAX_LEN] or "task"
 460: 
 461: 
 462: def new_thread_id(task: dict) -> str:
 463:     base = _sanitize_component(str(task.get("task_id") or "task"))
 464:     stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
 465:     suffix = f"-{stamp}-{uuid.uuid4().hex[:8]}"
 466:     # Keep the whole id within THREAD_ID_MAX_LEN (the suffix is fixed-length).
 467:     return f"{base[: THREAD_ID_MAX_LEN - len(suffix)]}{suffix}"
 468: 
 469: 
 470: def _recursion_limit(state: dict) -> int:
 471:     """LangGraph counts super-steps; budget scales with the retry allowance."""
 472:     max_attempts = state.get("max_attempts") or DEFAULT_MAX_ATTEMPTS
 473:     return 16 + int(max_attempts) * 6
 474: 
 475: 
 476: # --------------------------------------------------------------------------- #
 477: # state persistence
 478: # --------------------------------------------------------------------------- #
 479: 
 480: def _json_safe(value) -> bool:
 481:     try:
 482:         json.dumps(value)
 483:     except (TypeError, ValueError):
 484:         return False
 485:     return True
 486: 
 487: 
 488: def save_state(home: str | Path, thread_id: str, state: dict) -> Path:
 489:     """Persist ``state`` atomically, minus private keys (e.g. ``_llm``)."""
 490:     clean = {}
 491:     for key, value in state.items():
 492:         if key.startswith("_"):
 493:             continue
 494:         if not _json_safe(value):
 495:             raise ValueError(f"state field {key!r} is not JSON-serialisable")
 496:         clean[key] = value
 497:     clean["schema_version"] = STATE_SCHEMA_VERSION
 498:     path = state_path(home, thread_id)
 499:     path.parent.mkdir(parents=True, exist_ok=True)
 500:     tmp = path.with_name(path.name + ".tmp")
 501:     with tmp.open("w", encoding="utf-8") as fh:
 502:         json.dump(clean, fh, ensure_ascii=False, indent=2)
 503:         fh.write("\n")
 504:     os.replace(tmp, path)
 505:     return path
 506: 
 507: 
 508: def _thread_not_found(home: str | Path, thread_id: str) -> FileNotFoundError:
 509:     path = state_path(home, thread_id)
 510:     return FileNotFoundError(
 511:         f"thread {thread_id!r} not found: {path} does not exist "
 512:         f"(threads live under {threads_root(home)})"
 513:     )
 514: 
 515: 
 516: def load_state(home: str | Path, thread_id: str) -> dict:
 517:     path = state_path(home, thread_id)
 518:     if not path.is_file():
 519:         raise _thread_not_found(home, thread_id)
 520:     state = json.loads(path.read_text(encoding="utf-8"))
 521:     if not isinstance(state, dict):
 522:         raise ValueError(f"thread {thread_id!r} state is not a JSON object: {path}")
 523:     return migrate_state(state, thread_id)
 524: 
 525: 
 526: def migrate_state(state: dict, thread_id: str = "?") -> dict:
 527:     """Upgrade ``state`` to :data:`STATE_SCHEMA_VERSION`, or refuse loudly.
 528: 
 529:     A missing version means a legacy thread (version 1).  Newer versions are
 530:     rejected instead of being silently misread, and every downgrade step must
 531:     exist in ``_STATE_MIGRATIONS``.
 532:     """
 533:     version = state.get("schema_version", 1)
 534:     if isinstance(version, bool) or not isinstance(version, int) or version < 1:
 535:         raise ValueError(
 536:             f"thread {thread_id!r} has an invalid schema_version: {version!r}"
 537:         )
 538:     if version > STATE_SCHEMA_VERSION:
 539:         raise ValueError(
 540:             f"thread {thread_id!r} was written by a newer bugfix-loop "
 541:             f"(schema_version={version}, this build supports up to "
 542:             f"{STATE_SCHEMA_VERSION}); upgrade the CLI to open it"
 543:         )
 544:     migrated = dict(state)
 545:     while version < STATE_SCHEMA_VERSION:
 546:         step = _STATE_MIGRATIONS.get(version)
 547:         if step is None:
 548:             raise ValueError(
 549:                 f"thread {thread_id!r} has schema_version={version} but no "
 550:                 f"migration step to {version + 1} is registered"
 551:             )
 552:         migrated = step(migrated)
 553:         version += 1
 554:     migrated["schema_version"] = STATE_SCHEMA_VERSION
 555:     return migrated
 556: 
 557: 
 558: # --------------------------------------------------------------------------- #
 559: # runner
 560: # --------------------------------------------------------------------------- #
 561: 
 562: def to_result(state: dict) -> dict:
 563:     return {field: state.get(field) for field in _RESULT_FIELDS}
 564: 
 565: 
 566: def _failed_snapshot(state: dict, exc: BaseException) -> dict:
 567:     """State persisted when the graph (or its setup) blows up mid-run."""
 568:     log = list(state.get("log") or [])
 569:     log.append(f"invoke_error: {type(exc).__name__}: {exc}")
 570:     return {**state, "status": "failed", "log": log}
 571: 
 572: 
 573: def _save_failure_snapshot(
 574:     home: str | Path, thread_id: str, state: dict, exc: BaseException
 575: ) -> None:
 576:     """Best-effort snapshot; a failing save must never mask the original error."""
 577:     try:
 578:         save_state(home, thread_id, _failed_snapshot(state, exc))
 579:     except Exception as save_exc:  # noqa: BLE001 - the original exception wins
 580:         print(
 581:             f"bugfix-loop: error: could not persist the failure snapshot for "
 582:             f"thread {thread_id!r}: {save_exc}",
 583:             file=sys.stderr,
 584:         )
 585: 
 586: 
 587: def run_task(
 588:     task_path: str | Path,
 589:     home: str | Path = ".",
 590:     thread_id: str | None = None,
 591:     auto_approve: bool = False,
 592:     max_attempts: int | None = None,
 593:     llm=None,
 594: ) -> dict:
 595:     """Run one task to a terminal state (or the human gate) and persist it."""
 596:     task = load_task(task_path)
 597:     task = _apply_project_config(task, load_project_config(task.get("repo") or "."))
 598:     _check_task_types(task)
 599:     if max_attempts is not None:
 600:         if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
 601:             raise ValueError(f"max_attempts must be an int >= 1, got {max_attempts!r}")
 602:         task["max_attempts"] = max_attempts
 603:     thread_id = validate_thread_id(thread_id or new_thread_id(task))
 604:     artifacts_dir = thread_dir(home, thread_id)
 605:     with thread_lock(home, thread_id):
 606:         # ``.lock`` itself lives in this directory and must not count as payload.
 607:         if artifacts_dir.exists() and any(
 608:             child.name != LOCK_FILENAME for child in artifacts_dir.iterdir()
 609:         ):
 610:             raise ValueError(
 611:                 f"thread directory already exists and is not empty: {artifacts_dir}; "
 612:                 "pick another thread id"
 613:             )
 614:         artifacts_dir.mkdir(parents=True, exist_ok=True)
 615: 
 616:         state = {
 617:             **task,
 618:             "phase": "fix",
 619:             "attempts": 0,
 620:             "thread_id": thread_id,
 621:             "artifacts_dir": str(artifacts_dir),
 622:             "artifacts": [],
 623:             "log": [],
 624:         }
 625:         # Checkpoint the thread before the graph runs so a crash mid-invoke
 626:         # still leaves something on disk (overwritten by the failure snapshot).
 627:         save_state(home, thread_id, state)
 628: 
 629:         config = {"recursion_limit": _recursion_limit(state)}
 630:         try:
 631:             graph = build_graph(llm or get_llm())
 632:             result = graph.invoke(state, config=config)
 633:             if auto_approve and result.get("status") == "awaiting_approval":
 634:                 result = graph.invoke({**result, "phase": "finalize"}, config=config)
 635:         except Exception as exc:
 636:             # The snapshot save happens while the thread lock is still held.
 637:             _save_failure_snapshot(home, thread_id, state, exc)
 638:             raise
 639: 
 640:         save_state(home, thread_id, result)
 641:     return to_result(result)
 642: 
 643: 
 644: def resume(
 645:     thread_id: str,
 646:     approved: bool,
 647:     reason: str = "",
 648:     home: str | Path = ".",
 649:     llm=None,
 650: ) -> dict:
 651:     """Human decision on a gated thread: approve 鈫?finalize, reject 鈫?rework."""
 652:     thread_id = validate_thread_id(thread_id)
 653:     # The existence decision lives inside the lock: a concurrent ``run`` may
 654:     # still be initialising this thread (lock held, state not yet written).
 655:     # ``cleanup_if_unused`` removes a freshly created empty thread dir again
 656:     # when there turns out to be no state to resume.
 657:     with thread_lock(home, thread_id, cleanup_if_unused=True):
 658:         state = load_state(home, thread_id)
 659:         if state.get("status") != "awaiting_approval":
 660:             raise ValueError(
 661:                 f"thread {thread_id!r} is not awaiting approval "
 662:                 f"(status={state.get('status')!r}); nothing to resume"
 663:             )
 664:         # Never trust the persisted path: it may come from another machine/home.
 665:         state["artifacts_dir"] = str(thread_dir(home, thread_id))
 666:         if approved:
 667:             state["phase"] = "finalize"
 668:         else:
 669:             state["phase"] = "rework"
 670:             state["attempts"] = int(state.get("attempts", 0)) + 1
 671:             state["reject_reason"] = reason
 672:             state["verify_ok"] = False
 673:             state["review_verdict"] = ""
 674:             state["review_notes"] = ""
 675:             note = f"rejected by reviewer: {reason}" if reason else "rejected by reviewer"
 676:             previous = str(state.get("verify_output") or "")
 677:             state["verify_output"] = f"{previous}\n{note}".strip()
 678:             # Append-only audit trail; ``reject_reason`` only keeps the latest.
 679:             state["log"] = [*(state.get("log") or []), f"resume: {note}"]
 680: 
 681:         config = {"recursion_limit": _recursion_limit(state)}
 682:         try:
 683:             graph = build_graph(llm or get_llm())
 684:             result = graph.invoke(state, config=config)
 685:         except Exception as exc:
 686:             _save_failure_snapshot(home, thread_id, state, exc)
 687:             raise
 688: 
 689:         save_state(home, thread_id, result)
 690:     return to_result(result)
 691: 
 692: 
 693: def inspect(thread_id: str, home: str | Path = ".") -> dict:
 694:     """Compact thread summary (status + last 10 log lines)."""
 695:     thread_id = validate_thread_id(thread_id)
 696:     state = load_state(home, thread_id)
 697:     log = state.get("log") or []
 698:     return {
 699:         "thread_id": thread_id,
 700:         "status": state.get("status"),
 701:         "attempts": state.get("attempts"),
 702:         "category": state.get("category"),
 703:         "review_verdict": state.get("review_verdict"),
 704:         "report": state.get("report"),
 705:         "artifacts": state.get("artifacts"),
 706:         "artifact_manifest": state.get("artifact_manifest") or [],
 707:         "log": log[-10:],
 708:     }
 709: 
 710: 
 711: # --------------------------------------------------------------------------- #
 712: # patch application (apply subcommand)
 713: # --------------------------------------------------------------------------- #
 714: #
 715: # Applying a patch writes the repository, so it needs two locks: the thread
 716: # lock (state is read-modify-written) and a repo-scoped lock shared by every
 717: # thread that targets the same repository.  Lock order is always
 718: # thread -> repo in every entry point, never the reverse.
 719: 
 720: #: Directory (under ``<home>/.bugfix-loop``) holding repo-scoped lock files.
 721: LOCKS_DIRNAME = "locks"
 722: 
 723: #: Directory (under a thread dir) holding per-apply manifests and backups.
 724: BACKUP_DIRNAME = "backup"
 725: 
 726: #: Git file modes this project is willing to materialise.
 727: _MODE_TO_CHMOD = {"100644": 0o644, "100755": 0o755}
 728: 
 729: #: Patch categories the apply command refuses (anything but modify / create).
 730: _UNSUPPORTED_KINDS = ("delete", "rename", "copy", "mode", "binary")
 731: 
 732: 
 733: def repo_lock_path(home: str | Path, repo: str | Path) -> Path:
 734:     """Lock file serialising apply/revert across threads on one repository."""
 735:     resolved = str(Path(repo).expanduser().resolve())
 736:     digest = hashlib.sha256(resolved.encode("utf-8")).hexdigest()[:16]
 737:     return Path(home).expanduser() / THREADS_DIRNAME / LOCKS_DIRNAME / f"repo-{digest}.lock"
 738: 
 739: 
 740: def _sha256_file(path: Path) -> str:
 741:     digest = hashlib.sha256()
 742:     with path.open("rb") as fh:
 743:         for chunk in iter(lambda: fh.read(65536), b""):
 744:             digest.update(chunk)
 745:     return digest.hexdigest()
 746: 
 747: 
 748: def _file_mode(path: Path) -> int:
 749:     return stat.S_IMODE(path.stat().st_mode)
 750: 
 751: 
 752: def _mode_matches(path: Path, mode: int) -> bool:
 753:     """True when ``path`` carries ``mode`` (on Windows: the read-only bit).
 754: 
 755:     Windows has no POSIX permission bits: ``chmod`` only toggles the
 756:     read-only flag and ``stat`` reports a synthetic mode (0o666 writable /
 757:     0o444 read-only).  Comparing full modes there would reject every write,
 758:     so only the one bit the platform actually stores is asserted.
 759:     """
 760:     actual = _file_mode(path)
 761:     if os.name == "nt":
 762:         return bool(actual & stat.S_IWRITE) == bool(mode & stat.S_IWRITE)
 763:     return actual == mode
 764: 
 765: 
 766: def _assert_no_symlink(repo: Path, rel: str) -> None:
 767:     """Refuse targets whose path (or any parent inside ``repo``) is a symlink.
 768: 
 769:     Checked segment by segment with ``lstat`` semantics: a link is refused no
 770:     matter where it points, because ``patch -p1`` would replace it with a
 771:     regular file and the manifest only models regular files / new files.
 772:     """
 773:     current = Path(repo)
 774:     for part in rel.split("/"):
 775:         current = current / part
 776:         if current.is_symlink():
 777:             raise ValueError(
 778:                 f"refusing to write through symlink: {rel} ({current} is a symlink)"
 779:             )
 780: 
 781: 
 782: def _entry_category(entry) -> str | None:
 783:     """Unsupported category name for one patch entry, or ``None`` if supported."""
 784:     if entry.kind in _UNSUPPORTED_KINDS:
 785:         return entry.kind
 786:     if entry.mode == "120000":
 787:         return "symlink"
 788:     if entry.mode == "160000":
 789:         return "submodule"
 790:     if entry.mode not in (None, "100644", "100755"):
 791:         return f"mode {entry.mode}"
 792:     return None
 793: 
 794: 
 795: def _validate_patch_for_apply(patch: str, declared) -> dict[str, tuple[str, str | None]]:
 796:     """Parse and fully validate the patch body before anything is written.
 797: 
 798:     Returns ``{relative path: (kind, git mode)}``.  Raises ``ValueError`` naming
 799:     the offending category and path, or listing both path sets when the
 800:     ``patch_files`` declaration does not match the patch body.
 801:     """
 802:     entries = parse_patch(patch)
 803:     if not entries:
 804:         raise ValueError("thread has no parseable patch")
 805:     parsed: dict[str, tuple[str, str | None]] = {}
 806:     for entry in entries:
 807:         label = entry.new_path or entry.old_path or "?"
 808:         category = _entry_category(entry)
 809:         if category:
 810:             raise ValueError(f"unsupported patch category {category!r}: {label}")
 811:         if entry.kind == "create":
 812:             if entry.old_path is not None:
 813:                 raise ValueError(
 814:                     f"malformed create entry (old end is not /dev/null): {label}"
 815:                 )
 816:             rel = patch_real_path(entry.new_path or "")
 817:         elif entry.kind == "modify":
 818:             if entry.old_path is None or entry.new_path is None:
 819:                 raise ValueError(f"malformed modify entry (missing old/new end): {label}")
 820:             old_rel = patch_real_path(entry.old_path)
 821:             new_rel = patch_real_path(entry.new_path)
 822:             if old_rel != new_rel:
 823:                 raise ValueError(
 824:                     f"unsupported patch category 'rename': {old_rel} -> {new_rel}"
 825:                 )
 826:             rel = new_rel
 827:         else:  # pragma: no cover - every kind is classified above
 828:             raise ValueError(f"unsupported patch category {entry.kind!r}: {label}")
 829:         parsed[check_rel_path(rel)] = (entry.kind, entry.mode)
 830: 
 831:     declared_set = {check_rel_path(rel) for rel in declared or []}
 832:     if set(parsed) != declared_set:
 833:         raise ValueError(
 834:             "patch_files declaration does not match the patch body: "
 835:             f"declared={sorted(declared_set)} parsed={sorted(parsed)}"
 836:         )
 837:     return parsed
 838: 
 839: 
 840: def _run_patch_cmd(cmd: str, repo: Path, patch: str) -> tuple[int, str]:
 841:     code, output = run_cmd(cmd, cwd=str(repo), input_text=patch)
 842:     return code, f"$ {cmd}\n{output}".rstrip()
 843: 
 844: 
 845: def _patch_commands(repo: Path) -> tuple[str, str, bool]:
 846:     """(check command, real command, is_git_worktree) for ``repo``."""
 847:     if (repo / ".git").exists():
 848:         return "git apply --check", "git apply", True
 849:     # -N (--forward) makes an already-applied patch a hard error instead of
 850:     # silently reversing it; the rest keeps rejects/backups out of the repo.
 851:     flags = "-N --batch --no-backup-if-mismatch --reject-file=-"
 852:     return f"patch --dry-run -p1 {flags}", f"patch -p1 {flags}", False
 853: 
 854: 
 855: def _tree_snapshot(root: Path) -> dict[str, tuple]:
 856:     """Files and symlinks under ``root`` keyed by posix relative path."""
 857:     snapshot: dict[str, tuple] = {}
 858:     for path in sorted(Path(root).rglob("*")):
 859:         rel = path.relative_to(root).as_posix()
 860:         if path.is_symlink():
 861:             snapshot[rel] = ("link", os.readlink(path))
 862:         elif path.is_file():
 863:             snapshot[rel] = ("file", _sha256_file(path), _file_mode(path))
 864:     return snapshot
 865: 
 866: 
 867: def _backend_targets(repo: Path, patch: str, parsed: dict, real_cmd: str) -> set[str]:
 868:     """Paths the *backend* actually changes, measured by applying in a copy.
 869: 
 870:     The parser never certifies itself: the patch is applied with the real
 871:     command inside a throw-away copy and the before/after snapshot diff must
 872:     equal the parsed target set.  Any mismatch (or an apply failure there) is
 873:     a hard error before the real repository is touched.
 874:     """
 875:     with repo_sandbox(repo) as sandbox:
 876:         for rel in parsed:
 877:             (sandbox / rel).parent.mkdir(parents=True, exist_ok=True)
 878:         before = _tree_snapshot(sandbox)
 879:         code, output = run_cmd(real_cmd, cwd=str(sandbox), input_text=patch)
 880:         if code != 0:
 881:             raise ValueError(
 882:                 f"patch does not apply in the validation copy (exit {code}):\n{output}"
 883:             )
 884:         after = _tree_snapshot(sandbox)
 885:     changed = {
 886:         rel for rel in set(before) | set(after) if before.get(rel) != after.get(rel)
 887:     }
 888:     if changed != set(parsed):
 889:         raise ValueError(
 890:             "patch target mismatch between parser and backend: "
 891:             f"parsed={sorted(parsed)} backend={sorted(changed)}"
 892:         )
 893:     return changed
 894: 
 895: 
 896: def _verify_backup(backup: Path, item: dict) -> None:
 897:     """A backup must match the manifest before it is trusted for a restore."""
 898:     if not backup.is_file():
 899:         raise ValueError(f"backup missing: {backup}")
 900:     digest = _sha256_file(backup)
 901:     if digest != item["sha256"]:
 902:         raise ValueError(
 903:             f"backup corrupted (sha256 mismatch): {backup} "
 904:             f"(expected {item['sha256']}, got {digest})"
 905:         )
 906:     if _file_mode(backup) != int(item["mode"]):
 907:         raise ValueError(
 908:             f"backup corrupted (mode mismatch): {backup} "
 909:             f"(expected {oct(int(item['mode']))}, got {oct(_file_mode(backup))})"
 910:         )
 911: 
 912: 
 913: def _manifest_item(repo: Path, rel: str) -> dict:
 914:     """Snapshot one target before writing (type, sha256, mode, backup path)."""
 915:     target = repo / rel
 916:     if target.is_symlink() or (target.exists() and not target.is_file()):
 917:         raise ValueError(f"unsupported target type (not a regular file): {rel}")
 918:     missing_dirs = []
 919:     parent = Path(rel).parent
 920:     while str(parent) not in ("", "."):
 921:         if not (repo / parent).exists():
 922:             missing_dirs.append(parent.as_posix())
 923:         parent = parent.parent
 924:     created_dirs = sorted(missing_dirs, key=lambda p: (p.count("/"), p))
 925:     if target.is_file():
 926:         return {
 927:             "path": rel,
 928:             "existed_before": True,
 929:             "type": "regular",
 930:             "sha256": _sha256_file(target),
 931:             "backup": f"files/{rel}",
 932:             "mode": _file_mode(target),
 933:             "created_dirs": [],
 934:         }
 935:     return {
 936:         "path": rel,
 937:         "existed_before": False,
 938:         "type": "new",
 939:         "sha256": None,
 940:         "backup": None,
 941:         "mode": None,
 942:         "created_dirs": created_dirs,
 943:     }
 944: 
 945: 
 946: def _precheck_backups(backup_dir: Path, items: list[dict]) -> list[str]:
 947:     """Verify *every* backup before any target is touched (all-or-nothing).
 948: 
 949:     A rollback/revert that restored the first file and only then noticed a
 950:     corrupt second backup would leave a half-restored repository, so the whole
 951:     batch is checked up front; any error means nothing is written at all.
 952:     """
 953:     errors: list[str] = []
 954:     for item in items:
 955:         if not item.get("existed_before"):
 956:             continue
 957:         try:
 958:             _verify_backup(backup_dir / item["backup"], item)
 959:         except (OSError, ValueError) as exc:
 960:             errors.append(f"{item['path']}: {exc}")
 961:     return errors
 962: 
 963: 
 964: def _rollback(repo: Path, backup_dir: Path, items: list[dict]) -> list[str]:
 965:     """Undo a partial apply in reverse manifest order; returns error strings."""
 966:     bad_backups = _precheck_backups(backup_dir, items)
 967:     if bad_backups:
 968:         return bad_backups
 969:     errors: list[str] = []
 970:     for item in reversed(items):
 971:         target = repo / item["path"]
 972:         try:
 973:             if item["existed_before"]:
 974:                 _restore_file(backup_dir / item["backup"], target, item)
 975:             else:
 976:                 if target.is_symlink() or target.exists():
 977:                     target.unlink()
 978:                 for directory in reversed(item.get("created_dirs") or []):
 979:                     try:
 980:                         (repo / directory).rmdir()
 981:                     except OSError:
 982:                         pass
 983:         except (OSError, ValueError) as exc:
 984:             errors.append(f"{item['path']}: {exc}")
 985:     return errors
 986: 
 987: 
 988: def _restore_file(backup: Path, target: Path, item: dict) -> None:
 989:     """Restore one file from its backup without ever writing unverified bytes.
 990: 
 991:     The backup is verified *before* the target is touched; the restored
 992:     content is staged in a uniquely named sibling file (``mkstemp`` creates it
 993:     exclusively, so an existing user file can never be overwritten), hash/mode
 994:     checked, and only then atomically replaces the target.
 995:     """
 996:     _verify_backup(backup, item)
 997:     fd, tmp_name = tempfile.mkstemp(
 998:         prefix=f".{target.name}.bugfix-restore-", suffix=".tmp", dir=str(target.parent)
 999:     )
1000:     tmp = Path(tmp_name)
1001:     try:
1002:         with os.fdopen(fd, "wb") as out, backup.open("rb") as src:
1003:             shutil.copyfileobj(src, out)
1004:         os.chmod(tmp, int(item["mode"]))
1005:         if _sha256_file(tmp) != item["sha256"]:
1006:             raise OSError(f"restored content mismatch for {item['path']}")
1007:         if not _mode_matches(tmp, int(item["mode"])):
1008:             raise OSError(f"restored mode mismatch for {item['path']}")
1009:         os.replace(tmp, target)
1010:     except BaseException:
1011:         try:
1012:             tmp.unlink()
1013:         except OSError:
1014:             pass
1015:         raise
1016: 
1017: 
1018: def _revert_locked(
1019:     thread_id: str, home: str | Path, state: dict, repo: Path, dry_run: bool
1020: ) -> dict:
1021:     backup_raw = state.get("backup_dir")
1022:     if not backup_raw:
1023:         raise ValueError(f"thread {thread_id!r} has no backup manifest to revert from")
1024:     backup_dir = Path(backup_raw).expanduser().resolve()
1025:     # The persisted path is not trusted: it must stay under this thread's
1026:     # backup root (protects against a tampered state/manifest).
1027:     backup_root = (thread_dir(home, thread_id) / BACKUP_DIRNAME).resolve()
1028:     if backup_dir != backup_root and backup_root not in backup_dir.parents:
1029:         raise ValueError(
1030:             f"backup_dir escapes the thread backup root: {backup_dir} "
1031:             f"(expected under {backup_root})"
1032:         )
1033:     manifest_path = backup_dir / "manifest.json"
1034:     if not manifest_path.is_file():
1035:         raise ValueError(f"backup manifest not found: {manifest_path}")
1036:     manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
1037:     if Path(manifest.get("repo", "")).expanduser().resolve() != repo:
1038:         raise ValueError(
1039:             f"backup manifest belongs to another repository: {manifest.get('repo')!r}"
1040:         )
1041:     items = manifest.get("items") or []
1042:     files = [item["path"] for item in items]
1043:     backup_root = backup_dir.resolve()
1044:     for item in items:
1045:         rel = check_rel_path(item["path"])
1046:         safe_repo_path(str(repo), rel)
1047:         _assert_no_symlink(repo, rel)
1048:         if item.get("existed_before"):
1049:             backup = (backup_dir / item["backup"]).resolve()
1050:             if backup_root != backup and backup_root not in backup.parents:
1051:                 raise ValueError(
1052:                     f"backup path escapes the backup directory: {item['backup']!r}"
1053:                 )
1054: 
1055:     # All-or-nothing: a single corrupt backup aborts before any target write.
1056:     bad_backups = _precheck_backups(backup_dir, items)
1057:     if bad_backups:
1058:         raise ValueError(
1059:             "revert aborted before writing (bad backup): " + "; ".join(bad_backups)
1060:         )
1061: 
1062:     if dry_run:
1063:         return {
1064:             "thread_id": thread_id,
1065:             "applied": bool(state.get("applied")),
1066:             "dry_run": True,
1067:             "files": files,
1068:             "output": f"would restore {len(files)} path(s) from {backup_dir}",
1069:         }
1070: 
1071:     errors: list[str] = []
1072:     for item in reversed(items):
1073:         target = repo / item["path"]
1074:         try:
1075:             if item["existed_before"]:
1076:                 backup = backup_dir / item["backup"]
1077:                 if not backup.is_file():
1078:                     raise ValueError(f"missing backup file: {backup}")
1079:                 target.parent.mkdir(parents=True, exist_ok=True)
1080:                 _restore_file(backup, target, item)
1081:             else:
1082:                 if target.is_symlink() or target.exists():
1083:                     target.unlink()
1084:                 for directory in reversed(item.get("created_dirs") or []):
1085:                     try:
1086:                         (repo / directory).rmdir()
1087:                     except OSError:
1088:                         pass
1089:         except (OSError, ValueError) as exc:
1090:             errors.append(f"{item['path']}: {exc}")
1091:     if errors:
1092:         raise ValueError(f"revert failed: {'; '.join(errors)}")
1093: 
1094:     state = dict(state)
1095:     state["applied"] = False
1096:     state["applied_files"] = []
1097:     state["apply_output"] = f"revert: restored {len(files)} path(s) from {backup_dir}"
1098:     save_state(home, thread_id, state)
1099:     return {
1100:         "thread_id": thread_id,
1101:         "applied": False,
1102:         "dry_run": False,
1103:         "files": files,
1104:         "output": state["apply_output"],
1105:     }
1106: 
1107: 
1108: def _apply_locked(
1109:     thread_id: str,
1110:     home: str | Path,
1111:     state: dict,
1112:     repo: Path,
1113:     *,
1114:     dry_run: bool,
1115:     revert: bool,
1116: ) -> dict:
1117:     if state.get("status") != "done":
1118:         raise ValueError(
1119:             f"thread {thread_id!r} is not done (status={state.get('status')!r}); "
1120:             "only approved, finished threads can be applied"
1121:         )
1122:     if state.get("approved") is not True:
1123:         raise ValueError(
1124:             f"thread {thread_id!r} is not approved (approved={state.get('approved')!r})"
1125:         )
1126:     if not dry_run and state.get("allow_write") is not True:
1127:         raise ValueError(
1128:             f"allow_write is not enabled for thread {thread_id!r}; refusing to write"
1129:         )
1130:     if revert:
1131:         return _revert_locked(thread_id, home, state, repo, dry_run)
1132: 
1133:     patch = state.get("patch") or ""
1134:     if not patch.strip():
1135:         raise ValueError(f"thread {thread_id!r} has no patch to apply")
1136:     parsed = _validate_patch_for_apply(patch, state.get("patch_files"))
1137:     files = sorted(parsed)
1138:     for rel in files:
1139:         safe_repo_path(str(repo), rel)
1140:         _assert_no_symlink(repo, rel)
1141: 
1142:     check_cmd, real_cmd, is_git = _patch_commands(repo)
1143:     if not is_git:
1144:         patch_problem = patch_unavailable_reason()
1145:         if patch_problem:
1146:             raise ValueError(f"cannot apply patch: {patch_problem}")
1147:     code, output = _run_patch_cmd(check_cmd, repo, patch)
1148:     if code != 0:
1149:         raise ValueError(f"patch does not apply cleanly (dry run failed):\n{output}")
1150:     # The parser must agree with what the backend actually writes, measured
1151:     # by applying the patch in a throw-away copy (no self-certification).
1152:     _backend_targets(repo, patch, parsed, real_cmd)
1153:     if dry_run:
1154:         return {
1155:             "thread_id": thread_id,
1156:             "applied": bool(state.get("applied")),
1157:             "dry_run": True,
1158:             "files": files,
1159:             "output": output,
1160:         }
1161: 
1162:     apply_id = time.strftime("%Y%m%dT%H%M%S", time.gmtime()) + "-" + uuid.uuid4().hex[:8]
1163:     backup_dir = thread_dir(home, thread_id) / BACKUP_DIRNAME / apply_id
1164:     items = [_manifest_item(repo, rel) for rel in files]
1165:     manifest = {
1166:         "apply_id": apply_id,
1167:         "thread_id": thread_id,
1168:         "repo": str(repo),
1169:         "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
1170:         "items": items,
1171:     }
1172:     backup_dir.mkdir(parents=True, exist_ok=True)
1173:     (backup_dir / "manifest.json").write_text(
1174:         json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
1175:     )
1176:     # Phase 1: backups. The repository has not been written yet, so a bad
1177:     # backup aborts here without any restore attempt.
1178:     for item in items:
1179:         if not item["existed_before"]:
1180:             continue
1181:         destination = backup_dir / item["backup"]
1182:         destination.parent.mkdir(parents=True, exist_ok=True)
1183:         shutil.copy2(repo / item["path"], destination)
1184:         _verify_backup(destination, item)
1185: 
1186:     # Phase 2: repository writes; any failure is rolled back from the manifest.
1187:     try:
1188:         for item in items:
1189:             for directory in item["created_dirs"]:
1190:                 (repo / directory).mkdir(parents=True, exist_ok=True)
1191: 
1192:         code, real_output = _run_patch_cmd(real_cmd, repo, patch)
1193:         output = f"{output}\n{real_output}"
1194:         if code != 0:
1195:             raise ValueError(f"patch application failed (exit {code}):\n{real_output}")
1196: 
1197:         for rel, (kind, mode) in parsed.items():
1198:             if kind != "create" or mode not in _MODE_TO_CHMOD:
1199:                 continue
1200:             expected = _MODE_TO_CHMOD[mode]
1201:             target = repo / rel
1202:             os.chmod(target, expected)
1203:             if not _mode_matches(target, expected):
1204:                 raise ValueError(
1205:                     f"failed to set mode {oct(expected)} on {rel} "
1206:                     f"(got {oct(_file_mode(target))})"
1207:                 )
1208: 
1209:         state = dict(state)
1210:         state["applied"] = True
1211:         state["applied_files"] = files
1212:         state["apply_output"] = output
1213:         # Store the canonical path: callers (and error messages) resolve it
1214:         # later, and an 8.3 short name on Windows would never compare equal.
1215:         state["backup_dir"] = str(backup_dir.resolve())
1216:         save_state(home, thread_id, state)
1217:         return {
1218:             "thread_id": thread_id,
1219:             "applied": True,
1220:             "dry_run": False,
1221:             "files": files,
1222:             "output": output,
1223:         }
1224:     except BaseException as exc:
1225:         errors = _rollback(repo, backup_dir, items)
1226:         if errors:
1227:             raise ValueError(
1228:                 f"apply failed ({exc}) and rollback was incomplete: {'; '.join(errors)}"
1229:             ) from exc
1230:         raise
1231: 
1232: 
1233: def apply(
1234:     thread_id: str,
1235:     home: str | Path = ".",
1236:     dry_run: bool = True,
1237:     revert: bool = False,
1238: ) -> dict:
1239:     """Preview, write or revert an approved thread's patch.
1240: 
1241:     Locks are taken in the same order as every other entry point: the thread
1242:     lock first, then the repository lock (``repo_lock_path``).
1243:     """
1244:     thread_id = validate_thread_id(thread_id)
1245:     with thread_lock(home, thread_id, cleanup_if_unused=True):
1246:         state = load_state(home, thread_id)
1247:         repo_raw = state.get("repo")
1248:         if not repo_raw:
1249:             raise ValueError(f"thread {thread_id!r} has no repo path")
1250:         repo = Path(repo_raw).expanduser().resolve()
1251:         if not repo.is_dir():
1252:             raise ValueError(f"repository does not exist: {repo}")
1253:         with file_lock(repo_lock_path(home, repo), timeout=_thread_lock_timeout()):
1254:             return _apply_locked(
1255:                 thread_id, home, state, repo, dry_run=dry_run, revert=revert
1256:             )
===== tests/test_probe.py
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
  15: 
  16: sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
  17: 
  18: from bugfix_loop import dap, probe  # noqa: E402
  19: 
  20: 
  21: class FakeAdapter(probe.DebugAdapter):
  22:     name = "fake"
  23: 
  24:     def __init__(self, frames=(), scopes=(), variables=()):
  25:         self.frames = list(frames)
  26:         self.scopes = list(scopes)
  27:         self.variables = list(variables)
  28: 
  29:     def get_stack(self):
  30:         return self.frames
  31: 
  32:     def get_scopes(self, frame_id):
  33:         return self.scopes
  34: 
  35:     def get_variables(self, variables_reference):
  36:         return self.variables
  37: 
  38: 
  39: class ProbeDumpTests(unittest.TestCase):
  40:     def test_null_adapter_is_explicit(self):
  41:         adapter = probe.get_debug_adapter()
  42:         self.assertIsInstance(adapter, probe.NullDebugAdapter)
  43:         with self.assertRaises(probe.DebugAdapterError):
  44:             adapter.start(target="x")
  45: 
  46:     def test_registry(self):
  47:         probe.register_debug_adapter("fake-test", FakeAdapter)
  48:         try:
  49:             self.assertIsInstance(probe.get_debug_adapter("fake-test"), FakeAdapter)
  50:             self.assertIn("fake-test", probe.adapter_names())
  51:         finally:
  52:             probe._ADAPTERS.pop("fake-test", None)
  53:         with self.assertRaises(ValueError):
  54:             probe.get_debug_adapter("nope")
  55: 
  56:     def test_collect_dump_caps_and_marks_truncated(self):
  57:         frames = [
  58:             {"frame_id": i, "name": f"f{i}", "file": "a.py", "line": i}
  59:             for i in range(probe.MAX_FRAMES + 5)
  60:         ]
  61:         scopes = [{"name": "locals", "variables_reference": 1}]
  62:         variables = [
  63:             {"name": f"v{i}", "type": "int", "value": str(i)}
  64:             for i in range(probe.MAX_VARIABLES_PER_SCOPE + 5)
  65:         ]
  66:         dump = probe.collect_dump(
  67:             FakeAdapter(frames, scopes, variables),
  68:             target="game",
  69:             breakpoint={"file": "a.py", "line": 3},
  70:             stopped_reason="exception",
  71:         )
  72:         self.assertEqual(len(dump["stack"]), probe.MAX_FRAMES)
  73:         self.assertEqual(
  74:             len(dump["scopes"][0]["variables"]), probe.MAX_VARIABLES_PER_SCOPE
  75:         )
  76:         self.assertTrue(dump["truncated"])
  77:         probe.validate_dump(dump)
  78: 
  79:     def test_validate_dump_rejects_bad_shape(self):
  80:         good = probe.make_dump(
  81:             adapter="fake", target="t", breakpoint={}, stack=[], scopes=[]
  82:         )
  83:         probe.validate_dump(good)
  84:         mutators = {
  85:             "missing field": lambda d: d.pop("stack"),
  86:             "newer version": lambda d: d.update(schema_version=99),
  87:             "wrong type": lambda d: d.update(adapter=1),
  88:             "bool as int": lambda d: d.update(schema_version=True),
  89:             "int as bool": lambda d: d.update(truncated=1),
  90:             "bad frame": lambda d: d.update(stack=[{"name": "no-id"}]),
  91:             "bad scope": lambda d: d.update(scopes=[{"name": "x"}]),
  92:         }
  93:         for label, mutate in mutators.items():
  94:             with self.subTest(label):
  95:                 bad = json.loads(json.dumps(good))
  96:                 mutate(bad)
  97:                 with self.assertRaises(ValueError):
  98:                     probe.validate_dump(bad)
  99: 
 100:     def test_write_and_load_roundtrip(self):
 101:         with tempfile.TemporaryDirectory() as tmp:
 102:             first = probe.make_dump(
 103:                 adapter="fake", target="t", breakpoint={}, stack=[], scopes=[]
 104:             )
 105:             second = probe.make_dump(
 106:                 adapter="fake", target="t2", breakpoint={}, stack=[], scopes=[]
 107:             )
 108:             path = probe.write_dump(tmp, first)
 109:             probe.write_dump(tmp, second)
 110:             self.assertTrue(path.is_file())
 111:             loaded = probe.load_debug_dumps(tmp)
 112:             self.assertEqual([dump["target"] for dump in loaded], ["t", "t2"])
 113: 
 114:     def test_corrupt_dump_is_ignored(self):
 115:         with tempfile.TemporaryDirectory() as tmp:
 116:             directory = probe.debug_dir(tmp)
 117:             directory.mkdir(parents=True)
 118:             (directory / "dump-1.json").write_text("{not json", encoding="utf-8")
 119:             (directory / "dump-2.json").write_text(
 120:                 json.dumps({"schema_version": probe.DUMP_SCHEMA_VERSION}),
 121:                 encoding="utf-8",
 122:             )
 123:             self.assertEqual(probe.load_debug_dumps(tmp), [])
 124: 
 125:     def test_summarize_is_bounded_and_mentions_top_frame(self):
 126:         dump = probe.make_dump(
 127:             adapter="fake",
 128:             target="game.exe",
 129:             stopped_reason="exception",
 130:             breakpoint={"file": "a.py", "line": 3},
 131:             stack=[{"frame_id": 1, "name": "boom", "file": "a.py", "line": 3}],
 132:             scopes=[
 133:                 {
 134:                     "name": "locals",
 135:                     "variables": [{"name": "x", "type": "int", "value": "1"}],
 136:                 }
 137:             ],
 138:         )
 139:         text = probe.summarize_dump(dump, max_chars=120)
 140:         self.assertLessEqual(len(text), 120)
 141:         self.assertIn("boom", text)
 142: 
 143:     def test_debug_context_is_empty_without_dumps(self):
 144:         with tempfile.TemporaryDirectory() as tmp:
 145:             self.assertEqual(probe.debug_context(tmp), "")
 146: 
 147: 
 148: class DAPClientTests(unittest.TestCase):
 149:     def test_message_roundtrip(self):
 150:         payload = {"seq": 1, "type": "request", "command": "initialize"}
 151:         raw = dap.encode_message(payload)
 152:         self.assertTrue(raw.startswith(b"Content-Length: "))
 153:         self.assertEqual(dap.read_message(io.BytesIO(raw)), payload)
 154: 
 155:     def test_eof_and_malformed_frames(self):
 156:         self.assertIsNone(dap.read_message(io.BytesIO(b"")))
 157:         cases = {
 158:             "missing length": b"X: 1\r\n\r\n{}",
 159:             "bad length": b"Content-Length: nope\r\n\r\n{}",
 160:             "truncated body": b"Content-Length: 10\r\n\r\n{}",
 161:             "invalid json": b"Content-Length: 4\r\n\r\nnope",
 162:             "not an object": b"Content-Length: 2\r\n\r\n[]",
 163:         }
 164:         for label, raw in cases.items():
 165:             with self.subTest(label), self.assertRaises(dap.DAPError):
 166:                 dap.read_message(io.BytesIO(raw))
 167: 
 168:     def test_dap_adapter_session(self):
 169:         command = [
 170:             sys.executable,
 171:             str(Path(__file__).with_name("fake_dap_adapter.py")),
 172:         ]
 173:         adapter = probe.DAPDebugAdapter(command, timeout=10)
 174:         try:
 175:             adapter.start(target="game.py")
 176:             adapter.set_breakpoint(file="game.py", line=3)
 177:             stopped = adapter.continue_()
 178:             self.assertEqual(stopped["reason"], "breakpoint")
 179:             dump = probe.collect_dump(
 180:                 adapter,
 181:                 target="game.py",
 182:                 breakpoint={"file": "game.py", "line": 3},
 183:                 stopped_reason=stopped["reason"],
 184:             )
 185:             probe.validate_dump(dump)
 186:             self.assertEqual(dump["stack"][0]["name"], "boom")
 187:             self.assertEqual(dump["scopes"][0]["variables"][0]["value"], "42")
 188:             before = adapter.get_stack()[0]["line"]
 189:             stepped = adapter.step()
 190:             self.assertEqual(stepped["reason"], "step")
 191:             self.assertEqual(adapter.get_stack()[0]["line"], before + 1)
 192:         finally:
 193:             adapter.stop()
 194: 
 195: 
 196: class VscodeConfigTests(unittest.TestCase):
 197:     def test_creates_both_files(self):
 198:         with tempfile.TemporaryDirectory() as tmp:
 199:             paths = probe.write_vscode_configs(tmp, adapter="dap-python")
 200:             self.assertTrue(all(Path(path).is_file() for path in paths))
 201:             launch = json.loads(
 202:                 (Path(tmp) / ".vscode" / "launch.json").read_text(encoding="utf-8")
 203:             )
 204:             self.assertEqual(launch["version"], "0.2.0")
 205:             self.assertIn(
 206:                 "bugfix-loop: Python",
 207:                 [config["name"] for config in launch["configurations"]],
 208:             )
 209:             tasks = json.loads(
 210:                 (Path(tmp) / ".vscode" / "tasks.json").read_text(encoding="utf-8")
 211:             )
 212:             self.assertIn(
 213:                 "bugfix-loop: run task", [task["label"] for task in tasks["tasks"]]
 214:             )
 215:             self.assertTrue(
 216:                 any(item.get("id") == "bugfixTask" for item in tasks["inputs"])
 217:             )
 218: 
 219:     def test_merges_and_is_idempotent(self):
 220:         with tempfile.TemporaryDirectory() as tmp:
 221:             vscode = Path(tmp) / ".vscode"
 222:             vscode.mkdir()
 223:             (vscode / "launch.json").write_text(
 224:                 json.dumps(
 225:                     {"version": "0.2.0", "configurations": [{"name": "mine"}]}
 226:                 ),
 227:                 encoding="utf-8",
 228:             )
 229:             probe.write_vscode_configs(tmp)
 230:             probe.write_vscode_configs(tmp)
 231:             launch = json.loads((vscode / "launch.json").read_text(encoding="utf-8"))
 232:             names = [config["name"] for config in launch["configurations"]]
 233:             self.assertEqual(names[0], "mine")
 234:             self.assertEqual(len(names), len(set(names)))
 235:             tasks = json.loads((vscode / "tasks.json").read_text(encoding="utf-8"))
 236:             labels = [task["label"] for task in tasks["tasks"]]
 237:             self.assertEqual(len(labels), len(set(labels)))
 238: 
 239:     def test_invalid_existing_json_fails_loudly(self):
 240:         with tempfile.TemporaryDirectory() as tmp:
 241:             vscode = Path(tmp) / ".vscode"
 242:             vscode.mkdir()
 243:             (vscode / "launch.json").write_text("not json", encoding="utf-8")
 244:             with self.assertRaises(ValueError):
 245:                 probe.write_vscode_configs(tmp)
 246:             # The broken file is left untouched instead of being overwritten.
 247:             self.assertEqual(
 248:                 (vscode / "launch.json").read_text(encoding="utf-8"), "not json"
 249:             )
 250: 
 251: 
 252: if __name__ == "__main__":
 253:     unittest.main()
===== tests/test_uloop.py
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
  79:     def test_full_session(self):
  80:         adapter = self.adapter()
  81:         adapter.start(target="game")
  82:         adapter.set_breakpoint(file="Assets/Game.cs", line=3, condition="hp < 10")
  83:         stopped = adapter.continue_()
  84:         self.assertEqual(stopped["reason"], "pause-point")
  85: 
  86:         dump = probe.collect_dump(
  87:             adapter,
  88:             target="game",
  89:             breakpoint={"file": "Assets/Game.cs", "line": 3},
  90:             stopped_reason=stopped["reason"],
  91:         )
  92:         probe.validate_dump(dump)
  93:         self.assertEqual(dump["stack"][0]["name"], "Game.Boom () in E:\\\\proj\\\\game.cs:3")
  94:         self.assertEqual(dump["stack"][0]["line"], 3)
  95:         self.assertEqual(dump["scopes"][0]["name"], "watch")
  96:         self.assertEqual(
  97:             dump["scopes"][0]["variables"],
  98:             [{"name": "bugfix-watch-0", "type": "int", "value": "42"}],
  99:         )
 100: 
 101:         adapter.step()
 102:         executed = [" ".join(call) for call in self.calls()]
 103:         self.assertTrue(
 104:             any("enable-pause-point" in call and "--hit-when hp < 10" in call for call in executed),
 105:             executed,
 106:         )
 107:         self.assertTrue(any("control-play-mode --action Step" in call for call in executed))
 108:         self.assertTrue(all("--project-path E:/Proj/UnityGame" in call for call in executed))
 109: 
 110:     def test_step_before_pause_is_refused(self):
 111:         adapter = self.adapter(watches=())
 112:         adapter.start(target="game")
 113:         with self.assertRaises(probe.DebugAdapterError):
 114:             adapter.step()
 115: 
 116:     def test_exception_breakpoints_are_unsupported(self):
 117:         adapter = self.adapter()
 118:         adapter.start(target="game")
 119:         with self.assertRaises(probe.DebugAdapterError):
 120:             adapter.set_breakpoint(exception="uncaught")
 121: 
 122:     def test_no_watch_expressions_means_no_scope(self):
 123:         adapter = self.adapter(watches=())
 124:         adapter.start(target="game")
 125:         self.assertEqual(adapter.get_scopes(1), [])
 126:         self.assertEqual(adapter.get_variables(1), [])
 127: 
 128: 
 129: if __name__ == "__main__":
 130:     unittest.main()
===== tests/fake_dap_adapter.py
   1: """A tiny DAP adapter used by test_probe.py.
   2: 
   3: Speaks just enough Debug Adapter Protocol over stdio to exercise the client:
   4: initialize / launch|attach / setBreakpoints / setExceptionBreakpoints /
   5: configurationDone / continue|next|stepIn|stepOut / stackTrace / scopes /
   6: variables / disconnect.
   7: """
   8: 
   9: from __future__ import annotations
  10: 
  11: import json
  12: import sys
  13: 
  14: 
  15: def read_message(stream):
  16:     headers = {}
  17:     while True:
  18:         line = stream.readline()
  19:         if not line:
  20:             return None
  21:         if line in (b"\r\n", b"\n"):
  22:             break
  23:         name, _, value = line.decode("ascii").partition(":")
  24:         headers[name.strip().lower()] = value.strip()
  25:     size = int(headers["content-length"])
  26:     body = stream.read(size)
  27:     while len(body) < size:
  28:         chunk = stream.read(size - len(body))
  29:         if not chunk:
  30:             return None
  31:         body += chunk
  32:     return json.loads(body.decode("utf-8"))
  33: 
  34: 
  35: def send(payload):
  36:     body = json.dumps(payload).encode("utf-8")
  37:     sys.stdout.buffer.write(b"Content-Length: " + str(len(body)).encode() + b"\r\n\r\n" + body)
  38:     sys.stdout.buffer.flush()
  39: 
  40: 
  41: def main():
  42:     seq = 0
  43:     line = 3
  44:     while True:
  45:         message = read_message(sys.stdin.buffer)
  46:         if message is None:
  47:             return
  48:         command = message.get("command")
  49:         request_seq = message.get("seq")
  50: 
  51:         def respond(body=None, success=True):
  52:             nonlocal seq
  53:             seq += 1
  54:             payload = {
  55:                 "seq": seq,
  56:                 "type": "response",
  57:                 "request_seq": request_seq,
  58:                 "success": success,
  59:                 "command": command,
  60:             }
  61:             if body is not None:
  62:                 payload["body"] = body
  63:             send(payload)
  64: 
  65:         def event(name, body=None):
  66:             nonlocal seq
  67:             seq += 1
  68:             payload = {"seq": seq, "type": "event", "event": name}
  69:             if body is not None:
  70:                 payload["body"] = body
  71:             send(payload)
  72: 
  73:         if command == "initialize":
  74:             respond({"supportsConfigurationDoneRequest": True})
  75:         elif command in ("launch", "attach"):
  76:             respond()
  77:             event("initialized")
  78:         elif command == "setBreakpoints":
  79:             breakpoints = message.get("arguments", {}).get("breakpoints", [])
  80:             respond({"breakpoints": [{"verified": True, "line": bp.get("line")} for bp in breakpoints]})
  81:         elif command == "setExceptionBreakpoints":
  82:             respond()
  83:         elif command == "configurationDone":
  84:             respond()
  85:             event("stopped", {"reason": "breakpoint", "threadId": 1})
  86:         elif command in ("continue", "next", "stepIn", "stepOut"):
  87:             respond({"allThreadsContinued": True})
  88:             line += 1
  89:             event("stopped", {"reason": "step", "threadId": 1})
  90:         elif command == "stackTrace":
  91:             respond(
  92:                 {
  93:                     "stackFrames": [
  94:                         {"id": 1, "name": "boom", "source": {"path": "game.py"}, "line": line},
  95:                         {"id": 2, "name": "caller", "source": {"path": "main.py"}, "line": 10},
  96:                     ]
  97:                 }
  98:             )
  99:         elif command == "scopes":
 100:             respond({"scopes": [{"name": "Locals", "variablesReference": 100}]})
 101:         elif command == "variables":
 102:             respond({"variables": [{"name": "x", "type": "int", "value": "42"}]})
 103:         elif command == "disconnect":
 104:             respond()
 105:             return
 106:         else:
 107:             respond({}, success=False)
 108: 
 109: 
 110: if __name__ == "__main__":
 111:     main()
===== tests/fake_uloop.py
   1: """A tiny fake uloop CLI used by test_uloop.py.
   2: 
   3: Behaviour is controlled by environment variables:
   4: - FAKE_ULOOP_STATE: "ready" (default) or "notready"
   5: - FAKE_ULOOP_RECORD: file receiving one JSON array of argv per invocation
   6: """
   7: 
   8: from __future__ import annotations
   9: 
  10: import json
  11: import os
  12: import sys
  13: from pathlib import Path
  14: 
  15: args = sys.argv[1:]
  16: record = os.environ.get("FAKE_ULOOP_RECORD")
  17: if record:
  18:     with open(record, "a", encoding="utf-8") as fh:
  19:         fh.write(json.dumps(args) + "\n")
  20: 
  21: command = next((arg for arg in args if not arg.startswith("--")), "")
  22: 
  23: if command == "status":
  24:     ready = os.environ.get("FAKE_ULOOP_STATE", "ready") == "ready"
  25:     print(json.dumps({"State": "READY" if ready else "OFFLINE", "Ready": ready, "IsPlaying": False}))
  26: elif command == "enable-pause-point":
  27:     print(json.dumps({"Success": True}))
  28: elif command == "await-pause-point":
  29:     print(json.dumps({"Success": True, "Hits": [{"Line": 3}]}))
  30: elif command == "control-play-mode":
  31:     print(json.dumps({"Success": True}))
  32: elif command == "enable-watch":
  33:     print(json.dumps({"Success": True}))
  34: elif command == "get-watch-values":
  35:     print(json.dumps({"Values": [{"Id": "bugfix-watch-0", "Type": "int", "Value": "42"}]}))
  36: elif command == "execute-dynamic-code":
  37:     result = (
  38:         "  at Game.Boom () in E:\\\\proj\\\\game.cs:3\n"
  39:         "  at Game.Caller () in E:\\\\proj\\\\main.cs:10\n"
  40:     )
  41:     print(json.dumps({"Success": True, "Result": result}))
  42: else:
  43:     print(json.dumps({"Success": False, "Error": {"Message": "unknown command " + command}}))
  44:     sys.exit(1)

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$ranges = @(@('"'src/bugfix_loop/probe.py',120,430),@('src/bugfix_loop/uloop.py',1,320),@('src/bugfix_loop/dap.py',230,520),@('src/bugfix_loop/tools.py',1,95),@('src/bugfix_loop/tools.py',440,690),@('src/bugfix_loop/runner.py',330,560),@('src/bugfix_loop/runner.py',570,730)); foreach ("'$r in $ranges) { Write-Output "===== $($r[0]):$($r[1])-$($r[2])"; $lines=Get-Content -Encoding UTF8 $r[0]; for($i=$r[1]-1;$i -lt [Math]::Min($r[2],$lines.Length);$i++){ '"'{0,4}: {1}' -f ("'$i+1),$lines[$i] } }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 516ms:
===== src/bugfix_loop/probe.py:120-430
 120: # dump schema
 121: # --------------------------------------------------------------------------- #
 122: 
 123: def _bounded(value, limit: int = MAX_VALUE_CHARS) -> str:
 124:     text = "" if value is None else str(value)
 125:     return text[:limit]
 126: 
 127: 
 128: def make_dump(
 129:     *,
 130:     adapter: str,
 131:     target: str,
 132:     breakpoint: dict,
 133:     stack: list[dict],
 134:     scopes: list[dict],
 135:     stopped_reason: str = "",
 136:     truncated: bool = False,
 137: ) -> dict:
 138:     """Build a versioned dump.
 139: 
 140:     Shape::
 141: 
 142:         {
 143:           "schema_version": 1,
 144:           "adapter": "dap-python",
 145:           "target": "...",
 146:           "created_at": "2026-12-18T09:00:00Z",
 147:           "stopped_reason": "exception",
 148:           "breakpoint": {"file", "line", "exception", "condition"},
 149:           "stack": [{"frame_id", "name", "file", "line"}],
 150:           "scopes": [{"name", "variables": [{"name", "type", "value"}]}],
 151:           "truncated": false
 152:         }
 153:     """
 154:     return {
 155:         "schema_version": DUMP_SCHEMA_VERSION,
 156:         "adapter": adapter,
 157:         "target": _bounded(target, 1000),
 158:         "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
 159:         "stopped_reason": _bounded(stopped_reason, 200),
 160:         "breakpoint": {
 161:             "file": breakpoint.get("file"),
 162:             "line": breakpoint.get("line"),
 163:             "exception": breakpoint.get("exception"),
 164:             "condition": breakpoint.get("condition"),
 165:         },
 166:         "stack": stack,
 167:         "scopes": scopes,
 168:         "truncated": bool(truncated),
 169:     }
 170: 
 171: 
 172: #: Required top-level fields and their expected Python types.
 173: _DUMP_FIELDS = {
 174:     "schema_version": int,
 175:     "adapter": str,
 176:     "target": str,
 177:     "created_at": str,
 178:     "stopped_reason": str,
 179:     "breakpoint": dict,
 180:     "stack": list,
 181:     "scopes": list,
 182:     "truncated": bool,
 183: }
 184: 
 185: 
 186: def validate_dump(dump: dict) -> dict:
 187:     """Raise ``ValueError`` unless ``dump`` matches the schema; else return it."""
 188:     if not isinstance(dump, dict):
 189:         raise ValueError(f"debug dump must be a JSON object, got {type(dump).__name__}")
 190:     for field, expected in _DUMP_FIELDS.items():
 191:         if field not in dump:
 192:             raise ValueError(f"debug dump is missing field {field!r}")
 193:         value = dump[field]
 194:         # bool is an int subclass: reject it where an int is expected.
 195:         if expected is int and isinstance(value, bool):
 196:             raise ValueError(f"debug dump field {field!r} has the wrong type: bool")
 197:         if not isinstance(value, expected):
 198:             raise ValueError(
 199:                 f"debug dump field {field!r} has the wrong type: "
 200:                 f"{type(value).__name__} (expected {expected.__name__})"
 201:             )
 202:     if dump["schema_version"] != DUMP_SCHEMA_VERSION:
 203:         raise ValueError(
 204:             f"unsupported debug dump schema_version: {dump['schema_version']} "
 205:             f"(this build supports {DUMP_SCHEMA_VERSION})"
 206:         )
 207:     for frame in dump["stack"]:
 208:         if not isinstance(frame, dict) or "frame_id" not in frame:
 209:             raise ValueError(f"malformed stack frame: {frame!r}")
 210:     for scope in dump["scopes"]:
 211:         if not isinstance(scope, dict) or not isinstance(scope.get("variables"), list):
 212:             raise ValueError(f"malformed scope: {scope!r}")
 213:     return dump
 214: 
 215: 
 216: def collect_dump(
 217:     adapter: DebugAdapter,
 218:     *,
 219:     target: str,
 220:     breakpoint: dict,
 221:     stopped_reason: str = "",
 222:     max_frames: int = MAX_FRAMES,
 223:     max_variables: int = MAX_VARIABLES_PER_SCOPE,
 224: ) -> dict:
 225:     """Drive ``adapter`` (already stopped at a breakpoint) into a dump.
 226: 
 227:     Stack frames and per-scope variables are capped; the dump records
 228:     ``truncated`` when anything was dropped.
 229:     """
 230:     stack = list(adapter.get_stack())
 231:     truncated = len(stack) > max_frames
 232:     stack = stack[:max_frames]
 233:     scopes: list[dict] = []
 234:     top = stack[0]["frame_id"] if stack else None
 235:     if top is not None:
 236:         for scope in adapter.get_scopes(top):
 237:             variables = list(adapter.get_variables(scope.get("variables_reference", 0)))
 238:             if len(variables) > max_variables:
 239:                 truncated = True
 240:                 variables = variables[:max_variables]
 241:             scopes.append(
 242:                 {
 243:                     "name": _bounded(scope.get("name"), 100),
 244:                     "variables": [
 245:                         {
 246:                             "name": _bounded(var.get("name"), 100),
 247:                             "type": _bounded(var.get("type"), 100),
 248:                             "value": _bounded(var.get("value")),
 249:                         }
 250:                         for var in variables
 251:                     ],
 252:                 }
 253:             )
 254:     return make_dump(
 255:         adapter=adapter.name,
 256:         target=target,
 257:         breakpoint=breakpoint,
 258:         stack=[
 259:             {
 260:                 "frame_id": frame.get("frame_id"),
 261:                 "name": _bounded(frame.get("name"), 200),
 262:                 "file": _bounded(frame.get("file"), 500),
 263:                 "line": frame.get("line"),
 264:             }
 265:             for frame in stack
 266:         ],
 267:         scopes=scopes,
 268:         stopped_reason=stopped_reason,
 269:         truncated=truncated,
 270:     )
 271: 
 272: 
 273: # --------------------------------------------------------------------------- #
 274: # persistence + summaries
 275: # --------------------------------------------------------------------------- #
 276: 
 277: def debug_dir(artifacts_dir: str | Path) -> Path:
 278:     return Path(artifacts_dir) / "artifacts" / DEBUG_DIRNAME
 279: 
 280: 
 281: def write_dump(artifacts_dir: str | Path, dump: dict) -> Path:
 282:     """Validate and persist one dump; returns the written path."""
 283:     validate_dump(dump)
 284:     directory = debug_dir(artifacts_dir)
 285:     directory.mkdir(parents=True, exist_ok=True)
 286:     stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
 287:     path = directory / f"dump-{stamp}-{len(list(directory.glob('dump-*.json')))}.json"
 288:     path.write_text(
 289:         json.dumps(dump, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
 290:     )
 291:     return path
 292: 
 293: 
 294: def load_debug_dumps(artifacts_dir: str | Path) -> list[dict]:
 295:     """All valid dumps under ``<artifacts_dir>/artifacts/debug``, oldest first."""
 296:     directory = debug_dir(artifacts_dir)
 297:     if not directory.is_dir():
 298:         return []
 299:     dumps: list[dict] = []
 300:     for path in sorted(directory.glob("dump-*.json")):
 301:         try:
 302:             dumps.append(validate_dump(json.loads(path.read_text(encoding="utf-8"))))
 303:         except (OSError, ValueError):
 304:             continue  # a corrupt dump must not abort the run
 305:     return dumps
 306: 
 307: 
 308: def summarize_dump(dump: dict, max_chars: int = 2000) -> str:
 309:     """Compact, LLM-oriented rendering of one dump (always bounded)."""
 310:     lines = [
 311:         f"adapter={dump.get('adapter')} stopped={dump.get('stopped_reason') or '-'} "
 312:         f"target={_bounded(dump.get('target'), 200)}"
 313:     ]
 314:     bp = dump.get("breakpoint") or {}
 315:     lines.append(
 316:         "breakpoint="
 317:         + ",".join(
 318:             f"{key}:{bp.get(key)}" for key in ("file", "line", "exception", "condition")
 319:             if bp.get(key) is not None
 320:         )
 321:     )
 322:     stack = dump.get("stack") or []
 323:     for frame in stack[:5]:
 324:         lines.append(
 325:             f"  at {frame.get('name')} ({frame.get('file')}:{frame.get('line')})"
 326:         )
 327:     if len(stack) > 5:
 328:         lines.append(f"  ... {len(stack) - 5} more frame(s)")
 329:     for scope in (dump.get("scopes") or [])[:3]:
 330:         lines.append(f"  [{scope.get('name')}]")
 331:         for var in (scope.get("variables") or [])[:10]:
 332:             lines.append(f"    {var.get('name')}: {var.get('type')} = {var.get('value')}")
 333:         extra = len(scope.get("variables") or []) - 10
 334:         if extra > 0:
 335:             lines.append(f"    ... {extra} more variable(s)")
 336:     if dump.get("truncated"):
 337:         lines.append("  (truncated by the probe)")
 338:     text = "\n".join(lines)
 339:     return text[:max_chars]
 340: 
 341: 
 342: def debug_context(artifacts_dir: str | Path, max_chars: int = 4000) -> str:
 343:     """Summaries of all dumps, bounded as a block (for the locate prompt)."""
 344:     dumps = load_debug_dumps(artifacts_dir)
 345:     if not dumps:
 346:         return ""
 347:     blocks = [summarize_dump(dump) for dump in dumps]
 348:     return ("\n\n".join(blocks))[:max_chars]
 349: 
 350: 
 351: # --------------------------------------------------------------------------- #
 352: # DAP adapter (drives an external Debug Adapter Protocol process)
 353: # --------------------------------------------------------------------------- #
 354: 
 355: class DAPDebugAdapter(DebugAdapter):
 356:     """Drive an external DAP adapter process (debugpy, netcoredbg, ...).
 357: 
 358:     ``command`` is the adapter executable.  ``launch_args`` / ``attach_args``
 359:     are merged into the ``launch`` / ``attach`` request; when ``attach_args``
 360:     is non-empty an ``attach`` request is sent instead of ``launch``.
 361:     Breakpoints must be set before the first continue/step: DAP requires
 362:     ``configurationDone`` after breakpoints, so it is sent lazily.
 363:     """
 364: 
 365:     name = "dap"
 366: 
 367:     def __init__(
 368:         self,
 369:         command: list[str],
 370:         *,
 371:         launch_args: dict | None = None,
 372:         attach_args: dict | None = None,
 373:         cwd: str | None = None,
 374:         timeout: float = 10.0,
 375:     ):
 376:         self.command = list(command)
 377:         self.launch_args = dict(launch_args or {})
 378:         self.attach_args = dict(attach_args or {})
 379:         self.cwd = cwd
 380:         self.timeout = timeout
 381:         self._process = None
 382:         self._client = None
 383:         self._configured = False
 384:         self._thread_id = None
 385:         self._stopped: dict = {}
 386: 
 387:     def _require_client(self) -> DAPClient:
 388:         if self._client is None:
 389:             raise DebugAdapterError("DAP adapter is not started; call start() first")
 390:         return self._client
 391: 
 392:     def start(self, *, target: str) -> None:
 393:         if self._client is not None:
 394:             raise DebugAdapterError("DAP adapter is already started")
 395:         self._process = subprocess.Popen(
 396:             self.command,
 397:             stdin=subprocess.PIPE,
 398:             stdout=subprocess.PIPE,
 399:             cwd=self.cwd,
 400:         )
 401:         self._client = DAPClient(
 402:             self._process.stdout, self._process.stdin, timeout=self.timeout
 403:         )
 404:         self._client.start()
 405:         self._client.initialize()
 406:         if self.attach_args:
 407:             self._client.attach({**self.attach_args, "target": target})
 408:         else:
 409:             self._client.launch({"program": target, **self.launch_args})
 410:         self._client.wait_event("initialized")
 411: 
 412:     def set_breakpoint(
 413:         self,
 414:         *,
 415:         file: str | None = None,
 416:         line: int | None = None,
 417:         exception: str | None = None,
 418:         condition: str | None = None,
 419:     ) -> None:
 420:         client = self._require_client()
 421:         if exception:
 422:             client.set_exception_breakpoints([exception])
 423:             return
 424:         if not file or line is None:
 425:             raise DebugAdapterError("a source breakpoint needs both file and line")
 426:         breakpoint = {"line": int(line)}
 427:         if condition:
 428:             breakpoint["condition"] = condition
 429:         body = client.set_breakpoints(file, [breakpoint])
 430:         verified = [bp for bp in body.get("breakpoints") or [] if bp.get("verified")]
===== src/bugfix_loop/uloop.py:1-320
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
 119:         if not status.get("Ready"):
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
===== src/bugfix_loop/dap.py:230-520
 230:             return {}
 231: 
 232: 
 233: __all__ = ["DAPClient", "DAPError", "encode_message", "read_message"]
===== src/bugfix_loop/tools.py:1-95
   1: """Small deterministic helpers used by graph nodes.
   2: 
   3: These are intentionally boring and dependency-free: subprocess execution,
   4: repository grep, bounded file reads, path containment, patch parsing and the
   5: throw-away repository sandbox used to verify patches in isolation.
   6: """
   7: 
   8: from __future__ import annotations
   9: 
  10: import fnmatch
  11: import re
  12: import shutil
  13: import subprocess
  14: import sys
  15: import tempfile
  16: from contextlib import contextmanager
  17: from dataclasses import dataclass
  18: from pathlib import Path
  19: 
  20: DEFAULT_TIMEOUT = 300
  21: MAX_READ_BYTES = 64_000
  22: MAX_GREP_BYTES = 1_000_000
  23: SKIP_DIRS = {".git", ".venv", "node_modules", "__pycache__", "Library", "Temp", "obj", "bin"}
  24: 
  25: #: Project-level ignore file (one glob per line, ``#`` comments, ``dir/`` ok).
  26: BUGFIXIGNORE_FILENAME = ".bugfixignore"
  27: 
  28: #: Always excluded from the verification sandbox, regardless of the project.
  29: _DEFAULT_SANDBOX_IGNORES = (".git", ".bugfix-loop", "__pycache__", "*.pyc")
  30: 
  31: #: A Windows drive prefix ("C:", "c:") is never a safe relative path.
  32: _DRIVE_RE = re.compile(r"^[A-Za-z]:")
  33: 
  34: #: Unified-diff hunk header: ``@@ -old_start[,old_count] +new_start[,new_count] @@``.
  35: _HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
  36: 
  37: #: Sentinel for "this header field was not present" (``None`` means /dev/null).
  38: _ABSENT = object()
  39: 
  40: 
  41: def run_cmd(
  42:     cmd: str,
  43:     cwd: str | None = None,
  44:     timeout: int = DEFAULT_TIMEOUT,
  45:     input_text: str | None = None,
  46:     max_output: int | None = 20_000,
  47: ) -> tuple[int, str]:
  48:     """Run a shell command, returning (exit_code, combined_output).
  49: 
  50:     ``input_text`` is fed to the command on stdin (used to pipe a patch into
  51:     ``patch`` / ``git apply``).  ``max_output`` keeps the tail of the output;
  52:     pass ``None`` for the full text (callers that archive it).
  53:     """
  54:     try:
  55:         proc = subprocess.run(
  56:             cmd,
  57:             shell=True,
  58:             cwd=cwd,
  59:             capture_output=True,
  60:             input=input_text,
  61:             text=True,
  62:             timeout=timeout,
  63:             encoding="utf-8",
  64:             errors="replace",
  65:         )
  66:         output = (proc.stdout or "") + (proc.stderr or "")
  67:         if max_output is not None:
  68:             output = output[-max_output:]
  69:         return proc.returncode, output
  70:     except subprocess.TimeoutExpired:
  71:         return 124, f"timeout after {timeout}s: {cmd}"
  72:     except OSError as exc:
  73:         return 127, f"failed to run {cmd!r}: {exc}"
  74: 
  75: 
  76: def find_patch() -> str | None:
  77:     """Path of the system ``patch`` executable, or ``None`` when unavailable."""
  78:     return shutil.which("patch")
  79: 
  80: 
  81: def patch_unavailable_reason() -> str | None:
  82:     """``None`` when ``patch`` is on PATH, else a platform-aware failure hint.
  83: 
  84:     ``verify`` (and ``apply`` on non-git repositories) shells out to the
  85:     system ``patch``.  Without it the run must fail closed with an explicit
  86:     message instead of a generic shell error code (or, worse, a green result).
  87:     """
  88:     if find_patch():
  89:         return None
  90:     if sys.platform == "win32":
  91:         hint = (
  92:             "install it first: Git for Windows ships patch (add its usr/bin "
  93:             "to PATH) or install GNU patch (GnuWin32/MSYS2) and add it to PATH"
  94:         )
  95:     elif sys.platform == "darwin":
===== src/bugfix_loop/tools.py:440-690
 440:             continue
 441:         if line.startswith("Binary files "):
 442:             if cur is None:
 443:                 cur = {}
 444:             first, second = _split_binary_paths(line[len("Binary files "):])
 445:             cur["raw_old"], cur["raw_new"], cur["kind"] = first, second, "binary"
 446:             flush()
 447:             continue
 448:     flush()
 449:     return entries
 450: 
 451: 
 452: def patch_real_path(header: str) -> str:
 453:     """Return the real target of a patch header path under ``patch -p1``.
 454: 
 455:     Same semantics as ``patch -p1``: absolute paths, Windows drive prefixes
 456:     and any ``..`` component are refused *before* stripping, then the first
 457:     path component is removed (``a/`` / ``b/`` for Git diffs, any other prefix
 458:     alike).  An empty result is refused too.
 459:     """
 460:     if not isinstance(header, str) or not header.strip():
 461:         raise ValueError(f"unsafe patch path: {header!r} (empty)")
 462:     path = header.strip()
 463:     if path.startswith('"'):
 464:         path = _unquote_c(path)
 465:     if path.startswith("/") or _DRIVE_RE.match(path):
 466:         raise ValueError(f"unsafe patch path: {header!r} (absolute or drive path)")
 467:     parts = path.split("/")
 468:     if any(part == ".." for part in parts):
 469:         raise ValueError(f"unsafe patch path: {header!r} (contains '..')")
 470:     # patch -p1 removes the first component first; only the remainder has its
 471:     # empty / "." components collapsed ("./x" -> "x", "a/./x" -> "x").
 472:     remainder = [part for part in parts[1:] if part not in ("", ".")]
 473:     if not remainder:
 474:         raise ValueError(f"unsafe patch path: {header!r} (nothing left after -p1 strip)")
 475:     real = "/".join(remainder)
 476:     # Re-check what -p1 leaves behind: "a/C:/x" strips to a drive path.
 477:     if _DRIVE_RE.match(real):
 478:         raise ValueError(f"unsafe patch path: {header!r} (drive path after -p1 strip)")
 479:     return real
 480: 
 481: 
 482: def patch_target_paths(patch: str) -> list[str]:
 483:     """Real target paths of ``patch`` (old/new ends, ``/dev/null`` dropped).
 484: 
 485:     Rename/copy metadata paths are already repository-relative and are
 486:     validated as-is; unified-diff header paths go through the ``-p1`` strip.
 487:     """
 488:     targets: list[str] = []
 489:     for entry in parse_patch(patch):
 490:         normalize = check_rel_path if entry.kind in ("rename", "copy") else patch_real_path
 491:         for raw in (entry.old_path, entry.new_path):
 492:             if raw is None:
 493:                 continue
 494:             rel = normalize(raw)
 495:             if rel not in targets:
 496:                 targets.append(rel)
 497:     return targets
 498: 
 499: 
 500: def check_rel_path(rel: str) -> str:
 501:     """Validate an already root-relative path (no ``-p1`` stripping here).
 502: 
 503:     Refuses empty paths, absolute paths, Windows drive prefixes and any
 504:     ``..`` component; returns the normalised ``a/b`` form.
 505:     """
 506:     if not isinstance(rel, str) or not rel.strip():
 507:         raise ValueError(f"unsafe relative path: {rel!r} (empty)")
 508:     path = rel.strip()
 509:     if path.startswith("/") or _DRIVE_RE.match(path):
 510:         raise ValueError(f"unsafe relative path: {rel!r} (absolute or drive path)")
 511:     parts = [part for part in path.split("/") if part not in ("", ".")]
 512:     if any(part == ".." for part in parts):
 513:         raise ValueError(f"unsafe relative path: {rel!r} (contains '..')")
 514:     if not parts:
 515:         raise ValueError(f"unsafe relative path: {rel!r} (empty)")
 516:     return "/".join(parts)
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
 533:     ignore = _ignore_matcher(patterns)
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
 562:     """Name-level glob match (``dir/`` is treated as ``dir``)."""
 563:     for pattern in patterns:
 564:         pattern = pattern.rstrip("/")
 565:         if pattern and fnmatch.fnmatch(name, pattern):
 566:             return True
 567:     return False
 568: 
 569: 
 570: def _ignore_matcher(patterns):
 571:     """``shutil.copytree`` ignore callback for name-level glob patterns."""
 572:     def _ignore(directory, names):
 573:         return {name for name in names if _matches_ignore(name, patterns)}
 574: 
 575:     return _ignore
 576: 
 577: 
 578: def archive_artifact(
 579:     artifacts_dir: str | Path,
 580:     name: str,
 581:     data,
 582:     *,
 583:     kind: str = "file",
 584:     source: str = "",
 585: ) -> dict:
 586:     """Write one artifact under ``<artifacts_dir>/artifacts/`` and describe it.
 587: 
 588:     ``data`` is ``bytes`` or ``str`` (UTF-8).  Colliding names get a numeric
 589:     suffix, so repeated archives never overwrite each other.  The returned
 590:     manifest entry is ``{"path", "kind", "size", "source"}``.
 591:     """
 592:     base = Path(artifacts_dir) / "artifacts"
 593:     base.mkdir(parents=True, exist_ok=True)
 594:     safe = re.sub(r"[^A-Za-z0-9._-]+", "-", Path(name).name) or "artifact"
 595:     target = base / safe
 596:     counter = 1
 597:     while target.exists():
 598:         counter += 1
 599:         target = base / f"{Path(safe).stem}-{counter}{Path(safe).suffix}"
 600:     if isinstance(data, str):
 601:         data = data.encode("utf-8")
 602:     target.write_bytes(data)
 603:     return {"path": str(target), "kind": kind, "size": len(data), "source": source}
 604: 
 605: 
 606: def read_text(path: str | Path, limit: int = MAX_READ_BYTES) -> str:
 607:     p = Path(path)
 608:     if not p.is_file():
 609:         return ""
 610:     with p.open("rb") as fh:
 611:         data = fh.read(limit)  # truncate before decoding, never load the whole file
 612:     return data.decode("utf-8", errors="replace")
 613: 
 614: 
 615: def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
 616:     """Case-insensitive regex search across text files under ``root``.
 617: 
 618:     ``SKIP_DIRS`` and the project's ``.bugfixignore`` globs are both honoured.
 619:     """
 620:     try:
 621:         rx = re.compile(pattern, re.IGNORECASE)
 622:     except re.error:
 623:         rx = re.compile(re.escape(pattern), re.IGNORECASE)
 624:     hits: list[dict] = []
 625:     base = Path(root)
 626:     base_resolved = base.resolve()
 627:     ignores = load_bugfixignore(base)
 628:     for path in base.rglob("*"):
 629:         if len(hits) >= limit:
 630:             break
 631:         if not path.is_file():
 632:             continue
 633:         # Only skip directories that are actually *below* root: SKIP_DIRS
 634:         # must not match ancestors of the repo itself.
 635:         parts = path.relative_to(base).parts
 636:         if any(part in SKIP_DIRS for part in parts):
 637:             continue
 638:         if ignores and any(_matches_ignore(part, ignores) for part in parts):
 639:             continue
 640:         # Refuse symlinks that point outside the repository.
 641:         resolved = path.resolve()
 642:         if base_resolved != resolved and base_resolved not in resolved.parents:
 643:             continue
 644:         if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".fbx", ".wav", ".mp3", ".zip"}:
 645:             continue
 646:         try:
 647:             if path.stat().st_size > MAX_GREP_BYTES:
 648:                 continue
 649:             text = read_text(path, limit=MAX_GREP_BYTES)
 650:         except OSError:
 651:             continue
 652:         for lineno, line in enumerate(text.splitlines(), 1):
 653:             if rx.search(line):
 654:                 hits.append(
 655:                     {
 656:                         "file": str(path.relative_to(base)),
 657:                         "line": lineno,
 658:                         "text": line.strip()[:200],
 659:                     }
 660:                 )
 661:                 if len(hits) >= limit:
 662:                     break
 663:     return hits
 664: 
 665: 
 666: def extract_keywords(text: str, limit: int = 6) -> list[str]:
 667:     """Pull identifier-ish tokens out of a bug description for grep."""
 668:     tokens = re.findall(r"[A-Za-z_][A-Za-z0-9_]{2,}", text or "")
 669:     stop = {"the", "and", "for", "with", "that", "this", "from", "when", "error", "exception"}
 670:     seen: list[str] = []
 671:     for token in tokens:
 672:         low = token.lower()
 673:         if low in stop or low in seen:
 674:             continue
 675:         seen.append(low)
 676:         if len(seen) >= limit:
 677:             break
 678:     return seen
===== src/bugfix_loop/runner.py:330-560
 330:         if timeout is None
 331:         else _coerce_timeout(timeout, DEFAULT_THREAD_LOCK_TIMEOUT)
 332:     )
 333:     path = thread_lock_path(home, thread_id)
 334:     with ExitStack() as stack:
 335:         try:
 336:             stack.enter_context(file_lock(path, timeout=lock_timeout))
 337:         except TimeoutError as exc:
 338:             raise TimeoutError(
 339:                 f"timed out after {lock_timeout:g}s waiting for thread "
 340:                 f"{thread_id!r} lock: {path}"
 341:             ) from exc
 342:         try:
 343:             yield path
 344:         finally:
 345:             if cleanup_if_unused:
 346:                 _remove_unused_thread_dir(path)
 347: 
 348: 
 349: # --------------------------------------------------------------------------- #
 350: # task input / thread ids
 351: # --------------------------------------------------------------------------- #
 352: 
 353: def _check_task_types(data: dict) -> None:
 354:     """Validate field types so a malformed task fails loudly, not mid-graph."""
 355:     for key in _STR_TASK_FIELDS:
 356:         if key in data and not isinstance(data[key], str):
 357:             raise ValueError(
 358:                 f"task field {key!r} must be a string, got {type(data[key]).__name__}"
 359:             )
 360:     max_attempts = data.get("max_attempts")
 361:     if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
 362:         raise ValueError(
 363:             f"task field 'max_attempts' must be an int >= 1, got {max_attempts!r}"
 364:         )
 365:     if not isinstance(data.get("allow_write"), bool):
 366:         raise ValueError(
 367:             f"task field 'allow_write' must be a bool, got {data.get('allow_write')!r}"
 368:         )
 369:     for key in ("test_timeout", "repeat"):
 370:         if key in data:
 371:             value = data[key]
 372:             if isinstance(value, bool) or not isinstance(value, int) or value < 1:
 373:                 raise ValueError(f"task field {key!r} must be an int >= 1, got {value!r}")
 374:     for key in ("ignore", "artifact_globs"):
 375:         value = data.get(key)
 376:         if value is not None and (
 377:             not isinstance(value, list)
 378:             or not all(isinstance(item, str) for item in value)
 379:         ):
 380:             raise ValueError(
 381:                 f"task field {key!r} must be a list of strings, got {value!r}"
 382:             )
 383: 
 384: 
 385: def load_project_config(repo: str | Path) -> dict:
 386:     """Read ``<repo>/.bugfix-loop.toml`` into task-field-shaped defaults.
 387: 
 388:     Recognised keys (all optional)::
 389: 
 390:         [test]
 391:         timeout = 600        # -> test_timeout
 392:         repeat = 3           # -> repeat
 393:         adapter = "shell"    # -> adapter
 394:         ignore = ["Library", "Temp"]  # -> ignore
 395: 
 396:     Task fields always win over these defaults.  On Python 3.10 (no
 397:     ``tomllib``) the config is skipped with a stderr warning instead of
 398:     failing the run.
 399:     """
 400:     path = Path(repo).expanduser() / PROJECT_CONFIG_FILENAME
 401:     if not path.is_file():
 402:         return {}
 403:     try:
 404:         import tomllib
 405:     except ModuleNotFoundError:  # Python 3.10: no stdlib TOML parser
 406:         print(
 407:             f"bugfix-loop: warning: {PROJECT_CONFIG_FILENAME} ignored "
 408:             "(TOML config needs Python 3.11+)",
 409:             file=sys.stderr,
 410:         )
 411:         return {}
 412:     try:
 413:         data = tomllib.loads(path.read_text(encoding="utf-8"))
 414:     except (OSError, ValueError) as exc:
 415:         raise ValueError(f"cannot read {path}: {exc}") from exc
 416:     test = data.get("test") or {}
 417:     if not isinstance(test, dict):
 418:         raise ValueError(f"{path}: [test] must be a table")
 419:     config: dict = {}
 420:     for key, field in (("timeout", "test_timeout"), ("repeat", "repeat"), ("adapter", "adapter")):
 421:         if key in test:
 422:             config[field] = test[key]
 423:     if "ignore" in test:
 424:         config["ignore"] = test["ignore"]
 425:     return config
 426: 
 427: 
 428: def _apply_project_config(task: dict, config: dict) -> dict:
 429:     """Fill task fields from project config (explicit task fields win)."""
 430:     merged = dict(task)
 431:     for key, value in config.items():
 432:         merged.setdefault(key, value)
 433:     return merged
 434: 
 435: 
 436: def load_task(path: str | Path) -> dict:
 437:     """Read a task JSON file, fill defaults and validate field types.
 438: 
 439:     ``bug`` is only type-checked here; its *presence* is validated by the
 440:     intake node rather than here: an invalid task still opens a thread and
 441:     ends with ``status == "failed"`` (with the reason in ``log``) instead of
 442:     crashing.
 443:     """
 444:     path = Path(path)
 445:     data = json.loads(path.read_text(encoding="utf-8"))
 446:     if not isinstance(data, dict):
 447:         raise ValueError(f"task file must contain a JSON object: {path}")
 448:     data.setdefault("repo", ".")
 449:     data.setdefault("max_attempts", DEFAULT_MAX_ATTEMPTS)
 450:     data.setdefault("allow_write", False)
 451:     _check_task_types(data)
 452:     return data
 453: 
 454: 
 455: def _sanitize_component(value: str) -> str:
 456:     """Turn arbitrary text into one safe thread-id component."""
 457:     cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", value)
 458:     cleaned = re.sub(r"\.{2,}", "-", cleaned)  # '..' would read as a path escape
 459:     return cleaned[:THREAD_ID_MAX_LEN] or "task"
 460: 
 461: 
 462: def new_thread_id(task: dict) -> str:
 463:     base = _sanitize_component(str(task.get("task_id") or "task"))
 464:     stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
 465:     suffix = f"-{stamp}-{uuid.uuid4().hex[:8]}"
 466:     # Keep the whole id within THREAD_ID_MAX_LEN (the suffix is fixed-length).
 467:     return f"{base[: THREAD_ID_MAX_LEN - len(suffix)]}{suffix}"
 468: 
 469: 
 470: def _recursion_limit(state: dict) -> int:
 471:     """LangGraph counts super-steps; budget scales with the retry allowance."""
 472:     max_attempts = state.get("max_attempts") or DEFAULT_MAX_ATTEMPTS
 473:     return 16 + int(max_attempts) * 6
 474: 
 475: 
 476: # --------------------------------------------------------------------------- #
 477: # state persistence
 478: # --------------------------------------------------------------------------- #
 479: 
 480: def _json_safe(value) -> bool:
 481:     try:
 482:         json.dumps(value)
 483:     except (TypeError, ValueError):
 484:         return False
 485:     return True
 486: 
 487: 
 488: def save_state(home: str | Path, thread_id: str, state: dict) -> Path:
 489:     """Persist ``state`` atomically, minus private keys (e.g. ``_llm``)."""
 490:     clean = {}
 491:     for key, value in state.items():
 492:         if key.startswith("_"):
 493:             continue
 494:         if not _json_safe(value):
 495:             raise ValueError(f"state field {key!r} is not JSON-serialisable")
 496:         clean[key] = value
 497:     clean["schema_version"] = STATE_SCHEMA_VERSION
 498:     path = state_path(home, thread_id)
 499:     path.parent.mkdir(parents=True, exist_ok=True)
 500:     tmp = path.with_name(path.name + ".tmp")
 501:     with tmp.open("w", encoding="utf-8") as fh:
 502:         json.dump(clean, fh, ensure_ascii=False, indent=2)
 503:         fh.write("\n")
 504:     os.replace(tmp, path)
 505:     return path
 506: 
 507: 
 508: def _thread_not_found(home: str | Path, thread_id: str) -> FileNotFoundError:
 509:     path = state_path(home, thread_id)
 510:     return FileNotFoundError(
 511:         f"thread {thread_id!r} not found: {path} does not exist "
 512:         f"(threads live under {threads_root(home)})"
 513:     )
 514: 
 515: 
 516: def load_state(home: str | Path, thread_id: str) -> dict:
 517:     path = state_path(home, thread_id)
 518:     if not path.is_file():
 519:         raise _thread_not_found(home, thread_id)
 520:     state = json.loads(path.read_text(encoding="utf-8"))
 521:     if not isinstance(state, dict):
 522:         raise ValueError(f"thread {thread_id!r} state is not a JSON object: {path}")
 523:     return migrate_state(state, thread_id)
 524: 
 525: 
 526: def migrate_state(state: dict, thread_id: str = "?") -> dict:
 527:     """Upgrade ``state`` to :data:`STATE_SCHEMA_VERSION`, or refuse loudly.
 528: 
 529:     A missing version means a legacy thread (version 1).  Newer versions are
 530:     rejected instead of being silently misread, and every downgrade step must
 531:     exist in ``_STATE_MIGRATIONS``.
 532:     """
 533:     version = state.get("schema_version", 1)
 534:     if isinstance(version, bool) or not isinstance(version, int) or version < 1:
 535:         raise ValueError(
 536:             f"thread {thread_id!r} has an invalid schema_version: {version!r}"
 537:         )
 538:     if version > STATE_SCHEMA_VERSION:
 539:         raise ValueError(
 540:             f"thread {thread_id!r} was written by a newer bugfix-loop "
 541:             f"(schema_version={version}, this build supports up to "
 542:             f"{STATE_SCHEMA_VERSION}); upgrade the CLI to open it"
 543:         )
 544:     migrated = dict(state)
 545:     while version < STATE_SCHEMA_VERSION:
 546:         step = _STATE_MIGRATIONS.get(version)
 547:         if step is None:
 548:             raise ValueError(
 549:                 f"thread {thread_id!r} has schema_version={version} but no "
 550:                 f"migration step to {version + 1} is registered"
 551:             )
 552:         migrated = step(migrated)
 553:         version += 1
 554:     migrated["schema_version"] = STATE_SCHEMA_VERSION
 555:     return migrated
 556: 
 557: 
 558: # --------------------------------------------------------------------------- #
 559: # runner
 560: # --------------------------------------------------------------------------- #
===== src/bugfix_loop/runner.py:570-730
 570:     return {**state, "status": "failed", "log": log}
 571: 
 572: 
 573: def _save_failure_snapshot(
 574:     home: str | Path, thread_id: str, state: dict, exc: BaseException
 575: ) -> None:
 576:     """Best-effort snapshot; a failing save must never mask the original error."""
 577:     try:
 578:         save_state(home, thread_id, _failed_snapshot(state, exc))
 579:     except Exception as save_exc:  # noqa: BLE001 - the original exception wins
 580:         print(
 581:             f"bugfix-loop: error: could not persist the failure snapshot for "
 582:             f"thread {thread_id!r}: {save_exc}",
 583:             file=sys.stderr,
 584:         )
 585: 
 586: 
 587: def run_task(
 588:     task_path: str | Path,
 589:     home: str | Path = ".",
 590:     thread_id: str | None = None,
 591:     auto_approve: bool = False,
 592:     max_attempts: int | None = None,
 593:     llm=None,
 594: ) -> dict:
 595:     """Run one task to a terminal state (or the human gate) and persist it."""
 596:     task = load_task(task_path)
 597:     task = _apply_project_config(task, load_project_config(task.get("repo") or "."))
 598:     _check_task_types(task)
 599:     if max_attempts is not None:
 600:         if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
 601:             raise ValueError(f"max_attempts must be an int >= 1, got {max_attempts!r}")
 602:         task["max_attempts"] = max_attempts
 603:     thread_id = validate_thread_id(thread_id or new_thread_id(task))
 604:     artifacts_dir = thread_dir(home, thread_id)
 605:     with thread_lock(home, thread_id):
 606:         # ``.lock`` itself lives in this directory and must not count as payload.
 607:         if artifacts_dir.exists() and any(
 608:             child.name != LOCK_FILENAME for child in artifacts_dir.iterdir()
 609:         ):
 610:             raise ValueError(
 611:                 f"thread directory already exists and is not empty: {artifacts_dir}; "
 612:                 "pick another thread id"
 613:             )
 614:         artifacts_dir.mkdir(parents=True, exist_ok=True)
 615: 
 616:         state = {
 617:             **task,
 618:             "phase": "fix",
 619:             "attempts": 0,
 620:             "thread_id": thread_id,
 621:             "artifacts_dir": str(artifacts_dir),
 622:             "artifacts": [],
 623:             "log": [],
 624:         }
 625:         # Checkpoint the thread before the graph runs so a crash mid-invoke
 626:         # still leaves something on disk (overwritten by the failure snapshot).
 627:         save_state(home, thread_id, state)
 628: 
 629:         config = {"recursion_limit": _recursion_limit(state)}
 630:         try:
 631:             graph = build_graph(llm or get_llm())
 632:             result = graph.invoke(state, config=config)
 633:             if auto_approve and result.get("status") == "awaiting_approval":
 634:                 result = graph.invoke({**result, "phase": "finalize"}, config=config)
 635:         except Exception as exc:
 636:             # The snapshot save happens while the thread lock is still held.
 637:             _save_failure_snapshot(home, thread_id, state, exc)
 638:             raise
 639: 
 640:         save_state(home, thread_id, result)
 641:     return to_result(result)
 642: 
 643: 
 644: def resume(
 645:     thread_id: str,
 646:     approved: bool,
 647:     reason: str = "",
 648:     home: str | Path = ".",
 649:     llm=None,
 650: ) -> dict:
 651:     """Human decision on a gated thread: approve 鈫?finalize, reject 鈫?rework."""
 652:     thread_id = validate_thread_id(thread_id)
 653:     # The existence decision lives inside the lock: a concurrent ``run`` may
 654:     # still be initialising this thread (lock held, state not yet written).
 655:     # ``cleanup_if_unused`` removes a freshly created empty thread dir again
 656:     # when there turns out to be no state to resume.
 657:     with thread_lock(home, thread_id, cleanup_if_unused=True):
 658:         state = load_state(home, thread_id)
 659:         if state.get("status") != "awaiting_approval":
 660:             raise ValueError(
 661:                 f"thread {thread_id!r} is not awaiting approval "
 662:                 f"(status={state.get('status')!r}); nothing to resume"
 663:             )
 664:         # Never trust the persisted path: it may come from another machine/home.
 665:         state["artifacts_dir"] = str(thread_dir(home, thread_id))
 666:         if approved:
 667:             state["phase"] = "finalize"
 668:         else:
 669:             state["phase"] = "rework"
 670:             state["attempts"] = int(state.get("attempts", 0)) + 1
 671:             state["reject_reason"] = reason
 672:             state["verify_ok"] = False
 673:             state["review_verdict"] = ""
 674:             state["review_notes"] = ""
 675:             note = f"rejected by reviewer: {reason}" if reason else "rejected by reviewer"
 676:             previous = str(state.get("verify_output") or "")
 677:             state["verify_output"] = f"{previous}\n{note}".strip()
 678:             # Append-only audit trail; ``reject_reason`` only keeps the latest.
 679:             state["log"] = [*(state.get("log") or []), f"resume: {note}"]
 680: 
 681:         config = {"recursion_limit": _recursion_limit(state)}
 682:         try:
 683:             graph = build_graph(llm or get_llm())
 684:             result = graph.invoke(state, config=config)
 685:         except Exception as exc:
 686:             _save_failure_snapshot(home, thread_id, state, exc)
 687:             raise
 688: 
 689:         save_state(home, thread_id, result)
 690:     return to_result(result)
 691: 
 692: 
 693: def inspect(thread_id: str, home: str | Path = ".") -> dict:
 694:     """Compact thread summary (status + last 10 log lines)."""
 695:     thread_id = validate_thread_id(thread_id)
 696:     state = load_state(home, thread_id)
 697:     log = state.get("log") or []
 698:     return {
 699:         "thread_id": thread_id,
 700:         "status": state.get("status"),
 701:         "attempts": state.get("attempts"),
 702:         "category": state.get("category"),
 703:         "review_verdict": state.get("review_verdict"),
 704:         "report": state.get("report"),
 705:         "artifacts": state.get("artifacts"),
 706:         "artifact_manifest": state.get("artifact_manifest") or [],
 707:         "log": log[-10:],
 708:     }
 709: 
 710: 
 711: # --------------------------------------------------------------------------- #
 712: # patch application (apply subcommand)
 713: # --------------------------------------------------------------------------- #
 714: #
 715: # Applying a patch writes the repository, so it needs two locks: the thread
 716: # lock (state is read-modify-written) and a repo-scoped lock shared by every
 717: # thread that targets the same repository.  Lock order is always
 718: # thread -> repo in every entry point, never the reverse.
 719: 
 720: #: Directory (under ``<home>/.bugfix-loop``) holding repo-scoped lock files.
 721: LOCKS_DIRNAME = "locks"
 722: 
 723: #: Directory (under a thread dir) holding per-apply manifests and backups.
 724: BACKUP_DIRNAME = "backup"
 725: 
 726: #: Git file modes this project is willing to materialise.
 727: _MODE_TO_CHMOD = {"100644": 0o644, "100755": 0o755}
 728: 
 729: #: Patch categories the apply command refuses (anything but modify / create).
 730: _UNSUPPORTED_KINDS = ("delete", "rename", "copy", "mode", "binary")

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$ranges = @(@('"'src/bugfix_loop/probe.py',350,560),@('src/bugfix_loop/uloop.py',90,280),@('src/bugfix_loop/tools.py',1,100),@('src/bugfix_loop/tools.py',500,665),@('src/bugfix_loop/runner.py',735,880),@('tests/test_probe.py',1,130),@('tests/test_bugfix_loop.py',1,105)); foreach ("'$r in $ranges) { Write-Output "===== $($r[0]):$($r[1])-$($r[2])"; $lines=Get-Content -Encoding UTF8 $r[0]; for($i=$r[1]-1;$i -lt [Math]::Min($r[2],$lines.Length);$i++){ '"'{0,4}: {1}' -f ("'$i+1),$lines[$i] } }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 321ms:
===== src/bugfix_loop/probe.py:350-560
 350: 
 351: # --------------------------------------------------------------------------- #
 352: # DAP adapter (drives an external Debug Adapter Protocol process)
 353: # --------------------------------------------------------------------------- #
 354: 
 355: class DAPDebugAdapter(DebugAdapter):
 356:     """Drive an external DAP adapter process (debugpy, netcoredbg, ...).
 357: 
 358:     ``command`` is the adapter executable.  ``launch_args`` / ``attach_args``
 359:     are merged into the ``launch`` / ``attach`` request; when ``attach_args``
 360:     is non-empty an ``attach`` request is sent instead of ``launch``.
 361:     Breakpoints must be set before the first continue/step: DAP requires
 362:     ``configurationDone`` after breakpoints, so it is sent lazily.
 363:     """
 364: 
 365:     name = "dap"
 366: 
 367:     def __init__(
 368:         self,
 369:         command: list[str],
 370:         *,
 371:         launch_args: dict | None = None,
 372:         attach_args: dict | None = None,
 373:         cwd: str | None = None,
 374:         timeout: float = 10.0,
 375:     ):
 376:         self.command = list(command)
 377:         self.launch_args = dict(launch_args or {})
 378:         self.attach_args = dict(attach_args or {})
 379:         self.cwd = cwd
 380:         self.timeout = timeout
 381:         self._process = None
 382:         self._client = None
 383:         self._configured = False
 384:         self._thread_id = None
 385:         self._stopped: dict = {}
 386: 
 387:     def _require_client(self) -> DAPClient:
 388:         if self._client is None:
 389:             raise DebugAdapterError("DAP adapter is not started; call start() first")
 390:         return self._client
 391: 
 392:     def start(self, *, target: str) -> None:
 393:         if self._client is not None:
 394:             raise DebugAdapterError("DAP adapter is already started")
 395:         self._process = subprocess.Popen(
 396:             self.command,
 397:             stdin=subprocess.PIPE,
 398:             stdout=subprocess.PIPE,
 399:             cwd=self.cwd,
 400:         )
 401:         self._client = DAPClient(
 402:             self._process.stdout, self._process.stdin, timeout=self.timeout
 403:         )
 404:         self._client.start()
 405:         self._client.initialize()
 406:         if self.attach_args:
 407:             self._client.attach({**self.attach_args, "target": target})
 408:         else:
 409:             self._client.launch({"program": target, **self.launch_args})
 410:         self._client.wait_event("initialized")
 411: 
 412:     def set_breakpoint(
 413:         self,
 414:         *,
 415:         file: str | None = None,
 416:         line: int | None = None,
 417:         exception: str | None = None,
 418:         condition: str | None = None,
 419:     ) -> None:
 420:         client = self._require_client()
 421:         if exception:
 422:             client.set_exception_breakpoints([exception])
 423:             return
 424:         if not file or line is None:
 425:             raise DebugAdapterError("a source breakpoint needs both file and line")
 426:         breakpoint = {"line": int(line)}
 427:         if condition:
 428:             breakpoint["condition"] = condition
 429:         body = client.set_breakpoints(file, [breakpoint])
 430:         verified = [bp for bp in body.get("breakpoints") or [] if bp.get("verified")]
 431:         if not verified:
 432:             raise DebugAdapterError(f"DAP adapter rejected the breakpoint at {file}:{line}")
 433: 
 434:     def _ensure_configuration_done(self) -> None:
 435:         if not self._configured:
 436:             self._require_client().configuration_done()
 437:             self._configured = True
 438: 
 439:     def _wait_stopped(self) -> dict:
 440:         event = self._require_client().wait_event("stopped")
 441:         self._stopped = event.get("body") or {}
 442:         thread_id = self._stopped.get("threadId")
 443:         if thread_id is not None:
 444:             self._thread_id = thread_id
 445:         return self._stopped
 446: 
 447:     def continue_(self) -> dict:
 448:         self._ensure_configuration_done()
 449:         self._require_client().continue_(self._thread_id or 1)
 450:         return self._wait_stopped()
 451: 
 452:     def step(self, kind: str = "next") -> dict:
 453:         client = self._require_client()
 454:         self._ensure_configuration_done()
 455:         methods = {"next": client.next_, "in": client.step_in, "out": client.step_out}
 456:         try:
 457:             method = methods[kind]
 458:         except KeyError:
 459:             raise ValueError(
 460:                 f"unknown step kind: {kind!r} (expected next/in/out)"
 461:             ) from None
 462:         method(self._thread_id or 1)
 463:         return self._wait_stopped()
 464: 
 465:     def get_stack(self) -> list[dict]:
 466:         body = self._require_client().stack_trace(self._thread_id or 1)
 467:         frames = []
 468:         for frame in body.get("stackFrames") or []:
 469:             source = frame.get("source") or {}
 470:             frames.append(
 471:                 {
 472:                     "frame_id": frame.get("id"),
 473:                     "name": frame.get("name"),
 474:                     "file": source.get("path") or source.get("name"),
 475:                     "line": frame.get("line"),
 476:                 }
 477:             )
 478:         return frames
 479: 
 480:     def get_scopes(self, frame_id: int) -> list[dict]:
 481:         body = self._require_client().scopes(frame_id)
 482:         return [
 483:             {
 484:                 "name": scope.get("name"),
 485:                 "variables_reference": scope.get("variablesReference", 0),
 486:             }
 487:             for scope in body.get("scopes") or []
 488:         ]
 489: 
 490:     def get_variables(self, variables_reference: int) -> list[dict]:
 491:         if not variables_reference:
 492:             return []
 493:         body = self._require_client().variables(variables_reference)
 494:         return [
 495:             {"name": var.get("name"), "type": var.get("type"), "value": var.get("value")}
 496:             for var in body.get("variables") or []
 497:         ]
 498: 
 499:     def stop(self) -> None:
 500:         if self._client is not None:
 501:             self._client.disconnect(terminate_debuggee=True)
 502:         process = self._process
 503:         if process is not None:
 504:             try:
 505:                 process.terminate()
 506:                 process.wait(timeout=5)
 507:             except Exception:  # noqa: BLE001 - best effort cleanup
 508:                 try:
 509:                     process.kill()
 510:                 except Exception:  # noqa: BLE001
 511:                     pass
 512:             for stream in (process.stdin, process.stdout):
 513:                 try:
 514:                     if stream is not None:
 515:                         stream.close()
 516:                 except OSError:
 517:                     pass
 518: 
 519: 
 520: register_debug_adapter("dap", DAPDebugAdapter)
 521: 
 522: 
 523: # --------------------------------------------------------------------------- #
 524: # IDE (VS Code) configuration generation
 525: # --------------------------------------------------------------------------- #
 526: 
 527: #: Per-adapter launch configuration templates.
 528: _LAUNCH_TEMPLATES = {
 529:     "null": [
 530:         {
 531:             "name": "bugfix-loop: attach (manual)",
 532:             "type": "node",
 533:             "request": "attach",
 534:             "port": 9229,
 535:         }
 536:     ],
 537:     "dap-python": [
 538:         {
 539:             "name": "bugfix-loop: Python",
 540:             "type": "debugpy",
 541:             "request": "launch",
 542:             "program": "${file}",
 543:             "console": "integratedTerminal",
 544:         }
 545:     ],
 546:     "cdp-browser": [
 547:         {
 548:             "name": "bugfix-loop: Browser",
 549:             "type": "chrome",
 550:             "request": "launch",
 551:             "url": "http://localhost:8080",
 552:         }
 553:     ],
 554:     "uloop-unity": [
 555:         {
 556:             "name": "bugfix-loop: Unity",
 557:             "type": "vstuc",
 558:             "request": "attach",
 559:             "endPoint": "127.0.0.1:56000",
 560:         }
===== src/bugfix_loop/uloop.py:90-280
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
 119:         if not status.get("Ready"):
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
===== src/bugfix_loop/tools.py:1-100
   1: """Small deterministic helpers used by graph nodes.
   2: 
   3: These are intentionally boring and dependency-free: subprocess execution,
   4: repository grep, bounded file reads, path containment, patch parsing and the
   5: throw-away repository sandbox used to verify patches in isolation.
   6: """
   7: 
   8: from __future__ import annotations
   9: 
  10: import fnmatch
  11: import re
  12: import shutil
  13: import subprocess
  14: import sys
  15: import tempfile
  16: from contextlib import contextmanager
  17: from dataclasses import dataclass
  18: from pathlib import Path
  19: 
  20: DEFAULT_TIMEOUT = 300
  21: MAX_READ_BYTES = 64_000
  22: MAX_GREP_BYTES = 1_000_000
  23: SKIP_DIRS = {".git", ".venv", "node_modules", "__pycache__", "Library", "Temp", "obj", "bin"}
  24: 
  25: #: Project-level ignore file (one glob per line, ``#`` comments, ``dir/`` ok).
  26: BUGFIXIGNORE_FILENAME = ".bugfixignore"
  27: 
  28: #: Always excluded from the verification sandbox, regardless of the project.
  29: _DEFAULT_SANDBOX_IGNORES = (".git", ".bugfix-loop", "__pycache__", "*.pyc")
  30: 
  31: #: A Windows drive prefix ("C:", "c:") is never a safe relative path.
  32: _DRIVE_RE = re.compile(r"^[A-Za-z]:")
  33: 
  34: #: Unified-diff hunk header: ``@@ -old_start[,old_count] +new_start[,new_count] @@``.
  35: _HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
  36: 
  37: #: Sentinel for "this header field was not present" (``None`` means /dev/null).
  38: _ABSENT = object()
  39: 
  40: 
  41: def run_cmd(
  42:     cmd: str,
  43:     cwd: str | None = None,
  44:     timeout: int = DEFAULT_TIMEOUT,
  45:     input_text: str | None = None,
  46:     max_output: int | None = 20_000,
  47: ) -> tuple[int, str]:
  48:     """Run a shell command, returning (exit_code, combined_output).
  49: 
  50:     ``input_text`` is fed to the command on stdin (used to pipe a patch into
  51:     ``patch`` / ``git apply``).  ``max_output`` keeps the tail of the output;
  52:     pass ``None`` for the full text (callers that archive it).
  53:     """
  54:     try:
  55:         proc = subprocess.run(
  56:             cmd,
  57:             shell=True,
  58:             cwd=cwd,
  59:             capture_output=True,
  60:             input=input_text,
  61:             text=True,
  62:             timeout=timeout,
  63:             encoding="utf-8",
  64:             errors="replace",
  65:         )
  66:         output = (proc.stdout or "") + (proc.stderr or "")
  67:         if max_output is not None:
  68:             output = output[-max_output:]
  69:         return proc.returncode, output
  70:     except subprocess.TimeoutExpired:
  71:         return 124, f"timeout after {timeout}s: {cmd}"
  72:     except OSError as exc:
  73:         return 127, f"failed to run {cmd!r}: {exc}"
  74: 
  75: 
  76: def find_patch() -> str | None:
  77:     """Path of the system ``patch`` executable, or ``None`` when unavailable."""
  78:     return shutil.which("patch")
  79: 
  80: 
  81: def patch_unavailable_reason() -> str | None:
  82:     """``None`` when ``patch`` is on PATH, else a platform-aware failure hint.
  83: 
  84:     ``verify`` (and ``apply`` on non-git repositories) shells out to the
  85:     system ``patch``.  Without it the run must fail closed with an explicit
  86:     message instead of a generic shell error code (or, worse, a green result).
  87:     """
  88:     if find_patch():
  89:         return None
  90:     if sys.platform == "win32":
  91:         hint = (
  92:             "install it first: Git for Windows ships patch (add its usr/bin "
  93:             "to PATH) or install GNU patch (GnuWin32/MSYS2) and add it to PATH"
  94:         )
  95:     elif sys.platform == "darwin":
  96:         hint = (
  97:             "install it first: 'xcode-select --install' "
  98:             "(Apple ships patch with the Command Line Tools)"
  99:         )
 100:     else:
===== src/bugfix_loop/tools.py:500-665
 500: def check_rel_path(rel: str) -> str:
 501:     """Validate an already root-relative path (no ``-p1`` stripping here).
 502: 
 503:     Refuses empty paths, absolute paths, Windows drive prefixes and any
 504:     ``..`` component; returns the normalised ``a/b`` form.
 505:     """
 506:     if not isinstance(rel, str) or not rel.strip():
 507:         raise ValueError(f"unsafe relative path: {rel!r} (empty)")
 508:     path = rel.strip()
 509:     if path.startswith("/") or _DRIVE_RE.match(path):
 510:         raise ValueError(f"unsafe relative path: {rel!r} (absolute or drive path)")
 511:     parts = [part for part in path.split("/") if part not in ("", ".")]
 512:     if any(part == ".." for part in parts):
 513:         raise ValueError(f"unsafe relative path: {rel!r} (contains '..')")
 514:     if not parts:
 515:         raise ValueError(f"unsafe relative path: {rel!r} (empty)")
 516:     return "/".join(parts)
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
 533:     ignore = _ignore_matcher(patterns)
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
 562:     """Name-level glob match (``dir/`` is treated as ``dir``)."""
 563:     for pattern in patterns:
 564:         pattern = pattern.rstrip("/")
 565:         if pattern and fnmatch.fnmatch(name, pattern):
 566:             return True
 567:     return False
 568: 
 569: 
 570: def _ignore_matcher(patterns):
 571:     """``shutil.copytree`` ignore callback for name-level glob patterns."""
 572:     def _ignore(directory, names):
 573:         return {name for name in names if _matches_ignore(name, patterns)}
 574: 
 575:     return _ignore
 576: 
 577: 
 578: def archive_artifact(
 579:     artifacts_dir: str | Path,
 580:     name: str,
 581:     data,
 582:     *,
 583:     kind: str = "file",
 584:     source: str = "",
 585: ) -> dict:
 586:     """Write one artifact under ``<artifacts_dir>/artifacts/`` and describe it.
 587: 
 588:     ``data`` is ``bytes`` or ``str`` (UTF-8).  Colliding names get a numeric
 589:     suffix, so repeated archives never overwrite each other.  The returned
 590:     manifest entry is ``{"path", "kind", "size", "source"}``.
 591:     """
 592:     base = Path(artifacts_dir) / "artifacts"
 593:     base.mkdir(parents=True, exist_ok=True)
 594:     safe = re.sub(r"[^A-Za-z0-9._-]+", "-", Path(name).name) or "artifact"
 595:     target = base / safe
 596:     counter = 1
 597:     while target.exists():
 598:         counter += 1
 599:         target = base / f"{Path(safe).stem}-{counter}{Path(safe).suffix}"
 600:     if isinstance(data, str):
 601:         data = data.encode("utf-8")
 602:     target.write_bytes(data)
 603:     return {"path": str(target), "kind": kind, "size": len(data), "source": source}
 604: 
 605: 
 606: def read_text(path: str | Path, limit: int = MAX_READ_BYTES) -> str:
 607:     p = Path(path)
 608:     if not p.is_file():
 609:         return ""
 610:     with p.open("rb") as fh:
 611:         data = fh.read(limit)  # truncate before decoding, never load the whole file
 612:     return data.decode("utf-8", errors="replace")
 613: 
 614: 
 615: def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
 616:     """Case-insensitive regex search across text files under ``root``.
 617: 
 618:     ``SKIP_DIRS`` and the project's ``.bugfixignore`` globs are both honoured.
 619:     """
 620:     try:
 621:         rx = re.compile(pattern, re.IGNORECASE)
 622:     except re.error:
 623:         rx = re.compile(re.escape(pattern), re.IGNORECASE)
 624:     hits: list[dict] = []
 625:     base = Path(root)
 626:     base_resolved = base.resolve()
 627:     ignores = load_bugfixignore(base)
 628:     for path in base.rglob("*"):
 629:         if len(hits) >= limit:
 630:             break
 631:         if not path.is_file():
 632:             continue
 633:         # Only skip directories that are actually *below* root: SKIP_DIRS
 634:         # must not match ancestors of the repo itself.
 635:         parts = path.relative_to(base).parts
 636:         if any(part in SKIP_DIRS for part in parts):
 637:             continue
 638:         if ignores and any(_matches_ignore(part, ignores) for part in parts):
 639:             continue
 640:         # Refuse symlinks that point outside the repository.
 641:         resolved = path.resolve()
 642:         if base_resolved != resolved and base_resolved not in resolved.parents:
 643:             continue
 644:         if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".fbx", ".wav", ".mp3", ".zip"}:
 645:             continue
 646:         try:
 647:             if path.stat().st_size > MAX_GREP_BYTES:
 648:                 continue
 649:             text = read_text(path, limit=MAX_GREP_BYTES)
 650:         except OSError:
 651:             continue
 652:         for lineno, line in enumerate(text.splitlines(), 1):
 653:             if rx.search(line):
 654:                 hits.append(
 655:                     {
 656:                         "file": str(path.relative_to(base)),
 657:                         "line": lineno,
 658:                         "text": line.strip()[:200],
 659:                     }
 660:                 )
 661:                 if len(hits) >= limit:
 662:                     break
 663:     return hits
 664: 
 665: 
===== src/bugfix_loop/runner.py:735-880
 735:     resolved = str(Path(repo).expanduser().resolve())
 736:     digest = hashlib.sha256(resolved.encode("utf-8")).hexdigest()[:16]
 737:     return Path(home).expanduser() / THREADS_DIRNAME / LOCKS_DIRNAME / f"repo-{digest}.lock"
 738: 
 739: 
 740: def _sha256_file(path: Path) -> str:
 741:     digest = hashlib.sha256()
 742:     with path.open("rb") as fh:
 743:         for chunk in iter(lambda: fh.read(65536), b""):
 744:             digest.update(chunk)
 745:     return digest.hexdigest()
 746: 
 747: 
 748: def _file_mode(path: Path) -> int:
 749:     return stat.S_IMODE(path.stat().st_mode)
 750: 
 751: 
 752: def _mode_matches(path: Path, mode: int) -> bool:
 753:     """True when ``path`` carries ``mode`` (on Windows: the read-only bit).
 754: 
 755:     Windows has no POSIX permission bits: ``chmod`` only toggles the
 756:     read-only flag and ``stat`` reports a synthetic mode (0o666 writable /
 757:     0o444 read-only).  Comparing full modes there would reject every write,
 758:     so only the one bit the platform actually stores is asserted.
 759:     """
 760:     actual = _file_mode(path)
 761:     if os.name == "nt":
 762:         return bool(actual & stat.S_IWRITE) == bool(mode & stat.S_IWRITE)
 763:     return actual == mode
 764: 
 765: 
 766: def _assert_no_symlink(repo: Path, rel: str) -> None:
 767:     """Refuse targets whose path (or any parent inside ``repo``) is a symlink.
 768: 
 769:     Checked segment by segment with ``lstat`` semantics: a link is refused no
 770:     matter where it points, because ``patch -p1`` would replace it with a
 771:     regular file and the manifest only models regular files / new files.
 772:     """
 773:     current = Path(repo)
 774:     for part in rel.split("/"):
 775:         current = current / part
 776:         if current.is_symlink():
 777:             raise ValueError(
 778:                 f"refusing to write through symlink: {rel} ({current} is a symlink)"
 779:             )
 780: 
 781: 
 782: def _entry_category(entry) -> str | None:
 783:     """Unsupported category name for one patch entry, or ``None`` if supported."""
 784:     if entry.kind in _UNSUPPORTED_KINDS:
 785:         return entry.kind
 786:     if entry.mode == "120000":
 787:         return "symlink"
 788:     if entry.mode == "160000":
 789:         return "submodule"
 790:     if entry.mode not in (None, "100644", "100755"):
 791:         return f"mode {entry.mode}"
 792:     return None
 793: 
 794: 
 795: def _validate_patch_for_apply(patch: str, declared) -> dict[str, tuple[str, str | None]]:
 796:     """Parse and fully validate the patch body before anything is written.
 797: 
 798:     Returns ``{relative path: (kind, git mode)}``.  Raises ``ValueError`` naming
 799:     the offending category and path, or listing both path sets when the
 800:     ``patch_files`` declaration does not match the patch body.
 801:     """
 802:     entries = parse_patch(patch)
 803:     if not entries:
 804:         raise ValueError("thread has no parseable patch")
 805:     parsed: dict[str, tuple[str, str | None]] = {}
 806:     for entry in entries:
 807:         label = entry.new_path or entry.old_path or "?"
 808:         category = _entry_category(entry)
 809:         if category:
 810:             raise ValueError(f"unsupported patch category {category!r}: {label}")
 811:         if entry.kind == "create":
 812:             if entry.old_path is not None:
 813:                 raise ValueError(
 814:                     f"malformed create entry (old end is not /dev/null): {label}"
 815:                 )
 816:             rel = patch_real_path(entry.new_path or "")
 817:         elif entry.kind == "modify":
 818:             if entry.old_path is None or entry.new_path is None:
 819:                 raise ValueError(f"malformed modify entry (missing old/new end): {label}")
 820:             old_rel = patch_real_path(entry.old_path)
 821:             new_rel = patch_real_path(entry.new_path)
 822:             if old_rel != new_rel:
 823:                 raise ValueError(
 824:                     f"unsupported patch category 'rename': {old_rel} -> {new_rel}"
 825:                 )
 826:             rel = new_rel
 827:         else:  # pragma: no cover - every kind is classified above
 828:             raise ValueError(f"unsupported patch category {entry.kind!r}: {label}")
 829:         parsed[check_rel_path(rel)] = (entry.kind, entry.mode)
 830: 
 831:     declared_set = {check_rel_path(rel) for rel in declared or []}
 832:     if set(parsed) != declared_set:
 833:         raise ValueError(
 834:             "patch_files declaration does not match the patch body: "
 835:             f"declared={sorted(declared_set)} parsed={sorted(parsed)}"
 836:         )
 837:     return parsed
 838: 
 839: 
 840: def _run_patch_cmd(cmd: str, repo: Path, patch: str) -> tuple[int, str]:
 841:     code, output = run_cmd(cmd, cwd=str(repo), input_text=patch)
 842:     return code, f"$ {cmd}\n{output}".rstrip()
 843: 
 844: 
 845: def _patch_commands(repo: Path) -> tuple[str, str, bool]:
 846:     """(check command, real command, is_git_worktree) for ``repo``."""
 847:     if (repo / ".git").exists():
 848:         return "git apply --check", "git apply", True
 849:     # -N (--forward) makes an already-applied patch a hard error instead of
 850:     # silently reversing it; the rest keeps rejects/backups out of the repo.
 851:     flags = "-N --batch --no-backup-if-mismatch --reject-file=-"
 852:     return f"patch --dry-run -p1 {flags}", f"patch -p1 {flags}", False
 853: 
 854: 
 855: def _tree_snapshot(root: Path) -> dict[str, tuple]:
 856:     """Files and symlinks under ``root`` keyed by posix relative path."""
 857:     snapshot: dict[str, tuple] = {}
 858:     for path in sorted(Path(root).rglob("*")):
 859:         rel = path.relative_to(root).as_posix()
 860:         if path.is_symlink():
 861:             snapshot[rel] = ("link", os.readlink(path))
 862:         elif path.is_file():
 863:             snapshot[rel] = ("file", _sha256_file(path), _file_mode(path))
 864:     return snapshot
 865: 
 866: 
 867: def _backend_targets(repo: Path, patch: str, parsed: dict, real_cmd: str) -> set[str]:
 868:     """Paths the *backend* actually changes, measured by applying in a copy.
 869: 
 870:     The parser never certifies itself: the patch is applied with the real
 871:     command inside a throw-away copy and the before/after snapshot diff must
 872:     equal the parsed target set.  Any mismatch (or an apply failure there) is
 873:     a hard error before the real repository is touched.
 874:     """
 875:     with repo_sandbox(repo) as sandbox:
 876:         for rel in parsed:
 877:             (sandbox / rel).parent.mkdir(parents=True, exist_ok=True)
 878:         before = _tree_snapshot(sandbox)
 879:         code, output = run_cmd(real_cmd, cwd=str(sandbox), input_text=patch)
 880:         if code != 0:
===== tests/test_probe.py:1-130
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
  15: 
  16: sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
  17: 
  18: from bugfix_loop import dap, probe  # noqa: E402
  19: 
  20: 
  21: class FakeAdapter(probe.DebugAdapter):
  22:     name = "fake"
  23: 
  24:     def __init__(self, frames=(), scopes=(), variables=()):
  25:         self.frames = list(frames)
  26:         self.scopes = list(scopes)
  27:         self.variables = list(variables)
  28: 
  29:     def get_stack(self):
  30:         return self.frames
  31: 
  32:     def get_scopes(self, frame_id):
  33:         return self.scopes
  34: 
  35:     def get_variables(self, variables_reference):
  36:         return self.variables
  37: 
  38: 
  39: class ProbeDumpTests(unittest.TestCase):
  40:     def test_null_adapter_is_explicit(self):
  41:         adapter = probe.get_debug_adapter()
  42:         self.assertIsInstance(adapter, probe.NullDebugAdapter)
  43:         with self.assertRaises(probe.DebugAdapterError):
  44:             adapter.start(target="x")
  45: 
  46:     def test_registry(self):
  47:         probe.register_debug_adapter("fake-test", FakeAdapter)
  48:         try:
  49:             self.assertIsInstance(probe.get_debug_adapter("fake-test"), FakeAdapter)
  50:             self.assertIn("fake-test", probe.adapter_names())
  51:         finally:
  52:             probe._ADAPTERS.pop("fake-test", None)
  53:         with self.assertRaises(ValueError):
  54:             probe.get_debug_adapter("nope")
  55: 
  56:     def test_collect_dump_caps_and_marks_truncated(self):
  57:         frames = [
  58:             {"frame_id": i, "name": f"f{i}", "file": "a.py", "line": i}
  59:             for i in range(probe.MAX_FRAMES + 5)
  60:         ]
  61:         scopes = [{"name": "locals", "variables_reference": 1}]
  62:         variables = [
  63:             {"name": f"v{i}", "type": "int", "value": str(i)}
  64:             for i in range(probe.MAX_VARIABLES_PER_SCOPE + 5)
  65:         ]
  66:         dump = probe.collect_dump(
  67:             FakeAdapter(frames, scopes, variables),
  68:             target="game",
  69:             breakpoint={"file": "a.py", "line": 3},
  70:             stopped_reason="exception",
  71:         )
  72:         self.assertEqual(len(dump["stack"]), probe.MAX_FRAMES)
  73:         self.assertEqual(
  74:             len(dump["scopes"][0]["variables"]), probe.MAX_VARIABLES_PER_SCOPE
  75:         )
  76:         self.assertTrue(dump["truncated"])
  77:         probe.validate_dump(dump)
  78: 
  79:     def test_validate_dump_rejects_bad_shape(self):
  80:         good = probe.make_dump(
  81:             adapter="fake", target="t", breakpoint={}, stack=[], scopes=[]
  82:         )
  83:         probe.validate_dump(good)
  84:         mutators = {
  85:             "missing field": lambda d: d.pop("stack"),
  86:             "newer version": lambda d: d.update(schema_version=99),
  87:             "wrong type": lambda d: d.update(adapter=1),
  88:             "bool as int": lambda d: d.update(schema_version=True),
  89:             "int as bool": lambda d: d.update(truncated=1),
  90:             "bad frame": lambda d: d.update(stack=[{"name": "no-id"}]),
  91:             "bad scope": lambda d: d.update(scopes=[{"name": "x"}]),
  92:         }
  93:         for label, mutate in mutators.items():
  94:             with self.subTest(label):
  95:                 bad = json.loads(json.dumps(good))
  96:                 mutate(bad)
  97:                 with self.assertRaises(ValueError):
  98:                     probe.validate_dump(bad)
  99: 
 100:     def test_write_and_load_roundtrip(self):
 101:         with tempfile.TemporaryDirectory() as tmp:
 102:             first = probe.make_dump(
 103:                 adapter="fake", target="t", breakpoint={}, stack=[], scopes=[]
 104:             )
 105:             second = probe.make_dump(
 106:                 adapter="fake", target="t2", breakpoint={}, stack=[], scopes=[]
 107:             )
 108:             path = probe.write_dump(tmp, first)
 109:             probe.write_dump(tmp, second)
 110:             self.assertTrue(path.is_file())
 111:             loaded = probe.load_debug_dumps(tmp)
 112:             self.assertEqual([dump["target"] for dump in loaded], ["t", "t2"])
 113: 
 114:     def test_corrupt_dump_is_ignored(self):
 115:         with tempfile.TemporaryDirectory() as tmp:
 116:             directory = probe.debug_dir(tmp)
 117:             directory.mkdir(parents=True)
 118:             (directory / "dump-1.json").write_text("{not json", encoding="utf-8")
 119:             (directory / "dump-2.json").write_text(
 120:                 json.dumps({"schema_version": probe.DUMP_SCHEMA_VERSION}),
 121:                 encoding="utf-8",
 122:             )
 123:             self.assertEqual(probe.load_debug_dumps(tmp), [])
 124: 
 125:     def test_summarize_is_bounded_and_mentions_top_frame(self):
 126:         dump = probe.make_dump(
 127:             adapter="fake",
 128:             target="game.exe",
 129:             stopped_reason="exception",
 130:             breakpoint={"file": "a.py", "line": 3},
===== tests/test_bugfix_loop.py:1-105
   1: """End-to-end tests for the bugfix loop.
   2: 
   3: Runs on the zero-dependency minigraph engine with the deterministic
   4: ``MockLLM``: no network, no pytest, no langgraph needed.
   5: 
   6:     PYTHONPATH=src python3 -m unittest discover -s tests -v
   7: 
   8: ``python3`` is the POSIX spelling: on Windows use ``python``.  Subprocess test
   9: commands inside the suite use ``sys.executable`` instead of either name.
  10: """
  11: 
  12: from __future__ import annotations
  13: 
  14: import contextlib
  15: import io
  16: import json
  17: import math
  18: import multiprocessing
  19: import os
  20: import shutil
  21: import sys
  22: import tempfile
  23: import threading
  24: import time
  25: import unittest
  26: from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
  27: from pathlib import Path
  28: from unittest import mock
  29: 
  30: sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
  31: 
  32: from bugfix_loop import llm as llm_mod  # noqa: E402
  33: from bugfix_loop import adapters as adapters_mod  # noqa: E402
  34: from bugfix_loop import runner as runner_mod  # noqa: E402
  35: from bugfix_loop import tools as tools_mod  # noqa: E402
  36: from bugfix_loop.llm import (  # noqa: E402
  37:     AnthropicLLM,
  38:     LLMPermanentError,
  39:     LLMResponseError,
  40:     LLMTransientError,
  41:     MockLLM,
  42:     OpenAICompatLLM,
  43: )
  44: from bugfix_loop.minigraph import END, StateGraph  # noqa: E402
  45: from bugfix_loop.runner import (  # noqa: E402
  46:     inspect as inspect_thread,
  47:     load_state,
  48:     run_task,
  49:     resume,
  50:     validate_thread_id,
  51: )
  52: from bugfix_loop.runtime import HAS_LANGGRAPH  # noqa: E402
  53: 
  54: #: The system ``patch`` backs verify/apply on non-git trees; tests that reach
  55: #: it skip where it is unavailable (e.g. the windows-latest CI runner).
  56: requires_patch = unittest.skipUnless(
  57:     shutil.which("patch"), "system 'patch' command not available"
  58: )
  59: 
  60: COMPUTE_PY = '''"""Score helper with an off-by-one defect."""
  61: 
  62: 
  63: def score(records):
  64:     return records[0] + len(records[1:])
  65: 
  66: 
  67: def total(records):
  68:     """Unrelated helper: keeps the fixture realistic for patch context."""
  69:     return sum(records)
  70: '''
  71: 
  72: #: A genuine defect test: the empty-input assertion is red on COMPUTE_PY and
  73: #: green once MockLLM's guard-clause patch is applied.
  74: TEST_PASS = '''import unittest
  75: 
  76: from src.compute import score
  77: 
  78: 
  79: class ScoreTest(unittest.TestCase):
  80:     def test_score(self):
  81:         self.assertEqual(score([5, 6]), 6)
  82: 
  83:     def test_empty(self):
  84:         self.assertEqual(score([]), 0)
  85: 
  86: 
  87: if __name__ == "__main__":
  88:     unittest.main()
  89: '''
  90: 
  91: TEST_ALWAYS_GREEN = '''import unittest
  92: 
  93: 
  94: class GreenTest(unittest.TestCase):
  95:     def test_ok(self):
  96:         self.assertTrue(True)
  97: '''
  98: 
  99: 
 100: TEST_FAIL = '''import unittest
 101: 
 102: 
 103: class BrokenTest(unittest.TestCase):
 104:     def test_broken(self):
 105:         self.assertEqual(1, 2)

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n \"inspect|artifact_manifest|_RESULT_FIELDS|JSON|schema_version|artifacts\" README.md src/bugfix_loop/runner.py; rg -n \"collect_dump|validate_dump|Content-Length|timeout|stop\\(\" tests/test_probe.py tests/test_uloop.py tests/fake_dap_adapter.py tests/fake_uloop.py; rg -n \"def _ignore|def archive_artifact|def run_cmd|def load_bugfixignore|def grep_repo\" src/bugfix_loop/tools.py" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 282ms:
README.md:90:| `bugfix-loop inspect THREAD_ID` | 绾跨▼鎽樿锛坰tatus/attempts/category/review_verdict/report/artifacts/log 灏鹃儴 10 鏉★級 |
README.md:94:杈撳嚭锛歴tdout 涓?JSON锛坄indent=2`锛宍ensure_ascii=false`锛夈€俙run` / `resume` 鐨勭粨鏋滃瓧娈碉細
README.md:98:review_verdict, patch_files, report, artifacts
README.md:103:閫€鍑虹爜锛歚0` 鎴愬姛鎵ц锛堝惈 `status == "failed"` 鐨勪笟鍔″け璐ワ級锛沗1` 杩愯閿欒锛堜换鍔?绾跨▼涓嶅瓨鍦ㄣ€丣SON 闈炴硶绛夛紝鍘熷洜鍐?stderr锛夈€?
README.md:108:<home>/.bugfix-loop/threads/<thread_id>/state.json              # 瀹屾暣鐘舵€侊紝resume/inspect 鐨勪緷鎹?
README.md:114:宸茬煡闄愬埗锛氬苟鍙?`resume` / `run` 鍚屼竴绾跨▼鐢辩嚎绋嬮攣锛坄<thread_dir>/.lock`锛変覆琛屽寲锛涚瓑閿佽秴鏃惰 `BUGFIX_THREAD_LOCK_TIMEOUT`锛堥粯璁?10 绉掞紝瓒呮椂鎸夎繍琛岄敊璇€€鍑虹爜 1锛夈€俙inspect` 鏄函璇伙紝涓嶅弬涓庡姞閿併€傝法鏈哄櫒鍏变韩鐩綍锛圢FS 绛夛級涓婄殑閿佽涔変笉鍋氫繚璇併€俉indows 鐨?`msvcrt` 閿佸垎鏀敱 `windows-latest` CI 鐪熻窇锛圥ython 3.12锛夛紱琚寔鏈夌殑閿佹枃浠跺湪 Windows 涓婃棤娉曞垹闄わ紝绌虹嚎绋嬬洰褰曟竻鐞嗘槸 best-effort銆?
README.md:156:浜哄鏀惧湪 CLI 灞傝€屼笉鏄?LangGraph 鐨?`interrupt`锛歚gate` 鑺傜偣鍙啓 `status = awaiting_approval` 骞舵妸鐘舵€佸瓨杩?`state.json`锛宍resume` 鍦ㄦ柊杩涚▼閲岃鍥炵姸鎬併€佹敼 `phase` 鍚庨噸鏂?`invoke`銆傝繖鏍疯法杩涚▼鎭㈠涓嶄緷璧?checkpointer / sqlite saver锛屼篃涓嶈姹備袱娆¤皟鐢ㄥ叡浜?Python 杩涚▼锛沗inspect` 鍚屾牱鏄函璇绘枃浠躲€?
src/bugfix_loop/runner.py:5:cross-process checkpoint shared by ``run`` / ``resume`` / ``inspect``, which
src/bugfix_loop/runner.py:64:_RESULT_FIELDS = (
src/bugfix_loop/runner.py:74:    "artifacts",
src/bugfix_loop/runner.py:437:    """Read a task JSON file, fill defaults and validate field types.
src/bugfix_loop/runner.py:447:        raise ValueError(f"task file must contain a JSON object: {path}")
src/bugfix_loop/runner.py:495:            raise ValueError(f"state field {key!r} is not JSON-serialisable")
src/bugfix_loop/runner.py:497:    clean["schema_version"] = STATE_SCHEMA_VERSION
src/bugfix_loop/runner.py:522:        raise ValueError(f"thread {thread_id!r} state is not a JSON object: {path}")
src/bugfix_loop/runner.py:533:    version = state.get("schema_version", 1)
src/bugfix_loop/runner.py:536:            f"thread {thread_id!r} has an invalid schema_version: {version!r}"
src/bugfix_loop/runner.py:541:            f"(schema_version={version}, this build supports up to "
src/bugfix_loop/runner.py:549:                f"thread {thread_id!r} has schema_version={version} but no "
src/bugfix_loop/runner.py:554:    migrated["schema_version"] = STATE_SCHEMA_VERSION
src/bugfix_loop/runner.py:563:    return {field: state.get(field) for field in _RESULT_FIELDS}
src/bugfix_loop/runner.py:604:    artifacts_dir = thread_dir(home, thread_id)
src/bugfix_loop/runner.py:607:        if artifacts_dir.exists() and any(
src/bugfix_loop/runner.py:608:            child.name != LOCK_FILENAME for child in artifacts_dir.iterdir()
src/bugfix_loop/runner.py:611:                f"thread directory already exists and is not empty: {artifacts_dir}; "
src/bugfix_loop/runner.py:614:        artifacts_dir.mkdir(parents=True, exist_ok=True)
src/bugfix_loop/runner.py:621:            "artifacts_dir": str(artifacts_dir),
src/bugfix_loop/runner.py:622:            "artifacts": [],
src/bugfix_loop/runner.py:665:        state["artifacts_dir"] = str(thread_dir(home, thread_id))
src/bugfix_loop/runner.py:693:def inspect(thread_id: str, home: str | Path = ".") -> dict:
src/bugfix_loop/runner.py:705:        "artifacts": state.get("artifacts"),
src/bugfix_loop/runner.py:706:        "artifact_manifest": state.get("artifact_manifest") or [],
tests/test_uloop.py:56:        self._env.stop()
tests/test_uloop.py:86:        dump = probe.collect_dump(
tests/test_uloop.py:92:        probe.validate_dump(dump)
tests/fake_dap_adapter.py:37:    sys.stdout.buffer.write(b"Content-Length: " + str(len(body)).encode() + b"\r\n\r\n" + body)
tests/test_probe.py:56:    def test_collect_dump_caps_and_marks_truncated(self):
tests/test_probe.py:66:        dump = probe.collect_dump(
tests/test_probe.py:77:        probe.validate_dump(dump)
tests/test_probe.py:79:    def test_validate_dump_rejects_bad_shape(self):
tests/test_probe.py:83:        probe.validate_dump(good)
tests/test_probe.py:98:                    probe.validate_dump(bad)
tests/test_probe.py:152:        self.assertTrue(raw.startswith(b"Content-Length: "))
tests/test_probe.py:159:            "bad length": b"Content-Length: nope\r\n\r\n{}",
tests/test_probe.py:160:            "truncated body": b"Content-Length: 10\r\n\r\n{}",
tests/test_probe.py:161:            "invalid json": b"Content-Length: 4\r\n\r\nnope",
tests/test_probe.py:162:            "not an object": b"Content-Length: 2\r\n\r\n[]",
tests/test_probe.py:173:        adapter = probe.DAPDebugAdapter(command, timeout=10)
tests/test_probe.py:179:            dump = probe.collect_dump(
tests/test_probe.py:185:            probe.validate_dump(dump)
tests/test_probe.py:193:            adapter.stop()
41:def run_cmd(
548:def load_bugfixignore(root: str | Path) -> list[str]:
570:def _ignore_matcher(patterns):
572:    def _ignore(directory, names):
578:def archive_artifact(
615:def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:

codex
VERDICT: adjust

## MUST_FIX

- `src/bugfix_loop/dap.py:37-41` 鈥?**涓嶅畬鏁寸殑 DAP header EOF 琚綋鎴愭甯?EOF銆?* 鑻ユ祦璇诲埌 `Content-Length: 3` 鍚庣洿鎺ョ粨鏉燂紝`read_message` 杩斿洖 `None`锛岃€屼笉鏄姤鍛婃埅鏂抚锛涜皟鐢ㄦ柟浼氭妸鎹熷潖娑堟伅褰撲綔杩炴帴姝ｅ父鍏抽棴銆?*鏈熸湜琛屼负锛?*浠呭湪灏氭湭璇诲埌浠讳綍 header 瀛楄妭鏃舵帴鍙楀共鍑€ EOF锛沨eader 宸插紑濮嬩絾鏈畬鎴愭椂鎶涘嚭 `DAPError`銆?*楠岃瘉鏂规硶锛?*鏂板 `read_message(io.BytesIO(b"Content-Length: 3"))` 鐨勬柇瑷€銆?*鍙瘉浼垽鎹細**璇ヨ緭鍏ヨ嫢杩斿洖 `None`锛岄棶棰樹粛瀛樺湪锛涜嫢鎶涘嚭 `DAPError`锛屽垯姝ら」宸蹭慨澶嶃€?
- `src/bugfix_loop/probe.py:186-213, 230-253` 鈥?**dump 鏍￠獙鍜屾敹闆嗘病鏈夎鐩栧畬鏁寸殑澶у皬杈圭晫銆?* `validate_dump` 鍙鏌ュ熀鏈被鍨嬪拰閮ㄥ垎宓屽缁撴瀯锛沗write_dump` 鍥犳鍙帴鍙楄秴闀垮€兼垨瓒呭ぇ鍒楄〃銆俙collect_dump` 闄愬埗浜嗗抚鏁板拰姣忎釜 scope 鐨勫彉閲忔暟锛屽嵈娌℃湁闄愬埗 scope 鎬绘暟銆?*鏈熸湜琛屼负锛?*鏍￠獙鎷掔粷瓒呭嚭绾﹀畾闀垮害/鏁伴噺鐨?dump锛屾敹闆嗚繃绋嬩篃闄愬埗 scope 鏁伴噺骞舵爣璁?`truncated`銆?*楠岃瘉鏂规硶锛?*鍒嗗埆鐢ㄨ秴闀垮彉閲忓€肩洿鎺ヨ皟鐢?`write_dump`锛屼互鍙婄敤杩斿洖澶ч噺 scopes 鐨勫亣 adapter 璋冪敤 `collect_dump`銆?*鍙瘉浼垽鎹細**鑻ヨ秴闄愭暟鎹粛琚寔涔呭寲锛屾垨澶ч噺 scopes 鏈彈闄愪笖鏈爣璁版埅鏂紝姝ら」鎴愮珛銆?
- `src/bugfix_loop/probe.py:392-410, 499-517` 鈥?**DAP 鍚姩鎻℃墜澶辫触鏃朵笉浼氳嚜鍔ㄦ竻鐞嗗瓙杩涚▼銆?* 杩涚▼鍚姩鍚庯紝`initialize`銆乣launch/attach` 鎴栫瓑寰?`initialized` 澶辫触浼氱洿鎺ュ悜涓婃姏閿欙紱`start` 娌℃湁娓呯悊璺緞銆傝嫢 adapter 鍗′綇鎴栧搷搴旀崯鍧忥紝瀛愯繘绋嬪彲鑳界暀瀛樸€俙stop` 鍦?`kill()` 鍚庝篃娌℃湁绛夊緟杩涚▼閫€鍑烘垨 join reader 绾跨▼銆?*鏈熸湜琛屼负锛?*鍚姩澶辫触鏃舵竻鐞嗚繘绋嬨€佺閬撳拰 reader 绾跨▼锛涘仠姝㈡椂纭杩涚▼宸查€€鍑恒€?*楠岃瘉鏂规硶锛?*鐢ㄤ笉鍝嶅簲鐨勫亣 DAP 瀛愯繘绋嬭Е鍙戝惎鍔ㄨ秴鏃讹紝妫€鏌ヨ繘绋嬬粓姝笖 reader 绾跨▼缁撴潫銆?*鍙瘉浼垽鎹細**鑻ュ惎鍔ㄥけ璐ュ悗瀛愯繘绋嬩粛瀛樻椿锛屾垨鍋滄鍚?reader 绾跨▼浠嶅瓨娲伙紝姝ら」鎴愮珛銆?
- `src/bugfix_loop/tools.py:548-575, 627-639` 鈥?**`.bugfixignore` 涓嶈兘鍖归厤甯︾洰褰曠殑 glob銆?* 鍖归厤鍣ㄩ€愪釜姣旇緝璺緞缁勪欢锛屽洜姝?`logs/*.log` 姘歌繙涓嶄細鍖归厤缁勪欢 `a.log`锛涘悓涓€鍥炶皟涔熷拷鐣?`directory` 鍙傛暟锛屾棤娉曟寜浠撳簱鐩稿璺緞瑙ｉ噴妯″紡銆俁EADME 鎵胯鐨勬槸 glob锛屼絾鏂板娴嬭瘯鍙鐩?`build/` 鍜屾棤鐩綍鐨?`*.log`銆?*鏈熸湜琛屼负锛?*鏀寔 README 鎵€鎸囩殑浠撳簱鐩稿 glob锛屽苟璁?sandbox 澶嶅埗涓?`grep_repo` 浣跨敤涓€鑷寸粨鏋溿€?*楠岃瘉鏂规硶锛?*娣诲姞 `logs/*.log`锛岀‘璁?`logs/a.log` 琚烦杩囷紝鑰屽叾浠栫洰褰曠殑鏂囦欢鎸夋ā寮忚鍒欎繚鐣欍€?*鍙瘉浼垽鎹細**鑻ヨ妯″紡鍦ㄥ鍒舵垨鎼滅储涓粛鍖归厤涓嶅埌鐩爣鏂囦欢锛屾椤规垚绔嬨€?
- `README.md:90-98` 鈥?**鏂板鐨?inspect 瀛楁娌℃湁鍚屾鍒?CLI 鏂囨。銆?* `runner.inspect()` 鏂板杩斿洖 `artifact_manifest`锛孯EADME 鐨?inspect 鎽樿鍜岃緭鍑哄瓧娈佃鏄庝粛鏈垪鍑哄畠銆備换鍔?JSON 浣跨敤鐨?`artifact_globs` 涔熸湭鍒楀叆鏂板瀛楁璇存槑銆?*鏈熸湜琛屼负锛?*README 鏄庣‘璇存槑鏂板瀛楁鍙婂叾鐢ㄩ€旓紝淇濇寔 CLI/JSON 濂戠害鏂囨。瀹屾暣銆?*楠岃瘉鏂规硶锛?*瀵圭収 `runner.inspect()` 杩斿洖閿拰浠诲姟瀛楁璇存槑妫€鏌?README銆?*鍙瘉浼垽鎹細**鑻ユ枃妗ｄ粛鏈彁鍙?`artifact_manifest` 鎴?`artifact_globs`锛屾椤规垚绔嬨€?
## OPTIONAL

- `src/bugfix_loop/uloop.py:34-45, 117-122` 鈥?`_parse_json` 鑳借В鏋愬璞★紝浣嗘病鏈夋牎楠?`Ready` 蹇呴』鏄竷灏斿€硷紱`"Ready": "false"` 浼氳褰撲綔鐪熷€硷紝瀵艰嚧 adapter 璇垽 Unity 宸插氨缁€傚缓璁鐘舵€佸瓧娈靛仛绫诲瀷鏍￠獙銆?*鏈熸湜琛屼负锛?*浠呮帴鍙楁槑纭殑 JSON 甯冨皵 `true`銆?*楠岃瘉鏂规硶锛?*鍋?CLI 杩斿洖瀛楃涓?`"false"`锛岀‘璁?`start()` 鎷掔粷缁х画銆?*鍙瘉浼垽鎹細**鑻ヨ鍝嶅簲浠嶈兘閫氳繃 ready 妫€鏌ワ紝姝ら」鎴愮珛銆?
- `tests/test_engine_parity.py:87-88, 191` 鈥?`_TIMING_RE` 浼氬垹闄ゆ墍鏈夊尮閰?`in <鏁板瓧>s` 鐨勬枃鏈紝涓嶉檺浜?unittest 璁℃椂锛屽彲鑳芥妸鐪熷疄杈撳嚭宸紓涔熷綊涓€鍖栨帀銆傚缓璁妸娓呮礂闄愬埗鍦ㄦ槑纭殑 unittest timing 琛屻€?*鏈熸湜琛屼负锛?*鍙拷鐣ュ紩鎿庤繍琛屼骇鐢熺殑闈炵‘瀹氭椂闂村瓧娈点€?*楠岃瘉鏂规硶锛?*姣旇緝涓€娈靛寘鍚湁鎰忎箟鏂囨湰 `completed in 3s` 鐨勮緭鍑猴紝纭瀹冧笉浼氳娓呮礂銆?*鍙瘉浼垽鎹細**鑻ヨ鏂囨湰琚浛鎹㈡垚 `in <t>s`锛屾椤规垚绔嬨€?
## NOTES

- `_RESULT_FIELDS` 鏈敼鍔紝`save_state` 閫氳繃鏂板瓧鍏告坊鍔?`schema_version`锛屾病鏈変慨鏀逛紶鍏ョ殑 state锛沗run_cmd` 鐨勯粯璁よ緭鍑轰笂闄愪粛涓?20,000 瀛楃銆?- DAP 娴嬭瘯鐨勬垚鍔熻矾寰勪娇鐢?`finally` 璋冪敤 `stop()`锛涘綋鍓嶇己鍙ｉ泦涓湪鍚姩澶辫触娓呯悊鍜岀嚎绋嬮€€鍑洪獙璇併€?- 鏈鏈繍琛岄獙鏀跺懡浠わ紱浠ヤ笂缁撹鏉ヨ嚜瀵圭収 `ec6a5a1` 鐨勫彧璇讳唬鐮佷笌娴嬭瘯瀹℃煡銆?hook: Stop
hook: Stop Failed
tokens used
71,008
VERDICT: adjust

## MUST_FIX

- `src/bugfix_loop/dap.py:37-41` 鈥?**涓嶅畬鏁寸殑 DAP header EOF 琚綋鎴愭甯?EOF銆?* 鑻ユ祦璇诲埌 `Content-Length: 3` 鍚庣洿鎺ョ粨鏉燂紝`read_message` 杩斿洖 `None`锛岃€屼笉鏄姤鍛婃埅鏂抚锛涜皟鐢ㄦ柟浼氭妸鎹熷潖娑堟伅褰撲綔杩炴帴姝ｅ父鍏抽棴銆?*鏈熸湜琛屼负锛?*浠呭湪灏氭湭璇诲埌浠讳綍 header 瀛楄妭鏃舵帴鍙楀共鍑€ EOF锛沨eader 宸插紑濮嬩絾鏈畬鎴愭椂鎶涘嚭 `DAPError`銆?*楠岃瘉鏂规硶锛?*鏂板 `read_message(io.BytesIO(b"Content-Length: 3"))` 鐨勬柇瑷€銆?*鍙瘉浼垽鎹細**璇ヨ緭鍏ヨ嫢杩斿洖 `None`锛岄棶棰樹粛瀛樺湪锛涜嫢鎶涘嚭 `DAPError`锛屽垯姝ら」宸蹭慨澶嶃€?
- `src/bugfix_loop/probe.py:186-213, 230-253` 鈥?**dump 鏍￠獙鍜屾敹闆嗘病鏈夎鐩栧畬鏁寸殑澶у皬杈圭晫銆?* `validate_dump` 鍙鏌ュ熀鏈被鍨嬪拰閮ㄥ垎宓屽缁撴瀯锛沗write_dump` 鍥犳鍙帴鍙楄秴闀垮€兼垨瓒呭ぇ鍒楄〃銆俙collect_dump` 闄愬埗浜嗗抚鏁板拰姣忎釜 scope 鐨勫彉閲忔暟锛屽嵈娌℃湁闄愬埗 scope 鎬绘暟銆?*鏈熸湜琛屼负锛?*鏍￠獙鎷掔粷瓒呭嚭绾﹀畾闀垮害/鏁伴噺鐨?dump锛屾敹闆嗚繃绋嬩篃闄愬埗 scope 鏁伴噺骞舵爣璁?`truncated`銆?*楠岃瘉鏂规硶锛?*鍒嗗埆鐢ㄨ秴闀垮彉閲忓€肩洿鎺ヨ皟鐢?`write_dump`锛屼互鍙婄敤杩斿洖澶ч噺 scopes 鐨勫亣 adapter 璋冪敤 `collect_dump`銆?*鍙瘉浼垽鎹細**鑻ヨ秴闄愭暟鎹粛琚寔涔呭寲锛屾垨澶ч噺 scopes 鏈彈闄愪笖鏈爣璁版埅鏂紝姝ら」鎴愮珛銆?
- `src/bugfix_loop/probe.py:392-410, 499-517` 鈥?**DAP 鍚姩鎻℃墜澶辫触鏃朵笉浼氳嚜鍔ㄦ竻鐞嗗瓙杩涚▼銆?* 杩涚▼鍚姩鍚庯紝`initialize`銆乣launch/attach` 鎴栫瓑寰?`initialized` 澶辫触浼氱洿鎺ュ悜涓婃姏閿欙紱`start` 娌℃湁娓呯悊璺緞銆傝嫢 adapter 鍗′綇鎴栧搷搴旀崯鍧忥紝瀛愯繘绋嬪彲鑳界暀瀛樸€俙stop` 鍦?`kill()` 鍚庝篃娌℃湁绛夊緟杩涚▼閫€鍑烘垨 join reader 绾跨▼銆?*鏈熸湜琛屼负锛?*鍚姩澶辫触鏃舵竻鐞嗚繘绋嬨€佺閬撳拰 reader 绾跨▼锛涘仠姝㈡椂纭杩涚▼宸查€€鍑恒€?*楠岃瘉鏂规硶锛?*鐢ㄤ笉鍝嶅簲鐨勫亣 DAP 瀛愯繘绋嬭Е鍙戝惎鍔ㄨ秴鏃讹紝妫€鏌ヨ繘绋嬬粓姝笖 reader 绾跨▼缁撴潫銆?*鍙瘉浼垽鎹細**鑻ュ惎鍔ㄥけ璐ュ悗瀛愯繘绋嬩粛瀛樻椿锛屾垨鍋滄鍚?reader 绾跨▼浠嶅瓨娲伙紝姝ら」鎴愮珛銆?
- `src/bugfix_loop/tools.py:548-575, 627-639` 鈥?**`.bugfixignore` 涓嶈兘鍖归厤甯︾洰褰曠殑 glob銆?* 鍖归厤鍣ㄩ€愪釜姣旇緝璺緞缁勪欢锛屽洜姝?`logs/*.log` 姘歌繙涓嶄細鍖归厤缁勪欢 `a.log`锛涘悓涓€鍥炶皟涔熷拷鐣?`directory` 鍙傛暟锛屾棤娉曟寜浠撳簱鐩稿璺緞瑙ｉ噴妯″紡銆俁EADME 鎵胯鐨勬槸 glob锛屼絾鏂板娴嬭瘯鍙鐩?`build/` 鍜屾棤鐩綍鐨?`*.log`銆?*鏈熸湜琛屼负锛?*鏀寔 README 鎵€鎸囩殑浠撳簱鐩稿 glob锛屽苟璁?sandbox 澶嶅埗涓?`grep_repo` 浣跨敤涓€鑷寸粨鏋溿€?*楠岃瘉鏂规硶锛?*娣诲姞 `logs/*.log`锛岀‘璁?`logs/a.log` 琚烦杩囷紝鑰屽叾浠栫洰褰曠殑鏂囦欢鎸夋ā寮忚鍒欎繚鐣欍€?*鍙瘉浼垽鎹細**鑻ヨ妯″紡鍦ㄥ鍒舵垨鎼滅储涓粛鍖归厤涓嶅埌鐩爣鏂囦欢锛屾椤规垚绔嬨€?
- `README.md:90-98` 鈥?**鏂板鐨?inspect 瀛楁娌℃湁鍚屾鍒?CLI 鏂囨。銆?* `runner.inspect()` 鏂板杩斿洖 `artifact_manifest`锛孯EADME 鐨?inspect 鎽樿鍜岃緭鍑哄瓧娈佃鏄庝粛鏈垪鍑哄畠銆備换鍔?JSON 浣跨敤鐨?`artifact_globs` 涔熸湭鍒楀叆鏂板瀛楁璇存槑銆?*鏈熸湜琛屼负锛?*README 鏄庣‘璇存槑鏂板瀛楁鍙婂叾鐢ㄩ€旓紝淇濇寔 CLI/JSON 濂戠害鏂囨。瀹屾暣銆?*楠岃瘉鏂规硶锛?*瀵圭収 `runner.inspect()` 杩斿洖閿拰浠诲姟瀛楁璇存槑妫€鏌?README銆?*鍙瘉浼垽鎹細**鑻ユ枃妗ｄ粛鏈彁鍙?`artifact_manifest` 鎴?`artifact_globs`锛屾椤规垚绔嬨€?
## OPTIONAL

- `src/bugfix_loop/uloop.py:34-45, 117-122` 鈥?`_parse_json` 鑳借В鏋愬璞★紝浣嗘病鏈夋牎楠?`Ready` 蹇呴』鏄竷灏斿€硷紱`"Ready": "false"` 浼氳褰撲綔鐪熷€硷紝瀵艰嚧 adapter 璇垽 Unity 宸插氨缁€傚缓璁鐘舵€佸瓧娈靛仛绫诲瀷鏍￠獙銆?*鏈熸湜琛屼负锛?*浠呮帴鍙楁槑纭殑 JSON 甯冨皵 `true`銆?*楠岃瘉鏂规硶锛?*鍋?CLI 杩斿洖瀛楃涓?`"false"`锛岀‘璁?`start()` 鎷掔粷缁х画銆?*鍙瘉浼垽鎹細**鑻ヨ鍝嶅簲浠嶈兘閫氳繃 ready 妫€鏌ワ紝姝ら」鎴愮珛銆?
- `tests/test_engine_parity.py:87-88, 191` 鈥?`_TIMING_RE` 浼氬垹闄ゆ墍鏈夊尮閰?`in <鏁板瓧>s` 鐨勬枃鏈紝涓嶉檺浜?unittest 璁℃椂锛屽彲鑳芥妸鐪熷疄杈撳嚭宸紓涔熷綊涓€鍖栨帀銆傚缓璁妸娓呮礂闄愬埗鍦ㄦ槑纭殑 unittest timing 琛屻€?*鏈熸湜琛屼负锛?*鍙拷鐣ュ紩鎿庤繍琛屼骇鐢熺殑闈炵‘瀹氭椂闂村瓧娈点€?*楠岃瘉鏂规硶锛?*姣旇緝涓€娈靛寘鍚湁鎰忎箟鏂囨湰 `completed in 3s` 鐨勮緭鍑猴紝纭瀹冧笉浼氳娓呮礂銆?*鍙瘉浼垽鎹細**鑻ヨ鏂囨湰琚浛鎹㈡垚 `in <t>s`锛屾椤规垚绔嬨€?
## NOTES

- `_RESULT_FIELDS` 鏈敼鍔紝`save_state` 閫氳繃鏂板瓧鍏告坊鍔?`schema_version`锛屾病鏈変慨鏀逛紶鍏ョ殑 state锛沗run_cmd` 鐨勯粯璁よ緭鍑轰笂闄愪粛涓?20,000 瀛楃銆?- DAP 娴嬭瘯鐨勬垚鍔熻矾寰勪娇鐢?`finally` 璋冪敤 `stop()`锛涘綋鍓嶇己鍙ｉ泦涓湪鍚姩澶辫触娓呯悊鍜岀嚎绋嬮€€鍑洪獙璇併€?- 鏈鏈繍琛岄獙鏀跺懡浠わ紱浠ヤ笂缁撹鏉ヨ嚜瀵圭収 `ec6a5a1` 鐨勫彧璇讳唬鐮佷笌娴嬭瘯瀹℃煡銆?
