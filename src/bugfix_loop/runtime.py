"""Runtime adapter: use LangGraph when installed, else the built-in engine.

The project is a LangGraph project first.  ``minigraph`` is a zero-dependency
subset used only so the CLI still runs on machines without network access.
"""

from __future__ import annotations

try:  # pragma: no cover - depends on the environment
    from langgraph.graph import END, StateGraph

    HAS_LANGGRAPH = True
    ENGINE = "langgraph"
except ImportError:  # pragma: no cover
    from .minigraph import END, StateGraph

    HAS_LANGGRAPH = False
    ENGINE = "minigraph"

__all__ = ["END", "StateGraph", "HAS_LANGGRAPH", "ENGINE"]
