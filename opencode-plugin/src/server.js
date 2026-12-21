/**
 * Server-side entry for the bugfix-loop plugin (issue #25).
 *
 * The status sidebar is a TUI-only feature: this entry exists so OpenCode's
 * server loader has a JSX-free module to load (the TUI entry lives in
 * `index.tsx` and is exported as `./tui`).
 */
import { Plugin } from "@opencode/plugin";

export default Plugin.define({
  id: "bugfix-loop",
  setup() {},
});
