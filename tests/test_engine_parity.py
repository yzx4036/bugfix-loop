"""Cross-engine parity between minigraph and the real LangGraph.

Known divergences (recorded here, never normalized away)
--------------------------------------------------------
- Recursion limit: minigraph raises ``RuntimeError`` ("graph exceeded step
  limit"), LangGraph raises ``GraphRecursionError``.  The parity check only
  requires that *both* engines agree on **whether** the limit was exceeded;
  the exception-type difference is listed here instead of being asserted
  equal.  A one-sided exceed is a hard failure.

Exactly ONE top-level test method (``test_engine_parity``) lives in this
module so the offline baseline grows by exactly one skip (R4/R5); every
scenario runs as a ``subTest`` inside it.

    PYTHONPATH=src python3 -m unittest tests.test_engine_parity -v

``python3`` is the POSIX spelling: on Windows use ``python``.  Subprocess test
commands inside the suite use ``sys.executable`` instead of either name.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import runtime  # noqa: E402
from loop_graph_core.graph import GraphSpec, RecursionLimitError, compile_graph  # noqa: E402
from bugfix_loop.runner import _RESULT_FIELDS  # noqa: E402

SRC = Path(__file__).resolve().parents[1] / "src"

#: The system ``patch`` backs verify on non-git trees; the scenarios below
#: exercise verify, so they skip where it is unavailable.
requires_patch = unittest.skipUnless(
    shutil.which("patch"), "system 'patch' command not available"
)

ENGINES = ("minigraph", "langgraph")

COMPUTE_PY = '''"""Score helper with an off-by-one defect."""


def score(records):
    return records[0] + len(records[1:])


def total(records):
    """Unrelated helper: keeps the fixture realistic for patch context."""
    return sum(records)
'''

#: A genuine defect test (red before MockLLM's guard-clause patch, green
#: after): a suite that is green before the patch would prove nothing.
TEST_PASS = """import unittest

from src.compute import score


class ScoreTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(score([]), 0)
"""

TEST_FAIL = """import unittest


class BrokenTest(unittest.TestCase):
    def test_broken(self):
        self.assertEqual(1, 2)
