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
session id: 01a289a8-a525-76e2-a891-bd1cfca2a781
--------
user
绗笁杞洖瀹★紙rev3锛夛紝鍙鏍?rev2 鐨勫墿浣欓」锛屽鏌ュ悓涓€鏈彁浜ゅ伐浣滃尯銆?
rev2 鐨?MUST_FIX 宸插鐞嗭細
1. probe.py锛氭柊澧?FIELD_LIMITS锛坅dapter 100 / target 1000 / created_at 100 / stopped_reason 200 / breakpoint.file 1000 / exception 200 / condition 500锛夈€俶ake_dump 鍐欏叆鍓嶆寜瀛楁鎴柇锛泇alidate_dump 瀵瑰悓涓€缁勫瓧娈靛仛涓婇檺鏍￠獙锛坵rite 涓?read 鍚屼竴濂戠害锛夈€傛柊澧炴祴璇?test_field_limits_are_enforced_on_write_and_read锛氬厛鏂█ make_dump 鎴柇鍚?validate 閫氳繃锛屽啀绡℃敼 adapter 瓒呴檺鏂█ validate 鎶涢敊銆?2. test_engine_parity.py锛歘TIMING_RE 鏀逛负琛岄敋瀹?(?m)^(Ran \d+ tests? in )\d+(?:\.\d+)?s$锛屾祴璇曟柇瑷€ "app output: Ran 2 tests in 3s" 涓嶈娓呮礂銆?
鍩虹嚎锛歅YTHONPATH=src python -m unittest discover -s tests -q 鈫?Ran 165 tests, OK锛? 涓?Windows 閿佹祴璇?skip锛夈€?
璇疯緭鍑?VERDICT: go | adjust | no-go + MUST_FIX / OPTIONAL / NOTES锛坒ile:line + 鍙瘉浼垽鎹級銆傝嫢涓ら」鍧囧凡鍏抽棴涓旀棤鏂伴棶棰橈紝鐩存帴缁?go銆?

hook: SessionStart
hook: SessionStart Completed
hook: UserPromptSubmit
hook: UserPromptSubmit Completed
codex
灏忚搐鍝ワ紝鎴戜細鎸夊彧璇诲洖瀹℃鏌ュ綋鍓嶆湭鎻愪氦宸紓銆佷换鍔℃ˉ鎺ユ枃浠跺拰鐩稿叧瀹炵幇/娴嬭瘯锛岄噸鐐规牳瀵?rev2 涓ら」鏄惁鍏抽棴锛屽苟鐪嬫槸鍚﹀紩鍏ユ柊鍥炲綊銆?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '& "$env:USERPROFILE'"\\.codex\\hooks\\run-ruoxi-brain.cmd\"; rg --files -g 'AGENTS.md' -g 'docs/.hermes/tasks/**/task.json' -g 'docs/.hermes/tasks/**/status.json' -g 'docs/.hermes/context.md'; git status --short --branch; git diff --stat; git diff --check" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 616ms:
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
warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
 README.md                   |  26 ++++-
 src/bugfix_loop/nodes.py    | 124 ++++++++++++++++++++---
 src/bugfix_loop/runner.py   | 119 +++++++++++++++++++++-
 src/bugfix_loop/state.py    |   6 ++
 src/bugfix_loop/tools.py    | 118 ++++++++++++++++++++--
 tests/test_bugfix_loop.py   | 233 ++++++++++++++++++++++++++++++++++++++++++++
 tests/test_engine_parity.py |  16 ++-
 tests/test_patch_apply.py   |  11 ++-
 8 files changed, 623 insertions(+), 30 deletions(-)

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git diff -- src/bugfix_loop/nodes.py src/bugfix_loop/runner.py src/bugfix_loop/state.py src/bugfix_loop/tools.py tests/test_bugfix_loop.py tests/test_patch_apply.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg --files docs/.threeforge/tasks/auto-test-debug; Get-ChildItem -Force' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content -Encoding UTF8 src/bugfix_loop/probe.py; Get-Content -Encoding UTF8 tests/test_probe.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git diff -- tests/test_engine_parity.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 251ms:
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
diff --git a/src/bugfix_loop/tools.py b/src/bugfix_loop/tools.py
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

 succeeded in 263ms:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX-REV3.md
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX-REV2.md
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt-rev2.md
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md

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
-a---          2026/12/18    22:50           9851 README.md


 succeeded in 219ms:
diff --git a/tests/test_engine_parity.py b/tests/test_engine_parity.py
index 0b42539..476d708 100644
--- a/tests/test_engine_parity.py
+++ b/tests/test_engine_parity.py
@@ -85,6 +85,8 @@ _KNOWN_DIVERGENCES = {("RuntimeError", "GraphRecursionError")}
 
 #: Transient sandbox path embedded in verify output / escalate reports.
 _SANDBOX_PATH_RE = re.compile(r"bugfix-sandbox-[A-Za-z0-9_.-]+")
+#: unittest prints wall-clock timings that differ between two engine runs.
+_TIMING_RE = re.compile(r"(?m)^(Ran \d+ tests? in )\d+(?:\.\d+)?s$")
 
 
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
+        text = "Ran 2 tests in 0.001s\ncompleted in 3s\napp output: Ran 2 tests in 3s"
+        self.assertEqual(
+            _TIMING_RE.sub(r"\1<t>s", text),
+            "Ran 2 tests in <t>s\ncompleted in 3s\napp output: Ran 2 tests in 3s",
+        )
+
     @unittest.skipUnless(runtime.HAS_LANGGRAPH, "langgraph not installed")
     @requires_patch
     def test_engine_parity(self):

 succeeded in 249ms:
"""Debug probe framework.

A *probe session* drives a debug adapter to a breakpoint and captures a
structured dump (call stack + scopes + variables).  Adapters (DAP, CDP,
Unity uloop, ...) implement :class:`DebugAdapter`; this module owns the
provider-independent parts:

- the adapter registry (:func:`register_debug_adapter`),
- the versioned dump schema (:func:`make_dump` / :func:`validate_dump`),
- persistence under ``<thread>/artifacts/debug/`` (:func:`write_dump`),
- bounded summaries for the LLM (:func:`summarize_dump`),
- VS Code launch/tasks config generation (:func:`write_vscode_configs`).

Everything here is deterministic and offline: adapters are the only part
that talks to a real debugger.
"""

from __future__ import annotations

import json
import subprocess
import time
from pathlib import Path

from .dap import DAPClient

#: Version of the dump JSON schema (see ``make_dump``).
DUMP_SCHEMA_VERSION = 1

#: Directory (under a thread dir) holding debug dumps.
DEBUG_DIRNAME = "debug"

#: Hard caps applied while collecting a dump.
MAX_FRAMES = 20
MAX_SCOPES = 10
MAX_VARIABLES_PER_SCOPE = 50
MAX_VALUE_CHARS = 500


class DebugAdapterError(RuntimeError):
    """The adapter could not start, attach or answer a request."""


class DebugAdapter:
    """Minimal debugger interface implemented by every adapter.

    A real adapter maps these calls onto its protocol (DAP requests, CDP
    commands, uloop CLI calls).  ``get_stack`` / ``get_scopes`` /
    ``get_variables`` return plain JSON-able structures (see ``make_dump``).
    """

    name = "null"

    def start(self, *, target: str) -> None:
        raise DebugAdapterError("no debug adapter registered")

    def set_breakpoint(
        self,
        *,
        file: str | None = None,
        line: int | None = None,
        exception: str | None = None,
        condition: str | None = None,
    ) -> None:
        raise DebugAdapterError("no debug adapter registered")

    def continue_(self) -> dict:
        raise DebugAdapterError("no debug adapter registered")

    def step(self, kind: str = "next") -> dict:
        raise DebugAdapterError("no debug adapter registered")

    def get_stack(self) -> list[dict]:
        raise DebugAdapterError("no debug adapter registered")

    def get_scopes(self, frame_id: int) -> list[dict]:
        raise DebugAdapterError("no debug adapter registered")

    def get_variables(self, variables_reference: int) -> list[dict]:
        raise DebugAdapterError("no debug adapter registered")

    def stop(self) -> None:
        pass


class NullDebugAdapter(DebugAdapter):
    """Explicit placeholder: every request fails with a clear message."""

    name = "null"


_ADAPTERS: dict[str, type[DebugAdapter]] = {"null": NullDebugAdapter}


