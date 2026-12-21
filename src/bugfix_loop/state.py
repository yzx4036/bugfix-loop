"""Shared state for the bugfix loop graph.

The state is a plain TypedDict so it works with both LangGraph and the
built-in mini engine.  Fields marked ``total=False`` are optional; the graph
merges each node's returned dict into the running state.
"""

from __future__ import annotations

import operator
from typing import Annotated, TypedDict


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
    verify_kind: str              # ok | test_failed | patch_failed | cannot_prove | environment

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
    events: list[str]              # 节点执行轨迹（框架引擎维护，环形截断）
