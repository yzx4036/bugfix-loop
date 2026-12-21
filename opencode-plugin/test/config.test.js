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
    // only real numbers are accepted (rev22 M6): no Number() coercion
    [{ pollIntervalMs: "5000" }, { pollIntervalMs: DEFAULTS.pollIntervalMs }],
    [{ pollIntervalMs: null }, { pollIntervalMs: DEFAULTS.pollIntervalMs }],
    [{ pollIntervalMs: false }, { pollIntervalMs: DEFAULTS.pollIntervalMs }],
    [{ pollIntervalMs: [] }, { pollIntervalMs: DEFAULTS.pollIntervalMs }],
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
  // hostile objects must not throw either
  assert.equal(
    normalizeOptions({ pollIntervalMs: { toString: 1 } }).pollIntervalMs,
    DEFAULTS.pollIntervalMs,
  );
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
  // a blank userHome must not shadow USERPROFILE (rev22 O7)
  assert.equal(
    resolveHome(options, {
      env: { USERPROFILE: "E:/profile" },
      userHome: " ",
    }),
    "E:/profile",
  );
  // blank values are skipped, not returned
  assert.equal(
    resolveHome(options, { env: { BUGFIX_HOME: "  " }, projectDir: "E:/project" }),
    "E:/project",
  );
});
