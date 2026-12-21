import assert from "node:assert/strict";
import test from "node:test";

import { createPoller } from "../src/scheduler.js";

function fakeTimers() {
  const timers = new Map();
  let nextID = 1;
  const unrefCalls = [];
  return {
    timers,
    unrefCalls,
    setIntervalFn(fn, ms) {
      const id = nextID++;
      const handle = { id, unref: () => unrefCalls.push(id) };
      timers.set(id, { fn, ms, handle });
      return handle;
    },
    clearIntervalFn(handle) {
      timers.delete(handle.id);
    },
  };
}

test("start ticks immediately, once, and unrefs the timer", () => {
  const fake = fakeTimers();
  const ticks = [];
  const poller = createPoller({
    intervalMs: 10_000,
    tick: () => ticks.push(Date.now()),
    ...fake,
  });
  poller.start();
  poller.start(); // idempotent
  assert.equal(ticks.length, 1);
  assert.equal(fake.timers.size, 1);
  assert.deepEqual(fake.unrefCalls, [1]);
  assert.equal([...fake.timers.values()][0].ms, 10_000);
});

test("single flight: a slow tick blocks overlapping runs", async () => {
  const fake = fakeTimers();
  let release;
  const gate = new Promise((resolve) => {
    release = resolve;
  });
  let calls = 0;
  const poller = createPoller({
    intervalMs: 1_000,
    tick: () => {
      calls += 1;
      return gate;
    },
    ...fake,
  });
  poller.start();
  await poller.trigger(); // still pending: must not start a second run
  assert.equal(calls, 1);
  release();
  await gate;
  await poller.trigger();
  assert.equal(calls, 2);
});

test("a failing tick is recorded but polling continues", async () => {
  const fake = fakeTimers();
  let calls = 0;
  const poller = createPoller({
    intervalMs: 1_000,
    tick: () => {
      calls += 1;
      if (calls === 1) {
        throw new Error("boom");
      }
    },
    ...fake,
  });
  poller.start();
  await new Promise((resolve) => setImmediate(resolve));
  assert.equal(poller.lastError?.message, "boom");
  await poller.trigger();
  assert.equal(calls, 2);
  assert.equal(poller.lastError, null);
});

test("stop clears the timer", () => {
  const fake = fakeTimers();
  const poller = createPoller({ intervalMs: 1_000, tick: () => {}, ...fake });
  poller.start();
  assert.equal(poller.active, true);
  poller.stop();
  assert.equal(poller.active, false);
  assert.equal(fake.timers.size, 0);
  poller.stop(); // no-op
});
