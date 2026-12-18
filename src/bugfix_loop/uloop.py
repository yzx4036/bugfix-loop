"""Unity Editor automation through the third-party uloop CLI.

uloop (Unity package ``io.github.hatayama.uloopmcp`` plus a CLI) talks to the
editor's CLI Loop Server.  This module wraps it for the debug probe:

- :class:`UloopClient` - a thin, injectable subprocess wrapper that parses
  uloop's JSON replies and fails loudly on ``Success != true``;
- :class:`UloopDebugAdapter` - maps pause points, stepping and watch values
  onto the :class:`~bugfix_loop.probe.DebugAdapter` interface.

The Unity editor must already be open with the target project loaded;
``project_path`` points at that project (not at a verification sandbox).
"""

from __future__ import annotations

import json
import os
import re
import subprocess

from .probe import DebugAdapter, DebugAdapterError, register_debug_adapter
from .tools import archive_artifact

#: Environment variable overriding the uloop executable (or command prefix).
ULOOP_ENV = "ULOOP_EXECUTABLE"

_ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")


class UloopError(DebugAdapterError):
    """uloop is missing, failed, timed out or returned malformed output."""


def _parse_json(text: str) -> dict:
    """Extract the first JSON object from possibly noisy uloop output."""
    text = _ANSI_RE.sub("", text)
    start, end = text.find("{"), text.rfind("}")
    if start < 0 or end <= start:
        raise UloopError(f"uloop returned no JSON: {text[-2000:]}")
    try:
        data = json.loads(text[start : end + 1])
    except json.JSONDecodeError as exc:
        raise UloopError(f"uloop returned invalid JSON: {exc}: {text[-2000:]}") from exc
    if not isinstance(data, dict):
        raise UloopError(f"uloop returned a non-object JSON payload: {data!r}")
    return data


class UloopClient:
    """Run uloop commands and parse their JSON replies.

    ``executable`` is a command prefix: a string (``"uloop"``) or a list
    (tests use ``[python, fake_uloop.py]``).  Defaults to ``$ULOOP_EXECUTABLE``
    then ``uloop`` on PATH.
    """

    def __init__(self, executable=None, *, project_path=None, timeout: float = 120):
        if executable is None:
            executable = os.environ.get(ULOOP_ENV) or "uloop"
        self.command = [executable] if isinstance(executable, str) else list(executable)
        self.project_path = project_path
        self.timeout = timeout

    def run(self, *args, timeout: float | None = None) -> dict:
        command = [*self.command, *[str(arg) for arg in args]]
        if self.project_path:
            command += ["--project-path", str(self.project_path)]
        try:
            proc = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=timeout or self.timeout,
                encoding="utf-8",
                errors="replace",
            )
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise UloopError(f"cannot run uloop {args}: {exc}") from exc
        output = (proc.stdout or "") + (proc.stderr or "")
        if proc.returncode != 0:
            raise UloopError(
                f"uloop {' '.join(str(arg) for arg in args)} failed "
                f"(exit {proc.returncode}): {output[-2000:]}"
            )
        data = _parse_json(output)
        if "Success" in data and data["Success"] is not True:
            raise UloopError(
                f"uloop {' '.join(str(arg) for arg in args)} reported failure: "
                f"{data.get('Error') or data.get('ErrorMessage') or data}"
            )
        return data

    def status(self) -> dict:
        return self.run("status")


