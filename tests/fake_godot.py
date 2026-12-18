"""Fake Godot executable used by test_adapters.py (invoked through GODOT_EXE)."""

import sys

args = sys.argv[1:]
print("godot fake argv:", " ".join(args))
sys.exit(1 if "--fake-fail" in args else 0)
