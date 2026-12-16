"""Small deterministic helpers used by graph nodes.

These are intentionally boring and dependency-free: subprocess execution,
repository grep, bounded file reads, and path containment.
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

DEFAULT_TIMEOUT = 300
MAX_READ_BYTES = 64_000
MAX_GREP_BYTES = 1_000_000
SKIP_DIRS = {".git", ".venv", "node_modules", "__pycache__", "Library", "Temp", "obj", "bin"}


def run_cmd(cmd: str, cwd: str | None = None, timeout: int = DEFAULT_TIMEOUT) -> tuple[int, str]:
    """Run a shell command, returning (exit_code, combined_output)."""
    try:
        proc = subprocess.run(
            cmd,
            shell=True,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding="utf-8",
            errors="replace",
        )
        output = (proc.stdout or "") + (proc.stderr or "")
        return proc.returncode, output[-20_000:]
    except subprocess.TimeoutExpired:
        return 124, f"timeout after {timeout}s: {cmd}"
    except OSError as exc:
        return 127, f"failed to run {cmd!r}: {exc}"


def safe_repo_path(root: str, rel: str) -> Path:
    """Resolve ``rel`` under ``root`` and refuse escapes."""
    base = Path(root).resolve()
    target = (base / rel).resolve()
    if base != target and base not in target.parents:
        raise ValueError(f"path escapes repository root: {rel}")
    return target


def read_text(path: str | Path, limit: int = MAX_READ_BYTES) -> str:
    p = Path(path)
    if not p.is_file():
        return ""
    with p.open("rb") as fh:
        data = fh.read(limit)  # truncate before decoding, never load the whole file
    return data.decode("utf-8", errors="replace")


def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
    """Case-insensitive regex search across text files under ``root``."""
    try:
        rx = re.compile(pattern, re.IGNORECASE)
    except re.error:
        rx = re.compile(re.escape(pattern), re.IGNORECASE)
    hits: list[dict] = []
    base = Path(root)
    base_resolved = base.resolve()
    for path in base.rglob("*"):
        if len(hits) >= limit:
            break
        if not path.is_file():
            continue
        # Only skip directories that are actually *below* root: SKIP_DIRS
        # must not match ancestors of the repo itself.
        if any(part in SKIP_DIRS for part in path.relative_to(base).parts):
            continue
        # Refuse symlinks that point outside the repository.
        resolved = path.resolve()
        if base_resolved != resolved and base_resolved not in resolved.parents:
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".fbx", ".wav", ".mp3", ".zip"}:
            continue
        try:
            if path.stat().st_size > MAX_GREP_BYTES:
                continue
            text = read_text(path, limit=MAX_GREP_BYTES)
        except OSError:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            if rx.search(line):
                hits.append(
                    {
                        "file": str(path.relative_to(base)),
                        "line": lineno,
                        "text": line.strip()[:200],
                    }
                )
                if len(hits) >= limit:
                    break
    return hits


def extract_keywords(text: str, limit: int = 6) -> list[str]:
    """Pull identifier-ish tokens out of a bug description for grep."""
    tokens = re.findall(r"[A-Za-z_][A-Za-z0-9_]{2,}", text or "")
    stop = {"the", "and", "for", "with", "that", "this", "from", "when", "error", "exception"}
    seen: list[str] = []
    for token in tokens:
        low = token.lower()
        if low in stop or low in seen:
            continue
        seen.append(low)
        if len(seen) >= limit:
            break
    return seen
