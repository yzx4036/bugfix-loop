"""Thread persistence and the high-level task runner.

A *thread* is one bug-fix run.  Its full state lives in
``<home>/.bugfix-loop/threads/<thread_id>/state.json``; that file is the
cross-process checkpoint shared by ``run`` / ``resume`` / ``inspect``, which
is what lets human approval live in the CLI instead of a graph interrupt.

Storage, the thread lock and the apply/revert engine come from
``loop_graph_core`` (``store`` / ``session`` / ``toolkit.apply``); this module
keeps the thread-shaped glue and the bugfix-loop specific extensions: the
``schema_version`` stamp with its migration table, ``BUGFIX_THREAD_LOCK_TIMEOUT``
handling, the file-based repository lock, and the ``mode`` based human gate.
"""

from __future__ import annotations

import json
import math
import os
import re
import shutil
import stat
import sys
import threading
import time
import uuid
from contextlib import ExitStack, contextmanager
from pathlib import Path

from loop_graph_core import session as _session
from loop_graph_core import store as _store
from loop_graph_core.toolkit import apply as _patch_apply

from .graph import build_graph, router_targets
from .llm import get_llm
from .nodes import DEFAULT_MAX_ATTEMPTS
from .task import DagSpec, TaskSpec, check_task_types as _check_task_types, validate_dag
from .tools import patch_unavailable_reason, safe_repo_path

THREADS_DIRNAME = ".bugfix-loop"

#: Version of the on-disk ``state.json`` schema.  Threads written before the
#: field existed are treated as version 1.  Bump this whenever a persisted
#: field changes shape and register a migration step below.
STATE_SCHEMA_VERSION = 1

#: Migration steps keyed by the version they upgrade *from* (v -> v + 1).
_STATE_MIGRATIONS: dict[int, object] = {}

#: No state size cap locally: the upstream default guard (256 KB) would
#: reject states this project has always been able to persist.
_UNLIMITED_STATE_BYTES = sys.maxsize


#: thread ids become directory names: path-safe characters only, no ``..``.
THREAD_ID_RE = re.compile(r"[A-Za-z0-9._-]+")
THREAD_ID_MAX_LEN = 60

#: Lock file living next to ``state.json``; never part of the thread payload.
LOCK_FILENAME = _store.LOCK_FILE

#: Default upper bound (seconds) for waiting on a thread lock.
DEFAULT_THREAD_LOCK_TIMEOUT = _store.DEFAULT_LOCK_TIMEOUT_S

#: Upper bound for the in-process mutex wait (see ``file_lock``): keeps huge
#: finite timeouts from overflowing ``threading.Lock.acquire``.
_MAX_MUTEX_WAIT = 3600.0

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

#: Task fields that must be strings when present (validated in task.py).

#: Optional project-level config (task fields always win over it).
PROJECT_CONFIG_FILENAME = ".bugfix-loop.toml"


# --------------------------------------------------------------------------- #
# paths
# --------------------------------------------------------------------------- #

def threads_root(home: str | Path) -> Path:
    return _store.threads_root(Path(home).expanduser(), THREADS_DIRNAME)


def validate_thread_id(thread_id: str) -> str:
    """Reject thread ids that could escape the threads directory or overflow it.

    Kept local instead of ``store.validate_thread_id``: this project caps ids
    at 60 characters and forbids ``..`` anywhere, while the upstream regex
    allows up to 64 and only rejects ids that fail its pattern.
    """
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
    return thread_dir(home, thread_id) / _store.STATE_FILE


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
#
# ``thread_lock`` (below the helpers) is loop_graph_core's implementation.
# The bare-file lock kept here backs the repository lock
# (``repo_lock_path``) and the machine-global device locks
# (``adapters.device_lock_path``): upstream only models a lock on
# ``<directory>/.lock``, not an arbitrary lock file.

if os.name == "nt":  # Windows branch: exercised by the windows-latest CI job
    import msvcrt

    _LOCK_IMPL = "msvcrt"

    def _try_lock(fd: int) -> None:
        os.lseek(fd, 0, os.SEEK_SET)
        # Lock a byte that exists (same as loop_graph_core.store): writing to an
        # empty file avoids locking a region past EOF, which another holder's
        # byte-range lock would reject with PermissionError on write.
        if os.fstat(fd).st_size == 0:
            os.write(fd, b"\0")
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