def register_debug_adapter(name: str, adapter_cls: type[DebugAdapter]) -> None:
    """Register a debug adapter class under ``name``."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
    if not (isinstance(adapter_cls, type) and issubclass(adapter_cls, DebugAdapter)):
        raise ValueError(f"adapter {name!r} must be a DebugAdapter subclass")
    _ADAPTERS[name.strip()] = adapter_cls


def get_debug_adapter(name: str = "null") -> DebugAdapter:
    """Instantiate a registered adapter; unknown names raise ``ValueError``."""
    try:
        adapter_cls = _ADAPTERS[name]
    except KeyError:
        known = ", ".join(sorted(_ADAPTERS))
        raise ValueError(
            f"unknown debug adapter: {name!r} (registered: {known})"
        ) from None
    return adapter_cls()


def adapter_names() -> list[str]:
    return sorted(_ADAPTERS)


# --------------------------------------------------------------------------- #
# dump schema
# --------------------------------------------------------------------------- #

def _bounded(value, limit: int = MAX_VALUE_CHARS) -> str:
    text = "" if value is None else str(value)
    return text[:limit]


def _bounded_or_none(value, limit: int):
    return None if value is None else str(value)[:limit]


#: Field-level length caps: the dump contract is enforced on write *and* read.
FIELD_LIMITS = {
    "adapter": 100,
    "target": 1000,
    "created_at": 100,
    "stopped_reason": 200,
    "breakpoint.file": 1000,
    "breakpoint.exception": 200,
    "breakpoint.condition": MAX_VALUE_CHARS,
}


def make_dump(
    *,
    adapter: str,
    target: str,
    breakpoint: dict,
    stack: list[dict],
    scopes: list[dict],
    stopped_reason: str = "",
    truncated: bool = False,
) -> dict:
    """Build a versioned dump.

    Shape::

        {
          "schema_version": 1,
          "adapter": "dap-python",
          "target": "...",
          "created_at": "2026-12-18T09:00:00Z",
          "stopped_reason": "exception",
          "breakpoint": {"file", "line", "exception", "condition"},
          "stack": [{"frame_id", "name", "file", "line"}],
          "scopes": [{"name", "variables": [{"name", "type", "value"}]}],
          "truncated": false
        }
    """
    return {
        "schema_version": DUMP_SCHEMA_VERSION,
        "adapter": _bounded(adapter, FIELD_LIMITS["adapter"]),
        "target": _bounded(target, FIELD_LIMITS["target"]),
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "stopped_reason": _bounded(stopped_reason, FIELD_LIMITS["stopped_reason"]),
        "breakpoint": {
            "file": _bounded_or_none(breakpoint.get("file"), FIELD_LIMITS["breakpoint.file"]),
            "line": breakpoint.get("line"),
            "exception": _bounded_or_none(
                breakpoint.get("exception"), FIELD_LIMITS["breakpoint.exception"]
            ),
            "condition": _bounded_or_none(
                breakpoint.get("condition"), FIELD_LIMITS["breakpoint.condition"]
            ),
        },
        "stack": stack,
        "scopes": scopes,
        "truncated": bool(truncated),
    }


#: Required top-level fields and their expected Python types.
_DUMP_FIELDS = {
    "schema_version": int,
    "adapter": str,
    "target": str,
    "created_at": str,
    "stopped_reason": str,
    "breakpoint": dict,
    "stack": list,
    "scopes": list,
    "truncated": bool,
}


def validate_dump(dump: dict) -> dict:
    """Raise ``ValueError`` unless ``dump`` matches the schema; else return it."""
    if not isinstance(dump, dict):
        raise ValueError(f"debug dump must be a JSON object, got {type(dump).__name__}")
    for field, expected in _DUMP_FIELDS.items():
        if field not in dump:
            raise ValueError(f"debug dump is missing field {field!r}")
        value = dump[field]
        # bool is an int subclass: reject it where an int is expected.
        if expected is int and isinstance(value, bool):
            raise ValueError(f"debug dump field {field!r} has the wrong type: bool")
        if not isinstance(value, expected):
            raise ValueError(
                f"debug dump field {field!r} has the wrong type: "
                f"{type(value).__name__} (expected {expected.__name__})"
            )
    for field, limit in FIELD_LIMITS.items():
        if field.startswith("breakpoint."):
            value = (dump.get("breakpoint") or {}).get(field.split(".", 1)[1])
        else:
            value = dump.get(field)
        if value is not None and len(str(value)) > limit:
            raise ValueError(
                f"debug dump field {field!r} exceeds its limit of {limit} characters"
            )
    if dump["schema_version"] != DUMP_SCHEMA_VERSION:
        raise ValueError(
            f"unsupported debug dump schema_version: {dump['schema_version']} "
            f"(this build supports {DUMP_SCHEMA_VERSION})"
        )
    for frame in dump["stack"]:
        if not isinstance(frame, dict) or "frame_id" not in frame:
            raise ValueError(f"malformed stack frame: {frame!r}")
    for scope in dump["scopes"]:
        if not isinstance(scope, dict) or not isinstance(scope.get("variables"), list):
            raise ValueError(f"malformed scope: {scope!r}")
    return dump


def collect_dump(
    adapter: DebugAdapter,
    *,
    target: str,
    breakpoint: dict,
    stopped_reason: str = "",
    max_frames: int = MAX_FRAMES,
    max_variables: int = MAX_VARIABLES_PER_SCOPE,
) -> dict:
    """Drive ``adapter`` (already stopped at a breakpoint) into a dump.

    Stack frames and per-scope variables are capped; the dump records
    ``truncated`` when anything was dropped.
    """
    stack = list(adapter.get_stack())
    truncated = len(stack) > max_frames
    stack = stack[:max_frames]
    scopes: list[dict] = []
    top = stack[0]["frame_id"] if stack else None
    if top is not None:
        raw_scopes = list(adapter.get_scopes(top))
        if len(raw_scopes) > MAX_SCOPES:
            truncated = True
            raw_scopes = raw_scopes[:MAX_SCOPES]
        for scope in raw_scopes:
            variables = list(adapter.get_variables(scope.get("variables_reference", 0)))
            if len(variables) > max_variables:
                truncated = True
                variables = variables[:max_variables]
            scopes.append(
                {
                    "name": _bounded(scope.get("name"), 100),
                    "variables": [
                        {
                            "name": _bounded(var.get("name"), 100),
                            "type": _bounded(var.get("type"), 100),
                            "value": _bounded(var.get("value")),
                        }
                        for var in variables
                    ],
                }
            )
    return make_dump(
        adapter=adapter.name,
        target=target,
        breakpoint=breakpoint,
        stack=[
            {
                "frame_id": frame.get("frame_id"),
                "name": _bounded(frame.get("name"), 200),
                "file": _bounded(frame.get("file"), 500),
                "line": frame.get("line"),
            }
            for frame in stack
        ],
        scopes=scopes,
        stopped_reason=stopped_reason,
        truncated=truncated,
    )


# --------------------------------------------------------------------------- #
# persistence + summaries
# --------------------------------------------------------------------------- #

def debug_dir(artifacts_dir: str | Path) -> Path:
    return Path(artifacts_dir) / "artifacts" / DEBUG_DIRNAME


def write_dump(artifacts_dir: str | Path, dump: dict) -> Path:
    """Validate and persist one dump; returns the written path."""
    validate_dump(dump)
    directory = debug_dir(artifacts_dir)
    directory.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
    path = directory / f"dump-{stamp}-{len(list(directory.glob('dump-*.json')))}.json"
    path.write_text(
        json.dumps(dump, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return path


def load_debug_dumps(artifacts_dir: str | Path) -> list[dict]:
    """All valid dumps under ``<artifacts_dir>/artifacts/debug``, oldest first."""
    directory = debug_dir(artifacts_dir)
    if not directory.is_dir():
        return []
    dumps: list[dict] = []
    for path in sorted(directory.glob("dump-*.json")):
        try:
            dumps.append(validate_dump(json.loads(path.read_text(encoding="utf-8"))))
        except (OSError, ValueError):
            continue  # a corrupt dump must not abort the run
    return dumps


def summarize_dump(dump: dict, max_chars: int = 2000) -> str:
    """Compact, LLM-oriented rendering of one dump (always bounded)."""
    lines = [
        f"adapter={dump.get('adapter')} stopped={dump.get('stopped_reason') or '-'} "
        f"target={_bounded(dump.get('target'), 200)}"
    ]
    bp = dump.get("breakpoint") or {}
    lines.append(
        "breakpoint="
        + ",".join(
            f"{key}:{bp.get(key)}" for key in ("file", "line", "exception", "condition")
            if bp.get(key) is not None
        )
    )
    stack = dump.get("stack") or []
    for frame in stack[:5]:
        lines.append(
            f"  at {frame.get('name')} ({frame.get('file')}:{frame.get('line')})"
        )
    if len(stack) > 5:
        lines.append(f"  ... {len(stack) - 5} more frame(s)")
    for scope in (dump.get("scopes") or [])[:3]:
        lines.append(f"  [{scope.get('name')}]")
        for var in (scope.get("variables") or [])[:10]:
            lines.append(f"    {var.get('name')}: {var.get('type')} = {var.get('value')}")
        extra = len(scope.get("variables") or []) - 10
        if extra > 0:
            lines.append(f"    ... {extra} more variable(s)")
    if dump.get("truncated"):
        lines.append("  (truncated by the probe)")
    text = "\n".join(lines)
    return text[:max_chars]


def debug_context(artifacts_dir: str | Path, max_chars: int = 4000) -> str:
    """Summaries of all dumps, bounded as a block (for the locate prompt)."""
    dumps = load_debug_dumps(artifacts_dir)
    if not dumps:
        return ""
    blocks = [summarize_dump(dump) for dump in dumps]
    return ("\n\n".join(blocks))[:max_chars]


# --------------------------------------------------------------------------- #
# DAP adapter (drives an external Debug Adapter Protocol process)
# --------------------------------------------------------------------------- #

class DAPDebugAdapter(DebugAdapter):
    """Drive an external DAP adapter process (debugpy, netcoredbg, ...).

    ``command`` is the adapter executable.  ``launch_args`` / ``attach_args``
    are merged into the ``launch`` / ``attach`` request; when ``attach_args``
    is non-empty an ``attach`` request is sent instead of ``launch``.
    Breakpoints must be set before the first continue/step: DAP requires
    ``configurationDone`` after breakpoints, so it is sent lazily.
    """

    name = "dap"

    def __init__(
        self,
        command: list[str],
        *,
        launch_args: dict | None = None,
        attach_args: dict | None = None,
        cwd: str | None = None,
        timeout: float = 10.0,
    ):
        self.command = list(command)
        self.launch_args = dict(launch_args or {})
        self.attach_args = dict(attach_args or {})
        self.cwd = cwd
        self.timeout = timeout
        self._process = None
        self._client = None
        self._configured = False
        self._thread_id = None
        self._stopped: dict = {}

    def _require_client(self) -> DAPClient:
        if self._client is None:
            raise DebugAdapterError("DAP adapter is not started; call start() first")
        return self._client

    def start(self, *, target: str) -> None:
        if self._client is not None:
            raise DebugAdapterError("DAP adapter is already started")
        self._process = subprocess.Popen(
            self.command,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            cwd=self.cwd,
        )
        try:
            self._client = DAPClient(
                self._process.stdout, self._process.stdin, timeout=self.timeout
            )
            self._client.start()
            self._client.initialize()
            if self.attach_args:
                self._client.attach({**self.attach_args, "target": target})
            else:
                self._client.launch({"program": target, **self.launch_args})
            self._client.wait_event("initialized")
        except BaseException:
            # A failed handshake must not leave the adapter process running.
            self.stop()
            raise

    def set_breakpoint(
        self,
        *,
        file: str | None = None,
        line: int | None = None,
        exception: str | None = None,
        condition: str | None = None,
    ) -> None:
        client = self._require_client()
        if exception:
            client.set_exception_breakpoints([exception])
            return
        if not file or line is None:
            raise DebugAdapterError("a source breakpoint needs both file and line")
        breakpoint = {"line": int(line)}
        if condition:
            breakpoint["condition"] = condition
        body = client.set_breakpoints(file, [breakpoint])
        verified = [bp for bp in body.get("breakpoints") or [] if bp.get("verified")]
        if not verified:
            raise DebugAdapterError(f"DAP adapter rejected the breakpoint at {file}:{line}")

    def _ensure_configuration_done(self) -> None:
        if not self._configured:
            self._require_client().configuration_done()
            self._configured = True

    def _wait_stopped(self) -> dict:
        event = self._require_client().wait_event("stopped")
        self._stopped = event.get("body") or {}
        thread_id = self._stopped.get("threadId")
        if thread_id is not None:
            self._thread_id = thread_id
        return self._stopped

    def continue_(self) -> dict:
        self._ensure_configuration_done()
        self._require_client().continue_(self._thread_id or 1)
        return self._wait_stopped()

    def step(self, kind: str = "next") -> dict:
        client = self._require_client()
        self._ensure_configuration_done()
        methods = {"next": client.next_, "in": client.step_in, "out": client.step_out}
        try:
            method = methods[kind]
        except KeyError:
            raise ValueError(
                f"unknown step kind: {kind!r} (expected next/in/out)"
            ) from None
        method(self._thread_id or 1)
        return self._wait_stopped()

    def get_stack(self) -> list[dict]:
        body = self._require_client().stack_trace(self._thread_id or 1)
        frames = []
        for frame in body.get("stackFrames") or []:
            source = frame.get("source") or {}
            frames.append(
                {
                    "frame_id": frame.get("id"),
                    "name": frame.get("name"),
                    "file": source.get("path") or source.get("name"),
                    "line": frame.get("line"),
                }
            )
        return frames

    def get_scopes(self, frame_id: int) -> list[dict]:
        body = self._require_client().scopes(frame_id)
        return [
            {
                "name": scope.get("name"),
                "variables_reference": scope.get("variablesReference", 0),
            }
            for scope in body.get("scopes") or []
        ]

    def get_variables(self, variables_reference: int) -> list[dict]:
        if not variables_reference:
            return []
        body = self._require_client().variables(variables_reference)
        return [
            {"name": var.get("name"), "type": var.get("type"), "value": var.get("value")}
            for var in body.get("variables") or []
        ]

    def stop(self) -> None:
        client, process = self._client, self._process
        self._client = None
        self._process = None
        self._configured = False
        self._thread_id = None
        self._stopped = {}
        if client is not None:
            client.disconnect(terminate_debuggee=True, timeout=2.0)
        if process is not None:
            try:
                process.terminate()
                process.wait(timeout=5)
            except Exception:  # noqa: BLE001 - best effort cleanup
                try:
                    process.kill()
                    process.wait(timeout=5)
                except Exception:  # noqa: BLE001
                    pass
            for stream in (process.stdin, process.stdout):
                try:
                    if stream is not None:
                        stream.close()
                except OSError:
                    pass
        if client is not None:
            client.join(timeout=2)


register_debug_adapter("dap", DAPDebugAdapter)


# --------------------------------------------------------------------------- #
# IDE (VS Code) configuration generation
# --------------------------------------------------------------------------- #

#: Per-adapter launch configuration templates.
_LAUNCH_TEMPLATES = {
    "null": [
        {
            "name": "bugfix-loop: attach (manual)",
            "type": "node",
            "request": "attach",
            "port": 9229,
        }
    ],
    "dap-python": [
        {
            "name": "bugfix-loop: Python",
            "type": "debugpy",
            "request": "launch",
            "program": "${file}",
            "console": "integratedTerminal",
        }
    ],
    "cdp-browser": [
        {
            "name": "bugfix-loop: Browser",
            "type": "chrome",
            "request": "launch",
            "url": "http://localhost:8080",
        }
    ],
    "uloop-unity": [
        {
            "name": "bugfix-loop: Unity",
            "type": "vstuc",
            "request": "attach",
            "endPoint": "127.0.0.1:56000",
        }
    ],
}


def launch_configurations(adapter: str = "null") -> list[dict]:
    return [dict(item) for item in _LAUNCH_TEMPLATES.get(adapter, _LAUNCH_TEMPLATES["null"])]


def _merge_named(existing: list, additions: list, key: str = "name") -> list:
    """Append additions whose ``key`` value is not present yet (order kept)."""
    seen = {item.get(key) for item in existing if isinstance(item, dict)}
    merged = list(existing)
    for item in additions:
        if item.get(key) not in seen:
            merged.append(item)
            seen.add(item.get(key))
    return merged


def write_vscode_configs(
    repo: str | Path, *, adapter: str = "null", command: str = "bugfix-loop"
) -> list[str]:
    """Create/merge ``.vscode/launch.json`` and ``.vscode/tasks.json``.

    Existing configurations/tasks are preserved; only missing entries are
    appended (idempotent).  A file that is not valid JSON aborts with
    ``ValueError`` instead of being overwritten.  Returns the written paths.
    """
    vscode = Path(repo) / ".vscode"
    vscode.mkdir(parents=True, exist_ok=True)

    launch_path = vscode / "launch.json"
    if launch_path.is_file():
        launch = json.loads(launch_path.read_text(encoding="utf-8"))
        if not isinstance(launch, dict):
            raise ValueError(f"{launch_path} must contain a JSON object")
    else:
        launch = {"version": "0.2.0", "configurations": []}
    launch["configurations"] = _merge_named(
        list(launch.get("configurations") or []), launch_configurations(adapter)
    )
    launch_path.write_text(
        json.dumps(launch, ensure_ascii=False, indent=4) + "\n", encoding="utf-8"
    )

    tasks_path = vscode / "tasks.json"
    if tasks_path.is_file():
        tasks = json.loads(tasks_path.read_text(encoding="utf-8"))
        if not isinstance(tasks, dict):
            raise ValueError(f"{tasks_path} must contain a JSON object")
    else:
        tasks = {"version": "2.0.0", "tasks": []}
    additions = [
        {
            "label": "bugfix-loop: run task",
            "type": "shell",
            "command": f"{command} run --task ${{input:bugfixTask}}",
            "problemMatcher": [],
        }
    ]
    tasks["tasks"] = _merge_named(list(tasks.get("tasks") or []), additions, key="label")
    inputs = list(tasks.get("inputs") or [])
    if not any(item.get("id") == "bugfixTask" for item in inputs if isinstance(item, dict)):
        inputs.append(
            {
                "id": "bugfixTask",
                "type": "promptString",
                "description": "Path to the bugfix task JSON",
            }
        )
    tasks["inputs"] = inputs
    tasks_path.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=4) + "\n", encoding="utf-8"
    )
    return [str(launch_path), str(tasks_path)]


__all__ = [
    "DEBUG_DIRNAME",
    "DUMP_SCHEMA_VERSION",
    "DebugAdapter",
    "DebugAdapterError",
    "DAPDebugAdapter",
    "NullDebugAdapter",
    "adapter_names",
    "collect_dump",
    "debug_context",
    "debug_dir",
    "get_debug_adapter",
    "launch_configurations",
    "load_debug_dumps",
    "make_dump",
    "register_debug_adapter",
    "summarize_dump",
    "validate_dump",
    "write_dump",
    "write_vscode_configs",
]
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

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content -Encoding UTF8 docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV2.md; Get-Content -Encoding UTF8 docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV3.md; rg -n "FIELD_LIMITS|test_field_limits|_TIMING_RE|app output: Ran|def make_dump|def validate_dump" src/bugfix_loop/probe.py tests/test_probe.py tests/test_engine_parity.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 651ms:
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
鏉╂瑦妲哥粭顑跨癌鏉烆喖娲栫€光槄绱檙ev2閿涘鈧倻顑囨稉鈧潪顔荤稑缂佹瑥鍤?VERDICT: adjust閿涘瞼骞囬柅鎰蒋鐠囧瓨妲戞穱顔碱槻閿涘矁顕径宥嗙壋閺勵垰鎯侀惇鐔割劀閸忔娊妫撮妴浣规Ц閸氾箑绱╅崗銉︽煀闂傤噣顣介妴?
## 瀹歌弓鎱ㄦい鐧哥礄鐠囩兘鈧劖娼宀冪槈閿?
1. dap.py read_message閿涙eader 瀹告彃绱戞慨瀣╃稻 EOF 閺冭埖濮?DAPError閿涘牊鏌婃晶鐐寸ゴ鐠?"truncated header": b"Content-Length: 3"閿涘鈧?2. probe.py collect_dump閿涙碍鏌婃晶?MAX_SCOPES=10閿涘cope 鐡掑懘妾洪弽鍥唶 truncated閿涘牊鏌婃晶鐐寸ゴ鐠?test_collect_dump_caps_scopes閿涘鈧?   - 閸忓厖绨妴瀵乤lidate_dump 閹锋帞绮风搾鍛存毐閸婄鈧稄绱伴張顏堝櫚缁惧磭鈥栨稉濠囨閺嶏繝鐛欓敍宀€鎮婇悽鎲嬬窗validate 鐠愮喕鐭楃紒鎾寸€總鎴犲閿涘矂鏆辨惔锔跨瑐闂勬劕婀柌鍥肠缁旑垽绱檆ollect_dump/_bounded閿涘鍑″鍝勫煑閹笛嗩攽閿涙稒婀伴崷?dump 閺勵垰褰叉穱鈥查獓閻椻晪绱濈涵顒佺墡妤犲奔绱扮拠顖涘珕閸氬牊纭堕梹鑳熅瀵板嫨鈧倽顕拠鍕強鐠囥儳鎮婇悽杈ㄦЦ閸氾附鍨氱粩瀣ㄢ偓?3. probe.py DAPDebugAdapter閿涙tart 閹烩剝澧滄径杈Е閺冩儼鐨熼悽?stop() 濞撳懐鎮婇敍娉倀op() 缂佸牊顒涢獮鍓佺搼瀵板懓绻樼粙瀣ㄢ偓浣稿彠闂傤厾顓搁柆鎾扁偓涔痮in reader 缁捐法鈻奸敍鍫熸煀婢х偞绁寸拠?test_dap_start_failure_cleans_up_the_process閿涘鈧?4. tools.py .bugfixignore閿涙艾鎯?"/" 閻ㄥ嫭膩瀵繑瀵滄禒鎾崇氨閻╃顕捄顖氱窞閸栧綊鍘ら敍鍧檕gs/*.log閿涘绱濇稉宥呮儓 "/" 閻ㄥ嫭瀵滅捄顖氱窞缂佸嫪娆㈤崠褰掑帳閿涙硞andbox 娑?grep_repo 鐠囶厺绠熸稉鈧懛杈剧礄閺傛澘顤冨ù瀣槸 test_bugfixignore_matches_directory_globs閿涘鈧?5. README閿涙俺藟 artifact_manifest閿涘潟nspect閿涘绗?artifact_globs閿涘牅鎹㈤崝鈥崇摟濞堢绱氶妴?6. uloop.py閿涙瓓eady 韫囧懘銆忛弰顖欏紬閺嶇厧绔风亸?true閿涘牊鏌婃晶鐐寸ゴ鐠?test_string_ready_is_not_accepted閿涘鈧?7. test_engine_parity.py閿涙瓨TIMING_RE 閺€鍓佺崕娑撳搫褰у〒鍛 unittest 閻?"Ran N tests in X.XXs"閿涘牊鏌婃晶鐐寸ゴ鐠?test_timing_normalisation_only_touches_unittest_timings閿涘鈧?
## 瑜版挸澧犻崺铏瑰殠

`PYTHONPATH=src python -m unittest discover -s tests -q` 閳?Ran 164 tests, OK閿涘牅绮?2 娑?Windows 闁夸焦绁寸拠?skip閿涘鈧?瀹搞儰缍旈崠杞扮矝閺堫亝褰佹禍銈忕礉鐎光剝鐓￠懠鍐ㄦ纯閸?rev1閵?
## 鏉堟挸鍤弽鐓庣础

娴犲秵瀵?VERDICT: go | adjust | no-go + MUST_FIX / OPTIONAL / NOTES閿涘本鐦￠弶鈥崇敨 file:line 娑撳骸褰茬拠浣峰悏閸掋倖宓侀妴?

hook: SessionStart
hook: SessionStart Completed
hook: UserPromptSubmit
hook: UserPromptSubmit Completed
codex
鐏忓繗鎼愰崫銉礉閹存垵鍘涚拠璇插絿娴犳挸绨遍惃鍕崲閸斺剝藟閹?閼奉亜濮╅崠鏍Ц閹礁鎷伴崣妯绘纯瀹割喖绱撻敍灞藉晙闁劖娼弽绋款嚠娣囶喖顦叉稉搴㈡煀婢х偞绁寸拠鏇幢閹稿缍橀惃鍕唨缁惧灝浠涢崣顏囶嚢婢跺秵鐗抽敍灞肩瑝閺€鐟颁紣娴ｆ粌灏妴?exec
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
@@ -87,7 +87,7 @@ CLI 閸涙垝鎶ら敍鍫濆弿鐏炩偓 `--home DIR` 閹稿洤鐣鹃悩鑸碘偓浣圭壌閻╊喖缍嶉敍宀勭帛鐠併倕缍嬮崜宥囨窗瑜版洩绱?
 |------|------|
 | `bugfix-loop run --task PATH [--thread-id ID] [--auto-approve] [--max-attempts N] [--out FILE]` | 鐠烘垳绔存稉顏冩崲閸斺槄绱濋崑婊冩躬闂傘劎顩﹂幋鏍矒閹?|
 | `bugfix-loop resume THREAD_ID (--approve \| --reject REASON)` | 娴滃搫浼愮€光剝澹掗敍姘垛偓姘崇箖 閳?finalize閿涘矂鈹忛崶?閳?閸ョ偛鍩?locate |
-| `bugfix-loop inspect THREAD_ID` | 缁捐法鈻奸幗妯款洣閿涘澃tatus/attempts/category/review_verdict/report/artifacts/log 鐏忛箖鍎?10 閺夆槄绱?|
+| `bugfix-loop inspect THREAD_ID` | 缁捐法鈻奸幗妯款洣閿涘澃tatus/attempts/category/review_verdict/report/artifacts/artifact_manifest/log 鐏忛箖鍎?10 閺夆槄绱?|
 | `bugfix-loop apply THREAD_ID [--write \| --revert]` | 鐎电懓鍑￠幍鐟板櫙缁捐法鈻奸惃鍕夋稉渚婄窗姒涙顓绘０鍕潔閿涘牊鐗庢?+ dry-run閿涘绱漙--write` 閽€鐣屾磸閿涘牓娓?`allow_write`閿涘绱漙--revert` 娴犲骸顦禒鑺ョ閸楁洘浠径?|
 | `bugfix-loop engine` | 閹垫挸宓冭ぐ鎾冲瀵洘鎼?`{"engine": "minigraph" \| "langgraph"}` |
 
@@ -113,6 +113,30 @@ review_verdict, patch_files, report, artifacts
 
 瀹歌尙鐓￠梽鎰煑閿涙艾鑻熼崣?`resume` / `run` 閸氬奔绔寸痪璺ㄢ柤閻㈣京鍤庣粙瀣敚閿涘潉<thread_dir>/.lock`閿涘瑕嗙悰灞藉閿涙稓鐡戦柨浣界Т閺冩儼顫?`BUGFIX_THREAD_LOCK_TIMEOUT`閿涘牓绮拋?10 缁夋帪绱濈搾鍛閹稿绻嶇悰宀勬晩鐠囶垶鈧偓閸戣櫣鐖?1閿涘鈧繖inspect` 閺勵垳鍑界拠浼欑礉娑撳秴寮稉搴″闁夸降鈧倽娉曢張鍝勬珤閸忓彉闊╅惄顔肩秿閿涘湤FS 缁涘绱氭稉濠勬畱闁夸浇顕㈡稊澶夌瑝閸嬫矮绻氱拠浣碘偓淇塱ndows 閻?`msvcrt` 闁夸礁鍨庨弨顖滄暠 `windows-latest` CI 閻喕绐囬敍鍦thon 3.12閿涘绱辩悮顐ｅ瘮閺堝娈戦柨浣规瀮娴犺泛婀?Windows 娑撳﹥妫ゅ▔鏇炲灩闂勩倧绱濈粚铏瑰殠缁嬪娲拌ぐ鏇熺閻炲棙妲?best-effort閵? 
+## 娴犺濮熺€涙顔屾稉搴ㄣ€嶉惄顕€鍘ょ純?+
+`task.json` 闂?`task_id / repo / bug / logs / test_cmd / build_cmd / max_attempts / allow_write` 婢舵牭绱濇潻妯绘暜閹镐緤绱?
+
+| 鐎涙顔?| 鐠囧瓨妲?|
+|------|------|
+| `adapter` | 濞村鐦幍褑顢?adapter 閸氬稄绱欐妯款吇 `shell`閿涙稑绱╅幙?濞村繗顫嶉崳?鐠佹儳顦?adapter 閻㈠崬鎮楃紒顓″嚡娴狅絾鏁為崘宀嬬礆 |
+| `test_timeout` | 閸楁洘顐煎ù瀣槸閸涙垝鎶ょ搾鍛缁夋帗鏆熼敍鍫ョ帛鐠?300閿?|
+| `repeat` | 閹垫捁藟娑撲礁鎮楀ù瀣槸闂団偓鏉╃偟鐢婚柅姘崇箖 N 濞嗏剝澧犵粻妤冭雹閿涘牓绮拋?1閿涙稐鎹㈡稉鈧径杈Е閸楀磭瀛╅敍?|
+| `ignore` | 妫版繂顦诲▽娆戭唸/閹兼粎鍌ㄩ幒鎺楁珟 glob閿涘牅绗?`.bugfixignore` 閸氬牆鑻熼敍?|
+| `artifact_globs` | 濮ｅ繑顐煎ù瀣槸閸氬骸婀▽娆戭唸閸愬懎灏柊宥堢箹娴?glob 閻ㄥ嫭鏋冩禒璁圭礉瑜版帗銆傞崚鎵殠缁?`artifacts/`閿涘牊妫╄箛?XML 閹躲儱鎲?trace/閹搭亜娴橀敍澶涚礉manifest 鐟?`inspect` 閻?`artifact_manifest` |
+
+妞ゅ湱娲扮痪褔绮拋銈呪偓鐓庡晸閸︺劋绮ㄦ惔鎾寸壌閻?`.bugfix-loop.toml`閿涘牅鎹㈤崝鈥崇摟濞堝吀绱崗鍫幢TOML 闂団偓鐟?Python 3.11+閿涘绱?
+
+```toml
+[test]
+timeout = 600
+repeat = 3
+adapter = "shell"
+ignore = ["Library", "Temp", "node_modules"]
+```
+
+`.bugfixignore`閿涙矮绔寸悰灞肩娑?glob閿涘潉#` 濞夈劑鍣撮敍瀹峝ir/` 缁涘鐜?`dir`閿涘绱濋崥灞炬娴ｆ粎鏁ゆ禍?verify 濞屾瑧顔堟径宥呭煑娑?locate 閻ㄥ嫪绮ㄦ惔鎾存偝缁鳖潿鈧?+
 ## LLM 闁板秶鐤?
 
 `llm.py` 閹稿骞嗘晶鍐ㄥ綁闁?> `.env` > 姒涙顓婚崐鑹靶掗弸鎰┾偓鍌炵帛鐠併倖妫?key 閺冨墎鏁?`mock`閿涘牏鈥樼€规碍鈧咁瀲缁捐儻绶崙鐚寸礉濞村鐦稉搴㈢川缁€铏规暏閿涘鈧?diff --git a/src/bugfix_loop/tools.py b/src/bugfix_loop/tools.py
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
README.md:90:| `bugfix-loop inspect THREAD_ID` | 缁捐法鈻奸幗妯款洣閿涘澃tatus/attempts/category/review_verdict/report/artifacts/artifact_manifest/log 鐏忛箖鍎?10 閺夆槄绱?|
README.md:125:| `ignore` | 妫版繂顦诲▽娆戭唸/閹兼粎鍌ㄩ幒鎺楁珟 glob閿涘牅绗?`.bugfixignore` 閸氬牆鑻熼敍?|
README.md:126:| `artifact_globs` | 濮ｅ繑顐煎ù瀣槸閸氬骸婀▽娆戭唸閸愬懎灏柊宥堢箹娴?glob 閻ㄥ嫭鏋冩禒璁圭礉瑜版帗銆傞崚鎵殠缁?`artifacts/`閿涘牊妫╄箛?XML 閹躲儱鎲?trace/閹搭亜娴橀敍澶涚礉manifest 鐟?`inspect` 閻?`artifact_manifest` |
README.md:138:`.bugfixignore`閿涙矮绔寸悰灞肩娑?glob閿涘潉#` 濞夈劑鍣撮敍瀹峝ir/` 缁涘鐜?`dir`閿涘绱濋崥灞炬娴ｆ粎鏁ゆ禍?verify 濞屾瑧顔堟径宥呭煑娑?locate 閻ㄥ嫪绮ㄦ惔鎾存偝缁鳖潿鈧?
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

    閻╊喖缍?E:\_Proj\LangGraphProj\bugfix-loop\docs

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d----          2026/12/17    10:30                .threeforge
-a---          2026/12/17    10:30           1838 threeforge-integration.md

Name   : design
Length : 



codex
娴犳挸绨卞▽鈩冩箒 `docs/.hermes` 濡椼儲甯撮弬鍥︽閿涙稒鏌婃晶鐐垫畱 `.threeforge` 閻╊喖缍嶉惄顔煎閸欘亝婀?`design` 鐎涙劗娲拌ぐ鏇樷偓鍌氬綁閺囨潙瀵橀崥顐＄閹佃婀捄鐔婚嚋閻ㄥ嫭鏌婂Ο鈥虫健閿涘苯娲滃銈嗗灉娴兼碍濡哥€瑰啩婊戞稊鐔烘捈閸忋儱顓搁弻銉礉娑撳秴褰ч惇?Git 瀹歌尪绐￠煪顏呮瀮娴犲墎娈?diff閵?exec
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
鏉╂瑦妲哥粭顑跨癌鏉烆喖娲栫€光槄绱檙ev2閿涘鈧倻顑囨稉鈧潪顔荤稑缂佹瑥鍤?VERDICT: adjust閿涘瞼骞囬柅鎰蒋鐠囧瓨妲戞穱顔碱槻閿涘矁顕径宥嗙壋閺勵垰鎯侀惇鐔割劀閸忔娊妫撮妴浣规Ц閸氾箑绱╅崗銉︽煀闂傤噣顣介妴?
## 瀹歌弓鎱ㄦい鐧哥礄鐠囩兘鈧劖娼宀冪槈閿?
1. dap.py read_message閿涙eader 瀹告彃绱戞慨瀣╃稻 EOF 閺冭埖濮?DAPError閿涘牊鏌婃晶鐐寸ゴ鐠?"truncated header": b"Content-Length: 3"閿涘鈧?2. probe.py collect_dump閿涙碍鏌婃晶?MAX_SCOPES=10閿涘cope 鐡掑懘妾洪弽鍥唶 truncated閿涘牊鏌婃晶鐐寸ゴ鐠?test_collect_dump_caps_scopes閿涘鈧?   - 閸忓厖绨妴瀵乤lidate_dump 閹锋帞绮风搾鍛存毐閸婄鈧稄绱伴張顏堝櫚缁惧磭鈥栨稉濠囨閺嶏繝鐛欓敍宀€鎮婇悽鎲嬬窗validate 鐠愮喕鐭楃紒鎾寸€總鎴犲閿涘矂鏆辨惔锔跨瑐闂勬劕婀柌鍥肠缁旑垽绱檆ollect_dump/_bounded閿涘鍑″鍝勫煑閹笛嗩攽閿涙稒婀伴崷?dump 閺勵垰褰叉穱鈥查獓閻椻晪绱濈涵顒佺墡妤犲奔绱扮拠顖涘珕閸氬牊纭堕梹鑳熅瀵板嫨鈧倽顕拠鍕強鐠囥儳鎮婇悽杈ㄦЦ閸氾附鍨氱粩瀣ㄢ偓?3. probe.py DAPDebugAdapter閿涙tart 閹烩剝澧滄径杈Е閺冩儼鐨熼悽?stop() 濞撳懐鎮婇敍娉倀op() 缂佸牊顒涢獮鍓佺搼瀵板懓绻樼粙瀣ㄢ偓浣稿彠闂傤厾顓搁柆鎾扁偓涔痮in reader 缁捐法鈻奸敍鍫熸煀婢х偞绁寸拠?test_dap_start_failure_cleans_up_the_process閿涘鈧?4. tools.py .bugfixignore閿涙艾鎯?"/" 閻ㄥ嫭膩瀵繑瀵滄禒鎾崇氨閻╃顕捄顖氱窞閸栧綊鍘ら敍鍧檕gs/*.log閿涘绱濇稉宥呮儓 "/" 閻ㄥ嫭瀵滅捄顖氱窞缂佸嫪娆㈤崠褰掑帳閿涙硞andbox 娑?grep_repo 鐠囶厺绠熸稉鈧懛杈剧礄閺傛澘顤冨ù瀣槸 test_bugfixignore_matches_directory_globs閿涘鈧?5. README閿涙俺藟 artifact_manifest閿涘潟nspect閿涘绗?artifact_globs閿涘牅鎹㈤崝鈥崇摟濞堢绱氶妴?6. uloop.py閿涙瓓eady 韫囧懘銆忛弰顖欏紬閺嶇厧绔风亸?true閿涘牊鏌婃晶鐐寸ゴ鐠?test_string_ready_is_not_accepted閿涘鈧?7. test_engine_parity.py閿涙瓨TIMING_RE 閺€鍓佺崕娑撳搫褰у〒鍛 unittest 閻?"Ran N tests in X.XXs"閿涘牊鏌婃晶鐐寸ゴ鐠?test_timing_normalisation_only_touches_unittest_timings閿涘鈧?
## 瑜版挸澧犻崺铏瑰殠

`PYTHONPATH=src python -m unittest discover -s tests -q` 閳?Ran 164 tests, OK閿涘牅绮?2 娑?Windows 闁夸焦绁寸拠?skip閿涘鈧?瀹搞儰缍旈崠杞扮矝閺堫亝褰佹禍銈忕礉鐎光剝鐓￠懠鍐ㄦ纯閸?rev1閵?
## 鏉堟挸鍤弽鐓庣础

娴犲秵瀵?VERDICT: go | adjust | no-go + MUST_FIX / OPTIONAL / NOTES閿涘本鐦￠弶鈥崇敨 file:line 娑撳骸褰茬拠浣峰悏閸掋倖宓侀妴?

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
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "VERDICT|MUST_FIX|validate_dump|闂€鍨|娑撳﹪妾簗MAX_SCOPES|read_message|DAPDebugAdapter|bugfixignore|Ready|TIMING_RE" docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md docs/.threeforge/tasks/auto-test-debug/design/codex-review-prompt.md; $p='"'src/bugfix_loop/probe.py'; "'$lines=Get-Content -Encoding UTF8 $p; for($i=129;$i -lt 173;$i++){ '"'{0,4}: {1}' -f ("'$i+1),$lines[$i] }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 269ms:
docs/.threeforge/tasks/auto-test-debug/design/codex-review-prompt.md:18:   - tools.py 閻?.bugfixignore 閸栧綊鍘ら敍鍧坥pytree ignore 閸ョ偠鐨熼妴涔瑀ep_repo 鐠哄疇绻冮柅鏄忕帆閿涘鈧工rchive_artifact 閸涜棄鎮曢崘鑼崐閵嗕购un_cmd max_output 姒涙顓婚崐绗衡偓?docs/.threeforge/tasks/auto-test-debug/design/codex-review-prompt.md:19:   - probe.py 閻?dump 閺嶏繝鐛欐稉?collect_dump 娑撳﹪妾洪敍娌漚p.py 閻ㄥ嫬鎶氱憴锝嗙€介敍鍫㈢叚鐠囨眹鈧笒OF閵嗕浇绉撮弮韬测偓浣哄殠缁嬪绮撳顫礆閿涙硢loop.py 閻?JSON 鐎瑰綊鏁婃稉?ANSI 濞撳懏绀傞妴?docs/.threeforge/tasks/auto-test-debug/design/codex-review-prompt.md:22:4. 鐎瑰鍙忛敍姝況tifact 閺傚洣娆㈤崥宥堢熅瀵板嫰鈧啴鈧悶鈧龚ump 闁插瞼娈戦崐濂告毐鎼达缚绗傞梽鎰┾偓浣哥摍鏉╂稓鈻煎〒鍛倞閿涘湒AP/uloop閿涘鈧?docs/.threeforge/tasks/auto-test-debug/design/codex-review-prompt.md:26:閸忓牏绮扮紒鎾诡啈鐞涘矉绱癭VERDICT: go | adjust | no-go`
docs/.threeforge/tasks/auto-test-debug/design/codex-review-prompt.md:28:- MUST_FIX閿涙碍鐦￠弶鈥虫儓 file:line閵嗕線妫舵０妯糕偓浣规埂閺堟稖顢戞稉鎭掆偓渚€鐛欑拠浣规煙濞夋洏鈧礁褰查崥锕佺槈娴碱亞娈戦崚銈嗗祦
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:23:1. 闂侇偅妲掔欢?閺夊牆婀遍弲?妤犵偠娉涜ぐ鍌炴晬?   - runner.py 闁?schema 閺夆晙鑳朵簺濞?load_state 濠㈡儼绮剧憴锔炬崉椤栨氨绐為柨娑欑ave_state 闁烩晜鐗滈悵鐑藉及椤栨碍鍎婇柡鍫濐槸婢瑰洦鎷呭鍛殢闁?   - adapters.py 婵炲鍔岄崬鐣屾偘?+ nodes.verify 闁?adapter 閻熸瑱绲鹃悗浠嬫晬閸喐寮撻柣?adapter闁靛棔娴囩粔鎾籍闊祴鍋撴稊绡筽eat 閻犲浂鍘虹粻鐔兼晬婢跺牃鍋?   - tools.py 闁?.bugfixignore 闁告牕缍婇崢銈夋晬閸у潵pytree ignore 闁搞儳鍋犻惃鐔煎Υ娑旂憖ep_repo 閻犲搫鐤囩换鍐焻閺勫繒甯嗛柨娑橆槶閳ь兛宸chive_artifact 闁告稖妫勯幃鏇㈠礃閼碱剛宕愰柕鍡曡喘un_cmd max_output 濮掓稒顭堥濠氬磹缁楄　鍋?   - probe.py 闁?dump 闁哄稄绻濋悰娆愮▔?collect_dump 濞戞挸锕娲晬濞屾細p.py 闁汇劌瀚幎姘辨喆閿濆棛鈧粙鏁嶉崼銏㈠彋閻犲洦鐪归埀顑跨瑨OF闁靛棔娴囩粔鎾籍闊祴鍋撴担鍝勬疇缂佸顑囩划鎾愁潰椤喚绀嗛柨娑欑、loop.py 闁?JSON 閻庣懓缍婇弫濠冪▔?ANSI 婵炴挸鎳忕粈鍌炲Υ?2. 婵炴潙顑堥惁顖滄嫻閵娾晛娅ら柨娑欑濡叉悂宕ラ敂鑺ョ畳闁硅　鏅濆ú濠勭磽濞差亝顏為柣銊ュ閺屽洨鎳涢埀顒勫Υ娴ｈ笑闁告熬闄勬俊鍛婄▔瀹ュ洠鈧鈧宀搁崳娲晬閸喐顦ч梻?缂佹棏鍨拌ぐ?閻犱警鍨扮欢鐐烘晬婢跺﹤鏅搁弶鈺傜☉椤曨喖袙閺傜儵鍋撴担鐣屽劜閺夆晛娲╅惌鎯ь嚗閸曨剚笑闁告熬绠掗鈧柡鍌滃缁佸鎷犻弴鐐跺煂闁告艾鐭佸▍鍕媼娣囨墎鍋?3. 濞戞挸瀛╁Λ锕傚嫉婢跺娈╃紒鎾呭濞堟垿宕戣箛鏇ㄧ€查柨娑欘劖tate.json 閻庢稒顨嗛灞筋煶閺冨洨绠婚柕鍡曡€縍ESULT_FIELDS 濞戞挸绉磋ぐ澶愬Υ娑旂晛spect 闁哄倹婢橀·鍐偓娑欘殕椤斿矂寮伴姘剨闁?README 闁告艾鏈鐐哄Υ?4. 閻庣懓顦崣蹇涙晬濮濇硜tifact 闁哄倸娲ｅ▎銏ゅ触瀹ュ牏鐔呯€垫澘瀚伴埀顒€鍟撮埀顒佹偠閳ь兛榫歶mp 闂佹彃鐬煎▓鎴﹀磹婵傚憡姣愰幖杈剧細缁楀倿姊介幇鈹惧亾娴ｅ摜鎽嶉弶鈺傜〒閳荤厧銆掗崨顖涘€為柨娑樻箳AP/uloop闁挎稑顦埀?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:26:闁稿繐鐗忕划鎵磼閹捐鍟堥悶娑樼焿缁辩櫗VERDICT: go | adjust | no-go`
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:28:- MUST_FIX闁挎稒纰嶉惁锟犲级閳ヨ櫕鍎?file:line闁靛棔绶氬Λ鑸碉紣濡硶鍋撴担瑙勫焸闁哄牊绋栭、鎴炵▔閹巻鍋撴笟鈧悰娆戞嫚娴ｈ鐓欐繛澶嬫磸閳ь兛绀佽ぐ鏌ュ触閿曚胶妲堝ù纰变簽濞堟垿宕氶妶鍡楃ウ
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:140:+| `ignore` | 濡増绻傞ˇ璇测柦濞嗘埈鍞?闁瑰吋绮庨崒銊╁箳閹烘鐝?glob闁挎稑鐗呯粭?`.bugfixignore` 闁告艾鐗嗛懟鐔兼晬?|
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:152:+`.bugfixignore`闁挎稒鐭粩瀵告偘鐏炶偐顏卞☉?glob闁挎稑娼?` 婵炲鍔戦崳鎾晬鐎瑰碀ir/` 缂佹稑顦悳?`dir`闁挎稑顧€缁辨繈宕ョ仦鐐槯濞达絾绮庨弫銈嗙?verify 婵炲本鐟ч鍫熷緞瀹ュ懎鐓戝☉?locate 闁汇劌瀚划銊︽償閹惧瓨鍋濈紒槌栨娇閳?+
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
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1099:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:23:1. 闂備緡鍋呭Σ鎺旀?闁哄鐗嗗﹢閬嶅疾?濡ょ姷鍋犲▔娑溿亹閸岀偞鏅?   - runner.py 闂?schema 闁哄鏅欓懗鏈电昂婵?load_state 婵犮垺鍎肩划鍓ф喆閿旂偓宕夋い鏍ㄦ皑缁愮偤鏌ㄥ☉娆戭敚ave_state 闂佺儵鏅滈悧婊堟偟閻戣棄鍙婃い鏍ㄧ閸庡﹪鏌￠崼婵愭Ц濠㈢懓娲﹂幏鍛煥閸涱喗娈㈤梺?   - adapters.py 濠电偛顦崝宀勫船閻ｅ本鍋?+ nodes.verify 闂?adapter 闁荤喐鐟辩徊楣冩倵娴犲鏅柛顐ゅ枑瀵捇鏌?adapter闂侀潧妫斿ù鍥╃矓閹绢喖绫嶉棅顒佺ゴ閸嬫挻绋婄弧绛絜at 闁荤姴娴傞崢铏圭不閻斿吋鏅璺虹墐閸?   - tools.py 闂?.bugfixignore 闂佸憡鐗曠紞濠囧储閵堝鏅柛褍娼祊ytree ignore 闂佹悶鍎抽崑鐘绘儍閻旂厧违濞戞梻鎲杄p_repo 闁荤姴鎼悿鍥╂崲閸愵喗鐒婚柡鍕箳鐢棝鏌ㄥ☉姗嗘Ф闁逞屽厸瀹割櫢chive_artifact 闂佸憡绋栧Λ鍕箖閺囥垹绀冮柤纰卞墰瀹曟劙鏌曢崱鏇″枠un_cmd max_output 婵帗绋掗…鍫ヮ敇婵犳艾纾圭紒妤勩€€閸?   - probe.py 闂?dump 闂佸搫绋勭换婵嬫偘濞嗘劗鈻?collect_dump 婵炴垶鎸搁敃顏勵瀶濞差亝鏅繛灞剧窗p.py 闂佹眹鍔岀€氼剟骞庡杈ㄥ枂闁挎繂妫涢埀顑跨矙閺佸秹宕奸姀銏犲綃闁荤姴娲﹂惇褰掑焵椤戣法鐟∣F闂侀潧妫斿ù鍥╃矓閹绢喖绫嶉棅顒佺ゴ閸嬫挻鎷呴崫鍕枃缂備礁顑呴鍥╁垝閹炬剚娼版い顐枤缁€鍡涙煥濞戞瑧銆乴oop.py 闂?JSON 闁诲海鎳撶紞濠囧极婵犲啰鈻?ANSI 濠电偞鎸搁幊蹇曠矆閸岀偛违?2. 濠电偞娼欓鍫ユ儊椤栨粍瀚婚柕濞炬櫅濞呫倝鏌ㄥ☉娆戭暡婵″弶鎮傚畷銉╂晜閼恒儳鐣抽梺纭呫€€閺呮繂煤婵犲嫮纾芥繛宸簼椤忕偤鏌ｉ妸銉ヮ仾闁哄苯娲ㄩ幊娑㈠焵椤掑嫬违濞达綀顫夌瑧闂佸憡鐔梽鍕繆閸涘﹦鈻旂€广儱娲犻埀顒侇焽閳ь剝顫夊畝鎼佸闯濞差亝鏅柛顐ゅ枑椤ρ囨⒒?缂備焦妫忛崹鎷屻亹?闁荤姳璀﹂崹鎵閻愮儤鏅璺猴工閺呮悂寮堕埡鍌溾槈妞ゆ洦鍠栬闁哄倻鍎甸崑鎾存媴閻ｅ苯鍔滈柡澶嗘櫅濞测晠鎯岄幆褜鍤楅柛鏇ㄥ墯绗戦梺鍛婄啲缁犳帡顢欓埀顒勬煛閸屾粌顣肩紒浣割嚟閹风娀寮撮悙璺虹厒闂佸憡鑹鹃惌浣糕枍閸曨厽濯煎ǎ鍥ㄥ閸?3. 婵炴垶鎸哥€涒晛螞閿曞倸瀚夊璺侯煬濞堚晝绱掗幘鍛洭婵炲牊鍨垮畷鎴ｇ疀閺囥劎鈧煡鏌ㄥ☉娆樺姈tate.json 闁诲孩绋掗〃鍡涱敊鐏炵瓔鐓堕柡鍐ㄦ川缁犲鏌曢崱鏇♀偓绺岴SULT_FIELDS 婵炴垶鎸哥粔纾嬨亹婢舵劕违濞戞梻鏅泂pect 闂佸搫鍊瑰姗€路閸愵亖鍋撳☉娆樻畷妞ゆ柨鐭傚浼搭敍濮橆厼鍓ㄩ梺?README 闂佸憡鑹鹃張顒勵敆閻愬搫违?4. 闁诲海鎳撻ˇ顖炲矗韫囨稒鏅慨婵囩tifact 闂佸搫鍊稿ú锝呪枎閵忋倕瑙︾€广儱鐗忛悢鍛偓鍨緲鐎氫即鍩€椤掆偓閸熸挳鍩€椤掍焦鍋犻柍褜鍏涙Λ姝秏p 闂備焦褰冮惉鐓庘枔閹达箑纾瑰┑鍌氭啞濮ｆ劙骞栨潏鍓х窗缂佹鍊垮浠嬪箛閳规儳浜惧ù锝呮憸閹藉秹寮堕埡鍌溿€掗柍鑽ゅ帶閵嗘帡宕ㄩ娑樷偓鐐烘煥濞戞ɑ绠矨P/uloop闂佹寧绋戦ˇ顓㈠焵?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1102:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:26:闂佺绻愰悧蹇曞垝閹殿喚纾奸柟鎹愵嚃閸熷牓鎮跺☉妯肩効缂佽京娅梀ERDICT: go | adjust | no-go`
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1104:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:28:- MUST_FIX闂佹寧绋掔喊宥夋儊閿熺姴绾ч柍銉ㄦ珪閸?file:line闂侀潧妫旂欢姘涢懜纰夌矗婵☆垳纭堕崑鎾存媴鐟欏嫬鐒搁梺鍝勭墛缁嬫牠銆侀幋鐐碘枖闁诡厽宸婚崑鎾寸瑹閳ь剟鎮板▎鎴炲珰濞达綀顫夐悡娆愮箾婢跺纾搁柍褜鍏涚粈浣姐亹閺屻儱瑙﹂柨鏇氳兌濡插牆霉绾板彉绨芥繛鍫熷灴瀹曟岸濡堕崱妤冦偊
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1216:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:140:+| `ignore` | 婵☆偆澧楃换鍌炈囩拠娴嬫煢婵炲棙鍩堥崬?闂佺懓鍚嬬划搴ㄥ磼閵娾晛绠抽柟鐑橆殕閻?glob闂佹寧绋戦悧鍛箔?`.bugfixignore` 闂佸憡鑹鹃悧鍡涙嚐閻斿吋鏅?|
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:1228:docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md:152:+`.bugfixignore`闂佹寧绋掗惌顔剧博鐎靛憡鍋橀悘鐐跺亹椤忓崬鈽?glob闂佹寧绋戝?` 濠电偛顦崝鎴﹀闯閹绢喗鏅悗鐟扮ir/` 缂備焦绋戦ˇ顕€鎮?`dir`闂佹寧绋戦¨鈧紒杈ㄧ箞瀹曘儳浠﹂悙顒夋Н婵炶揪绲剧划搴ㄥ极閵堝棛顩?verify 濠电偛鏈悷褔顢欓崼鐔风窞鐎广儱鎳庨悡鎴濃槈?locate 闂佹眹鍔岀€氼亞鍒掗妸锔藉劅闁规儳鐡ㄩ崑婵堢磼妲屾牗濞囬柍?+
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
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2157:docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:15:1. 闂侇偅妲掔欢?閺夊牆婀遍弲?妤犵偠娉涜ぐ鍌炴晬?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:16:   - runner.py 闁?schema 閺夆晙鑳朵簺濞?load_state 濠㈡儼绮剧憴锔炬崉椤栨氨绐為柨娑欑ave_state 闁烩晜鐗滈悵鐑藉及椤栨碍鍎婇柡鍫濐槸婢瑰洦鎷呭鍛殢闁?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:17:   - adapters.py 婵炲鍔岄崬鐣屾偘?+ nodes.verify 闁?adapter 閻熸瑱绲鹃悗浠嬫晬閸喐寮撻柣?adapter闁靛棔娴囩粔鎾籍闊祴鍋撴稊绡筽eat 閻犲浂鍘虹粻鐔兼晬婢跺牃鍋?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:18:   - tools.py 闁?.bugfixignore 闁告牕缍婇崢銈夋晬閸у潵pytree ignore 闁搞儳鍋犻惃鐔煎Υ娑旂憖ep_repo 閻犲搫鐤囩换鍐焻閺勫繒甯嗛柨娑橆槶閳ь兛宸chive_artifact 闁告稖妫勯幃鏇㈠礃閼碱剛宕愰柕鍡曡喘un_cmd max_output 濮掓稒顭堥濠氬磹缁楄　鍋?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:19:   - probe.py 闁?dump 闁哄稄绻濋悰娆愮▔?collect_dump 濞戞挸锕娲晬濞屾細p.py 闁汇劌瀚幎姘辨喆閿濆棛鈧粙鏁嶉崼銏㈠彋閻犲洦鐪归埀顑跨瑨OF闁靛棔娴囩粔鎾籍闊祴鍋撴担鍝勬疇缂佸顑囩划鎾愁潰椤喚绀嗛柨娑欑、loop.py 闁?JSON 閻庣懓缍婇弫濠冪▔?ANSI 婵炴挸鎳忕粈鍌炲Υ?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:20:2. 婵炴潙顑堥惁顖滄嫻閵娾晛娅ら柨娑欑濡叉悂宕ラ敂鑺ョ畳闁硅　鏅濆ú濠勭磽濞差亝顏為柣銊ュ閺屽洨鎳涢埀顒勫Υ娴ｈ笑闁告熬闄勬俊鍛婄▔瀹ュ洠鈧鈧宀搁崳娲晬閸喐顦ч梻?缂佹棏鍨拌ぐ?閻犱警鍨扮欢鐐烘晬婢跺﹤鏅搁弶鈺傜☉椤曨喖袙閺傜儵鍋撴担鐣屽劜閺夆晛娲╅惌鎯ь嚗閸曨剚笑闁告熬绠掗鈧柡鍌滃缁佸鎷犻弴鐐跺煂闁告艾鐭佸▍鍕媼娣囨墎鍋?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:21:3. 濞戞挸瀛╁Λ锕傚嫉婢跺娈╃紒鎾呭濞堟垿宕戣箛鏇ㄧ€查柨娑欘劖tate.json 閻庢稒顨嗛灞筋煶閺冨洨绠婚柕鍡曡€縍ESULT_FIELDS 濞戞挸绉磋ぐ澶愬Υ娑旂晛spect 闁哄倹婢橀·鍐偓娑欘殕椤斿矂寮伴姘剨闁?README 闁告艾鏈鐐哄Υ?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:22:4. 閻庣懓顦崣蹇涙晬濮濇硜tifact 闁哄倸娲ｅ▎銏ゅ触瀹ュ牏鐔呯€垫澘瀚伴埀顒€鍟撮埀顒佹偠閳ь兛榫歶mp 闂佹彃鐬煎▓鎴﹀磹婵傚憡姣愰幖杈剧細缁楀倿姊介幇鈹惧亾娴ｅ摜鎽嶉弶鈺傜〒閳荤厧銆掗崨顖涘€為柨娑樻箳AP/uloop闁挎稑顦埀?docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:23:
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2160:docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:26:闁稿繐鐗忕划鎵磼閹捐鍟堥悶娑樼焿缁辩櫗VERDICT: go | adjust | no-go`
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2162:docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md:28:- MUST_FIX闁挎稒纰嶉惁锟犲级閳ヨ櫕鍎?file:line闁靛棔绶氬Λ鑸碉紣濡硶鍋撴担瑙勫焸闁哄牊绋栭、鎴炵▔閹巻鍋撴笟鈧悰娆戞嫚娴ｈ鐓欐繛澶嬫磸閳ь兛绀佽ぐ鏌ュ触閿曚胶妲堝ù纰变簽濞堟垿宕氶妶鍡楃ウ
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:2211:docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md:55:| iter-05 | 闁糕晞娅ｉ、鍛媼閻愵剚鐓?| #7 闁?#8 闁?#9 | schema 閺夆晙鑳朵簺婵炴潙顑堥惁顖滅磼閸栵紕骞.bugfixignore`/閻℃帒鎳忓?repeat 闁汇垻鍠愰弲銉╂晬濞戞鐛撻柣妞绘櫅缂嶅﹤顩奸敐鍛闁?inspect 闁活亜顑呴崺?|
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
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8304:- `src/bugfix_loop/dap.py:37-41` 闁?**濞戞挸绉撮悾顒勫极鐎靛憡鐣?DAP header EOF 閻炴凹鍋勭紞瀣箣閹邦収鍔€閻?EOF闁?* 闁兼眹鍎茬粊锔炬嫚鐠囨彃鐓?`Content-Length: 3` 闁告艾娴峰ú鍧楀箳閵壯呮尝闁哄鍣︾槐婕檙ead_message` 閺夆晜鏌ㄥú?`None`闁挎稑鐭侀埀顒€濂旂粭澶愬及椤栨稑袚闁告稑锕ラ崺鍛村棘椤撶偞濮庨柨娑欑閻ㄧ喖鎮介妸锔界厵濞村吋纰嶆俊鎼佸箲閻旈攱缍庢繛鎴濈墛娴煎懓銇愰幘鑼▕閺夆晝鍋炵敮鏉戭潰閿濆懐鍩楅柛蹇斿▕濡挳濡?*闁哄牏鍠愬﹢婊呮偘鐏炶壈绀嬮柨?*濞寸姴鎳庡﹢顏嗕焊濮橆厽寮撻悹鍥嚙閸╁本绂掔拋宕囩Э header 閻庢稒顨夋俊顓㈠籍閼搁潧澶嶉柛娆愵殔閸忛亶宕欓埀?EOF闁挎稒娉ader 鐎瑰憡褰冪槐鎴炴叏鐎ｂ晝绋婚柡鍫簻閻ｎ剟骞嬮幇顓燁槯闁硅埖绋戦崵?`DAPError`闁?*濡ょ姴鐭侀惁澶愬棘鐟欏嫮銆婇柨?*闁哄倹婢橀·?`read_message(io.BytesIO(b"Content-Length: 3"))` 闁汇劌瀚弻鍥╂嚊閳ь剟濡?*闁告瑯鍨甸惁澶嬪椤忓嫬鐏查柟璇″櫙缁?*閻犲洢鍎寸欢顓㈠礂閵夈劌顏熼弶鈺傛煥濞?`None`闁挎稑鐭傚Λ鑸碉紣濡湱鐭濋悗娑櫭﹢顏堟晬濞戞粌顏熼柟鑸电☉閸?`DAPError`闁挎稑鑻崹顖氼潰閵堝鈧秴顔忛煫顓熷弿濠㈣泛绉查埀?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8305:- `src/bugfix_loop/probe.py:186-213, 230-253` 闁?**dump 闁哄稄绻濋悰娆撳椽鐏炵偓鏆梻鍡楁閻ュ懘寮垫径搴船闁烩晜鐗曢悾顒勫极鐎靛憡鐣卞鍫嗗啰姣堥弶鍫濇贡閺咁偊濡?* `validate_dump` 闁告瑯浜濋ˉ鍛村蓟閵夈儳鍞ㄩ柡鍫墰鐞氼偊宕圭€ｎ亝瀚查梺顔哄妼閸ㄥ骸鐣电仦绛嬫缂備焦鎸婚悗顖炴晬濞屾rite_dump` 闁搞儳濮甸婵嬪矗椤栨稑澶嶉柛娆愵殙缁夋挳姊归崹顔瑰亾閸忕厧鐏楅悺鎺戞噹閵囧洭宕氬Δ鍕┾偓鍐Υ娣囨獑ollect_dump` 闂傚嫭鍔曢崺妤佺閸℃濮庨柡浣规緲閹锋澘袙韫囧酣鍤?scope 闁汇劌瀚ぐ澶愭煂韫囨梹娈堕柨娑樿嫰瀹撳牆鈻介埄鍐╃畳闂傚嫭鍔曢崺?scope 闁诡剛绮弳鐔煎Υ?*闁哄牏鍠愬﹢婊呮偘鐏炶壈绀嬮柨?*闁哄稄绻濋悰娆撳箯閹烘梻鍗滈悺鎺戞噹閸ゎ厾鐥敃鈧悾楣冩⒐閸喖顔?闁轰椒鍗抽崳娲儍?dump闁挎稑鏈弫褰掓⒖閸℃氨绠栫紒瀣儎缁″啴姊介幇顒€鐓?scope 闁轰椒鍗抽崳娲嵁閼哥數鍨奸悹?`truncated`闁?*濡ょ姴鐭侀惁澶愬棘鐟欏嫮銆婇柨?*闁告帒妫楅崺鍡涙偨閵娿劎孝闂傗偓閸喖缍侀梺鎻掔箰閳ь剝鍋愬ú鍧楀箳閵夈劎娈堕柣?`write_dump`闁挎稑濂旀禍鎺楀矗婵犲嫭鏆忛弶鈺傛煥濞叉牗寰勮閸?scopes 闁汇劌瀚禍?adapter 閻犲鍟伴弫?`collect_dump`闁?*闁告瑯鍨甸惁澶嬪椤忓嫬鐏查柟璇″櫙缁?*闁兼眹鍎寸粔鎾⒔閹邦厽娈堕柟璇″枙缁稓鎮锝呯槷濞戞柨鎳庣€垫煡鏁嶇仦鎯х仐濠㈠爢鍥ф scopes 闁哄牜浜滆ぐ鍫ユ⒔閹邦亞鐟柡鍫簼閻栵絿鎷嬮悧鍫濈劵闁哄偆鍙忕槐婵嗩潰閵堝鈧秹骞嬮幇顔惧綄闁?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8307:- `src/bugfix_loop/tools.py:548-575, 627-639` 闁?**`.bugfixignore` 濞戞挸绉烽崗姗€宕犺ぐ鎺戝赋閻㈩垽濡囧ú鎷屻亹閺囩姵鐣?glob闁?* 闁告牕缍婇崢銈夊闯閵娾斁鍋撻幇顏堝殝婵絾妫佺欢婵堟崉椤栨氨绐炵紓浣稿濞嗐垽鏁嶇仦鑺ョ婵?`logs/*.log` 婵ɑ鐡曠换娆愮▔瀹ュ嫮绐楅柛鏍х秺閸樸倗绱掗崟顏咁偨 `a.log`闁挎稒绋戦幃鎾寸▔閳ь剟宕堕悙鍓佹濞戞梻鍠庨幏鐑芥偩?`directory` 闁告瑥鍊归弳鐔兼晬鐏炵偓锟ユ繛澶嬫礃鐎垫粍绂掗幘宕囨皑闁烩晝顭堥顔炬崉椤栨氨绐為悷娆欑秮閸ｆ潙螣閳ュ磭纭€闁靛棔绺糆ADME 闁逛絻鍎婚顖炴儍閸曨剚笑 glob闁挎稑濂旂徊楣冨棘閺夋鏉绘繛鏉戭儓閻︻垶宕ｉ鍥舵船闁?`build/` 闁告粌鏈Λ銈夋儎椤旇偐绉块柣?`*.log`闁?*闁哄牏鍠愬﹢婊呮偘鐏炶壈绀嬮柨?*闁衡偓椤栨稑鐦?README 闁圭鍋撻柟绋挎川濞堟垶绂掗幘宕囨皑闁烩晝顭堥?glob闁挎稑鑻懟鐔烘媼?sandbox 濠㈣泛绉撮崺妤佺▔?`grep_repo` 濞达綀娉曢弫銈嗙▔閳ь剟鎳涚€靛摜娉㈤柡瀣殠閳?*濡ょ姴鐭侀惁澶愬棘鐟欏嫮銆婇柨?*婵烇綀顕ф慨?`logs/*.log`闁挎稑鐬奸垾妯兼媼?`logs/a.log` 閻炴凹鍋夐悜锔芥交閸ラ绀夐柤鏉胯嫰閸欑偓绂掗弽顐ｇ獥鐟滅増娲滃▓鎴﹀棘閸ワ附顐介柟绋款槹鑶╃€殿喖绻楅～澶愬礆濞嗗海绠介柣锝嗙懀閳?*闁告瑯鍨甸惁澶嬪椤忓嫬鐏查柟璇″櫙缁?*闁兼眹鍎撮姘熼垾宕囩闁革负鍔岄ˇ鏌ュ礆閼搁潧鐏楅柟鍏肩矌閸屻劍绋夐婵堢煗闁告牕缍婇崢銈嗙▔瀹ュ懎鐓傞柣鈺婂枟閻栵綁寮崶锔筋偨闁挎稑鏈婵囥亜鐟欏嫬鐏囩紒鏂款儍閳?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8311:- `src/bugfix_loop/uloop.py:34-45, 117-122` 闁?`_parse_json` 闁煎啿鈧啘鎺楀几閹邦剦鍤犻悹鐐╂缁辨繃鎷呴崱妯兼⒕闁哄牆顦伴悧搴㈩殽?`Ready` 闊洤鎳橀妴蹇涘及椤栨氨顏撮悘蹇旀煥閳ь剛銆嬬槐鐩?Ready": "false"` 濞村吋淇洪～锕併亹閹捐尙绋婇柣顏嗗枎閳ь剛銆嬬槐婵堚偓浣冨閸?adapter 閻犲浂鍨伴崹?Unity 鐎瑰憡褰冨銊х磼椤忓倵鍋撻崒姘辩处閻犱緡鍠栭顕€鎮╅懜纰樺亾娴ｅ摜鎽熸繛鍫ユ涧娴犳稓鐚剧拠鑼偓鐑藉冀閿熺姷宕ｉ柕?*闁哄牏鍠愬﹢婊呮偘鐏炶壈绀嬮柨?*濞寸姴鎳忕敮鎾矗濡や焦顫栫痪顓у枤濞?JSON 閻㈩垰鍟惃?`true`闁?*濡ょ姴鐭侀惁澶愬棘鐟欏嫮銆婇柨?*闁?CLI 閺夆晜鏌ㄥú鏍偓娑欘殘椤戜焦绋?`"false"`闁挎稑鐬奸垾妯兼媼?`start()` 闁归攱甯炵划椋庣磼瑜忛悽濠氬Υ?*闁告瑯鍨甸惁澶嬪椤忓嫬鐏查柟璇″櫙缁?*闁兼眹鍎撮姘跺传瀹ュ懐瀹夊ù鐘茬Х閸忔﹢鏌呭宕囩畺 ready 婵☆偀鍋撻柡灞诲劵缁辨繂顫㈤妶澶堚偓宥夊箣閹邦喚褰岄柕?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8312:- `tests/test_engine_parity.py:87-88, 191` 闁?`_TIMING_RE` 濞村吋鑹鹃崹褰掓⒔閵堝棗顣查柡鍫濐槸鐏忣噣鏌?`in <闁轰焦婢橀悺?s` 闁汇劌瀚弸鍐嫉椤掑﹦绀夊☉鎾崇Ч濡剧儤绂?unittest 閻犱讲鍓濆鍌炴晬鐏炶棄璁查柤瀹犲Г婵℃悂鎯囬悢椋庢澖閺夊牊鎸搁崵顓烆啅椤旇偐纾藉☉鏃傚枎缂嶅﹥绋夐埀顒勫礌閺嶃劌绔撮柕鍡楀€哥紓鎾舵媼椤旇棄惟婵炴挸鎳忕粈鍌炴⒔閹邦剙鐓戦柛锔哄妽濡叉垹娑甸鐐暠 unittest timing 閻炴稑琚埀?*闁哄牏鍠愬﹢婊呮偘鐏炶壈绀嬮柨?*闁告瑯浜滈幏鐑芥偩閵夈儳绌块柟鍨唉缁诲秶鎮扮仦濂哥崜闁汇垻鍠撳▓鎴︽閻愮鈧鈧纰嶅鍌炴⒒閺夋垹鎽熸繛鍫㈠仯閳?*濡ょ姴鐭侀惁澶愬棘鐟欏嫮銆婇柨?*婵絾妫佺欢婵囩▔閳ь剙鈻撻棃娑樼樁闁告凹鍋呭﹢渚€骞囪箛搴ｇ枀闁哄倸娲﹀﹢?`completed in 3s` 闁汇劌瀚欢顓㈠礄閻氬绀夌痪顓у枦椤撹崵鈧懓鍟╃粭澶嬪濮樻剚娼舵繛鎾虫噺缁€鍌炲Υ?*闁告瑯鍨甸惁澶嬪椤忓嫬鐏查柟璇″櫙缁?*闁兼眹鍎撮姘跺棘閸ャ劍鎷遍悶姘煎亝濞存盯骞戦姀鈥崇亣 `in <t>s`闁挎稑鏈婵囥亜鐟欏嫬鐏囩紒鏂款儍閳?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8319:VERDICT: adjust
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8321:## MUST_FIX
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8323:- `src/bugfix_loop/dap.py:37-41` 闁?**濞戞挸绉撮悾顒勫极鐎靛憡鐣?DAP header EOF 閻炴凹鍋勭紞瀣箣閹邦収鍔€閻?EOF闁?* 闁兼眹鍎茬粊锔炬嫚鐠囨彃鐓?`Content-Length: 3` 闁告艾娴峰ú鍧楀箳閵壯呮尝闁哄鍣︾槐婕檙ead_message` 閺夆晜鏌ㄥú?`None`闁挎稑鐭侀埀顒€濂旂粭澶愬及椤栨稑袚闁告稑锕ラ崺鍛村棘椤撶偞濮庨柨娑欑閻ㄧ喖鎮介妸锔界厵濞村吋纰嶆俊鎼佸箲閻旈攱缍庢繛鎴濈墛娴煎懓銇愰幘鑼▕閺夆晝鍋炵敮鏉戭潰閿濆懐鍩楅柛蹇斿▕濡挳濡?*闁哄牏鍠愬﹢婊呮偘鐏炶壈绀嬮柨?*濞寸姴鎳庡﹢顏嗕焊濮橆厽寮撻悹鍥嚙閸╁本绂掔拋宕囩Э header 閻庢稒顨夋俊顓㈠籍閼搁潧澶嶉柛娆愵殔閸忛亶宕欓埀?EOF闁挎稒娉ader 鐎瑰憡褰冪槐鎴炴叏鐎ｂ晝绋婚柡鍫簻閻ｎ剟骞嬮幇顓燁槯闁硅埖绋戦崵?`DAPError`闁?*濡ょ姴鐭侀惁澶愬棘鐟欏嫮銆婇柨?*闁哄倹婢橀·?`read_message(io.BytesIO(b"Content-Length: 3"))` 闁汇劌瀚弻鍥╂嚊閳ь剟濡?*闁告瑯鍨甸惁澶嬪椤忓嫬鐏查柟璇″櫙缁?*閻犲洢鍎寸欢顓㈠礂閵夈劌顏熼弶鈺傛煥濞?`None`闁挎稑鐭傚Λ鑸碉紣濡湱鐭濋悗娑櫭﹢顏堟晬濞戞粌顏熼柟鑸电☉閸?`DAPError`闁挎稑鑻崹顖氼潰閵堝鈧秴顔忛煫顓熷弿濠㈣泛绉查埀?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8324:- `src/bugfix_loop/probe.py:186-213, 230-253` 闁?**dump 闁哄稄绻濋悰娆撳椽鐏炵偓鏆梻鍡楁閻ュ懘寮垫径搴船闁烩晜鐗曢悾顒勫极鐎靛憡鐣卞鍫嗗啰姣堥弶鍫濇贡閺咁偊濡?* `validate_dump` 闁告瑯浜濋ˉ鍛村蓟閵夈儳鍞ㄩ柡鍫墰鐞氼偊宕圭€ｎ亝瀚查梺顔哄妼閸ㄥ骸鐣电仦绛嬫缂備焦鎸婚悗顖炴晬濞屾rite_dump` 闁搞儳濮甸婵嬪矗椤栨稑澶嶉柛娆愵殙缁夋挳姊归崹顔瑰亾閸忕厧鐏楅悺鎺戞噹閵囧洭宕氬Δ鍕┾偓鍐Υ娣囨獑ollect_dump` 闂傚嫭鍔曢崺妤佺閸℃濮庨柡浣规緲閹锋澘袙韫囧酣鍤?scope 闁汇劌瀚ぐ澶愭煂韫囨梹娈堕柨娑樿嫰瀹撳牆鈻介埄鍐╃畳闂傚嫭鍔曢崺?scope 闁诡剛绮弳鐔煎Υ?*闁哄牏鍠愬﹢婊呮偘鐏炶壈绀嬮柨?*闁哄稄绻濋悰娆撳箯閹烘梻鍗滈悺鎺戞噹閸ゎ厾鐥敃鈧悾楣冩⒐閸喖顔?闁轰椒鍗抽崳娲儍?dump闁挎稑鏈弫褰掓⒖閸℃氨绠栫紒瀣儎缁″啴姊介幇顒€鐓?scope 闁轰椒鍗抽崳娲嵁閼哥數鍨奸悹?`truncated`闁?*濡ょ姴鐭侀惁澶愬棘鐟欏嫮銆婇柨?*闁告帒妫楅崺鍡涙偨閵娿劎孝闂傗偓閸喖缍侀梺鎻掔箰閳ь剝鍋愬ú鍧楀箳閵夈劎娈堕柣?`write_dump`闁挎稑濂旀禍鎺楀矗婵犲嫭鏆忛弶鈺傛煥濞叉牗寰勮閸?scopes 闁汇劌瀚禍?adapter 閻犲鍟伴弫?`collect_dump`闁?*闁告瑯鍨甸惁澶嬪椤忓嫬鐏查柟璇″櫙缁?*闁兼眹鍎寸粔鎾⒔閹邦厽娈堕柟璇″枙缁稓鎮锝呯槷濞戞柨鎳庣€垫煡鏁嶇仦鎯х仐濠㈠爢鍥ф scopes 闁哄牜浜滆ぐ鍫ユ⒔閹邦亞鐟柡鍫簼閻栵絿鎷嬮悧鍫濈劵闁哄偆鍙忕槐婵嗩潰閵堝鈧秹骞嬮幇顔惧綄闁?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8326:- `src/bugfix_loop/tools.py:548-575, 627-639` 闁?**`.bugfixignore` 濞戞挸绉烽崗姗€宕犺ぐ鎺戝赋閻㈩垽濡囧ú鎷屻亹閺囩姵鐣?glob闁?* 闁告牕缍婇崢銈夊闯閵娾斁鍋撻幇顏堝殝婵絾妫佺欢婵堟崉椤栨氨绐炵紓浣稿濞嗐垽鏁嶇仦鑺ョ婵?`logs/*.log` 婵ɑ鐡曠换娆愮▔瀹ュ嫮绐楅柛鏍х秺閸樸倗绱掗崟顏咁偨 `a.log`闁挎稒绋戦幃鎾寸▔閳ь剟宕堕悙鍓佹濞戞梻鍠庨幏鐑芥偩?`directory` 闁告瑥鍊归弳鐔兼晬鐏炵偓锟ユ繛澶嬫礃鐎垫粍绂掗幘宕囨皑闁烩晝顭堥顔炬崉椤栨氨绐為悷娆欑秮閸ｆ潙螣閳ュ磭纭€闁靛棔绺糆ADME 闁逛絻鍎婚顖炴儍閸曨剚笑 glob闁挎稑濂旂徊楣冨棘閺夋鏉绘繛鏉戭儓閻︻垶宕ｉ鍥舵船闁?`build/` 闁告粌鏈Λ銈夋儎椤旇偐绉块柣?`*.log`闁?*闁哄牏鍠愬﹢婊呮偘鐏炶壈绀嬮柨?*闁衡偓椤栨稑鐦?README 闁圭鍋撻柟绋挎川濞堟垶绂掗幘宕囨皑闁烩晝顭堥?glob闁挎稑鑻懟鐔烘媼?sandbox 濠㈣泛绉撮崺妤佺▔?`grep_repo` 濞达綀娉曢弫銈嗙▔閳ь剟鎳涚€靛摜娉㈤柡瀣殠閳?*濡ょ姴鐭侀惁澶愬棘鐟欏嫮銆婇柨?*婵烇綀顕ф慨?`logs/*.log`闁挎稑鐬奸垾妯兼媼?`logs/a.log` 閻炴凹鍋夐悜锔芥交閸ラ绀夐柤鏉胯嫰閸欑偓绂掗弽顐ｇ獥鐟滅増娲滃▓鎴﹀棘閸ワ附顐介柟绋款槹鑶╃€殿喖绻楅～澶愬礆濞嗗海绠介柣锝嗙懀閳?*闁告瑯鍨甸惁澶嬪椤忓嫬鐏查柟璇″櫙缁?*闁兼眹鍎撮姘熼垾宕囩闁革负鍔岄ˇ鏌ュ礆閼搁潧鐏楅柟鍏肩矌閸屻劍绋夐婵堢煗闁告牕缍婇崢銈嗙▔瀹ュ懎鐓傞柣鈺婂枟閻栵綁寮崶锔筋偨闁挎稑鏈婵囥亜鐟欏嫬鐏囩紒鏂款儍閳?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8330:- `src/bugfix_loop/uloop.py:34-45, 117-122` 闁?`_parse_json` 闁煎啿鈧啘鎺楀几閹邦剦鍤犻悹鐐╂缁辨繃鎷呴崱妯兼⒕闁哄牆顦伴悧搴㈩殽?`Ready` 闊洤鎳橀妴蹇涘及椤栨氨顏撮悘蹇旀煥閳ь剛銆嬬槐鐩?Ready": "false"` 濞村吋淇洪～锕併亹閹捐尙绋婇柣顏嗗枎閳ь剛銆嬬槐婵堚偓浣冨閸?adapter 閻犲浂鍨伴崹?Unity 鐎瑰憡褰冨銊х磼椤忓倵鍋撻崒姘辩处閻犱緡鍠栭顕€鎮╅懜纰樺亾娴ｅ摜鎽熸繛鍫ユ涧娴犳稓鐚剧拠鑼偓鐑藉冀閿熺姷宕ｉ柕?*闁哄牏鍠愬﹢婊呮偘鐏炶壈绀嬮柨?*濞寸姴鎳忕敮鎾矗濡や焦顫栫痪顓у枤濞?JSON 閻㈩垰鍟惃?`true`闁?*濡ょ姴鐭侀惁澶愬棘鐟欏嫮銆婇柨?*闁?CLI 閺夆晜鏌ㄥú鏍偓娑欘殘椤戜焦绋?`"false"`闁挎稑鐬奸垾妯兼媼?`start()` 闁归攱甯炵划椋庣磼瑜忛悽濠氬Υ?*闁告瑯鍨甸惁澶嬪椤忓嫬鐏查柟璇″櫙缁?*闁兼眹鍎撮姘跺传瀹ュ懐瀹夊ù鐘茬Х閸忔﹢鏌呭宕囩畺 ready 婵☆偀鍋撻柡灞诲劵缁辨繂顫㈤妶澶堚偓宥夊箣閹邦喚褰岄柕?
docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX.md:8331:- `tests/test_engine_parity.py:87-88, 191` 闁?`_TIMING_RE` 濞村吋鑹鹃崹褰掓⒔閵堝棗顣查柡鍫濐槸鐏忣噣鏌?`in <闁轰焦婢橀悺?s` 闁汇劌瀚弸鍐嫉椤掑﹦绀夊☉鎾崇Ч濡剧儤绂?unittest 閻犱讲鍓濆鍌炴晬鐏炶棄璁查柤瀹犲Г婵℃悂鎯囬悢椋庢澖閺夊牊鎸搁崵顓烆啅椤旇偐纾藉☉鏃傚枎缂嶅﹥绋夐埀顒勫礌閺嶃劌绔撮柕鍡楀€哥紓鎾舵媼椤旇棄惟婵炴挸鎳忕粈鍌炴⒔閹邦剙鐓戦柛锔哄妽濡叉垹娑甸鐐暠 unittest timing 閻炴稑琚埀?*闁哄牏鍠愬﹢婊呮偘鐏炶壈绀嬮柨?*闁告瑯浜滈幏鐑芥偩閵夈儳绌块柟鍨唉缁诲秶鎮扮仦濂哥崜闁汇垻鍠撳▓鎴︽閻愮鈧鈧纰嶅鍌炴⒒閺夋垹鎽熸繛鍫㈠仯閳?*濡ょ姴鐭侀惁澶愬棘鐟欏嫮銆婇柨?*婵絾妫佺欢婵囩▔閳ь剙鈻撻棃娑樼樁闁告凹鍋呭﹢渚€骞囪箛搴ｇ枀闁哄倸娲﹀﹢?`completed in 3s` 闁汇劌瀚欢顓㈠礄閻氬绀夌痪顓у枦椤撹崵鈧懓鍟╃粭澶嬪濮樻剚娼舵繛鎾虫噺缁€鍌炲Υ?*闁告瑯鍨甸惁澶嬪椤忓嫬鐏查柟璇″櫙缁?*闁兼眹鍎撮姘跺棘閸ャ劍鎷遍悶姘煎亝濞存盯骞戦姀鈥崇亣 `in <t>s`闁挎稑鏈婵囥亜鐟欏嫬鐏囩紒鏂款儍閳?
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

- `src/bugfix_loop/probe.py:161`閵嗕梗src/bugfix_loop/probe.py:187` 閳?**dump 闂€鍨闂勬劕鍩楃亸姘弓瑜般垺鍨氱€瑰本鏆ｆ總鎴犲閵?* `collect_dump` 瀹告煡妾洪崚?scope 閺佷即鍣洪崣濠傚綁闁插繐鈧ジ鏆辨惔锔肩礉娴?`make_dump` 娴犲秴甯弽铚傜箽鐎?`adapter` 閸?`breakpoint` 鐎涙顔岄敍娑氭纯閹恒儰绱堕崗銉╂毐閸婄厧鎮楅敍瀹峸rite_dump` 閻?`validate_dump` 娑旂喍绱伴幒銉ュ綀楠炶埖瀵旀稊鍛閵嗗倿浼╅崗宥堫嚖閹锋帒鎮庡▔鏇㈡毐鐠侯垰绶為惃鍕倞閻㈡唻绱濈€电鐭惧鍕摟濞堝灚婀侀柆鎾舵倞閿涘奔绲炬稉宥堝喕娴犮儴鐦夐弰搴㈠閺?dump 閸婂ジ鍏橀張澶夌瑐闂勬劑鈧? 
  **閸欘垵鐦夋导顏勫灲閹诡噯绱?* 閻劏绉撮梹?`breakpoint.condition` 閹?`adapter` 鐠嬪啰鏁?`make_dump`閵嗕梗write_dump`閿涙稖瀚㈡禒宥堝厴闁俺绻冮弽锟犵崣楠炶泛鍟撻崗銉礉闂€鍨鏉堝湱鏅禒宥嗘弓閸忔娊妫撮妴鍌氱紦鐠侇喗瀵滅€涙顔岀拋楣冩閹存牗妲戠涵顔藉笓闂勩倛鐭惧鍕摟濞堢绱濋獮鎯邦洬閻╂牜娲块幒銉︾€柅?dump 閻ㄥ嫭绁寸拠鏇樷偓?
## OPTIONAL

- `tests/test_engine_parity.py:89` 閳?`_TIMING_RE` 瀹告彃褰ч崠褰掑帳 閳ユ珐an N test(s) in 閳ヮ洐閳?鏉╂瑤绔撮弽鐓庣础閿涘奔鎱ㄦ径宥勭啊娴犵粯鍓?`in Ns` 鐞氼偅绔诲ú妤冩畱闂傤噣顣介敍娑楃稻閻╊喖澧犲▽鈩冩箒鐞涘矂顩?鐞涘苯鐔柨姘暰閿涘奔鎹㈤幇蹇氱翻閸戠儤鏋冮張顑胯厬閸欘亣顩﹂崠鍛儓鐠囥儳澧栧▓鍏哥矝娴兼俺顫﹂弴鎸庡床閵? 
  **閸欘垵鐦夋导顏勫灲閹诡噯绱?* 鐎?`app output: Ran 2 tests in 3s` 瑜版帊绔撮崠鏍ф倵閼汇儱褰傞悽鐔峰綁閸栨牭绱濈亸杈嚛閺勫簼绮涙导姘愁嚖濞撳懏绀傞棃?unittest 鏉堟挸鍤妴鍌氬讲閼板啳妾婚梽鎰暰鐎瑰本鏆ｆ潏鎾冲毉鐞涘被鈧?- `src/bugfix_loop/probe.py:237` 閳?scope 閺佷即鍣洪梽鎰煑閺勵垰婀?`list(adapter.get_scopes(top))` 鐎瑰本鏆ｉ崣鏍ф礀閸氬孩澧犻幋顏呮焽閵嗗倽绶崙鐑樻殶闁插繐褰堥梽鎰嫙濮濓絿鈥橀弽鍥唶 `truncated`閿涘奔绲剧搾鍛亣閸濆秴绨叉禒宥勭窗閸忓牐顫︾€瑰本鏆ｉ悧鈺佸閵? 
  **閸欘垵鐦夋导顏勫灲閹诡噯绱?* 閼汇儵鈧倿鍘ら崳銊ㄧ箲閸ョ偞鐎径褔鍣?scopes閿涘矂鍣伴梿鍡涙▉濞堝吀绮涙导姘帥閸掑棝鍘ょ€瑰本鏆ｉ崚妤勩€冮敍娑樺讲闁俺绻冮崚鍡涖€?閸楀繗顔呯粩顖涙殶闁插繘妾洪崚鑸靛灗娑撴捇妫惃鍕亣閸濆秴绨插ù瀣槸閸愬啿鐣鹃弰顖氭儊闂団偓鐟曚浇鐨熼弫娣偓?
## NOTES

- `src/bugfix_loop/dap.py:37` 閳?**瀹告彃鍙ч梻顓ㄧ窗** header 瀵偓婵鎮?EOF 娴兼碍濮?`DAPError`閿涙稒鏌婃晶鐐村焻閺?header 閻劋绶ョ憰鍡欐磰鐠囥儴鐭惧鍕┾偓?- `src/bugfix_loop/probe.py:35`閵嗕梗src/bugfix_loop/probe.py:237` 閳?**瀹告彃鍙ч梻顓ㄧ窗** scope 閺佷即鍣洪梽鎰煑娑?`MAX_SCOPES`閿涘矁绉撮梽鎰窗鐠佸墽鐤?`truncated`閵?- `src/bugfix_loop/probe.py:417`閵嗕梗src/bugfix_loop/probe.py:509` 閳?**瀹告彃鍙ч梻顓ㄧ窗** 閹烩剝澧滃鍌氱埗鐟欙箑褰傚〒鍛倞閿涙矖stop()` 娴兼氨绮撳銏犺嫙缁涘绶熸潻娑氣柤閵嗕礁鍙ч梻顓狀吀闁挸鑻?join reader 缁捐法鈻奸妴鍌涙煀婢х偞绁寸拠鏇☆洬閻╂牗褰欓幍瀣亼鐠愩儱鎮楅惃鍕箻缁嬪绔婚悶鍡愨偓?- `src/bugfix_loop/tools.py:561`閵嗕梗src/bugfix_loop/tools.py:649` 閳?**瀹告彃鍙ч梻顓ㄧ窗** 閸?`/` 閻ㄥ嫭膩瀵繑瀵滈惄绋款嚠鐠侯垰绶為崠褰掑帳閿涘奔绗夐崥?`/` 閻ㄥ嫭膩瀵繑瀵滅捄顖氱窞缂佸嫪娆㈤崠褰掑帳閿涙硞andbox 娑?`grep_repo` 閸忚京鏁ら崠褰掑帳闁槒绶妴鍌涙煀婢х偟娲拌ぐ?glob 濞村鐦憰鍡欐磰 `logs/*.log`閵?- `README.md:90`閵嗕梗README.md:126` 閳?**瀹告彃鍙ч梻顓ㄧ窗** 閺傚洦銆傜悰銉ュ帠娴?`inspect.artifact_manifest` 閸滃奔鎹㈤崝鈥崇摟濞?`artifact_globs`閵?- `src/bugfix_loop/uloop.py:119` 閳?**瀹告彃鍙ч梻顓ㄧ窗** 娴犲懏甯撮崣?`Ready is True`閿涘苯鐡х粭锔胯 `"false"` 娑撳秳绱伴柅姘崇箖濡偓閺屻儻绱遍弬鏉款杻濞村鐦憰鍡欐磰閵?- 濞村鐦紒鎾寸亯闁插洨鏁ゆ担鐘冲絹娓氭稓娈戦崺铏瑰殠閿?64 tests閿? 娑?Windows 闁夸焦绁寸拠鏇＄儲鏉╁浄绱氶敍娑欐拱鏉烆喗婀悪顒傜彌闁插秷绐囬妴?hook: Stop
hook: Stop Failed
tokens used
55,096
VERDICT: adjust

## MUST_FIX

- `src/bugfix_loop/probe.py:161`閵嗕梗src/bugfix_loop/probe.py:187` 閳?**dump 闂€鍨闂勬劕鍩楃亸姘弓瑜般垺鍨氱€瑰本鏆ｆ總鎴犲閵?* `collect_dump` 瀹告煡妾洪崚?scope 閺佷即鍣洪崣濠傚綁闁插繐鈧ジ鏆辨惔锔肩礉娴?`make_dump` 娴犲秴甯弽铚傜箽鐎?`adapter` 閸?`breakpoint` 鐎涙顔岄敍娑氭纯閹恒儰绱堕崗銉╂毐閸婄厧鎮楅敍瀹峸rite_dump` 閻?`validate_dump` 娑旂喍绱伴幒銉ュ綀楠炶埖瀵旀稊鍛閵嗗倿浼╅崗宥堫嚖閹锋帒鎮庡▔鏇㈡毐鐠侯垰绶為惃鍕倞閻㈡唻绱濈€电鐭惧鍕摟濞堝灚婀侀柆鎾舵倞閿涘奔绲炬稉宥堝喕娴犮儴鐦夐弰搴㈠閺?dump 閸婂ジ鍏橀張澶夌瑐闂勬劑鈧? 
  **閸欘垵鐦夋导顏勫灲閹诡噯绱?* 閻劏绉撮梹?`breakpoint.condition` 閹?`adapter` 鐠嬪啰鏁?`make_dump`閵嗕梗write_dump`閿涙稖瀚㈡禒宥堝厴闁俺绻冮弽锟犵崣楠炶泛鍟撻崗銉礉闂€鍨鏉堝湱鏅禒宥嗘弓閸忔娊妫撮妴鍌氱紦鐠侇喗瀵滅€涙顔岀拋楣冩閹存牗妲戠涵顔藉笓闂勩倛鐭惧鍕摟濞堢绱濋獮鎯邦洬閻╂牜娲块幒銉︾€柅?dump 閻ㄥ嫭绁寸拠鏇樷偓?
## OPTIONAL

- `tests/test_engine_parity.py:89` 閳?`_TIMING_RE` 瀹告彃褰ч崠褰掑帳 閳ユ珐an N test(s) in 閳ヮ洐閳?鏉╂瑤绔撮弽鐓庣础閿涘奔鎱ㄦ径宥勭啊娴犵粯鍓?`in Ns` 鐞氼偅绔诲ú妤冩畱闂傤噣顣介敍娑楃稻閻╊喖澧犲▽鈩冩箒鐞涘矂顩?鐞涘苯鐔柨姘暰閿涘奔鎹㈤幇蹇氱翻閸戠儤鏋冮張顑胯厬閸欘亣顩﹂崠鍛儓鐠囥儳澧栧▓鍏哥矝娴兼俺顫﹂弴鎸庡床閵? 
  **閸欘垵鐦夋导顏勫灲閹诡噯绱?* 鐎?`app output: Ran 2 tests in 3s` 瑜版帊绔撮崠鏍ф倵閼汇儱褰傞悽鐔峰綁閸栨牭绱濈亸杈嚛閺勫簼绮涙导姘愁嚖濞撳懏绀傞棃?unittest 鏉堟挸鍤妴鍌氬讲閼板啳妾婚梽鎰暰鐎瑰本鏆ｆ潏鎾冲毉鐞涘被鈧?- `src/bugfix_loop/probe.py:237` 閳?scope 閺佷即鍣洪梽鎰煑閺勵垰婀?`list(adapter.get_scopes(top))` 鐎瑰本鏆ｉ崣鏍ф礀閸氬孩澧犻幋顏呮焽閵嗗倽绶崙鐑樻殶闁插繐褰堥梽鎰嫙濮濓絿鈥橀弽鍥唶 `truncated`閿涘奔绲剧搾鍛亣閸濆秴绨叉禒宥勭窗閸忓牐顫︾€瑰本鏆ｉ悧鈺佸閵? 
  **閸欘垵鐦夋导顏勫灲閹诡噯绱?* 閼汇儵鈧倿鍘ら崳銊ㄧ箲閸ョ偞鐎径褔鍣?scopes閿涘矂鍣伴梿鍡涙▉濞堝吀绮涙导姘帥閸掑棝鍘ょ€瑰本鏆ｉ崚妤勩€冮敍娑樺讲闁俺绻冮崚鍡涖€?閸楀繗顔呯粩顖涙殶闁插繘妾洪崚鑸靛灗娑撴捇妫惃鍕亣閸濆秴绨插ù瀣槸閸愬啿鐣鹃弰顖氭儊闂団偓鐟曚浇鐨熼弫娣偓?
## NOTES

- `src/bugfix_loop/dap.py:37` 閳?**瀹告彃鍙ч梻顓ㄧ窗** header 瀵偓婵鎮?EOF 娴兼碍濮?`DAPError`閿涙稒鏌婃晶鐐村焻閺?header 閻劋绶ョ憰鍡欐磰鐠囥儴鐭惧鍕┾偓?- `src/bugfix_loop/probe.py:35`閵嗕梗src/bugfix_loop/probe.py:237` 閳?**瀹告彃鍙ч梻顓ㄧ窗** scope 閺佷即鍣洪梽鎰煑娑?`MAX_SCOPES`閿涘矁绉撮梽鎰窗鐠佸墽鐤?`truncated`閵?- `src/bugfix_loop/probe.py:417`閵嗕梗src/bugfix_loop/probe.py:509` 閳?**瀹告彃鍙ч梻顓ㄧ窗** 閹烩剝澧滃鍌氱埗鐟欙箑褰傚〒鍛倞閿涙矖stop()` 娴兼氨绮撳銏犺嫙缁涘绶熸潻娑氣柤閵嗕礁鍙ч梻顓狀吀闁挸鑻?join reader 缁捐法鈻奸妴鍌涙煀婢х偞绁寸拠鏇☆洬閻╂牗褰欓幍瀣亼鐠愩儱鎮楅惃鍕箻缁嬪绔婚悶鍡愨偓?- `src/bugfix_loop/tools.py:561`閵嗕梗src/bugfix_loop/tools.py:649` 閳?**瀹告彃鍙ч梻顓ㄧ窗** 閸?`/` 閻ㄥ嫭膩瀵繑瀵滈惄绋款嚠鐠侯垰绶為崠褰掑帳閿涘奔绗夐崥?`/` 閻ㄥ嫭膩瀵繑瀵滅捄顖氱窞缂佸嫪娆㈤崠褰掑帳閿涙硞andbox 娑?`grep_repo` 閸忚京鏁ら崠褰掑帳闁槒绶妴鍌涙煀婢х偟娲拌ぐ?glob 濞村鐦憰鍡欐磰 `logs/*.log`閵?- `README.md:90`閵嗕梗README.md:126` 閳?**瀹告彃鍙ч梻顓ㄧ窗** 閺傚洦銆傜悰銉ュ帠娴?`inspect.artifact_manifest` 閸滃奔鎹㈤崝鈥崇摟濞?`artifact_globs`閵?- `src/bugfix_loop/uloop.py:119` 閳?**瀹告彃鍙ч梻顓ㄧ窗** 娴犲懏甯撮崣?`Ready is True`閿涘苯鐡х粭锔胯 `"false"` 娑撳秳绱伴柅姘崇箖濡偓閺屻儻绱遍弬鏉款杻濞村鐦憰鍡欐磰閵?- 濞村鐦紒鎾寸亯闁插洨鏁ゆ担鐘冲絹娓氭稓娈戦崺铏瑰殠閿?64 tests閿? 娑?Windows 闁夸焦绁寸拠鏇＄儲鏉╁浄绱氶敍娑欐拱鏉烆喗婀悪顒傜彌闁插秷绐囬妴?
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
session id: 01a289a8-a525-76e2-a891-bd1cfca2a781
--------
user
缁楊兛绗佹潪顔兼礀鐎光槄绱檙ev3閿涘绱濋崣顏勵槻閺?rev2 閻ㄥ嫬澧挎担娆撱€嶉敍灞筋吀閺屻儱鎮撴稉鈧張顏呭絹娴溿倕浼愭担婊冨隘閵?
rev2 閻?MUST_FIX 瀹告彃顦╅悶鍡窗
1. probe.py閿涙碍鏌婃晶?FIELD_LIMITS閿涘潊dapter 100 / target 1000 / created_at 100 / stopped_reason 200 / breakpoint.file 1000 / exception 200 / condition 500閿涘鈧慷ake_dump 閸愭瑥鍙嗛崜宥嗗瘻鐎涙顔岄幋顏呮焽閿涙硣alidate_dump 鐎电懓鎮撴稉鈧紒鍕摟濞堥潧浠涙稉濠囨閺嶏繝鐛欓敍鍧祌ite 娑?read 閸氬奔绔存總鎴犲閿涘鈧倹鏌婃晶鐐寸ゴ鐠?test_field_limits_are_enforced_on_write_and_read閿涙艾鍘涢弬顓♀枅 make_dump 閹搭亝鏌囬崥?validate 闁俺绻冮敍灞藉晙缁♀剝鏁?adapter 鐡掑懘妾洪弬顓♀枅 validate 閹舵盯鏁婇妴?2. test_engine_parity.py閿涙瓨TIMING_RE 閺€閫涜礋鐞涘矂鏁嬬€?(?m)^(Ran \d+ tests? in )\d+(?:\.\d+)?s$閿涘本绁寸拠鏇熸焽鐟封偓 "app output: Ran 2 tests in 3s" 娑撳秷顫﹀〒鍛閵?
閸╄櫣鍤庨敍姝匶THONPATH=src python -m unittest discover -s tests -q 閳?Ran 165 tests, OK閿? 娑?Windows 闁夸焦绁寸拠?skip閿涘鈧?
鐠囩柉绶崙?VERDICT: go | adjust | no-go + MUST_FIX / OPTIONAL / NOTES閿涘潚ile:line + 閸欘垵鐦夋导顏勫灲閹诡噯绱氶妴鍌濆娑撱倝銆嶉崸鍥у嚒閸忔娊妫存稉鏃€妫ら弬浼存６妫版﹫绱濋惄瀛樺复缂?go閵?

hook: SessionStart
hook: SessionStart Completed
hook: UserPromptSubmit
hook: UserPromptSubmit Completed
codex
鐏忓繗鎼愰崫銉礉閹存垳绱伴幐澶婂涧鐠囪娲栫€光剝顥呴弻銉ョ秼閸撳秵婀幓鎰唉瀹割喖绱撻妴浣锋崲閸斺剝藟閹恒儲鏋冩禒璺烘嫲閻╃鍙х€圭偟骞?濞村鐦敍宀勫櫢閻愯鐗崇€?rev2 娑撱倝銆嶉弰顖氭儊閸忔娊妫撮敍灞借嫙閻妲搁崥锕€绱╅崗銉︽煀閸ョ偛缍婇妴?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '& "$env:USERPROFILE'"\\.codex\\hooks\\run-ruoxi-brain.cmd\"; rg --files -g 'AGENTS.md' -g 'docs/.hermes/tasks/**/task.json' -g 'docs/.hermes/tasks/**/status.json' -g 'docs/.hermes/context.md'; git status --short --branch; git diff --stat; git diff --check" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 616ms:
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
warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
 README.md                   |  26 ++++-
 src/bugfix_loop/nodes.py    | 124 ++++++++++++++++++++---
 src/bugfix_loop/runner.py   | 119 +++++++++++++++++++++-
 src/bugfix_loop/state.py    |   6 ++
 src/bugfix_loop/tools.py    | 118 ++++++++++++++++++++--
 tests/test_bugfix_loop.py   | 233 ++++++++++++++++++++++++++++++++++++++++++++
 tests/test_engine_parity.py |  16 ++-
 tests/test_patch_apply.py   |  11 ++-
 8 files changed, 623 insertions(+), 30 deletions(-)

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git diff -- src/bugfix_loop/nodes.py src/bugfix_loop/runner.py src/bugfix_loop/state.py src/bugfix_loop/tools.py tests/test_bugfix_loop.py tests/test_patch_apply.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg --files docs/.threeforge/tasks/auto-test-debug; Get-ChildItem -Force' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content -Encoding UTF8 src/bugfix_loop/probe.py; Get-Content -Encoding UTF8 tests/test_probe.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git diff -- tests/test_engine_parity.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 251ms:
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
diff --git a/src/bugfix_loop/tools.py b/src/bugfix_loop/tools.py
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

 succeeded in 263ms:
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX.md
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX-REV3.md
docs/.threeforge/tasks/auto-test-debug\design\REVIEW-CODEX-REV2.md
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt.md
docs/.threeforge/tasks/auto-test-debug\design\codex-review-prompt-rev2.md
docs/.threeforge/tasks/auto-test-debug\design\00-iteration-map.md

    閻╊喖缍?E:\_Proj\LangGraphProj\bugfix-loop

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
-a---          2026/12/18    22:50           9851 README.md


 succeeded in 219ms:
diff --git a/tests/test_engine_parity.py b/tests/test_engine_parity.py
index 0b42539..476d708 100644
--- a/tests/test_engine_parity.py
+++ b/tests/test_engine_parity.py
@@ -85,6 +85,8 @@ _KNOWN_DIVERGENCES = {("RuntimeError", "GraphRecursionError")}
 
 #: Transient sandbox path embedded in verify output / escalate reports.
 _SANDBOX_PATH_RE = re.compile(r"bugfix-sandbox-[A-Za-z0-9_.-]+")
+#: unittest prints wall-clock timings that differ between two engine runs.
+_TIMING_RE = re.compile(r"(?m)^(Ran \d+ tests? in )\d+(?:\.\d+)?s$")
 
 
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
+        text = "Ran 2 tests in 0.001s\ncompleted in 3s\napp output: Ran 2 tests in 3s"
+        self.assertEqual(
+            _TIMING_RE.sub(r"\1<t>s", text),
+            "Ran 2 tests in <t>s\ncompleted in 3s\napp output: Ran 2 tests in 3s",
+        )
+
     @unittest.skipUnless(runtime.HAS_LANGGRAPH, "langgraph not installed")
     @requires_patch
     def test_engine_parity(self):

 succeeded in 249ms:
"""Debug probe framework.

