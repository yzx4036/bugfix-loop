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

/** Round to an integer and clamp; only real numbers are accepted. */
function clampInt(value, min, max, fallback) {
  if (typeof value !== "number" || !Number.isFinite(value)) {
    return fallback; // strings, null, booleans, arrays, objects: use the default
  }
  return Math.min(max, Math.max(min, Math.round(value)));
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
    userHome,
    env.USERPROFILE,
    env.HOME,
  ]) {
    const value = typeof candidate === "string" ? candidate.trim() : "";
    if (value) {
      return value;
    }
  }
  return homedir();
}