#: Per-path mutexes serialising threads of *this* process.  OS advisory locks
#: alone are not a reliable intra-process mutex: ``flock`` is per open file
#: description and Windows ``msvcrt`` byte-range locks are granted per handle,
#: so two threads opening the same lock file can both believe they hold it.
#: Keys are normalised paths; the dict is bounded by the number of distinct
#: lock files a process ever touches.
_process_locks: dict[str, threading.Lock] = {}
_process_locks_guard = threading.Lock()


def _process_lock_for(path: Path) -> threading.Lock:
    """One mutex per lock-file path (case-insensitive on Windows)."""
    key = os.path.normcase(os.path.abspath(os.fspath(path)))
    with _process_locks_guard:
        lock = _process_locks.get(key)
        if lock is None:
            lock = _process_locks[key] = threading.Lock()
        return lock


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

    Takes a process-wide mutex for the path first (OS locks do not reliably
    exclude threads of one process, see ``_process_lock_for``), then polls a
    non-blocking OS lock (``fcntl.flock`` on POSIX, ``msvcrt.locking`` on
    Windows).  Raises ``TimeoutError`` once ``timeout`` seconds elapse.
    """
    path = Path(path)
    timeout = _coerce_timeout(timeout, DEFAULT_THREAD_LOCK_TIMEOUT)
    deadline = time.monotonic() + timeout
    mutex = _process_lock_for(path)
    # The mutex only spans a short critical section, and Lock.acquire()
    # overflows on huge finite timeouts (it converts them to a platform
    # timestamp), so the wait is clamped instead of unbounded.
    if not mutex.acquire(timeout=min(timeout, _MAX_MUTEX_WAIT)):
        raise TimeoutError(
            f"timed out after {timeout:g}s waiting for the file lock: {path}"
        )
    try:
        fd = _acquire_lock(path, timeout=max(0.0, deadline - time.monotonic()))
        try:
            yield path
        finally:
            _release_lock(fd)
            os.close(fd)
    finally:
        mutex.release()


def _remove_unused_thread_dir(lock_path: Path) -> None:
    """Drop ``<thread_dir>/.lock`` + the dir when no state was ever written.

    Runs while the lock is still held: waiters notice the unlinked inode and
    retry on the fresh path (see ``_acquire_lock``), so the lock cannot split
    into two independent inodes.  Best effort: on Windows an open lock file
    cannot be deleted.
    """
    directory = lock_path.parent
    try:
        if (directory / _store.STATE_FILE).exists():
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

    Thin wrapper over ``loop_graph_core.store.thread_lock`` (same
    ``<thread_dir>/.lock`` advisory lock).  ``timeout`` defaults to
    ``BUGFIX_THREAD_LOCK_TIMEOUT`` (seconds, default 10); non-finite or
    negative values fall back to the default.  With ``cleanup_if_unused`` the
    thread directory is removed again when the block ends without a
    ``state.json`` (so probing a missing thread leaves no ``<thread_id>/.lock``
    behind).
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
            stack.enter_context(
                _store.thread_lock(
                    path.parent,
                    timeout_s=lock_timeout,
                    cleanup_if_unused=cleanup_if_unused,
                )
            )
        except _store.LockTimeoutError as exc:
            raise TimeoutError(
                f"timed out after {lock_timeout:g}s waiting for thread "
                f"{thread_id!r} lock: {path}"
            ) from exc
        yield path


# --------------------------------------------------------------------------- #
# task input / thread ids
# --------------------------------------------------------------------------- #

def load_project_config(repo: str | Path) -> dict:
    """Read ``<repo>/.bugfix-loop.toml`` into task-field-shaped defaults.

    Recognised keys (all optional)::

        [test]
        timeout = 600        # -> test_timeout
        repeat = 3           # -> repeat
        adapter = "shell"    # -> adapter
        ignore = ["Library", "Temp"]  # -> ignore

        [dag]                # -> dag (per-task stage graph, #30)
        entry = "intake"
        [[dag.nodes]]
        stage = "intake"
        # ...

    Task fields always win over these defaults.  On Python 3.10 (no
    ``tomllib``) the config is skipped with a stderr warning instead of
    failing the run.
    """
    path = Path(repo).expanduser() / PROJECT_CONFIG_FILENAME
    if not path.is_file():
        return {}
    try:
        import tomllib
    except ModuleNotFoundError:  # Python 3.10: no stdlib TOML parser
        print(
            f"bugfix-loop: warning: {PROJECT_CONFIG_FILENAME} ignored "
            "(TOML config needs Python 3.11+)",
            file=sys.stderr,
        )
        return {}
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ValueError(f"cannot read {path}: {exc}") from exc
    test = data.get("test") or {}
    if not isinstance(test, dict):
        raise ValueError(f"{path}: [test] must be a table")
    config: dict = {}
    for key, field in (("timeout", "test_timeout"), ("repeat", "repeat"), ("adapter", "adapter")):
        if key in test:
            config[field] = test[key]
    if "ignore" in test:
        config["ignore"] = test["ignore"]
    dag = data.get("dag")
    if dag is not None:
        if not isinstance(dag, dict):
            raise ValueError(f"{path}: [dag] must be a table")
        config["dag"] = dag
    return config


def _apply_project_config(task: dict, config: dict) -> dict:
    """Fill task fields from project config (explicit task fields win)."""
    merged = dict(task)
    for key, value in config.items():
        merged.setdefault(key, value)
    return merged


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

def save_state(home: str | Path, thread_id: str, state: dict) -> Path:
    """Persist ``state`` atomically, minus private keys (e.g. ``_llm``).

    The serialisable view comes from ``loop_graph_core.session`` and the
    atomic write from ``loop_graph_core.store``; stamping ``schema_version``
    is this project's extension.
    """
    try:
        clean = _session.persistable_state(state)
    except _session.SessionError as exc:
        raise ValueError(str(exc)) from exc
    clean["schema_version"] = STATE_SCHEMA_VERSION
    path = state_path(home, thread_id)
    _store.save_state(path.parent, clean, max_bytes=_UNLIMITED_STATE_BYTES)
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
    return migrate_state(_store.load_state(thread_dir(home, thread_id)), thread_id)


def migrate_state(state: dict, thread_id: str = "?") -> dict:
    """Upgrade ``state`` to :data:`STATE_SCHEMA_VERSION`, or refuse loudly.

    A missing version means a legacy thread (version 1).  Newer versions are
    rejected instead of being silently misread, and every downgrade step must
    exist in ``_STATE_MIGRATIONS``.
    """
    version = state.get("schema_version", 1)
    if isinstance(version, bool) or not isinstance(version, int) or version < 1:
        raise ValueError(
            f"thread {thread_id!r} has an invalid schema_version: {version!r}"
        )
    if version > STATE_SCHEMA_VERSION:
        raise ValueError(
            f"thread {thread_id!r} was written by a newer bugfix-loop "
            f"(schema_version={version}, this build supports up to "
            f"{STATE_SCHEMA_VERSION}); upgrade the CLI to open it"
        )
    migrated = dict(state)
    while version < STATE_SCHEMA_VERSION:
        step = _STATE_MIGRATIONS.get(version)
        if step is None:
            raise ValueError(
                f"thread {thread_id!r} has schema_version={version} but no "
                f"migration step to {version + 1} is registered"
            )
        migrated = step(migrated)
        version += 1
    migrated["schema_version"] = STATE_SCHEMA_VERSION
    # Older checkpoints have no blackboard: a node's first patch must still go
    # through merge_shared (size limit, versioning), not a raw assignment.
    migrated.setdefault("shared", {"version": 0, "values": {}, "history": []})
    return migrated


# --------------------------------------------------------------------------- #
# runner
# --------------------------------------------------------------------------- #

def to_result(state: dict) -> dict:
    return _session.project(state, _RESULT_FIELDS)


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


# ``run_task`` / ``resume`` stay local instead of using ``session.run_thread``
# / ``resume_thread``: this project's human gate is the ``mode`` field (fix /
# finalize / rework) rather than ``entry_mode``, the failure snapshot keeps its
# ``invoke_error`` audit line, and a thread conflict must stay a ``ValueError``
# -- all part of the CLI/state contract.  The reusable pieces (persistable
# view, result projection, thread lock, atomic state writes) are the
# framework's.

def _opencode_session_id() -> str:
    """Session id injected by OpenCode's shell tool (empty outside OpenCode)."""
    return (os.environ.get("OPENCODE_SESSION_ID") or "").strip()


