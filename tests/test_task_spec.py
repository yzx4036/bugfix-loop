"""#30 P1/P2: TaskSpec, DagSpec and DAG validation."""

from __future__ import annotations

import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop.graph import router_targets  # noqa: E402
from bugfix_loop.nodes import DEFAULT_MAX_ATTEMPTS  # noqa: E402
from bugfix_loop.task import (  # noqa: E402
    DEFAULT_DAG,
    DagNode,
    DagSpec,
    TaskSpec,
    validate_dag,
)


class TaskSpecTests(unittest.TestCase):
    def test_defaults_match_load_task(self):
        spec = TaskSpec.from_task_dict({"bug": "b"})
        self.assertEqual(spec.repo, ".")
        self.assertEqual(spec.max_attempts, DEFAULT_MAX_ATTEMPTS)
        self.assertFalse(spec.allow_write)
        self.assertEqual(spec.adapter, "shell")

    def test_unknown_fields_are_kept(self):
        spec = TaskSpec.from_task_dict({"bug": "b", "custom": {"x": 1}})
        self.assertEqual(spec.extra, {"custom": {"x": 1}})
        self.assertEqual(spec.to_state()["custom"], {"x": 1})

    def test_invalid_types_are_rejected(self):
        for bad in ({"bug": 1}, {"max_attempts": 0}, {"allow_write": "yes"}, {"ignore": "x"}):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    TaskSpec.from_task_dict({"bug": "b", **bad})

    def test_dag_is_parsed_and_round_trips(self):
        data = {
            "bug": "b",
            "dag": {
                "entry": "intake",
                "nodes": [{"stage": "intake", "next": ["gate"]}, {"stage": "gate"}],
            },
        }
        spec = TaskSpec.from_task_dict(data)
        self.assertEqual(spec.dag.entry, "intake")
        self.assertEqual(DagSpec.from_dict(spec.dag.to_dict()), spec.dag)
        self.assertEqual(spec.to_state()["dag"]["entry"], "intake")

    def test_invalid_dag_shapes_are_rejected(self):
        for bad in ({}, {"entry": "x"}, {"entry": "x", "nodes": "y"}, {"entry": "x", "nodes": [{"stage": 1}]}):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    DagSpec.from_dict(bad)


class DagValidationTests(unittest.TestCase):
    def dag(self, nodes, entry="intake"):
        return DagSpec(entry=entry, nodes=tuple(nodes))

    def test_default_dag_is_valid(self):
        validate_dag(DEFAULT_DAG, max_attempts=1, router_targets=router_targets())

    def test_unknown_stage_is_rejected(self):
        with self.assertRaises(ValueError) as ctx:
            validate_dag(
                self.dag([DagNode("bogus", next=("gate",)), DagNode("gate")], entry="bogus"),
                router_targets=router_targets(),
            )
        self.assertIn("unknown stages", str(ctx.exception))

    def test_edge_to_a_missing_node_is_rejected(self):
        with self.assertRaises(ValueError) as ctx:
            validate_dag(
                self.dag([DagNode("classify", next=("nope",))]),
                router_targets=router_targets(),
            )
        self.assertIn("target is not a node", str(ctx.exception))

    def test_duplicate_stage_is_rejected(self):
        dag = self.dag(
            [
                DagNode("classify", next=("gate",)),
                DagNode("classify", next=("gate",)),
                DagNode("gate"),
                DagNode("finalize"),
            ]
        )
        with self.assertRaises(ValueError) as ctx:
            validate_dag(dag, max_attempts=1, router_targets=router_targets())
        self.assertIn("duplicate stages", str(ctx.exception))

    def test_cycle_needs_max_attempts(self):
        # A retrying loop: verify sends back to locate, but can also exit.
        cyclic = self.dag(
            [
                DagNode("locate", next=("verify",)),
                DagNode("verify"),  # router: review | locate | escalate
                DagNode("review"),  # router: gate | locate | escalate
                DagNode("gate"),
                DagNode("finalize"),
                DagNode("escalate"),
            ],
            entry="locate",
        )
        with self.assertRaises(ValueError) as ctx:
            validate_dag(cyclic, router_targets=router_targets())
        self.assertIn("cycle", str(ctx.exception))
        # with an explicit retry budget the cycle is legal
        validate_dag(cyclic, max_attempts=3, router_targets=router_targets())

    def test_no_path_to_a_terminal_is_rejected(self):
        cyclic = self.dag(
            [
                DagNode("classify", next=("locate",)),
                DagNode("locate", next=("classify",)),
                DagNode("finalize"),
            ]
        )
        with self.assertRaises(ValueError) as ctx:
            validate_dag(cyclic, max_attempts=1, router_targets=router_targets())
        self.assertIn("gate/finalize/escalate", str(ctx.exception))

    def test_entry_must_not_be_terminal(self):
        with self.assertRaises(ValueError) as ctx:
            validate_dag(
                self.dag([DagNode("finalize")], entry="finalize"),
                max_attempts=1,
                router_targets=router_targets(),
            )
        self.assertIn("terminal", str(ctx.exception))

    def test_terminal_stage_must_not_declare_next(self):
        with self.assertRaises(ValueError) as ctx:
            validate_dag(
                self.dag(
                    [DagNode("gate", next=("finalize",)), DagNode("finalize")],
                    entry="gate",
                ),
                max_attempts=1,
                router_targets=router_targets(),
            )
        self.assertIn("terminal and must not declare next", str(ctx.exception))

    def test_finalize_is_required(self):
        dag = self.dag(
            [DagNode("classify", next=("gate",)), DagNode("gate")]
        )
        with self.assertRaises(ValueError) as ctx:
            validate_dag(dag, max_attempts=1, router_targets=router_targets())
        self.assertIn("finalize", str(ctx.exception))

    def test_every_stage_needs_an_exit(self):
        # entry reaches gate, but the locate/fix loop cannot reach a terminal
        dag = self.dag(
            [
                DagNode("classify", next=("gate",)),
                DagNode("gate"),
                DagNode("locate", next=("fix",)),
                DagNode("fix", next=("locate",)),
                DagNode("finalize"),
            ],
            entry="classify",
        )
        with self.assertRaises(ValueError) as ctx:
            validate_dag(dag, max_attempts=1, router_targets=router_targets())
        self.assertIn("locate has no path", str(ctx.exception))

    def test_cyclic_custom_dag_needs_explicit_max_attempts(self):
        data = {
            "bug": "b",
            "dag": {
                "entry": "locate",
                "nodes": [
                    {"stage": "locate", "next": ["verify"]},
                    {"stage": "verify"},
                    {"stage": "review"},
                    {"stage": "gate"},
                    {"stage": "finalize"},
                    {"stage": "escalate"},
                ],
            },
        }
        self.assertFalse(TaskSpec.from_task_dict(data).max_attempts_explicit)
        data["max_attempts"] = 3
        self.assertTrue(TaskSpec.from_task_dict(data).max_attempts_explicit)

    def test_router_node_must_not_declare_next(self):
        with self.assertRaises(ValueError):
            validate_dag(
                self.dag([DagNode("intake", next=("gate",)), DagNode("gate")]),
                max_attempts=1,
                router_targets=router_targets(),
            )

    def test_router_target_must_exist(self):
        with self.assertRaises(ValueError):
            validate_dag(
                self.dag([DagNode("verify"), DagNode("gate")], entry="verify"),
                max_attempts=1,
                router_targets=router_targets(),
            )


if __name__ == "__main__":
    unittest.main()
