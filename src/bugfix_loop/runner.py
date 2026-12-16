"""Thread persistence and the high-level task runner.

A *thread* is one bug-fix run.  Its full state lives in
``<home>/.bugfix-loop/threads/<thread_id>/state.json``; that file is the
cross-process checkpoint shared by ``run`` / ``resume`` / ``inspect``, which
is what lets human approval live in the CLI instead of a graph interrupt.
"""

from __future__ import annotations

import json
import math
import os
import re
import sys
import time
import uuid
from contextlib import ExitStack, contextmanager
from pathlib import Path

from .graph import build_graph
from .llm import get_llm
from .nodes import DEFAULT_MAX_ATTEMPTS

THREADS_DIRNAME = ".bugfix-loop"

#: thread ids become directory names: path-safe characters only, no ``..``.
THREAD_ID_RE = re.compile(r"[A-Za-z0-9._-]+")
THREAD_ID_MAX_LEN = 60

#: Lock file living next to ``state.json``; never part of the thread payload.
LOCK_FILENAME = ".lock"

#: Default upper bound (seconds) for waiting on a thread lock.
DEFAULT_THREAD_LOCK_TIMEOUT = 10.0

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
    """Reject thread ids that could escape the threads directory or overflow it."""
    if (
        not isinstance(thread_id, str)
        or not THREAD_ID_RE.fullmatch(thread_id)
        or ".." in thread_id
    ):
        raise ValueError(
            f"invalid thread id: {thread_id!r} "
            "(allowed: letters, digits, '.', '_', '-'; '..' is forbidden)"
        )
    if len(thread_id) > THREAD_ID_MAX_LEN:
        raise ValueError(
            f"invalid thread id: {len(thread_id)} characters exceeds the limit of "
            f"{THREAD_ID_MAX_LEN}"
        )
    return thread_id


def thread_dir(home: str | Path, thread_id: str) -> Path:
    return threads_root(home) / validate_thread_id(thread_id)


def state_path(home: str | Path, thread_id: str) -> Path:
    return thread_dir(home, thread_id) / "state.json"


def thread_lock_path(home: str | Path, thread_id: str) -> Path:
    return thread_dir(home, thread_id) / LOCK_FILENAME


# --------------------------------------------------------------------------- #
# cross-process thread lock
# --------------------------------------------------------------------------- #
#
# ``state.json`` writes are atomic, but every read-modify-write (resume, run)
# still needs mutual exclusion.  The lock is an advisory OS lock on
# ``<thread_dir>/.lock``: released automatically when the process dies, so a
# crashed holder never leaves a stale lock behind.

if os.name == "nt":  # pragma: no cover - Windows branch, not exercised in CI
    import msvcrt

    _LOCK_IMPL = "msvcrt"

    def _try_lock(fd: int) -> None:
        os.lseek(fd, 0, os.SEEK_SET)
        msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)

    def _release_lock(fd: int) -> None:
        os.lseek(fd, 0, os.SEEK_SET)
        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)

else:
    import fcntl

    _LOCK_IMPL = "fcntl"

    def _try_lock(fd: int) -> None:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)

    def _release_lock(fd: int) -> None:
        fcntl.flock(fd, fcntl.LOCK_UN)


def _coerce_timeout(
    value, default: float = DEFAULT_THREAD_LOCK_TIMEOUT
) -> float:
    """Accept only finite, non-negative timeouts; anything else falls back."""
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    return number if math.isfinite(number) and number >= 0 else default


def _thread_lock_timeout() -> float:
    raw = os.environ.get("BUGFIX_THREAD_LOCK_TIMEOUT", "").strip()
    return _coerce_timeout(raw or None, DEFAULT_THREAD_LOCK_TIMEOUT)


def _same_inode(fd: int, path: Path) -> bool:
    """True when the open ``fd`` still refers to the file at ``path``."""
    try:
        on_disk = os.stat(path)
    except FileNotFoundError:
        return False
    held = os.fstat(fd)
    return (on_disk.st_dev, on_disk.st_ino) == (held.st_dev, held.st_ino)


