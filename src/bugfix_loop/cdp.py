"""Chrome DevTools Protocol (CDP) client and debug adapter.

CDP is JSON-RPC over a WebSocket: this module uses the optional
``websocket-client`` dependency (``pip install -e ".[cdp]"``).  It drives
Node's inspector (``node --inspect-brk``) and Chromium-based browsers
equally -- both speak the same protocol.

The adapter maps CDP onto the probe interface: ``Debugger.paused`` events
provide the call stack, scope chain and (through ``Runtime.getProperties``)
variables.
"""

from __future__ import annotations

import json
import threading
import time

from .probe import DebugAdapter, DebugAdapterError, register_debug_adapter


class CDPError(DebugAdapterError):
    """The endpoint refused the connection or answered with an error."""


def _require_websocket():
    try:
        import websocket
    except ModuleNotFoundError:  # pragma: no cover - depends on the environment
        raise CDPError(
            'websocket-client is required for CDP support: pip install -e ".[cdp]"'
        ) from None
    return websocket


class CDPClient:
    """Synchronous CDP client: requests by id, events queued for later.

    Calls are serialised by one lock: concurrent callers take turns instead of
    stealing each other's WebSocket frames.  There is no concurrent I/O.
    """

    def __init__(self, ws_url: str, *, timeout: float = 10.0):
        self.ws_url = ws_url
        self.timeout = timeout
        self._ws = None
        self._seq = 0
        self._events: list[dict] = []
        self._lock = threading.RLock()

    def connect(self) -> None:
        websocket = _require_websocket()
        with self._lock:
            try:
                self._ws = websocket.create_connection(self.ws_url, timeout=self.timeout)
            except (OSError, websocket.WebSocketException) as exc:
                raise CDPError(
                    f"cannot connect to CDP endpoint {self.ws_url}: {exc}"
                ) from exc

    def close(self) -> None:
        with self._lock:
            if self._ws is not None:
                try:
                    self._ws.close()
                except OSError:
                    pass
                self._ws = None

    def _recv(self, deadline: float, what: str) -> dict:
        if self._ws is None:
            raise CDPError("CDP client is not connected")
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            raise CDPError(f"timeout waiting for {what}")
        websocket = _require_websocket()
        try:
            self._ws.settimeout(remaining)
            raw = self._ws.recv()
        except websocket.WebSocketTimeoutException:
            raise CDPError(f"timeout waiting for {what}") from None
        except (OSError, websocket.WebSocketException) as exc:
            raise CDPError(f"CDP connection failed while waiting for {what}: {exc}") from exc
        try:
            message = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise CDPError(f"invalid CDP payload: {exc}") from exc
        if not isinstance(message, dict):
            raise CDPError(f"CDP payload is not a JSON object: {message!r}")
        return message

    def send(self, method: str, params: dict | None = None, *, timeout: float | None = None) -> dict:
        """Send one command and return its ``result`` (events are queued)."""
        with self._lock:
            if self._ws is None:
                raise CDPError("CDP client is not connected")
            self._seq += 1
            seq = self._seq
            # The deadline covers the write as well as the response.
            deadline = time.monotonic() + (self.timeout if timeout is None else timeout)
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise CDPError(f"timeout waiting for CDP response to {method!r}")
            websocket = _require_websocket()
            try:
                self._ws.settimeout(remaining)  # also bounds a blocking write
                self._ws.send(
                    json.dumps({"id": seq, "method": method, "params": params or {}})
                )
            except websocket.WebSocketTimeoutException:
                raise CDPError(
                    f"timeout waiting for CDP response to {method!r}"
                ) from None
            except (OSError, websocket.WebSocketException) as exc:
                raise CDPError(f"cannot send CDP command {method!r}: {exc}") from exc
            while True:
                message = self._recv(deadline, f"CDP response to {method!r}")
                if message.get("id") == seq:
                    if "error" in message:
                        raise CDPError(f"CDP command {method!r} failed: {message['error']}")
                    return message.get("result") or {}
                if "method" in message:
                    self._events.append(message)

    def wait_event(self, method: str, *, timeout: float | None = None) -> dict:
        """Wait for (and consume) the next event named ``method``."""
        with self._lock:
            deadline = time.monotonic() + (
                self.timeout if timeout is None else timeout
            )
            while True:
                for index, event in enumerate(self._events):
                    if event.get("method") == method:
                        return self._events.pop(index)
                message = self._recv(deadline, f"CDP event {method!r}")
                if "method" in message:
                    self._events.append(message)

    def pop_event(self, method: str) -> dict | None:
        """Consume an already-received event without waiting."""
        with self._lock:
            for index, event in enumerate(self._events):
                if event.get("method") == method:
                    return self._events.pop(index)
            return None