A *probe session* drives a debug adapter to a breakpoint and captures a
structured dump (call stack + scopes + variables).  Adapters (DAP, CDP,
Unity uloop, ...) implement :class:`DebugAdapter`; this module owns the
provider-independent parts:

- the adapter registry (:func:`register_debug_adapter`),
- the versioned dump schema (:func:`make_dump` / :func:`validate_dump`),
- persistence under ``<thread>/artifacts/debug/`` (:func:`write_dump`),
- bounded summaries for the LLM (:func:`summarize_dump`),
- VS Code launch/tasks config generation (:func:`write_vscode_configs`).

Everything here is deterministic and offline: adapters are the only part
that talks to a real debugger.
"""

from __future__ import annotations

import json
import subprocess
import time
from pathlib import Path

from .dap import DAPClient

#: Version of the dump JSON schema (see ``make_dump``).
DUMP_SCHEMA_VERSION = 1

#: Directory (under a thread dir) holding debug dumps.
DEBUG_DIRNAME = "debug"

#: Hard caps applied while collecting a dump.
MAX_FRAMES = 20
MAX_SCOPES = 10
MAX_VARIABLES_PER_SCOPE = 50
MAX_VALUE_CHARS = 500


class DebugAdapterError(RuntimeError):
    """The adapter could not start, attach or answer a request."""


class DebugAdapter:
    """Minimal debugger interface implemented by every adapter.

    A real adapter maps these calls onto its protocol (DAP requests, CDP
    commands, uloop CLI calls).  ``get_stack`` / ``get_scopes`` /
    ``get_variables`` return plain JSON-able structures (see ``make_dump``).
    """

    name = "null"

    def start(self, *, target: str) -> None:
        raise DebugAdapterError("no debug adapter registered")

    def set_breakpoint(
        self,
        *,
        file: str | None = None,
        line: int | None = None,
        exception: str | None = None,
        condition: str | None = None,
    ) -> None:
        raise DebugAdapterError("no debug adapter registered")

    def continue_(self) -> dict:
        raise DebugAdapterError("no debug adapter registered")

    def step(self, kind: str = "next") -> dict:
        raise DebugAdapterError("no debug adapter registered")

    def get_stack(self) -> list[dict]:
        raise DebugAdapterError("no debug adapter registered")

    def get_scopes(self, frame_id: int) -> list[dict]:
        raise DebugAdapterError("no debug adapter registered")

    def get_variables(self, variables_reference: int) -> list[dict]:
        raise DebugAdapterError("no debug adapter registered")

    def stop(self) -> None:
        pass


class NullDebugAdapter(DebugAdapter):
    """Explicit placeholder: every request fails with a clear message."""

    name = "null"


_ADAPTERS: dict[str, type[DebugAdapter]] = {"null": NullDebugAdapter}


def register_debug_adapter(name: str, adapter_cls: type[DebugAdapter]) -> None:
    """Register a debug adapter class under ``name``."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
    if not (isinstance(adapter_cls, type) and issubclass(adapter_cls, DebugAdapter)):
        raise ValueError(f"adapter {name!r} must be a DebugAdapter subclass")
    _ADAPTERS[name.strip()] = adapter_cls


