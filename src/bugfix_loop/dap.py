"""Minimal Debug Adapter Protocol (DAP) client.

DAP is JSON over a byte stream framed with ``Content-Length`` headers.
The client is transport-agnostic: it reads and writes binary file objects,
so a subprocess' pipes (real adapters such as debugpy) and in-memory
buffers (tests) work the same way.

Only the client side is implemented here; the adapter class that maps DAP
onto the probe interface lives in :mod:`bugfix_loop.probe`.
"""

from __future__ import annotations

import json
import threading
import time


class DAPError(RuntimeError):
    """The adapter sent garbage, failed a request, or stopped responding."""


def encode_message(payload: dict) -> bytes:
    """Frame one DAP message with its ``Content-Length`` header."""
    body = json.dumps(payload).encode("utf-8")
    return b"Content-Length: " + str(len(body)).encode("ascii") + b"\r\n\r\n" + body


def read_message(stream) -> dict | None:
    """Read one framed message from a binary stream.

    Returns ``None`` on a clean EOF, raises :class:`DAPError` on a malformed
    header, a truncated body or a non-object JSON payload.
    """
    headers: dict[str, str] = {}
    started = False
    while True:
        line = stream.readline()
        if not line:
            if started:
                raise DAPError("DAP stream ended in the middle of a header")
            return None
        if line in (b"\r\n", b"\n"):
            break
        started = True
        try:
            name, _, value = line.decode("ascii").partition(":")
        except UnicodeDecodeError as exc:
            raise DAPError(f"non-ASCII DAP header: {line!r}") from exc
        headers[name.strip().lower()] = value.strip()
    length = headers.get("content-length")
    if length is None:
        raise DAPError(f"DAP message without Content-Length header: {headers}")
    try:
        size = int(length)
    except ValueError:
        raise DAPError(f"invalid Content-Length: {length!r}") from None
    if size < 0:
        raise DAPError(f"invalid Content-Length: {length!r}")
    body = stream.read(size)
    while len(body) < size:
        chunk = stream.read(size - len(body))
        if not chunk:
            raise DAPError("DAP stream ended in the middle of a message")
        body += chunk
    try:
        message = json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise DAPError(f"invalid DAP payload: {exc}") from exc
    if not isinstance(message, dict):
        raise DAPError(f"DAP payload is not a JSON object: {message!r}")
    return message


