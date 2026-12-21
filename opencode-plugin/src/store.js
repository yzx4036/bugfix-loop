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
  const session = Object.hasOwn(store, sessionID) ? store[sessionID] : {};
  const tasks = Object.hasOwn(session, subagentID) ? session[subagentID] : [];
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
  const session = Object.hasOwn(store, sessionID) ? store[sessionID] : undefined;
  if (!session || !Object.hasOwn(session, subagentID)) {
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
