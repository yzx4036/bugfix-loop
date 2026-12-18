"""A tiny fake uloop CLI used by test_uloop.py.

Behaviour is controlled by environment variables:
- FAKE_ULOOP_STATE: "ready" (default) or "notready"
- FAKE_ULOOP_RECORD: file receiving one JSON array of argv per invocation
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

args = sys.argv[1:]
record = os.environ.get("FAKE_ULOOP_RECORD")
if record:
    with open(record, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(args) + "\n")

command = next((arg for arg in args if not arg.startswith("--")), "")

if command == "status":
    mode = os.environ.get("FAKE_ULOOP_STATE", "ready")
    ready = mode == "ready"
    if mode == "stringfalse":
        ready = "false"
    print(json.dumps({"State": "READY" if ready is True else "OFFLINE", "Ready": ready, "IsPlaying": False}))
elif command == "enable-pause-point":
    print(json.dumps({"Success": True}))
elif command == "await-pause-point":
    print(json.dumps({"Success": True, "Hits": [{"Line": 3}]}))
elif command == "control-play-mode":
    print(json.dumps({"Success": True}))
elif command == "enable-watch":
    print(json.dumps({"Success": True}))
elif command == "get-watch-values":
    print(json.dumps({"Values": [{"Id": "bugfix-watch-0", "Type": "int", "Value": "42"}]}))
elif command == "get-logs":
    print(json.dumps({"Success": True, "Logs": [{"Type": "Warning", "Message": "missing prefab"}]}))
elif command == "execute-dynamic-code":
    result = (
        "  at Game.Boom () in E:\\\\proj\\\\game.cs:3\n"
        "  at Game.Caller () in E:\\\\proj\\\\main.cs:10\n"
    )
    print(json.dumps({"Success": True, "Result": result}))
else:
    print(json.dumps({"Success": False, "Error": {"Message": "unknown command " + command}}))
    sys.exit(1)