def _acquire_lock(path: Path, *, timeout: float) -> int:
    """Open and lock ``path``, retrying across concurrent directory cleanup.

    The parent directory is (re)created on every attempt: an empty-thread
    cleanup may remove it between our ``mkdir`` and ``os.open``, or even
    between ``os.mkdir``'s ``EEXIST`` and pathlib's ``is_dir()`` confirmation
    (which surfaces as ``FileExistsError``).  Both races are retried within
    the same finite deadline instead of leaking a non-deadline exception; a
    lock file unlinked while we waited is detected by the inode re-check.
    """
    deadline = time.monotonic() + timeout
    delay = 0.01
    while True:
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
        except (FileNotFoundError, FileExistsError):
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError(
                    f"timed out after {timeout:g}s waiting for the file lock: {path}"
                ) from None
            time.sleep(min(delay, remaining))
            delay = min(0.2, delay * 2)
            continue
        try:
            while True:
                try:
                    _try_lock(fd)
                    break
                except OSError:
                    remaining = deadline - time.monotonic()
                    if remaining <= 0:
                        raise TimeoutError(
                            f"timed out after {timeout:g}s waiting for the file "
                            f"lock: {path}"
                        ) from None
                    time.sleep(min(delay, remaining))
                    delay = min(0.2, delay * 2)
            if _same_inode(fd, path):
                return fd
        except BaseException:
            os.close(fd)
            raise
        # The lock file was removed while we waited (empty-thread cleanup):
        # retry on whatever now lives at the path instead of a stale inode.
        _release_lock(fd)
        os.close(fd)
        if time.monotonic() >= deadline:
            raise TimeoutError(
                f"timed out after {timeout:g}s waiting for the file lock: {path}"
            )


@contextmanager
def file_lock(path: str | Path, *, timeout: float = DEFAULT_THREAD_LOCK_TIMEOUT):
    """Hold an exclusive advisory lock on ``path`` for the duration of the block.

    Polls a non-blocking OS lock (``fcntl.flock`` on POSIX, ``msvcrt.locking``
    on Windows) and raises ``TimeoutError`` once ``timeout`` seconds elapse.
    """
    path = Path(path)
    timeout = _coerce_timeout(timeout, DEFAULT_THREAD_LOCK_TIMEOUT)
    fd = _acquire_lock(path, timeout=timeout)
    try:
        yield path
    finally:
        _release_lock(fd)
        os.close(fd)


def _remove_unused_thread_dir(lock_path: Path) -> None:
    """Drop ``<thread_dir>/.lock`` + the dir when no state was ever written.

    Runs while the lock is still held: waiters notice the unlinked inode and
    retry on the fresh path (see ``_acquire_lock``), so the lock cannot split
    into two independent inodes.  Best effort: on Windows an open lock file
    cannot be deleted.
    """
    directory = lock_path.parent
    try:
        if (directory / "state.json").exists():
            return
        if any(child.name != LOCK_FILENAME for child in directory.iterdir()):
            return
        try:
            lock_path.unlink()
        except OSError:
            return
        directory.rmdir()
    except OSError:
        pass


