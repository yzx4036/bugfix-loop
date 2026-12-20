#!/usr/bin/env python3
"""Fix an existing bugfix-loop ``.env`` that still selects the mock LLM.

``/bugfix`` seeds ``.env`` from ``.env.example``, whose default is
``BUGFIX_LLM_PROVIDER=mock``: the pipeline then runs but produces placeholder
answers.  This script rewrites such a file in place (with a backup):

    python scripts/fix_env.py                 # switch to the opencode provider
    python scripts/fix_env.py --mode explicit # write explicit values from OpenCode config
    python scripts/fix_env.py --env .env --dry-run

``opencode`` mode only needs ``BUGFIX_LLM_PROVIDER=opencode`` (the model comes
from OpenCode's own config at runtime).  ``explicit`` mode reuses
``opencode_env.py`` to materialise base URL / key / model.  Secrets are never
printed: the summary masks the API key.
"""

from __future__ import annotations

import argparse
import shutil
import sys
import time
from pathlib import Path

from opencode_env import export_values

MASKED = {"BUGFIX_LLM_API_KEY"}


def parse_env_lines(lines: list[str]) -> dict[str, str]:
    """KEY=VALUE pairs of a dotenv file (last wins; comments ignored)."""
    values: dict[str, str] = {}
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, _, value = stripped.partition("=")
        values[key.strip()] = value.strip()
    return values


def merge_env_lines(lines: list[str], desired: dict[str, str]) -> tuple[list[str], list[str]]:
    """Replace existing keys in place and append missing ones.

    Returns ``(new_lines, changed_keys)``.  Comments and unrelated lines are
    preserved exactly.
    """
    changed: list[str] = []
    seen: set[str] = set()
    out: list[str] = []
    for line in lines:
        stripped = line.strip()
        if stripped and not stripped.startswith("#") and "=" in stripped:
            key = stripped.partition("=")[0].strip()
            if key in desired:
                new_line = f"{key}={desired[key]}"
                if line != new_line:
                    changed.append(key)
                out.append(new_line)
                seen.add(key)
                continue
        out.append(line)
    for key, value in desired.items():
        if key not in seen:
            out.append(f"{key}={value}")
            changed.append(key)
    return out, changed


def describe(changes: dict[str, str]) -> list[str]:
    """Human-readable change list with the API key masked."""
    lines = []
    for key, value in changes.items():
        shown = f"<{len(value)} chars>" if key in MASKED else value
        lines.append(f"  {key}={shown}")
    return lines


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Fix a bugfix-loop .env that still selects the mock LLM."
    )
    parser.add_argument("--env", default=".env", help="dotenv file (default: .env)")
    parser.add_argument(
        "--mode",
        choices=("opencode", "explicit"),
        default="opencode",
        help="'opencode' reuses OpenCode's live config; 'explicit' writes it out",
    )
    parser.add_argument("--dry-run", action="store_true", help="show changes, write nothing")
    args = parser.parse_args(argv)

    path = Path(args.env)
    if not path.is_file():
        print(
            f"error: {path} not found; run '/bugfix' once in the project (it creates one)",
            file=sys.stderr,
        )
        return 1
    original = path.read_text(encoding="utf-8")
    lines = original.splitlines()
    current = parse_env_lines(lines).get("BUGFIX_LLM_PROVIDER")

    if current not in (None, "", "mock"):
        print(f"{path}: BUGFIX_LLM_PROVIDER={current!r}; nothing to fix")
        return 0

    if args.mode == "opencode":
        desired = {"BUGFIX_LLM_PROVIDER": "opencode"}
    else:
        try:
            desired = export_values()
        except SystemExit as exc:  # opencode_env reports its own errors
            print(f"error: {exc}", file=sys.stderr)
            return 1

    new_lines, changed = merge_env_lines(lines, desired)
    if not changed:
        print(f"{path}: already up to date")
        return 0
    summary = describe({key: desired[key] for key in changed})
    if args.dry_run:
        print(f"{path}: would change (dry run):")
        print("\n".join(summary))
        return 0

    stamp = time.strftime("%Y%m%dT%H%M%S")
    backup = path.with_name(f"{path.name}.bak-{stamp}")
    shutil.copy2(path, backup)
    trailing = "\n" if original.endswith("\n") else ""
    path.write_text("\n".join(new_lines) + trailing, encoding="utf-8")
    print(f"{path}: fixed (backup: {backup.name})")
    print("\n".join(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
