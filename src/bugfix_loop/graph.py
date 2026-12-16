"""Graph assembly for the bugfix loop.

The graph is deliberately flat: the only cycles are the retry edges from
``verify`` / ``review`` back to ``locate``.  Human approval is a *state*
(``status == "awaiting_approval"``) instead of a LangGraph ``interrupt`` so a
run can be resumed from a JSON checkpoint in a different process.
"""

from __future__ import annotations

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


def _bind(fn, llm):
    def inner(state):
        return fn({**state, "_llm": llm})

    return inner


def _route_intake(state: BugFixState) -> str:
    return "end" if state.get("status") == "failed" else "classify"


def build_graph(llm):
    """Assemble and compile the bug-fix loop for a given LLM instance."""
    _name, END, StateGraph = runtime.resolve_engine()
    graph = StateGraph(BugFixState)
    for name in _LLM_NODES:
        graph.add_node(name, _bind(getattr(nodes, name), llm))

    graph.set_entry_point("entry")
    graph.add_conditional_edges(
        "entry",
        nodes.route_entry,
        {"fix": "intake", "finalize": "finalize", "rework": "locate"},
    )
    graph.add_conditional_edges(
        "intake",
        _route_intake,
        {"end": END, "classify": "classify"},
    )

    graph.add_edge("classify", "locate")
    graph.add_edge("locate", "repro")
    graph.add_edge("repro", "fix")
    graph.add_edge("fix", "verify")

    graph.add_conditional_edges(
        "verify",
        nodes.route_verify,
        {"review": "review", "retry": "locate", "escalate": "escalate"},
    )
    graph.add_conditional_edges(
        "review",
        nodes.route_review,
        {"gate": "gate", "retry": "locate", "escalate": "escalate"},
    )

    graph.add_edge("gate", END)
    graph.add_edge("finalize", END)
    graph.add_edge("escalate", END)

    return graph.compile()
