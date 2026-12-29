"""Test adapter registry.

A *test adapter* is the execution strategy for ``test_cmd`` / ``build_cmd``:
the built-in ``shell`` adapter keeps the historical behaviour
(``subprocess`` with ``shell=True``), and engine/browser/device adapters
(registered by later iterations) can add preparation, cleanup or device
locking around the same interface.

Adapter signature::

    adapter(cmd: str, *, cwd: str, timeout: int,
            max_output: int | None = 20_000) -> tuple[int, str]

returning ``(exit_code, combined_output)`` exactly like
:func:`bugfix_loop.tools.run_cmd`.  ``max_output=None`` asks for the full
output (the verify node archives it and keeps only the tail in state).
"""

from __future__ import annotations

import hashlib
import os
import re
import shlex
import shutil
import tempfile
import threading
import time
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Callable

from .tools import DEFAULT_TIMEOUT, run_cmd

TestAdapter = Callable[..., "tuple[int, str]"]

_ADAPTERS: dict[str, TestAdapter] = {}

#: Adapters whose module registers itself on import (keeps optional
#: dependencies out of the core import path).
_LAZY_TEST_ADAPTER_MODULES = {
    "wechat-devtools": "bugfix_loop.wechat",
    "uloop-probe": "bugfix_loop.uloop_probe",
}


