"""Per-task model, default DAG and DAG validation (#30 P1/P2).

``TaskSpec`` is the typed view of ``task.json``: the runner builds one before
opening a thread and ``to_state()`` feeds the graph. ``DagSpec`` describes the
stage graph; ``DEFAULT_DAG`` reproduces the historical fixed graph exactly, so
P1 is a pure refactor (same behaviour, same tests).

Design: docs/.threeforge/tasks/auto-test-debug/design/30-task-spec-dag.md
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from typing import Mapping

from .nodes import DEFAULT_MAX_ATTEMPTS

#: Stages a DAG may reference (implementations live in ``nodes`` / ``graph``).
STAGES = frozenset(
    {
        "intake",
        "classify",
        "locate",
        "repro",
        "fix",
        "verify",
        "review",
        "gate",
        "finalize",
        "escalate",
        "investigate",
    }
)

#: Stages that end a run (no outgoing edge unless a router says otherwise).
TERMINAL_STAGES = frozenset({"gate", "finalize", "escalate"})

#: Task fields that must be strings when present.
STR_TASK_FIELDS = ("bug", "repo", "test_cmd", "build_cmd", "adapter")


def check_task_types(data: dict) -> None:
    """Validate field types so a malformed task fails loudly, not mid-graph."""
    for key in STR_TASK_FIELDS:
        if key in data and not isinstance(data[key], str):
            raise ValueError(
                f"task field {key!r} must be a string, got {type(data[key]).__name__}"
            )
    max_attempts = data.get("max_attempts")
    if max_attempts is not None and (
        isinstance(max_attempts, bool)
        or not isinstance(max_attempts, int)
        or max_attempts < 1
    ):
        raise ValueError(
            f"task field 'max_attempts' must be an int >= 1, got {max_attempts!r}"
        )
    if not isinstance(data.get("allow_write"), bool):
        raise ValueError(
            f"task field 'allow_write' must be a bool, got {data.get('allow_write')!r}"
        )
    for key in ("test_timeout", "repeat"):
        if key in data:
            value = data[key]
            if isinstance(value, bool) or not isinstance(value, int) or value < 1:
                raise ValueError(f"task field {key!r} must be an int >= 1, got {value!r}")
    for key in ("ignore", "artifact_globs"):
        value = data.get(key)
        if value is not None and (
            not isinstance(value, list)
            or not all(isinstance(item, str) for item in value)
        ):
            raise ValueError(
                f"task field {key!r} must be a list of strings, got {value!r}"
            )


@dataclass(frozen=True)
class DagNode:
    """One stage in a task DAG.

    ``next`` is the unconditional successor list (at most one is used today).
    Stages with a built-in router (intake / verify / review) must leave it
    empty: their transitions are decided by the stage itself.
    """

    stage: str
    next: tuple[str, ...] = ()

    def to_dict(self) -> dict:
        return {"stage": self.stage, "next": list(self.next)}


@dataclass(frozen=True)
class DagSpec:
    """A validated-able stage graph (see :func:`validate_dag`)."""

    entry: str
    nodes: tuple[DagNode, ...]
    version: int = 1

    def stage_names(self) -> tuple[str, ...]:
        return tuple(node.stage for node in self.nodes)

    def node(self, stage: str) -> DagNode | None:
        for node in self.nodes:
            if node.stage == stage:
                return node
        return None

    def to_dict(self) -> dict:
        return {
            "version": self.version,
            "entry": self.entry,
            "nodes": [node.to_dict() for node in self.nodes],
        }

    @classmethod
    def from_dict(cls, data: object) -> "DagSpec":
        if not isinstance(data, dict):
            raise ValueError(f"task field 'dag' must be an object, got {data!r}")
        entry = data.get("entry")
        if not isinstance(entry, str) or not entry:
            raise ValueError(f"dag.entry must be a non-empty string, got {entry!r}")
        raw_nodes = data.get("nodes")
        if not isinstance(raw_nodes, list) or not raw_nodes:
            raise ValueError("dag.nodes must be a non-empty list")
        nodes = []
        for item in raw_nodes:
            if not isinstance(item, dict):
                raise ValueError(f"dag node must be an object, got {item!r}")
            stage = item.get("stage")
            if not isinstance(stage, str) or not stage:
                raise ValueError(
                    f"dag node 'stage' must be a non-empty string, got {stage!r}"
                )
            raw_next = item.get("next", [])
            if not isinstance(raw_next, list) or not all(
                isinstance(target, str) for target in raw_next
            ):
                raise ValueError(
                    f"dag node {stage!r} 'next' must be a list of strings, got {raw_next!r}"
                )
            nodes.append(DagNode(stage=stage, next=tuple(raw_next)))
        version = data.get("version", 1)
        if isinstance(version, bool) or not isinstance(version, int) or version < 1:
            raise ValueError(f"dag.version must be an int >= 1, got {version!r}")
        return cls(entry=entry, nodes=tuple(nodes), version=version)


#: The historical fixed graph, now explicit (P1 must not change behaviour).
DEFAULT_DAG = DagSpec(
    entry="intake",
    nodes=(
        DagNode("intake"),
        DagNode("classify", next=("locate",)),
        DagNode("locate", next=("repro",)),
        DagNode("repro", next=("fix",)),
        DagNode("fix", next=("verify",)),
        DagNode("verify"),
        DagNode("review"),
        DagNode("gate"),
        DagNode("finalize"),
        DagNode("escalate"),
    ),
)


def _adjacency(dag: DagSpec, router_targets: Mapping[str, tuple[str, ...]]) -> dict:
    """Successor map including router targets (so cycles are visible)."""
    graph: dict[str, list[str]] = {}
    for node in dag.nodes:
        graph[node.stage] = list(node.next)
    for stage, targets in router_targets.items():
        if stage in graph:
            graph[stage].extend(target for target in targets if target in graph)
    return graph


def _has_cycle(graph: Mapping[str, list[str]]) -> bool:
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {name: WHITE for name in graph}

    def visit(name: str) -> bool:
        color[name] = GRAY
        for target in graph.get(name, ()):
            if color.get(target) == GRAY:
                return True
            if color.get(target) == WHITE and visit(target):
                return True
        color[name] = BLACK
        return False

    return any(color[name] == WHITE and visit(name) for name in graph)


def _reaches_terminal(entry: str, graph: Mapping[str, list[str]]) -> bool:
    seen = set()
    stack = [entry]
    while stack:
        name = stack.pop()
        if name in seen:
            continue
        seen.add(name)
        if name in TERMINAL_STAGES:
            return True
        stack.extend(graph.get(name, ()))
    return False


def validate_dag(
    dag: DagSpec,
    *,
    max_attempts: int | None = None,
    router_targets: Mapping[str, tuple[str, ...]],
) -> DagSpec:
    """Reject unknown stages, bad edges, unbounded cycles and dead ends.

    ``router_targets`` maps a router stage to its possible non-END targets
    (graph.py owns the routers; the mapping keeps task.py node-free).

    Rules (30-task-spec-dag.md §3.1):
    - stages come from :data:`STAGES`;
    - entry and every edge target must exist;
    - a cycle is only allowed when ``max_attempts`` is set;
    - some path must reach a terminal stage.
    """
    problems: list[str] = []
    names = [node.stage for node in dag.nodes]
    duplicates = sorted(name for name, count in Counter(names).items() if count > 1)
    if duplicates:
        problems.append(f"duplicate stages: {duplicates}")
    unknown = [name for name in names if name not in STAGES]
    if unknown:
        problems.append(f"unknown stages: {sorted(set(unknown))}")
    if not dag.nodes:
        problems.append("dag has no nodes")
    elif dag.entry not in names:
        problems.append(f"entry {dag.entry!r} is not a node")
    elif dag.entry in TERMINAL_STAGES:
        problems.append(f"entry {dag.entry!r} must not be a terminal stage")
    stage_set = set(names)
    if "finalize" not in stage_set:
        problems.append("dag must contain 'finalize' (the approval exit)")
    for node in dag.nodes:
        for target in node.next:
            if target not in stage_set:
                problems.append(f"{node.stage} -> {target}: target is not a node")
        if node.stage in router_targets and node.next:
            problems.append(f"{node.stage} has a router and must not declare next")
        if node.stage in TERMINAL_STAGES and node.next:
            problems.append(f"{node.stage} is terminal and must not declare next")
        if (
            node.stage not in router_targets
            and node.stage not in TERMINAL_STAGES
            and not node.next
        ):
            problems.append(f"{node.stage} has no outgoing edge and is not terminal")
        if len(node.next) > 1:
            problems.append(
                f"{node.stage}: only one unconditional successor is supported"
            )
    for stage, targets in router_targets.items():
        if stage not in stage_set:
            continue
        for target in targets:
            if target not in stage_set:
                problems.append(f"{stage} routes to {target!r} which is not a node")
    graph = _adjacency(dag, router_targets)
    if _has_cycle(graph) and max_attempts is None:
        problems.append("dag has a cycle: max_attempts must be set")
    # Every stage, not just the entry, must have a way out (rev31 M4).
    for name in names:
        if not _reaches_terminal(name, graph):
            problems.append(f"{name} has no path to gate/finalize/escalate")
    if problems:
        raise ValueError("invalid dag: " + "; ".join(problems))
    return dag


@dataclass(frozen=True)
class TaskSpec:
    """Typed ``task.json`` (unknown keys are kept in ``extra``)."""

    task_id: str
    repo: str
    bug: str
    logs: str = ""
    test_cmd: str = ""
    build_cmd: str = ""
    max_attempts: int = DEFAULT_MAX_ATTEMPTS
    allow_write: bool = False
    adapter: str = "shell"
    test_timeout: int | None = None
    repeat: int | None = None
    ignore: tuple[str, ...] = ()
    artifact_globs: tuple[str, ...] = ()
    verify_kind: str = ""
    dag: DagSpec | None = None
    #: True when max_attempts came from the task (not the built-in default):
    #: a custom DAG with a cycle needs an explicit retry budget (rev31 M3).
    max_attempts_explicit: bool = False
    extra: Mapping[str, object] = field(default_factory=dict)

    KNOWN_FIELDS = frozenset(
        {
            "task_id",
            "repo",
            "bug",
            "logs",
            "test_cmd",
            "build_cmd",
            "max_attempts",
            "allow_write",
            "adapter",
            "test_timeout",
            "repeat",
            "ignore",
            "artifact_globs",
            "verify_kind",
            "dag",
        }
    )

    @classmethod
    def from_task_dict(cls, data: dict) -> "TaskSpec":
        """Validate one task dict (defaults applied like ``runner.load_task``)."""
        if not isinstance(data, dict):
            raise ValueError(f"task must be a JSON object, got {type(data).__name__}")
        prepared = dict(data)
        max_attempts_explicit = "max_attempts" in prepared
        prepared.setdefault("repo", ".")
        prepared.setdefault("max_attempts", DEFAULT_MAX_ATTEMPTS)
        prepared.setdefault("allow_write", False)
        check_task_types(prepared)
        dag = None
        if prepared.get("dag") is not None:
            dag = DagSpec.from_dict(prepared["dag"])
        values = {
            key: prepared[key] for key in cls.KNOWN_FIELDS if key in prepared and key != "dag"
        }
        values["task_id"] = str(values.get("task_id") or "task")
        values["bug"] = str(values.get("bug") or "")
        values["ignore"] = tuple(values.get("ignore") or ())
        values["artifact_globs"] = tuple(values.get("artifact_globs") or ())
        extra = {key: value for key, value in prepared.items() if key not in cls.KNOWN_FIELDS}
        return cls(
            **values,
            dag=dag,
            max_attempts_explicit=max_attempts_explicit,
            extra=extra,
        )

    def to_state(self) -> dict:
        """The task part of the initial state (compatible with state.json)."""
        state: dict = {
            "task_id": self.task_id,
            "repo": self.repo,
            "bug": self.bug,
            "logs": self.logs,
            "test_cmd": self.test_cmd,
            "build_cmd": self.build_cmd,
            "max_attempts": self.max_attempts,
            "allow_write": self.allow_write,
            "adapter": self.adapter,
            "ignore": list(self.ignore),
            "artifact_globs": list(self.artifact_globs),
            "verify_kind": self.verify_kind,
        }
        if self.test_timeout is not None:
            state["test_timeout"] = self.test_timeout
        if self.repeat is not None:
            state["repeat"] = self.repeat
        if self.dag is not None:
            state["dag"] = self.dag.to_dict()
        state.update(self.extra)
        return state
