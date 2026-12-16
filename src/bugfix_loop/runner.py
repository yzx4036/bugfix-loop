"""Thread persistence and the high-level task runner.

A *thread* is one bug-fix run.  Its full state lives in
``<home>/.bugfix-loop/threads/<thread_id>/state.json``; that file is the
cross-process checkpoint shared by ``run`` / ``resume`` / ``inspect``, which
is what lets human approval live in the CLI instead of a graph interrupt.
"""

from __future__ import annotations

import json
import os
import re
import time
import uuid
from pathlib import Path

from .graph import build_graph
from .llm import get_llm
from .nodes import DEFAULT_MAX_ATTEMPTS

THREADS_DIRNAME = ".bugfix-loop"

#: thread ids become directory names: path-safe characters only, no ``..``.
THREAD_ID_RE = re.compile(r"[A-Za-z0-9._-]+")
THREAD_ID_MAX_LEN = 60

#: Fields surfaced to CLI consumers; everything else stays in state.json.
_RESULT_FIELDS = (
    "status",
    "thread_id",
    "attempts",
    "verify_ok",
    "category",
    "severity",
    "review_verdict",
    "patch_files",
    "report",
    "artifacts",
)

#: Task fields that must be strings when present.
_STR_TASK_FIELDS = ("bug", "repo", "test_cmd", "build_cmd")


# --------------------------------------------------------------------------- #
# paths
# --------------------------------------------------------------------------- #

def threads_root(home: str | Path) -> Path:
    return Path(home).expanduser() / THREADS_DIRNAME / "threads"


def validate_thread_id(thread_id: str) -> str:
    """Reject thread ids that could escape the threads directory."""
    if (
        not isinstance(thread_id, str)
        or not THREAD_ID_RE.fullmatch(thread_id)
        or ".." in thread_id
    ):
        raise ValueError(
            f"invalid thread id: {thread_id!r} "
            "(allowed: letters, digits, '.', '_', '-'; '..' is forbidden)"
        )
    return thread_id


def thread_dir(home: str | Path, thread_id: str) -> Path:
    return threads_root(home) / validate_thread_id(thread_id)


def state_path(home: str | Path, thread_id: str) -> Path:
    return thread_dir(home, thread_id) / "state.json"


# --------------------------------------------------------------------------- #
# task input / thread ids
# --------------------------------------------------------------------------- #

def _check_task_types(data: dict) -> None:
    """Validate field types so a malformed task fails loudly, not mid-graph."""
    for key in _STR_TASK_FIELDS:
        if key in data and not isinstance(data[key], str):
            raise ValueError(
                f"task field {key!r} must be a string, got {type(data[key]).__name__}"
            )
    max_attempts = data.get("max_attempts")
    if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
        raise ValueError(
            f"task field 'max_attempts' must be an int >= 1, got {max_attempts!r}"
        )
    if not isinstance(data.get("allow_write"), bool):
        raise ValueError(
            f"task field 'allow_write' must be a bool, got {data.get('allow_write')!r}"
        )


def load_task(path: str | Path) -> dict:
    """Read a task JSON file, fill defaults and validate field types.

    ``bug`` is only type-checked here; its *presence* is validated by the
    intake node rather than here: an invalid task still opens a thread and
    ends with ``status == "failed"`` (with the reason in ``log``) instead of
    crashing.
    """
    path = Path(path)
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"task file must contain a JSON object: {path}")
    data.setdefault("repo", ".")
    data.setdefault("max_attempts", DEFAULT_MAX_ATTEMPTS)
    data.setdefault("allow_write", False)
    _check_task_types(data)
    return data


def _sanitize_component(value: str) -> str:
    """Turn arbitrary text into one safe thread-id component."""
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", value)
    cleaned = re.sub(r"\.{2,}", "-", cleaned)  # '..' would read as a path escape
    return cleaned[:THREAD_ID_MAX_LEN] or "task"


def new_thread_id(task: dict) -> str:
    base = _sanitize_component(str(task.get("task_id") or "task"))
    stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
    return f"{base}-{stamp}-{uuid.uuid4().hex[:8]}"


def _recursion_limit(state: dict) -> int:
    """LangGraph counts super-steps; budget scales with the retry allowance."""
    max_attempts = state.get("max_attempts") or DEFAULT_MAX_ATTEMPTS
    return 16 + int(max_attempts) * 6


# --------------------------------------------------------------------------- #
# state persistence
# --------------------------------------------------------------------------- #

