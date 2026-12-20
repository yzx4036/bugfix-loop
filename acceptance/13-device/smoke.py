"""Real-device smoke for the hdc adapter (#13).

    $env:HDC_EXE = "D:\\HarmonyOS\\sdk\\default\\openharmony\\toolchains\\hdc.exe"
    $env:HDC_SERIAL = "<device serial>"
    python acceptance/13-device/smoke.py

Exit code 0 only when the device answered with the expected marker.
"""

import os
import sys

from bugfix_loop.adapters import hdc_adapter

serial = os.environ.get("HDC_SERIAL", "").strip()
if not serial:
    raise SystemExit("HDC_SERIAL is required (see hdc list targets)")

code, output = hdc_adapter(
    f"hdc -t {serial} shell echo bugfix-device-ok", cwd=os.getcwd()
)
print(f"exit={code}")
print(output.strip())
raise SystemExit(0 if code == 0 and "bugfix-device-ok" in output else 1)
