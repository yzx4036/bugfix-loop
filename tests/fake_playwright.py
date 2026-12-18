"""Fake Playwright CLI used by test_adapters.py (invoked through PLAYWRIGHT_CMD)."""

import sys
from pathlib import Path

args = sys.argv[1:]
if "--fake-no-report" not in args:
    Path("test-results").mkdir(exist_ok=True)
    Path("playwright-report").mkdir(exist_ok=True)
    Path("playwright-report/index.html").write_text("<html/>", encoding="utf-8")
print("playwright fake argv:", " ".join(args))
sys.exit(1 if "--fake-fail" in args else 0)
