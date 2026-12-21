import assert from "node:assert/strict";
import { mkdirSync, mkdtempSync, rmSync, statSync, utimesSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";

import { readThread, scanThreads, scanThreadsCached, taskFromState } from "../src/collector.js";
import { deriveStage } from "../src/collector.js";
import {
  allTasks,
  createStore,
  pruneStore,
  removeTask,
  sessionTasks,
  upsertTask,
} from "../src/store.js";

function task(threadID, updatedAt, extra = {}) {
  return { thread_id: threadID, status: "running", updated_at: updatedAt, ...extra };
}

test("upsert is pure and keyed by thread_id", () => {
  const empty = createStore();
  const one = upsertTask(empty, "s1", "a1", task("t1", "2026-12-20T00:00:00Z"));
  assert.deepEqual(empty, {}); // the input store is untouched
  const updated = upsertTask(
    one,
    "s1",
    "a1",
    task("t1", "2026-12-20T00:01:00Z", { status: "done" }),
  );
  assert.equal(updated.s1.a1.length, 1);
  assert.equal(updated.s1.a1[0].status, "done");
  assert.equal(one.s1.a1[0].status, "running");
});

test("sessions are isolated and tasks flatten newest first", () => {
  let store = createStore();
  store = upsertTask(store, "s1", "sub1", task("t1", "2026-12-20T00:00:00Z"));
  store = upsertTask(store, "s1", "sub1", task("t2", "2026-12-20T00:02:00Z"));
  store = upsertTask(store, "s2", "sub2", task("t3", "2026-12-20T00:01:00Z"));
  assert.deepEqual(Object.keys(sessionTasks(store, "s2")), ["sub2"]);
  assert.deepEqual(
    allTasks(store, "s1").map((item) => item.thread_id),
    ["t2", "t1"],
  );
  assert.equal(allTasks(store, "s2").length, 1);
  assert.deepEqual(allTasks(store, "unknown"), []);
  assert.deepEqual(sessionTasks(store, "unknown"), {});
});

test("remove drops empty buckets and is a no-op elsewhere", () => {
  const store = upsertTask(
    createStore(),
    "s1",
    "a1",
    task("t1", "2026-12-20T00:00:00Z"),
  );
  assert.deepEqual(removeTask(store, "s1", "a1", "t1"), {});
  assert.deepEqual(removeTask(store, "nope", "x", "y"), store);
});

test("prune removes stale tasks", () => {
  let store = createStore();
  store = upsertTask(store, "s1", "a1", task("old", "2026-12-19T00:00:00Z"));
  store = upsertTask(store, "s1", "a1", task("new", "2026-12-20T00:00:00Z"));
  const pruned = pruneStore(store, {
    maxAgeMs: 60 * 60 * 1000,
    now: Date.parse("2026-12-20T00:30:00Z"),
  });
  assert.deepEqual(
    allTasks(pruned, "s1").map((item) => item.thread_id),
    ["new"],
  );
});

test("collector reads threads from disk and skips corrupt state", (t) => {
  const home = mkdtempSync(join(tmpdir(), "bugfix-plugin-"));
  t.after(() => rmSync(home, { recursive: true, force: true }));
  const threads = join(home, ".bugfix-loop", "threads");
  mkdirSync(join(threads, "t1"), { recursive: true });
  mkdirSync(join(threads, "t2"), { recursive: true });
  writeFileSync(
    join(threads, "t1", "state.json"),
    JSON.stringify({
      thread_id: "t1",
      task_id: "demo",
      status: "awaiting_approval",
      attempts: 2,
      verify_ok: true,
      log: ["gate: waiting"],
    }),
  );
  writeFileSync(join(threads, "t2", "state.json"), "{not json");

  assert.equal(readThread(join(threads, "t2")), null);
  const tasks = scanThreads(home);
  assert.equal(tasks.length, 1);
  assert.equal(tasks[0].thread_id, "t1");
  assert.equal(tasks[0].status, "awaiting_approval");
  assert.equal(tasks[0].last_log, "gate: waiting");
  assert.equal(taskFromState(join(threads, "t1"), {}).status, "running");
  assert.equal(taskFromState(join(threads, "t1"), {}).stage, "running");
  assert.equal(
    taskFromState(join(threads, "t1"), { status: "done", phase: "finalize" }).stage,
    "done",
  );
});

test("deriveStage maps status and graph phase to one stage", () => {
  assert.equal(deriveStage({ status: "done", phase: "finalize" }), "done");
  assert.equal(deriveStage({ status: "completed" }), "done"); // terminal wins
  assert.equal(deriveStage({ status: "failed", phase: "escalate" }), "failed");
  assert.equal(
    deriveStage({ status: "awaiting_approval", phase: "gate" }),
    "awaiting_approval",
  );
  assert.equal(deriveStage({ status: "running", phase: "fix" }), "fix");
  assert.equal(deriveStage({ status: "running", phase: "verify" }), "verify");
  assert.equal(deriveStage({ status: "running", phase: "review" }), "review");
  assert.equal(deriveStage({ status: "running", phase: "entry" }), "intake");
  assert.equal(deriveStage({ status: "running", phase: "gate" }), "gate");
  assert.equal(deriveStage({ status: "running", phase: "unknown-node" }), "running");
  assert.equal(deriveStage({}), "running");
});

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

  // Same mtime but a different size also invalidates (rev22 O1): mtime alone
  // could hide a same-timestamp rewrite.
  const stats = statSync(file);
  cache.set(threadDir, {
    mtime: stats.mtimeMs,
    size: stats.size + 1,
    task: { thread_id: "t1", status: "stale" },
  });
  assert.equal(scanThreadsCached(home, cache)[0].status, "done");

  // Deleted threads leave the cache.
  rmSync(threadDir, { recursive: true, force: true });
  assert.deepEqual(scanThreadsCached(home, cache), []);
  assert.equal(cache.size, 0);
});