def _dag_from_state(state: dict):
    """The DAG persisted in a thread's state (None = the default graph)."""
    raw = state.get("dag")
    return DagSpec.from_dict(raw) if raw else None


def run_task(
    task_path: str | Path,
    home: str | Path = ".",
    thread_id: str | None = None,
    auto_approve: bool = False,
    max_attempts: int | None = None,
    llm=None,
    session_id: str | None = None,
) -> dict:
    """Run one task to a terminal state (or the human gate) and persist it.

    ``session_id`` records the OpenCode session that launched the run so the
    TUI plugin can attribute the thread (default: ``OPENCODE_SESSION_ID``).
    """
    task = load_task(task_path)
    task = _apply_project_config(task, load_project_config(task.get("repo") or "."))
    _check_task_types(task)
    spec = TaskSpec.from_task_dict(task)
    # The state keeps the resolved budget (load_task no longer injects it, so
    # the explicit flag stays truthful -- rev32 M3).
    task.setdefault("max_attempts", spec.max_attempts)
    if spec.dag is not None:
        # Fail before opening a thread: a bad DAG is a task error, not a run.
        # A cyclic DAG needs an explicit retry budget (rev31 M3).
        validate_dag(
            spec.dag,
            max_attempts=spec.max_attempts if spec.max_attempts_explicit else None,
            router_targets=router_targets(),
        )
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
            "mode": "fix",
            "attempts": 0,
            "thread_id": thread_id,
            "artifacts_dir": str(artifacts_dir),
            "artifacts": [],
            "log": [],
        }
        # Attribution is written from trusted sources only: a task.json field
        # must never impersonate an OpenCode session (review rev22, M1).
        state.pop("session_id", None)
        # A task.json cannot pre-seed the blackboard either (rev31 M5): the
        # initial board is always empty, so every write goes through the reducer.
        state.pop("shared", None)
        state["shared"] = {"version": 0, "values": {}, "history": []}
        recorded_session = _opencode_session_id() if session_id is None else session_id.strip()
        if recorded_session:
            state["session_id"] = recorded_session
        if spec.dag is not None:
            # Persist the actual DAG so inspect / resume use the same graph.
            state["dag"] = spec.dag.to_dict()
        # The plugin compares this absolute path; task repo may stay "." (M5).
        state["project_dir"] = str(Path(task.get("repo") or ".").expanduser().resolve())
        # Checkpoint the thread before the graph runs so a crash mid-invoke
        # still leaves something on disk (overwritten by the failure snapshot).
        save_state(home, thread_id, state)

        config = {"recursion_limit": _recursion_limit(state)}
        try:
            active_llm = llm or get_llm()
            state["llm_provider"] = getattr(active_llm, "name", None) or type(active_llm).__name__
            graph = build_graph(active_llm, dag=spec.dag)
            result = graph.invoke(state, config=config)
            if auto_approve and result.get("status") == "awaiting_approval":
                result = graph.invoke({**result, "mode": "finalize"}, config=config)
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
            state["mode"] = "finalize"
        else:
            state["mode"] = "rework"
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
            graph = build_graph(llm or get_llm(), dag=_dag_from_state(state))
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
        "artifact_manifest": state.get("artifact_manifest") or [],
        "log": log[-10:],
    }