def get_debug_adapter(name: str = "null") -> DebugAdapter:
    """Instantiate a registered adapter; unknown names raise ``ValueError``."""
    try:
        adapter_cls = _ADAPTERS[name]
    except KeyError:
        known = ", ".join(sorted(_ADAPTERS))
        raise ValueError(
            f"unknown debug adapter: {name!r} (registered: {known})"
        ) from None
    return adapter_cls()


def adapter_names() -> list[str]:
    return sorted(_ADAPTERS)


# --------------------------------------------------------------------------- #
# dump schema
# --------------------------------------------------------------------------- #

def _bounded(value, limit: int = MAX_VALUE_CHARS) -> str:
    text = "" if value is None else str(value)
    return text[:limit]


def _bounded_or_none(value, limit: int):
    return None if value is None else str(value)[:limit]


#: Field-level length caps: the dump contract is enforced on write *and* read.
FIELD_LIMITS = {
    "adapter": 100,
    "target": 1000,
    "created_at": 100,
    "stopped_reason": 200,
    "breakpoint.file": 1000,
    "breakpoint.exception": 200,
    "breakpoint.condition": MAX_VALUE_CHARS,
}


def make_dump(
    *,
    adapter: str,
    target: str,
    breakpoint: dict,
    stack: list[dict],
    scopes: list[dict],
    stopped_reason: str = "",
    truncated: bool = False,
) -> dict:
    """Build a versioned dump.

    Shape::

        {
          "schema_version": 1,
          "adapter": "dap-python",
          "target": "...",
          "created_at": "2026-12-18T09:00:00Z",
          "stopped_reason": "exception",
          "breakpoint": {"file", "line", "exception", "condition"},
          "stack": [{"frame_id", "name", "file", "line"}],
          "scopes": [{"name", "variables": [{"name", "type", "value"}]}],
          "truncated": false
        }
    """
    return {
        "schema_version": DUMP_SCHEMA_VERSION,
        "adapter": _bounded(adapter, FIELD_LIMITS["adapter"]),
        "target": _bounded(target, FIELD_LIMITS["target"]),
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "stopped_reason": _bounded(stopped_reason, FIELD_LIMITS["stopped_reason"]),
        "breakpoint": {
            "file": _bounded_or_none(breakpoint.get("file"), FIELD_LIMITS["breakpoint.file"]),
            "line": breakpoint.get("line"),
            "exception": _bounded_or_none(
                breakpoint.get("exception"), FIELD_LIMITS["breakpoint.exception"]
            ),
            "condition": _bounded_or_none(
                breakpoint.get("condition"), FIELD_LIMITS["breakpoint.condition"]
            ),
        },
        "stack": stack,
        "scopes": scopes,
        "truncated": bool(truncated),
    }


