"""Debug probe framework.

A *probe session* drives a debug adapter to a breakpoint and captures a
structured dump (call stack + scopes + variables).  Adapters (DAP, CDP,
Unity uloop, ...) implement :class:`DebugAdapter`; this module owns the
provider-independent parts:

- the adapter registry (:func:`register_debug_adapter`),
- the versioned dump schema (:func:`make_dump` / :func:`validate_dump`),
- persistence under ``<thread>/artifacts/debug/`` (:func:`write_dump`),
- bounded summaries for the LLM (:func:`summarize_dump`),
- VS Code launch/tasks config generation (:func:`write_vscode_configs`).

Everything here is deterministic and offline: adapters are the only part
that talks to a real debugger.
"""

from __future__ import annotations

import json
import subprocess
import time
from pathlib import Path

from .dap import DAPClient

#: Version of the dump JSON schema (see ``make_dump``).
DUMP_SCHEMA_VERSION = 1

#: Directory (under a thread dir) holding debug dumps.
DEBUG_DIRNAME = "debug"

#: Hard caps applied while collecting a dump.
MAX_FRAMES = 20
MAX_SCOPES = 10
MAX_VARIABLES_PER_SCOPE = 50
MAX_VALUE_CHARS = 500


class DebugAdapterError(RuntimeError):
    """The adapter could not start, attach or answer a request."""


class DebugAdapter:
    """Minimal debugger interface implemented by every adapter.

    A real adapter maps these calls onto its protocol (DAP requests, CDP
    commands, uloop CLI calls).  ``get_stack`` / ``get_scopes`` /
    ``get_variables`` return plain JSON-able structures (see ``make_dump``).
    """

    name = "null"

    def start(self, *, target: str) -> None:
        raise DebugAdapterError("no debug adapter registered")

    def set_breakpoint(
        self,
        *,
        file: str | None = None,
        line: int | None = None,
        exception: str | None = None,
        condition: str | None = None,
    ) -> None:
        raise DebugAdapterError("no debug adapter registered")

    def continue_(self) -> dict:
        raise DebugAdapterError("no debug adapter registered")

    def step(self, kind: str = "next") -> dict:
        raise DebugAdapterError("no debug adapter registered")

    def get_stack(self) -> list[dict]:
        raise DebugAdapterError("no debug adapter registered")

    def get_scopes(self, frame_id: int) -> list[dict]:
        raise DebugAdapterError("no debug adapter registered")

    def get_variables(self, variables_reference: int) -> list[dict]:
        raise DebugAdapterError("no debug adapter registered")

    def stop(self) -> None:
        pass


class NullDebugAdapter(DebugAdapter):
    """Explicit placeholder: every request fails with a clear message."""

    name = "null"


_ADAPTERS: dict[str, type[DebugAdapter]] = {"null": NullDebugAdapter}

#: Adapters whose module registers itself on import (keeps optional
#: dependencies -- websocket-client, uloop -- out of the core import path).
_LAZY_ADAPTER_MODULES = {
    "cdp": "bugfix_loop.cdp",
    "uloop-unity": "bugfix_loop.uloop",
}