def register_test_adapter(name: str, adapter: TestAdapter) -> None:
    """Register (or replace) an adapter under ``name``."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
    if not callable(adapter):
        raise ValueError(f"adapter {name!r} is not callable")
    _ADAPTERS[name.strip()] = adapter


def get_test_adapter(name: str) -> TestAdapter:
    """Look up an adapter by name; unknown names raise ``ValueError``."""
    try:
        return _ADAPTERS[name]
    except KeyError:
        module_name = _LAZY_TEST_ADAPTER_MODULES.get(name)
        if module_name:
            import importlib

            try:
                importlib.import_module(module_name)  # registers itself
            except ImportError:
                pass
            if name in _ADAPTERS:
                return _ADAPTERS[name]
        known = ", ".join(sorted(_ADAPTERS)) or "<none>"
        raise ValueError(
            f"unknown test adapter: {name!r} (registered: {known})"
        ) from None


def adapter_names() -> list[str]:
    return sorted(_ADAPTERS)


def run_shell_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """The built-in adapter: plain shell execution (historical behaviour)."""
    return run_cmd(cmd, cwd=cwd, timeout=timeout, max_output=max_output)


register_test_adapter("shell", run_shell_adapter)


# --------------------------------------------------------------------------- #
# engine adapters
# --------------------------------------------------------------------------- #
#
# An engine adapter resolves the toolchain entry point, guarantees the flags a
# headless/CI run needs, and parses the machine-readable report afterwards.
# The task's ``test_cmd`` stays the source of truth for *what* to run; the
# adapter only normalises *how*.
#
# Note on the verification sandbox: these commands run against a throw-away
# copy of the repo.  Editors that hold the real project open (Unity Play Mode,
# Cocos preview) cannot be driven from that copy: their in-editor paths belong
# to the debug probe / manual verification, not to verify's red-green proof.

#: Environment variables overriding each toolchain entry point.
UNITY_ENV = "UNITY_EXE"
GODOT_ENV = "GODOT_EXE"
PLAYWRIGHT_ENV = "PLAYWRIGHT_CMD"

#: Leading executable token of a generic engine command (rewritten in place).
_UNITY_TOKEN = re.compile(r'^\s*(?:"[^"]*Unity(?:\.exe)?"|\S*Unity(?:\.exe)?)\b', re.I)
_GODOT_TOKEN = re.compile(r"^\s*godot4?\b", re.I)
_PLAYWRIGHT_TOKEN = re.compile(r"^\s*(?:npx\s+)?playwright\b", re.I)


def _resolve_tool(env_name: str, *candidates: str, hint: str) -> str:
    override = os.environ.get(env_name, "").strip()
    if override:
        return override
    for candidate in candidates:
        found = shutil.which(candidate)
        if found:
            return found
    raise ValueError(f"{hint} (or set {env_name})")


def find_unity() -> str:
    override = os.environ.get(UNITY_ENV, "").strip()
    if override:
        return override
    hub = Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Unity" / "Hub" / "Editor"
    editors = sorted(hub.glob("*/Editor/Unity.exe"), reverse=True) if hub.is_dir() else []
    if editors:
        return str(editors[0])
    raise ValueError(
        f"Unity editor not found: install it via Unity Hub or set {UNITY_ENV}"
    )


def _quote_executable(executable: str) -> str:
    """Quote a bare path; leave an already-quoted command string untouched."""
    return executable if '"' in executable else f'"{executable}"'


def _rewrite_leading(cmd: str, pattern: re.Pattern, executable: str) -> str:
    """Replace the generic leading token with the resolved executable."""
    if pattern.match(cmd):
        # A lambda replacement: a path like ``E:\_Proj`` would be parsed as
        # a regex template (``bad escape \_``) if passed as a string.
        replacement = _quote_executable(executable)
        return pattern.sub(lambda _match: replacement, cmd, count=1)
    return cmd


def _ensure_flag(cmd: str, flag: str, value: str | None = None) -> str:
    # Both "-flag value" and "-flag=value" count as the flag being present.
    if re.search(rf"(^|\s){re.escape(flag)}(=|\s|$)", cmd):
        return cmd
    return f"{cmd} {flag}" + (f" {value}" if value is not None else "")


def _parse_unity_results(path: Path) -> dict | None:
    """Parsed summary of a Unity Test Framework results XML (or None)."""
    try:
        root = ET.parse(path).getroot()
    except (OSError, ET.ParseError):
        return None

    def _int(name):
        try:
            return int(root.get(name) or 0)
        except (TypeError, ValueError):
            return 0

    total = root.get("total") or root.get("testcasecount")
    return {"total": total, "passed": _int("passed"), "failed": _int("failed")}


def unity_batchmode_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run the Unity Test Framework in batchmode against the sandbox copy.

    ``cmd`` is the Unity invocation (e.g. ``Unity -runTests -testPlatform
    EditMode``); missing batch flags, ``-projectPath`` and ``-testResults``
    are added.  Requires ``Library/`` to be excluded via ``.bugfixignore`` or
    a full reimport makes the run very slow.
    """
    executable = find_unity()
    command = _rewrite_leading(cmd.strip() or "Unity", _UNITY_TOKEN, executable)
    for flag in ("-batchmode", "-nographics"):
        command = _ensure_flag(command, flag)
    command = _ensure_flag(command, "-projectPath", ".")
    command = _ensure_flag(command, "-logFile", "-")
    results = Path(cwd) / "unity-test-results.xml"
    command = _ensure_flag(command, "-testResults", f'"{results}"')
    code, output = run_cmd(
        command,
        cwd=cwd,
        timeout=int(timeout),
        max_output=max_output,
    )
    report = _parse_unity_results(results) if results.is_file() else None
    if report is None:
        if code == 0:
            # We asked for a report: a clean exit without one proves nothing.
            code = 1
            output += "\nunity adapter: no parseable test report; treating the run as failed"
    else:
        output += (
            f"\nunity results: total={report['total']} "
            f"passed={report['passed']} failed={report['failed']}"
        )
        if report["failed"] and code == 0:
            # Unity's exit code is not trustworthy: the report is the truth.
            code = 1
            output += "\nunity adapter: report contains failures; forcing a non-zero exit"
    return code, output


def godot_headless_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run a Godot test command headless (GUT / gdUnit4 style)."""
    executable = _resolve_tool(GODOT_ENV, "godot", "godot4", hint="Godot executable not found")
    command = _rewrite_leading(cmd.strip() or "godot", _GODOT_TOKEN, executable)
    command = _ensure_flag(command, "--headless")
    return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)


def playwright_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run a Playwright test command and surface its report directories."""
    local = Path(cwd) / "node_modules" / ".bin" / (
        "playwright.cmd" if os.name == "nt" else "playwright"
    )
    executable = _resolve_tool(
        PLAYWRIGHT_ENV,
        str(local),
        "playwright",
        hint="Playwright not found: run npm install",
    )
    command = _rewrite_leading(cmd.strip() or "playwright test", _PLAYWRIGHT_TOKEN, executable)
    started = time.time()
    code, output = run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
    extras = []
    for candidate in ("playwright-report/index.html", "test-results"):
        path = Path(cwd) / candidate
        try:
            # Only this run's reports count: a sandbox copy may carry old ones.
            if path.exists() and path.stat().st_mtime >= started:
                extras.append(candidate)
        except OSError:
            continue
    if extras:
        output = f"{output}\n[artifacts] " + ", ".join(extras)
    return code, output


