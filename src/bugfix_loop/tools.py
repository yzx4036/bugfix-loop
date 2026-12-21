"""Small deterministic helpers used by graph nodes.

The general-purpose pieces live in ``loop_graph_core.toolkit`` and are
re-exported here under their historical names (``process`` / ``repo`` /
``patch``).  Only the bugfix-loop specific extensions stay local:

- ``run_cmd`` adds the ``max_output`` knob: ``None`` asks for the full text,
  which the upstream command cannot return (it always caps at ``MAX_OUTPUT``);
- ``repo_sandbox`` / ``grep_repo`` honour the project's ``.bugfixignore``
  (repo-relative globs -- the upstream ``ignore=`` matches bare names only and
  its grep only takes directory names), and the sandbox keeps the
  ``bugfix-sandbox-`` temp prefix that verify output is normalised against;
- ``archive_artifact`` is this project's artifact archiver.
"""

from __future__ import annotations

import fnmatch
import os
import re
import shutil
import subprocess
import tempfile
from contextlib import contextmanager
from pathlib import Path

from loop_graph_core.toolkit import process as _process
from loop_graph_core.toolkit import repo as _repo
from loop_graph_core.toolkit.patch import (
    PatchEntry,
    check_rel_path,
    find_patch,
    parse_patch,
    patch_real_path,
    patch_target_paths,
    patch_unavailable_reason,
)

DEFAULT_TIMEOUT = _process.DEFAULT_TIMEOUT
MAX_READ_BYTES = _repo.MAX_READ_BYTES
MAX_GREP_BYTES = _repo.MAX_GREP_BYTES
SKIP_DIRS = _repo.SKIP_DIRS

#: Directories grep_repo never descends into: VCS/deps (SKIP_DIRS) plus this
#: project's own state, virtualenv and build output. Thread artifacts contain
#: old patches; searching them feeds hallucinations into the next round.
_GREP_SKIP_DIRS = frozenset(
    os.path.normcase(name)
    for name in {
        *SKIP_DIRS,
        ".git",
        ".bugfix-loop",
        ".venv",
        "venv",
        "node_modules",
        "__pycache__",
        "dist",
        "build",
        ".cache",
    }
)

#: Upstream helpers re-exported under the names this project has always used.
read_text = _repo.read_text
safe_repo_path = _repo.safe_repo_path
extract_keywords = _repo.extract_keywords

#: Project-level ignore file (one glob per line, ``#`` comments, ``dir/`` ok).
BUGFIXIGNORE_FILENAME = ".bugfixignore"

#: Always excluded from the verification sandbox, regardless of the project.
_DEFAULT_SANDBOX_IGNORES = (".git", ".bugfix-loop", "__pycache__", "*.pyc")

#: Binary suffixes the grepper skips.
_BINARY_SUFFIXES = frozenset(
    {".png", ".jpg", ".jpeg", ".gif", ".webp", ".fbx", ".wav", ".mp3", ".zip"}
)


def run_cmd(
    cmd: str,
    cwd: str | None = None,
    timeout: int = DEFAULT_TIMEOUT,
    input_text: str | None = None,
    max_output: int | None = 20_000,
) -> tuple[int, str]:
    """Run a shell command, returning (exit_code, combined_output).

    Thin wrapper over ``loop_graph_core.toolkit.process.run_cmd``;
    ``input_text`` is fed to the command on stdin (used to pipe a patch into
    ``patch`` / ``git apply``).  ``max_output`` is the local extension: it
    keeps the tail of the output, and ``None`` (or a cap above the upstream
    ``MAX_OUTPUT``) needs the uncapped local call below.
    """
    if max_output is not None and 0 < max_output <= _process.MAX_OUTPUT:
        code, output = _process.run_cmd(
            cmd, cwd=cwd, timeout=timeout, input_text=input_text
        )
        return code, output[-max_output:]
    code, output = _run_cmd_full(cmd, cwd=cwd, timeout=timeout, input_text=input_text)
    if max_output is not None:
        output = output[-max_output:] if max_output else output
    return code, output


def _run_cmd_full(
    cmd: str,
    cwd: str | None = None,
    timeout: int = DEFAULT_TIMEOUT,
    input_text: str | None = None,
) -> tuple[int, str]:
    """Uncapped ``run_cmd`` (the upstream helper always truncates at 20k)."""
    try:
        proc = subprocess.run(
            cmd,
            shell=True,
            cwd=cwd,
            capture_output=True,
            input=input_text,
            text=True,
            timeout=timeout,
            encoding="utf-8",
            errors="replace",
        )
        return proc.returncode, (proc.stdout or "") + (proc.stderr or "")
    except subprocess.TimeoutExpired:
        return 124, f"timeout after {timeout}s: {cmd}"
    except OSError as exc:
        return 127, f"failed to run {cmd!r}: {exc}"


