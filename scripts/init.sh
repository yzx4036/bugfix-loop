#!/usr/bin/env bash
# Initialise the bugfix-loop checkout that contains this script (no clone).
#
# Usage (from anywhere inside the checkout):
#   bash scripts/init.sh            # venv + install + self-check
#   bash scripts/init.sh --test     # also run the offline test baseline
#
# Unlike install.sh, this never clones or pulls: it assumes the project is
# already on disk (useful after a manual copy, a tarball, or an existing clone).
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
if [ ! -f "$ROOT/pyproject.toml" ] || [ ! -f "$ROOT/scripts/bootstrap.py" ]; then
    echo "error: $ROOT does not look like a bugfix-loop checkout" >&2
    exit 1
fi
cd "$ROOT"

PYTHON="${PYTHON:-}"
if [ -z "$PYTHON" ]; then
    # Prefer `python`: python2 is retired, so there is nothing to disambiguate.
    # `python3` is kept only as a fallback for systems that ship no `python`.
    if command -v python >/dev/null 2>&1; then PYTHON=python
    elif command -v python3 >/dev/null 2>&1; then PYTHON=python3
    else echo "error: python is required" >&2; exit 1
    fi
fi

"$PYTHON" scripts/bootstrap.py "$@"

echo
echo "== activate the environment:"
if [ -f ".venv/bin/activate" ]; then
    echo "   source .venv/bin/activate"
else
    echo "   (no .venv was created; --no-venv was used or the venv path is custom)"
fi