register_test_adapter("unity-batchmode", unity_batchmode_adapter)
register_test_adapter("godot-headless", godot_headless_adapter)
register_test_adapter("playwright", playwright_adapter)


# --------------------------------------------------------------------------- #
# device adapters (adb / hdc)
# --------------------------------------------------------------------------- #
#
# Devices are machine-global external state: two threads fixing two bugs on the
# same phone must never interleave.  The lock therefore lives outside any one
# project's ``home`` (default: the system temp dir) and is keyed by serial.

HDC_ENV = "HDC_EXE"
ADB_ENV = "ADB_EXE"
DEVICE_LOCK_DIR_ENV = "BUGFIX_DEVICE_LOCK_DIR"

_HDC_TOKEN = re.compile(r"^\s*hdc\b", re.I)
_ADB_TOKEN = re.compile(r"^\s*adb\b", re.I)


#: Probed lock roots per PROGRAMDATA value. The probe writes a file, so it
#: must run once per process: concurrent probes with one fixed name used to
#: delete each other's file and split one device across two lock directories.
#: Values are (root, expiry); expiry is None for a usable root and a short TTL
#: after a failed probe, so a transient failure is retried, not frozen.
_DEVICE_LOCK_ROOTS: dict[str, tuple[Path, float | None]] = {}
_DEVICE_LOCK_ROOTS_GUARD = threading.Lock()
_DEVICE_LOCK_FALLBACK_TTL_S = 60.0


def _probe_device_lock_root(program_data: str) -> tuple[Path, float | None]:
    """Probe writability once: (root, expiry)."""
    fallback = Path(tempfile.gettempdir()) / "bugfix-device-locks"
    if not program_data:
        return fallback, None
    candidate = Path(program_data) / "bugfix-loop" / "device-locks"
    created_here = False
    probe = candidate / f".probe-{os.getpid()}-{uuid.uuid4().hex}"
    try:
        try:
            candidate.mkdir(parents=True)
            created_here = True
        except FileExistsError:
            pass  # another process/thread created it: never ours to remove
        probe.write_text("", encoding="utf-8")
        return candidate, None  # writable: use it for the rest of the process
    except OSError:
        # Do not freeze a transient failure: retry after a short TTL.
        return fallback, time.monotonic() + _DEVICE_LOCK_FALLBACK_TTL_S
    finally:
        # The probe may fail to delete once (antivirus, indexer): retry before
        # giving up, so a failed probe leaves no file behind (rev28 M1).
        for _ in range(2):
            try:
                probe.unlink()
                break
            except OSError:
                continue
        if created_here:
            try:
                candidate.rmdir()  # only succeeds when still empty
            except OSError:
                pass


def _device_lock_root() -> Path:
    """Machine-global lock directory (probed at most once per TTL)."""
    override = os.environ.get(DEVICE_LOCK_DIR_ENV, "").strip()
    if override:
        return Path(override)  # never cached: tests and users switch it freely
    program_data = os.environ.get("PROGRAMDATA", "").strip()
    now = time.monotonic()
    with _DEVICE_LOCK_ROOTS_GUARD:
        cached = _DEVICE_LOCK_ROOTS.get(program_data)
        if cached is not None:
            root, expiry = cached
            if expiry is None or now < expiry:
                return root
        root, expiry = _probe_device_lock_root(program_data)
        _DEVICE_LOCK_ROOTS[program_data] = (root, expiry)
        return root


def device_lock_path(serial: str) -> Path:
    """Machine-global lock file for one device serial."""
    digest = hashlib.sha256(serial.encode("utf-8")).hexdigest()[:16]
    return _device_lock_root() / f"device-{digest}.lock"