"""

#: (minigraph exception type, langgraph exception type) pairs documented in
#: the module docstring; any other difference is an undocumented divergence.
_KNOWN_DIVERGENCES = {("RuntimeError", "GraphRecursionError")}

#: Transient sandbox path embedded in verify output / escalate reports.
_SANDBOX_PATH_RE = re.compile(r"bugfix-sandbox-[A-Za-z0-9_.-]+")
#: unittest prints wall-clock timings that differ between two engine runs.
_TIMING_RE = re.compile(r"(?m)^(Ran \d+ tests? in )\d+(?:\.\d+)?s$")


def _recursion_outcome(engine: str) -> dict:
    """Run an always-looping graph once and classify how the limit surfaced.

    Both engines now go through the framework adapter, which maps the native
    recursion exception to ``RecursionLimitError`` with the failure state
    attached - so the outcome is fully comparable (not just "exceeded").
    """
    spec = GraphSpec(
        entry="loop",
        nodes={"loop": lambda state: {"n": state.get("n", 0) + 1}},
        edges={"loop": "loop"},
    )
    compiled = compile_graph(spec, max_steps=3, engine=engine)
    try:
        compiled.invoke({"n": 0}, config={"recursion_limit": 3})
    except BaseException as exc:  # noqa: BLE001 - classify, don't propagate
        return {
            "exceeded": isinstance(exc, RecursionLimitError),
            "type": type(exc).__name__,
            "state": getattr(exc, "state", None),
        }
    return {"exceeded": False, "type": None, "state": None}


class EngineParityTests(unittest.TestCase):
    """Same scenarios, same fixtures; results must match across engines."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.repo = self.root / "repo"
        (self.repo / "src").mkdir(parents=True)
        (self.repo / "tests").mkdir()
        (self.repo / "src" / "compute.py").write_text(COMPUTE_PY, encoding="utf-8")
        (self.repo / "tests" / "test_compute.py").write_text(TEST_PASS, encoding="utf-8")

    def tearDown(self):
        self._tmp.cleanup()

    # -- helpers -------------------------------------------------------

    def new_home(self, engine: str, scenario: str) -> Path:
        home = self.root / "homes" / engine / scenario
        home.mkdir(parents=True)
        return home

    def write_task(self, name: str, **overrides) -> str:
        task = {
            "task_id": "parity",
            "repo": str(self.repo),
            "bug": "IndexError in score() when records is empty",
            "logs": (
                "Traceback (most recent call last):\n"
                '  File "src/compute.py", line 4, in score\n'
                "    return records[0] + len(records[1:])\n"
                "IndexError: list index out of range"
            ),
            "test_cmd": f'"{sys.executable}" -m unittest discover -s tests -q',
            "max_attempts": 3,
            "allow_write": False,
        }
        task.update(overrides)
        path = self.root / name
        path.write_text(json.dumps(task), encoding="utf-8")
        return str(path)

    def cli(self, engine: str, home: Path, *args: str) -> dict:
        env = {
            **os.environ,
            "PYTHONPATH": str(SRC),
            "BUGFIX_ENGINE": engine,
            "BUGFIX_LLM_PROVIDER": "mock",
        }
        env.pop("BUGFIX_LLM_API_KEY", None)
        proc = subprocess.run(
            [sys.executable, "-m", "bugfix_loop", "--home", str(home), *args],
            cwd=str(self.root),
            env=env,
            capture_output=True,
            text=True,
            timeout=180,
        )
        self.assertEqual(proc.returncode, 0, f"{engine}: {proc.stderr}")
        return json.loads(proc.stdout)

    def state_of(self, home: Path, thread_id: str) -> dict:
        # Upstream v0.9 persists state.json in a versioned envelope; read via
        # the runner so both v0 (flat) and v1 (envelope) layouts work.
        from bugfix_loop.runner import load_state

        return load_state(home, thread_id)

    def normalized(self, state: dict) -> dict:
        """Drop per-run fields and keep the CLI result contract.

        ``verify_output`` (embedded in the escalate report) contains the
        random ``bugfix-sandbox-*`` path of the throw-away verification copy
        and subprocess timings; both are scrubbed so the two engines can be
        compared field by field.
        """
        data = {
            key: _TIMING_RE.sub(r"\1<t>s", _SANDBOX_PATH_RE.sub("bugfix-sandbox-<tmp>", value))
            if isinstance(value, str)
            else value
            for key, value in state.items()
        }
        data.pop("artifacts_dir", None)
        data.pop("thread_id", None)
        data["artifacts"] = [Path(p).name for p in data.get("artifacts") or []]
        return {field: data.get(field) for field in _RESULT_FIELDS}

    # -- scenarios -----------------------------------------------------

    def scenario_gate(self, engine: str) -> dict:
        home = self.new_home(engine, "gate")
        result = self.cli(engine, home, "run", "--task", self.write_task("gate.json"))
        self.assertEqual(result["status"], "awaiting_approval")
        return self.normalized(self.state_of(home, result["thread_id"]))

    def scenario_auto_approve(self, engine: str) -> dict:
        home = self.new_home(engine, "auto-approve")
        result = self.cli(
            engine,
            home,
            "run",
            "--task",
            self.write_task("auto-approve.json"),
            "--auto-approve",
        )
        self.assertEqual(result["status"], "done")
        state = self.state_of(home, result["thread_id"])
        self.assertTrue(state.get("approved"))
        return {**self.normalized(state), "approved": state.get("approved")}

    def scenario_verify_exhausts_budget(self, engine: str) -> dict:
        home = self.new_home(engine, "verify")
        test_cmd = f'"{sys.executable}" -c "print(\'verify boom\'); import sys; sys.exit(1)"'
        result = self.cli(
            engine,
            home,
            "run",
            "--task",
            self.write_task("verify.json", test_cmd=test_cmd, max_attempts=2),
        )
        self.assertEqual(result["status"], "failed")
        state = self.state_of(home, result["thread_id"])
        self.assertEqual(state["attempts"], state["max_attempts"])
        self.assertEqual(state["attempts"], 2)
        return self.normalized(state)

    def scenario_intake_invalid(self, engine: str) -> dict:
        home = self.new_home(engine, "intake")
        task_path = self.write_task("intake.json")
        data = json.loads(Path(task_path).read_text(encoding="utf-8"))
        del data["bug"]
        Path(task_path).write_text(json.dumps(data), encoding="utf-8")
        result = self.cli(engine, home, "run", "--task", task_path)
        self.assertEqual(result["status"], "failed")
        state = self.state_of(home, result["thread_id"])
        self.assertFalse(state.get("patch"))
        self.assertFalse(state.get("patch_files"))
        return self.normalized(state)

    def scenario_reject_then_escalate(self, engine: str) -> dict:
        home = self.new_home(engine, "reject")
        # Each engine run shares the repo: reset the defect test first.
        (self.repo / "tests" / "test_compute.py").write_text(TEST_PASS, encoding="utf-8")
        first = self.cli(
            engine,
            home,
            "run",
            "--task",
            self.write_task("reject.json", max_attempts=1),
        )
        self.assertEqual(first["status"], "awaiting_approval")
        base_attempts = self.state_of(home, first["thread_id"])["attempts"]
        # Break the suite after the gate: the patch can no longer make it green,
        # so the retry budget escalates.
        (self.repo / "tests" / "test_compute.py").write_text(TEST_FAIL, encoding="utf-8")
        result = self.cli(
            engine,
            home,
            "resume",
            first["thread_id"],
            "--reject",
            "parity check",
        )
        self.assertEqual(result["status"], "failed")
        state = self.state_of(home, first["thread_id"])
        self.assertEqual(state["status"], "failed")
        self.assertGreater(state["attempts"], base_attempts)
        return {
            **self.normalized(state),
            "attempts_delta": state["attempts"] - base_attempts,
        }

    # -- the single top-level test -------------------------------------

    def test_timing_normalisation_only_touches_unittest_timings(self):
        text = "Ran 2 tests in 0.001s\ncompleted in 3s\napp output: Ran 2 tests in 3s"
        self.assertEqual(
            _TIMING_RE.sub(r"\1<t>s", text),
            "Ran 2 tests in <t>s\ncompleted in 3s\napp output: Ran 2 tests in 3s",
        )

    @unittest.skipUnless(runtime.HAS_LANGGRAPH, "langgraph not installed")
    @requires_patch
    def test_engine_parity(self):
        scenarios = (
            ("gate", self.scenario_gate),
            ("auto_approve", self.scenario_auto_approve),
            ("verify_exhausts_budget", self.scenario_verify_exhausts_budget),
            ("intake_invalid", self.scenario_intake_invalid),
            ("reject_then_escalate", self.scenario_reject_then_escalate),
        )
        for name, run in scenarios:
            with self.subTest(scenario=name):
                results = {engine: run(engine) for engine in ENGINES}
                self.assertEqual(
                    results["minigraph"],
                    results["langgraph"],
                    f"engine divergence in scenario {name!r}",
                )

        # Recursion is asserted separately: only the "limit exceeded" boolean
        # must agree; a documented exception-type difference is not an error.
        outcomes = {engine: _recursion_outcome(engine) for engine in ENGINES}
        self.assertEqual(
            outcomes["minigraph"]["exceeded"],
            outcomes["langgraph"]["exceeded"],
            "one engine hit the recursion limit and the other did not",
        )
        self.assertTrue(outcomes["minigraph"]["exceeded"])
        mini_type = outcomes["minigraph"]["type"]
        lg_type = outcomes["langgraph"]["type"]
        if mini_type != lg_type:
            self.assertIn(
                (mini_type, lg_type),
                _KNOWN_DIVERGENCES,
                "undocumented recursion exception divergence",
            )


if __name__ == "__main__":
    unittest.main()
