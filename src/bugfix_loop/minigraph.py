"""A zero-dependency subset of the LangGraph StateGraph API.

Only used when the real ``langgraph`` package is not installed (offline
machines).  Supported: nodes, plain edges, conditional edges, entry point,
``recursion_limit`` and ``Annotated`` reducers on the state schema.  Not
supported: checkpointers, interrupts, subgraphs, streaming, fan-out edges.
"""

from __future__ import annotations

import typing
from typing import Annotated, get_args, get_origin, get_type_hints

END = "__end__"

_MAX_STEPS = 512

#: Sentinel distinguishing "field absent" from an explicit ``None`` value.
_MISSING = object()


def _extract_reducers(schema: type) -> dict:
    """Collect ``Annotated[T, reducer]`` fields from a TypedDict schema."""
    reducers: dict = {}
    hints = get_type_hints(schema, include_extras=True)
    for name, tp in hints.items():
        if get_origin(tp) is Annotated:
            for meta in get_args(tp)[1:]:
                if callable(meta):
                    reducers[name] = meta
    return reducers


class StateGraph:
    """Minimal graph builder mirroring ``langgraph.graph.StateGraph``."""

    def __init__(self, schema: type):
        self.schema = schema
        self.nodes: dict = {}
        self.edges: dict = {}
        self.conditional: dict = {}
        self.entry: str | None = None

    def add_node(self, name: str, fn):
        self.nodes[name] = fn
        return self

    def add_edge(self, src: str, dst: str):
        if src in self.edges:
            raise ValueError(
                f"duplicate edge from {src!r}: fan-out is not supported by minigraph"
            )
        self.edges[src] = dst
        return self

    def add_conditional_edges(self, src: str, router, mapping: dict | None = None):
        self.conditional[src] = (router, mapping or {})
        return self

    def set_entry_point(self, name: str):
        self.entry = name
        return self

    def compile(self) -> "CompiledGraph":
        if self.entry is None:
            raise ValueError("entry point not set")
        known = set(self.nodes) | {END}
        for src, dst in self.edges.items():
            if dst not in known:
                raise ValueError(f"edge {src!r} -> {dst!r}: target is not a node or END")
        for src, (_router, mapping) in self.conditional.items():
            for dst in mapping.values():
                if dst not in known:
                    raise ValueError(
                        f"conditional edge from {src!r}: target {dst!r} "
                        "is not a node or END"
                    )
        return CompiledGraph(self)

    def __rshift__(self, other):  # pragma: no cover - convenience only
        return self


class CompiledGraph:
    def __init__(self, graph: StateGraph):
        self._graph = graph
        self._reducers = _extract_reducers(graph.schema)

    def _merge(self, state: dict, delta: dict) -> None:
        for key, value in delta.items():
            reducer = self._reducers.get(key)
            if reducer is not None:
                current = state.get(key, _MISSING)
                state[key] = value if current is _MISSING else reducer(current, value)
            else:
                state[key] = value

    def _next(self, node: str, state: dict) -> str:
        if node in self._graph.conditional:
            router, mapping = self._graph.conditional[node]
            target = router(state)
            if mapping:
                return mapping[target]  # KeyError on unmapped values, like path_map
            return target
        return self._graph.edges.get(node, END)

    def invoke(self, state: dict, config: dict | None = None) -> dict:
        state = dict(state)
        limit = _MAX_STEPS
        recursion_limit = (config or {}).get("recursion_limit")
        if recursion_limit is not None:
            limit = min(limit, int(recursion_limit))
        node = self._graph.entry
        steps = 0
        while node != END:
            steps += 1
            if steps > limit:
                raise RuntimeError(
                    f"graph exceeded step limit ({limit}); "
                    "possible cycle without exit"
                )
            if node not in self._graph.nodes:
                raise KeyError(f"unknown node: {node}")
            delta = self._graph.nodes[node](state) or {}
            self._merge(state, delta)
            node = self._next(node, state)
        return state


def get_state_hints(schema: type) -> dict:
    """Public helper for tests / introspection."""
    return typing.get_type_hints(schema, include_extras=True)
