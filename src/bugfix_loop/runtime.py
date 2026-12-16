"""Runtime adapter: use LangGraph when installed, else the built-in engine.

The project is a LangGraph project first.  ``minigraph`` is a zero-dependency
subset used only so the CLI still runs on machines without network access.

Engine selection is resolved lazily by :func:`resolve_engine` (never at import
time), so a bad ``BUGFIX_ENGINE`` value surfaces as a normal CLI error instead
of an import-time traceback.
"""

from __future__ import annotations

import os

try:  # pragma: no cover - depends on the environment
    from langgraph.graph import END, StateGraph

    HAS_LANGGRAPH = True
except ImportError:  # pragma: no cover
    from .minigraph import END, StateGraph

    HAS_LANGGRAPH = False

#: Values accepted by ``BUGFIX_ENGINE``.
ENGINES = ("minigraph", "langgraph")

#: Environment variable forcing one engine (unset = automatic choice).
ENGINE_ENV = "BUGFIX_ENGINE"

_INSTALL_HINT = 'install it with: pip install -e ".[langgraph]"'


def resolve_engine() -> tuple[str, str, type]:
    """Resolve the graph engine at call time.

    Returns ``(name, END, StateGraph)``.  ``BUGFIX_ENGINE`` may force
    ``minigraph`` or ``langgraph``; when unset the automatic choice is kept
    (LangGraph if installed, minigraph otherwise).

    Raises ``ValueError`` for an unknown value and ``RuntimeError`` when
    ``langgraph`` is forced but not installed.
    """
    requested = os.environ.get(ENGINE_ENV, "").strip().lower()
    if not requested:
        requested = "langgraph" if HAS_LANGGRAPH else "minigraph"
    if requested not in ENGINES:
        raise ValueError(
            f"unknown {ENGINE_ENV}: {requested!r} "
            f"(expected one of: {', '.join(ENGINES)})"
        )
    if requested == "langgraph":
        if not HAS_LANGGRAPH:
            raise RuntimeError(
                f"{ENGINE_ENV}=langgraph requested but langgraph is not installed; "
                f"{_INSTALL_HINT}"
            )
        return "langgraph", END, StateGraph
    from .minigraph import END as MINI_END
    from .minigraph import StateGraph as MiniStateGraph

    return "minigraph", MINI_END, MiniStateGraph


__all__ = [
    "END",
    "ENGINES",
    "ENGINE_ENV",
    "HAS_LANGGRAPH",
    "StateGraph",
    "resolve_engine",
]
