"""Fake hdc used by test_adapters.py (invoked through HDC_EXE).

Env:
- FAKE_HDC_DEVICE: serial printed by ``list targets`` (default: none)
- FAKE_HDC_DELAY: seconds a shell command takes (default 0)
- FAKE_HDC_RECORD: JSONL file receiving {"start","end"} per shell command
"""

import json
import os
import sys
import time

args = sys.argv[1:]

if "list" in args and "targets" in args:
    if os.environ.get("FAKE_HDC_LIST_FAIL"):
        print("hdc server unreachable")
        sys.exit(1)
    devices = [d for d in os.environ.get("FAKE_HDC_DEVICE", "").split(",") if d]
    print("\n".join(devices) if devices else "[Empty]")
    sys.exit(0)

record = os.environ.get("FAKE_HDC_RECORD")
start = time.monotonic()
time.sleep(float(os.environ.get("FAKE_HDC_DELAY", "0")))
end = time.monotonic()
if record:
    with open(record, "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"start": start, "end": end}) + "\n")

print("hdc fake argv:", " ".join(args))
sys.exit(1 if "--fake-fail" in args else 0)