# --------------------------------------------------------------------------- #
# patch application (apply subcommand)
# --------------------------------------------------------------------------- #
#
# Applying a patch writes the repository, so it needs two locks: the thread
# lock (state is read-modify-written) and a repo-scoped lock shared by every
# thread that targets the same repository.  Lock order is always
# thread -> repo in every entry point, never the reverse.
#
# ``_apply_locked`` composes the upstream ``toolkit.apply`` helpers
# (validation, backend cross-check, manifest, backups, rollback, mode fix-up)
# rather than calling ``apply_patch`` wholesale: the thread state
# (``apply_output`` / ``backup_dir`` / applied flags) is committed under the
# same lock, and the check/apply commands stay visible step by step in the
# CLI output.

#: Directory (under ``<home>/.bugfix-loop``) holding repo-scoped lock files.
LOCKS_DIRNAME = _store.LOCKS_DIRNAME

#: Directory (under a thread dir) holding per-apply manifests and backups.
BACKUP_DIRNAME = "backup"

#: Git file modes this project is willing to materialise.
_MODE_TO_CHMOD = _patch_apply.MODE_TO_CHMOD

#: The apply/revert engine lives in ``loop_graph_core.toolkit.apply``; these
#: aliases keep the historical private names used by the glue below (and by
#: the tests) while the implementation itself is upstream.
_file_mode = _patch_apply._file_mode
_assert_no_symlink = _patch_apply._assert_no_symlink
_validate_patch_for_apply = _patch_apply._validate_patch_for_apply
_run_patch_cmd = _patch_apply._run_patch_cmd
_patch_commands = _patch_apply._patch_commands
_backend_targets = _patch_apply._backend_targets
_manifest_item = _patch_apply._manifest_item
_verify_backup = _patch_apply._verify_backup
_rollback = _patch_apply._rollback