#: Required top-level fields and their expected Python types.
_DUMP_FIELDS = {
    "schema_version": int,
    "adapter": str,
    "target": str,
    "created_at": str,
    "stopped_reason": str,
    "breakpoint": dict,
    "stack": list,
    "scopes": list,
    "truncated": bool,
}


def validate_dump(dump: dict) -> dict:
    """Raise ``ValueError`` unless ``dump`` matches the schema; else return it."""
    if not isinstance(dump, dict):
        raise ValueError(f"debug dump must be a JSON object, got {type(dump).__name__}")
    for field, expected in _DUMP_FIELDS.items():
        if field not in dump:
            raise ValueError(f"debug dump is missing field {field!r}")
        value = dump[field]
        # bool is an int subclass: reject it where an int is expected.
        if expected is int and isinstance(value, bool):
            raise ValueError(f"debug dump field {field!r} has the wrong type: bool")
        if not isinstance(value, expected):
            raise ValueError(
                f"debug dump field {field!r} has the wrong type: "
                f"{type(value).__name__} (expected {expected.__name__})"
            )
    for field, limit in FIELD_LIMITS.items():
        if field.startswith("breakpoint."):
            value = (dump.get("breakpoint") or {}).get(field.split(".", 1)[1])
        else:
            value = dump.get(field)
        if value is not None and len(str(value)) > limit:
            raise ValueError(
                f"debug dump field {field!r} exceeds its limit of {limit} characters"
            )
    if dump["schema_version"] != DUMP_SCHEMA_VERSION:
        raise ValueError(
            f"unsupported debug dump schema_version: {dump['schema_version']} "
            f"(this build supports {DUMP_SCHEMA_VERSION})"
        )
    for frame in dump["stack"]:
        if not isinstance(frame, dict) or "frame_id" not in frame:
            raise ValueError(f"malformed stack frame: {frame!r}")
    for scope in dump["scopes"]:
        if not isinstance(scope, dict) or not isinstance(scope.get("variables"), list):
            raise ValueError(f"malformed scope: {scope!r}")
    return dump


