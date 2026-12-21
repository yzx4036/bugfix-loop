"""#30 P3: the LLM-driven investigate tool loop."""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import tool_agent  # noqa: E402
from bugfix_loop.probe import DebugAdapter  # noqa: E402


class ScriptedLLM:
    """Returns scripted raw replies and counts calls."""

    def __init__(self, replies):
        self.replies = list(replies)
        self.calls = 0
        self.prompts = []

    def complete(self, system, user, *, json_mode=False):
        reply = self.replies[min(self.calls, len(self.replies) - 1)]
        self.calls += 1
        self.prompts.append(user)
        return reply


class FakeAdapter(DebugAdapter):
    name = "fake"

    def __init__(self):
        self.started = None
        self.stopped = False

    def start(self, *, target):
        self.started = target

    def set_breakpoint(self, **kwargs):
        self.breakpoint = kwargs

    def continue_(self):
        return {"reason": "breakpoint"}

    def get_stack(self):
        return [{"frame_id": 1, "name": "score", "file": "src/compute.py", "line": 4}]

    def get_scopes(self, frame_id):
        return [{"name": "local", "variables_reference": 7}]

    def get_variables(self, reference):
        return [{"name": "records", "type": "list", "value": "[]"}]

    def stop(self):
        self.stopped = True


class ParseChoiceTests(unittest.TestCase):
    def test_plain_json(self):
        choice = tool_agent.parse_choice('{"tool": "grep", "arguments": {"pattern": "x"}}')
        self.assertEqual(choice.tool, "grep")
        self.assertEqual(choice.arguments, {"pattern": "x"})

    def test_fenced_json(self):
        choice = tool_agent.parse_choice('```json\n{"tool": null, "content": "done"}\n```')
        self.assertIsNone(choice.tool)
        self.assertEqual(choice.content, "done")

    def test_garbage_becomes_a_final_answer(self):
        choice = tool_agent.parse_choice("I could not decide")
        self.assertIsNone(choice.tool)
        self.assertEqual(choice.content, "I could not decide")

    def test_json_inside_prose_is_not_a_decision(self):
        # rev36 M2: only a whole-text JSON object is a decision.
        choice = tool_agent.parse_choice('Prose [{"tool":"probe","arguments":[]}] end')
        self.assertIsNone(choice.tool)
        self.assertIn("Prose", choice.content)

    def test_unclosed_fence_is_not_a_decision(self):
        # rev37 M2: a fence must be paired.
        choice = tool_agent.parse_choice('```json\n{"tool":"probe"}')
        self.assertIsNone(choice.tool)

    def test_bad_arguments_are_dropped(self):
        choice = tool_agent.parse_choice('{"tool": "grep", "arguments": [1]}')
        self.assertEqual(choice.arguments, {})


class ToolTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        (self.root / "src").mkdir()
        (self.root / "src" / "compute.py").write_text(
            "def score(records):\n    return records[0]\n", encoding="utf-8"
        )
        self.state = {
            "repo": str(self.root),
            "artifacts_dir": str(self.root / "thread"),
        }

    def tearDown(self):
        self._tmp.cleanup()

    def test_grep_and_read_file(self):
        registry = tool_agent.build_investigation_tools(self.state)
        hits = registry.get("grep").executor({"pattern": "def score"})
        self.assertEqual(hits[0]["file"], "src/compute.py")
        snippet = registry.get("read_file").executor({"path": "src/compute.py", "line": 2})
        self.assertIn("records[0]", snippet)
        with self.assertRaises(ValueError):
            registry.get("read_file").executor({"path": "../escape"})

    def test_probe_archives_the_dump(self):
        adapter = FakeAdapter()
        registry = tool_agent.build_investigation_tools(
            self.state, adapter_factory=lambda name: adapter
        )
        summary = registry.get("probe").executor({"adapter": "fake", "file": "src/compute.py", "line": 4})
        self.assertIn("score", summary)
        self.assertTrue(adapter.stopped)
        dumps = list((self.root / "thread" / "artifacts" / "debug").glob("*.json"))
        self.assertEqual(len(dumps), 1)

    def test_probe_stops_even_when_start_fails(self):
        class BrokenStart(FakeAdapter):
            def start(self, *, target):
                raise RuntimeError("cannot start")

        adapter = BrokenStart()
        registry = tool_agent.build_investigation_tools(
            self.state, adapter_factory=lambda name: adapter
        )
        with self.assertRaises(RuntimeError):
            registry.get("probe").executor({"adapter": "fake"})
        self.assertTrue(adapter.stopped)  # rev36 M1: cleanup runs anyway


class InvestigateNodeTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        (self.root / "src").mkdir()
        (self.root / "src" / "compute.py").write_text(
            "def score(records):\n    return records[0]\n", encoding="utf-8"
        )

    def tearDown(self):
        self._tmp.cleanup()

    def test_loop_runs_tools_and_folds_probe_into_evidence(self):
        llm = ScriptedLLM(
            [
                json.dumps({"tool": "grep", "arguments": {"pattern": "def score"}}),
                json.dumps({"tool": "probe", "arguments": {"adapter": "fake", "file": "src/compute.py", "line": 2}}),
                json.dumps({"tool": None, "content": "the list is indexed unchecked"}),
            ]
        )
        adapter = FakeAdapter()
        state = {
            "_llm": llm,
            "repo": str(self.root),
            "artifacts_dir": str(self.root / "thread"),
            "bug": "IndexError",
            "logs": "",
            "locate_evidence": [{"file": "src/compute.py", "lines": [2], "snippet": "x"}],
        }
        with mock.patch.object(tool_agent, "get_debug_adapter", lambda name: adapter):
            result = tool_agent.investigate_node(state)
        self.assertEqual(len(result["tool_history"]), 2)
        self.assertEqual(result["investigate_summary"], "the list is indexed unchecked")
        evidence = result["locate_evidence"]
        self.assertEqual(evidence[0]["file"], "src/compute.py")  # existing kept
        self.assertEqual(evidence[-1]["file"], "(probe)")
        self.assertIn("records", evidence[-1]["snippet"])
        self.assertEqual(llm.calls, 3)

    def test_step_limit_keeps_partial_records(self):
        llm = ScriptedLLM(
            [json.dumps({"tool": "grep", "arguments": {"pattern": "def score"}})]
        )
        state = {
            "_llm": llm,
            "repo": str(self.root),
            "artifacts_dir": str(self.root / "thread"),
            "bug": "b",
            "logs": "",
            "investigate_max_steps": 2,
        }
        result = tool_agent.investigate_node(state)
        self.assertEqual(len(result["tool_history"]), 2)
        self.assertIn("limit:", result["investigate_summary"])
        # rev36 M3: the partial observations are summarised, not dropped
        self.assertIn("compute.py", result["investigate_summary"])

    def test_zero_record_limit_still_returns(self):
        state = {
            "_llm": ScriptedLLM([json.dumps({"tool": None, "content": "x"})]),
            "repo": str(self.root),
            "artifacts_dir": str(self.root / "thread"),
            "bug": "b",
            "logs": "",
            "investigate_max_steps": 5,
            # a negative budget is deterministically exhausted before step 1
            "investigate_max_seconds": -1,
        }
        result = tool_agent.investigate_node(state)
        self.assertEqual(result["tool_history"], [])
        self.assertIn("limit:", result["investigate_summary"])

    def test_prior_messages_are_kept_in_the_conversation(self):
        llm = ScriptedLLM([json.dumps({"tool": None, "content": "done"})])
        state = {
            "_llm": llm,
            "repo": str(self.root),
            "artifacts_dir": str(self.root / "thread"),
            "bug": "b",
            "logs": "",
            "messages": [{"role": "user", "content": "prior context"}],
        }
        tool_agent.investigate_node(state)
        self.assertIn("prior context", llm.prompts[0])

    def test_graph_compiles_with_an_investigate_stage(self):
        from bugfix_loop.graph import build_graph
        from bugfix_loop.task import DagNode, DagSpec

        dag = DagSpec(
            entry="locate",
            nodes=(
                DagNode("locate", next=("investigate",)),
                DagNode("investigate", next=("fix",)),
                DagNode("fix", next=("verify",)),
                DagNode("verify"),  # router: review | locate | escalate
                DagNode("review"),  # router: gate | locate | escalate
                DagNode("gate"),
                DagNode("finalize"),
                DagNode("escalate"),
            ),
        )
        graph = build_graph(ScriptedLLM([json.dumps({"tool": None, "content": "x"})]), dag=dag)
        self.assertTrue(callable(graph.invoke))

    def test_graph_runs_an_investigate_stage(self):
        # A real invoke, not just compilation (rev36 O3): investigate is the
        # entry, the tool loop writes its history and the gate still decides.
        from bugfix_loop.graph import build_graph
        from bugfix_loop.task import DagNode, DagSpec

        dag = DagSpec(
            entry="investigate",
            nodes=(
                DagNode("investigate", next=("gate",)),
                DagNode("gate"),
                DagNode("finalize"),
            ),
        )
        llm = ScriptedLLM(
            [
                json.dumps({"tool": "grep", "arguments": {"pattern": "def score"}}),
                json.dumps({"tool": None, "content": "enough"}),
            ]
        )
        graph = build_graph(llm, dag=dag)
        result = graph.invoke(
            {
                "repo": str(self.root),
                "artifacts_dir": str(self.root / "thread"),
                "bug": "b",
                "logs": "",
                "mode": "fix",
                "attempts": 0,
            }
        )
        self.assertEqual(result["status"], "awaiting_approval")
        self.assertEqual(len(result["tool_history"]), 1)
        self.assertEqual(result["tool_history"][0]["tool"], "grep")
        self.assertEqual(result["investigate_summary"], "enough")


if __name__ == "__main__":
    unittest.main()