class CDPDebugAdapter(DebugAdapter):
    """Debug adapter for any CDP endpoint (Node inspector, Chrome, Edge...).

    ``target`` is the WebSocket URL.  ``pause_on_start`` consumes the initial
    ``Debugger.paused`` that ``--inspect-brk``-style targets emit.
    """

    name = "cdp"

    def __init__(self, *, timeout: float = 10.0, pause_on_start: bool = False):
        self.timeout = timeout
        self.pause_on_start = pause_on_start
        self._client: CDPClient | None = None
        self._paused: dict = {}
        self._scope_objects: dict[int, str] = {}
        self._next_scope_ref = 1
        self._script_urls: dict[str, str] = {}
        self._released = False
        self._pending_breakpoints: list[dict] = []

    def _require_client(self) -> CDPClient:
        if self._client is None:
            raise DebugAdapterError("CDP adapter is not started; call start() first")
        return self._client

    def start(self, *, target: str) -> None:
        if self._client is not None:
            raise DebugAdapterError("CDP adapter is already started")
        self._client = CDPClient(target, timeout=self.timeout)
        self._client.connect()
        self._client.send("Debugger.enable")
        self._client.send("Runtime.enable")
        # ``Runtime.runIfWaitingForDebugger`` is deliberately NOT sent here:
        # a --inspect-brk target must stay parked until breakpoints are set.
        self._released = False
        self._drain_scripts()

    def _drain_scripts(self) -> None:
        """Collect Debugger.scriptParsed events: scriptId -> url."""
        if self._client is None:
            return
        while True:
            event = self._client.pop_event("Debugger.scriptParsed")
            if event is None:
                return
            params = event.get("params") or {}
            script_id = params.get("scriptId")
            url = params.get("url")
            if script_id is not None and url:
                self._script_urls[str(script_id)] = url

    @staticmethod
    def _normalise(url_or_path: str) -> str:
        from urllib.parse import unquote

        text = url_or_path.strip()
        if text.startswith("file://"):
            text = unquote(text[len("file://"):])
        return text.replace("\\", "/").lower()

    def _resolve_url(self, file: str) -> str | None:
        """Map a source path to the exact script URL the target reported.

        Exact matches win; otherwise the path-suffix match is used.  An
        ambiguous match fails closed.  ``None`` means nothing matched yet.
        """
        self._drain_scripts()
        wanted = self._normalise(file)
        exact: list[str] = []
        suffix: list[str] = []
        for url in self._script_urls.values():
            normalised = self._normalise(url)
            if normalised == wanted:
                exact.append(url)
            elif normalised.endswith("/" + wanted.lstrip("/")):
                suffix.append(url)
        candidates = exact or suffix
        unique = sorted(set(candidates))
        if len(unique) > 1:
            raise DebugAdapterError(
                f"ambiguous script URL for {file!r}: {unique}"
            )
        return unique[0] if unique else None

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
            state = "uncaught" if exception in ("uncaught", "exception") else exception
            client.send("Debugger.setPauseOnExceptions", {"state": state})
            return
        if not file or line is None:
            raise DebugAdapterError("a CDP breakpoint needs both file and line")
        url = self._resolve_url(file)
        if url is None:
            # No parsed script matches (yet): a --inspect-brk target is parked
            # before loading its scripts, so defer until continue_() releases it.
            self._pending_breakpoints.append(
                {"file": file, "line": int(line), "condition": condition or ""}
            )
            return
        self._apply_breakpoint(url, int(line), condition or "")

    def _apply_breakpoint(self, url: str, line: int, condition: str) -> None:
        result = self._require_client().send(
            "Debugger.setBreakpointByUrl",
            {
                "url": url,
                "lineNumber": line - 1,  # CDP is 0-based
                "condition": condition,
            },
        )
        if not result.get("breakpointId"):
            raise DebugAdapterError(f"CDP adapter rejected the breakpoint at {url}:{line}")

    def _wait_paused(self) -> dict:
        event = self._require_client().wait_event("Debugger.paused")
        self._paused = event.get("params") or {}
        # Scope references belong to one pause: stale objectIds are refused
        # instead of being queried after the target resumed.
        self._scope_objects = {}
        return {
            "reason": self._paused.get("reason", ""),
            "threadId": 1,
        }

    def wait_paused(self) -> dict:
        """Wait for the next ``Debugger.paused`` event (no resume sent)."""
        return self._wait_paused()

    def evaluate(self, expression: str) -> dict:
        """Evaluate JavaScript in the target (returns the CDP result)."""
        return self._require_client().send(
            "Runtime.evaluate",
            {"expression": expression, "returnByValue": True},
        )

    def _release(self) -> None:
        if self._released:
            return
        self._require_client().send("Runtime.runIfWaitingForDebugger")
        self._released = True
        if self.pause_on_start:
            self._wait_paused()  # consume the startup break

    def continue_(self) -> dict:
        self._release()
        # Deferred breakpoints can be resolved now that the target has
        # loaded its scripts (the startup pause is consumed by _release).
        for pending in self._pending_breakpoints:
            self._apply_breakpoint(
                self._resolve_url(pending["file"]) or pending["file"],
                pending["line"],
                pending["condition"],
            )
        self._pending_breakpoints = []
        self._require_client().send("Debugger.resume")
        return self._wait_paused()

    def step(self, kind: str = "next") -> dict:
        methods = {
            "next": "Debugger.stepOver",
            "in": "Debugger.stepInto",
            "out": "Debugger.stepOut",
        }
        try:
            method = methods[kind]
        except KeyError:
            raise ValueError(f"unknown step kind: {kind!r} (expected next/in/out)") from None
        if not self._paused:
            raise DebugAdapterError("not paused; cannot step")
        self._require_client().send(method)
        return self._wait_paused()

    def _frame(self, frame_id: int) -> dict:
        frames = self._paused.get("callFrames") or []
        if not 1 <= frame_id <= len(frames):
            raise DebugAdapterError(f"unknown frame id: {frame_id} (have {len(frames)})")
        return frames[frame_id - 1]

    def get_stack(self) -> list[dict]:
        frames = []
        for index, frame in enumerate(self._paused.get("callFrames") or []):
            location = frame.get("location") or {}
            frames.append(
                {
                    "frame_id": index + 1,
                    "name": frame.get("functionName") or "<anonymous>",
                    "file": frame.get("url")
                    or self._script_urls.get(str(location.get("scriptId")), ""),
                    "line": (location.get("lineNumber") or 0) + 1,
                }
            )
        return frames

    def get_scopes(self, frame_id: int) -> list[dict]:
        frame = self._frame(frame_id)
        scopes = []
        for scope in frame.get("scopeChain") or []:
            object_id = (scope.get("object") or {}).get("objectId")
            if not object_id:
                scopes.append({"name": scope.get("type"), "variables_reference": 0})
                continue
            reference = self._next_scope_ref
            self._next_scope_ref += 1
            self._scope_objects[reference] = object_id
            scopes.append({"name": scope.get("type"), "variables_reference": reference})
        return scopes

    def get_variables(self, variables_reference: int) -> list[dict]:
        object_id = self._scope_objects.get(variables_reference)
        if not object_id:
            return []
        result = self._require_client().send(
            "Runtime.getProperties", {"objectId": object_id, "ownProperties": True}
        )
        variables = []
        for prop in result.get("result") or []:
            value = prop.get("value") or {}
            variables.append(
                {
                    "name": prop.get("name"),
                    "type": value.get("type"),
                    "value": value.get("description", value.get("value")),
                }
            )
        return variables

    def stop(self) -> None:
        if self._client is not None:
            self._client.close()
            self._client = None
        self._paused = {}
        self._scope_objects = {}
        self._script_urls = {}
        self._released = False
        self._pending_breakpoints = []


register_debug_adapter("cdp", CDPDebugAdapter)

__all__ = ["CDPClient", "CDPDebugAdapter", "CDPError"]
