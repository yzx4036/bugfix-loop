"""Fake adb used by test_adapters.py (invoked through ADB_EXE)."""

import os
import sys

args = sys.argv[1:]

if args[:1] == ["devices"]:
    print("List of devices attached")
    device = os.environ.get("FAKE_ADB_DEVICE", "")
    if device:
        print(f"{device}\t{os.environ.get('FAKE_ADB_STATE', 'device')}")
    sys.exit(0)

print("adb fake argv:", " ".join(args))
sys.exit(1 if "--fake-fail" in args else 0)
