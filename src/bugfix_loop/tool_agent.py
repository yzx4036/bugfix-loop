"""LLM-driven tool loop for the investigate stage (#30 P3).

The framework owns the loop (`loop_graph_core.tool_loop`); this module supplies
the project-specific halves:

- :class:`ToolCallingAdapter`: this project's chat ``LLM`` adapted to the
  framework's ``choose_tool`` protocol (one JSON decision per turn);
- :func:`build_investigation_tools`: read-only tools over one thread's repo
  and artifacts (``grep`` / ``read_file`` / ``probe``);
- :func:`investigate_node`: the graph stage, with a bounded budget and probe
  dumps folded into ``locate_evidence``.
"""

from __future__ import annotations

import json

from loop_graph_core.tool_loop import (
    Tool,
    ToolChoice,
    ToolLoopConfig,
    ToolLoopLimitError,
    ToolRegistry,
    tool_loop_node,
)

from .nodes import SNIPPET_CHARS, _window_around
from .probe import collect_dump, get_debug_adapter, summarize_dump, write_dump
from .tools import grep_repo, read_text, safe_repo_path

#: Default budget (steps / seconds) for one investigate stage.
DEFAULT_MAX_STEPS = 6
DEFAULT_MAX_SECONDS = 120.0

DECISION_SYSTEM = (
    "You investigate a software bug. Each turn decide ONE next action: call one "
    "tool, or stop. Reply with JSON only: "
    '{"tool": "<tool name>" | null, "arguments": {...}, "content": "<final summary>"}. '
    "Use tool=null and a short content summary when you have enough evidence."
)


def _format_tools(tools) -> str:
    return json.dumps(list(tools), ensure_ascii=False, indent=2)


def _format_messages(messages) -> str:
    lines = []
    for message in messages:
        role = str(message.get("role") or "?")
        name = message.get("name")
        tool = message.get("tool")
        suffix = f" tool={tool}" if tool else (f" {name}" if name else "")
        arguments = message.get("arguments")
        if arguments:
            suffix += f" arguments={json.dumps(arguments, ensure_ascii=False)}"
        lines.append(f"[{role}{suffix}] {message.get('content') or ''}".rstrip())
    return "\n".join(lines)


def parse_choice(raw: str) -> ToolChoice:
    """Parse one JSON decision; anything else is a final answer.

    Only the whole text (optionally wrapped in a ``` fence) is accepted: a
    JSON object quoted inside prose or a list must not be promoted into a
    tool call (rev36 M2).
    """
    text = str(raw or "").strip()
    candidate = text
    if candidate.startswith("```"):
        end = candidate.rfind("```")
        if end <= 3:  # opening fence without a closing one
            return ToolChoice(content=text)
        body = candidate[3:end].strip()
        if body.startswith("json"):
            body = body[4:]
        candidate = body.strip()
    data = None
    try:
        data = json.loads(candidate)
    except json.JSONDecodeError:
        data = None
    if not isinstance(data, dict):
        return ToolChoice(content=text)
    tool = data.get("tool")
    arguments = data.get("arguments")
    return ToolChoice(
        tool=tool if isinstance(tool, str) and tool else None,
        arguments=arguments if isinstance(arguments, dict) else {},
        content=str(data.get("content") or ""),
    )


class ToolCallingAdapter:
    """Adapt a chat ``LLM`` to the framework's ``ToolCallingLLM`` protocol."""

    def __init__(self, llm):
        self.llm = llm

    def choose_tool(self, *, messages, tools) -> ToolChoice:
        prompt = (
            f"Available tools:\n{_format_tools(tools)}\n\n"
            f"Conversation:\n{_format_messages(messages)}\n\n"
            "Next decision (JSON):"
        )
        return parse_choice(self.llm.complete(DECISION_SYSTEM, prompt, json_mode=True))


