import assert from "node:assert/strict";
import test from "node:test";

import { normalizeOptions } from "../src/config.js";
import { PROJECT_SESSION, createStore, removeTask, upsertTask } from "../src/store.js";
import {
  SETTLED,
  applyCollapsed,
  mergeProjectView,
  moveSelection,
  projectTasks,
  sessionView,
  statusRank,
  taskGroups,
  visibleTasks,
} from "../src/view.js";

function task(threadID, updatedAt, extra = {}) {
  return { thread_id: threadID, status: "running", updated_at: updatedAt, ...extra };
}

function seeded() {
  let store = createStore();
  store = upsertTask(store, "s1", "s1", task("own", "2026-12-20T00:00:00Z"));
  store = upsertTask(store, "s1", "sub1", task("a", "2026-12-20T00:02:00Z"));
  store = upsertTask(
    store,
    "s1",
    "sub1",
    task("b", "2026-12-20T00:03:00Z", { status: "awaiting_approval" }),
  );
  store = upsertTask(
    store,
    "s1",
    "sub1",
    task("c", "2026-12-20T00:04:00Z", { status: "done" }),
  );
  store = upsertTask(store, "s2", "sub2", task("other", "2026-12-20T00:01:00Z"));
  return store;
}

test("groups are isolated per session", () => {
  const options = normalizeOptions({});
  const one = taskGroups(seeded(), "s1", options);
  assert.deepEqual(one.groups.map((g) => g.id), ["s1", "sub1"]); // self first
  assert.equal(one.total, 4);
  const two = taskGroups(seeded(), "s2", options);
  assert.deepEqual(two.groups.map((g) => g.id), ["sub2"]);
  assert.equal(two.total, 1);
  assert.deepEqual(taskGroups(seeded(), "unknown", options), { groups: [], total: 0 });
});

test("hideSettled drops settled tasks but keeps the approval gate", () => {
  const options = normalizeOptions({ hideSettled: true });
  const { groups } = taskGroups(seeded(), "s1", options);
  const sub = groups.find((g) => g.id === "sub1");
  assert.deepEqual(sub.tasks.map((t) => t.thread_id), ["b", "a"]);
  assert.ok(SETTLED.includes("done"));
  assert.ok(!SETTLED.includes("awaiting_approval"));
});

test("showSubagents=false keeps only the session's own bucket", () => {
  const options = normalizeOptions({ showSubagents: false });
  const { groups, total } = taskGroups(seeded(), "s1", options);
  assert.deepEqual(groups.map((g) => g.id), ["s1"]);
  assert.equal(total, 1);
});

test("maxTasks truncates and counts the hidden remainder", () => {
  const options = normalizeOptions({ maxTasks: 2 });
  const { groups } = taskGroups(seeded(), "s1", options);
  const sub = groups.find((g) => g.id === "sub1");
  assert.equal(sub.tasks.length, 2);
  assert.equal(sub.hidden, 1);
  assert.equal(sub.count, 3);
});

test("sortBy status puts the human gate first", () => {
  const options = normalizeOptions({ sortBy: "status" });
  const { groups } = taskGroups(seeded(), "s1", options);
  const sub = groups.find((g) => g.id === "sub1");
  assert.equal(sub.tasks[0].thread_id, "b");
  assert.ok(statusRank("awaiting_approval") < statusRank("running"));
  assert.ok(statusRank("running") < statusRank("done"));
  assert.equal(statusRank("weird"), 2);
});

test("empty buckets are skipped", () => {
  const store = { s1: { sub1: [] } };
  assert.deepEqual(taskGroups(store, "s1", normalizeOptions({})), {
    groups: [],
    total: 0,
  });
});

test("project tasks merge into the sidebar only for the matching repo", () => {
  const options = normalizeOptions({});
  let store = createStore();
  store = upsertTask(
    store,
    PROJECT_SESSION,
    "E:\\Proj\\Demo",
    task("p1", "2026-12-20T00:00:00Z", { project_dir: "E:\\Proj\\Demo" }),
  );
  store = upsertTask(
    store,
    PROJECT_SESSION,
    "E:/elsewhere",
    task("p2", "2026-12-20T00:00:00Z", { project_dir: "E:/elsewhere" }),
  );
  assert.deepEqual(
    projectTasks(store, "e:/proj/demo/").map((t) => t.thread_id),
    ["p1"],
  );
  assert.deepEqual(projectTasks(store, ""), []);
  // the pseudo session never leaks into a normal session's groups
  assert.deepEqual(taskGroups(store, "s1", options), { groups: [], total: 0 });
});

test("merged project tasks obey hideSettled, sortBy and maxTasks", () => {
  const options = normalizeOptions({ maxTasks: 2, sortBy: "status", hideSettled: true });
  const model = taskGroups(seeded(), "s1", options);
  const extra = [
    task("p-done", "2026-12-20T05:00:00Z", { status: "done" }),
    task("p-running", "2026-12-20T01:00:00Z", { status: "running" }),
    task("p-gate", "2026-12-20T02:00:00Z", { status: "awaiting_approval" }),
  ];
  const merged = mergeProjectView(model, extra, options, "s1");
  const self = merged.groups.find((group) => group.isSelf);
  assert.equal(self.tasks.length, 2); // maxTasks applies
  assert.equal(self.tasks[0].thread_id, "p-gate"); // status sort, gate first
  assert.ok(!self.tasks.some((t) => t.thread_id === "p-done")); // settled hidden
  assert.equal(merged.total, model.total + 2);

  // an empty/self-only merge leaves the model untouched
  assert.equal(mergeProjectView(model, [], options, "s1"), model);
  const settledOnly = mergeProjectView(model, [task("x", "2026-12-20T00:00:00Z", { status: "done" })], options, "s1");
  assert.equal(settledOnly, model);
});

