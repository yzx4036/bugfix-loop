#!/usr/bin/env bash
# One-shot install wrapper for bugfix-loop: clone (or update) the repo,
# bootstrap the environment, then print the activation command.
#
# Usage:
#   ./install.sh                 # clone into ./bugfix-loop and bootstrap
#   ./install.sh my-dir          # custom target directory
#   ./install.sh my-dir --test   # extra flags are passed to scripts/bootstrap.py
#
# Environment:
#   BUGFIX_REPO_URL  override the repository URL
#   PYTHON           interpreter used to run bootstrap.py (default: python3, then python)
#
# Idempotent: running it again pulls the latest main and re-bootstraps.
set -euo pipefail

REPO_URL="${BUGFIX_REPO_URL:-git@github.com:yzx4036/bugfix-loop.git}"
DEST="${1:-bugfix-loop}"
if [ "$#" -gt 0 ]; then shift; fi

if ! command -v git >/dev/null 2>&1; then
    echo "error: git is required" >&2
    exit 1
fi

PYTHON="${PYTHON:-}"
if [ -z "$PYTHON" ]; then
    # Prefer `python`: python2 is retired, so there is nothing to disambiguate.
    # `python3` is kept only as a fallback for systems that ship no `python`.
    if command -v python >/dev/null 2>&1; then PYTHON=python
    elif command -v python3 >/dev/null 2>&1; then PYTHON=python3
    else echo "error: python is required" >&2; exit 1
    fi
fi

if [ -d "$DEST/.git" ]; then
    echo "== existing checkout: $DEST (pulling)"
    ( cd "$DEST" && git pull --ff-only ) || echo "warning: git pull failed; continuing with the local checkout"
elif [ -e "$DEST" ]; then
    echo "error: $DEST exists and is not a git checkout" >&2
    exit 1
else
    echo "== cloning $REPO_URL -> $DEST"
    git clone "$REPO_URL" "$DEST"
fi

cd "$DEST"
"$PYTHON" scripts/bootstrap.py "$@"

echo
echo "== activate the environment:"
if [ -f ".venv/bin/activate" ]; then
    echo "   source .venv/bin/activate"
else
    echo "   (no .venv was created; --no-venv was used or the venv path is custom)"
fi
