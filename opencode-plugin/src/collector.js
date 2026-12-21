/**
 * Read bugfix-loop thread state from disk (issue #25).
 *
 * bugfix-loop persists each thread atomically under
 * <home>/.bugfix-loop/threads/<thread_id>/state.json (os.replace), so a
 * reader never sees a half-written file.
 */

import { readFileSync, readdirSync, statSync } from "node:fs";
import { join } from "node:path";

/** Bugfix-loop graph nodes -> display stage (see graph.py). */
const PHASE_STAGES = Object.freeze({
  entry: "intake",
  intake: "intake",
  classify: "classify",
  locate: "locate",
  repro: "repro",
  fix: "fix",
  verify: "verify",
  review: "review",
  gate: "gate",
  finalize: "finalize",
  escalate: "escalate",
});

/**
 * One display stage for a thread: terminal states win, otherwise the current
 * graph node decides. Unknown nodes fall back to "running".
 *
 * Stages: intake | classify | locate | repro | fix | verify | review | gate |
 *         finalize | escalate | running | awaiting_approval | done | failed
 */
export function deriveStage(state) {
  const status = String(state?.status ?? "running");
  if (status === "done" || status === "completed") {
    return "done";
  }
  if (status === "failed") {
    return "failed";
  }
  if (status === "awaiting_approval") {
    return "awaiting_approval";
  }
  return PHASE_STAGES[String(state?.phase ?? "")] ?? "running";
}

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
    stage: deriveStage(state),
    phase: String(state.phase ?? ""),
    attempts: Number(state.attempts ?? 0),
    verify_ok: Boolean(state.verify_ok),
    category: String(state.category ?? ""),
    last_log: log.length ? String(log[log.length - 1]) : "",
    thread_dir: String(threadDir),
    updated_at: updatedAt,
    session_id: String(state.session_id ?? ""),
    repo: String(state.repo ?? ""),
    project_dir: String(state.project_dir ?? ""),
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
 * Like scanThreads, but re-parses a thread only when its state.json mtime and
 * size are unchanged (issue #25, T5). `cache` is a Map<threadDir,
 * {mtime, size, task}> owned by the caller and kept across polls; entries of
 * deleted threads are dropped.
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
    let size;
    try {
      const stats = statSync(join(threadDir, "state.json"));
      mtime = stats.mtimeMs;
      size = stats.size;
    } catch {
      continue; // no state.json yet (or unreadable): nothing to show
    }
    seen.add(threadDir);
    const cached = cache.get(threadDir);
    if (cached && cached.mtime === mtime && cached.size === size) {
      tasks.push(cached.task);
      continue;
    }
    const task = readThread(threadDir);
    if (task) {
      cache.set(threadDir, { mtime, size, task });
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
