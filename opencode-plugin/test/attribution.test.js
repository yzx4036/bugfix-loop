import assert from "node:assert/strict";
import test from "node:test";

import { attributeTask, samePath } from "../src/attribution.js";

const sessions = [{ id: "root1" }, { id: "sub1" }];
const rootOf = (id) => (id === "sub1" ? "root1" : id);

test("a recorded session maps to its root", () => {
  assert.deepEqual(
    attributeTask({ session_id: "sub1" }, { sessions, rootOf }),
    { sessionID: "root1", subagentID: "sub1", via: "recorded" },
  );
  assert.deepEqual(attributeTask({ session_id: "root1" }, { sessions, rootOf }), {
    sessionID: "root1",
    subagentID: "root1",
    via: "recorded",
  });
});

test("an unknown recorded session is its own root", () => {
  assert.deepEqual(attributeTask({ session_id: "gone" }, { sessions, rootOf }), {
    sessionID: "gone",
    subagentID: "gone",
    via: "recorded",
  });
});

test("unrecorded threads have no recorded owner", () => {
  assert.equal(attributeTask({ repo: "E:/x" }), null);
  assert.equal(attributeTask({}), null);
  assert.equal(attributeTask({ session_id: "  " }, { sessions, rootOf }), null);
});

test("samePath normalizes separators, case and trailing slashes", () => {
  assert.equal(samePath("", ""), false);
  assert.equal(samePath("E:/a", "E:/a/"), true);
  assert.equal(samePath("E:\\A", "e:/a"), true);
  assert.equal(samePath("E:/a", "E:/b"), false);
});
