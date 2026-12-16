"""bugfix-loop: a LangGraph bug-fix loop with a zero-dependency fallback engine."""

from __future__ import annotations

__version__ = "0.1.0"

from .graph import build_graph

__all__ = ["__version__", "build_graph"]
