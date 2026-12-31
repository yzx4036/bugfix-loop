"""Shared state for the bugfix loop graph.

The state is a plain TypedDict so it works with both LangGraph and the
built-in mini engine.  Fields marked ``total=False`` are optional; the graph
merges each node's returned dict into the running state.
"""

from __future__ import annotations

import json
import operator
from typing import Annotated, TypedDict


#: One blackboard patch may not exceed this (serialized UTF-8 bytes).
MAX_SHARED_PATCH_BYTES = 64 * 1024

#: The blackboard history keeps at most this many patches.
MAX_SHARED_HISTORY = 200


def merge_shared(current: dict | None, update: dict | None) -> dict:
    """Merge one node's blackboard patch, versioned and replayable (#30 P2).

    Nodes return ``{"shared": {"node": <stage>, "values": {...}}}``.  The board
    is ``{version, values, history}``: later writes win, every patch is kept in
    history (bounded; the dropped prefix is folded into a baseline entry so the
    kept window stays replayable), and any retained version can be replayed.
    """
    current = current or {}
    update = update or {}
    values = dict(current.get("values") or {})
    history = list(current.get("history") or [])
    version = int(current.get("version") or 0)
    patch = update.get("values") or {}
    if not isinstance(patch, dict) or not patch:
        return {"version": version, "values": values, "history": history}
    raw = json.dumps(patch, ensure_ascii=False).encode("utf-8")
    if len(raw) > MAX_SHARED_PATCH_BYTES:
        raise ValueError(
            f"shared patch too large: {len(raw)} bytes > {MAX_SHARED_PATCH_BYTES}"
        )
    version += 1
    history.append(
        {"seq": version, "node": str(update.get("node") or ""), "patch": patch}
    )
    if len(history) > MAX_SHARED_HISTORY:
        dropped, kept = history[:-MAX_SHARED_HISTORY], history[-MAX_SHARED_HISTORY:]
        folded: dict = {}
        for entry in dropped:
            folded.update(entry.get("patch") or {})
        # One baseline entry keeps the kept window replayable.
        history = [
            {
                "seq": kept[0]["seq"],
                "node": "baseline",
                "patch": {**folded, **kept[0]["patch"]},
            },
            *kept[1:],
        ]
    return {
        "version": version,
        "values": {**values, **patch},
        "history": history,
    }


def replay_shared(shared: dict | None, version: int | None = None) -> dict:
    """Rebuild the blackboard at ``version`` from its history (#30 P2).

    Raises ``ValueError`` when the requested version was dropped by the
    history bound (see :data:`MAX_SHARED_HISTORY`).
    """
    history = (shared or {}).get("history") or []
    if version == 0:
        return {}  # the empty board is always replayable
    if version is not None and history and version < int(history[0].get("seq", 0)):
        raise ValueError(
            f"version {version} is no longer replayable "
            f"(earliest {history[0].get('seq')})"
        )
    values: dict = {}
    for entry in history:
        if version is not None and int(entry.get("seq", 0)) > version:
            break
        values.update(entry.get("patch") or {})
    return values


class BugFixState(TypedDict, total=False):
    # --- task input (from task.json) ---
    task_id: str
    repo: str                      # repository root to inspect
    bug: str                       # defect description
    logs: str                      # crash log / stack trace
    test_cmd: str                  # command used to verify the fix
    build_cmd: str                 # optional build command
    max_attempts: int
    allow_write: bool              # write patch files into the repo
    adapter: str                   # test adapter name (default: shell)
    test_timeout: int              # seconds per test command (default: tools.DEFAULT_TIMEOUT)
    repeat: int                    # post-patch test must pass this many times in a row
    ignore: list[str]              # extra sandbox/grep ignores (globs, project config)
    artifact_globs: list[str]      # files matched in the sandbox are archived per run
    verify_kind: str              # ok | test_failed | patch_failed | cannot_prove | test_tampered | environment
    failure_kind: str             # write-denied | verify-failed (escalate)
    llm_provider: str             # provider name recorded for the audit report

    # --- runtime control ---
    mode: str                      # "fix" | "finalize" | "rework"（入口控制）
    phase: str                     # 当前节点名（框架引擎记账）
    attempts: int
    thread_id: str                 # persisted thread identifier (resume / inspect)
    session_id: str                # OpenCode session that launched this run (plugin attribution)
    project_dir: str               # absolute repo path (attribution fallback for repo=".")
    artifacts_dir: str             # thread artifact directory (repro / patch / report)

    # --- analysis ---
    category: str                  # engine-crash | logic | asset | perf | build
    severity: str                  # low | medium | high
    suspects: list[str]            # candidate files
    locate_evidence: list[dict]    # {file, lines, snippet} read by locate, used by fix
    hypothesis: str
    repro: str                     # reproduction snippet / steps
    repro_experiment: dict         # optional executable A/B/C discrimination matrix

    # --- fix ---
    patch: str                     # unified diff or full-file replacement
    patch_files: list[str]         # files touched by the patch

    # --- verification ---
    verify_ok: bool
    verify_output: str

    # --- review / gate ---
    review_verdict: str            # pass | warn | fail
    review_notes: str
    reject_reason: str
    approved: bool

    # --- patch application (apply subcommand, after human approval) ---
    applied: bool                  # patch written into the repo
    applied_files: list[str]       # repo-relative paths written by apply
    apply_output: str              # combined git/patch output of the last apply/revert
    backup_dir: str                # <thread_dir>/backup/<apply_id> (manifest + file copies)

    # --- output ---
    status: str                    # running | awaiting_approval | done | failed
    report: str
    artifacts: Annotated[list[str], operator.add]   # append-only across nodes
    artifact_manifest: Annotated[list[dict], operator.add]  # archived artifacts (path/kind/size/source)
    log: Annotated[list[str], operator.add]
    shared: Annotated[dict, merge_shared]  # 共享黑板 {version, values, history}（#30 P2）
    # --- investigate: LLM-driven tool loop (#30 P3) ---
    investigate_max_steps: int      # tool decisions per investigate stage
    investigate_max_seconds: float  # wall-clock budget of the tool loop
    investigate_summary: str        # the loop's final answer
    tool_history: Annotated[list[dict], operator.add]  # append-only observations
    messages: list[dict]            # initial conversation for the tool loop (read-only)
    events: list[str]              # 节点执行轨迹（框架引擎维护，环形截断）