@contextmanager
def thread_lock(
    home: str | Path,
    thread_id: str,
    *,
    timeout: float | None = None,
    cleanup_if_unused: bool = False,
):
    """Serialise read-modify-write access to one thread's state.

    ``timeout`` defaults to ``BUGFIX_THREAD_LOCK_TIMEOUT`` (seconds, default 10);
    non-finite or negative values fall back to the default.  With
    ``cleanup_if_unused`` the thread directory is removed again when the block
    ends without a ``state.json`` (so probing a missing thread leaves no
    ``<thread_id>/.lock`` behind).
    """
    thread_id = validate_thread_id(thread_id)
    lock_timeout = (
        _thread_lock_timeout()
        if timeout is None
        else _coerce_timeout(timeout, DEFAULT_THREAD_LOCK_TIMEOUT)
    )
    path = thread_lock_path(home, thread_id)
    with ExitStack() as stack:
        try:
            stack.enter_context(file_lock(path, timeout=lock_timeout))
        except TimeoutError as exc:
            raise TimeoutError(
                f"timed out after {lock_timeout:g}s waiting for thread "
                f"{thread_id!r} lock: {path}"
            ) from exc
        try:
            yield path
        finally:
            if cleanup_if_unused:
                _remove_unused_thread_dir(path)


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
    suffix = f"-{stamp}-{uuid.uuid4().hex[:8]}"
    # Keep the whole id within THREAD_ID_MAX_LEN (the suffix is fixed-length).
    return f"{base[: THREAD_ID_MAX_LEN - len(suffix)]}{suffix}"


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


def _thread_not_found(home: str | Path, thread_id: str) -> FileNotFoundError:
    path = state_path(home, thread_id)
    return FileNotFoundError(
        f"thread {thread_id!r} not found: {path} does not exist "
        f"(threads live under {threads_root(home)})"
    )


def load_state(home: str | Path, thread_id: str) -> dict:
    path = state_path(home, thread_id)
    if not path.is_file():
        raise _thread_not_found(home, thread_id)
    return json.loads(path.read_text(encoding="utf-8"))


# --------------------------------------------------------------------------- #
# runner
# --------------------------------------------------------------------------- #

def to_result(state: dict) -> dict:
    return {field: state.get(field) for field in _RESULT_FIELDS}


def _failed_snapshot(state: dict, exc: BaseException) -> dict:
    """State persisted when the graph (or its setup) blows up mid-run."""
    log = list(state.get("log") or [])
    log.append(f"invoke_error: {type(exc).__name__}: {exc}")
    return {**state, "status": "failed", "log": log}


def _save_failure_snapshot(
    home: str | Path, thread_id: str, state: dict, exc: BaseException
) -> None:
    """Best-effort snapshot; a failing save must never mask the original error."""
    try:
        save_state(home, thread_id, _failed_snapshot(state, exc))
    except Exception as save_exc:  # noqa: BLE001 - the original exception wins
        print(
            f"bugfix-loop: error: could not persist the failure snapshot for "
            f"thread {thread_id!r}: {save_exc}",
            file=sys.stderr,
        )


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
    with thread_lock(home, thread_id):
        # ``.lock`` itself lives in this directory and must not count as payload.
        if artifacts_dir.exists() and any(
            child.name != LOCK_FILENAME for child in artifacts_dir.iterdir()
        ):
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
        # Checkpoint the thread before the graph runs so a crash mid-invoke
        # still leaves something on disk (overwritten by the failure snapshot).
        save_state(home, thread_id, state)

        config = {"recursion_limit": _recursion_limit(state)}
        try:
            graph = build_graph(llm or get_llm())
            result = graph.invoke(state, config=config)
            if auto_approve and result.get("status") == "awaiting_approval":
                result = graph.invoke({**result, "phase": "finalize"}, config=config)
        except Exception as exc:
            # The snapshot save happens while the thread lock is still held.
            _save_failure_snapshot(home, thread_id, state, exc)
            raise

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
    # The existence decision lives inside the lock: a concurrent ``run`` may
    # still be initialising this thread (lock held, state not yet written).
    # ``cleanup_if_unused`` removes a freshly created empty thread dir again
    # when there turns out to be no state to resume.
    with thread_lock(home, thread_id, cleanup_if_unused=True):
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
            # Append-only audit trail; ``reject_reason`` only keeps the latest.
            state["log"] = [*(state.get("log") or []), f"resume: {note}"]

        config = {"recursion_limit": _recursion_limit(state)}
        try:
            graph = build_graph(llm or get_llm())
            result = graph.invoke(state, config=config)
        except Exception as exc:
            _save_failure_snapshot(home, thread_id, state, exc)
            raise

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