def _device_lock(serial: str, timeout: float):
    # Lazy import: runner imports the graph, which imports this module.
    from .runner import file_lock

    return file_lock(device_lock_path(serial), timeout=timeout)


def _device_serial(command: str) -> str | None:
    """Serial from the *top-level* ``-s``/``-t`` selector.

    Only leading options are scanned: ``adb shell "echo -s ghost"`` must not
    be read as selecting ``ghost``.
    """
    try:
        tokens = shlex.split(command)
    except ValueError:
        tokens = command.split()
    index = 1  # token 0 is the executable
    while index < len(tokens):
        token = tokens[index]
        if not token.startswith("-"):
            break  # subcommand reached: everything after it is payload
        if token in ("-s", "-t"):
            return tokens[index + 1] if index + 1 < len(tokens) else None
        if token.startswith(("-s", "-t")) and len(token) > 2:
            return token[2:]
        # Other options may take a value (e.g. adb -H host -P port).
        if index + 1 < len(tokens) and not tokens[index + 1].startswith("-"):
            index += 2
        else:
            index += 1
    return None


def _online_devices(tool: str, output: str) -> set[str]:
    """Serials that are actually usable (adb: state ``device`` only)."""
    online: set[str] = set()
    for line in output.splitlines():
        line = line.strip()
        if not line or line == "[Empty]" or line.lower().startswith("list of devices"):
            continue
        if tool == "adb":
            parts = line.split("\t")
            if len(parts) >= 2 and parts[1].strip() == "device":
                online.add(parts[0].strip())
            continue
        online.add(line.split()[0])
    return online


def _device_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int,
    max_output: int | None,
    env_name: str,
    tool: str,
    token: re.Pattern,
    list_args: str,
    serial_flag: str,
):
    executable = _resolve_tool(env_name, tool, hint=f"{tool} executable not found")
    # Parse the selector from the *task's* command: after the rewrite the
    # leading token may be a multi-token executable override.
    serial = _device_serial(cmd)
    command = _rewrite_leading(cmd.strip() or tool, token, executable)
    list_cmd = f"{_quote_executable(executable)} {list_args}"
    list_code, targets = run_cmd(list_cmd, cwd=cwd, timeout=min(timeout, 60))
    if list_code != 0:
        return list_code, f"{tool}: cannot list devices (exit {list_code}):\n{targets}"
    online = _online_devices(tool, targets)
    if serial is None:
        if len(online) != 1:
            return 1, (
                f"{tool}: cannot pick a device implicitly "
                f"({len(online)} online: {sorted(online)}); "
                f"pass {serial_flag} <serial> in the command"
            )
        serial = next(iter(online))
    elif serial not in online:
        return 1, (
            f"{tool}: device {serial!r} is not online "
            f"(offline/unauthorized devices are refused); "
            f"online={sorted(online)}\n{targets}"
        )
    with _device_lock(serial, timeout):
        return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)


def hdc_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run a HarmonyOS command with a per-device lock (``hdc -t <serial>``)."""
    return _device_adapter(
        cmd,
        cwd=cwd,
        timeout=timeout,
        max_output=max_output,
        env_name=HDC_ENV,
        tool="hdc",
        token=_HDC_TOKEN,
        list_args="list targets",
        serial_flag="-t",
    )


def adb_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run an Android command with a per-device lock (``adb -s <serial>``)."""
    return _device_adapter(
        cmd,
        cwd=cwd,
        timeout=timeout,
        max_output=max_output,
        env_name=ADB_ENV,
        tool="adb",
        token=_ADB_TOKEN,
        list_args="devices",
        serial_flag="-s",
    )


register_test_adapter("hdc", hdc_adapter)
register_test_adapter("adb", adb_adapter)

__all__ = [
    "TestAdapter",
    "adb_adapter",
    "adapter_names",
    "device_lock_path",
    "find_unity",
    "get_test_adapter",
    "godot_headless_adapter",
    "hdc_adapter",
    "playwright_adapter",
    "register_test_adapter",
    "run_shell_adapter",
    "unity_batchmode_adapter",
]
