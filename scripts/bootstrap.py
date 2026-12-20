#!/usr/bin/env python3
"""One-command bootstrap for bugfix-loop (Windows / Linux / macOS, stdlib only).

Steps, in order:
  1. check the Python version (>= 3.10)
  2. create or reuse a virtual environment
  3. install the package in editable mode (with the langgraph extra)
  4. create .env from .env.example when missing
  5. self-check the CLI (engine + --version)
  6. optionally run the offline test baseline

Usage:
    python scripts/bootstrap.py                 # venv + install + self-check
    python scripts/bootstrap.py --test          # also run the unittest baseline
    python scripts/bootstrap.py --no-venv       # install into the current interpreter
    python scripts/bootstrap.py --venv /tmp/v   # custom venv location

The script is idempotent: re-running it reuses the venv and re-installs.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

MIN_PYTHON = (3, 10)
ROOT = Path(__file__).resolve().parent.parent
#: Framework dependency source (public repo until loop-graph-core is on an index).
#: 必须与 pyproject 的 loop-graph-core 范围保持同步 (>=0.2.1,<0.3)：改范围时同步改 tag。
FRAMEWORK_URL = "git+https://github.com/yzx4036/loop-graph-core@v0.2.1"


def run(cmd: list[str], *, cwd: Path | None = None, env: dict | None = None) -> None:
    """Echo and execute ``cmd``; abort the bootstrap when it fails."""
    print("$ " + " ".join(str(part) for part in cmd), flush=True)
    subprocess.run([str(part) for part in cmd], cwd=str(cwd or ROOT), env=env, check=True)


def venv_python(venv: Path) -> Path:
    return venv / ("Scripts" if os.name == "nt" else "bin") / ("python.exe" if os.name == "nt" else "python")


def find_cli(bin_dir: Path) -> Path | None:
    """Locate the installed console script in ``bin_dir`` (Windows adds .exe)."""
    for name in ("bugfix-loop", "bugfix-loop.exe"):
        candidate = bin_dir / name
        if candidate.exists():
            return candidate
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Bootstrap the bugfix-loop development environment.")
    parser.add_argument("--venv", default=str(ROOT / ".venv"), help="virtualenv location (default: <repo>/.venv)")
    parser.add_argument("--no-venv", action="store_true", help="install into the running interpreter instead")
    parser.add_argument("--test", action="store_true", help="run the offline unittest baseline afterwards")
    parser.add_argument("--quiet", action="store_true", help="hide pip output")
    args = parser.parse_args(argv)

    if sys.version_info < MIN_PYTHON:
        found = ".".join(str(part) for part in sys.version_info[:3])
        print(f"error: Python {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+ is required, found {found}", file=sys.stderr)
        return 1

    print(f"bugfix-loop bootstrap  (repo: {ROOT})")

    if args.no_venv:
        python = Path(sys.executable)
        bin_dir = python.parent
        print(f"using the current interpreter: {python}")
    else:
        venv = Path(args.venv).expanduser().resolve()
        python = venv_python(venv)
        if not python.exists():
            run([sys.executable, "-m", "venv", venv])
        else:
            print(f"reusing virtualenv: {venv}")
        bin_dir = python.parent

    pip_flags = ["--quiet"] if args.quiet else []
    run([python, "-m", "pip", "install", "--upgrade", "pip", *pip_flags])
    # Framework dependency (loop-graph-core): installed from the public repository
    # until it is published on a package index.
    run([python, "-m", "pip", "install", f"loop-graph-core[langgraph] @ {FRAMEWORK_URL}", *pip_flags])
    # Install the LangGraph extra by default: the project is LangGraph-first and
    # minigraph is only the offline fallback when langgraph is not importable.
    run([python, "-m", "pip", "install", "-e", f"{ROOT}[langgraph]", *pip_flags])

    env_file = ROOT / ".env"
    example = ROOT / ".env.example"
    if env_file.exists():
        print(f"keeping existing {env_file.name}")
    elif example.exists():
        shutil.copyfile(example, env_file)
        print(f"created {env_file.name} from {example.name} (defaults to the offline mock LLM)")

    # Self-check through the module entry point: it works even when the
    # console script is not on PATH (e.g. --no-venv with a user install).
    run([python, "-m", "bugfix_loop", "--version"])
    run([python, "-m", "bugfix_loop", "engine"])
    cli = find_cli(bin_dir)
    if cli is not None:
        run([cli, "--version"])

    if args.test:
        env = {**os.environ, "PYTHONPATH": str(ROOT / "src")}
        run([python, "-m", "unittest", "discover", "-s", "tests", "-q"], env=env)

    print()
    print("done. next steps:")
    if not args.no_venv:
        activate = ".venv\\Scripts\\activate" if os.name == "nt" else "source .venv/bin/activate"
        print(f"  activate:  {activate}")
    print("  demo run:  bugfix-loop run --task examples/task.example.json")
    print("  tests:     PYTHONPATH=src python -m unittest discover -s tests -q")
    print("  opencode:  pull ~/riven-core-opencode and restart the service to load the bugfix-loop skill")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