def _json_safe(value) -> bool:
    try:
        json.dumps(value)
    except (TypeError, ValueError):
        return False
    return True


def save_state(home: str | Path, thread_id: str, state: dict) -> Path:
    """Persist ``state`` atomically, minus private keys (e.g. ``_llm``)."""
    clean = {}
    for key, value in state.items():
        if key.startswith("_"):
            continue
        if not _json_safe(value):
            raise ValueError(f"state field {key!r} is not JSON-serialisable")
        clean[key] = value
    path = state_path(home, thread_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("w", encoding="utf-8") as fh:
        json.dump(clean, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    os.replace(tmp, path)
    return path


def load_state(home: str | Path, thread_id: str) -> dict:
    path = state_path(home, thread_id)
    if not path.is_file():
        raise FileNotFoundError(
            f"thread {thread_id!r} not found: {path} does not exist "
            f"(threads live under {threads_root(home)})"
        )
    return json.loads(path.read_text(encoding="utf-8"))


# --------------------------------------------------------------------------- #
# runner
# --------------------------------------------------------------------------- #

def to_result(state: dict) -> dict:
    return {field: state.get(field) for field in _RESULT_FIELDS}


def run_task(
    task_path: str | Path,
    home: str | Path = ".",
    thread_id: str | None = None,
    auto_approve: bool = False,
    max_attempts: int | None = None,
    llm=None,
) -> dict:
    """Run one task to a terminal state (or the human gate) and persist it."""
    task = load_task(task_path)
    if max_attempts is not None:
        if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
            raise ValueError(f"max_attempts must be an int >= 1, got {max_attempts!r}")
        task["max_attempts"] = max_attempts
    thread_id = validate_thread_id(thread_id or new_thread_id(task))
    artifacts_dir = thread_dir(home, thread_id)
    if artifacts_dir.exists() and any(artifacts_dir.iterdir()):
        raise ValueError(
            f"thread directory already exists and is not empty: {artifacts_dir}; "
            "pick another thread id"
        )
    artifacts_dir.mkdir(parents=True, exist_ok=True)

    state = {
        **task,
        "phase": "fix",
        "attempts": 0,
        "thread_id": thread_id,
        "artifacts_dir": str(artifacts_dir),
        "artifacts": [],
        "log": [],
    }

    config = {"recursion_limit": _recursion_limit(state)}
    graph = build_graph(llm or get_llm())
    result = graph.invoke(state, config=config)
    if auto_approve and result.get("status") == "awaiting_approval":
        result = graph.invoke({**result, "phase": "finalize"}, config=config)

    save_state(home, thread_id, result)
    return to_result(result)


def resume(
    thread_id: str,
    approved: bool,
    reason: str = "",
    home: str | Path = ".",
    llm=None,
) -> dict:
    """Human decision on a gated thread: approve → finalize, reject → rework."""
    thread_id = validate_thread_id(thread_id)
    state = load_state(home, thread_id)
    if state.get("status") != "awaiting_approval":
        raise ValueError(
            f"thread {thread_id!r} is not awaiting approval "
            f"(status={state.get('status')!r}); nothing to resume"
        )
    # Never trust the persisted path: it may come from another machine/home.
    state["artifacts_dir"] = str(thread_dir(home, thread_id))
    if approved:
        state["phase"] = "finalize"
    else:
        state["phase"] = "rework"
        state["attempts"] = int(state.get("attempts", 0)) + 1
        state["reject_reason"] = reason
        state["verify_ok"] = False
        state["review_verdict"] = ""
        state["review_notes"] = ""
        note = f"rejected by reviewer: {reason}" if reason else "rejected by reviewer"
        previous = str(state.get("verify_output") or "")
        state["verify_output"] = f"{previous}\n{note}".strip()

    config = {"recursion_limit": _recursion_limit(state)}
    graph = build_graph(llm or get_llm())
    result = graph.invoke(state, config=config)
    save_state(home, thread_id, result)
    return to_result(result)


def inspect(thread_id: str, home: str | Path = ".") -> dict:
    """Compact thread summary (status + last 10 log lines)."""
    thread_id = validate_thread_id(thread_id)
    state = load_state(home, thread_id)
    log = state.get("log") or []
    return {
        "thread_id": thread_id,
        "status": state.get("status"),
        "attempts": state.get("attempts"),
        "category": state.get("category"),
        "review_verdict": state.get("review_verdict"),
        "report": state.get("report"),
        "artifacts": state.get("artifacts"),
        "log": log[-10:],
    }
