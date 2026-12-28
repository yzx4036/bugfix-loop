"""End-to-end tests for the bugfix loop.

Runs on the zero-dependency minigraph engine with the deterministic
``MockLLM``: no network, no pytest, no langgraph needed.

    PYTHONPATH=src python3 -m unittest discover -s tests -v

``python3`` is the POSIX spelling: on Windows use ``python``.  Subprocess test
commands inside the suite use ``sys.executable`` instead of either name.
"""

from __future__ import annotations

import contextlib
import io
import json
import math
import multiprocessing
import os
import shutil
import sys
import tempfile
import threading
import time
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import llm as llm_mod  # noqa: E402
from loop_graph_core import llm as _lg_llm  # noqa: E402
from bugfix_loop import adapters as adapters_mod  # noqa: E402
from bugfix_loop import runner as runner_mod  # noqa: E402
from bugfix_loop import tools as tools_mod  # noqa: E402
from bugfix_loop.llm import (  # noqa: E402
    AnthropicLLM,
    LLMPermanentError,
    LLMResponseError,
    LLMTransientError,
    MockLLM,
    OpenAICompatLLM,
)
from loop_graph_core.graph import (  # noqa: E402
    END as LOOP_END,
    GraphSpec,
    GraphSpecError,
    RecursionLimitError,
    run_graph,
)
from bugfix_loop.runner import (  # noqa: E402
    inspect as inspect_thread,
    load_state,
    run_task,
    resume,
    validate_thread_id,
)
from bugfix_loop.runtime import HAS_LANGGRAPH  # noqa: E402

#: The system ``patch`` backs verify/apply on non-git trees; tests that reach
#: it skip where it is unavailable (e.g. the windows-latest CI runner).
requires_patch = unittest.skipUnless(
    shutil.which("patch"), "system 'patch' command not available"
)

COMPUTE_PY = '''"""Score helper with an off-by-one defect."""


def score(records):
    return records[0] + len(records[1:])


def total(records):
    """Unrelated helper: keeps the fixture realistic for patch context."""
    return sum(records)
'''

#: A genuine defect test: the empty-input assertion is red on COMPUTE_PY and
#: green once MockLLM's guard-clause patch is applied.
TEST_PASS = '''import unittest

from src.compute import score


class ScoreTest(unittest.TestCase):
    def test_score(self):
        self.assertEqual(score([5, 6]), 6)

    def test_empty(self):
        self.assertEqual(score([]), 0)


if __name__ == "__main__":
    unittest.main()
'''

TEST_ALWAYS_GREEN = '''import unittest


class GreenTest(unittest.TestCase):
    def test_ok(self):
        self.assertTrue(True)
'''


TEST_FAIL = '''import unittest


class BrokenTest(unittest.TestCase):
    def test_broken(self):
        self.assertEqual(1, 2)
'''


# --------------------------------------------------------------------------- #
# helpers: local LLM stub server + real multiprocessing workers
# --------------------------------------------------------------------------- #


class _StubHandler(BaseHTTPRequestHandler):
    """Plays back ``server.plan`` step by step and counts requests."""

    def do_POST(self):  # noqa: N802 - http.server API
        server = self.server
        # Drain the request body first: closing a socket with unread data
        # makes Windows send RST instead of FIN, which surfaces as a spurious
        # ConnectionAbortedError (10053) on the client under load.
        length = int(self.headers.get("Content-Length") or 0)
        if length:
            self.rfile.read(length)
        with server.counter_lock:
            server.requests += 1
            index = server.requests - 1
        step = server.plan[min(index, len(server.plan) - 1)]
        if step.get("delay"):
            time.sleep(step["delay"])
        payload = step.get("body", "").encode("utf-8")
        self.send_response(step.get("status", 200))
        for key, value in step.get("headers", {}).items():
            self.send_header(key, value)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        try:
            self.wfile.write(payload)
        except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
            # The client hung up early (Windows reports WinError 10053 as
            # ConnectionAbortedError); nothing left to serve.
            pass

    def log_message(self, *args):  # silence per-request stderr noise
        pass


@contextlib.contextmanager
def stub_llm_server(plan):
    server = ThreadingHTTPServer(("127.0.0.1", 0), _StubHandler)
    server.plan = plan
    server.requests = 0
    server.counter_lock = threading.Lock()
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        host, port = server.server_address[:2]
        yield server, f"http://{host}:{port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def _wait_for(path, timeout=15.0):
    deadline = time.monotonic() + timeout
    while not Path(path).exists():
        if time.monotonic() > deadline:
            raise AssertionError(f"timed out waiting for {path}")
        time.sleep(0.01)


def _lock_is_held(lock_path) -> bool:
    """Probe an advisory lock from a second fd (separate fds conflict)."""
    fd = os.open(lock_path, os.O_RDWR)
    try:
        if os.name == "nt":  # Windows branch: exercised by the windows-latest CI job
            import msvcrt

            os.lseek(fd, 0, os.SEEK_SET)
            try:
                msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
            except OSError:
                return True
            os.lseek(fd, 0, os.SEEK_SET)
            msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
            return False
        import fcntl

        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            return True
        fcntl.flock(fd, fcntl.LOCK_UN)
        return False
    finally:
        os.close(fd)


def _hold_lock_worker(home, thread_id, marker, hold_seconds):
    """Child process: hold the thread lock, announce it, then sleep."""
    with runner_mod.thread_lock(home, thread_id, timeout=10):
        Path(marker).write_text("locked", encoding="utf-8")
        time.sleep(hold_seconds)


def _reject_worker(home, thread_id, reason, ready_dir, index, total):
    """Child process: file barrier, then reject the thread."""
    ready = Path(ready_dir)
    (ready / f"ready-{index}").write_text("1", encoding="utf-8")
    deadline = time.monotonic() + 15
    while len(list(ready.iterdir())) < total:
        if time.monotonic() > deadline:
            raise RuntimeError("barrier timeout")
        time.sleep(0.005)
    resume(thread_id, approved=False, reason=reason, home=home, llm=MockLLM())


def _slow_init_worker(home, thread_id, marker, go_path, backup_path):
    """Child process: hold the thread lock, then emulate run's first save."""
    with runner_mod.thread_lock(home, thread_id):
        Path(marker).write_text("locked", encoding="utf-8")
        _wait_for(go_path)
        state = json.loads(Path(backup_path).read_text(encoding="utf-8"))
        runner_mod.save_state(home, thread_id, state)


def _resume_worker(home, thread_id, reason, started_path, outcome_path):
    """Child process: resume the thread and report the outcome to the parent."""
    Path(started_path).write_text("started", encoding="utf-8")
    try:
        result = resume(
            thread_id, approved=False, reason=reason, home=home, llm=MockLLM()
        )
    except Exception as exc:  # noqa: BLE001 - report it to the parent process
        Path(outcome_path).write_text(
            f"error: {type(exc).__name__}: {exc}", encoding="utf-8"
        )
        raise
    Path(outcome_path).write_text(f"ok: {result.get('status')}", encoding="utf-8")


def _cleanup_race_worker(home, thread_id, marker, go_path, done_path):
    """Child: park between mkdir and os.open(.lock), then take the lock."""
    lock_path = runner_mod.thread_lock_path(home, thread_id)
    real_open = os.open
    paused = []

    def gated_open(path, flags, mode=0o777, *, dir_fd=None):
        if not paused and os.fspath(path) == str(lock_path):
            paused.append(True)
            Path(marker).write_text("paused", encoding="utf-8")
            _wait_for(go_path)
        if dir_fd is not None:
            return real_open(path, flags, mode, dir_fd=dir_fd)
        return real_open(path, flags, mode)

    with mock.patch.object(os, "open", gated_open):
        with runner_mod.thread_lock(home, thread_id, timeout=10):
            Path(done_path).write_text("done", encoding="utf-8")


def _mkdir_exists_race_worker(home, thread_id, marker, go_path, done_path):
    """Child: park inside mkdir(exist_ok=True) between EEXIST and is_dir()."""
    target = runner_mod.thread_lock_path(home, thread_id).parent
    real_is_dir = Path.is_dir
    paused = []

    def gated_is_dir(self):
        if not paused and self == target:
            paused.append(True)
            Path(marker).write_text("paused", encoding="utf-8")
            _wait_for(go_path)
        return real_is_dir(self)

    with mock.patch.object(Path, "is_dir", gated_is_dir):
        with runner_mod.thread_lock(home, thread_id, timeout=10):
            Path(done_path).write_text("done", encoding="utf-8")