def build_investigation_tools(state: dict, *, adapter_factory=get_debug_adapter):
    """Read-only tools for one thread: grep, read_file, probe."""
    registry = ToolRegistry()
    repo = str(state.get("repo") or ".")
    artifacts_dir = state.get("artifacts_dir") or ""

    def grep(arguments):
        pattern = str(arguments.get("pattern") or "").strip()
        if not pattern:
            raise ValueError("pattern is required")
        hits = grep_repo(repo, pattern, limit=20)
        return [
            {
                "file": str(hit.get("file") or "").replace("\\", "/"),
                "line": hit.get("line"),
                "text": str(hit.get("text") or "")[:200],
            }
            for hit in hits
        ]

    def read_file(arguments):
        rel = str(arguments.get("path") or "")
        target = safe_repo_path(repo, rel)
        line = arguments.get("line")
        line = line if isinstance(line, int) and line > 0 else 1
        return _window_around(read_text(target, 256_000), line, SNIPPET_CHARS)

    def probe(arguments):
        name = str(arguments.get("adapter") or "null")
        target = str(arguments.get("target") or repo)
        adapter = adapter_factory(name)
        breakpoint = {
            key: arguments[key]
            for key in ("file", "line", "exception", "condition")
            if arguments.get(key) is not None
        }
        try:
            adapter.start(target=target)
            adapter.set_breakpoint(**breakpoint)
            stopped = adapter.continue_() or {}
            dump = collect_dump(
                adapter,
                target=target,
                breakpoint=breakpoint,
                stopped_reason=str(
                    stopped.get("reason") or stopped.get("stopped_reason") or ""
                ),
            )
        finally:
            adapter.stop()
        if artifacts_dir:
            write_dump(artifacts_dir, dump)
        return summarize_dump(dump)

    registry.register(
        Tool(
            name="grep",
            description="Search the repository for a regular expression.",
            parameters={
                "type": "object",
                "properties": {"pattern": {"type": "string"}},
                "required": ["pattern"],
            },
            executor=grep,
        )
    )
    registry.register(
        Tool(
            name="read_file",
            description="Read a repo file around a line (1-based).",
            parameters={
                "type": "object",
                "properties": {
                    "path": {"type": "string"},
                    "line": {"type": "integer", "minimum": 1},
                },
                "required": ["path"],
            },
            executor=read_file,
        )
    )
    registry.register(
        Tool(
            name="probe",
            description=(
                "Start a debug session, stop at a breakpoint and return a dump "
                "(stack + variables). The dump is also archived in the thread."
            ),
            parameters={
                "type": "object",
                "properties": {
                    "adapter": {"type": "string"},
                    "target": {"type": "string"},
                    "file": {"type": "string"},
                    "line": {"type": "integer"},
                    "exception": {"type": "string"},
                },
            },
            executor=probe,
        )
    )
    return registry


def _records_digest(records, limit: int = 400) -> str:
    """One-line, length-bounded digest of partial tool observations (rev36 M3)."""
    parts = []
    for record in records:
        detail = str(record.get("error") or record.get("result") or "")
        detail = " ".join(detail.split())[:80]
        parts.append(f"#{record.get('step')} {record.get('tool')}: {detail}".strip())
    return "; ".join(parts)[:limit]


def investigate_node(state: dict) -> dict:
    """Run the bounded tool loop and fold probe dumps into the evidence."""
    llm = state["_llm"]  # type: ignore[typeddict-item]
    max_steps = int(state.get("investigate_max_steps") or DEFAULT_MAX_STEPS)
    max_seconds = float(state.get("investigate_max_seconds") or DEFAULT_MAX_SECONDS)
    loop = tool_loop_node(
        # Runtime lookup keeps the adapter injectable in tests.
        build_investigation_tools(state, adapter_factory=get_debug_adapter),
        ToolCallingAdapter(llm),
        config=ToolLoopConfig(
            max_steps=max_steps,
            max_seconds=max_seconds,
            history_key="tool_history",
            final_key="investigate_summary",
        ),
    )
    messages = [
        *(state.get("messages") or []),
        {
            "role": "user",
            "content": (
                f"Bug: {state.get('bug', '')}\n"
                f"Logs: {state.get('logs', '')}\n"
                f"Repo: {state.get('repo', '')}\n"
                "Investigate with the tools, then stop with a short summary."
            ),
        },
    ]
    try:
        result = loop({**state, "messages": messages})
    except ToolLoopLimitError as exc:
        result = {
            "tool_history": list(exc.records),
            "investigate_summary": f"limit: {exc}\npartial: {_records_digest(exc.records)}",
        }
    history = list(result.get("tool_history") or [])
    evidence = [
        {
            "file": "(probe)",
            "lines": [],
            "snippet": str(record.get("result") or ""),
        }
        for record in history
        if record.get("tool") == "probe" and record.get("result")
    ]
    out = {
        "tool_history": history,
        "investigate_summary": str(result.get("investigate_summary") or ""),
        "log": [f"investigate: {len(history)} tool step(s)"],
    }
    if evidence:
        out["locate_evidence"] = [*(state.get("locate_evidence") or []), *evidence]
    return out