def register_debug_adapter(name: str, adapter_cls: type[DebugAdapter]) -> None:
    """Register a debug adapter class under ``name``."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
    if not (isinstance(adapter_cls, type) and issubclass(adapter_cls, DebugAdapter)):
        raise ValueError(f"adapter {name!r} must be a DebugAdapter subclass")
    _ADAPTERS[name.strip()] = adapter_cls


def get_debug_adapter(name: str = "null") -> DebugAdapter:
    """Instantiate a registered adapter; unknown names raise ``ValueError``."""
    try:
        adapter_cls = _ADAPTERS[name]
    except KeyError:
        module_name = _LAZY_ADAPTER_MODULES.get(name)
        if module_name:
            import importlib

            try:
                importlib.import_module(module_name)  # registers itself
            except ImportError:
                pass
            adapter_cls = _ADAPTERS.get(name)
        else:
            adapter_cls = None
        if adapter_cls is None:
            known = ", ".join(sorted(_ADAPTERS))
            raise ValueError(
                f"unknown debug adapter: {name!r} (registered: {known})"
            ) from None
    return adapter_cls()


def adapter_names() -> list[str]:
    return sorted(_ADAPTERS)


# --------------------------------------------------------------------------- #
# dump schema
# --------------------------------------------------------------------------- #

def _bounded(value, limit: int = MAX_VALUE_CHARS) -> str:
    text = "" if value is None else str(value)
    return text[:limit]


def _bounded_or_none(value, limit: int):
    return None if value is None else str(value)[:limit]


#: Field-level length caps: the dump contract is enforced on write *and* read.
FIELD_LIMITS = {
    "adapter": 100,
    "target": 1000,
    "created_at": 100,
    "stopped_reason": 200,
    "breakpoint.file": 1000,
    "breakpoint.exception": 200,
    "breakpoint.condition": MAX_VALUE_CHARS,
}


def make_dump(
    *,
    adapter: str,
    target: str,
    breakpoint: dict,
    stack: list[dict],
    scopes: list[dict],
    stopped_reason: str = "",
    truncated: bool = False,
) -> dict:
    """Build a versioned dump.

    Shape::

        {
          "schema_version": 1,
          "adapter": "dap-python",
          "target": "...",
          "created_at": "2026-12-18T09:00:00Z",
          "stopped_reason": "exception",
          "breakpoint": {"file", "line", "exception", "condition"},
          "stack": [{"frame_id", "name", "file", "line"}],
          "scopes": [{"name", "variables": [{"name", "type", "value"}]}],
          "truncated": false
        }
    """
    return {
        "schema_version": DUMP_SCHEMA_VERSION,
        "adapter": _bounded(adapter, FIELD_LIMITS["adapter"]),
        "target": _bounded(target, FIELD_LIMITS["target"]),
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "stopped_reason": _bounded(stopped_reason, FIELD_LIMITS["stopped_reason"]),
        "breakpoint": {
            "file": _bounded_or_none(breakpoint.get("file"), FIELD_LIMITS["breakpoint.file"]),
            "line": breakpoint.get("line"),
            "exception": _bounded_or_none(
                breakpoint.get("exception"), FIELD_LIMITS["breakpoint.exception"]
            ),
            "condition": _bounded_or_none(
                breakpoint.get("condition"), FIELD_LIMITS["breakpoint.condition"]
            ),
        },
        "stack": stack,
        "scopes": scopes,
        "truncated": bool(truncated),
    }


#: Required top-level fields and their expected Python types.
_DUMP_FIELDS = {
    "schema_version": int,
    "adapter": str,
    "target": str,
    "created_at": str,
    "stopped_reason": str,
    "breakpoint": dict,
    "stack": list,
    "scopes": list,
    "truncated": bool,
}


def validate_dump(dump: dict) -> dict:
    """Raise ``ValueError`` unless ``dump`` matches the schema; else return it."""
    if not isinstance(dump, dict):
        raise ValueError(f"debug dump must be a JSON object, got {type(dump).__name__}")
    for field, expected in _DUMP_FIELDS.items():
        if field not in dump:
            raise ValueError(f"debug dump is missing field {field!r}")
        value = dump[field]
        # bool is an int subclass: reject it where an int is expected.
        if expected is int and isinstance(value, bool):
            raise ValueError(f"debug dump field {field!r} has the wrong type: bool")
        if not isinstance(value, expected):
            raise ValueError(
                f"debug dump field {field!r} has the wrong type: "
                f"{type(value).__name__} (expected {expected.__name__})"
            )
    for field, limit in FIELD_LIMITS.items():
        if field.startswith("breakpoint."):
            value = (dump.get("breakpoint") or {}).get(field.split(".", 1)[1])
        else:
            value = dump.get(field)
        if value is not None and len(str(value)) > limit:
            raise ValueError(
                f"debug dump field {field!r} exceeds its limit of {limit} characters"
            )
    if dump["schema_version"] != DUMP_SCHEMA_VERSION:
        raise ValueError(
            f"unsupported debug dump schema_version: {dump['schema_version']} "
            f"(this build supports {DUMP_SCHEMA_VERSION})"
        )
    for frame in dump["stack"]:
        if not isinstance(frame, dict) or "frame_id" not in frame:
            raise ValueError(f"malformed stack frame: {frame!r}")
    for scope in dump["scopes"]:
        if not isinstance(scope, dict) or not isinstance(scope.get("variables"), list):
            raise ValueError(f"malformed scope: {scope!r}")
    return dump


def collect_dump(
    adapter: DebugAdapter,
    *,
    target: str,
    breakpoint: dict,
    stopped_reason: str = "",
    max_frames: int = MAX_FRAMES,
    max_variables: int = MAX_VARIABLES_PER_SCOPE,
) -> dict:
    """Drive ``adapter`` (already stopped at a breakpoint) into a dump.

    Stack frames and per-scope variables are capped; the dump records
    ``truncated`` when anything was dropped.
    """
    stack = list(adapter.get_stack())
    truncated = len(stack) > max_frames
    stack = stack[:max_frames]
    scopes: list[dict] = []
    top = stack[0]["frame_id"] if stack else None
    if top is not None:
        raw_scopes = list(adapter.get_scopes(top))
        if len(raw_scopes) > MAX_SCOPES:
            truncated = True
            raw_scopes = raw_scopes[:MAX_SCOPES]
        for scope in raw_scopes:
            variables = list(adapter.get_variables(scope.get("variables_reference", 0)))
            if len(variables) > max_variables:
                truncated = True
                variables = variables[:max_variables]
            scopes.append(
                {
                    "name": _bounded(scope.get("name"), 100),
                    "variables": [
                        {
                            "name": _bounded(var.get("name"), 100),
                            "type": _bounded(var.get("type"), 100),
                            "value": _bounded(var.get("value")),
                        }
                        for var in variables
                    ],
                }
            )
    return make_dump(
        adapter=adapter.name,
        target=target,
        breakpoint=breakpoint,
        stack=[
            {
                "frame_id": frame.get("frame_id"),
                "name": _bounded(frame.get("name"), 200),
                "file": _bounded(frame.get("file"), 500),
                "line": frame.get("line"),
            }
            for frame in stack
        ],
        scopes=scopes,
        stopped_reason=stopped_reason,
        truncated=truncated,
    )


# --------------------------------------------------------------------------- #
# persistence + summaries
# --------------------------------------------------------------------------- #

def debug_dir(artifacts_dir: str | Path) -> Path:
    return Path(artifacts_dir) / "artifacts" / DEBUG_DIRNAME


def write_dump(artifacts_dir: str | Path, dump: dict) -> Path:
    """Validate and persist one dump; returns the written path."""
    validate_dump(dump)
    directory = debug_dir(artifacts_dir)
    directory.mkdir(parents=True, exist_ok=True)
    stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
    path = directory / f"dump-{stamp}-{len(list(directory.glob('dump-*.json')))}.json"
    path.write_text(
        json.dumps(dump, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return path


def load_debug_dumps(artifacts_dir: str | Path) -> list[dict]:
    """All valid dumps under ``<artifacts_dir>/artifacts/debug``, oldest first."""
    directory = debug_dir(artifacts_dir)
    if not directory.is_dir():
        return []
    dumps: list[dict] = []
    for path in sorted(directory.glob("dump-*.json")):
        try:
            dumps.append(validate_dump(json.loads(path.read_text(encoding="utf-8"))))
        except (OSError, ValueError):
            continue  # a corrupt dump must not abort the run
    return dumps


def summarize_dump(dump: dict, max_chars: int = 2000) -> str:
    """Compact, LLM-oriented rendering of one dump (always bounded)."""
    lines = [
        f"adapter={dump.get('adapter')} stopped={dump.get('stopped_reason') or '-'} "
        f"target={_bounded(dump.get('target'), 200)}"
    ]
    bp = dump.get("breakpoint") or {}
    lines.append(
        "breakpoint="
        + ",".join(
            f"{key}:{bp.get(key)}" for key in ("file", "line", "exception", "condition")
            if bp.get(key) is not None
        )
    )
    stack = dump.get("stack") or []
    for frame in stack[:5]:
        lines.append(
            f"  at {frame.get('name')} ({frame.get('file')}:{frame.get('line')})"
        )
    if len(stack) > 5:
        lines.append(f"  ... {len(stack) - 5} more frame(s)")
    for scope in (dump.get("scopes") or [])[:3]:
        lines.append(f"  [{scope.get('name')}]")
        for var in (scope.get("variables") or [])[:10]:
            lines.append(f"    {var.get('name')}: {var.get('type')} = {var.get('value')}")
        extra = len(scope.get("variables") or []) - 10
        if extra > 0:
            lines.append(f"    ... {extra} more variable(s)")
    if dump.get("truncated"):
        lines.append("  (truncated by the probe)")
    text = "\n".join(lines)
    return text[:max_chars]


def debug_context(artifacts_dir: str | Path, max_chars: int = 4000) -> str:
    """Summaries of all dumps, bounded as a block (for the locate prompt)."""
    dumps = load_debug_dumps(artifacts_dir)
    if not dumps:
        return ""
    blocks = [summarize_dump(dump) for dump in dumps]
    return ("\n\n".join(blocks))[:max_chars]


# --------------------------------------------------------------------------- #
# DAP adapter (drives an external Debug Adapter Protocol process)
# --------------------------------------------------------------------------- #

class DAPDebugAdapter(DebugAdapter):
    """Drive an external DAP adapter process (debugpy, netcoredbg, ...).

    ``command`` is the adapter executable.  ``launch_args`` / ``attach_args``
    are merged into the ``launch`` / ``attach`` request; when ``attach_args``
    is non-empty an ``attach`` request is sent instead of ``launch``.
    Breakpoints must be set before the first continue/step: DAP requires
    ``configurationDone`` after breakpoints, so it is sent lazily.
    """

    name = "dap"

    def __init__(
        self,
        command: list[str],
        *,
        launch_args: dict | None = None,
        attach_args: dict | None = None,
        cwd: str | None = None,
        timeout: float = 10.0,
    ):
        self.command = list(command)
        self.launch_args = dict(launch_args or {})
        self.attach_args = dict(attach_args or {})
        self.cwd = cwd
        self.timeout = timeout
        self._process = None
        self._client = None
        self._configured = False
        self._thread_id = None
        self._pending_launch: int | None = None
        self._stopped: dict = {}

    def _require_client(self) -> DAPClient:
        if self._client is None:
            raise DebugAdapterError("DAP adapter is not started; call start() first")
        return self._client

    def start(self, *, target: str) -> None:
        if self._client is not None:
            raise DebugAdapterError("DAP adapter is already started")
        self._process = subprocess.Popen(
            self.command,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            cwd=self.cwd,
        )
        try:
            self._client = DAPClient(
                self._process.stdout, self._process.stdin, timeout=self.timeout
            )
            self._client.start()
            self._client.initialize()
            if self.attach_args:
                self._pending_launch = self._client.attach(
                    {**self.attach_args, "target": target}, wait=False
                )
            else:
                # debugpy answers launch only after configurationDone: do not
                # block here, the initialized event is the real handshake.
                self._pending_launch = self._client.launch(
                    {"program": target, **self.launch_args}, wait=False
                )
            self._client.wait_event("initialized")
        except BaseException:
            # A failed handshake must not leave the adapter process running.
            self.stop()
            raise

    def set_breakpoint(
        self,
        *,
        file: str | None = None,
        line: int | None = None,
        exception: str | None = None,
        condition: str | None = None,
    ) -> None:
        client = self._require_client()
        if exception:
            client.set_exception_breakpoints([exception])
            return
        if not file or line is None:
            raise DebugAdapterError("a source breakpoint needs both file and line")
        breakpoint = {"line": int(line)}
        if condition:
            breakpoint["condition"] = condition
        body = client.set_breakpoints(file, [breakpoint])
        verified = [bp for bp in body.get("breakpoints") or [] if bp.get("verified")]
        if not verified:
            raise DebugAdapterError(f"DAP adapter rejected the breakpoint at {file}:{line}")

    def _ensure_configuration_done(self) -> None:
        if not self._configured:
            self._require_client().configuration_done()
            self._configured = True
            self._check_launch()

    def _check_launch(self) -> None:
        """Surface a failed (or missing) launch response that was not awaited."""
        seq = self._pending_launch
        if seq is None:
            return
        self._pending_launch = None
        response = self._require_client().take_response(
            seq, timeout=self._require_client().timeout
        )
        if response is None:
            raise DebugAdapterError("the adapter never answered the launch request")
        if not response.get("success", False):
            raise DebugAdapterError(
                "the adapter rejected the launch request: "
                f"{response.get('message') or response}"
            )

    def _wait_stopped(self) -> dict:
        event = self._require_client().wait_event("stopped")
        self._stopped = event.get("body") or {}
        thread_id = self._stopped.get("threadId")
        if thread_id is not None:
            self._thread_id = thread_id
        return self._stopped

    def continue_(self) -> dict:
        self._ensure_configuration_done()
        self._require_client().continue_(self._thread_id or 1)
        return self._wait_stopped()

    def step(self, kind: str = "next") -> dict:
        client = self._require_client()
        self._ensure_configuration_done()
        methods = {"next": client.next_, "in": client.step_in, "out": client.step_out}
        try:
            method = methods[kind]
        except KeyError:
            raise ValueError(
                f"unknown step kind: {kind!r} (expected next/in/out)"
            ) from None
        method(self._thread_id or 1)
        return self._wait_stopped()

    def get_stack(self) -> list[dict]:
        body = self._require_client().stack_trace(self._thread_id or 1)
        frames = []
        for frame in body.get("stackFrames") or []:
            source = frame.get("source") or {}
            frames.append(
                {
                    "frame_id": frame.get("id"),
                    "name": frame.get("name"),
                    "file": source.get("path") or source.get("name"),
                    "line": frame.get("line"),
                }
            )
        return frames

    def get_scopes(self, frame_id: int) -> list[dict]:
        body = self._require_client().scopes(frame_id)
        return [
            {
                "name": scope.get("name"),
                "variables_reference": scope.get("variablesReference", 0),
            }
            for scope in body.get("scopes") or []
        ]

    def get_variables(self, variables_reference: int) -> list[dict]:
        if not variables_reference:
            return []
        body = self._require_client().variables(variables_reference)
        return [
            {"name": var.get("name"), "type": var.get("type"), "value": var.get("value")}
            for var in body.get("variables") or []
        ]

    def stop(self) -> None:
        client, process = self._client, self._process
        self._client = None
        self._process = None
        self._configured = False
        self._thread_id = None
        self._pending_launch = None
        self._stopped = {}
        if client is not None:
            client.disconnect(terminate_debuggee=True, timeout=2.0)
        if process is not None:
            try:
                process.terminate()
                process.wait(timeout=5)
            except Exception:  # noqa: BLE001 - best effort cleanup
                try:
                    process.kill()
                    process.wait(timeout=5)
                except Exception:  # noqa: BLE001
                    pass
            for stream in (process.stdin, process.stdout):
                try:
                    if stream is not None:
                        stream.close()
                except OSError:
                    pass
        if client is not None:
            client.join(timeout=2)


register_debug_adapter("dap", DAPDebugAdapter)


# --------------------------------------------------------------------------- #
# IDE (VS Code) configuration generation
# --------------------------------------------------------------------------- #

#: Per-adapter launch configuration templates.
_LAUNCH_TEMPLATES = {
    "null": [
        {
            "name": "bugfix-loop: attach (manual)",
            "type": "node",
            "request": "attach",
            "port": 9229,
        }
    ],
    "dap-python": [
        {
            "name": "bugfix-loop: Python",
            "type": "debugpy",
            "request": "launch",
            "program": "${file}",
            "console": "integratedTerminal",
        }
    ],
    "cdp-browser": [
        {
            "name": "bugfix-loop: Browser",
            "type": "chrome",
            "request": "launch",
            "url": "http://localhost:8080",
        }
    ],
    "uloop-unity": [
        {
            "name": "bugfix-loop: Unity",
            "type": "vstuc",
            "request": "attach",
            "endPoint": "127.0.0.1:56000",
        }
    ],
}


def launch_configurations(adapter: str = "null") -> list[dict]:
    return [dict(item) for item in _LAUNCH_TEMPLATES.get(adapter, _LAUNCH_TEMPLATES["null"])]


def _merge_named(existing: list, additions: list, key: str = "name") -> list:
    """Append additions whose ``key`` value is not present yet (order kept)."""
    seen = {item.get(key) for item in existing if isinstance(item, dict)}
    merged = list(existing)
    for item in additions:
        if item.get(key) not in seen:
            merged.append(item)
            seen.add(item.get(key))
    return merged


def write_vscode_configs(
    repo: str | Path, *, adapter: str = "null", command: str = "bugfix-loop"
) -> list[str]:
    """Create/merge ``.vscode/launch.json`` and ``.vscode/tasks.json``.

    Existing configurations/tasks are preserved; only missing entries are
    appended (idempotent).  A file that is not valid JSON aborts with
    ``ValueError`` instead of being overwritten.  Returns the written paths.
    """
    vscode = Path(repo) / ".vscode"
    vscode.mkdir(parents=True, exist_ok=True)

    launch_path = vscode / "launch.json"
    if launch_path.is_file():
        launch = json.loads(launch_path.read_text(encoding="utf-8"))
        if not isinstance(launch, dict):
            raise ValueError(f"{launch_path} must contain a JSON object")
    else:
        launch = {"version": "0.2.0", "configurations": []}
    launch["configurations"] = _merge_named(
        list(launch.get("configurations") or []), launch_configurations(adapter)
    )
    launch_path.write_text(
        json.dumps(launch, ensure_ascii=False, indent=4) + "\n", encoding="utf-8"
    )

    tasks_path = vscode / "tasks.json"
    if tasks_path.is_file():
        tasks = json.loads(tasks_path.read_text(encoding="utf-8"))
        if not isinstance(tasks, dict):
            raise ValueError(f"{tasks_path} must contain a JSON object")
    else:
        tasks = {"version": "2.0.0", "tasks": []}
    additions = [
        {
            "label": "bugfix-loop: run task",
            "type": "shell",
            "command": f"{command} run --task ${{input:bugfixTask}}",
            "problemMatcher": [],
        }
    ]
    tasks["tasks"] = _merge_named(list(tasks.get("tasks") or []), additions, key="label")
    inputs = list(tasks.get("inputs") or [])
    if not any(item.get("id") == "bugfixTask" for item in inputs if isinstance(item, dict)):
        inputs.append(
            {
                "id": "bugfixTask",
                "type": "promptString",
                "description": "Path to the bugfix task JSON",
            }
        )
    tasks["inputs"] = inputs
    tasks_path.write_text(
        json.dumps(tasks, ensure_ascii=False, indent=4) + "\n", encoding="utf-8"
    )
    return [str(launch_path), str(tasks_path)]


__all__ = [
    "DEBUG_DIRNAME",
    "DUMP_SCHEMA_VERSION",
    "DebugAdapter",
    "DebugAdapterError",
    "DAPDebugAdapter",
    "NullDebugAdapter",
    "adapter_names",
    "collect_dump",
    "debug_context",
    "debug_dir",
    "get_debug_adapter",
    "launch_configurations",
    "load_debug_dumps",
    "make_dump",
    "register_debug_adapter",
    "summarize_dump",
    "validate_dump",
    "write_dump",
    "write_vscode_configs",
]
