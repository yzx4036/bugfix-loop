/**
 * Pure view model for the sidebar (issue #25): store + options -> groups.
 *
 * Rendering stays in the TUI layer; everything here is testable without a TUI.
 */

import { samePath } from "./attribution.js";
import { PROJECT_SESSION } from "./store.js";

/**
 * @typedef {{
 *   thread_id: string, task_id: string, status: string, stage: string,
 *   phase: string, attempts: number, verify_ok: boolean, category: string,
 *   last_log: string, thread_dir: string, updated_at: string,
 *   session_id: string, repo: string, project_dir: string
 * }} BugfixTask
 */
/**
 * @typedef {{
 *   id: string, label: string, isSelf: boolean,
 *   tasks: BugfixTask[], hidden: number, count: number, collapsed?: boolean
 * }} TaskGroup
 */
/**
 * @typedef {{ groups: TaskGroup[], total: number }} TaskView
 */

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
 * @returns {TaskView}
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
  for (const [key, items] of Object.entries(bucket)) {
    if (!samePath(key, projectDir) || !Array.isArray(items)) {
      continue;
    }
    for (const task of items) {
      // The bucket key and the task itself must agree (rev25 M1): a thread
      // whose project_dir points elsewhere is not this project's.
      if (samePath(task.project_dir || task.repo, projectDir)) {
        tasks.push(task);
      }
    }
  }
  return tasks;
}

/**
 * The view one session's sidebar shows: its root bucket plus -- only in a root
 * session -- the project bucket of this directory. Sidebar and selector share
 * it so the selection can never reach a row the sidebar hides (rev25 M2).
 *
 * @param {Record<string, Record<string, object[]>>} store
 * @param {{ sessionID: string, root: string, projectDir: string,
 *           options: ReturnType<import("./config.js").normalizeOptions> }} input
 * @returns {TaskView}
 */
export function sessionView(store, input) {
  const { sessionID, root, projectDir, options } = input;
  return mergeProjectView(
    taskGroups(store, root, options),
    root === sessionID ? projectTasks(store, projectDir) : [],
    options,
    root,
  );
}

/**
 * Flatten a view into display order (what the selector walks).
 *
 * @param {TaskView} model
 * @returns {Array<{ groupID: string, task: BugfixTask }>}
 */
export function visibleTasks(model) {
  return model.groups.flatMap((group) =>
    group.tasks.map((task) => ({ groupID: group.id, task })),
  );
}

/**
 * Move the selection by `delta` over the flattened view (wraps around).
 * Returns the selected thread id, or null when there is nothing to select.
 *
 * @param {Array<{ groupID: string, task: BugfixTask }>} items
 * @param {string | null} selected
 * @param {number} delta
 */
export function moveSelection(items, selected, delta) {
  if (!items.length) {
    return null;
  }
  const index = items.findIndex((item) => item.task.thread_id === selected);
  if (index < 0) {
    return items[delta >= 0 ? 0 : items.length - 1].task.thread_id;
  }
  return items[(index + delta + items.length) % items.length].task.thread_id;
}

/**
 * Hide the tasks of collapsed groups (their headers stay visible). The
 * selector walks this result too, so a collapsed row can never be selected.
 *
 * @param {TaskView} model
 * @param {Record<string, boolean>} collapsed explicit per-group overrides
 * @param {boolean} defaultCollapsed applied to groups without an override
 * @returns {TaskView}
 */
export function applyCollapsed(model, collapsed, defaultCollapsed) {
  const isCollapsed = (id) => collapsed[id] ?? defaultCollapsed;
  return {
    groups: model.groups.map((group) =>
      isCollapsed(group.id)
        ? { ...group, tasks: [], hidden: group.count, collapsed: true }
        : { ...group, collapsed: false },
    ),
    total: model.total,
  };
}

/**
 * Merge project-bucket tasks into a session's view under the same rules as
 * normal groups (hideSettled / sortBy / maxTasks) -- review rev22, M4.
 *
 * @param {TaskView} model
 * @param {object[]} extra
 * @param {ReturnType<import("./config.js").normalizeOptions>} options
 * @param {string} sessionID
 * @returns {TaskView}
 */
export function mergeProjectView(model, extra, options, sessionID) {
  const visible = extra.filter(
    (task) => !options.hideSettled || !SETTLED_SET.has(task.status),
  );
  if (!visible.length) {
    return model;
  }
  const sorted = sortTasks(visible, options.sortBy);
  const max = options.maxTasks;
  const groups = model.groups.map((group) =>
    group.isSelf
      ? (() => {
          // Merge both sources first, then sort and truncate together, so a
          // project task can never outrank a session task (rev23 M4).
          const combined = sortTasks([...sorted, ...group.tasks], options.sortBy);
          return {
            ...group,
            tasks: combined.slice(0, max),
            hidden: Math.max(0, group.count + sorted.length - max),
            count: group.count + sorted.length,
          };
        })()
      : group,
  );
  if (!groups.some((group) => group.isSelf)) {
    groups.unshift({
      id: sessionID,
      label: "this session",
      isSelf: true,
      tasks: sorted.slice(0, max),
      hidden: Math.max(0, sorted.length - max),
      count: sorted.length,
    });
  }
  return { groups, total: model.total + sorted.length };
}
