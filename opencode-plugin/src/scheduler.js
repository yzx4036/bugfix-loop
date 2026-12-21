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