def repo_lock_path(home: str | Path, repo: str | Path) -> Path:
    """Lock file serialising apply/revert across threads on one repository.

    ``store.repo_lock_dir`` derives the same ``locks/repo-<sha256[:16]>`` path
    from the resolved repository; the ``.lock`` suffix keeps this project's
    single-file lock (a directory lock would not exclude an older process
    still running against the same repository).
    """
    lock_dir = _store.repo_lock_dir(
        Path(home).expanduser(), Path(repo), app_dir=THREADS_DIRNAME
    )
    return lock_dir.with_name(f"{lock_dir.name}.lock")


def _mode_matches(path: Path, mode: int) -> bool:
    """True when ``path`` carries ``mode`` (on Windows: the read-only bit).

    Windows has no POSIX permission bits: ``chmod`` only toggles the
    read-only flag and ``stat`` reports a synthetic mode (0o666 writable /
    0o444 read-only).  Comparing full modes there would reject every write,
    so only the one bit the platform actually stores is asserted.
    """
    actual = _file_mode(path)
    if os.name == "nt":
        return bool(actual & stat.S_IWRITE) == bool(mode & stat.S_IWRITE)
    return actual == mode


def _revert_locked(
    thread_id: str, home: str | Path, state: dict, repo: Path, dry_run: bool
) -> dict:
    """Restore the repository from the thread's backup manifest.

    The restore engine is upstream ``toolkit.apply.revert_patch``; the checks
    kept here are the thread-shaped ones: the persisted ``backup_dir`` must
    stay under this thread's backup root, and the dry-run result reports
    ``state["applied"]`` (the manifest has no such field).
    """
    backup_raw = state.get("backup_dir")
    if not backup_raw:
        raise ValueError(f"thread {thread_id!r} has no backup manifest to revert from")
    backup_root = (thread_dir(home, thread_id) / BACKUP_DIRNAME).resolve()
    backup_dir = Path(backup_raw).expanduser().resolve()
    # The persisted path is not trusted: it must stay under this thread's
    # backup root (protects against a tampered state/manifest).
    if backup_dir != backup_root and backup_root not in backup_dir.parents:
        raise ValueError(
            f"backup_dir escapes the thread backup root: {backup_dir} "
            f"(expected under {backup_root})"
        )
    manifest_path = backup_dir / _patch_apply.MANIFEST_FILE
    if not manifest_path.is_file():
        raise ValueError(f"backup manifest not found: {manifest_path}")

    result = _patch_apply.revert_patch(
        repo,
        # Address exactly ``backup_dir/manifest.json`` (already vetted above);
        # the upstream helper takes a root plus an apply id.
        backup_root=backup_dir.parent,
        apply_id=backup_dir.name,
        dry_run=dry_run,
        allow_write=state.get("allow_write") is True,
    )
    if dry_run:
        return {
            "thread_id": thread_id,
            "applied": bool(state.get("applied")),
            "dry_run": True,
            "files": list(result.files),
            "output": result.output,
        }

    state = dict(state)
    state["applied"] = False
    state["applied_files"] = []
    state["apply_output"] = result.output
    save_state(home, thread_id, state)
    return {
        "thread_id": thread_id,
        "applied": False,
        "dry_run": False,
        "files": list(result.files),
        "output": result.output,
    }