def collect_dump(
    adapter: DebugAdapter,
    *,
    target: str,
    breakpoint: dict,
    stopped_reason: str = "",
    max_frames: int = MAX_FRAMES,
    max_variables: int = MAX_VARIABLES_PER_SCOPE,
) -> dict:
    """Drive ``adapter`` (already stopped at a breakpoint) into a dump.

    Stack frames and per-scope variables are capped; the dump records
    ``truncated`` when anything was dropped.
    """
    stack = list(adapter.get_stack())
    truncated = len(stack) > max_frames
    stack = stack[:max_frames]
    scopes: list[dict] = []
    top = stack[0]["frame_id"] if stack else None
    if top is not None:
        raw_scopes = list(adapter.get_scopes(top))
        if len(raw_scopes) > MAX_SCOPES:
            truncated = True
            raw_scopes = raw_scopes[:MAX_SCOPES]
        for scope in raw_scopes:
            variables = list(adapter.get_variables(scope.get("variables_reference", 0)))
            if len(variables) > max_variables:
                truncated = True
                variables = variables[:max_variables]
            scopes.append(
                {
                    "name": _bounded(scope.get("name"), 100),
                    "variables": [
                        {
                            "name": _bounded(var.get("name"), 100),
                            "type": _bounded(var.get("type"), 100),
                            "value": _bounded(var.get("value")),
                        }
                        for var in variables
                    ],
                }
            )
    return make_dump(
        adapter=adapter.name,
        target=target,
        breakpoint=breakpoint,
        stack=[
            {
                "frame_id": frame.get("frame_id"),
                "name": _bounded(frame.get("name"), 200),
                "file": _bounded(frame.get("file"), 500),
                "line": frame.get("line"),
            }
            for frame in stack
        ],
        scopes=scopes,
        stopped_reason=stopped_reason,
        truncated=truncated,
    )


