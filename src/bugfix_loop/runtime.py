"""Runtime adapter: engine selection via ``loop_graph_core.graph.engine``.

The project is a LangGraph project first.  ``minigraph`` is a zero-dependency
subset used only so the CLI still runs on machines without network access.

Engine selection is resolved lazily by :func:`resolve_engine` (never at import
time), so a bad ``BUGFIX_ENGINE`` value surfaces as a normal CLI error instead
of an import-time traceback.  This project's ``BUGFIX_ENGINE`` wins over the
framework's ``LOOP_ENGINE``.
"""

from __future__ import annotations

import os

from loop_graph_core.graph import (
    ENGINE_ENV as FRAMEWORK_ENGINE_ENV,
    ENGINES,
    HAS_LANGGRAPH,
)
from loop_graph_core.graph import resolve_engine as _framework_resolve_engine

#: This project's environment variable (takes priority over ``LOOP_ENGINE``).
ENGINE_ENV = "BUGFIX_ENGINE"


def resolve_engine() -> str:
    """Resolve the graph engine at call time: ``langgraph`` or ``minigraph``.

    ``BUGFIX_ENGINE`` may force one engine; when unset the framework decides
    (LangGraph if installed, minigraph otherwise).

    Raises ``ValueError`` for an unknown value and ``RuntimeError`` when
    ``langgraph`` is forced but not installed.
    """
    requested = os.environ.get(ENGINE_ENV, "").strip().lower()
    if not requested:
        return _framework_resolve_engine(os.environ)
    return _framework_resolve_engine({**os.environ, FRAMEWORK_ENGINE_ENV: requested})


__all__ = [
    "ENGINES",
    "ENGINE_ENV",
    "HAS_LANGGRAPH",
    "resolve_engine",
]