def _apply_locked(
    thread_id: str,
    home: str | Path,
    state: dict,
    repo: Path,
    *,
    dry_run: bool,
    revert: bool,
) -> dict:
    if state.get("status") != "done":
        raise ValueError(
            f"thread {thread_id!r} is not done (status={state.get('status')!r}); "
            "only approved, finished threads can be applied"
        )
    if state.get("approved") is not True:
        raise ValueError(
            f"thread {thread_id!r} is not approved (approved={state.get('approved')!r})"
        )
    if not dry_run and state.get("allow_write") is not True:
        raise ValueError(
            f"allow_write is not enabled for thread {thread_id!r}; refusing to write"
        )
    if revert:
        return _revert_locked(thread_id, home, state, repo, dry_run)

    patch = state.get("patch") or ""
    if not patch.strip():
        raise ValueError(f"thread {thread_id!r} has no patch to apply")
    parsed = _validate_patch_for_apply(patch, state.get("patch_files"))
    files = sorted(parsed)
    for rel in files:
        safe_repo_path(str(repo), rel)
        _assert_no_symlink(repo, rel)

    check_cmd, real_cmd, is_git = _patch_commands(repo)
    if not is_git:
        patch_problem = patch_unavailable_reason()
        if patch_problem:
            raise ValueError(f"cannot apply patch: {patch_problem}")
    code, output = _run_patch_cmd(check_cmd, repo, patch)
    if code != 0:
        raise ValueError(f"patch does not apply cleanly (dry run failed):\n{output}")
    # The parser must agree with what the backend actually writes, measured
    # by applying the patch in a throw-away copy (no self-certification).
    _backend_targets(repo, patch, parsed, real_cmd)
    if dry_run:
        return {
            "thread_id": thread_id,
            "applied": bool(state.get("applied")),
            "dry_run": True,
            "files": files,
            "output": output,
        }

    apply_id = time.strftime("%Y%m%dT%H%M%S", time.gmtime()) + "-" + uuid.uuid4().hex[:8]
    backup_dir = thread_dir(home, thread_id) / BACKUP_DIRNAME / apply_id
    items = [_manifest_item(repo, rel) for rel in files]
    manifest = {
        "apply_id": apply_id,
        "thread_id": thread_id,
        "repo": str(repo),
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "items": items,
    }
    backup_dir.mkdir(parents=True, exist_ok=True)
    (backup_dir / _patch_apply.MANIFEST_FILE).write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    # Phase 1: backups. The repository has not been written yet, so a bad
    # backup aborts here without any restore attempt.
    for item in items:
        if not item["existed_before"]:
            continue
        destination = backup_dir / item["backup"]
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(repo / item["path"], destination)
        _verify_backup(destination, item)

    # Phase 2: repository writes; any failure is rolled back from the manifest.
    try:
        for item in items:
            for directory in item["created_dirs"]:
                (repo / directory).mkdir(parents=True, exist_ok=True)

        code, real_output = _run_patch_cmd(real_cmd, repo, patch)
        output = f"{output}\n{real_output}"
        if code != 0:
            raise ValueError(f"patch application failed (exit {code}):\n{real_output}")

        for rel, (kind, mode) in parsed.items():
            if kind != "create" or mode not in _MODE_TO_CHMOD:
                continue
            expected = _MODE_TO_CHMOD[mode]
            target = repo / rel
            os.chmod(target, expected)
            if not _mode_matches(target, expected):
                raise ValueError(
                    f"failed to set mode {oct(expected)} on {rel} "
                    f"(got {oct(_file_mode(target))})"
                )

        state = dict(state)
        state["applied"] = True
        state["applied_files"] = files
        state["apply_output"] = output
        # Store the canonical path: callers (and error messages) resolve it
        # later, and an 8.3 short name on Windows would never compare equal.
        state["backup_dir"] = str(backup_dir.resolve())
        save_state(home, thread_id, state)
        return {
            "thread_id": thread_id,
            "applied": True,
            "dry_run": False,
            "files": files,
            "output": output,
        }
    except BaseException as exc:
        errors = _rollback(repo, backup_dir, items)
        if errors:
            raise ValueError(
                f"apply failed ({exc}) and rollback was incomplete: {'; '.join(errors)}"
            ) from exc
        raise


def apply(
    thread_id: str,
    home: str | Path = ".",
    dry_run: bool = True,
    revert: bool = False,
) -> dict:
    """Preview, write or revert an approved thread's patch.

    Locks are taken in the same order as every other entry point: the thread
    lock first, then the repository lock (``repo_lock_path``).
    """
    thread_id = validate_thread_id(thread_id)
    with thread_lock(home, thread_id, cleanup_if_unused=True):
        state = load_state(home, thread_id)
        repo_raw = state.get("repo")
        if not repo_raw:
            raise ValueError(f"thread {thread_id!r} has no repo path")
        repo = Path(repo_raw).expanduser().resolve()
        if not repo.is_dir():
            raise ValueError(f"repository does not exist: {repo}")
        with file_lock(repo_lock_path(home, repo), timeout=_thread_lock_timeout()):
            return _apply_locked(
                thread_id, home, state, repo, dry_run=dry_run, revert=revert
            )
