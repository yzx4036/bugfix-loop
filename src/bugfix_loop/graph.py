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
"""

from __future__ import annotations

from loop_graph_core.graph import END, GraphSpec, compile_graph, extract_reducers

from . import nodes, runtime
from .state import BugFixState

# Nodes that call the LLM go through ``_bind`` so the model is injected as
# ``state["_llm"]``; nodes never receive it from the persisted state.
_LLM_NODES = (
    "entry",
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
)

#: Step budget when the caller does not pass ``recursion_limit`` in config.
_MAX_STEPS = 512


def _bind(fn, llm):
    def inner(state):
        return fn({**state, "_llm": llm})

    return inner


def _route_intake(state: BugFixState) -> str:
    return "end" if state.get("status") == "failed" else "classify"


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


def build_graph(llm):
    """Assemble and compile the bug-fix loop for a given LLM instance."""
    spec = GraphSpec(
        entry="entry",
        nodes={name: _bind(getattr(nodes, name), llm) for name in _LLM_NODES},
        edges={
            "classify": "locate",
            "locate": "repro",
            "repro": "fix",
            "fix": "verify",
            "gate": END,
            "finalize": END,
            "escalate": END,
        },
        conditional_edges={
            "entry": _mapped(
                nodes.route_entry, {"fix": "intake", "finalize": "finalize", "rework": "locate"}
            ),
            "intake": _mapped(_route_intake, {"end": END, "classify": "classify"}),
            "verify": _mapped(
                nodes.route_verify, {"review": "review", "retry": "locate", "escalate": "escalate"}
            ),
            "review": _mapped(
                nodes.route_review, {"gate": "gate", "retry": "locate", "escalate": "escalate"}
            ),
        },
    )
    return compile_graph(
        spec,
        max_steps=_MAX_STEPS,
        engine=runtime.resolve_engine(),
        # Annotated reducers（artifacts / log / artifact_manifest 追加型）。
        reducers=extract_reducers(BugFixState),
    )