_REJECT_EVENT_PREFIX = "resume: rejected by reviewer: "


def _audit_reasons(log):
    """Reject reasons from exact audit events (never arbitrary substrings)."""
    return [
        line[len(_REJECT_EVENT_PREFIX) :]
        for line in log
        if line.startswith(_REJECT_EVENT_PREFIX)
    ]


class _AlwaysTransientLLM(MockLLM):
    """Fails on every call, counting calls (the runner must not retry)."""

    def __init__(self):
        self.calls = 0

    def complete(self, system, user, *, json_mode=False):
        self.calls += 1
        raise LLMTransientError("stub transient failure", provider="stub", attempts=1)


class BugFixLoopTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.home = self.root / "home"
        self.home.mkdir()
        self.repo = self.root / "repo"
        (self.repo / "src").mkdir(parents=True)
        (self.repo / "tests").mkdir()
        (self.repo / "src" / "compute.py").write_text(COMPUTE_PY, encoding="utf-8")
        (self.repo / "tests" / "test_compute.py").write_text(TEST_PASS, encoding="utf-8")
        self.llm = MockLLM()

    def tearDown(self):
        self._tmp.cleanup()

    # -- helpers -------------------------------------------------------

    def write_task(self, **overrides) -> str:
        task = {
            "task_id": "offbyone",
            "repo": str(self.repo),
            "bug": "IndexError in score() when records is empty",
            "logs": (
                "Traceback (most recent call last):\n"
                '  File "src/compute.py", line 4, in score\n'
                "    return records[0] + len(records[1:])\n"
                "IndexError: list index out of range"
            ),
            "test_cmd": f'"{sys.executable}" -m unittest discover -s tests -q',
            "max_attempts": 3,
            "allow_write": False,
        }
        task.update(overrides)
        path = self.root / "task.json"
        path.write_text(json.dumps(task), encoding="utf-8")
        return str(path)

    def thread_state(self, thread_id: str) -> dict:
        return load_state(self.home, thread_id)

    # -- tests ---------------------------------------------------------

    @requires_patch
    def test_run_stops_at_gate(self):
        result = run_task(self.write_task(), home=self.home, llm=self.llm)
        self.assertEqual(result["status"], "awaiting_approval")
        state_file = self.home / ".bugfix-loop" / "threads" / result["thread_id"] / "state.json"
        self.assertTrue(state_file.is_file())

    @requires_patch
    def test_run_records_the_opencode_session_id(self):
        with mock.patch.dict(os.environ, {"OPENCODE_SESSION_ID": "ses_demo123"}):
            recorded = run_task(self.write_task(), home=self.home, llm=self.llm)
        self.assertEqual(
            self.thread_state(recorded["thread_id"])["session_id"], "ses_demo123"
        )
        explicit = run_task(
            self.write_task(), home=self.home, llm=self.llm, session_id="ses_explicit"
        )
        self.assertEqual(
            self.thread_state(explicit["thread_id"])["session_id"], "ses_explicit"
        )

    @requires_patch
    def test_run_without_opencode_session_omits_the_field(self):
        with mock.patch.dict(os.environ):
            os.environ.pop("OPENCODE_SESSION_ID", None)
            result = run_task(self.write_task(), home=self.home, llm=self.llm)
        self.assertNotIn("session_id", self.thread_state(result["thread_id"]))

    @requires_patch
    def test_task_json_cannot_impersonate_a_session(self):
        task = json.loads(Path(self.write_task()).read_text(encoding="utf-8"))
        task["session_id"] = "ses_victim"
        path = self.root / "evil-task.json"
        path.write_text(json.dumps(task), encoding="utf-8")
        with mock.patch.dict(os.environ):
            os.environ.pop("OPENCODE_SESSION_ID", None)
            result = run_task(str(path), home=self.home, llm=self.llm)
        self.assertNotIn("session_id", self.thread_state(result["thread_id"]))

    @requires_patch
    def test_project_dir_is_recorded_absolute(self):
        result = run_task(self.write_task(), home=self.home, llm=self.llm)
        project_dir = Path(self.thread_state(result["thread_id"])["project_dir"])
        self.assertTrue(project_dir.is_absolute())
        self.assertEqual(project_dir, self.repo.resolve())

    @requires_patch
    def test_run_seeds_an_empty_shared_board(self):
        task = json.loads(Path(self.write_task()).read_text(encoding="utf-8"))
        task["shared"] = {"version": 9, "values": {"fake": 1}, "history": []}
        path = self.root / "shared-task.json"
        path.write_text(json.dumps(task), encoding="utf-8")
        result = run_task(str(path), home=self.home, llm=self.llm)
        self.assertEqual(
            self.thread_state(result["thread_id"])["shared"],
            {"version": 0, "values": {}, "history": []},
        )

    def test_cyclic_dag_without_explicit_max_attempts_is_rejected(self):
        task = json.loads(Path(self.write_task()).read_text(encoding="utf-8"))
        task.pop("max_attempts", None)
        task["dag"] = {
            "entry": "locate",
            "nodes": [
                {"stage": "locate", "next": ["verify"]},
                {"stage": "verify"},
                {"stage": "review"},
                {"stage": "gate"},
                {"stage": "finalize"},
                {"stage": "escalate"},
            ],
        }
        path = self.root / "cyclic-task.json"
        path.write_text(json.dumps(task), encoding="utf-8")
        with self.assertRaises(ValueError) as ctx:
            run_task(str(path), home=self.home, llm=self.llm)
        self.assertIn("cycle", str(ctx.exception))
        # rejected before a thread is opened
        threads = self.home / ".bugfix-loop" / "threads"
        self.assertEqual(list(threads.glob("*")) if threads.exists() else [], [])

    # -- iteration 05: state schema versioning -------------------------

    def _write_raw_state(self, thread_id, state):
        path = runner_mod.state_path(self.home, thread_id)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(state), encoding="utf-8")

    def test_legacy_state_without_version_is_migrated(self):
        self._write_raw_state("legacy", {"status": "done", "log": []})
        state = load_state(self.home, "legacy")
        self.assertEqual(state["schema_version"], runner_mod.STATE_SCHEMA_VERSION)

    def test_newer_state_version_is_rejected(self):
        future = runner_mod.STATE_SCHEMA_VERSION + 1
        self._write_raw_state("future", {"schema_version": future})
        with self.assertRaises(ValueError) as raised:
            load_state(self.home, "future")
        self.assertIn(str(future), str(raised.exception))
        self.assertIn(str(runner_mod.STATE_SCHEMA_VERSION), str(raised.exception))

    def test_invalid_state_version_is_rejected(self):
        for bad in (0, -1, "2", True):
            with self.subTest(bad=bad):
                self._write_raw_state("bad", {"schema_version": bad})
                with self.assertRaises(ValueError):
                    load_state(self.home, "bad")

    def test_migration_steps_run_in_order(self):
        self._write_raw_state("mig", {"schema_version": 1, "trace": []})
        calls = []

        def step_one(state):
            calls.append(1)
            return {**state, "trace": [*state["trace"], "one"]}

        def step_two(state):
            calls.append(2)
            return {**state, "trace": [*state["trace"], "two"]}

        with mock.patch.object(runner_mod, "STATE_SCHEMA_VERSION", 3), \
                mock.patch.dict(runner_mod._STATE_MIGRATIONS, {1: step_one, 2: step_two}):
            state = load_state(self.home, "mig")
        self.assertEqual(calls, [1, 2])
        self.assertEqual(state["trace"], ["one", "two"])
        self.assertEqual(state["schema_version"], 3)

    def test_missing_migration_step_is_an_error(self):
        self._write_raw_state("gap", {"schema_version": 1})
        with mock.patch.object(runner_mod, "STATE_SCHEMA_VERSION", 2):
            with self.assertRaises(ValueError) as raised:
                load_state(self.home, "gap")
        self.assertIn("no migration step", str(raised.exception))

    def test_save_state_stamps_version(self):
        runner_mod.save_state(self.home, "stamped", {"status": "running"})
        raw = json.loads(
            runner_mod.state_path(self.home, "stamped").read_text(encoding="utf-8")
        )
        self.assertEqual(raw["schema_version"], runner_mod.STATE_SCHEMA_VERSION)

    def test_save_state_error_contract(self):
        # A non-serialisable view from the framework maps to ValueError...
        with mock.patch.object(
            runner_mod._session,
            "persistable_state",
            side_effect=runner_mod._session.SessionError("not persistable"),
        ):
            with self.assertRaises(ValueError) as raised:
                runner_mod.save_state(self.home, "bad", {"status": "running"})
        self.assertIn("not persistable", str(raised.exception))
        # ...while store failures stay RuntimeError subclasses (CLI exit 1).
        with mock.patch.object(
            runner_mod._store,
            "save_state",
            side_effect=runner_mod._store.StoreError("disk full"),
        ):
            with self.assertRaises(RuntimeError):
                runner_mod.save_state(self.home, "bad", {"status": "running"})

    def test_oversized_state_is_accepted(self):
        # The upstream default caps state at 256 KiB; this project's contract
        # has no cap, so a larger state must round-trip.
        payload = "x" * 300_000
        runner_mod.save_state(self.home, "big", {"status": "running", "blob": payload})
        self.assertEqual(runner_mod.load_state(self.home, "big")["blob"], payload)

    def test_thread_lock_roundtrip(self):
        thread_id = "lock-roundtrip"
        with runner_mod.thread_lock(self.home, thread_id):
            lock_path = runner_mod.thread_lock_path(self.home, thread_id)
            self.assertTrue(lock_path.is_file())
            if os.name == "nt":
                # The upstream Windows implementation writes a NUL byte so
                # msvcrt.locking has a byte range to lock.
                self.assertGreater(lock_path.stat().st_size, 0)
        with runner_mod.thread_lock(self.home, thread_id):  # re-acquire
            pass

    # -- iteration 05: adapters, sandbox ignores, timeout, repeat -------

    def test_bugfixignore_excludes_from_sandbox(self):
        (self.repo / "build").mkdir()
        (self.repo / "build" / "junk.bin").write_text("x", encoding="utf-8")
        (self.repo / "keep.log").write_text("x", encoding="utf-8")
        (self.repo / ".bugfixignore").write_text(
            "# comment\nbuild/\n*.log\n", encoding="utf-8"
        )
        with tools_mod.repo_sandbox(self.repo) as sandbox:
            self.assertFalse((sandbox / "build").exists())
            self.assertFalse((sandbox / "keep.log").exists())
            self.assertTrue((sandbox / "src" / "compute.py").exists())

    def test_sandbox_without_bugfixignore_keeps_dirs(self):
        (self.repo / "build").mkdir()
        (self.repo / "build" / "junk.bin").write_text("x", encoding="utf-8")
        with tools_mod.repo_sandbox(self.repo) as sandbox:
            self.assertTrue((sandbox / "build" / "junk.bin").exists())

    def test_grep_repo_honours_bugfixignore(self):
        (self.repo / "generated").mkdir()
        (self.repo / "generated" / "gen.py").write_text("NEEDLE = 1\n", encoding="utf-8")
        (self.repo / "src" / "compute.py").write_text("NEEDLE = 2\n", encoding="utf-8")
        before = {Path(hit["file"]).as_posix() for hit in tools_mod.grep_repo(self.repo, "NEEDLE")}
        self.assertIn("generated/gen.py", before)
        (self.repo / ".bugfixignore").write_text("generated\n", encoding="utf-8")
        after = {Path(hit["file"]).as_posix() for hit in tools_mod.grep_repo(self.repo, "NEEDLE")}
        self.assertEqual(after, {"src/compute.py"})

    def test_grep_repo_skips_thread_state(self):
        thread = self.repo / ".bugfix-loop" / "threads" / "x"
        thread.mkdir(parents=True)
        (thread / "patch-1.diff").write_text("NEEDLE = 1\n", encoding="utf-8")
        (self.repo / "src" / "compute.py").write_text("NEEDLE = 2\n", encoding="utf-8")
        files = {
            Path(hit["file"]).as_posix()
            for hit in tools_mod.grep_repo(self.repo, "NEEDLE")
        }
        self.assertEqual(files, {"src/compute.py"})

    def test_grep_repo_skips_thread_state_case_insensitively(self):
        thread = self.repo / ".BugFix-Loop" / "threads" / "x"
        thread.mkdir(parents=True)
        (thread / "patch-1.diff").write_text("NEEDLE = 1\n", encoding="utf-8")
        (self.repo / "src" / "compute.py").write_text("NEEDLE = 2\n", encoding="utf-8")
        files = {
            Path(hit["file"]).as_posix()
            for hit in tools_mod.grep_repo(self.repo, "NEEDLE")
        }
        if os.name == "nt":
            # Windows paths are case-insensitive: the directory is still state.
            self.assertEqual(files, {"src/compute.py"})
        else:
            # POSIX stays case-sensitive: .BugFix-Loop is a different directory.
            self.assertIn(".BugFix-Loop/threads/x/patch-1.diff", files)

    def test_grep_repo_keeps_files_named_like_skipped_dirs(self):
        (self.repo / "src" / "build").write_text("NEEDLE = 3\n", encoding="utf-8")
        files = {
            Path(hit["file"]).as_posix()
            for hit in tools_mod.grep_repo(self.repo, "NEEDLE")
        }
        self.assertIn("src/build", files)

    def test_bugfixignore_matches_directory_globs(self):
        (self.repo / "logs").mkdir()
        (self.repo / "logs" / "a.log").write_text("x", encoding="utf-8")
        (self.repo / "logs" / "keep.txt").write_text("x", encoding="utf-8")
        (self.repo / ".bugfixignore").write_text("logs/*.log\n", encoding="utf-8")
        with tools_mod.repo_sandbox(self.repo) as sandbox:
            self.assertFalse((sandbox / "logs" / "a.log").exists())
            self.assertTrue((sandbox / "logs" / "keep.txt").exists())

    @requires_patch
    def test_test_timeout_is_enforced(self):
        task = self.write_task(
            test_cmd=f'"{sys.executable}" -c "import time; time.sleep(5)"',
            test_timeout=1,
            max_attempts=1,
        )
        result = run_task(task, home=self.home, llm=self.llm)
        self.assertEqual(result["status"], "failed")
        state = self.thread_state(result["thread_id"])
        self.assertIn("timeout after 1s", state.get("verify_output") or "")

    @requires_patch
    def test_repeat_requires_consecutive_green(self):
        (self.repo / "flaky.py").write_text(
            "import pathlib, sys\n"
            "p = pathlib.Path('count.txt')\n"
            "n = int(p.read_text()) if p.exists() else 0\n"
            "p.write_text(str(n + 1))\n"
            "sys.exit(1 if (n + 1) % 2 == 1 else 0)\n",
            encoding="utf-8",
        )
        test_cmd = f'"{sys.executable}" flaky.py'
        # odd run = red, even run = green: pre-patch(1) red, post-patch(2) green,
        # post-patch(3) red -> repeat=2 must fail on the second iteration.
        result = run_task(
            self.write_task(test_cmd=test_cmd, repeat=2, max_attempts=1),
            home=self.home,
            llm=self.llm,
        )
        self.assertEqual(result["status"], "failed")
        state = self.thread_state(result["thread_id"])
        self.assertTrue(
            any("iteration 2/2" in line for line in state.get("log") or []),
            state.get("log"),
        )
        # Control: one run is enough when repeat is unset.
        control = run_task(
            self.write_task(test_cmd=test_cmd, max_attempts=1),
            home=self.home,
            llm=self.llm,
        )
        self.assertEqual(control["status"], "awaiting_approval")

    def test_project_config_fills_defaults_and_task_wins(self):
        if sys.version_info < (3, 11):
            self.skipTest("TOML config needs Python 3.11+")
        (self.repo / ".bugfix-loop.toml").write_text(
            "[test]\nrepeat = 2\ntimeout = 600\nignore = [\"Library\"]\n",
            encoding="utf-8",
        )
        config = runner_mod.load_project_config(self.repo)
        self.assertEqual(
            config,
            {"repeat": 2, "test_timeout": 600, "ignore": ["Library"]},
        )
        merged = runner_mod._apply_project_config({"repeat": 1}, config)
        self.assertEqual(merged["repeat"], 1)          # task field wins
        self.assertEqual(merged["test_timeout"], 600)  # config fills the gap

    def test_adapter_registry(self):
        calls = []

        def fake(cmd, *, cwd, timeout, max_output=20_000):
            calls.append((cmd, cwd, timeout))
            return 0, "ok"

        adapters_mod.register_test_adapter("fake-test", fake)
        try:
            self.assertIs(adapters_mod.get_test_adapter("fake-test"), fake)
            self.assertIn("fake-test", adapters_mod.adapter_names())
        finally:
            adapters_mod._ADAPTERS.pop("fake-test", None)
        with self.assertRaises(ValueError) as raised:
            adapters_mod.get_test_adapter("nope")
        self.assertIn("registered", str(raised.exception))

    @requires_patch
    def test_unknown_adapter_fails_verify(self):
        result = run_task(
            self.write_task(adapter="nope", max_attempts=1),
            home=self.home,
            llm=self.llm,
        )
        self.assertEqual(result["status"], "failed")
        state = self.thread_state(result["thread_id"])
        self.assertTrue(
            any("unknown test adapter" in line for line in state.get("log") or []),
            state.get("log"),
        )

    @requires_patch
    def test_artifacts_archived_and_manifest_in_inspect(self):
        (self.repo / "emit.py").write_text(
            "import pathlib, sys\n"
            "pathlib.Path('results.xml').write_text('<testsuite/>')\n"
            "print('x' * 30000)\n"
            "sys.exit(1)\n",
            encoding="utf-8",
        )
        task = self.write_task(
            test_cmd=f'"{sys.executable}" emit.py',
            artifact_globs=["results.xml"],
            max_attempts=1,
        )
        result = run_task(task, home=self.home, llm=self.llm)
        self.assertEqual(result["status"], "failed")
        state = self.thread_state(result["thread_id"])
        manifest = state.get("artifact_manifest") or []
        kinds = {entry["kind"] for entry in manifest}
        self.assertIn("text", kinds)
        self.assertIn("report", kinds)
        big = [entry for entry in manifest if entry["size"] > 20_000]
        self.assertTrue(big, manifest)
        self.assertTrue(Path(big[0]["path"]).is_file())
        self.assertGreater(Path(big[0]["path"]).stat().st_size, 20_000)
        self.assertLessEqual(len(state.get("verify_output") or ""), 20_000)
        summary = inspect_thread(result["thread_id"], home=self.home)
        self.assertEqual(
            [entry["path"] for entry in summary["artifact_manifest"]],
            [entry["path"] for entry in manifest],
        )

    def test_locate_evidence_feeds_fix_prompt(self):
        from bugfix_loop import nodes

        state = {
            "repo": str(self.repo),
            "bug": "IndexError in score() when records is empty",
            "logs": "IndexError: list index out of range",
            "_llm": self.llm,
        }
        located = nodes.locate(state)
        evidence = located.get("locate_evidence") or []
        self.assertTrue(evidence, located)
        self.assertLessEqual(len(evidence), nodes.MAX_EVIDENCE_FILES)
        files = [item["file"] for item in evidence]
        self.assertIn("src/compute.py", files)
        compute = next(item for item in evidence if item["file"] == "src/compute.py")
        self.assertIn("def score", compute["snippet"])

        captured = {}

        class RecordingLLM:
            def complete(self, system, user, *, json_mode=False):
                captured["system"] = system
                captured["user"] = user
                return (
                    "```diff\n"
                    "--- a/src/compute.py\n"
                    "+++ b/src/compute.py\n"
                    "@@ -1 +1 @@\n"
                    "-x\n"
                    "+y\n"
                    "```"
                )

        nodes.fix({**state, **located, "_llm": RecordingLLM()})
        self.assertIn("never invent paths", captured["system"])
        self.assertIn("Source evidence (real files):", captured["user"])
        self.assertIn("def score", captured["user"])

    def test_locate_evidence_skips_non_source_hits(self):
        from bugfix_loop import nodes

        thread = self.repo / ".bugfix-loop" / "threads" / "x"
        thread.mkdir(parents=True)
        (thread / "patch-1.diff").write_text(
            "-def score(records):\n+def score_fixed(records):\n", encoding="utf-8"
        )
        (self.repo / "notes.md").write_text("IndexError in score()\n", encoding="utf-8")
        located = nodes.locate(
            {
                "repo": str(self.repo),
                "bug": "IndexError in score()",
                "logs": "",
                "_llm": self.llm,
            }
        )
        files = [item["file"] for item in located["locate_evidence"]]
        self.assertIn("src/compute.py", files)
        self.assertNotIn("notes.md", files)
        self.assertFalse(any(name.startswith(".bugfix-loop") for name in files))

        captured = {}

        class RecordingLLM:
            def complete(self, system, user, *, json_mode=False):
                captured["user"] = user
                return '{"hypothesis": "h", "suspects": [], "evidence": []}'

        nodes.locate(
            {
                "repo": str(self.repo),
                "bug": "IndexError in score()",
                "logs": "",
                "_llm": RecordingLLM(),
            }
        )
        # the hit lines follow the same source-only rule as the snippets
        self.assertNotIn("notes.md", captured["user"])

    def test_locate_snippet_is_centred_on_the_hit(self):
        from bugfix_loop import nodes

        filler = "".join(f"filler_{i} = {i}\n" for i in range(400))
        (self.repo / "src" / "big.py").write_text(
            filler + "\ndef target_marker():\n    return 1\n", encoding="utf-8"
        )
        located = nodes.locate(
            {
                "repo": str(self.repo),
                "bug": "target_marker crashes",
                "logs": "",
                "_llm": self.llm,
            }
        )
        evidence = {item["file"]: item for item in located["locate_evidence"]}
        snippet = evidence["src/big.py"]["snippet"]
        self.assertIn("def target_marker", snippet)
        self.assertNotIn("filler_0 = 0", snippet)  # not the file head
        self.assertLessEqual(len(snippet), nodes.SNIPPET_CHARS)

    def test_task_numeric_fields_are_validated(self):
        from bugfix_loop.runner import load_task

        for field, bad in (("test_timeout", 0), ("repeat", -1), ("repeat", True)):
            with self.subTest(field=field, bad=bad):
                with self.assertRaises(ValueError):
                    load_task(self.write_task(**{field: bad}))

    def test_project_config_can_override_the_dag(self):
        from bugfix_loop.runner import load_project_config

        if sys.version_info < (3, 11):
            self.skipTest("TOML config needs Python 3.11+")

        (self.repo / ".bugfix-loop.toml").write_text(
            "[dag]\n"
            'entry = "intake"\n'
            "version = 1\n"
            "\n"
            "[[dag.nodes]]\n"
            'stage = "intake"\n'
            "\n"
            "[[dag.nodes]]\n"
            'stage = "finalize"\n',
            encoding="utf-8",
        )
        config = load_project_config(self.repo)
        self.assertEqual(config["dag"]["entry"], "intake")
        self.assertEqual(
            [node["stage"] for node in config["dag"]["nodes"]],
            ["intake", "finalize"],
        )
        # an explicit task dag still wins over the project config
        task = runner_mod._apply_project_config(
            {"dag": {"entry": "x", "nodes": [{"stage": "finalize"}]}}, config
        )
        self.assertEqual(task["dag"]["entry"], "x")
        # a malformed [dag] is rejected, not silently ignored
        (self.repo / ".bugfix-loop.toml").write_text("dag = []\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            load_project_config(self.repo)

    @requires_patch
    def test_approve_finalizes(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        self.assertEqual(first["status"], "awaiting_approval")
        result = resume(first["thread_id"], approved=True, home=self.home, llm=self.llm)
        self.assertEqual(result["status"], "done")

    @requires_patch
    def test_reject_then_escalate(self):
        first = run_task(self.write_task(max_attempts=1), home=self.home, llm=self.llm)
        self.assertEqual(first["status"], "awaiting_approval")
        # Make the next verification fail so the retry budget runs out.
        (self.repo / "tests" / "test_compute.py").write_text(TEST_FAIL, encoding="utf-8")
        result = resume(
            first["thread_id"],
            approved=False,
            reason="patch breaks the suite",
            home=self.home,
            llm=self.llm,
        )
        self.assertEqual(result["status"], "failed")

    def test_intake_validation(self):
        task_file = self.write_task()
        data = json.loads(Path(task_file).read_text(encoding="utf-8"))
        del data["bug"]
        Path(task_file).write_text(json.dumps(data), encoding="utf-8")
        result = run_task(task_file, home=self.home, llm=self.llm)
        self.assertEqual(result["status"], "failed")

    @requires_patch
    def test_log_reducer_accumulates(self):
        result = run_task(self.write_task(), home=self.home, llm=self.llm)
        log = self.thread_state(result["thread_id"])["log"]
        self.assertGreater(len(log), 1)
        self.assertTrue(all(isinstance(entry, str) for entry in log))

    @requires_patch
    def test_artifacts_accumulate(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        before = self.thread_state(first["thread_id"])["artifacts"]
        self.assertTrue(any(p.endswith(".diff") for p in before), before)
        result = resume(first["thread_id"], approved=True, home=self.home, llm=self.llm)
        after = self.thread_state(result["thread_id"])["artifacts"]
        self.assertGreater(len(after), len(before))
        self.assertTrue(any(p.endswith("report.md") for p in after), after)

    @requires_patch
    def test_review_fail_converges_to_escalate(self):
        class FailingReviewLLM(MockLLM):
            def complete(self, system, user, *, json_mode=False):
                if "[review]" in system:
                    return '{"verdict": "fail", "notes": "always failing"}'
                return super().complete(system, user, json_mode=json_mode)

        result = run_task(
            self.write_task(max_attempts=2), home=self.home, llm=FailingReviewLLM()
        )
        self.assertEqual(result["status"], "failed")
        self.assertGreaterEqual(result["attempts"], 2)

    @requires_patch
    def test_resume_requires_gate(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        resume(first["thread_id"], approved=True, home=self.home, llm=self.llm)
        with self.assertRaises(ValueError):
            resume(first["thread_id"], approved=True, home=self.home, llm=self.llm)

    # -- thread id / schema plumbing -----------------------------------

    @requires_patch
    def test_thread_id_and_artifacts_dir_persisted(self):
        result = run_task(self.write_task(), home=self.home, llm=self.llm)
        self.assertTrue(result["thread_id"])
        state = self.thread_state(result["thread_id"])
        self.assertTrue(state.get("artifacts_dir"))

    def test_thread_id_escape_rejected(self):
        for bad in ("../x", "/tmp/x"):
            with self.assertRaises(ValueError):
                validate_thread_id(bad)
        with self.assertRaises(ValueError):
            run_task(self.write_task(), home=self.home, thread_id="../x", llm=self.llm)

    @requires_patch
    def test_existing_thread_dir_rejected(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        with self.assertRaises(ValueError):
            run_task(
                self.write_task(), home=self.home, thread_id=first["thread_id"], llm=self.llm
            )

    # -- task validation -----------------------------------------------

    def test_task_field_types_validated(self):
        with self.assertRaises(ValueError):
            run_task(self.write_task(max_attempts="3"), home=self.home, llm=self.llm)
        with self.assertRaises(ValueError):
            run_task(self.write_task(allow_write="yes"), home=self.home, llm=self.llm)
        with self.assertRaises(ValueError):
            run_task(self.write_task(), home=self.home, max_attempts=0, llm=self.llm)

    # -- outcome paths -------------------------------------------------

    def test_verify_failure_exhausts_budget(self):
        result = run_task(
            self.write_task(
                test_cmd=f'"{sys.executable}" -c "import sys; sys.exit(1)"', max_attempts=1
            ),
            home=self.home,
            llm=self.llm,
        )
        self.assertEqual(result["status"], "failed")
        self.assertFalse(result["verify_ok"])

    def test_no_test_cmd_cannot_prove_fix(self):
        result = run_task(self.write_task(test_cmd=""), home=self.home, llm=self.llm)
        self.assertFalse(result["verify_ok"])
        self.assertEqual(result["status"], "failed")
        state = self.thread_state(result["thread_id"])
        self.assertTrue(
            any("cannot_prove_fix" in line for line in state["log"]), state["log"]
        )

    @requires_patch
    def test_auto_approve_finishes(self):
        result = run_task(self.write_task(), home=self.home, auto_approve=True, llm=self.llm)
        self.assertEqual(result["status"], "done")

    @requires_patch
    def test_verify_proves_red_then_green(self):
        result = run_task(
            self.write_task(), home=self.home, auto_approve=True, llm=self.llm
        )
        self.assertEqual(result["status"], "done")
        self.assertTrue(result["verify_ok"])
        # patch_files is derived from the same parser as the patch body.
        self.assertEqual(result["patch_files"], ["src/compute.py"])
        log = "\n".join(self.thread_state(result["thread_id"])["log"])
        self.assertIn("pre-patch red", log)
        self.assertIn("post-patch green", log)

    def test_verify_green_before_patch_cannot_prove_fix(self):
        (self.repo / "tests" / "test_compute.py").write_text(
            TEST_ALWAYS_GREEN, encoding="utf-8"
        )
        result = run_task(self.write_task(), home=self.home, llm=self.llm)
        self.assertEqual(result["status"], "failed")
        self.assertFalse(result["verify_ok"])
        state = self.thread_state(result["thread_id"])
        self.assertTrue(any("cannot_prove_fix" in line for line in state["log"]))
        self.assertFalse(any("awaiting_approval" in line for line in state["log"]))

    @requires_patch
    def test_apply_after_auto_approve_writes_and_reverts(self):
        from bugfix_loop import cli

        compute = self.repo / "src" / "compute.py"
        original = compute.read_text(encoding="utf-8")
        result = run_task(
            self.write_task(allow_write=True),
            home=self.home,
            auto_approve=True,
            llm=self.llm,
        )
        self.assertEqual(result["status"], "done")
        # verify never touches the real repository...
        self.assertEqual(compute.read_text(encoding="utf-8"), original)

        def run_cli(*args):
            stdout, stderr = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                code = cli.main(["--home", str(self.home), *args])
            return code, stdout.getvalue(), stderr.getvalue()

        # ...only the explicit, approved --write does.
        code, out, err = run_cli("apply", result["thread_id"], "--write")
        self.assertEqual(code, 0, err)
        self.assertTrue(json.loads(out)["applied"])
        self.assertIn("if not records", compute.read_text(encoding="utf-8"))

        code, out, err = run_cli("apply", result["thread_id"], "--revert")
        self.assertEqual(code, 0, err)
        self.assertFalse(json.loads(out)["applied"])
        self.assertEqual(compute.read_text(encoding="utf-8"), original)

    @requires_patch
    def test_inspect_summary(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        summary = inspect_thread(first["thread_id"], home=self.home)
        self.assertEqual(summary["thread_id"], first["thread_id"])
        self.assertEqual(summary["status"], "awaiting_approval")
        self.assertIsInstance(summary["log"], list)
        self.assertLessEqual(len(summary["log"]), 10)

    @requires_patch
    def test_result_and_inspect_field_sets_unchanged(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        self.assertEqual(
            set(first),
            {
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
            },
        )
        summary = inspect_thread(first["thread_id"], home=self.home)
        self.assertEqual(
            set(summary),
            {
                "thread_id",
                "status",
                "attempts",
                "category",
                "review_verdict",
                "report",
                "artifacts",
                "artifact_manifest",
                "log",
            },
        )

    # -- iteration 01: thread id length ---------------------------------

    def test_thread_id_length_limit(self):
        allowed = "a" * 60
        self.assertEqual(validate_thread_id(allowed), allowed)
        with self.assertRaises(ValueError) as raised:
            validate_thread_id("a" * 61)
        self.assertIn("60", str(raised.exception))

    def test_generated_thread_id_respects_limit(self):
        thread_id = runner_mod.new_thread_id({"task_id": "x" * 200})
        self.assertLessEqual(len(thread_id), runner_mod.THREAD_ID_MAX_LEN)
        self.assertEqual(validate_thread_id(thread_id), thread_id)

    def test_cli_rejects_overlong_thread_id(self):
        from bugfix_loop import cli

        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr), contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(SystemExit) as raised:
                cli.main(
                    [
                        "--home",
                        str(self.home),
                        "run",
                        "--task",
                        self.write_task(),
                        "--thread-id",
                        "a" * 61,
                    ]
                )
        self.assertEqual(raised.exception.code, 1)
        self.assertIn("60", stderr.getvalue())

    # -- iteration 01: thread lock --------------------------------------

    def test_lock_backend_selection(self):
        expected = "msvcrt" if os.name == "nt" else "fcntl"
        self.assertEqual(runner_mod._LOCK_IMPL, expected)

    def test_file_lock_serialises_threads_even_without_os_lock(self):
        """The in-process mutex alone must exclude threads of one process.

        Windows ``msvcrt`` byte-range locks are granted per handle, so the OS
        lock does not reliably exclude two threads of the same process; the
        no-op ``_try_lock`` below models exactly that, and the mutex must
        still serialise them.
        """
        lock_path = runner_mod.thread_lock_path(self.home, "mutex-only")
        outcome = []

        def worker():
            try:
                with runner_mod.file_lock(lock_path, timeout=0.2):
                    outcome.append("acquired")
            except TimeoutError:
                outcome.append("timeout")

        with mock.patch.object(runner_mod, "_try_lock", lambda fd: None), \
                mock.patch.object(runner_mod, "_release_lock", lambda fd: None):
            with runner_mod.file_lock(lock_path, timeout=5):
                thread = threading.Thread(target=worker, daemon=True)
                thread.start()
                thread.join(5)
                self.assertFalse(thread.is_alive(), "worker did not finish")
        self.assertEqual(outcome, ["timeout"])

    @requires_patch
    def test_run_allows_thread_dir_with_only_lock_file(self):
        thread_id = "only-lock"
        lock_dir = runner_mod.thread_dir(self.home, thread_id)
        lock_dir.mkdir(parents=True)
        (lock_dir / runner_mod.LOCK_FILENAME).write_text("", encoding="utf-8")
        result = run_task(
            self.write_task(), home=self.home, thread_id=thread_id, llm=self.llm
        )
        self.assertEqual(result["status"], "awaiting_approval")
        self.assertTrue((lock_dir / "state.json").is_file())

    @requires_patch
    def test_lock_file_not_in_state_or_inspect_summary(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        thread_id = first["thread_id"]
        thread_path = runner_mod.thread_dir(self.home, thread_id)
        self.assertTrue((thread_path / runner_mod.LOCK_FILENAME).exists())
        state = self.thread_state(thread_id)
        self.assertNotIn(".lock", json.dumps(state))
        self.assertFalse(
            any(str(a).endswith(".lock") for a in state.get("artifacts") or [])
        )
        summary = inspect_thread(thread_id, home=self.home)
        self.assertNotIn(".lock", json.dumps(summary))

    def test_thread_lock_timeout_reports_thread_and_path(self):
        thread_id = "held"
        runner_mod.thread_dir(self.home, thread_id).mkdir(parents=True)
        marker = self.root / "marker-timeout"
        ctx = multiprocessing.get_context("spawn")
        proc = ctx.Process(
            target=_hold_lock_worker,
            args=(str(self.home), thread_id, str(marker), 30),
        )
        proc.start()
        try:
            _wait_for(marker)
            with mock.patch.dict(
                os.environ, {"BUGFIX_THREAD_LOCK_TIMEOUT": "0.2"}
            ):
                with self.assertRaises(TimeoutError) as raised:
                    with runner_mod.thread_lock(self.home, thread_id):
                        pass
            message = str(raised.exception)
            self.assertIn(thread_id, message)
            self.assertIn(
                str(runner_mod.thread_lock_path(self.home, thread_id)), message
            )
        finally:
            proc.kill()
            proc.join(5)
        self.assertFalse(proc.is_alive())

    @requires_patch
    def test_inspect_not_blocked_by_lock(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        thread_id = first["thread_id"]
        marker = self.root / "marker-inspect"
        ctx = multiprocessing.get_context("spawn")
        proc = ctx.Process(
            target=_hold_lock_worker,
            args=(str(self.home), thread_id, str(marker), 30),
        )
        proc.start()
        try:
            _wait_for(marker)
            start = time.monotonic()
            summary = inspect_thread(thread_id, home=self.home)
            elapsed = time.monotonic() - start
            self.assertLess(elapsed, 1.0)
            self.assertEqual(summary["thread_id"], thread_id)
        finally:
            proc.kill()
            proc.join(5)

    def test_lock_released_after_crash(self):
        thread_id = "crashy"
        runner_mod.thread_dir(self.home, thread_id).mkdir(parents=True)
        marker = self.root / "marker-crash"
        ctx = multiprocessing.get_context("spawn")
        proc = ctx.Process(
            target=_hold_lock_worker,
            args=(str(self.home), thread_id, str(marker), 30),
        )
        proc.start()
        try:
            _wait_for(marker)
            self.assertTrue(
                _lock_is_held(runner_mod.thread_lock_path(self.home, thread_id))
            )
        finally:
            proc.kill()
            proc.join(5)
        self.assertFalse(proc.is_alive())
        # The OS released the dead process's lock: acquisition must succeed.
        with runner_mod.thread_lock(self.home, thread_id, timeout=5):
            pass

    @requires_patch
    def test_resume_waits_for_initializing_run(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        thread_id = first["thread_id"]
        base_attempts = self.thread_state(thread_id)["attempts"]
        thread_path = runner_mod.thread_dir(self.home, thread_id)
        backup = self.root / "state-backup.json"
        backup.write_text(
            json.dumps(self.thread_state(thread_id), ensure_ascii=False),
            encoding="utf-8",
        )
        # Emulate run's initialisation window: lock held, state not yet written.
        (thread_path / "state.json").unlink()
        marker = self.root / "marker-init"
        go_path = self.root / "go"
        started = self.root / "resume-started"
        outcome = self.root / "resume-outcome"
        ctx = multiprocessing.get_context("spawn")
        proc_a = ctx.Process(
            target=_slow_init_worker,
            args=(str(self.home), thread_id, str(marker), str(go_path), str(backup)),
        )
        proc_b = ctx.Process(
            target=_resume_worker,
            args=(str(self.home), thread_id, "late", str(started), str(outcome)),
        )
        proc_a.start()
        try:
            _wait_for(marker)
            proc_b.start()
            _wait_for(started)
            time.sleep(0.4)  # B reaches the lock while state.json is absent
            go_path.write_text("go", encoding="utf-8")
            proc_a.join(30)
            proc_b.join(60)
            self.assertEqual(proc_a.exitcode, 0)
            self.assertEqual(proc_b.exitcode, 0)
        finally:
            for proc in (proc_a, proc_b):
                if proc.is_alive():
                    proc.kill()
                proc.join(5)
        self.assertTrue(
            outcome.read_text(encoding="utf-8").startswith("ok:"),
            outcome.read_text(encoding="utf-8"),
        )
        state = self.thread_state(thread_id)
        self.assertEqual(state["attempts"], base_attempts + 1)
        self.assertEqual(_audit_reasons(state["log"]), ["late"])

    def test_resume_missing_thread_leaves_no_directory(self):
        missing = "ghost-thread"
        with self.assertRaises(FileNotFoundError):
            resume(missing, approved=True, home=self.home, llm=self.llm)
        leftover = runner_mod.thread_dir(self.home, missing)
        if os.name == "nt":
            # An open lock file cannot be unlinked on Windows: the empty
            # thread dir may survive, but no state may ever be written to it.
            self.assertFalse((leftover / "state.json").exists())
        else:
            self.assertFalse(leftover.exists())

    @unittest.skipIf(
        os.name == "nt",
        "Windows cannot unlink an open lock file: cleanup is a no-op there",
    )
    def test_lock_acquisition_survives_directory_cleanup(self):
        thread_id = "cleanup-race"
        lock_path = runner_mod.thread_lock_path(self.home, thread_id)
        marker = self.root / "at-open"
        go_path = self.root / "go"
        done_path = self.root / "done"
        ctx = multiprocessing.get_context("spawn")
        proc = ctx.Process(
            target=_cleanup_race_worker,
            args=(
                str(self.home),
                thread_id,
                str(marker),
                str(go_path),
                str(done_path),
            ),
        )
        proc.start()
        try:
            with runner_mod.file_lock(lock_path, timeout=5):
                _wait_for(marker)  # the child is parked right before os.open
                runner_mod._remove_unused_thread_dir(lock_path)
            self.assertFalse(lock_path.parent.exists())
            go_path.write_text("go", encoding="utf-8")
        finally:
            go_path.write_text("go", encoding="utf-8")
            proc.join(30)
            if proc.is_alive():
                proc.kill()
                proc.join(5)
        self.assertEqual(proc.exitcode, 0)
        self.assertTrue(done_path.exists())

    @unittest.skipIf(
        os.name == "nt",
        "Windows cannot unlink an open lock file: cleanup is a no-op there",
    )
    def test_lock_acquisition_survives_mkdir_exists_race(self):
        thread_id = "mkdir-exists-race"
        lock_path = runner_mod.thread_lock_path(self.home, thread_id)
        marker = self.root / "at-is-dir"
        go_path = self.root / "go"
        done_path = self.root / "done"
        ctx = multiprocessing.get_context("spawn")
        proc = ctx.Process(
            target=_mkdir_exists_race_worker,
            args=(
                str(self.home),
                thread_id,
                str(marker),
                str(go_path),
                str(done_path),
            ),
        )
        proc.start()
        try:
            with runner_mod.file_lock(lock_path, timeout=5):
                _wait_for(marker)  # the child is parked inside mkdir()
                runner_mod._remove_unused_thread_dir(lock_path)
            self.assertFalse(lock_path.parent.exists())
        finally:
            go_path.write_text("go", encoding="utf-8")
            proc.join(30)
            if proc.is_alive():
                proc.kill()
                proc.join(5)
        self.assertEqual(proc.exitcode, 0)
        self.assertTrue(done_path.exists())

    def test_huge_finite_timeout_does_not_overflow(self):
        # threading.Lock.acquire() overflows on huge finite timeouts; the
        # mutex wait is clamped, so an uncontended lock must still work.
        lock_path = runner_mod.thread_lock_path(self.home, "huge-timeout")
        with runner_mod.file_lock(lock_path, timeout=1e308):
            pass

    def test_non_finite_timeout_values_are_rejected(self):
        for raw in ("inf", "-inf", "nan", "1e309"):
            with self.subTest(value=raw), mock.patch.dict(
                os.environ,
                {
                    "BUGFIX_THREAD_LOCK_TIMEOUT": raw,
                    "BUGFIX_LLM_TIMEOUT": raw,
                },
            ):
                lock_timeout = runner_mod._thread_lock_timeout()
                self.assertTrue(math.isfinite(lock_timeout))
                self.assertGreaterEqual(lock_timeout, 0)
                # upstream v0.9 rejects non-finite timeouts loudly (LLMConfigError
                # is a ValueError); no silent fallback to a finite default.
                with self.assertRaises(ValueError):
                    llm_mod.llm_timeout()

    def test_non_finite_explicit_lock_timeout_still_expires(self):
        thread_id = "finite-lock"
        lock_path = runner_mod.thread_lock_path(self.home, thread_id)
        with runner_mod.file_lock(lock_path, timeout=5):
            with mock.patch.object(runner_mod, "DEFAULT_THREAD_LOCK_TIMEOUT", 0.2):
                for bad in (float("inf"), float("-inf"), float("nan"), 1e309):
                    start = time.monotonic()
                    with self.assertRaises(TimeoutError):
                        with runner_mod.thread_lock(
                            self.home, thread_id, timeout=bad
                        ):
                            pass
                    self.assertLess(time.monotonic() - start, 2.0)

    # -- iteration 01: concurrent rejects (real processes) --------------

    @requires_patch
    def test_serial_rejects_accumulate_attempts(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        thread_id = first["thread_id"]
        base_attempts = self.thread_state(thread_id)["attempts"]
        for reason in ("r0", "r1"):
            result = resume(
                thread_id, approved=False, reason=reason, home=self.home, llm=self.llm
            )
            self.assertEqual(result["status"], "awaiting_approval")
        state = self.thread_state(thread_id)
        self.assertEqual(state["attempts"], base_attempts + 2)
        self.assertEqual(_audit_reasons(state["log"]), ["r0", "r1"])

    @requires_patch
    def test_concurrent_rejects_are_serialized(self):
        first = run_task(self.write_task(), home=self.home, llm=self.llm)
        thread_id = first["thread_id"]
        base_attempts = self.thread_state(thread_id)["attempts"]
        ready_dir = self.root / "ready"
        ready_dir.mkdir()
        ctx = multiprocessing.get_context("spawn")
        procs = [
            ctx.Process(
                target=_reject_worker,
                args=(str(self.home), thread_id, reason, str(ready_dir), index, 2),
            )
            for index, reason in enumerate(("r0", "r1"))
        ]
        for proc in procs:
            proc.start()
        try:
            for proc in procs:
                proc.join(60)
                self.assertEqual(proc.exitcode, 0)
        finally:
            # Never leave a spawned child behind: a lingering non-daemon
            # process would block interpreter exit after the test returns.
            for proc in procs:
                if proc.is_alive():
                    proc.kill()
                proc.join(5)
        state = self.thread_state(thread_id)
        self.assertEqual(state["attempts"], base_attempts + 2)
        self.assertEqual(sorted(_audit_reasons(state["log"])), ["r0", "r1"])

    # -- iteration 01: failure snapshots --------------------------------

    def _single_thread_state(self) -> dict:
        threads = self.home / ".bugfix-loop" / "threads"
        thread_ids = [child.name for child in threads.iterdir()]
        self.assertEqual(len(thread_ids), 1, thread_ids)
        return self.thread_state(thread_ids[0])

    def test_invoke_failure_writes_snapshot_and_exits_1(self):
        from bugfix_loop import cli

        stub = _AlwaysTransientLLM()
        stdout, stderr = io.StringIO(), io.StringIO()
        with mock.patch.object(runner_mod, "get_llm", return_value=stub), \
                contextlib.redirect_stdout(stdout), \
                contextlib.redirect_stderr(stderr):
            code = cli.main(
                ["--home", str(self.home), "run", "--task", self.write_task()]
            )
        self.assertEqual(code, 1)
        self.assertEqual(stdout.getvalue(), "")
        self.assertNotIn("Traceback", stderr.getvalue())
        # The runner does not retry and the graph never reaches later nodes.
        self.assertEqual(stub.calls, 1)
        state = self._single_thread_state()
        self.assertEqual(state["status"], "failed")
        self.assertTrue(any("invoke_error" in line for line in state["log"]))

    def test_unknown_provider_snapshot_and_exit_1(self):
        from bugfix_loop import cli

        stdout, stderr = io.StringIO(), io.StringIO()
        with mock.patch.dict(os.environ, {"BUGFIX_LLM_PROVIDER": "bogus"}), \
                contextlib.redirect_stdout(stdout), \
                contextlib.redirect_stderr(stderr):
            code = cli.main(
                ["--home", str(self.home), "run", "--task", self.write_task()]
            )
        self.assertEqual(code, 1)
        self.assertEqual(stdout.getvalue(), "")
        self.assertNotIn("Traceback", stderr.getvalue())
        state = self._single_thread_state()
        self.assertEqual(state["status"], "failed")
        self.assertTrue(
            any("BUGFIX_LLM_PROVIDER" in line for line in state["log"])
        )

    def test_http_401_snapshot_and_exit_1(self):
        from bugfix_loop import cli

        with stub_llm_server([{"status": 401, "body": "unauthorized"}]) as (
            server,
            base,
        ):
            llm = OpenAICompatLLM(
                base_url=base + "/v1", api_key="k", model="m", timeout=5
            )
            stdout, stderr = io.StringIO(), io.StringIO()
            with mock.patch.object(runner_mod, "get_llm", return_value=llm), \
                    mock.patch.object(_lg_llm, "_sleep", lambda _delay: None), \
                    contextlib.redirect_stdout(stdout), \
                    contextlib.redirect_stderr(stderr):
                code = cli.main(
                    ["--home", str(self.home), "run", "--task", self.write_task()]
                )
            self.assertEqual(server.requests, 1)
        self.assertEqual(code, 1)
        self.assertEqual(stdout.getvalue(), "")
        self.assertNotIn("Traceback", stderr.getvalue())
        state = self._single_thread_state()
        self.assertEqual(state["status"], "failed")
        self.assertTrue(
            any(
                "invoke_error" in line and "401" in line
                for line in state["log"]
            )
        )

    def test_failure_snapshot_is_saved_while_lock_is_held(self):
        observed = []
        real_save = runner_mod.save_state

        def probing_save(home, thread_id, state):
            held = _lock_is_held(runner_mod.thread_lock_path(home, thread_id))
            observed.append((state.get("status"), held))
            return real_save(home, thread_id, state)

        with mock.patch.object(runner_mod, "save_state", probing_save):
            with self.assertRaises(LLMTransientError):
                run_task(self.write_task(), home=self.home, llm=_AlwaysTransientLLM())
        failed_saves = [held for status, held in observed if status == "failed"]
        self.assertTrue(failed_saves, observed)
        self.assertTrue(all(failed_saves), observed)

    def test_verify_failure_cli_exit_0(self):
        from bugfix_loop import cli

        stdout = io.StringIO()
        task = self.write_task(
            test_cmd=f'"{sys.executable}" -c "import sys; sys.exit(1)"', max_attempts=1
        )
        with mock.patch.object(runner_mod, "get_llm", return_value=MockLLM()), \
                contextlib.redirect_stdout(stdout):
            code = cli.main(["--home", str(self.home), "run", "--task", task])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(stdout.getvalue())["status"], "failed")

    # -- iteration 01: LLM retry / classification (local stub) ----------

    def _openai_llm(self, base):
        return OpenAICompatLLM(
            base_url=base + "/v1", api_key="k", model="m", timeout=5
        )

    def test_retry_on_500_then_success(self):
        openai_body = json.dumps({"choices": [{"message": {"content": "hello"}}]})
        anthropic_body = json.dumps({"content": [{"type": "text", "text": "hello"}]})
        for provider, ok_body in (("openai", openai_body), ("anthropic", anthropic_body)):
            with self.subTest(provider=provider), stub_llm_server(
                [{"status": 500, "body": "boom"}, {"status": 200, "body": ok_body}]
            ) as (server, base):
                sleeps = []
                with mock.patch.object(_lg_llm, "_sleep", sleeps.append):
                    if provider == "openai":
                        llm = self._openai_llm(base)
                    else:
                        llm = AnthropicLLM(
                            api_key="k", model="m", timeout=5, base_url=base
                        )
                    self.assertEqual(llm.complete("s", "u"), "hello")
                self.assertEqual(server.requests, 2)
                self.assertEqual(len(sleeps), 1)

    def test_retry_after_header_is_honoured(self):
        ok_body = json.dumps({"choices": [{"message": {"content": "ok"}}]})
        with stub_llm_server(
            [
                {"status": 429, "body": "slow down", "headers": {"Retry-After": "0"}},
                {"status": 200, "body": ok_body},
            ]
        ) as (server, base):
            sleeps = []
            with mock.patch.object(_lg_llm, "_sleep", sleeps.append):
                self.assertEqual(self._openai_llm(base).complete("s", "u"), "ok")
            self.assertEqual(server.requests, 2)
            self.assertEqual(sleeps, [0.0])

    def test_401_fails_fast_without_retry(self):
        with stub_llm_server([{"status": 401, "body": "nope"}]) as (server, base):
            sleeps = []
            with mock.patch.object(_lg_llm, "_sleep", sleeps.append):
                with self.assertRaises(LLMPermanentError) as raised:
                    self._openai_llm(base).complete("s", "u")
            self.assertEqual(server.requests, 1)
            self.assertEqual(sleeps, [])
            self.assertEqual(raised.exception.status, 401)
            self.assertEqual(raised.exception.attempts, 1)

    def test_timeout_exhausts_retries(self):
        with mock.patch.dict(
            os.environ, {"BUGFIX_LLM_MAX_RETRIES": "2"}
        ), stub_llm_server([{"status": 200, "body": "{}", "delay": 1.0}]) as (
            server,
            base,
        ):
            sleeps = []
            with mock.patch.object(_lg_llm, "_sleep", sleeps.append):
                llm = OpenAICompatLLM(
                    base_url=base + "/v1", api_key="k", model="m", timeout=0.05
                )
                with self.assertRaises(LLMTransientError) as raised:
                    llm.complete("s", "u")
            self.assertEqual(raised.exception.attempts, 3)
            self.assertEqual(server.requests, 3)
            self.assertEqual(len(sleeps), 2)

    def test_invalid_json_response_is_not_retried(self):
        with stub_llm_server([{"status": 200, "body": "not-json"}]) as (server, base):
            sleeps = []
            with mock.patch.object(_lg_llm, "_sleep", sleeps.append):
                with self.assertRaises(LLMResponseError):
                    self._openai_llm(base).complete("s", "u")
            self.assertEqual(server.requests, 1)
            self.assertEqual(sleeps, [])

    def test_max_retries_zero_single_request(self):
        with mock.patch.dict(
            os.environ, {"BUGFIX_LLM_MAX_RETRIES": "0"}
        ), stub_llm_server([{"status": 500, "body": "boom"}]) as (server, base):
            sleeps = []
            with mock.patch.object(_lg_llm, "_sleep", sleeps.append):
                with self.assertRaises(LLMTransientError) as raised:
                    self._openai_llm(base).complete("s", "u")
            self.assertEqual(server.requests, 1)
            self.assertEqual(raised.exception.attempts, 1)
            self.assertEqual(sleeps, [])

    def test_malformed_responses_are_llm_response_errors(self):
        cases = {
            "openai": (
                ("missing field", {"choices": [{"message": {}}]}),
                ("empty choices", {"choices": []}),
                ("wrong type", {"choices": [{"message": {"content": 42}}]}),
                ("not json", "not-json"),
            ),
            "anthropic": (
                ("missing field", {"content": [{}]}),
                ("empty content", {"content": []}),
                ("wrong type", {"content": [{"text": 42}]}),
                ("not json", "not-json"),
            ),
        }
        expected_provider = {"openai": "openai-compatible", "anthropic": "anthropic"}
        for provider, variants in cases.items():
            for label, payload in variants:
                body = payload if isinstance(payload, str) else json.dumps(payload)
                with self.subTest(provider=provider, case=label), stub_llm_server(
                    [{"status": 200, "body": body}]
                ) as (server, base):
                    sleeps = []
                    with mock.patch.object(_lg_llm, "_sleep", sleeps.append):
                        if provider == "openai":
                            llm = self._openai_llm(base)
                        else:
                            llm = AnthropicLLM(
                                api_key="k", model="m", timeout=5, base_url=base
                            )
                        with self.assertRaises(LLMResponseError) as raised:
                            llm.complete("s", "u")
                    self.assertEqual(server.requests, 1)
                    self.assertEqual(sleeps, [])
                    self.assertEqual(
                        raised.exception.provider, expected_provider[provider]
                    )
                    self.assertEqual(raised.exception.attempts, 1)

    def test_transient_statuses_retry(self):
        ok_body = json.dumps({"choices": [{"message": {"content": "ok"}}]})
        for status in (500, 502, 503, 504):
            with self.subTest(status=status), stub_llm_server(
                [{"status": status, "body": "boom"}, {"status": 200, "body": ok_body}]
            ) as (server, base):
                sleeps = []
                with mock.patch.object(_lg_llm, "_sleep", sleeps.append):
                    self.assertEqual(self._openai_llm(base).complete("s", "u"), "ok")
                self.assertEqual(server.requests, 2)
                self.assertEqual(len(sleeps), 1)

    def test_unlisted_5xx_is_permanent(self):
        for status in (501, 505):
            with self.subTest(status=status), stub_llm_server(
                [{"status": status, "body": "nope"}]
            ) as (server, base):
                sleeps = []
                with mock.patch.object(_lg_llm, "_sleep", sleeps.append):
                    with self.assertRaises(LLMPermanentError) as raised:
                        self._openai_llm(base).complete("s", "u")
                self.assertEqual(server.requests, 1)
                self.assertEqual(sleeps, [])
                self.assertEqual(raised.exception.status, status)
                self.assertEqual(raised.exception.attempts, 1)

    # -- framework engine invariants ------------------------------------
    # 这些不变量现在由 loop_graph_core 的 GraphSpec / 执行器承担，
    # 下游测试它们是因为本项目依赖这些契约。

    def test_router_unknown_target_raises(self):
        spec = GraphSpec(
            entry="a",
            nodes={"a": lambda state: {}},
            conditional_edges={"a": lambda state: "ghost"},
        )
        with self.assertRaises(GraphSpecError):
            run_graph(spec, {}, max_steps=5)

    def test_duplicate_out_edge_rejected(self):
        with self.assertRaises(GraphSpecError):
            GraphSpec(
                entry="a",
                nodes={"a": lambda state: {}},
                edges={"a": LOOP_END},
                conditional_edges={"a": lambda state: LOOP_END},
            )

    def test_spec_rejects_unknown_target(self):
        with self.assertRaises(GraphSpecError):
            GraphSpec(entry="a", nodes={"a": lambda state: {}}, edges={"a": "missing"})

    def test_recursion_limit(self):
        spec = GraphSpec(entry="a", nodes={"a": lambda state: {}}, edges={"a": "a"})
        with self.assertRaises(RecursionLimitError):
            run_graph(spec, {}, max_steps=3)

    # -- cross-engine consistency --------------------------------------

    @unittest.skipUnless(HAS_LANGGRAPH, "langgraph not installed")
    @requires_patch
    def test_langgraph_engine_consistency(self):
        result = run_task(self.write_task(), home=self.home, llm=self.llm)
        self.assertTrue(result["thread_id"])
        self.assertEqual(result["status"], "awaiting_approval")
        self.assertTrue(result["artifacts"])
        state = self.thread_state(result["thread_id"])
        self.assertTrue(state.get("artifacts_dir"))


if __name__ == "__main__":
    unittest.main()
