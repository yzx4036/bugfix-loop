"""#30 P2: the versioned shared blackboard."""

from __future__ import annotations

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop.state import (  # noqa: E402
    MAX_SHARED_HISTORY,
    MAX_SHARED_PATCH_BYTES,
    merge_shared,
    replay_shared,
)


class SharedBoardTests(unittest.TestCase):
    def test_patches_merge_and_version(self):
        board = merge_shared(None, {"node": "locate", "values": {"suspect": "a.py"}})
        self.assertEqual(board["version"], 1)
        self.assertEqual(board["values"], {"suspect": "a.py"})
        board = merge_shared(board, {"node": "fix", "values": {"suspect": "b.py", "n": 1}})
        self.assertEqual(board["version"], 2)
        self.assertEqual(board["values"], {"suspect": "b.py", "n": 1})
        self.assertEqual([e["node"] for e in board["history"]], ["locate", "fix"])

    def test_replay_rebuilds_any_version(self):
        board = merge_shared(None, {"node": "a", "values": {"x": 1}})
        board = merge_shared(board, {"node": "b", "values": {"x": 2, "y": 3}})
        self.assertEqual(replay_shared(board), {"x": 2, "y": 3})
        self.assertEqual(replay_shared(board, version=1), {"x": 1})
        self.assertEqual(replay_shared(board, version=0), {})

    def test_empty_patch_is_a_no_op(self):
        board = merge_shared(None, {"values": {"x": 1}})
        same = merge_shared(board, {"values": {}})
        self.assertEqual(same, board)
        self.assertEqual(merge_shared(None, None), {"version": 0, "values": {}, "history": []})

    def test_oversized_patch_is_rejected(self):
        big = {"blob": "x" * (MAX_SHARED_PATCH_BYTES + 1)}
        with self.assertRaises(ValueError) as ctx:
            merge_shared(None, {"values": big})
        self.assertIn("too large", str(ctx.exception))
        # exactly at the limit is accepted
        edge = {"blob": "x" * (MAX_SHARED_PATCH_BYTES - len('{"blob": ""}'))}
        self.assertEqual(merge_shared(None, {"values": edge})["version"], 1)

    def test_history_is_bounded_but_values_are_not_lost(self):
        board = {"version": 0, "values": {}, "history": []}
        for index in range(MAX_SHARED_HISTORY + 10):
            board = merge_shared(board, {"node": f"n{index}", "values": {f"k{index}": index}})
        self.assertEqual(len(board["history"]), MAX_SHARED_HISTORY)
        self.assertEqual(board["version"], MAX_SHARED_HISTORY + 10)
        self.assertEqual(board["values"][f"k{MAX_SHARED_HISTORY + 9}"], MAX_SHARED_HISTORY + 9)
        # the dropped prefix is folded into one baseline entry
        self.assertEqual(board["history"][0]["node"], "baseline")

    def test_truncated_history_stays_replayable(self):
        board = {"version": 0, "values": {}, "history": []}
        for index in range(MAX_SHARED_HISTORY + 3):
            board = merge_shared(board, {"node": f"n{index}", "values": {f"k{index}": index}})
        self.assertEqual(replay_shared(board), board["values"])
        earliest = board["history"][0]["seq"]
        self.assertEqual(replay_shared(board, version=earliest), board["history"][0]["patch"])
        with self.assertRaises(ValueError):
            replay_shared(board, version=earliest - 1)


if __name__ == "__main__":
    unittest.main()