class UloopDebugAdapter(DebugAdapter):
    """Probe adapter backed by uloop pause points and watch expressions.

    Not DAP: there is no full locals protocol.  Variables come from the watch
    expressions registered in ``start`` (the ``watch`` scope), and the call
    stack from ``execute-dynamic-code``.
    """

    name = "uloop-unity"

    #: Cap on dynamic-code output kept in the dump (the probe caps again).
    MAX_STACK_CHARS = 20_000

    def __init__(
        self,
        client: UloopClient | None = None,
        *,
        watch_expressions=None,
        artifacts_dir: str | None = None,
    ):
        self.client = client or UloopClient()
        self.watch_expressions = list(watch_expressions or [])
        self.artifacts_dir = artifacts_dir
        self._armed = False
        self._paused = False
        self._watch_ids: list[str] = []

    def start(self, *, target: str) -> None:
        status = self.client.status()
        if status.get("Ready") is not True:
            raise DebugAdapterError(
                f"Unity editor is not ready for uloop (status={status}); "
                "open the project in Unity first"
            )
        for index, expression in enumerate(self.watch_expressions):
            watch_id = f"bugfix-watch-{index}"
            self.client.run("enable-watch", "--expression", expression, "--id", watch_id)
            self._watch_ids.append(watch_id)
        self._armed = False
        self._paused = False

    def set_breakpoint(
        self,
        *,
        file: str | None = None,
        line: int | None = None,
        exception: str | None = None,
        condition: str | None = None,
    ) -> None:
        if exception:
            raise DebugAdapterError(
                "the uloop adapter does not support exception breakpoints"
            )
        if not file or line is None:
            raise DebugAdapterError("a uloop pause point needs both file and line")
        args = ["enable-pause-point", "--file", file, "--line", str(line)]
        if condition:
            args += ["--hit-when", condition]
        self.client.run(*args)
        self._armed = True
        self._paused = False

    def continue_(self) -> dict:
        if not self._armed:
            raise DebugAdapterError("no pause point armed; call set_breakpoint first")
        self.client.run("await-pause-point")
        self._paused = True
        self._archive_logs()
        return {"reason": "pause-point", "threadId": 1}

    def _archive_logs(self) -> None:
        """Persist the editor log tail next to the dump (best effort)."""
        if not self.artifacts_dir:
            return
        try:
            logs = self.client.run("get-logs")
        except UloopError:
            return
        try:
            archive_artifact(
                self.artifacts_dir,
                "unity-editor-logs.json",
                json.dumps(logs, ensure_ascii=False, indent=2),
                kind="log",
                source="uloop get-logs",
            )
        except OSError:
            # Archiving is best effort: it must never break the debug session.
            return

    def step(self, kind: str = "next") -> dict:
        if not self._paused:
            raise DebugAdapterError("not paused; cannot step")
        if kind not in ("next", "in", "out"):
            raise ValueError(f"unknown step kind: {kind!r} (expected next/in/out)")
        # Unity's Play Mode offers a single frame step; all kinds map to it.
        self.client.run("control-play-mode", "--action", "Step")
        return {"reason": "step", "threadId": 1}

    def get_stack(self) -> list[dict]:
        data = self.client.run(
            "execute-dynamic-code", "--code", "return System.Environment.StackTrace;"
        )
        text = str(data.get("Result") or "")[: self.MAX_STACK_CHARS]
        frames: list[dict] = []
        for raw in text.splitlines():
            line = raw.strip()
            if not line.startswith("at "):
                continue
            location = line[3:]
            file_name, number = None, None
            match = re.search(r"\bin ([^()]+?):(\d+)$", location) or re.search(
                r"\(([^()]+?):(\d+)\)$", location
            )
            if match:
                file_name, number = match.group(1), int(match.group(2))
            frames.append(
                {
                    "frame_id": len(frames) + 1,
                    "name": location,
                    "file": file_name,
                    "line": number,
                }
            )
        return frames

    def get_scopes(self, frame_id: int) -> list[dict]:
        if not self._watch_ids:
            return []
        return [{"name": "watch", "variables_reference": 1}]

    def get_variables(self, variables_reference: int) -> list[dict]:
        if variables_reference != 1 or not self._watch_ids:
            return []
        data = self.client.run("get-watch-values")
        variables = []
        for item in data.get("Values") or data.get("Watches") or []:
            if not isinstance(item, dict):
                continue
            variables.append(
                {
                    "name": str(item.get("Id") or item.get("Expression") or "watch"),
                    "type": str(item.get("Type") or ""),
                    "value": str(item.get("Value")),
                }
            )
        return variables


register_debug_adapter("uloop-unity", UloopDebugAdapter)

__all__ = ["ULOOP_ENV", "UloopClient", "UloopDebugAdapter", "UloopError"]