class DAPClient:
    """Synchronous request/response client over a background reader thread.

    ``reader`` and ``writer`` are binary file objects (e.g.
    ``process.stdout`` / ``process.stdin``).  Responses are matched by
    ``request_seq``; events are queued and consumed by :meth:`wait_event`.
    """

    def __init__(self, reader, writer, *, timeout: float = 10.0):
        self._reader = reader
        self._writer = writer
        self.timeout = timeout
        self._seq = 0
        self._condition = threading.Condition()
        self._responses: dict[int, dict] = {}
        self._events: list[dict] = []
        self._closed = False
        self._error: BaseException | None = None
        self._thread = threading.Thread(target=self._read_loop, daemon=True)

    # -- plumbing -------------------------------------------------------

    def start(self) -> None:
        self._thread.start()

    def _read_loop(self) -> None:
        try:
            while True:
                message = read_message(self._reader)
                if message is None:
                    break
                with self._condition:
                    kind = message.get("type")
                    if kind == "response":
                        self._responses[message.get("request_seq")] = message
                    elif kind == "event":
                        self._events.append(message)
                    self._condition.notify_all()
        except BaseException as exc:  # noqa: BLE001 - surfaced to requesters
            with self._condition:
                self._error = exc
                self._condition.notify_all()
        finally:
            with self._condition:
                self._closed = True
                self._condition.notify_all()

    def _deadline_error(self, what: str, timeout: float) -> DAPError:
        if self._error is not None:
            return DAPError(f"DAP reader failed: {self._error}")
        if self._closed:
            return DAPError(f"DAP connection closed while waiting for {what}")
        return DAPError(f"timeout after {timeout:g}s waiting for {what}")

    def send_request(
        self,
        command: str,
        arguments: dict | None = None,
        *,
        timeout: float | None = None,
        wait: bool = True,
    ) -> dict | int | None:
        """Send one request and return the full (successful) response.

        With ``wait=False`` the request is only written and its sequence
        number is returned; consume the response later with
        :meth:`take_response`.  Some adapters (debugpy) answer ``launch``
        only after ``configurationDone``, so blocking on it would deadlock.
        """
        timeout = self.timeout if timeout is None else timeout
        with self._condition:
            self._seq += 1
            seq = self._seq
            message = {"seq": seq, "type": "request", "command": command}
            if arguments:
                message["arguments"] = arguments
            try:
                self._writer.write(encode_message(message))
                self._writer.flush()
            except OSError as exc:
                raise DAPError(f"cannot write DAP request {command!r}: {exc}") from exc
            if not wait:
                return seq
            deadline = time.monotonic() + timeout
            while seq not in self._responses:
                remaining = deadline - time.monotonic()
                if remaining <= 0 or self._closed or self._error is not None:
                    raise self._deadline_error(f"DAP response to {command!r}", timeout)
                self._condition.wait(remaining)
            response = self._responses.pop(seq)
        if not response.get("success", False):
            raise DAPError(
                f"DAP request {command!r} failed: "
                f"{response.get('message') or response.get('body') or response}"
            )
        return response

    def wait_event(self, event_name: str, *, timeout: float | None = None) -> dict:
        """Wait for (and consume) the next event named ``event_name``."""
        timeout = self.timeout if timeout is None else timeout
        deadline = time.monotonic() + timeout
        with self._condition:
            while True:
                for index, event in enumerate(self._events):
                    if event.get("event") == event_name:
                        return self._events.pop(index)
                remaining = deadline - time.monotonic()
                if remaining <= 0 or self._closed or self._error is not None:
                    raise self._deadline_error(f"DAP event {event_name!r}", timeout)
                self._condition.wait(remaining)

    # -- protocol helpers ----------------------------------------------

    def take_response(self, seq: int, *, timeout: float = 0.0) -> dict | None:
        """Consume a stored response (e.g. from a ``wait=False`` request)."""
        with self._condition:
            deadline = time.monotonic() + timeout
            while seq not in self._responses:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    return None
                self._condition.wait(remaining)
            return self._responses.pop(seq)

    def initialize(self, *, adapter_id: str = "bugfix-loop", **capabilities) -> dict:
        return self.send_request(
            "initialize",
            {
                "clientID": "bugfix-loop",
                "clientName": "bugfix-loop",
                "adapterID": adapter_id,
                "linesStartAt1": True,
                "columnsStartAt1": True,
                "pathFormat": "path",
                **capabilities,
            },
        )

    def launch(self, arguments: dict, *, wait: bool = True) -> dict | int | None:
        return self.send_request("launch", arguments, wait=wait)

    def attach(self, arguments: dict, *, wait: bool = True) -> dict | int | None:
        return self.send_request("attach", arguments, wait=wait)

    def set_breakpoints(self, source: str, breakpoints: list[dict]) -> dict:
        return self.send_request(
            "setBreakpoints",
            {"source": {"path": source}, "breakpoints": breakpoints},
        ).get("body", {})

    def set_exception_breakpoints(self, filters: list[str]) -> dict:
        return self.send_request("setExceptionBreakpoints", {"filters": filters})

    def configuration_done(self) -> dict:
        return self.send_request("configurationDone")

    def continue_(self, thread_id: int) -> dict:
        return self.send_request("continue", {"threadId": thread_id}).get("body", {})

    def next_(self, thread_id: int) -> dict:
        return self.send_request("next", {"threadId": thread_id})

    def step_in(self, thread_id: int) -> dict:
        return self.send_request("stepIn", {"threadId": thread_id})

    def step_out(self, thread_id: int) -> dict:
        return self.send_request("stepOut", {"threadId": thread_id})

    def stack_trace(self, thread_id: int) -> dict:
        return self.send_request("stackTrace", {"threadId": thread_id}).get("body", {})

    def scopes(self, frame_id: int) -> dict:
        return self.send_request("scopes", {"frameId": frame_id}).get("body", {})

    def variables(self, variables_reference: int) -> dict:
        return self.send_request(
            "variables", {"variablesReference": variables_reference}
        ).get("body", {})

    def disconnect(
        self, *, terminate_debuggee: bool = True, timeout: float | None = None
    ) -> dict:
        try:
            return self.send_request(
                "disconnect",
                {"terminateDebuggee": terminate_debuggee},
                timeout=timeout,
            )
        except (DAPError, OSError):
            return {}

    def join(self, timeout: float = 2.0) -> bool:
        """Wait for the reader thread; True when it finished."""
        self._thread.join(timeout)
        return not self._thread.is_alive()


__all__ = ["DAPClient", "DAPError", "encode_message", "read_message"]
