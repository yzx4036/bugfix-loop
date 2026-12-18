"""A tiny DAP adapter used by test_probe.py.

Speaks just enough Debug Adapter Protocol over stdio to exercise the client:
initialize / launch|attach / setBreakpoints / setExceptionBreakpoints /
configurationDone / continue|next|stepIn|stepOut / stackTrace / scopes /
variables / disconnect.
"""

from __future__ import annotations

import json
import os
import sys


def read_message(stream):
    headers = {}
    while True:
        line = stream.readline()
        if not line:
            return None
        if line in (b"\r\n", b"\n"):
            break
        name, _, value = line.decode("ascii").partition(":")
        headers[name.strip().lower()] = value.strip()
    size = int(headers["content-length"])
    body = stream.read(size)
    while len(body) < size:
        chunk = stream.read(size - len(body))
        if not chunk:
            return None
        body += chunk
    return json.loads(body.decode("utf-8"))


def send(payload):
    body = json.dumps(payload).encode("utf-8")
    sys.stdout.buffer.write(b"Content-Length: " + str(len(body)).encode() + b"\r\n\r\n" + body)
    sys.stdout.buffer.flush()


def main():
    if os.environ.get("FAKE_DAP_SILENT") == "1":
        # Read forever without answering: exercises handshake timeouts.
        while read_message(sys.stdin.buffer) is not None:
            pass
        return
    seq = 0
    line = 3
    while True:
        message = read_message(sys.stdin.buffer)
        if message is None:
            return
        command = message.get("command")
        request_seq = message.get("seq")

        def respond(body=None, success=True):
            nonlocal seq
            seq += 1
            payload = {
                "seq": seq,
                "type": "response",
                "request_seq": request_seq,
                "success": success,
                "command": command,
            }
            if body is not None:
                payload["body"] = body
            send(payload)

        def event(name, body=None):
            nonlocal seq
            seq += 1
            payload = {"seq": seq, "type": "event", "event": name}
            if body is not None:
                payload["body"] = body
            send(payload)

        if command == "initialize":
            respond({"supportsConfigurationDoneRequest": True})
        elif command in ("launch", "attach"):
            respond()
            event("initialized")
        elif command == "setBreakpoints":
            breakpoints = message.get("arguments", {}).get("breakpoints", [])
            respond({"breakpoints": [{"verified": True, "line": bp.get("line")} for bp in breakpoints]})
        elif command == "setExceptionBreakpoints":
            respond()
        elif command == "configurationDone":
            respond()
            event("stopped", {"reason": "breakpoint", "threadId": 1})
        elif command in ("continue", "next", "stepIn", "stepOut"):
            respond({"allThreadsContinued": True})
            line += 1
            event("stopped", {"reason": "step", "threadId": 1})
        elif command == "stackTrace":
            respond(
                {
                    "stackFrames": [
                        {"id": 1, "name": "boom", "source": {"path": "game.py"}, "line": line},
                        {"id": 2, "name": "caller", "source": {"path": "main.py"}, "line": 10},
                    ]
                }
            )
        elif command == "scopes":
            respond({"scopes": [{"name": "Locals", "variablesReference": 100}]})
        elif command == "variables":
            respond({"variables": [{"name": "x", "type": "int", "value": "42"}]})
        elif command == "disconnect":
            respond()
            return
        else:
            respond({}, success=False)


if __name__ == "__main__":
    main()