@contextmanager
def repo_sandbox(repo: str | Path, extra_ignores=()):
    """Yield a throw-away copy of ``repo`` and always clean it up.

    ``.git`` is not copied (the copy is not a git worktree: verification uses
    ``patch``), nor is the bugfix-loop state or byte-code caches.  Names are
    excluded when they match the project's ``.bugfixignore`` (globs, one per
    line) or ``extra_ignores`` (task/config level).  Symlinks are preserved as
    links; callers must reject links that point outside the copy.
    """
    source = Path(repo).expanduser().resolve()
    if not source.is_dir():
        raise ValueError(f"repository is not a directory: {source}")
    patterns = [*_DEFAULT_SANDBOX_IGNORES, *load_bugfixignore(source), *extra_ignores]
    ignore = _ignore_matcher(patterns, source)
    sandbox = Path(tempfile.mkdtemp(prefix="bugfix-sandbox-"))
    try:
        shutil.copytree(
            source,
            sandbox,
            symlinks=True,
            dirs_exist_ok=True,
            ignore=ignore,
        )
        yield sandbox
    finally:
        shutil.rmtree(sandbox, ignore_errors=True)


def load_bugfixignore(root: str | Path) -> list[str]:
    """Patterns from ``<root>/.bugfixignore`` (blank lines and ``#`` skipped)."""
    path = Path(root) / BUGFIXIGNORE_FILENAME
    if not path.is_file():
        return []
    patterns: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            patterns.append(line)
    return patterns


def _matches_ignore(name: str, patterns) -> bool:
    """Glob match for one repo-relative path (or a bare file name).

    A pattern containing ``/`` is matched against the whole relative path
    (``logs/*.log``); any other pattern is matched against every path
    component (``build``, ``*.log``).  ``dir/`` is treated as ``dir``.
    """
    path = str(name).replace("\\", "/").strip("/")
    parts = [part for part in path.split("/") if part]
    for pattern in patterns:
        pattern = pattern.rstrip("/")
        if not pattern:
            continue
        if "/" in pattern:
            if fnmatch.fnmatch(path, pattern):
                return True
        elif any(fnmatch.fnmatch(part, pattern) for part in parts):
            return True
    return False


def _ignore_matcher(patterns, root):
    """``shutil.copytree`` ignore callback for repo-relative glob patterns."""
    root_path = Path(root).resolve()

    def _ignore(directory, names):
        try:
            rel_parent = Path(directory).resolve().relative_to(root_path)
        except ValueError:  # pragma: no cover - copytree always passes children
            rel_parent = Path()
        return {
            name
            for name in names
            if _matches_ignore((rel_parent / name).as_posix(), patterns)
        }

    return _ignore


def archive_artifact(
    artifacts_dir: str | Path,
    name: str,
    data,
    *,
    kind: str = "file",
    source: str = "",
) -> dict:
    """Write one artifact under ``<artifacts_dir>/artifacts/`` and describe it.

    ``data`` is ``bytes`` or ``str`` (UTF-8).  Colliding names get a numeric
    suffix, so repeated archives never overwrite each other.  The returned
    manifest entry is ``{"path", "kind", "size", "source"}``.
    """
    base = Path(artifacts_dir) / "artifacts"
    base.mkdir(parents=True, exist_ok=True)
    safe = re.sub(r"[^A-Za-z0-9._-]+", "-", Path(name).name) or "artifact"
    target = base / safe
    counter = 1
    while target.exists():
        counter += 1
        target = base / f"{Path(safe).stem}-{counter}{Path(safe).suffix}"
    if isinstance(data, str):
        data = data.encode("utf-8")
    target.write_bytes(data)
    return {"path": str(target), "kind": kind, "size": len(data), "source": source}


def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
    """Case-insensitive regex search across text files under ``root``.

    ``SKIP_DIRS``（加上本项目的 state / 虚拟环境 / 构建产物目录）与项目的
    ``.bugfixignore`` globs 都会被遵守。
    Kept local: the upstream grep only accepts directory names to skip, while
    ``.bugfixignore`` patterns are repo-relative globs that must apply during
    the walk to keep the exact order/limit contract.
    """
    try:
        rx = re.compile(pattern, re.IGNORECASE)
    except re.error:
        rx = re.compile(re.escape(pattern), re.IGNORECASE)
    hits: list[dict] = []
    base = Path(root)
    base_resolved = base.resolve()
    ignores = load_bugfixignore(base)
    for path in base.rglob("*"):
        if len(hits) >= limit:
            break
        if not path.is_file():
            continue
        # Only skip directories that are actually *below* root: SKIP_DIRS
        # must not match ancestors of the repo itself.
        # Only directory components: a file literally named "build" is fine.
        parts = path.relative_to(base).parts[:-1]
        if any(os.path.normcase(part) in _GREP_SKIP_DIRS for part in parts):
            continue
        if ignores and _matches_ignore(path.relative_to(base).as_posix(), ignores):
            continue
        # Refuse symlinks that point outside the repository.
        resolved = path.resolve()
        if base_resolved != resolved and base_resolved not in resolved.parents:
            continue
        if path.suffix.lower() in _BINARY_SUFFIXES:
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