# --------------------------------------------------------------------------- #
# persistence + summaries
# --------------------------------------------------------------------------- #

def debug_dir(artifacts_dir: str | Path) -> Path:
    return Path(artifacts_dir) / "artifacts" / DEBUG_DIRNAME


def write_dump(artifacts_dir: str | Path, dump: dict) -> Path:
    """Validate and persist one dump; returns the written path."""
    validate_dump(dump)
    directory = debug_dir(artifacts_dir)
    directory.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
    path = directory / f"dump-{stamp}-{len(list(directory.glob('dump-*.json')))}.json"
    path.write_text(
        json.dumps(dump, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return path


def load_debug_dumps(artifacts_dir: str | Path) -> list[dict]:
    """All valid dumps under ``<artifacts_dir>/artifacts/debug``, oldest first."""
    directory = debug_dir(artifacts_dir)
    if not directory.is_dir():
        return []
    dumps: list[dict] = []
    for path in sorted(directory.glob("dump-*.json")):
        try:
            dumps.append(validate_dump(json.loads(path.read_text(encoding="utf-8"))))
        except (OSError, ValueError):
            continue  # a corrupt dump must not abort the run
    return dumps


def summarize_dump(dump: dict, max_chars: int = 2000) -> str:
    """Compact, LLM-oriented rendering of one dump (always bounded)."""
    lines = [
        f"adapter={dump.get('adapter')} stopped={dump.get('stopped_reason') or '-'} "
        f"target={_bounded(dump.get('target'), 200)}"
    ]
    bp = dump.get("breakpoint") or {}
    lines.append(
        "breakpoint="
        + ",".join(
            f"{key}:{bp.get(key)}" for key in ("file", "line", "exception", "condition")
            if bp.get(key) is not None
        )
    )
    stack = dump.get("stack") or []
    for frame in stack[:5]:
        lines.append(
            f"  at {frame.get('name')} ({frame.get('file')}:{frame.get('line')})"
        )
    if len(stack) > 5:
        lines.append(f"  ... {len(stack) - 5} more frame(s)")
    for scope in (dump.get("scopes") or [])[:3]:
        lines.append(f"  [{scope.get('name')}]")
        for var in (scope.get("variables") or [])[:10]:
            lines.append(f"    {var.get('name')}: {var.get('type')} = {var.get('value')}")
        extra = len(scope.get("variables") or []) - 10
        if extra > 0:
            lines.append(f"    ... {extra} more variable(s)")
    if dump.get("truncated"):
        lines.append("  (truncated by the probe)")
    text = "\n".join(lines)
    return text[:max_chars]


def debug_context(artifacts_dir: str | Path, max_chars: int = 4000) -> str:
    """Summaries of all dumps, bounded as a block (for the locate prompt)."""
    dumps = load_debug_dumps(artifacts_dir)
    if not dumps:
        return ""
    blocks = [summarize_dump(dump) for dump in dumps]
    return ("\n\n".join(blocks))[:max_chars]


# --------------------------------------------------------------------------- #
# DAP adapter (drives an external Debug Adapter Protocol process)
# --------------------------------------------------------------------------- #

class DAPDebugAdapter(DebugAdapter):
    """Drive an external DAP adapter process (debugpy, netcoredbg, ...).

    ``command`` is the adapter executable.  ``launch_args`` / ``attach_args``
    are merged into the ``launch`` / ``attach`` request; when ``attach_args``
    is non-empty an ``attach`` request is sent instead of ``launch``.
    Breakpoints must be set before the first continue/step: DAP requires
    ``configurationDone`` after breakpoints, so it is sent lazily.
    """

    name = "dap"

    def __init__(
        self,
        command: list[str],
        *,
        launch_args: dict | None = None,
        attach_args: dict | None = None,
        cwd: str | None = None,
        timeout: float = 10.0,
    ):
        self.command = list(command)
        self.launch_args = dict(launch_args or {})
        self.attach_args = dict(attach_args or {})
        self.cwd = cwd
        self.timeout = timeout
        self._process = None
        self._client = None
        self._configured = False
        self._thread_id = None
        self._stopped: dict = {}

    def _require_client(self) -> DAPClient:
        if self._client is None:
            raise DebugAdapterError("DAP adapter is not started; call start() first")
        return self._client

    def start(self, *, target: str) -> None:
        if self._client is not None:
            raise DebugAdapterError("DAP adapter is already started")
        self._process = subprocess.Popen(
            self.command,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            cwd=self.cwd,
        )
        try:
            self._client = DAPClient(
                self._process.stdout, self._process.stdin, timeout=self.timeout
            )
            self._client.start()
            self._client.initialize()
            if self.attach_args:
                self._client.attach({**self.attach_args, "target": target})
            else:
                self._client.launch({"program": target, **self.launch_args})
            self._client.wait_event("initialized")
        except BaseException:
            # A failed handshake must not leave the adapter process running.
            self.stop()
            raise

    def set_breakpoint(
        self,
        *,
        file: str | None = None,
        line: int | None = None,
        exception: str | None = None,
        condition: str | None = None,
    ) -> None:
        client = self._require_client()
        if exception:
            client.set_exception_breakpoints([exception])
            return
        if not file or line is None:
            raise DebugAdapterError("a source breakpoint needs both file and line")
        breakpoint = {"line": int(line)}
        if condition:
            breakpoint["condition"] = condition
        body = client.set_breakpoints(file, [breakpoint])
        verified = [bp for bp in body.get("breakpoints") or [] if bp.get("verified")]
        if not verified:
            raise DebugAdapterError(f"DAP adapter rejected the breakpoint at {file}:{line}")

    def _ensure_configuration_done(self) -> None:
        if not self._configured:
            self._require_client().configuration_done()
            self._configured = True

    def _wait_stopped(self) -> dict:
        event = self._require_client().wait_event("stopped")
        self._stopped = event.get("body") or {}
        thread_id = self._stopped.get("threadId")
        if thread_id is not None:
            self._thread_id = thread_id
        return self._stopped

    def continue_(self) -> dict:
        self._ensure_configuration_done()
        self._require_client().continue_(self._thread_id or 1)
        return self._wait_stopped()

    def step(self, kind: str = "next") -> dict:
        client = self._require_client()
        self._ensure_configuration_done()
        methods = {"next": client.next_, "in": client.step_in, "out": client.step_out}
        try:
            method = methods[kind]
        except KeyError:
            raise ValueError(
                f"unknown step kind: {kind!r} (expected next/in/out)"
            ) from None
        method(self._thread_id or 1)
        return self._wait_stopped()

    def get_stack(self) -> list[dict]:
        body = self._require_client().stack_trace(self._thread_id or 1)
        frames = []
        for frame in body.get("stackFrames") or []:
            source = frame.get("source") or {}
            frames.append(
                {
                    "frame_id": frame.get("id"),
                    "name": frame.get("name"),
                    "file": source.get("path") or source.get("name"),
                    "line": frame.get("line"),
                }
            )
        return frames

    def get_scopes(self, frame_id: int) -> list[dict]:
        body = self._require_client().scopes(frame_id)
        return [
            {
                "name": scope.get("name"),
                "variables_reference": scope.get("variablesReference", 0),
            }
            for scope in body.get("scopes") or []
        ]

    def get_variables(self, variables_reference: int) -> list[dict]:
        if not variables_reference:
            return []
        body = self._require_client().variables(variables_reference)
        return [
            {"name": var.get("name"), "type": var.get("type"), "value": var.get("value")}
            for var in body.get("variables") or []
        ]

    def stop(self) -> None:
        client, process = self._client, self._process
        self._client = None
        self._process = None
        self._configured = False
        self._thread_id = None
        self._stopped = {}
        if client is not None:
            client.disconnect(terminate_debuggee=True, timeout=2.0)
        if process is not None:
            try:
                process.terminate()
                process.wait(timeout=5)
            except Exception:  # noqa: BLE001 - best effort cleanup
                try:
                    process.kill()
                    process.wait(timeout=5)
                except Exception:  # noqa: BLE001
                    pass
            for stream in (process.stdin, process.stdout):
                try:
                    if stream is not None:
                        stream.close()
                except OSError:
                    pass
        if client is not None:
            client.join(timeout=2)


register_debug_adapter("dap", DAPDebugAdapter)


# --------------------------------------------------------------------------- #
# IDE (VS Code) configuration generation
# --------------------------------------------------------------------------- #

#: Per-adapter launch configuration templates.
_LAUNCH_TEMPLATES = {
    "null": [
        {
            "name": "bugfix-loop: attach (manual)",
            "type": "node",
            "request": "attach",
            "port": 9229,
        }
    ],
    "dap-python": [
        {
            "name": "bugfix-loop: Python",
            "type": "debugpy",
            "request": "launch",
            "program": "${file}",
            "console": "integratedTerminal",
        }
    ],
    "cdp-browser": [
        {
            "name": "bugfix-loop: Browser",
            "type": "chrome",
            "request": "launch",
            "url": "http://localhost:8080",
        }
    ],
    "uloop-unity": [
        {
            "name": "bugfix-loop: Unity",
            "type": "vstuc",
            "request": "attach",
            "endPoint": "127.0.0.1:56000",
        }
    ],
}


def launch_configurations(adapter: str = "null") -> list[dict]:
    return [dict(item) for item in _LAUNCH_TEMPLATES.get(adapter, _LAUNCH_TEMPLATES["null"])]


def _merge_named(existing: list, additions: list, key: str = "name") -> list:
    """Append additions whose ``key`` value is not present yet (order kept)."""
    seen = {item.get(key) for item in existing if isinstance(item, dict)}
    merged = list(existing)
    for item in additions:
        if item.get(key) not in seen:
            merged.append(item)
            seen.add(item.get(key))
    return merged


def write_vscode_configs(
    repo: str | Path, *, adapter: str = "null", command: str = "bugfix-loop"
) -> list[str]:
    """Create/merge ``.vscode/launch.json`` and ``.vscode/tasks.json``.

    Existing configurations/tasks are preserved; only missing entries are
    appended (idempotent).  A file that is not valid JSON aborts with
    ``ValueError`` instead of being overwritten.  Returns the written paths.
    """
    vscode = Path(repo) / ".vscode"
    vscode.mkdir(parents=True, exist_ok=True)

    launch_path = vscode / "launch.json"
    if launch_path.is_file():
        launch = json.loads(launch_path.read_text(encoding="utf-8"))
        if not isinstance(launch, dict):
            raise ValueError(f"{launch_path} must contain a JSON object")
    else:
        launch = {"version": "0.2.0", "configurations": []}
    launch["configurations"] = _merge_named(
        list(launch.get("configurations") or []), launch_configurations(adapter)
    )
    launch_path.write_text(
        json.dumps(launch, ensure_ascii=False, indent=4) + "\n", encoding="utf-8"
    )

    tasks_path = vscode / "tasks.json"
    if tasks_path.is_file():
        tasks = json.loads(tasks_path.read_text(encoding="utf-8"))
        if not isinstance(tasks, dict):
            raise ValueError(f"{tasks_path} must contain a JSON object")
    else:
        tasks = {"version": "2.0.0", "tasks": []}
    additions = [
        {
            "label": "bugfix-loop: run task",
            "type": "shell",
            "command": f"{command} run --task ${{input:bugfixTask}}",
            "problemMatcher": [],
        }
    ]
    tasks["tasks"] = _merge_named(list(tasks.get("tasks") or []), additions, key="label")
    inputs = list(tasks.get("inputs") or [])
    if not any(item.get("id") == "bugfixTask" for item in inputs if isinstance(item, dict)):
        inputs.append(
            {
                "id": "bugfixTask",
                "type": "promptString",
                "description": "Path to the bugfix task JSON",
            }
        )
    tasks["inputs"] = inputs
    tasks_path.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=4) + "\n", encoding="utf-8"
    )
    return [str(launch_path), str(tasks_path)]


