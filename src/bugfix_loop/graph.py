"""Graph assembly for the bugfix loop.

The graph is deliberately flat: the only cycles are the retry edges from
``verify`` / ``review`` back to ``locate``.  Human approval is a *state*
(``status == "awaiting_approval"``) instead of a LangGraph ``interrupt`` so a
run can be resumed from a JSON checkpoint in a different process.

Since the loop-graph-core migration the graph is declared once as a framework
``GraphSpec`` and compiled by ``loop_graph_core.graph.compile_graph``:
LangGraph when installed, the zero-dependency minigraph otherwise.  The
framework owns the ``phase`` / ``events`` bookkeeping, so the entry control
field is ``mode`` (fix / finalize / rework).

Since #30 P1 the stage graph comes from :mod:`bugfix_loop.task`'s ``DagSpec``
(``DEFAULT_DAG`` reproduces the historical graph exactly).
"""

from __future__ import annotations

from loop_graph_core.graph import END, GraphSpec, compile_graph, extract_reducers

from . import nodes, runtime
from .state import BugFixState
from .task import DEFAULT_DAG, DagSpec, validate_dag
from .tool_agent import investigate_node

#: Step budget when the caller does not pass ``recursion_limit`` in config.
_MAX_STEPS = 512


def _bind(fn, llm):
    def inner(state):
        return fn({**state, "_llm": llm})

    return inner


def _route_intake(state: BugFixState) -> str:
    return "end" if state.get("status") == "failed" else "classify"


#: Stages with a conditional router: stage -> (router, target mapping).
#: The mapping covers every possible router result (END included).
STAGE_ROUTERS = {
    "intake": (_route_intake, {"end": END, "classify": "classify"}),
    "verify": (
        nodes.route_verify,
        {"review": "review", "retry": "locate", "escalate": "escalate"},
    ),
    "review": (
        nodes.route_review,
        {"gate": "gate", "retry": "locate", "escalate": "escalate"},
    ),
}


#: Stages implemented outside ``nodes`` (the tool loop, #30 P3).
STAGE_IMPLS = {"investigate": investigate_node}


def router_targets() -> dict[str, tuple[str, ...]]:
    """Non-END targets of every router (used by DAG validation)."""
    return {
        stage: tuple(target for target in mapping.values() if target not in ("__end__", END))
        for stage, (_, mapping) in STAGE_ROUTERS.items()
    }


def _mapped(router, mapping: dict[str, str]):
    """Adapt a ``(router, path_map)`` pair to a framework router.

    The framework router returns the next node name (or ``END``) directly, so
    the historical path-map indirection is resolved here; an unmapped target is
    a hard error instead of a silent stop.
    """

    def route(state):
        target = router(state)
        if target not in mapping:
            raise KeyError(f"unmapped conditional target: {target!r}")
        value = mapping[target]
        return END if value in ("__end__", END) else value

    return route


def _entry_router(dag: DagSpec):
    """``mode`` -> entry stage (finalize / rework fall back when absent)."""

    def route(state):
        mode = state.get("mode") or "fix"
        if mode == "finalize":
            if not dag.node("finalize"):
                raise ValueError("mode='finalize' needs a 'finalize' stage in the dag")
            return "finalize"
        if mode == "rework":
            if not dag.node("locate"):
                raise ValueError("mode='rework' needs a 'locate' stage in the dag")
            return "locate"
        return dag.entry

    return route


def build_graph(llm, dag: DagSpec | None = None):
    """Assemble and compile the bug-fix loop for a given LLM instance."""
    dag = dag or DEFAULT_DAG
    validate_dag(dag, max_attempts=1, router_targets=router_targets())
    graph_nodes = {"entry": _bind(nodes.entry, llm)}
    edges: dict[str, str] = {}
    conditional_edges = {"entry": _entry_router(dag)}
    for node in dag.nodes:
        impl = STAGE_IMPLS.get(node.stage) or getattr(nodes, node.stage)
        graph_nodes[node.stage] = _bind(impl, llm)
        router = STAGE_ROUTERS.get(node.stage)
        if router is not None:
            router_fn, mapping = router
            conditional_edges[node.stage] = _mapped(router_fn, mapping)
        elif node.next:
            edges[node.stage] = node.next[0]
        else:
            edges[node.stage] = END
    spec = GraphSpec(
        entry="entry",
        nodes=graph_nodes,
        edges=edges,
        conditional_edges=conditional_edges,
    )
    return compile_graph(
        spec,
        max_steps=_MAX_STEPS,
        engine=runtime.resolve_engine(),
        # Annotated reducers（artifacts / log / artifact_manifest 追加型）。
        reducers=extract_reducers(BugFixState),
    )