test("a project task cannot outrank a session task when truncating", () => {
  // rev23 M4 counterexample: maxTasks=1, session has the human gate.
  const options = normalizeOptions({ maxTasks: 1, sortBy: "status" });
  let store = createStore();
  store = upsertTask(
    store,
    "s1",
    "s1",
    task("gate", "2026-12-20T00:00:00Z", { status: "awaiting_approval" }),
  );
  const model = taskGroups(store, "s1", options);
  const merged = mergeProjectView(
    model,
    [task("running", "2026-12-20T05:00:00Z", { status: "running" })],
    options,
    "s1",
  );
  const self = merged.groups.find((group) => group.isSelf);
  assert.deepEqual(self.tasks.map((t) => t.thread_id), ["gate"]);
});

test("upsert is safe for names inherited from Object.prototype", () => {
  const store = upsertTask({}, "constructor", "constructor", task("t1", "2026-12-20T00:00:00Z"));
  assert.equal(store.constructor.constructor.length, 1);
  assert.deepEqual(removeTask(store, "constructor", "constructor", "t1"), {});
  assert.deepEqual(removeTask({}, "toString", "valueOf", "x"), {});
});

test("applyCollapsed hides tasks of collapsed groups", () => {
  const options = normalizeOptions({});
  let store = createStore();
  store = upsertTask(store, "s1", "s1", task("own", "2026-12-20T00:03:00Z"));
  store = upsertTask(store, "s1", "sub1", task("a", "2026-12-20T00:02:00Z"));
  const model = taskGroups(store, "s1", options);

  const collapsed = applyCollapsed(model, { s1: true }, false);
  const self = collapsed.groups.find((g) => g.id === "s1");
  assert.equal(self.tasks.length, 0);
  assert.equal(self.hidden, 1);
  assert.equal(self.collapsed, true);
  assert.deepEqual(
    visibleTasks(collapsed).map((i) => i.task.thread_id),
    ["a"],
  );

  // defaultCollapsed applies without an override, an override wins over it
  assert.equal(visibleTasks(applyCollapsed(model, {}, true)).length, 0);
  assert.deepEqual(
    visibleTasks(applyCollapsed(model, { s1: false }, true)).map((i) => i.task.thread_id),
    ["own"],
  );
});

test("visibleTasks flattens in display order and selection wraps", () => {
  const options = normalizeOptions({ maxTasks: 2 });
  let store = createStore();
  store = upsertTask(store, "s1", "s1", task("own", "2026-12-20T00:03:00Z"));
  store = upsertTask(store, "s1", "sub1", task("a", "2026-12-20T00:02:00Z"));
  store = upsertTask(store, "s1", "sub1", task("b", "2026-12-20T00:01:00Z"));
  const items = visibleTasks(taskGroups(store, "s1", options));
  // maxTasks caps each group, not the flattened list
  assert.deepEqual(items.map((item) => item.task.thread_id), ["own", "a", "b"]);
  assert.equal(moveSelection(items, null, 1), "own");
  assert.equal(moveSelection(items, "b", 1), "own"); // wraps forward
  assert.equal(moveSelection(items, "own", -1), "b"); // wraps backward
  assert.equal(moveSelection(items, null, -1), "b");
  assert.equal(moveSelection([], "x", 1), null);
});

test("a task whose own path disagrees with its bucket is excluded", () => {
  let store = createStore();
  store = upsertTask(
    store,
    PROJECT_SESSION,
    "E:/A",
    task("good", "2026-12-20T00:00:00Z", { project_dir: "E:/A" }),
  );
  store = upsertTask(
    store,
    PROJECT_SESSION,
    "E:/A",
    task("bad", "2026-12-20T00:00:00Z", { project_dir: "E:/B" }),
  );
  assert.deepEqual(
    projectTasks(store, "E:/A").map((t) => t.thread_id),
    ["good"],
  );
});

test("sessionView isolates sessions and hides the project bucket from subagents", () => {
  const options = normalizeOptions({});
  let store = createStore();
  store = upsertTask(store, "root1", "root1", task("own", "2026-12-20T00:00:00Z"));
  store = upsertTask(store, "root2", "root2", task("other", "2026-12-20T00:00:00Z"));
  store = upsertTask(
    store,
    PROJECT_SESSION,
    "E:/proj",
    task("project", "2026-12-20T00:00:00Z", { project_dir: "E:/proj" }),
  );
  const base = { projectDir: "E:/proj", options };
  const flatten = (model) =>
    model.groups.flatMap((g) => g.tasks.map((t) => t.thread_id)).sort();

  assert.deepEqual(flatten(sessionView(store, { ...base, sessionID: "root1", root: "root1" })), [
    "own",
    "project",
  ]);
  // another root of the same project sees its own thread + the project bucket
  // (project threads are project-level, not claimed by one session)
  assert.deepEqual(flatten(sessionView(store, { ...base, sessionID: "root2", root: "root2" })), [
    "other",
    "project",
  ]);
  // a subagent sees its family's threads but never the project bucket
  assert.deepEqual(flatten(sessionView(store, { ...base, sessionID: "sub1", root: "root1" })), [
    "own",
  ]);
});