__all__ = [
    "DEBUG_DIRNAME",
    "DUMP_SCHEMA_VERSION",
    "DebugAdapter",
    "DebugAdapterError",
    "DAPDebugAdapter",
    "NullDebugAdapter",
    "adapter_names",
    "collect_dump",
    "debug_context",
    "debug_dir",
    "get_debug_adapter",
    "launch_configurations",
    "load_debug_dumps",
    "make_dump",
    "register_debug_adapter",
    "summarize_dump",
    "validate_dump",
    "write_dump",
    "write_vscode_configs",
]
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

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content -Encoding UTF8 docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV2.md; Get-Content -Encoding UTF8 docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV3.md; rg -n "FIELD_LIMITS|test_field_limits|_TIMING_RE|app output: Ran|def make_dump|def validate_dump" src/bugfix_loop/probe.py tests/test_probe.py tests/test_engine_parity.py' in E:\_Proj\LangGraphProj\bugfix-loop
tests/test_probe.py:114:    def test_field_limits_are_enforced_on_write_and_read(self):
tests/test_probe.py:122:        self.assertEqual(len(dump["adapter"]), probe.FIELD_LIMITS["adapter"])
tests/test_probe.py:125:            probe.FIELD_LIMITS["breakpoint.condition"],
tests/test_probe.py:129:        tampered["adapter"] = "a" * (probe.FIELD_LIMITS["adapter"] + 1)
tests/test_engine_parity.py:89:_TIMING_RE = re.compile(r"(?m)^(Ran \d+ tests? in )\d+(?:\.\d+)?s$")
tests/test_engine_parity.py:196:            key: _TIMING_RE.sub(r"\1<t>s", _SANDBOX_PATH_RE.sub("bugfix-sandbox-<tmp>", value))
tests/test_engine_parity.py:294:        text = "Ran 2 tests in 0.001s\ncompleted in 3s\napp output: Ran 2 tests in 3s"
tests/test_engine_parity.py:296:            _TIMING_RE.sub(r"\1<t>s", text),
tests/test_engine_parity.py:297:            "Ran 2 tests in <t>s\ncompleted in 3s\napp output: Ran 2 tests in 3s",
src/bugfix_loop/probe.py:134:FIELD_LIMITS = {
src/bugfix_loop/probe.py:145:def make_dump(
src/bugfix_loop/probe.py:173:        "adapter": _bounded(adapter, FIELD_LIMITS["adapter"]),
src/bugfix_loop/probe.py:174:        "target": _bounded(target, FIELD_LIMITS["target"]),
src/bugfix_loop/probe.py:176:        "stopped_reason": _bounded(stopped_reason, FIELD_LIMITS["stopped_reason"]),
src/bugfix_loop/probe.py:178:            "file": _bounded_or_none(breakpoint.get("file"), FIELD_LIMITS["breakpoint.file"]),
src/bugfix_loop/probe.py:181:                breakpoint.get("exception"), FIELD_LIMITS["breakpoint.exception"]
src/bugfix_loop/probe.py:184:                breakpoint.get("condition"), FIELD_LIMITS["breakpoint.condition"]
src/bugfix_loop/probe.py:207:def validate_dump(dump: dict) -> dict:
src/bugfix_loop/probe.py:223:    for field, limit in FIELD_LIMITS.items():

codex
涓ゅ鐩爣瀹炵幇宸插彲瀹氫綅锛氬瓧娈甸檺鍒跺湪 `make_dump` 鍐欏叆鍜?`validate_dump` 璇诲彇鏃堕兘璧板悓涓€浠借〃锛涜鏃舵鍒欑幇涓烘暣琛岄敋瀹氥€傛帴涓嬫潵鎴戝湪鏍稿娴嬭瘯鏄惁瑕嗙洊澹版槑鐨勫瓧娈佃竟鐣岋紝骞跺揩閫熷闃呯浉閭绘牎楠岄€昏緫銆?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p=Get-Content -Encoding UTF8 tests/test_probe.py; $p[90..145]; $p=Get-Content -Encoding UTF8 tests/test_engine_parity.py; $p[80..96]; $p[286..301]; $p=Get-Content -Encoding UTF8 src/bugfix_loop/probe.py; $p[128..235]' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 182ms:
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


#: (minigraph exception type, langgraph exception type) pairs documented in
#: the module docstring; any other difference is an undocumented divergence.
_KNOWN_DIVERGENCES = {("RuntimeError", "GraphRecursionError")}

#: Transient sandbox path embedded in verify output / escalate reports.
_SANDBOX_PATH_RE = re.compile(r"bugfix-sandbox-[A-Za-z0-9_.-]+")
#: unittest prints wall-clock timings that differ between two engine runs.
_TIMING_RE = re.compile(r"(?m)^(Ran \d+ tests? in )\d+(?:\.\d+)?s$")


class _LoopState(TypedDict):
    n: int


def _loop_node(state):
    return {"n": state.get("n", 0) + 1}
            **self.normalized(state),
            "attempts_delta": state["attempts"] - base_attempts,
        }

    # -- the single top-level test -------------------------------------

    def test_timing_normalisation_only_touches_unittest_timings(self):
        text = "Ran 2 tests in 0.001s\ncompleted in 3s\napp output: Ran 2 tests in 3s"
        self.assertEqual(
            _TIMING_RE.sub(r"\1<t>s", text),
            "Ran 2 tests in <t>s\ncompleted in 3s\napp output: Ran 2 tests in 3s",
        )

    @unittest.skipUnless(runtime.HAS_LANGGRAPH, "langgraph not installed")
    @requires_patch
    def test_engine_parity(self):
def _bounded_or_none(value, limit: int):
    return None if value is None else str(value)[:limit]


#: Field-level length caps: the dump contract is enforced on write *and* read.
FIELD_LIMITS = {
    "adapter": 100,
    "target": 1000,
    "created_at": 100,
    "stopped_reason": 200,
    "breakpoint.file": 1000,
    "breakpoint.exception": 200,
    "breakpoint.condition": MAX_VALUE_CHARS,
}


def make_dump(
    *,
    adapter: str,
    target: str,
    breakpoint: dict,
    stack: list[dict],
    scopes: list[dict],
    stopped_reason: str = "",
    truncated: bool = False,
) -> dict:
    """Build a versioned dump.

    Shape::

        {
          "schema_version": 1,
          "adapter": "dap-python",
          "target": "...",
          "created_at": "2026-12-18T09:00:00Z",
          "stopped_reason": "exception",
          "breakpoint": {"file", "line", "exception", "condition"},
          "stack": [{"frame_id", "name", "file", "line"}],
          "scopes": [{"name", "variables": [{"name", "type", "value"}]}],
          "truncated": false
        }
    """
    return {
        "schema_version": DUMP_SCHEMA_VERSION,
        "adapter": _bounded(adapter, FIELD_LIMITS["adapter"]),
        "target": _bounded(target, FIELD_LIMITS["target"]),
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "stopped_reason": _bounded(stopped_reason, FIELD_LIMITS["stopped_reason"]),
        "breakpoint": {
            "file": _bounded_or_none(breakpoint.get("file"), FIELD_LIMITS["breakpoint.file"]),
            "line": breakpoint.get("line"),
            "exception": _bounded_or_none(
                breakpoint.get("exception"), FIELD_LIMITS["breakpoint.exception"]
            ),
            "condition": _bounded_or_none(
                breakpoint.get("condition"), FIELD_LIMITS["breakpoint.condition"]
            ),
        },
        "stack": stack,
        "scopes": scopes,
        "truncated": bool(truncated),
    }


#: Required top-level fields and their expected Python types.
_DUMP_FIELDS = {
    "schema_version": int,
    "adapter": str,
    "target": str,
    "created_at": str,
    "stopped_reason": str,
    "breakpoint": dict,
    "stack": list,
    "scopes": list,
    "truncated": bool,
}


def validate_dump(dump: dict) -> dict:
    """Raise ``ValueError`` unless ``dump`` matches the schema; else return it."""
    if not isinstance(dump, dict):
        raise ValueError(f"debug dump must be a JSON object, got {type(dump).__name__}")
    for field, expected in _DUMP_FIELDS.items():
        if field not in dump:
            raise ValueError(f"debug dump is missing field {field!r}")
        value = dump[field]
        # bool is an int subclass: reject it where an int is expected.
        if expected is int and isinstance(value, bool):
            raise ValueError(f"debug dump field {field!r} has the wrong type: bool")
        if not isinstance(value, expected):
            raise ValueError(
                f"debug dump field {field!r} has the wrong type: "
                f"{type(value).__name__} (expected {expected.__name__})"
            )
    for field, limit in FIELD_LIMITS.items():
        if field.startswith("breakpoint."):
            value = (dump.get("breakpoint") or {}).get(field.split(".", 1)[1])
        else:
            value = dump.get(field)
        if value is not None and len(str(value)) > limit:
            raise ValueError(
                f"debug dump field {field!r} exceeds its limit of {limit} characters"
            )
    if dump["schema_version"] != DUMP_SCHEMA_VERSION:
        raise ValueError(
            f"unsupported debug dump schema_version: {dump['schema_version']} "
            f"(this build supports {DUMP_SCHEMA_VERSION})"
        )

codex
VERDICT: go

**MUST_FIX:** none  
**OPTIONAL:** none  
**NOTES:** `probe.py:134-227` enforces the listed field limits on write and read; `test_probe.py:114-131` checks truncation, validation, and rejection of an over-limit value. `test_engine_parity.py:89,294-298` anchors timing cleanup to the unittest result line and checks that embedded app output is preserved. Either item would be reopened if an over-limit field passed validation or the embedded timing text were altered. No new issue found.
hook: Stop
hook: Stop Failed
tokens used
37,916
VERDICT: go

**MUST_FIX:** none  
**OPTIONAL:** none  
**NOTES:** `probe.py:134-227` enforces the listed field limits on write and read; `test_probe.py:114-131` checks truncation, validation, and rejection of an over-limit value. `test_engine_parity.py:89,294-298` anchors timing cleanup to the unittest result line and checks that embedded app output is preserved. Either item would be reopened if an over-limit field passed validation or the embedded timing text were altered. No new issue found.
