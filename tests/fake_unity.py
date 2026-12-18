"""Fake Unity editor used by test_adapters.py (invoked through UNITY_EXE)."""

import sys
from pathlib import Path

args = sys.argv[1:]


def value_of(flag):
    if flag in args:
        index = args.index(flag)
        if index + 1 < len(args):
            return args[index + 1].strip('"')
    return None


results = value_of("-testResults")
failed = 1 if ("--fake-fail" in args or "--fake-zero-exit" in args) else 0
if results and "--fake-no-results" not in args:
    Path(results).parent.mkdir(parents=True, exist_ok=True)
    Path(results).write_text(
        f'<test-run total="2" passed="{2 - failed}" failed="{failed}"><test-suite/></test-run>',
        encoding="utf-8",
    )

print("Unity fake argv:", " ".join(args))
if "--fake-zero-exit" in args:
    sys.exit(0)
sys.exit(1 if "--fake-fail" in args else 0)
