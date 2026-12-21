/**
 * Which session/subagent bucket a bugfix-loop task belongs to (issue #25, T6).
 *
 * This only resolves the *recorded* owner of a thread (a `session_id` written
 * by `bugfix-loop run`, mapped to its root session). Isolation is a rendering
 * concern: the sidebar reads exactly the current session's root bucket, and
 * the project bucket is merged only in a root session -- so another session's
 * threads can never appear, even though the store is shared.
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
 * @param {{ session_id?: string }} task
 * @param {{ sessions?: Array<{ id: string }>,
 *           rootOf?: (sessionID: string) => string }} [context]
 * @returns {{ sessionID: string, subagentID: string, via: "recorded" } | null}
 */
export function attributeTask(task, context = {}) {
  const { sessions = [], rootOf } = context;
  const recorded = String(task?.session_id ?? "").trim();
  if (!recorded) {
    return null; // unrecorded threads live in the project bucket
  }
  const known = sessions.some((session) => session.id === recorded);
  const root = known && rootOf ? rootOf(recorded) : recorded;
  return { sessionID: root, subagentID: recorded, via: "recorded" };
}
