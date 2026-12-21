OpenAI Codex v0.179.0
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6.3-astra
provider: openai
approval: never
sandbox: read-only
reasoning effort: none
reasoning summaries: none
session id: 01a296d9-cc6b-7d62-8a21-2c4750a4f447
--------
user
绗簩鍗佷簩杞洖瀹★紙rev22锛夈€傚彧璇诲鎶楀鏌?E:\_Proj\LangGraphProj\bugfix-loop 鐨勬湭鎻愪氦宸ヤ綔鍖烘敼鍔紙iter-12锛?25/#27/#29锛夈€?鏈疆鏀瑰姩鏂囦欢锛?- opencode-plugin/src/config.js锛堟柊澧烇級锛歰pencode.json 鐨?plugins[].options 瑙ｆ瀽锛堥粯璁?pollIntervalMs=10000锛?s~10min clamp锛岄潪娉曞€煎洖閫€锛夈€乺esolveHome锛坥ptions.home > BUGFIX_HOME > 椤圭洰鐩綍 > 鐢ㄦ埛 home锛?- opencode-plugin/src/view.js锛堟柊澧烇級锛氱函瑙嗗浘妯″瀷 taskGroups锛堟瘡浼氳瘽闅旂銆乻howSubagents銆乭ideSettled銆乵axTasks 鎴柇銆乻ortBy锛夈€乸rojectTasks锛?project 浼《鎸?repo 璺緞鍖归厤锛?- opencode-plugin/src/scheduler.js锛堟柊澧烇級锛?0s 杞鍣紙鍗曢銆侀敊璇笉涓柇銆乼imer.unref銆乻tart 骞傜瓑銆乻top 娓呯悊锛?- opencode-plugin/src/attribution.js锛堟柊澧烇級锛氫换鍔″綊灞烇紙state.json 璁板綍鐨?session_id 浼樺厛骞舵槧灏勫埌 root锛涘惁鍒?repo 鍖归厤褰撳墠椤圭洰锛涘惁鍒欎笉鏄剧ず锛?- opencode-plugin/src/collector.js锛堟敼锛夛細taskFromState 澧炲姞 session_id/repo锛涙柊澧?scanThreadsCached锛坢time 鐭矾銆佹崯鍧忛噸璇曘€佸垹闄ゆ竻鐞嗭級
- opencode-plugin/src/index.tsx锛堟柊澧烇紝鏃犳硶鏈湴鍔犺浇锛夛細TUI 鎻掍欢鍏ュ彛锛宻idebar.content 鍙鍒楄〃锛?0s 杞锛孲torage.store 鎸佷箙鍖?- opencode-plugin/test/*.test.js锛氭柊澧?config/view/scheduler/attribution/cached 娴嬭瘯
- src/bugfix_loop/runner.py銆乻tate.py锛堟敼锛夛細run_task 璁板綍 OPENCODE_SESSION_ID锛堟樉寮忓弬鏁颁紭鍏堬紝绌哄€间笉鍐欙級
- tests/test_bugfix_loop.py锛氭柊澧?session_id 璁板綍/鐪佺暐娴嬭瘯
閲嶇偣涓庡彲璇佷吉鍒ゆ嵁锛?1. config锛歝lamp 涓庡洖閫€鏄惁浼氬湪杈圭晫鍊间笂鍑洪敊锛堝 1000.4銆両nfinity銆丯aN銆佸瓧绗︿覆 "5000"锛夛紱resolveHome 瀵圭┖鐧?闈炲瓧绗︿覆鐨勫鐞嗐€?2. view锛氬垎缁勯殧绂绘槸鍚﹀彲琚叾浠栦細璇濇暟鎹薄鏌擄紱hideSettled 淇濈暀 awaiting_approval 鏄惁鍚堢悊锛沵axTasks=0 涓嶅彲鑳斤紙config 宸?clamp 鍒?1锛夛紝view 鍗曠嫭璋冪敤鏃舵槸鍚﹀仴澹紱$project 浼《浼氫笉浼氭硠婕忚繘鏅€氫細璇濄€?3. scheduler锛氬崟椋炴槸鍚︾湡鐨勯槻閲嶅彔锛泃ick 鎶涢敊鍚炴帀鏄惁鎺╃洊闂锛坙astError 鏄惁澶燂級锛泂top 鍚?start 鏄惁鑳介噸鍚€?4. collector锛歮time 鐩稿悓鍒欏鐢ㄥ璞℃槸鍚﹀彲鑳藉睍绀鸿繃鏈熺姸鎬侊紙mtime 鍥炴嫧锛夛紱statSync 澶辫触 continue 鏄惁浼氭案涔呮紡鎺夌嚎绋嬶紱cache 娓呯悊鏄惁閬楁紡銆?5. attribution锛氭湭鐭?recorded session 褰掑埌鑷韩鏄惁鏈夊锛況epo 璺緞姣旇緝锛圵indows 澶у皬鍐欍€佹贩鍚堝垎闅旂銆佸熬鏂滄潬銆佺┖涓诧級銆?6. index.tsx锛氳疆璇㈤噷 pruneStore(maxAge=24h) 涓?seen 鍒犻櫎鐨勪氦浜掞紱setTasks draft 鍏ㄩ噺鏇挎崲鏄惁瀹夊叏锛沜leanup 鏄惁瀹屾暣锛??/|| 浼樺厛绾э紱sessions.list() 涓?root() 鏄惁姣忔鍙敤銆?7. runner.py锛歴ession_id 鏄惁鍙兘琚?task.json 閲岀殑鍚屽悕瀛楁浼€?瑕嗙洊锛況esume 璺緞鏄惁淇濈暀锛泂chema 鍏煎鎬с€?8. 娴嬭瘯鏄惁鍙瘉浼紙灏ゅ叾 cached scan 鐢ㄥ璞¤韩浠借瘉鏄庢湭閲嶈В鏋愶級銆?鍩虹嚎锛歅ython `PYTHONPATH=src python -m unittest discover -s tests -q` 鈫?Ran 249 tests, OK锛? 涓?Windows 閿佹祴璇?skip锛夛紱node --test 鈫?25 pass銆?杈撳嚭锛歏ERDICT: go | adjust | no-go锛岀劧鍚?MUST_FIX / OPTIONAL / NOTES锛堟瘡鏉?file:line + 鍙瘉浼垽鎹級銆?

codex
鎴戜細鍙妫€鏌ュ伐浣滃尯宸紓锛屾部鐫€鎵弿銆佸綊灞炪€佹寔涔呭寲鍜屼晶鏍忔樉绀虹殑璋冪敤閾炬牳瀵硅竟鐣屾潯浠讹紝骞剁敤鍐呭瓨鐢ㄤ緥楠岃瘉鍙枒琛屼负銆?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short; git diff -- src; Set-Location opencode-plugin/src; Get-ChildItem -Name; foreach($f in '"'index.tsx','config.js','view.js','scheduler.js','attribution.js','collector.js'){ "'$i=0;Get-Content $f | ForEach-Object {"$(++$i) $_"}}' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 543ms:
 M docs/.threeforge/tasks/auto-test-debug/design/00-iteration-map.md
 M src/bugfix_loop/nodes.py
 M src/bugfix_loop/runner.py
 M src/bugfix_loop/state.py
 M tests/test_bugfix_loop.py
 M tests/test_opencode_config.py
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV22.md
?? opencode-plugin/
diff --git a/src/bugfix_loop/nodes.py b/src/bugfix_loop/nodes.py
index 54f6c03..d29c40a 100644
--- a/src/bugfix_loop/nodes.py
+++ b/src/bugfix_loop/nodes.py
@@ -133,6 +133,36 @@ def classify(state: BugFixState) -> dict:
     }
 
 
+def _window_around(text: str, line: int, limit: int) -> str:
+    """Slice ``text`` around ``line`` (1-based), keeping at most ``limit`` chars.
+
+    Short files are returned whole; for long ones the window grows line by
+    line around the target so the hit line (and its context) is preserved
+    instead of the file head.
+    """
+    if len(text) <= limit:
+        return text
+    lines = text.splitlines(keepends=True)
+    if not lines:
+        return ""
+    index = min(max(line - 1, 0), len(lines) - 1)
+    begin = end = index
+    size = len(lines[index])
+    while True:
+        grown = False
+        if end + 1 < len(lines) and size + len(lines[end + 1]) <= limit:
+            end += 1
+            size += len(lines[end])
+            grown = True
+        if begin > 0 and size + len(lines[begin - 1]) <= limit:
+            begin -= 1
+            size += len(lines[begin])
+            grown = True
+        if not grown:
+            break
+    return "".join(lines[begin : end + 1])[:limit]
+
+
 def locate(state: BugFixState) -> dict:
     llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
     repo = state.get("repo", ".")
@@ -154,13 +184,16 @@ def locate(state: BugFixState) -> dict:
             path = safe_repo_path(repo, rel)
         except ValueError:
             continue
+        hits_for_file = [h["line"] for h in hits if Path(h["file"]).as_posix() == rel]
         evidence.append(
             {
                 "file": rel,
-                "lines": [
-                    h["line"] for h in hits if Path(h["file"]).as_posix() == rel
-                ][:5],
-                "snippet": read_text(path, SNIPPET_CHARS)[:SNIPPET_CHARS],
+                "lines": hits_for_file[:5],
+                "snippet": _window_around(
+                    read_text(path, 256_000),
+                    hits_for_file[0] if hits_for_file else 1,
+                    SNIPPET_CHARS,
+                ),
             }
         )
     blocks: list[str] = []
diff --git a/src/bugfix_loop/runner.py b/src/bugfix_loop/runner.py
index 55f4a3c..cf5c2c7 100644
--- a/src/bugfix_loop/runner.py
+++ b/src/bugfix_loop/runner.py
@@ -604,6 +604,11 @@ def _save_failure_snapshot(
 # view, result projection, thread lock, atomic state writes) are the
 # framework's.
 
+def _opencode_session_id() -> str:
+    """Session id injected by OpenCode's shell tool (empty outside OpenCode)."""
+    return (os.environ.get("OPENCODE_SESSION_ID") or "").strip()
+
+
 def run_task(
     task_path: str | Path,
     home: str | Path = ".",
@@ -611,8 +616,13 @@ def run_task(
     auto_approve: bool = False,
     max_attempts: int | None = None,
     llm=None,
+    session_id: str | None = None,
 ) -> dict:
-    """Run one task to a terminal state (or the human gate) and persist it."""
+    """Run one task to a terminal state (or the human gate) and persist it.
+
+    ``session_id`` records the OpenCode session that launched the run so the
+    TUI plugin can attribute the thread (default: ``OPENCODE_SESSION_ID``).
+    """
     task = load_task(task_path)
     task = _apply_project_config(task, load_project_config(task.get("repo") or "."))
     _check_task_types(task)
@@ -642,6 +652,9 @@ def run_task(
             "artifacts": [],
             "log": [],
         }
+        recorded_session = _opencode_session_id() if session_id is None else session_id.strip()
+        if recorded_session:
+            state["session_id"] = recorded_session
         # Checkpoint the thread before the graph runs so a crash mid-invoke
         # still leaves something on disk (overwritten by the failure snapshot).
         save_state(home, thread_id, state)
diff --git a/src/bugfix_loop/state.py b/src/bugfix_loop/state.py
index 96d5772..7b066f6 100644
--- a/src/bugfix_loop/state.py
+++ b/src/bugfix_loop/state.py
@@ -33,6 +33,7 @@ class BugFixState(TypedDict, total=False):
     phase: str                     # 褰撳墠鑺傜偣鍚嶏紙妗嗘灦寮曟搸璁拌处锛?     attempts: int
     thread_id: str                 # persisted thread identifier (resume / inspect)
+    session_id: str                # OpenCode session that launched this run (plugin attribution)
     artifacts_dir: str             # thread artifact directory (repro / patch / report)
 
     # --- analysis ---
attribution.js
collector.js
config.js
index.tsx
scheduler.js
store.js
view.js
 /**
  * bugfix-loop status sidebar for OpenCode's TUI (issue #25).
  *
  * Data flow: state.json -> collector (mtime-cached, polled every
  * `pollIntervalMs`, 10s by default) -> session-keyed store -> sidebar slot.
  *
  * Attribution (see attribution.js): a thread records the OpenCode session that
  * launched it; threads without one land in a project bucket and are merged into
  * the current session's sidebar when their repo matches the project directory.
  */
 import { Plugin } from "@opencode/plugin/tui";
 import { For, Show, createMemo } from "solid-js";
 
 import { attributeTask } from "./attribution.js";
 import { scanThreadsCached } from "./collector.js";
 import { normalizeOptions, resolveHome } from "./config.js";
 import { createPoller } from "./scheduler.js";
 import {
   PROJECT_SESSION,
   createStore,
   pruneStore,
   removeTask,
   upsertTask,
 } from "./store.js";
 import { projectTasks, taskGroups } from "./view.js";
 
 /** Threads older than this are dropped from the sidebar. */
 const TASK_MAX_AGE_MS = 24 * 60 * 60 * 1000;
 
 const STATUS_COLOR: Record<string, string> = {
   awaiting_approval: "yellow",
   running: "blue",
   verifying: "cyan",
   done: "green",
   completed: "green",
   failed: "red",
   aborted: "red",
 };
 
 function shortThread(threadID: string): string {
   const value = String(threadID ?? "");
   return value.length > 18 ? `${value.slice(0, 18)}鈥 : value;
 }
 
 function Sidebar(props: {
   sessionID: string;
   store: ReturnType<typeof createStore>;
   options: ReturnType<typeof normalizeOptions>;
   projectDir: string;
 }) {
   const model = createMemo(() => {
     const base = taskGroups(props.store, props.sessionID, props.options);
     const extra = projectTasks(props.store, props.projectDir);
     if (!extra.length) {
       return base;
     }
     const max = props.options.maxTasks;
     const groups = base.groups.map((group) =>
       group.isSelf
         ? {
             ...group,
             tasks: [...extra, ...group.tasks].slice(0, max),
             hidden: Math.max(0, group.count + extra.length - max),
             count: group.count + extra.length,
           }
         : group,
     );
     if (!groups.some((group) => group.isSelf)) {
       groups.unshift({
         id: props.sessionID,
         label: "this session",
         isSelf: true,
         tasks: extra.slice(0, max),
         hidden: Math.max(0, extra.length - max),
         count: extra.length,
       });
     }
     return { groups, total: base.total + extra.length };
   });
 
   return (
     <Show when={model().total > 0}>
       <box flexDirection="column" paddingY={1}>
         <text fg="gray">bugfix ({model().total})</text>
         <For each={model().groups}>
           {(group) => (
             <box flexDirection="column">
               <text fg="gray">
                 {group.label} ({group.count})
               </text>
               <For each={group.tasks}>
                 {(task) => (
                   <text fg={STATUS_COLOR[task.status] ?? "gray"}>
                     {"  "}
                     {shortThread(task.thread_id)} {task.status}
                   </text>
                 )}
               </For>
               <Show when={group.hidden > 0}>
                 <text fg="gray">  鈥?{group.hidden} more</text>
               </Show>
             </box>
           )}
         </For>
       </box>
     </Show>
   );
 }
 
 export default Plugin.define({
   id: "bugfix-loop",
   setup(context) {
     const options = normalizeOptions(context.options);
     const projectDir = context.location?.directory ?? "";
     const home = resolveHome(options, { projectDir });
     const [tasks, setTasks] = context.storage.store("bugfix-loop.tasks", {
       initial: createStore(),
     });
     const cache = new Map();
 
     const poller = createPoller({
       intervalMs: options.pollIntervalMs,
       tick: async () => {
         const scanned = scanThreadsCached(home, cache);
         const sessions = context.data.session.list();
         const rootOf = (id: string) => context.data.session.root(id);
         await setTasks((draft) => {
           let next = pruneStore({ ...draft }, { maxAgeMs: TASK_MAX_AGE_MS });
           const seen = new Set(scanned.map((task) => task.thread_id));
           for (const task of scanned) {
             const where = attributeTask(task, {
               currentSessionID: "",
               projectDir,
               sessions,
               rootOf,
             });
             next = upsertTask(
               next,
               where?.sessionID ?? PROJECT_SESSION,
               where?.subagentID ?? (task.repo || "unknown"),
               task,
             );
           }
           for (const [sessionID, bucket] of Object.entries(next)) {
             for (const [subagentID, items] of Object.entries(bucket)) {
               for (const item of items) {
                 if (!seen.has(item.thread_id)) {
                   next = removeTask(next, sessionID, subagentID, item.thread_id);
                 }
               }
             }
           }
           for (const key of Object.keys(draft)) {
             delete draft[key];
           }
           Object.assign(draft, next);
         });
       },
     });
     poller.start();
 
     const releaseSidebar = context.ui.slot({
       append: "sidebar.content",
       render: (input) => (
         <Sidebar
           sessionID={input.sessionID}
           store={tasks}
           options={options}
           projectDir={projectDir}
         />
       ),
     });
 
     return () => {
       poller.stop();
       releaseSidebar?.();
     };
   },
 });
 /**
  * Plugin options for the bugfix-loop status sidebar (issue #25).
  *
  * Options arrive from opencode.json:
  *
  *   "plugins": [{ "package": "./opencode-plugin", "options": { ... } }]
  *
  * and are exposed verbatim as `Context.options`. Unknown keys are ignored and
  * invalid values fall back to defaults: a plugin must never break the TUI.
  */
 
 import { homedir } from "node:os";
 
 /** Everything the plugin reads, with the documented defaults. */
 export const DEFAULTS = Object.freeze({
   pollIntervalMs: 10_000,
   home: "",
   maxTasks: 5,
   showSubagents: true,
   hideSettled: false,
   defaultCollapsed: false,
   sortBy: "updated",
 });
 
 export const MIN_POLL_INTERVAL_MS = 1_000;
 export const MAX_POLL_INTERVAL_MS = 600_000;
 export const MAX_TASKS_LIMIT = 50;
 export const SORT_KEYS = Object.freeze(["updated", "created", "status"]);
 
 /** Round to an integer and clamp; non-finite input keeps the default. */
 function clampInt(value, min, max, fallback) {
   const number = Number(value);
   if (!Number.isFinite(number)) {
     return fallback;
   }
   return Math.min(max, Math.max(min, Math.round(number)));
 }
 
 /**
  * Validate raw options into the full option set.
  * @param {Record<string, unknown>} [raw]
  */
 export function normalizeOptions(raw) {
   const source = raw && typeof raw === "object" ? raw : {};
   return {
     pollIntervalMs: clampInt(
       source.pollIntervalMs,
       MIN_POLL_INTERVAL_MS,
       MAX_POLL_INTERVAL_MS,
       DEFAULTS.pollIntervalMs,
     ),
     home: typeof source.home === "string" ? source.home.trim() : DEFAULTS.home,
     maxTasks: clampInt(source.maxTasks, 1, MAX_TASKS_LIMIT, DEFAULTS.maxTasks),
     showSubagents:
       typeof source.showSubagents === "boolean"
         ? source.showSubagents
         : DEFAULTS.showSubagents,
     hideSettled:
       typeof source.hideSettled === "boolean"
         ? source.hideSettled
         : DEFAULTS.hideSettled,
     defaultCollapsed:
       typeof source.defaultCollapsed === "boolean"
         ? source.defaultCollapsed
         : DEFAULTS.defaultCollapsed,
     sortBy: SORT_KEYS.includes(source.sortBy) ? source.sortBy : DEFAULTS.sortBy,
   };
 }
 
 /**
  * The bugfix home root (the directory that contains `.bugfix-loop`).
  *
  * Order: explicit option, `BUGFIX_HOME`, the OpenCode project directory, the
  * user's home. The first non-empty value wins.
  *
  * @param {{ home?: string }} options normalized options
  * @param {{ env?: Record<string, string | undefined>, projectDir?: string,
  *           userHome?: string }} [context]
  */
 export function resolveHome(options, context = {}) {
   const { env = process.env, projectDir, userHome } = context;
   for (const candidate of [
     options?.home,
     env.BUGFIX_HOME,
     projectDir,
     userHome ?? env.USERPROFILE ?? env.HOME,
   ]) {
     const value = typeof candidate === "string" ? candidate.trim() : "";
     if (value) {
       return value;
     }
   }
   return homedir();
 }
 /**
  * Pure view model for the sidebar (issue #25): store + options -> groups.
  *
  * Rendering stays in the TUI layer; everything here is testable without a TUI.
  */
 
 import { samePath } from "./attribution.js";
 import { PROJECT_SESSION } from "./store.js";
 
 /** Statuses that need no further attention. */
 export const SETTLED = Object.freeze([
   "done",
   "completed",
   "failed",
   "aborted",
   "cancelled",
 ]);
 
 const SETTLED_SET = new Set(SETTLED);
 
 /** Sort weight for a status (lower is more urgent). */
 export function statusRank(status) {
   const value = String(status ?? "");
   if (value === "awaiting_approval") {
     return 0; // a human gate is the only thing that cannot progress alone
   }
   if (value === "running" || value === "verifying") {
     return 1;
   }
   return SETTLED_SET.has(value) ? 3 : 2;
 }
 
 function sortTasks(tasks, sortBy) {
   const copy = [...tasks];
   if (sortBy === "status") {
     copy.sort(
       (a, b) =>
         statusRank(a.status) - statusRank(b.status) ||
         String(b.updated_at).localeCompare(String(a.updated_at)),
     );
   } else if (sortBy === "created") {
     copy.sort((a, b) => String(a.thread_id).localeCompare(String(b.thread_id)));
   } else {
     copy.sort((a, b) => String(b.updated_at).localeCompare(String(a.updated_at)));
   }
   return copy;
 }
 
 function groupLabel(id, isSelf) {
   return isSelf ? "this session" : `sub ${String(id).slice(0, 8)}`;
 }
 
 /**
  * Group one session's tasks for display.
  *
  * @param {Record<string, Record<string, object[]>>} store
  * @param {string} sessionID
  * @param {ReturnType<import("./config.js").normalizeOptions>} options
  * @returns {{ groups: Array<{ id: string, label: string, isSelf: boolean,
  *   tasks: object[], hidden: number, count: number }>, total: number }}
  */
 export function taskGroups(store, sessionID, options) {
   const source = store?.[sessionID] ?? {};
   const groups = [];
   let total = 0;
   for (const [id, bucket] of Object.entries(source)) {
     const isSelf = id === sessionID;
     if (!isSelf && !options.showSubagents) {
       continue;
     }
     let tasks = Array.isArray(bucket) ? bucket : [];
     if (options.hideSettled) {
       tasks = tasks.filter((task) => !SETTLED_SET.has(task.status));
     }
     if (!tasks.length) {
       continue;
     }
     total += tasks.length;
     const sorted = sortTasks(tasks, options.sortBy);
     groups.push({
       id,
       label: groupLabel(id, isSelf),
       isSelf,
       tasks: sorted.slice(0, options.maxTasks),
       hidden: Math.max(0, sorted.length - options.maxTasks),
       count: sorted.length,
     });
   }
   groups.sort(
     (a, b) => Number(b.isSelf) - Number(a.isSelf) || a.id.localeCompare(b.id),
   );
   return { groups, total };
 }
 
 /**
  * Tasks of the project pseudo-session whose repo is this project.
  *
  * @param {Record<string, Record<string, object[]>>} store
  * @param {string} projectDir
  */
 export function projectTasks(store, projectDir) {
   const bucket = store?.[PROJECT_SESSION] ?? {};
   const tasks = [];
   for (const [repo, items] of Object.entries(bucket)) {
     if (samePath(repo, projectDir) && Array.isArray(items)) {
       tasks.push(...items);
     }
   }
   return tasks;
 }
 /**
  * Fixed-interval poller with a single-flight guard (issue #25, T5).
  *
  * The file scan is async-ish work on a timer; overlapping ticks would parse
  * the same directory twice, and an unhandled rejection would kill the timer.
  * Both are handled here. The timer is unref'd so the TUI can exit even while
  * the poller is active.
  */
 
 /**
  * @param {{ intervalMs: number, tick: () => unknown,
  *           setIntervalFn?: typeof setInterval,
  *           clearIntervalFn?: typeof clearInterval }} input
  */
 export function createPoller(input) {
   const {
     intervalMs,
     tick,
     setIntervalFn = setInterval,
     clearIntervalFn = clearInterval,
   } = input;
   let timer = null;
   let running = false;
   let lastError = null;
 
   async function run() {
     if (running) {
       return;
     }
     running = true;
     try {
       await tick();
       lastError = null;
     } catch (error) {
       lastError = error; // keep polling: one bad scan must not stop updates
     } finally {
       running = false;
     }
   }
 
   return {
     /** Run once immediately, then every interval. Idempotent. */
     start() {
       if (timer !== null) {
         return;
       }
       void run();
       timer = setIntervalFn(() => void run(), intervalMs);
       timer?.unref?.();
     },
     stop() {
       if (timer !== null) {
         clearIntervalFn(timer);
         timer = null;
       }
     },
     get active() {
       return timer !== null;
     },
     get lastError() {
       return lastError;
     },
     trigger: run,
   };
 }
 /**
  * Which session/subagent bucket a bugfix-loop task belongs to (issue #25, T6).
  *
  * Priority:
  * 1. the session recorded in state.json at run time (`session_id`);
  * 2. otherwise the task's repo matching the current project directory;
  * 3. otherwise the task is not shown (it belongs to another project).
  *
  * Pure: `sessions` is the caller's normalized list, `rootOf` its tree walk.
  */
 
 /** Normalize a filesystem path for comparison (separators, case, trailing). */
 export function samePath(a, b) {
   const norm = (value) =>
     String(value ?? "")
       .replace(/\\/g, "/")
       .replace(/\/+$/, "")
       .toLowerCase();
   const left = norm(a);
   return Boolean(left) && left === norm(b);
 }
 
 /**
  * @param {{ session_id?: string, repo?: string }} task
  * @param {{ currentSessionID: string, projectDir?: string,
  *           sessions?: Array<{ id: string }>,
  *           rootOf?: (sessionID: string) => string }} context
  * @returns {{ sessionID: string, subagentID: string, via: "recorded" | "repo" } | null}
  */
 export function attributeTask(task, context) {
   const { currentSessionID, projectDir, sessions = [], rootOf } = context;
   const recorded = String(task?.session_id ?? "").trim();
   if (recorded) {
     const known = sessions.some((session) => session.id === recorded);
     const root = known && rootOf ? rootOf(recorded) : recorded;
     return { sessionID: root || recorded, subagentID: recorded, via: "recorded" };
   }
   const repo = String(task?.repo ?? "").trim();
   if (repo && samePath(repo, projectDir) && currentSessionID) {
     return {
       sessionID: currentSessionID,
       subagentID: currentSessionID,
       via: "repo",
     };
   }
   return null;
 }
 /**
  * Read bugfix-loop thread state from disk (issue #25).
  *
  * bugfix-loop persists each thread atomically under
  * <home>/.bugfix-loop/threads/<thread_id>/state.json (os.replace), so a
  * reader never sees a half-written file.
  */
 
 import { readFileSync, readdirSync, statSync } from "node:fs";
 import { join } from "node:path";
 
 /** Map one persisted state.json onto the plugin's BugfixTask shape. */
 export function taskFromState(threadDir, state) {
   const log = Array.isArray(state.log) ? state.log : [];
   let updatedAt = new Date(0).toISOString();
   try {
     updatedAt = new Date(statSync(join(threadDir, "state.json")).mtimeMs).toISOString();
   } catch {
     // keep the epoch fallback
   }
   return {
     thread_id: String(state.thread_id ?? threadDir),
     task_id: String(state.task_id ?? ""),
     status: String(state.status ?? "running"),
     phase: String(state.phase ?? ""),
     attempts: Number(state.attempts ?? 0),
     verify_ok: Boolean(state.verify_ok),
     category: String(state.category ?? ""),
     last_log: log.length ? String(log[log.length - 1]) : "",
     thread_dir: String(threadDir),
     updated_at: updatedAt,
     session_id: String(state.session_id ?? ""),
     repo: String(state.repo ?? ""),
   };
 }
 
 /** One thread's task, or null when state.json is missing/corrupt. */
 export function readThread(threadDir) {
   try {
     const state = JSON.parse(readFileSync(join(threadDir, "state.json"), "utf8"));
     return taskFromState(threadDir, state);
   } catch {
     return null;
   }
 }
 
 /** Every readable thread under <home>/.bugfix-loop/threads. */
 export function scanThreads(homeDir) {
   const root = join(homeDir, ".bugfix-loop", "threads");
   let entries;
   try {
     entries = readdirSync(root, { withFileTypes: true });
   } catch {
     return [];
   }
   return entries
     .filter((entry) => entry.isDirectory())
     .map((entry) => readThread(join(root, entry.name)))
     .filter((task) => task !== null);
 }
 
 /**
  * Like scanThreads, but re-parses a thread only when its state.json mtime
  * changed (issue #25, T5). `cache` is a Map<threadDir, {mtime, task}> owned by
  * the caller and kept across polls; entries of deleted threads are dropped.
  */
 export function scanThreadsCached(homeDir, cache = new Map()) {
   const root = join(homeDir, ".bugfix-loop", "threads");
   let entries;
   try {
     entries = readdirSync(root, { withFileTypes: true });
   } catch {
     cache.clear();
     return [];
   }
   const tasks = [];
   const seen = new Set();
   for (const entry of entries) {
     if (!entry.isDirectory()) {
       continue;
     }
     const threadDir = join(root, entry.name);
     let mtime;
     try {
       mtime = statSync(join(threadDir, "state.json")).mtimeMs;
     } catch {
       continue; // no state.json yet (or unreadable): nothing to show
     }
     seen.add(threadDir);
     const cached = cache.get(threadDir);
     if (cached && cached.mtime === mtime) {
       tasks.push(cached.task);
       continue;
     }
     const task = readThread(threadDir);
     if (task) {
       cache.set(threadDir, { mtime, task });
       tasks.push(task);
     } else {
       cache.delete(threadDir); // corrupt state: retry on the next poll
     }
   }
   for (const key of cache.keys()) {
     if (!seen.has(key)) {
       cache.delete(key);
     }
   }
   return tasks;
 }

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-Content opencode-plugin/src/store.js,opencode-plugin/package.json; Get-Content opencode-plugin/test/cached.test.js; rg -n 'session_id|thread_id =|\\*\\*task|load_state' src/bugfix_loop/runner.py tests/test_bugfix_loop.py; Get-Content opencode-plugin/test/config.test.js; Get-ChildItem opencode-plugin" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 1254ms:
/**
 * Session/subagent keyed store for bugfix-loop task status (issue #25).
 *
 * Shape: Record<sessionID, Record<subagentID, BugfixTask[]>>
 *
 * The issue specifies "subagent id -> bugfix-loop task"; an array keeps every
 * thread of one subagent (a subagent may run several bugfix-loop tasks) while
 * the root session is just another subagent id (its own session id).
 *
 * Every mutator is pure: it returns a new store and never mutates its input,
 * so it can back a Solid store or a plain in-memory map alike.
 */

/** @returns {Record<string, Record<string, object[]>>} */
export function createStore() {
  return {};
}

/** Pseudo session bucket for threads that did not record a session. */
export const PROJECT_SESSION = "$project";

/**
 * Insert or update one task, keyed by thread_id inside its subagent bucket.
 * @returns a new store
 */
export function upsertTask(store, sessionID, subagentID, task) {
  const session = store[sessionID] ?? {};
  const tasks = session[subagentID] ?? [];
  const index = tasks.findIndex((item) => item.thread_id === task.thread_id);
  const next = index >= 0
    ? tasks.map((item, i) => (i === index ? { ...item, ...task } : item))
    : [...tasks, task];
  next.sort((a, b) => String(b.updated_at).localeCompare(String(a.updated_at)));
  return { ...store, [sessionID]: { ...session, [subagentID]: next } };
}

/** The subagent -> tasks map of one session (empty when unknown). */
export function sessionTasks(store, sessionID) {
  return store[sessionID] ?? {};
}

/** Every task of one session, flattened (what the session's sidebar shows). */
export function allTasks(store, sessionID) {
  return Object.values(sessionTasks(store, sessionID)).flat();
}

/** Remove one task; empty buckets and sessions are dropped. */
export function removeTask(store, sessionID, subagentID, threadID) {
  const session = store[sessionID];
  if (!session?.[subagentID]) {
    return store;
  }
  const tasks = session[subagentID].filter((task) => task.thread_id !== threadID);
  const nextSession = { ...session };
  if (tasks.length) {
    nextSession[subagentID] = tasks;
  } else {
    delete nextSession[subagentID];
  }
  const next = { ...store };
  if (Object.keys(nextSession).length) {
    next[sessionID] = nextSession;
  } else {
    delete next[sessionID];
  }
  return next;
}

/** Drop tasks whose updated_at is older than maxAgeMs. */
export function pruneStore(store, { maxAgeMs, now = Date.now() }) {
  const cutoff = now - maxAgeMs;
  const next = {};
  for (const [sessionID, session] of Object.entries(store)) {
    const keptSession = {};
    for (const [subagentID, tasks] of Object.entries(session)) {
      const kept = tasks.filter((task) => {
        const stamp = Date.parse(task.updated_at);
        return Number.isFinite(stamp) && stamp >= cutoff;
      });
      if (kept.length) {
        keptSession[subagentID] = kept;
      }
    }
    if (Object.keys(keptSession).length) {
      next[sessionID] = keptSession;
    }
  }
  return next;
}
{
  "name": "bugfix-status-plugin",
  "version": "0.1.0",
  "private": true,
  "type": "module",
  "description": "OpenCode plugin: per-session bugfix-loop status (see GitHub issue #25)",
  "main": "./src/index.tsx",
  "exports": {
    ".": "./src/index.tsx"
  },
  "scripts": {
    "test": "node --test"
  },
  "peerDependencies": {
    "@opencode/plugin": ">=2.0.0 <3",
    "@opentui/solid": ">=0.5.0 <0.10",
    "solid-js": ">=1.9.12 <2"
  }
}
Get-Content: 
Line |
   2 |  鈥?package.json; Get-Content opencode-plugin/test/cached.test.js; rg -n  鈥?
     |                  ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
     | 鎵句笉鍒拌矾寰勨€淓:\_Proj\LangGraphProj\bugfix-loop\opencode-plugin\test\cached.test.js鈥濓紝鍥犱负璇ヨ矾寰勪笉瀛樺湪銆?
src/bugfix_loop/runner.py:351:    thread_id = validate_thread_id(thread_id)
src/bugfix_loop/runner.py:531:def load_state(home: str | Path, thread_id: str) -> dict:
src/bugfix_loop/runner.py:535:    return migrate_state(_store.load_state(thread_dir(home, thread_id)), thread_id)
src/bugfix_loop/runner.py:607:def _opencode_session_id() -> str:
src/bugfix_loop/runner.py:619:    session_id: str | None = None,
src/bugfix_loop/runner.py:623:    ``session_id`` records the OpenCode session that launched the run so the
src/bugfix_loop/runner.py:633:    thread_id = validate_thread_id(thread_id or new_thread_id(task))
src/bugfix_loop/runner.py:647:            **task,
src/bugfix_loop/runner.py:655:        recorded_session = _opencode_session_id() if session_id is None else session_id.strip()
src/bugfix_loop/runner.py:657:            state["session_id"] = recorded_session
src/bugfix_loop/runner.py:685:    thread_id = validate_thread_id(thread_id)
src/bugfix_loop/runner.py:691:        state = load_state(home, thread_id)
src/bugfix_loop/runner.py:728:    thread_id = validate_thread_id(thread_id)
src/bugfix_loop/runner.py:729:    state = load_state(home, thread_id)
src/bugfix_loop/runner.py:1005:    thread_id = validate_thread_id(thread_id)
src/bugfix_loop/runner.py:1007:        state = load_state(home, thread_id)
tests/test_bugfix_loop.py:54:    load_state,
tests/test_bugfix_loop.py:351:        return load_state(self.home, thread_id)
tests/test_bugfix_loop.py:363:    def test_run_records_the_opencode_session_id(self):
tests/test_bugfix_loop.py:367:            self.thread_state(recorded["thread_id"])["session_id"], "ses_demo123"
tests/test_bugfix_loop.py:370:            self.write_task(), home=self.home, llm=self.llm, session_id="ses_explicit"
tests/test_bugfix_loop.py:373:            self.thread_state(explicit["thread_id"])["session_id"], "ses_explicit"
tests/test_bugfix_loop.py:381:        self.assertNotIn("session_id", self.thread_state(result["thread_id"]))
tests/test_bugfix_loop.py:392:        state = load_state(self.home, "legacy")
tests/test_bugfix_loop.py:399:            load_state(self.home, "future")
tests/test_bugfix_loop.py:408:                    load_state(self.home, "bad")
tests/test_bugfix_loop.py:424:            state = load_state(self.home, "mig")
tests/test_bugfix_loop.py:433:                load_state(self.home, "gap")
tests/test_bugfix_loop.py:467:        self.assertEqual(runner_mod.load_state(self.home, "big")["blob"], payload)
tests/test_bugfix_loop.py:470:        thread_id = "lock-roundtrip"
tests/test_bugfix_loop.py:950:        thread_id = runner_mod.new_thread_id({"task_id": "x" * 200})
tests/test_bugfix_loop.py:1009:        thread_id = "only-lock"
tests/test_bugfix_loop.py:1022:        thread_id = first["thread_id"]
tests/test_bugfix_loop.py:1034:        thread_id = "held"
tests/test_bugfix_loop.py:1064:        thread_id = first["thread_id"]
tests/test_bugfix_loop.py:1084:        thread_id = "crashy"
tests/test_bugfix_loop.py:1109:        thread_id = first["thread_id"]
tests/test_bugfix_loop.py:1173:        thread_id = "cleanup-race"
tests/test_bugfix_loop.py:1210:        thread_id = "mkdir-exists-race"
tests/test_bugfix_loop.py:1265:        thread_id = "finite-lock"
tests/test_bugfix_loop.py:1283:        thread_id = first["thread_id"]
tests/test_bugfix_loop.py:1297:        thread_id = first["thread_id"]
import assert from "node:assert/strict";
import test from "node:test";

import {
  DEFAULTS,
  MAX_POLL_INTERVAL_MS,
  MIN_POLL_INTERVAL_MS,
  normalizeOptions,
  resolveHome,
} from "../src/config.js";

test("defaults when nothing is configured", () => {
  assert.deepEqual(normalizeOptions(), { ...DEFAULTS });
  assert.deepEqual(normalizeOptions(null), { ...DEFAULTS });
  assert.equal(DEFAULTS.pollIntervalMs, 10_000); // 10s poll by default
});

test("invalid values fall back and numbers are clamped", () => {
  const cases = [
    [{ pollIntervalMs: 500 }, { pollIntervalMs: MIN_POLL_INTERVAL_MS }],
    [{ pollIntervalMs: 10_000.6 }, { pollIntervalMs: 10_001 }],
    [{ pollIntervalMs: 1e9 }, { pollIntervalMs: MAX_POLL_INTERVAL_MS }],
    [{ pollIntervalMs: "abc" }, { pollIntervalMs: DEFAULTS.pollIntervalMs }],
    [{ maxTasks: 0 }, { maxTasks: 1 }],
    [{ maxTasks: 999 }, { maxTasks: 50 }],
    [{ maxTasks: "x" }, { maxTasks: DEFAULTS.maxTasks }],
    [{ showSubagents: "yes" }, { showSubagents: DEFAULTS.showSubagents }],
    [{ hideSettled: 1 }, { hideSettled: DEFAULTS.hideSettled }],
    [{ defaultCollapsed: {} }, { defaultCollapsed: DEFAULTS.defaultCollapsed }],
    [{ sortBy: "bogus" }, { sortBy: DEFAULTS.sortBy }],
    [{ home: 42 }, { home: "" }],
  ];
  for (const [raw, expected] of cases) {
    const options = normalizeOptions(raw);
    for (const [key, value] of Object.entries(expected)) {
      assert.equal(options[key], value, `${JSON.stringify(raw)} -> ${key}`);
    }
  }
});

test("valid values are kept and home is trimmed", () => {
  const options = normalizeOptions({
    pollIntervalMs: 3_000,
    home: "  E:/state  ",
    maxTasks: 2,
    showSubagents: false,
    hideSettled: true,
    defaultCollapsed: true,
    sortBy: "status",
  });
  assert.deepEqual(options, {
    pollIntervalMs: 3_000,
    home: "E:/state",
    maxTasks: 2,
    showSubagents: false,
    hideSettled: true,
    defaultCollapsed: true,
    sortBy: "status",
  });
});

test("home resolution prefers option, then BUGFIX_HOME, project, user", () => {
  const options = normalizeOptions({});
  const env = { BUGFIX_HOME: "E:/env-home" };
  const context = { env, projectDir: "E:/project", userHome: "E:/user" };
  assert.equal(resolveHome({ home: "E:/opt" }, context), "E:/opt");
  assert.equal(resolveHome(options, context), "E:/env-home");
  assert.equal(
    resolveHome(options, { env: {}, projectDir: "E:/project", userHome: "E:/user" }),
    "E:/project",
  );
  assert.equal(resolveHome(options, { env: {}, userHome: "E:/user" }), "E:/user");
  // blank values are skipped, not returned
  assert.equal(
    resolveHome(options, { env: { BUGFIX_HOME: "  " }, projectDir: "E:/project" }),
    "E:/project",
  );
});

    鐩綍:E:\_Proj\LangGraphProj\bugfix-loop\opencode-plugin

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d----          2026/12/21    12:05                docs
d----          2026/12/21    12:23                src
d----          2026/12/21    12:21                test
-a---          2026/12/21    12:23            447 package.json
-a---          2026/12/21    12:23            273 tsconfig.json


exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n 'load_task|new_thread_id|allowlist|TASK_KEYS|return .*task|repo.*resolve' src/bugfix_loop/runner.py; rg -n 'root\\(|store\\(|session.list|OPENCODE_SESSION_ID|Plugin.define' opencode-plugin/docs; rg -n 'cached|strictEqual|mtime' opencode-plugin/test; rg -n 'base =|extra|pruneStore|seen|assign|poller|session\\.' opencode-plugin/src/index.tsx; Get-Content opencode-plugin/tsconfig.json" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 459ms:
462:def load_task(path: str | Path) -> dict:
485:    return cleaned[:THREAD_ID_MAX_LEN] or "task"
488:def new_thread_id(task: dict) -> str:
626:    task = load_task(task_path)
633:    thread_id = validate_thread_id(thread_id or new_thread_id(task))
1011:        repo = Path(repo_raw).expanduser().resolve()
opencode-plugin/docs\design.md:15:| 鎸佷箙 KV | `Storage.store(key, {initial})`锛氭寔涔呫€佽法鐑噸杞?閲嶅惎銆佸疄渚嬮棿鍚屾 | 瀛樻斁 `{sessionID: {subagentID: tasks}}` |
opencode-plugin/docs\design.md:17:| 浜嬩欢/鏁版嵁 | `Data.on(type, handler)`銆乣Data.session.list/get/root/family/status`銆乣Data.location.default()` | 浼氳瘽鏃忚氨涓庨」鐩洰褰?|
opencode-plugin/docs\design.md:25:2. **褰掑睘**锛歚bugfix-loop run` 璇诲彇 `OPENCODE_SESSION_ID` 鍐欏叆绾跨▼ state锛堢簿纭級锛涙棤鐧昏鏃剁敤
opencode-plugin/docs\design.md:27:   `Data.session.family()` / `root()`锛屼笉鐚滅洰褰曘€?opencode-plugin/docs\design.md:76:- subagent 鐨勫垎缁?key = 鍏?session id锛涚埗浼氳瘽鐢?`Data.session.family()`/`root()` 鑱氬悎鏄剧ず
opencode-plugin/docs\design.md:86:- [ ] T6 浼氳瘽褰掑睘锛歚OPENCODE_SESSION_ID` 鐧昏浼樺厛锛宺epo 璺緞鍏滃簳锛宍family/root` 鑱氬悎
opencode-plugin/test\plugin.test.js:104:test("cached scan re-parses only when state.json mtime changes", (t) => {
opencode-plugin/test\plugin.test.js:117:  // Same mtime -> the cached task object is returned as-is. readThread builds
opencode-plugin/test\plugin.test.js:121:  // A newer mtime invalidates the entry.
21:  pruneStore,
52:    const base = taskGroups(props.store, props.sessionID, props.options);
53:    const extra = projectTasks(props.store, props.projectDir);
54:    if (!extra.length) {
62:            tasks: [...extra, ...group.tasks].slice(0, max),
63:            hidden: Math.max(0, group.count + extra.length - max),
64:            count: group.count + extra.length,
73:        tasks: extra.slice(0, max),
74:        hidden: Math.max(0, extra.length - max),
75:        count: extra.length,
78:    return { groups, total: base.total + extra.length };
121:    const poller = createPoller({
125:        const sessions = context.data.session.list();
126:        const rootOf = (id: string) => context.data.session.root(id);
128:          let next = pruneStore({ ...draft }, { maxAgeMs: TASK_MAX_AGE_MS });
129:          const seen = new Set(scanned.map((task) => task.thread_id));
147:                if (!seen.has(item.thread_id)) {
156:          Object.assign(draft, next);
160:    poller.start();
175:      poller.stop();
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "Bundler",
    "jsx": "preserve",
    "jsxImportSource": "@opentui/solid",
    "strict": true,
    "noEmit": true,
    "skipLibCheck": true
  },
  "include": ["src", "test"]
}

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-Content src/bugfix_loop/runner.py | Select-Object -Skip 460 -First 40; Get-Content opencode-plugin/docs/design.md -First 23; Get-Content opencode-plugin/test/plugin.test.js | Select-Object -Skip 103 -First 54; Get-Command tsc; Set-Location opencode-plugin; node --input-type=module -e 'import {normalizeOptions as n} from \"./src/config.js\"; for(const v of [null,false,[],1000.4,Infinity,NaN,\"5000\",{toString:1}])try{console.log(v,n({pollIntervalMs:v}).pollIntervalMs)}catch(e){console.log(e.message)}'" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 463ms:

def load_task(path: str | Path) -> dict:
    """Read a task JSON file, fill defaults and validate field types.

    ``bug`` is only type-checked here; its *presence* is validated by the
    intake node rather than here: an invalid task still opens a thread and
    ends with ``status == "failed"`` (with the reason in ``log``) instead of
    crashing.
    """
    path = Path(path)
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"task file must contain a JSON object: {path}")
    data.setdefault("repo", ".")
    data.setdefault("max_attempts", DEFAULT_MAX_ATTEMPTS)
    data.setdefault("allow_write", False)
    _check_task_types(data)
    return data


def _sanitize_component(value: str) -> str:
    """Turn arbitrary text into one safe thread-id component."""
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", value)
    cleaned = re.sub(r"\.{2,}", "-", cleaned)  # '..' would read as a path escape
    return cleaned[:THREAD_ID_MAX_LEN] or "task"


def new_thread_id(task: dict) -> str:
    base = _sanitize_component(str(task.get("task_id") or "task"))
    stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
    suffix = f"-{stamp}-{uuid.uuid4().hex[:8]}"
    # Keep the whole id within THREAD_ID_MAX_LEN (the suffix is fixed-length).
    return f"{base[: THREAD_ID_MAX_LEN - len(suffix)]}{suffix}"


def _recursion_limit(state: dict) -> int:
    """LangGraph counts super-steps; budget scales with the retry allowance."""
    max_attempts = state.get("max_attempts") or DEFAULT_MAX_ATTEMPTS
    return 16 + int(max_attempts) * 6

# TUI 渚ц竟鏍忔彃浠惰璁★紙#27锛?

> 棰勭爺鍩轰簬鏈満 `@opencode/plugin` SDK锛坄dist/tui/context.d.ts`銆乣dist/tui/plugin.d.ts`锛変笌
> `@opencode/schema`锛坄config/plugin.d.ts`锛夊疄璇侊紝鍙傝€冨凡瀹夎鎻掍欢 `opencode-subagent-statusline@2.1.2`銆?

## 1. 宸茬‘璁ょ殑 API 浜嬪疄

| 鑳藉姏 | 澹版槑 | 鐢ㄥ |
|------|------|------|
| 鎻掍欢瀹氫箟 | `define({ id, setup(context) })`锛坄@opencode/plugin/tui`锛?| 鎻掍欢鍏ュ彛锛沗setup` 杩斿洖鍙€?cleanup |
| 娉ㄥ唽鏂瑰紡 | `opencode.json` 鐨?`plugins: Array<string \| { package, options }>` | 鏈湴鐩綍鐢ㄥ瓧绗︿覆璺緞锛涢厤缃蛋 `options` |
| 閰嶇疆璇诲彇 | `Context.options: Readonly<Record<string, any>>` | `{ package, options }` 閲岀殑 options 鍘熸牱浼犲叆 |
| 妲戒綅鏍?| `SlotMap`锛歚"sidebar.content": { sessionID }`銆乣"sidebar.footer"`銆乣"session.panel": PanelInput`銆乣"prompt.footer.status"` | 浠诲姟鍒楄〃鎸?`sidebar.content`锛岃鎯呮寕 `session.panel` |
| 璐＄尞鏂瑰紡 | `ui.slot(claim)` 鈫?鍗歌浇鍑芥暟锛沗SlotClaim.render(input) => JSX.Element` | 鐢?Solid JSX 娓叉煋 |
| 鎸佷箙 KV | `Storage.store(key, {initial})`锛氭寔涔呫€佽法鐑噸杞?閲嶅惎銆佸疄渚嬮棿鍚屾 | 瀛樻斁 `{sessionID: {subagentID: tasks}}` |
| 鍐呭瓨 KV | `Storage.memory(key, {initial})` | 楂橀瀹炴椂鍊?|
| 浜嬩欢/鏁版嵁 | `Data.on(type, handler)`銆乣Data.session.list/get/root/family/status`銆乣Data.location.default()` | 浼氳瘽鏃忚氨涓庨」鐩洰褰?|
| 闈㈡澘 | `ui.panel.open(name)` / `close()` / `toggleFullscreen()` | 璇︽儏椤?|
| 浜や簰 | `keymap`銆乣KeyEvent`锛坄@opentui/core`锛?| 鍘熷瀷鍚庣殑澧炲己 |

## 2. 鍐崇瓥锛堝師銆屽緟纭銆嶉」鐨勭粨璁猴級

1. **娉ㄥ唽**锛歚opencode.json` 鈫?`"plugins": ["opencode-mem@latest", { "package": "./opencode-plugin", "options": { ... } }]`銆?
test("cached scan re-parses only when state.json mtime changes", (t) => {
  const home = mkdtempSync(join(tmpdir(), "bugfix-plugin-cache-"));
  t.after(() => rmSync(home, { recursive: true, force: true }));
  const threadDir = join(home, ".bugfix-loop", "threads", "t1");
  mkdirSync(threadDir, { recursive: true });
  const file = join(threadDir, "state.json");
  writeFileSync(file, JSON.stringify({ thread_id: "t1", status: "running" }));

  const cache = new Map();
  const first = scanThreadsCached(home, cache);
  assert.equal(first[0].status, "running");
  assert.equal(cache.size, 1);

  // Same mtime -> the cached task object is returned as-is. readThread builds
  // a fresh object every time, so identity proves nothing was re-parsed.
  assert.equal(scanThreadsCached(home, cache)[0], first[0]);

  // A newer mtime invalidates the entry.
  writeFileSync(file, JSON.stringify({ thread_id: "t1", status: "done" }));
  utimesSync(file, new Date(), new Date(Date.now() + 2_000));
  assert.equal(scanThreadsCached(home, cache)[0].status, "done");

  // Deleted threads leave the cache.
  rmSync(threadDir, { recursive: true, force: true });
  assert.deepEqual(scanThreadsCached(home, cache), []);
  assert.equal(cache.size, 0);
});

CommandType     Name                                               Version    Source
-----------     ----                                               -------    ------
ExternalScript  tsc.ps1                                                       C:\Users\E_Ye\AppData\Roaming\npm\tsc.ps1
null 1000
false 1000
[] 1000
1000.4 1000
Infinity 10000
NaN 10000
5000 5000
Cannot convert object to primitive value


exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg --files --hidden --no-ignore "$HOME/.cache/opencode" "$HOME/.config/opencode" "$HOME/.bun" -g context.d.ts 2>$null | Select-String '"'plugin.*tui' | Select-Object -First 5; Get-Content src/bugfix_loop/runner.py | Select-Object -Skip 625 -First 26; tsc -p opencode-plugin --pretty false | Select-Object -First 13" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 628ms:

C:\Users\E_Ye/.cache/opencode\npm\opencode-subagent-statusline@latest\1797826884759\node_modules\@opencode\plugin\dist\
tui\context.d.ts
    task = load_task(task_path)
    task = _apply_project_config(task, load_project_config(task.get("repo") or "."))
    _check_task_types(task)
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
opencode-plugin/src/index.tsx(11,24): error TS2307: Cannot find module '@opencode/plugin/tui' or its corresponding type declarations.
opencode-plugin/src/index.tsx(12,39): error TS2307: Cannot find module 'solid-js' or its corresponding type declarations.
opencode-plugin/src/index.tsx(14,31): error TS7016: Could not find a declaration file for module './attribution.js'. 'E:/_Proj/LangGraphProj/bugfix-loop/opencode-plugin/src/attribution.js' implicitly has an 'any' type.
opencode-plugin/src/index.tsx(15,35): error TS7016: Could not find a declaration file for module './collector.js'. 'E:/_Proj/LangGraphProj/bugfix-loop/opencode-plugin/src/collector.js' implicitly has an 'any' type.
opencode-plugin/src/index.tsx(16,47): error TS7016: Could not find a declaration file for module './config.js'. 'E:/_Proj/LangGraphProj/bugfix-loop/opencode-plugin/src/config.js' implicitly has an 'any' type.
opencode-plugin/src/index.tsx(17,30): error TS7016: Could not find a declaration file for module './scheduler.js'. 'E:/_Proj/LangGraphProj/bugfix-loop/opencode-plugin/src/scheduler.js' implicitly has an 'any' type.
opencode-plugin/src/index.tsx(24,8): error TS7016: Could not find a declaration file for module './store.js'. 'E:/_Proj/LangGraphProj/bugfix-loop/opencode-plugin/src/store.js' implicitly has an 'any' type.
opencode-plugin/src/index.tsx(25,42): error TS7016: Could not find a declaration file for module './view.js'. 'E:/_Proj/LangGraphProj/bugfix-loop/opencode-plugin/src/view.js' implicitly has an 'any' type.
opencode-plugin/src/index.tsx(58,37): error TS7006: Parameter 'group' implicitly has an 'any' type.
opencode-plugin/src/index.tsx(68,23): error TS7006: Parameter 'group' implicitly has an 'any' type.
opencode-plugin/src/index.tsx(82,5): error TS2875: This JSX tag requires the module path '@opentui/solid/jsx-runtime' to exist, but none could be found. Make sure you have types for the appropriate package installed.
opencode-plugin/src/index.tsx(83,7): error TS7026: JSX element implicitly has type 'any' because no interface 'JSX.IntrinsicElements' exists.
opencode-plugin/src/index.tsx(84,9): error TS7026: JSX element implicitly has type 'any' because no interface 'JSX.IntrinsicElements' exists.


exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Set-Location "$HOME/.cache/opencode/npm/opencode-subagent-statusline@latest/1797826884759/node_modules/@opencode/plugin/dist/tui"; rg -n '"'root\\(|list\\(|location|store<|Store<|slot\\(|session:|directory|Plugin|define' context.d.ts index.d.ts plugin.d.ts; Get-Content ../../package.json -First 6" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 312ms:
plugin.d.ts:8:export declare function define(plugin: Definition): Definition;
index.d.ts:1:export * as Plugin from "./plugin.js";
index.d.ts:2:export { PluginContextProvider, usePlugin } from "./solid.js";
context.d.ts:11:    store<Value extends object>(key: string, options: {
context.d.ts:13:    }): readonly [Store<Value>, (mutation: (draft: Value) => void) => Promise<void>];
context.d.ts:21:    }): readonly [Store<Value>, (mutation: (draft: Value) => void) => void];
context.d.ts:24:    list(location?: LocationRef): Value[] | undefined;
context.d.ts:25:    sync(location?: LocationRef): Promise<void>;
context.d.ts:26:    invalidate(location?: LocationRef): void;
context.d.ts:38:    readonly session: {
context.d.ts:39:        list(): SessionInfo[];
context.d.ts:40:        get(sessionID: string): SessionInfo | undefined;
context.d.ts:41:        root(sessionID: string): string;
context.d.ts:46:            list(sessionID: string): SessionInboxInfo[];
context.d.ts:53:            list(sessionID: string): SessionMessageInfo[];
context.d.ts:54:            get(sessionID: string, messageID: string): SessionMessageInfo | undefined;
context.d.ts:59:            list(sessionID: string): PermissionRequest[] | undefined;
context.d.ts:64:            list(sessionID: string, location?: LocationRef): Array<FormInfo & {
context.d.ts:65:                readonly location?: LocationRef;
context.d.ts:66:            }> | undefined;
context.d.ts:67:            sync(sessionID: string, location?: LocationRef): Promise<void>;
context.d.ts:68:            invalidate(sessionID: string, location?: LocationRef): void;
context.d.ts:69:            reply(input: SessionFormReplyInput, location?: LocationRef): Promise<void>;
context.d.ts:70:            cancel(input: SessionFormCancelInput, location?: LocationRef): Promise<void>;
context.d.ts:74:        list(): Project[];
context.d.ts:75:        get(projectID: string): Project | undefined;
context.d.ts:79:            list(projectID: string): PermissionSavedInfo[] | undefined;
context.d.ts:86:        list(sessionID: string): JobInfo[];
context.d.ts:89:        list(location?: LocationRef): ShellInfo[];
context.d.ts:90:        get(id: string): ShellInfo | undefined;
context.d.ts:91:        sync(location?: LocationRef): Promise<void>;
context.d.ts:92:        invalidate(location?: LocationRef): void;
context.d.ts:94:    readonly location: {
context.d.ts:96:        sync(location?: LocationRef): Promise<void>;
context.d.ts:97:        invalidate(location?: LocationRef): void;
context.d.ts:99:            info(location?: LocationRef): VcsInfo | undefined;
context.d.ts:100:            sync(location?: LocationRef): Promise<void>;
context.d.ts:101:            invalidate(location?: LocationRef): void;
context.d.ts:339:    confirm(options: DialogConfirmOptions): Promise<boolean | undefined>;
context.d.ts:340:    prompt(options: DialogPromptOptions): Promise<string | undefined>;
context.d.ts:341:    select<Value>(options: DialogSelectOptions<Value>): Promise<Value | undefined>;
context.d.ts:376:    readonly target?: () => Renderable | null | undefined;
context.d.ts:443:        } | undefined;
context.d.ts:449:        list(): readonly {
context.d.ts:467:        /** The prompt's selected model; variant is undefined for the model default. Reactive when read in a Solid computation. */
context.d.ts:472:        } | undefined;
context.d.ts:475:            list(): readonly string[];
context.d.ts:476:            /** Selects a variant of the selected model, or the model default when undefined. Returns false when no model is selected or the variant is unavailable. */
context.d.ts:477:            set(variant: string | undefined): boolean;
context.d.ts:483:/** Inline math's TeX, without delimiters, as one row of text; undefined shows the TeX as typed. */
context.d.ts:484:export type InlineMathRenderer = (tex: string) => string | undefined;
context.d.ts:487:    readonly location: LocationRef | undefined;
{
  "$schema": "https://json.schemastore.org/package.json",
  "name": "@opencode/plugin",
  "version": "2.6.6",
  "type": "module",
  "license": "MIT",

codex
鎴戞壘鍒颁簡鏈満缂撳瓨鐨?`@opencode/plugin` 2.6.6 绫诲瀷澹版槑锛屽彲浠ユ牳瀵瑰叆鍙ｅ绾︺€傚綋鍓嶅凡鍙戠幇涓変釜鍙鐜扮殑闂锛屽垎鍒秹鍙婅繃鏈熶换鍔￠噸鏂板叆搴撱€佸綊灞炲彉鍖栧悗鏃ф《娈嬬暀锛屼互鍙婇」鐩换鍔＄粫杩囪繃婊ゅ拰鎺掑簭銆?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Set-Location "$HOME/.cache/opencode/npm/opencode-subagent-statusline@latest/1797826884759/node_modules/@opencode/plugin/dist/tui"; rg -n '"'SlotClaim|append|slot<|sidebar.content' context.d.ts; rg -n 'type LocationRef|interface LocationRef|type SessionInfo =' ../../../schema -g '*.d.ts' | Select-Object -First 8; Get-Content context.d.ts -First 4; Get-Content plugin.d.ts" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 378ms:
176:    readonly "sidebar.content": {
187: * - `prepend` / `append`: first/last inside the target's boundary
196: * claims append to the nearest surviving ancestor, replacements are
203:export type SlotClaim<Path extends SlotPath = SlotPath> = Path extends SlotPath ? {
207:    readonly append?: never;
212:    readonly append: Path;
220:    readonly append?: never;
226:    readonly append?: never;
232:    readonly append?: never;
480:    /** Claims a place in the slot tree; see SlotClaim. */
481:    readonly slot: (claim: SlotClaim) => () => void;
../../../schema\dist\v1\session.d.ts:1720:export type SessionInfo = typeof SessionInfo.Type;
import type { AgentInfo, CommandInfo, SessionFormCancelInput, FormInfo, SessionFormReplyInput, IntegrationInfo, JobInfo, LocationRef, McpResource, McpServer, ModelInfo, OpenCodeClient, OpenCodeEvent, PermissionSavedInfo, PermissionRequest, Project, ProviderInfo, ReferenceInfo, SessionInfo, SessionMessageInfo, SessionInboxInfo, ShellInfo, SkillInfo, VcsInfo } from "@opencode/client";
import type { ResolvedTheme } from "@opencode/theme/tui";
import type { CliRenderer, KeyEvent, MarkdownCodeBlockRenderer, Renderable } from "@opentui/core";
import type { JSX } from "@opentui/solid";
import type { Context } from "./context.js";
export type { Context };
export type Cleanup = () => Promise<void> | void;
export interface Definition {
    readonly id: string;
    readonly setup: (context: Context) => Promise<Cleanup | void> | Cleanup | void;
}
export declare function define(plugin: Definition): Definition;

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Set-Location "$HOME/.cache/opencode/npm/opencode-subagent-statusline@latest/1797826884759/node_modules/@opencode/plugin/dist/tui"; rg -A7 '"'type LocationRef =|interface LocationRef|type SessionInfo =' ../../../client -g '*.d.ts' | Select-Object -First 24; Get-Content context.d.ts | Select-Object -Skip 484 -First 13; Get-Content context.d.ts | Select-Object -Skip 201 -First 16" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 340ms:
../../../client\dist\promise\generated\types.d.ts:export type LocationRef = {
../../../client\dist\promise\generated\types.d.ts-    directory: AbsolutePath;
../../../client\dist\promise\generated\types.d.ts-    workspaceID?: WorkspaceID;
../../../client\dist\promise\generated\types.d.ts-};
../../../client\dist\promise\generated\types.d.ts-export type SessionMessageAssistantText1 = {
../../../client\dist\promise\generated\types.d.ts-    type: "text";
../../../client\dist\promise\generated\types.d.ts-    text: string;
../../../client\dist\promise\generated\types.d.ts-    native?: SessionMessageNative1;
--
../../../client\dist\promise\generated\types.d.ts:export type SessionInfo = {
../../../client\dist\promise\generated\types.d.ts-    id: SessionID;
../../../client\dist\promise\generated\types.d.ts-    parentID?: SessionID;
../../../client\dist\promise\generated\types.d.ts-    fork?: {
../../../client\dist\promise\generated\types.d.ts-        sessionID: SessionID;
../../../client\dist\promise\generated\types.d.ts-        boundary: SessionForkBoundary;
../../../client\dist\promise\generated\types.d.ts-    };
../../../client\dist\promise\generated\types.d.ts-    projectID: ProjectID;
export interface Context {
    readonly options: Readonly<Record<string, any>>;
    readonly location: LocationRef | undefined;
    readonly app: App;
    readonly renderer: CliRenderer;
    readonly client: OpenCodeClient;
    readonly data: Data;
    readonly attention: Attention;
    readonly theme: ResolvedTheme;
    readonly themeMode: "dark" | "light";
    readonly markdown: {
        registerCodeBlockRenderer(language: string, render: MarkdownCodeBlockRenderer): () => void;
        /**
 */
export type SlotClaim<Path extends SlotPath = SlotPath> = Path extends SlotPath ? {
    readonly render: (input: SlotMap[Path]) => JSX.Element;
} & ({
    readonly prepend: Path;
    readonly append?: never;
    readonly before?: never;
    readonly after?: never;
    readonly replace?: never;
} | {
    readonly append: Path;
    readonly prepend?: never;
    readonly before?: never;
    readonly after?: never;
    readonly replace?: never;
} | {

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n '\"repo\":|\\[\"repo\"\\] =' src/bugfix_loop/nodes.py src/bugfix_loop/runner.py; Set-Location opencode-plugin; node --input-type=module -e 'import {upsertTask} from \"./src/store.js\";for(const id of [\"constructor\",\"__proto__\"])try{upsertTask({},id,id,{})}catch(e){console.log(id,e.message)}'; node --test test/config.test.js test/view.test.js test/scheduler.test.js test/attribution.test.js | Select-Object -Last 8" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 840ms:
src/bugfix_loop/runner.py:929:        "repo": str(repo),
src/bugfix_loop/nodes.py:110:        "repo": repo,
constructor tasks.findIndex is not a function
鈩?tests 19
鈩?suites 0
鈩?pass 19
鈩?fail 0
鈩?cancelled 0
鈩?skipped 0
鈩?todo 0
鈩?duration_ms 268.9112

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-Content src/bugfix_loop/nodes.py | Select-Object -Skip 85 -First 26; rg -n 'repo =' src/bugfix_loop/nodes.py | Select-Object -First 3; rg -n 'status.*(success|fixed|passed|rejected|done)' src/bugfix_loop/nodes.py" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 382ms:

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
    if not state.get("bug"):
        problems.append("missing 'bug' description")
    if not state.get("repo"):
        problems.append("missing 'repo' path")
    if problems:
        return {"status": "failed", "log": [f"intake: {'; '.join(problems)}"]}
    repo = str(Path(state["repo"]).expanduser())
    return {
        "repo": repo,
        "attempts": state.get("attempts", 0),
108:    repo = str(Path(state["repo"]).expanduser())
168:    repo = state.get("repo", ".")
312:    repo = state.get("repo") or None
644:        "status": "done",

codex
VERDICT: **no-go**

rev22 鍙戠幇 6 椤?MUST_FIX锛屽叾涓换鍔″綊灞炰吉閫犮€佽繃鏈熶换鍔￠噸鏂板叆搴撱€佽法浼氳瘽娈嬬暀鐩存帴褰卞搷闅旂鍜屾寔涔呭寲姝ｇ‘鎬с€傚缓璁慨澶嶅悗杩涘叆 rev23銆?
## MUST_FIX

### M1 鈥?task.json 鍙互浼€?session_id

**`src/bugfix_loop/runner.py:477,647,655鈥?57`**

`load_task()` 淇濈暀棰濆瀛楁锛屽垵濮嬪寲 state 鏃堕€氳繃 `**task` 鍘熸牱澶嶅埗銆傚彧鏈夊彲淇℃潵婧愭彁渚涢潪绌?session_id 鏃舵墠瑕嗙洊銆?
**鍙瘉浼垽鎹?*

- task.json 鍖呭惈 `"session_id":"ses_victim"`銆?- 娓呴櫎 `OPENCODE_SESSION_ID`锛岃皟鐢?`run_task()`銆?- 褰撳墠瀹炵幇浼氫繚鐣?`ses_victim`锛岄鏈?state 涓嶅寘鍚瀛楁銆?- 鏄惧紡浼犲叆 `session_id=""` 涔熷瓨鍦ㄥ悓鏍烽棶棰樸€?
寤鸿鍦ㄥ垵濮嬪寲 state 鏃舵棤鏉′欢绉婚櫎浠诲姟杈撳叆鐨?`session_id`锛屽啀鍐欏叆鍙俊鏉ユ簮銆?
### M2 鈥?24h prune 瀹為檯澶辨晥

**`opencode-plugin/src/index.tsx:128鈥?43`**

鍏?prune 宸叉寔涔呭寲鏁版嵁锛屽啀鏃犳潯浠?upsert 鎵€鏈夋壂鎻忕粨鏋溿€傚彧瑕佹棫绾跨▼浠嶅湪纾佺洏锛屾瘡杞兘浼氶噸鏂板叆搴撱€?
**鍙瘉浼垽鎹?*

鏋勯€犱竴涓?mtime 涓?25 灏忔椂鍓嶇殑鏈夋晥 state.json锛岃繛缁墽琛屼袱杞?tick銆傞鏈熶袱杞粨鏉熷悗 store 鍧囦笉鍖呭惈璇ョ嚎绋嬶紝褰撳墠瀹炵幇涓よ疆閮戒細淇濈暀銆?
寤鸿鍏堟瀯寤烘壂鎻忕粨鏋滐紝鍐嶇粺涓€鎵ц prune锛屾垨鍦?upsert 鍓嶈繃婊よ繃鏈熶换鍔°€?
### M3 鈥?褰掑睘鏀瑰彉鍚庯紝鏃т細璇濅粛淇濈暀浠诲姟

**`opencode-plugin/src/index.tsx:129鈥?51`銆乣opencode-plugin/src/store.js:26鈥?4`**

`seen` 浠呰褰?thread_id锛寀psert 浠呭湪鐩爣妗跺唴鍘婚噸銆備换鍔¤縼绉诲埌鍏朵粬妗跺悗锛屾棫妗朵腑鐨勫悓鍚嶇嚎绋嬩粛閫氳繃 `seen` 妫€鏌ャ€?
**鍙瘉浼垽鎹?*

1. 绗竴杞?`ses_child` 灏氭湭鍑虹幇鍦?sessions 涓紝浠诲姟褰掑叆 `ses_child / ses_child`銆?2. 绗簩杞?sessions 宸插寘鍚瀛愪細璇濓紝`rootOf()` 杩斿洖 `ses_parent`銆?3. 妫€鏌ユ墍鏈夋《锛岄鏈熻 thread_id 鍙嚭鐜颁竴娆★紝褰撳墠浼氬嚭鐜颁袱娆°€?
鍚屾牱褰卞搷 `$project` 杩佺Щ鍒板凡鐧昏浼氳瘽鐨勬儏鍐碉紝鍙兘瀵艰嚧鍘熸湰搴旈殧绂荤殑浠诲姟缁х画鏄剧ず鍦ㄩ」鐩晶鏍忋€?
寤鸿鎸夊畬鏁村綊灞為敭杩涜 reconciliation锛屾垨浠庢湰杞湁鏁堟壂鎻忕粨鏋滈噸鏂版瀯寤?store銆?
### M4 鈥?椤圭洰浠诲姟缁曡繃 hideSettled 鍜?sortBy

**`opencode-plugin/src/index.tsx:52鈥?8`銆乣opencode-plugin/src/view.js:99鈥?08`**

鏅€氫細璇濅换鍔″凡瀹屾垚杩囨护銆佹帓搴忓拰鎴柇锛岄殢鍚庨」鐩换鍔＄洿鎺ユ彃鍒版渶鍓嶉潰锛屽啀娆℃埅鏂€傞」鐩换鍔℃病鏈夌粡杩囩浉鍚岀殑瑙嗗浘瑙勫垯銆?
**鍙瘉浼垽鎹?*

| 杈撳叆 | 棰勬湡 | 褰撳墠 |
|---|---|---|
| 椤圭洰浠诲姟 done锛宍hideSettled=true` | 闅愯棌 | 鏄剧ず |
| 椤圭洰浠诲姟 done锛岃嚜韬换鍔?awaiting_approval锛宍sortBy=status,maxTasks=1` | 鏄剧ず寰呭鎵?| 鏄剧ず done |
| 椤圭洰浠诲姟杈冩棫锛岃嚜韬换鍔¤緝鏂帮紝`sortBy=updated,maxTasks=1` | 鏄剧ず鑷韩浠诲姟 | 鏄剧ず椤圭洰浠诲姟 |

寤鸿鍏堝悎骞跺師濮嬩换鍔★紝鍐嶇粺涓€杩囨护銆佹帓搴忋€佽鏁般€佹埅鏂€傚皢璇ラ€昏緫涓嬫矇鍒扮函 JS 瑙嗗浘妯″瀷渚夸簬娴嬭瘯銆?
### M5 鈥?榛樿鐩稿 repo 鏃犳硶鍖归厤椤圭洰鐩綍

**`src/bugfix_loop/runner.py:474`銆乣src/bugfix_loop/nodes.py:108鈥?10`銆乣opencode-plugin/src/attribution.js:13鈥?0`**

浠诲姟榛樿 repo 涓?`"."`锛宨ntake 鍙皟鐢?`expanduser()`銆傛彃浠剁洿鎺ヤ笌 OpenCode 鐨勭粷瀵归」鐩矾寰勬瘮杈冦€?
**鍙瘉浼垽鎹?*

鍦?`E:\repo` 涓嬭繍琛屾病鏈?session_id銆佹病鏈夋樉寮?repo 鐨勪换鍔★紝璁剧疆鎻掍欢 `projectDir="E:\\repo"`銆傛寔涔呭寲鐨?`"."` 涓庨」鐩洰褰曟瘮杈冭繑鍥?false锛屼换鍔′笉浼氭樉绀恒€?
寤鸿鐢?runner 鍦ㄥ惎鍔ㄦ椂璁板綍鍙敤浜庡綊灞炲垽鏂殑缁濆 repo 璺緞锛岄伩鍏嶆彃浠舵牴鎹嚜韬伐浣滅洰褰曠寽娴嬪巻鍙蹭换鍔′綅缃€?
### M6 鈥?闈炴硶閰嶇疆鍙兘绐佺牬鍥為€€瑙勫垯锛岀敋鑷冲鑷?setup 鎶涢敊

**`opencode-plugin/src/config.js:30鈥?5`**

`Number(value)` 鎺ュ彈澶氱闈炴暟鍊?JSON 绫诲瀷锛屼笖杞崲杩囩▼鍙兘鎶涘紓甯搞€?
宸查€氳繃 Node 鍐呭瓨鐢ㄤ緥楠岃瘉锛?
| pollIntervalMs 杈撳叆 | 瀹為檯缁撴灉 | 棰勬湡 |
|---|---:|---:|
| `null` | 1000 | 10000 |
| `false` | 1000 | 10000 |
| `[]` | 1000 | 10000 |
| `{"toString":1}` | TypeError | 10000 |

`maxTasks` 鍏辩敤鐩稿悓鍑芥暟锛屼篃鍙楀奖鍝嶃€?
**鍙瘉浼垽鎹?*锛氫笂杩版墍鏈夊悎娉?JSON 杈撳叆鍧囦笉寰楁姏寮傚父锛岄潪娉曠被鍨嬪潎杩斿洖瀵瑰簲榛樿鍊笺€?
寤鸿鍏堥檺鍒惰緭鍏ョ被鍨嬶紝鍐嶅仛鏈夐檺鏁般€佸彇鏁村拰 clamp 鍒ゆ柇銆傛暟瀛楀瓧绗︿覆鏄惁鎺ュ彈搴旀槑纭害瀹氥€?
## OPTIONAL

| 缂栧彿 | 浣嶇疆 | 闂鍙婂彲璇佷吉鍒ゆ嵁 |
|---|---|---|
| O1 | `collector.js:89鈥?3` | mtime 鐩稿悓浣嗗唴瀹规敼鍙樹細姘镐箙鍛戒腑鏃х紦瀛樸€備慨鏀?running 涓?done 鍚庢仮澶嶅師 mtime锛屼笅涓€杞粛杩斿洖 running銆傚彲澧炲姞 size銆佹枃浠舵爣璇嗘垨鍛ㄦ湡鎬у己鍒跺埛鏂般€?|
| O2 | `view.js:39鈥?0`銆乣runner.py:488鈥?93` | `sortBy=created` 瀹為檯鎸?thread_id 瀛楀吀搴忔帓搴忋€傚厛鍒涘缓 `z-task`锛屽悗鍒涘缓 `a-task`锛岀粨鏋滀細鎸変换鍔″悕鍓嶇紑鎺掑簭銆傚缓璁褰曠嫭绔?created_at銆?|
| O3 | `attribution.js:13鈥?0` | 鏃犳潯浠跺皬鍐欒浆鎹細鍦ㄥ尯鍒嗗ぇ灏忓啓鐨勬枃浠剁郴缁熶笂璇垽銆俙samePath("/repo/A","/repo/a")` 褰撳墠涓?true锛屽彲鑳介€犳垚璺ㄩ」鐩樉绀恒€?|
| O4 | `store.js:26鈥?9` | 鏅€氬璞＄户鎵垮睘鎬у彲鑳藉共鎵版《鏌ユ壘銆傚凡楠岃瘉 `upsertTask({}, "constructor", "constructor", {})` 鎶涘嚭 `tasks.findIndex is not a function`銆傚缓璁娇鐢ㄨ嚜鏈夊睘鎬ф鏌ワ紝骞跺鍔犲紓甯歌緭鍏ユ祴璇曘€?|
| O5 | `scheduler.js:30鈥?4`銆乣index.tsx:121鈥?60` | `lastError` 鍙繚瀛樺湪闂寘涓紝鍏ュ彛娌℃湁娑堣垂銆備护 `setTasks` 杩炵画 reject锛屼晶鏍忎細鎸佺画澶卞幓鏇存柊涓旀病鏈夊彲瑙佽瘖鏂€傚缓璁檺棰戣褰曢敊璇€?|
| O6 | `index.tsx:153鈥?56` | 姣忚疆鍒犻櫎骞堕噸寤哄叏閮?draft 閿€傚嵆浣挎壂鎻忕粨鏋滃畬鍏ㄧ浉鍚屼粛鎵ц鍐欏叆銆傜敤 mock storage 缁熻杩炵画涓よ疆鏃犲彉鍖栨椂鐨勬寔涔呭寲娆℃暟锛屽缓璁浜岃疆涓洪浂銆?|
| O7 | `config.js:85` | `userHome ?? env.USERPROFILE ?? env.HOME` 鍏堥€夋嫨鍐嶆鏌ョ┖鐧姐€備紶鍏?`userHome=" "`銆佹湁鏁?`USERPROFILE` 鏃朵細璺宠繃鍚庤€咃紝鐩存帴鍥為€€ `homedir()`銆?|
| O8 | `opencode-plugin/tsconfig.json:2鈥?2`銆乣src/index.tsx:14鈥?5` | `strict` 涓嬫湭寮€鍚?`allowJs`锛屾湰鍦?JS 妯″潡缂哄皯澹版槑銆傚疄娴?`tsc -p opencode-plugin` 鍑虹幇 TS7016锛屽彟鏈変緷璧栫己澶卞拰闅愬紡 any銆傚缓璁ˉ榻愮被鍨嬫鏌ラ摼璺€?|
| O9 | `config.js:19`銆乣index.tsx:45鈥?06` | `defaultCollapsed` 宸叉帴鍙楅厤缃絾娌℃湁娓叉煋琛屼负銆傚垎鍒紶鍏?true/false锛屽綋鍓嶈緭鍑轰竴鑷淬€?|

## NOTES

### 1. 閰嶇疆杈圭晫

**`config.js:30鈥?5,80鈥?3`**

瀹炴祴浠ヤ笅琛屼负姝ｅ父锛?
- `1000.4 鈫?1000`
- `Infinity 鈫?10000`
- `NaN 鈫?10000`
- `"5000" 鈫?5000`锛屽綋鍓嶅厑璁告暟瀛楀瓧绗︿覆銆?- `options.home`銆乣BUGFIX_HOME`銆乣projectDir` 鐨勭┖鐧藉拰闈炲瓧绗︿覆鍊欓€変細琚烦杩囥€?
### 2. 绾鍥鹃殧绂?
**`view.js:61鈥?1`**

`taskGroups()` 鍙鍙栫洰鏍?session锛屾櫘閫氫細璇濅笉浼氳嚜琛岄亶鍘?`$project`銆俙awaiting_approval` 淇濈暀鍚堢悊锛屽畠浠嶉渶瑕佷汉宸ユ搷浣溿€?
鐩存帴浼犲叆 `maxTasks=0` 鏃讹紝杩斿洖绌?tasks銆佹纭?hidden 鏁伴噺锛屼笉鎶涘紓甯搞€傛甯搁厤缃矾寰勫凡闄愬埗鏈€灏忓€间负 1銆?
鐪熸鐨勯殧绂婚棶棰橀泦涓湪 M3 鍜?M4 鐨勫叆鍙ｉ泦鎴愰€昏緫銆?
### 3. 璋冨害鍣?
**`scheduler.js:24鈥?9`**

鍗曢淇濇姢鍦ㄨ皟鐢?tick 鍓嶈缃紝寮傚父鍚庨€氳繃 finally 閲婃斁銆傚悓姝ユ姏閿欏拰寮傛 reject 鍧囪兘鎭㈠杞銆?
`stop()` 鍚庡彲浠ラ噸鏂?`start()`銆傝嫢鏃?tick 灏氭湭缁撴潫锛岄噸鍚椂鐨勭珛鍗虫墽琛屼細琚崟椋炰繚鎶よ烦杩囷紝鍚庣画瀹氭椂鎵ц浠嶅彲鎭㈠銆?
`stop()` 涓嶅彇娑堟鍦ㄦ墽琛岀殑 tick銆傚彲鐢ㄥ欢杩?Promise 楠岃瘉 cleanup 鍚庢槸鍚︿粛鏈夊瓨鍌ㄥ啓鍏ャ€?
### 4. 缂撳瓨涓庡垹闄?
**`collector.js:69鈥?07`**

- mtime 鍥炴嫧涓旀暟鍊煎彂鐢熷彉鍖栦細閲嶆柊瑙ｆ瀽锛屽洜涓哄垽鏂娇鐢ㄤ弗鏍肩浉绛夈€?- stat 澶辫触鏃剁嚎绋嬩笉浼氳繘鍏?seen锛屾棫缂撳瓨灏嗗湪鏈疆娓呯悊锛屼笅杞彲閲嶆柊鍙戠幇锛屼笉浼氭案涔呮紡鎺夈€?- 鎹熷潖 JSON 浼氬垹闄ょ紦瀛橈紝涓嬩竴杞噸鏂拌鍙栥€?- 鏍圭洰褰曡鍙栧け璐ヤ細娓呯┖缂撳瓨骞惰繑鍥炵┖鏁扮粍銆傜粨鍚堝叆鍙ｇ殑 seen 娓呯悊锛岀灛鏃惰鍙栨晠闅滀細閫犳垚鏁翠釜渚ф爮鏆傛椂娓呯┖锛屽缓璁尯鍒嗘壂鎻忓け璐ュ拰鎴愬姛鎵弿鍒伴浂涓嚎绋嬨€?
### 5. SDK 濂戠害

**`index.tsx:110鈥?78`**

宸叉牳瀵规湰鏈虹紦瀛樼殑 `@opencode/plugin@2.6.6` 绫诲瀷澹版槑锛?
- `context.d.ts:11鈥?3` 鏀寔 `storage.store()` 杩斿洖 Store 鍜屽紓姝?draft mutation銆?- `context.d.ts:38鈥?1` 澹版槑 `session.list(): SessionInfo[]`銆乣root(sessionID): string`銆?- `context.d.ts:481,487` 鏀寔 slot 鍗歌浇鍑芥暟鍜屽彲閫?location銆?- `plugin.d.ts:3鈥?` 鏀寔 setup 杩斿洖 cleanup銆?
`??` 涓?`||` 鐨勭粍鍚堝凡鏈夋樉寮忔嫭鍙凤紝鏈彂鐜颁紭鍏堢骇閿欒銆傚叆鍙ｆ甯?cleanup 浼氬仠姝?timer 骞堕噴鏀?sidebar銆?
杩欎簺澹版槑鏀寔褰撳墠璋冪敤褰㈠紡锛屼絾鏃犳硶璇佹槑浼氳瘽鍒楄〃姣忚疆閮藉畬鏁达紝涔熸棤娉曟浛浠ｇ湡瀹?TUI 鍔犺浇楠岃瘉銆?
### 6. Python 鍏煎鎬?
**`runner.py:655鈥?57,691`銆乣state.py:36`**

鍙俊闈炵┖鏄惧紡鍙傛暟浼樺厛浜庣幆澧冨彉閲忋€俽esume 浠庡師鎸佷箙鍖?state 鍔犺浇锛屾病鏈夐噸鏂拌鍙栫幆澧冨彉閲忚鐩栧綊灞炪€傛柊澧?TypedDict 瀛楁涓哄彲閫夊瓧娈碉紝鏈彂鐜板繀椤诲崌绾?schema 鐨勭悊鐢便€?
寤鸿澧炶ˉ涓€娆¤法鐜 resume 娴嬭瘯锛屽苟瑕嗙洊 M1 鐨勬伓鎰忓悓鍚嶅瓧娈点€?
### 7. 娴嬭瘯璇佹嵁

**`opencode-plugin/test/plugin.test.js:104鈥?31`**

瀵硅薄韬唤鏂█鑳借瘉浼€滄瘡娆￠噸鏂版瀯寤哄苟杩斿洖鏂板璞♀€濈殑瀹炵幇锛屼絾涓嶈兘涓ユ牸璇佹槑瀹屽叏娌℃湁閲嶆柊璇诲彇鎴栬В鏋愬悗涓㈠純缁撴灉銆傝嫢闇€瑕佽瘉鏄?I/O 鐭矾锛屽簲澧炲姞璇诲彇娆℃暟鏂█銆?
鐜版湁缂撳瓨娴嬭瘯瑕嗙洊鍛戒腑銆乵time 鏇存柊鍜屽垹闄わ紝寤鸿琛ュ厖鎹熷潖鎭㈠銆乵time 鍥炴嫧銆佸悓鏃堕棿鎴虫浛鎹紝浠ュ強 M2鈥揗4 鐨勫畬鏁磋疆璇㈤泦鎴愭祴璇曘€?
---

**楠岃瘉鑼冨洿**锛氬叏绋嬪彧璇伙紝鏈慨鏀瑰伐浣滃尯銆傜嫭绔嬭繍琛?config銆乿iew銆乻cheduler銆乤ttribution 鍥涚粍娴嬭瘯锛?*19/19 閫氳繃**銆傚畬鏁?Python 249 椤瑰拰 Node 25 椤规部鐢ㄦ彁渚涚殑鍩虹嚎锛屾湭閲嶆柊鎵ц闇€瑕佷复鏃舵枃浠跺啓鍏ョ殑娴嬭瘯銆俆ypeScript 妫€鏌ユ湭閫氳繃锛岀湡瀹?TUI 鏈姞杞姐€?
**鏀捐鏉′欢**锛歁1鈥揗6 淇骞惰ˉ鍏呭搴斿洖褰掓祴璇曪紝灏ゅ叾瑕侀獙璇佸悓涓€绾跨▼鍦ㄨ繛缁疆璇€佸綊灞炲彉鍖栧拰杩囨湡娓呯悊鍚庣殑鍞竴鎬с€?tokens used
VERDICT: **no-go**
22,945

rev22 鍙戠幇 6 椤?MUST_FIX锛屽叾涓换鍔″綊灞炰吉閫犮€佽繃鏈熶换鍔￠噸鏂板叆搴撱€佽法浼氳瘽娈嬬暀鐩存帴褰卞搷闅旂鍜屾寔涔呭寲姝ｇ‘鎬с€傚缓璁慨澶嶅悗杩涘叆 rev23銆?
## MUST_FIX

### M1 鈥?task.json 鍙互浼€?session_id

**`src/bugfix_loop/runner.py:477,647,655鈥?57`**

`load_task()` 淇濈暀棰濆瀛楁锛屽垵濮嬪寲 state 鏃堕€氳繃 `**task` 鍘熸牱澶嶅埗銆傚彧鏈夊彲淇℃潵婧愭彁渚涢潪绌?session_id 鏃舵墠瑕嗙洊銆?
**鍙瘉浼垽鎹?*

- task.json 鍖呭惈 `"session_id":"ses_victim"`銆?- 娓呴櫎 `OPENCODE_SESSION_ID`锛岃皟鐢?`run_task()`銆?- 褰撳墠瀹炵幇浼氫繚鐣?`ses_victim`锛岄鏈?state 涓嶅寘鍚瀛楁銆?- 鏄惧紡浼犲叆 `session_id=""` 涔熷瓨鍦ㄥ悓鏍烽棶棰樸€?
寤鸿鍦ㄥ垵濮嬪寲 state 鏃舵棤鏉′欢绉婚櫎浠诲姟杈撳叆鐨?`session_id`锛屽啀鍐欏叆鍙俊鏉ユ簮銆?
### M2 鈥?24h prune 瀹為檯澶辨晥

**`opencode-plugin/src/index.tsx:128鈥?43`**

鍏?prune 宸叉寔涔呭寲鏁版嵁锛屽啀鏃犳潯浠?upsert 鎵€鏈夋壂鎻忕粨鏋溿€傚彧瑕佹棫绾跨▼浠嶅湪纾佺洏锛屾瘡杞兘浼氶噸鏂板叆搴撱€?
**鍙瘉浼垽鎹?*

鏋勯€犱竴涓?mtime 涓?25 灏忔椂鍓嶇殑鏈夋晥 state.json锛岃繛缁墽琛屼袱杞?tick銆傞鏈熶袱杞粨鏉熷悗 store 鍧囦笉鍖呭惈璇ョ嚎绋嬶紝褰撳墠瀹炵幇涓よ疆閮戒細淇濈暀銆?
寤鸿鍏堟瀯寤烘壂鎻忕粨鏋滐紝鍐嶇粺涓€鎵ц prune锛屾垨鍦?upsert 鍓嶈繃婊よ繃鏈熶换鍔°€?
### M3 鈥?褰掑睘鏀瑰彉鍚庯紝鏃т細璇濅粛淇濈暀浠诲姟

**`opencode-plugin/src/index.tsx:129鈥?51`銆乣opencode-plugin/src/store.js:26鈥?4`**

`seen` 浠呰褰?thread_id锛寀psert 浠呭湪鐩爣妗跺唴鍘婚噸銆備换鍔¤縼绉诲埌鍏朵粬妗跺悗锛屾棫妗朵腑鐨勫悓鍚嶇嚎绋嬩粛閫氳繃 `seen` 妫€鏌ャ€?
**鍙瘉浼垽鎹?*

1. 绗竴杞?`ses_child` 灏氭湭鍑虹幇鍦?sessions 涓紝浠诲姟褰掑叆 `ses_child / ses_child`銆?2. 绗簩杞?sessions 宸插寘鍚瀛愪細璇濓紝`rootOf()` 杩斿洖 `ses_parent`銆?3. 妫€鏌ユ墍鏈夋《锛岄鏈熻 thread_id 鍙嚭鐜颁竴娆★紝褰撳墠浼氬嚭鐜颁袱娆°€?
鍚屾牱褰卞搷 `$project` 杩佺Щ鍒板凡鐧昏浼氳瘽鐨勬儏鍐碉紝鍙兘瀵艰嚧鍘熸湰搴旈殧绂荤殑浠诲姟缁х画鏄剧ず鍦ㄩ」鐩晶鏍忋€?
寤鸿鎸夊畬鏁村綊灞為敭杩涜 reconciliation锛屾垨浠庢湰杞湁鏁堟壂鎻忕粨鏋滈噸鏂版瀯寤?store銆?
### M4 鈥?椤圭洰浠诲姟缁曡繃 hideSettled 鍜?sortBy

**`opencode-plugin/src/index.tsx:52鈥?8`銆乣opencode-plugin/src/view.js:99鈥?08`**

鏅€氫細璇濅换鍔″凡瀹屾垚杩囨护銆佹帓搴忓拰鎴柇锛岄殢鍚庨」鐩换鍔＄洿鎺ユ彃鍒版渶鍓嶉潰锛屽啀娆℃埅鏂€傞」鐩换鍔℃病鏈夌粡杩囩浉鍚岀殑瑙嗗浘瑙勫垯銆?
**鍙瘉浼垽鎹?*

| 杈撳叆 | 棰勬湡 | 褰撳墠 |
|---|---|---|
| 椤圭洰浠诲姟 done锛宍hideSettled=true` | 闅愯棌 | 鏄剧ず |
| 椤圭洰浠诲姟 done锛岃嚜韬换鍔?awaiting_approval锛宍sortBy=status,maxTasks=1` | 鏄剧ず寰呭鎵?| 鏄剧ず done |
| 椤圭洰浠诲姟杈冩棫锛岃嚜韬换鍔¤緝鏂帮紝`sortBy=updated,maxTasks=1` | 鏄剧ず鑷韩浠诲姟 | 鏄剧ず椤圭洰浠诲姟 |

寤鸿鍏堝悎骞跺師濮嬩换鍔★紝鍐嶇粺涓€杩囨护銆佹帓搴忋€佽鏁般€佹埅鏂€傚皢璇ラ€昏緫涓嬫矇鍒扮函 JS 瑙嗗浘妯″瀷渚夸簬娴嬭瘯銆?
### M5 鈥?榛樿鐩稿 repo 鏃犳硶鍖归厤椤圭洰鐩綍

**`src/bugfix_loop/runner.py:474`銆乣src/bugfix_loop/nodes.py:108鈥?10`銆乣opencode-plugin/src/attribution.js:13鈥?0`**

浠诲姟榛樿 repo 涓?`"."`锛宨ntake 鍙皟鐢?`expanduser()`銆傛彃浠剁洿鎺ヤ笌 OpenCode 鐨勭粷瀵归」鐩矾寰勬瘮杈冦€?
**鍙瘉浼垽鎹?*

鍦?`E:\repo` 涓嬭繍琛屾病鏈?session_id銆佹病鏈夋樉寮?repo 鐨勪换鍔★紝璁剧疆鎻掍欢 `projectDir="E:\\repo"`銆傛寔涔呭寲鐨?`"."` 涓庨」鐩洰褰曟瘮杈冭繑鍥?false锛屼换鍔′笉浼氭樉绀恒€?
寤鸿鐢?runner 鍦ㄥ惎鍔ㄦ椂璁板綍鍙敤浜庡綊灞炲垽鏂殑缁濆 repo 璺緞锛岄伩鍏嶆彃浠舵牴鎹嚜韬伐浣滅洰褰曠寽娴嬪巻鍙蹭换鍔′綅缃€?
### M6 鈥?闈炴硶閰嶇疆鍙兘绐佺牬鍥為€€瑙勫垯锛岀敋鑷冲鑷?setup 鎶涢敊

**`opencode-plugin/src/config.js:30鈥?5`**

`Number(value)` 鎺ュ彈澶氱闈炴暟鍊?JSON 绫诲瀷锛屼笖杞崲杩囩▼鍙兘鎶涘紓甯搞€?
宸查€氳繃 Node 鍐呭瓨鐢ㄤ緥楠岃瘉锛?
| pollIntervalMs 杈撳叆 | 瀹為檯缁撴灉 | 棰勬湡 |
|---|---:|---:|
| `null` | 1000 | 10000 |
| `false` | 1000 | 10000 |
| `[]` | 1000 | 10000 |
| `{"toString":1}` | TypeError | 10000 |

`maxTasks` 鍏辩敤鐩稿悓鍑芥暟锛屼篃鍙楀奖鍝嶃€?
**鍙瘉浼垽鎹?*锛氫笂杩版墍鏈夊悎娉?JSON 杈撳叆鍧囦笉寰楁姏寮傚父锛岄潪娉曠被鍨嬪潎杩斿洖瀵瑰簲榛樿鍊笺€?
寤鸿鍏堥檺鍒惰緭鍏ョ被鍨嬶紝鍐嶅仛鏈夐檺鏁般€佸彇鏁村拰 clamp 鍒ゆ柇銆傛暟瀛楀瓧绗︿覆鏄惁鎺ュ彈搴旀槑纭害瀹氥€?
## OPTIONAL

| 缂栧彿 | 浣嶇疆 | 闂鍙婂彲璇佷吉鍒ゆ嵁 |
|---|---|---|
| O1 | `collector.js:89鈥?3` | mtime 鐩稿悓浣嗗唴瀹规敼鍙樹細姘镐箙鍛戒腑鏃х紦瀛樸€備慨鏀?running 涓?done 鍚庢仮澶嶅師 mtime锛屼笅涓€杞粛杩斿洖 running銆傚彲澧炲姞 size銆佹枃浠舵爣璇嗘垨鍛ㄦ湡鎬у己鍒跺埛鏂般€?|
| O2 | `view.js:39鈥?0`銆乣runner.py:488鈥?93` | `sortBy=created` 瀹為檯鎸?thread_id 瀛楀吀搴忔帓搴忋€傚厛鍒涘缓 `z-task`锛屽悗鍒涘缓 `a-task`锛岀粨鏋滀細鎸変换鍔″悕鍓嶇紑鎺掑簭銆傚缓璁褰曠嫭绔?created_at銆?|
| O3 | `attribution.js:13鈥?0` | 鏃犳潯浠跺皬鍐欒浆鎹細鍦ㄥ尯鍒嗗ぇ灏忓啓鐨勬枃浠剁郴缁熶笂璇垽銆俙samePath("/repo/A","/repo/a")` 褰撳墠涓?true锛屽彲鑳介€犳垚璺ㄩ」鐩樉绀恒€?|
| O4 | `store.js:26鈥?9` | 鏅€氬璞＄户鎵垮睘鎬у彲鑳藉共鎵版《鏌ユ壘銆傚凡楠岃瘉 `upsertTask({}, "constructor", "constructor", {})` 鎶涘嚭 `tasks.findIndex is not a function`銆傚缓璁娇鐢ㄨ嚜鏈夊睘鎬ф鏌ワ紝骞跺鍔犲紓甯歌緭鍏ユ祴璇曘€?|
| O5 | `scheduler.js:30鈥?4`銆乣index.tsx:121鈥?60` | `lastError` 鍙繚瀛樺湪闂寘涓紝鍏ュ彛娌℃湁娑堣垂銆備护 `setTasks` 杩炵画 reject锛屼晶鏍忎細鎸佺画澶卞幓鏇存柊涓旀病鏈夊彲瑙佽瘖鏂€傚缓璁檺棰戣褰曢敊璇€?|
| O6 | `index.tsx:153鈥?56` | 姣忚疆鍒犻櫎骞堕噸寤哄叏閮?draft 閿€傚嵆浣挎壂鎻忕粨鏋滃畬鍏ㄧ浉鍚屼粛鎵ц鍐欏叆銆傜敤 mock storage 缁熻杩炵画涓よ疆鏃犲彉鍖栨椂鐨勬寔涔呭寲娆℃暟锛屽缓璁浜岃疆涓洪浂銆?|
| O7 | `config.js:85` | `userHome ?? env.USERPROFILE ?? env.HOME` 鍏堥€夋嫨鍐嶆鏌ョ┖鐧姐€備紶鍏?`userHome=" "`銆佹湁鏁?`USERPROFILE` 鏃朵細璺宠繃鍚庤€咃紝鐩存帴鍥為€€ `homedir()`銆?|
| O8 | `opencode-plugin/tsconfig.json:2鈥?2`銆乣src/index.tsx:14鈥?5` | `strict` 涓嬫湭寮€鍚?`allowJs`锛屾湰鍦?JS 妯″潡缂哄皯澹版槑銆傚疄娴?`tsc -p opencode-plugin` 鍑虹幇 TS7016锛屽彟鏈変緷璧栫己澶卞拰闅愬紡 any銆傚缓璁ˉ榻愮被鍨嬫鏌ラ摼璺€?|
| O9 | `config.js:19`銆乣index.tsx:45鈥?06` | `defaultCollapsed` 宸叉帴鍙楅厤缃絾娌℃湁娓叉煋琛屼负銆傚垎鍒紶鍏?true/false锛屽綋鍓嶈緭鍑轰竴鑷淬€?|

## NOTES

### 1. 閰嶇疆杈圭晫

**`config.js:30鈥?5,80鈥?3`**

瀹炴祴浠ヤ笅琛屼负姝ｅ父锛?
- `1000.4 鈫?1000`
- `Infinity 鈫?10000`
- `NaN 鈫?10000`
- `"5000" 鈫?5000`锛屽綋鍓嶅厑璁告暟瀛楀瓧绗︿覆銆?- `options.home`銆乣BUGFIX_HOME`銆乣projectDir` 鐨勭┖鐧藉拰闈炲瓧绗︿覆鍊欓€変細琚烦杩囥€?
### 2. 绾鍥鹃殧绂?
**`view.js:61鈥?1`**

`taskGroups()` 鍙鍙栫洰鏍?session锛屾櫘閫氫細璇濅笉浼氳嚜琛岄亶鍘?`$project`銆俙awaiting_approval` 淇濈暀鍚堢悊锛屽畠浠嶉渶瑕佷汉宸ユ搷浣溿€?
鐩存帴浼犲叆 `maxTasks=0` 鏃讹紝杩斿洖绌?tasks銆佹纭?hidden 鏁伴噺锛屼笉鎶涘紓甯搞€傛甯搁厤缃矾寰勫凡闄愬埗鏈€灏忓€间负 1銆?
鐪熸鐨勯殧绂婚棶棰橀泦涓湪 M3 鍜?M4 鐨勫叆鍙ｉ泦鎴愰€昏緫銆?
### 3. 璋冨害鍣?
**`scheduler.js:24鈥?9`**

鍗曢淇濇姢鍦ㄨ皟鐢?tick 鍓嶈缃紝寮傚父鍚庨€氳繃 finally 閲婃斁銆傚悓姝ユ姏閿欏拰寮傛 reject 鍧囪兘鎭㈠杞銆?
`stop()` 鍚庡彲浠ラ噸鏂?`start()`銆傝嫢鏃?tick 灏氭湭缁撴潫锛岄噸鍚椂鐨勭珛鍗虫墽琛屼細琚崟椋炰繚鎶よ烦杩囷紝鍚庣画瀹氭椂鎵ц浠嶅彲鎭㈠銆?
`stop()` 涓嶅彇娑堟鍦ㄦ墽琛岀殑 tick銆傚彲鐢ㄥ欢杩?Promise 楠岃瘉 cleanup 鍚庢槸鍚︿粛鏈夊瓨鍌ㄥ啓鍏ャ€?
### 4. 缂撳瓨涓庡垹闄?
**`collector.js:69鈥?07`**

- mtime 鍥炴嫧涓旀暟鍊煎彂鐢熷彉鍖栦細閲嶆柊瑙ｆ瀽锛屽洜涓哄垽鏂娇鐢ㄤ弗鏍肩浉绛夈€?- stat 澶辫触鏃剁嚎绋嬩笉浼氳繘鍏?seen锛屾棫缂撳瓨灏嗗湪鏈疆娓呯悊锛屼笅杞彲閲嶆柊鍙戠幇锛屼笉浼氭案涔呮紡鎺夈€?- 鎹熷潖 JSON 浼氬垹闄ょ紦瀛橈紝涓嬩竴杞噸鏂拌鍙栥€?- 鏍圭洰褰曡鍙栧け璐ヤ細娓呯┖缂撳瓨骞惰繑鍥炵┖鏁扮粍銆傜粨鍚堝叆鍙ｇ殑 seen 娓呯悊锛岀灛鏃惰鍙栨晠闅滀細閫犳垚鏁翠釜渚ф爮鏆傛椂娓呯┖锛屽缓璁尯鍒嗘壂鎻忓け璐ュ拰鎴愬姛鎵弿鍒伴浂涓嚎绋嬨€?
### 5. SDK 濂戠害

**`index.tsx:110鈥?78`**

宸叉牳瀵规湰鏈虹紦瀛樼殑 `@opencode/plugin@2.6.6` 绫诲瀷澹版槑锛?
- `context.d.ts:11鈥?3` 鏀寔 `storage.store()` 杩斿洖 Store 鍜屽紓姝?draft mutation銆?- `context.d.ts:38鈥?1` 澹版槑 `session.list(): SessionInfo[]`銆乣root(sessionID): string`銆?- `context.d.ts:481,487` 鏀寔 slot 鍗歌浇鍑芥暟鍜屽彲閫?location銆?- `plugin.d.ts:3鈥?` 鏀寔 setup 杩斿洖 cleanup銆?
`??` 涓?`||` 鐨勭粍鍚堝凡鏈夋樉寮忔嫭鍙凤紝鏈彂鐜颁紭鍏堢骇閿欒銆傚叆鍙ｆ甯?cleanup 浼氬仠姝?timer 骞堕噴鏀?sidebar銆?
杩欎簺澹版槑鏀寔褰撳墠璋冪敤褰㈠紡锛屼絾鏃犳硶璇佹槑浼氳瘽鍒楄〃姣忚疆閮藉畬鏁达紝涔熸棤娉曟浛浠ｇ湡瀹?TUI 鍔犺浇楠岃瘉銆?
### 6. Python 鍏煎鎬?
**`runner.py:655鈥?57,691`銆乣state.py:36`**

鍙俊闈炵┖鏄惧紡鍙傛暟浼樺厛浜庣幆澧冨彉閲忋€俽esume 浠庡師鎸佷箙鍖?state 鍔犺浇锛屾病鏈夐噸鏂拌鍙栫幆澧冨彉閲忚鐩栧綊灞炪€傛柊澧?TypedDict 瀛楁涓哄彲閫夊瓧娈碉紝鏈彂鐜板繀椤诲崌绾?schema 鐨勭悊鐢便€?
寤鸿澧炶ˉ涓€娆¤法鐜 resume 娴嬭瘯锛屽苟瑕嗙洊 M1 鐨勬伓鎰忓悓鍚嶅瓧娈点€?
### 7. 娴嬭瘯璇佹嵁

**`opencode-plugin/test/plugin.test.js:104鈥?31`**

瀵硅薄韬唤鏂█鑳借瘉浼€滄瘡娆￠噸鏂版瀯寤哄苟杩斿洖鏂板璞♀€濈殑瀹炵幇锛屼絾涓嶈兘涓ユ牸璇佹槑瀹屽叏娌℃湁閲嶆柊璇诲彇鎴栬В鏋愬悗涓㈠純缁撴灉銆傝嫢闇€瑕佽瘉鏄?I/O 鐭矾锛屽簲澧炲姞璇诲彇娆℃暟鏂█銆?
鐜版湁缂撳瓨娴嬭瘯瑕嗙洊鍛戒腑銆乵time 鏇存柊鍜屽垹闄わ紝寤鸿琛ュ厖鎹熷潖鎭㈠銆乵time 鍥炴嫧銆佸悓鏃堕棿鎴虫浛鎹紝浠ュ強 M2鈥揗4 鐨勫畬鏁磋疆璇㈤泦鎴愭祴璇曘€?
---

**楠岃瘉鑼冨洿**锛氬叏绋嬪彧璇伙紝鏈慨鏀瑰伐浣滃尯銆傜嫭绔嬭繍琛?config銆乿iew銆乻cheduler銆乤ttribution 鍥涚粍娴嬭瘯锛?*19/19 閫氳繃**銆傚畬鏁?Python 249 椤瑰拰 Node 25 椤规部鐢ㄦ彁渚涚殑鍩虹嚎锛屾湭閲嶆柊鎵ц闇€瑕佷复鏃舵枃浠跺啓鍏ョ殑娴嬭瘯銆俆ypeScript 妫€鏌ユ湭閫氳繃锛岀湡瀹?TUI 鏈姞杞姐€?
**鏀捐鏉′欢**锛歁1鈥揗6 淇骞惰ˉ鍏呭搴斿洖褰掓祴璇曪紝灏ゅ叾瑕侀獙璇佸悓涓€绾跨▼鍦ㄨ繛缁疆璇€佸綊灞炲彉鍖栧拰杩囨湡娓呯悊鍚庣殑鍞竴鎬с€?
