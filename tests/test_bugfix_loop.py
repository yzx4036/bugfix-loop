"""End-to-end tests for the bugfix loop.

Runs on the zero-dependency minigraph engine with the deterministic
``MockLLM``: no network, no pytest, no langgraph needed.

    PYTHONPATH=src python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop.llm import MockLLM  # noqa: E402
from bugfix_loop.minigraph import END, StateGraph  # noqa: E402
from bugfix_loop.runner import (  # noqa: E402
    inspect as inspect_thread,
    load_state,
    run_task,
    resume,
    validate_thread_id,
)
from bugfix_loop.runtime import HAS_LANGGRAPH  # noqa: E402

COMPUTE_PY = '''"""Score helper with an off-by-one defect."""


def score(records):
    return records[0] + len(records[1:])
'''

TEST_PASS = '''import unittest

from src.compute import score


class ScoreTest(unittest.TestCase):
    def test_score(self):
        self.assertEqual(score([5, 6]), 6)


if __name__ == "__main__":
    unittest.main()
'''

TEST_FAIL = '''import unittest


class BrokenTest(unittest.TestCase):
    def test_broken(self):
        self.assertEqual(1, 2)
'''


class BugFixLoopTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.repo = self.root / "repo"
        (self.repo / "src").mkdir(parents=True)
        (self.repo / "tests").mkdir()
        (self.repo / "src" / "compute.py").write_text(COMPUTE_PY, encoding="utf-8")
        (self.repo / "tests" / "test_compute.py").write_text(TEST_PASS, encoding="utf-8")
        self.llm = MockLLM()

    def tearDown(self):
        self._tmp.cleanup()

    # -- helpers -------------------------------------------------------

    def write_task(self, **overrides) -> str:
        task = {
            "task_id": "offbyone",
            "repo": str(self.repo),
            "bug": "IndexError in score() when records is empty",
            "logs": (
                "Traceback (most recent call last):\n"
                '  File "src/compute.py", line 4, in score\n'
                "    return records[0] + len(records[1:])\n"
                "IndexError: list index out of range"
            ),
            "test_cmd": "python3 -m unittest discover -s tests -q",
            "max_attempts": 3,
            "allow_write": False,
        }
        task.update(overrides)
        path = self.root / "task.json"
        path.write_text(json.dumps(task), encoding="utf-8")
        return str(path)

    def thread_state(self, thread_id: str) -> dict:
        return load_state(self.home, thread_id)

    # -- tests ---------------------------------------------------------

    def test_run_stops_at_gate(self):
        result = run_task(self.write_task(), home=self.home, llm=self.llm)
        self.assertEqual(result["status"], "awaiting_approval")
        state_file = self.home / ".bugfix-loop" / "threads" / result["thread_id"] / "state.json"
        self.assertTrue(state_file.is_file())

    def test_approve_finalizes(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        self.assertEqual(first["status"], "awaiting_approval")
        result = resume(first["thread_id"], approved=True, home=self.home, llm=self.llm)
        self.assertEqual(result["status"], "done")

    def test_reject_then_escalate(self):
        first = run_task(self.write_task(max_attempts=1), home=self.home, llm=self.llm)
        self.assertEqual(first["status"], "awaiting_approval")
        # Make the next verification fail so the retry budget runs out.
        (self.repo / "tests" / "test_compute.py").write_text(TEST_FAIL, encoding="utf-8")
        result = resume(
            first["thread_id"],
            approved=False,
            reason="patch breaks the suite",
            home=self.home,
            llm=self.llm,
        )
        self.assertEqual(result["status"], "failed")

    def test_intake_validation(self):
        task_file = self.write_task()
        data = json.loads(Path(task_file).read_text(encoding="utf-8"))
        del data["bug"]
        Path(task_file).write_text(json.dumps(data), encoding="utf-8")
        result = run_task(task_file, home=self.home, llm=self.llm)
        self.assertEqual(result["status"], "failed")

    def test_log_reducer_accumulates(self):
        result = run_task(self.write_task(), home=self.home, llm=self.llm)
        log = self.thread_state(result["thread_id"])["log"]
        self.assertGreater(len(log), 1)
        self.assertTrue(all(isinstance(entry, str) for entry in log))

    def test_artifacts_accumulate(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        before = self.thread_state(first["thread_id"])["artifacts"]
        self.assertTrue(any(p.endswith(".diff") for p in before), before)
        result = resume(first["thread_id"], approved=True, home=self.home, llm=self.llm)
        after = self.thread_state(result["thread_id"])["artifacts"]
        self.assertGreater(len(after), len(before))
        self.assertTrue(any(p.endswith("report.md") for p in after), after)

    def test_review_fail_converges_to_escalate(self):
        class FailingReviewLLM(MockLLM):
            def complete(self, system, user, *, json_mode=False):
                if "[review]" in system:
                    return '{"verdict": "fail", "notes": "always failing"}'
                return super().complete(system, user, json_mode=json_mode)

        result = run_task(
            self.write_task(max_attempts=2), home=self.home, llm=FailingReviewLLM()
        )
        self.assertEqual(result["status"], "failed")
        self.assertGreaterEqual(result["attempts"], 2)

    def test_resume_requires_gate(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        resume(first["thread_id"], approved=True, home=self.home, llm=self.llm)
        with self.assertRaises(ValueError):
            resume(first["thread_id"], approved=True, home=self.home, llm=self.llm)

    # -- thread id / schema plumbing -----------------------------------

    def test_thread_id_and_artifacts_dir_persisted(self):
        result = run_task(self.write_task(), home=self.home, llm=self.llm)
        self.assertTrue(result["thread_id"])
        state = self.thread_state(result["thread_id"])
        self.assertTrue(state.get("artifacts_dir"))

    def test_thread_id_escape_rejected(self):
        for bad in ("../x", "/tmp/x"):
            with self.assertRaises(ValueError):
                validate_thread_id(bad)
        with self.assertRaises(ValueError):
            run_task(self.write_task(), home=self.home, thread_id="../x", llm=self.llm)

    def test_existing_thread_dir_rejected(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        with self.assertRaises(ValueError):
            run_task(
                self.write_task(), home=self.home, thread_id=first["thread_id"], llm=self.llm
            )

    # -- task validation -----------------------------------------------

    def test_task_field_types_validated(self):
        with self.assertRaises(ValueError):
            run_task(self.write_task(max_attempts="3"), home=self.home, llm=self.llm)
        with self.assertRaises(ValueError):
            run_task(self.write_task(allow_write="yes"), home=self.home, llm=self.llm)
        with self.assertRaises(ValueError):
            run_task(self.write_task(), home=self.home, max_attempts=0, llm=self.llm)

    # -- outcome paths -------------------------------------------------

    def test_verify_failure_exhausts_budget(self):
        result = run_task(
            self.write_task(
                test_cmd='python3 -c "import sys; sys.exit(1)"', max_attempts=1
            ),
            home=self.home,
            llm=self.llm,
        )
        self.assertEqual(result["status"], "failed")
        self.assertFalse(result["verify_ok"])

    def test_no_test_cmd_reaches_gate(self):
        result = run_task(self.write_task(test_cmd=""), home=self.home, llm=self.llm)
        self.assertEqual(result["status"], "awaiting_approval")

    def test_auto_approve_finishes(self):
        result = run_task(self.write_task(), home=self.home, auto_approve=True, llm=self.llm)
        self.assertEqual(result["status"], "done")

    def test_inspect_summary(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        summary = inspect_thread(first["thread_id"], home=self.home)
        self.assertEqual(summary["thread_id"], first["thread_id"])
        self.assertEqual(summary["status"], "awaiting_approval")
        self.assertIsInstance(summary["log"], list)
        self.assertLessEqual(len(summary["log"]), 10)

    # -- minigraph engine invariants ------------------------------------

    def test_minigraph_unmapped_conditional_raises_keyerror(self):
        graph = StateGraph(dict)
        graph.add_node("a", lambda state: {})
        graph.add_conditional_edges("a", lambda state: "unmapped", {"mapped": END})
        graph.set_entry_point("a")
        compiled = graph.compile()
        with self.assertRaises(KeyError):
            compiled.invoke({})

    def test_minigraph_duplicate_edge_raises(self):
        graph = StateGraph(dict)
        graph.add_node("a", lambda state: {})
        graph.add_edge("a", END)
        with self.assertRaises(ValueError):
            graph.add_edge("a", END)

    def test_minigraph_compile_rejects_unknown_target(self):
        graph = StateGraph(dict)
        graph.add_node("a", lambda state: {})
        graph.add_edge("a", "missing")
        graph.set_entry_point("a")
        with self.assertRaises(ValueError):
            graph.compile()

    def test_minigraph_recursion_limit(self):
        graph = StateGraph(dict)
        graph.add_node("a", lambda state: {})
        graph.add_edge("a", "a")
        graph.set_entry_point("a")
        compiled = graph.compile()
        with self.assertRaises(RuntimeError):
            compiled.invoke({}, config={"recursion_limit": 3})

    # -- cross-engine consistency --------------------------------------

    @unittest.skipUnless(HAS_LANGGRAPH, "langgraph not installed")
    def test_langgraph_engine_consistency(self):
        result = run_task(self.write_task(), home=self.home, llm=self.llm)
        self.assertTrue(result["thread_id"])
        self.assertEqual(result["status"], "awaiting_approval")
        self.assertTrue(result["artifacts"])
        state = self.thread_state(result["thread_id"])
        self.assertTrue(state.get("artifacts_dir"))


if __name__ == "__main__":
    unittest.main()
