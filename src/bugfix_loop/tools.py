"""Small deterministic helpers used by graph nodes.

These are intentionally boring and dependency-free: subprocess execution,
repository grep, bounded file reads, path containment, patch parsing and the
throw-away repository sandbox used to verify patches in isolation.
"""

from __future__ import annotations

import fnmatch
import re
import shutil
import subprocess
import sys
import tempfile
from contextlib import contextmanager
from dataclasses import dataclass
from pathlib import Path

DEFAULT_TIMEOUT = 300
MAX_READ_BYTES = 64_000
MAX_GREP_BYTES = 1_000_000
SKIP_DIRS = {".git", ".venv", "node_modules", "__pycache__", "Library", "Temp", "obj", "bin"}

#: Project-level ignore file (one glob per line, ``#`` comments, ``dir/`` ok).
BUGFIXIGNORE_FILENAME = ".bugfixignore"

#: Always excluded from the verification sandbox, regardless of the project.
_DEFAULT_SANDBOX_IGNORES = (".git", ".bugfix-loop", "__pycache__", "*.pyc")

#: A Windows drive prefix ("C:", "c:") is never a safe relative path.
_DRIVE_RE = re.compile(r"^[A-Za-z]:")

#: Unified-diff hunk header: ``@@ -old_start[,old_count] +new_start[,new_count] @@``.
_HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")

#: Sentinel for "this header field was not present" (``None`` means /dev/null).
_ABSENT = object()


def run_cmd(
    cmd: str,
    cwd: str | None = None,
    timeout: int = DEFAULT_TIMEOUT,
    input_text: str | None = None,
    max_output: int | None = 20_000,
) -> tuple[int, str]:
    """Run a shell command, returning (exit_code, combined_output).

    ``input_text`` is fed to the command on stdin (used to pipe a patch into
    ``patch`` / ``git apply``).  ``max_output`` keeps the tail of the output;
    pass ``None`` for the full text (callers that archive it).
    """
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
        output = (proc.stdout or "") + (proc.stderr or "")
        if max_output is not None:
            output = output[-max_output:]
        return proc.returncode, output
    except subprocess.TimeoutExpired:
        return 124, f"timeout after {timeout}s: {cmd}"
    except OSError as exc:
        return 127, f"failed to run {cmd!r}: {exc}"


def find_patch() -> str | None:
    """Path of the system ``patch`` executable, or ``None`` when unavailable."""
    return shutil.which("patch")


def patch_unavailable_reason() -> str | None:
    """``None`` when ``patch`` is on PATH, else a platform-aware failure hint.

    ``verify`` (and ``apply`` on non-git repositories) shells out to the
    system ``patch``.  Without it the run must fail closed with an explicit
    message instead of a generic shell error code (or, worse, a green result).
    """
    if find_patch():
        return None
    if sys.platform == "win32":
        hint = (
            "install it first: Git for Windows ships patch (add its usr/bin "
            "to PATH) or install GNU patch (GnuWin32/MSYS2) and add it to PATH"
        )
    elif sys.platform == "darwin":
        hint = (
            "install it first: 'xcode-select --install' "
            "(Apple ships patch with the Command Line Tools)"
        )
    else:
        hint = (
            "install it first with your package manager "
            "(e.g. 'apt install patch' or 'dnf install patch')"
        )
    return (
        f"the system 'patch' command was not found on PATH "
        f"(platform: {sys.platform}); {hint}"
    )


def safe_repo_path(root: str, rel: str) -> Path:
    """Resolve ``rel`` under ``root`` and refuse escapes."""
    base = Path(root).resolve()
    target = (base / rel).resolve()
    if base != target and base not in target.parents:
        raise ValueError(f"path escapes repository root: {rel}")
    return target


# --------------------------------------------------------------------------- #
# unified-diff parsing (shared by the verify node and the apply subcommand)
# --------------------------------------------------------------------------- #


@dataclass(frozen=True)
class PatchEntry:
    """One file entry of a unified diff, normalised across header styles.

    ``old_path`` / ``new_path`` are the raw header paths (``None`` for
    ``/dev/null``); ``kind`` is one of ``modify`` / ``create`` / ``delete`` /
    ``rename`` / ``copy`` / ``mode`` / ``binary``; ``mode`` is the Git mode of
    the result side (e.g. ``"100644"``) when the patch declares one.
    """

    old_path: str | None
    new_path: str | None
    kind: str
    mode: str | None = None


def _unquote_c(text: str) -> str:
    """Decode a Git C-style quoted path (``"a/b\\tc"``) into plain text."""
    escapes = {
        "a": "\a", "b": "\b", "f": "\f", "n": "\n", "r": "\r",
        "t": "\t", "v": "\v", '"': '"', "\\": "\\",
    }
    out: list[str] = []
    i = 1  # skip the opening quote
    while i < len(text):
        ch = text[i]
        if ch == '"':
            break
        if ch == "\\" and i + 1 < len(text):
            nxt = text[i + 1]
            octal = re.match(r"[0-7]{1,3}", text[i + 1:])
            if octal:
                out.append(chr(int(octal.group(0), 8)))
                i += 1 + len(octal.group(0))
                continue
            out.append(escapes.get(nxt, nxt))
            i += 2
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def _take_quoted(text: str) -> tuple[str, str]:
    """Pop one C-style quoted path: returns ``(decoded, rest)``."""
    if not text.startswith('"'):
        raise ValueError(f"expected a quoted path: {text!r}")
    i = 1
    while i < len(text):
        if text[i] == "\\":
            i += 2
            continue
        if text[i] == '"':
            return _unquote_c(text[: i + 1]), text[i + 1:]
        i += 1
    raise ValueError(f"unterminated quoted path: {text!r}")


def _header_path(rest: str) -> str | None:
    """Extract the path from a ``---`` / ``+++`` header tail.

    A tab starts the optional timestamp; ordinary spaces belong to the file
    name (``git diff`` writes ``--- a/foo bar.txt\\t`` for ``foo bar.txt``).
    A C-style quoted name is decoded instead.
    """
    rest = rest.rstrip("\r")
    if not rest:
        return None
    if rest.startswith('"'):
        return _unquote_c(rest)
    return rest.split("\t", 1)[0] or None


def _meta_path(rest: str) -> str | None:
    """Path from a rename/copy metadata line (already repository-relative)."""
    rest = rest.rstrip("\r")
    if not rest:
        return None
    if rest.startswith('"'):
        return _unquote_c(rest)
    return rest


def _split_git_diff_paths(text: str) -> tuple[str, str]:
    """Split the two paths of a ``diff --git`` line.

    Quoted paths are exact; unquoted paths are separated by matching the
    ``a/<p> b/<p>`` mirror form.  Anything that cannot be split unambiguously
    raises ``ValueError`` (fail closed instead of guessing a wrong target).
    """
    text = text.strip()
    if not text:
        raise ValueError("empty diff --git header")
    if text.startswith('"'):
        first, rest = _take_quoted(text)
        rest = rest.lstrip()
        second, tail = _take_quoted(rest)
        if tail.strip():
            raise ValueError(f"trailing garbage in diff --git header: {text!r}")
        return first, second
    candidates: list[tuple[str, str]] = []
    start = 0
    while True:
        index = text.find(" b/", start)
        if index < 0:
            break
        left, right = text[:index], text[index + 1:]
        if left.startswith("a/") and right.startswith("b/") and left[2:] == right[2:]:
            candidates.append((left, right))
        start = index + 1
    if len(candidates) == 1:
        return candidates[0]
    raise ValueError(f"ambiguous diff --git paths: {text!r}")


def _split_binary_paths(body: str) -> tuple[str, str]:
    """Split ``a/x and b/x`` from a ``Binary files ... differ`` line."""
    body = body.rstrip()
    if body.endswith(" differ"):
        body = body[: -len(" differ")]
    if body.startswith('"'):
        first, rest = _take_quoted(body)
        rest = rest.lstrip()
        if rest.startswith("and "):
            rest = rest[len("and "):].lstrip()
        second, _ = _take_quoted(rest)
        return first, second
    occurrences = []
    start = 0
    while True:
        index = body.find(" and ", start)
        if index < 0:
            break
        occurrences.append(index)
        start = index + 1
    if not occurrences:
        raise ValueError(f"cannot parse Binary files header: {body!r}")
    candidates = []
    for index in occurrences:
        left, right = body[:index], body[index + len(" and "):]
        if left.startswith("a/") and right.startswith("b/") and left[2:] == right[2:]:
            candidates.append((left, right))
    if len(candidates) == 1:
        return candidates[0]
    if len(occurrences) == 1:
        index = occurrences[0]
        return body[:index], body[index + len(" and "):]
    raise ValueError(f"ambiguous Binary files header: {body!r}")


def parse_patch(patch: str) -> list[PatchEntry]:
    """Parse a unified diff into :class:`PatchEntry` items.

    Understands the plain ``---`` / ``+++`` form plus the Git extended headers
    (``new file mode``, ``deleted file mode``, ``rename`` / ``copy``,
    ``old mode`` / ``new mode``, binary patches).  Hunk bodies are consumed by
    their declared line counts so content lines that look like headers (e.g. a
    removed ``-- foo`` line) are never mistaken for a new file section.
    """
    if not isinstance(patch, str) or not patch.strip():
        return []
    entries: list[PatchEntry] = []
    cur: dict | None = None
    old_remaining = new_remaining = 0

    def flush() -> None:
        nonlocal cur
        if cur is None:
            return
        kind = cur.get("kind")
        raw_old = cur.get("raw_old", _ABSENT)
        raw_new = cur.get("raw_new", _ABSENT)
        meta_old = cur.get("meta_old", _ABSENT)
        meta_new = cur.get("meta_new", _ABSENT)
        git_raw = cur.get("git_raw")
        if (
            raw_old is _ABSENT
            and raw_new is _ABSENT
            and meta_old is _ABSENT
            and meta_new is _ABSENT
            and not kind
            and git_raw is None
        ):
            cur = None
            return
        if kind in ("rename", "copy"):
            # Rename/copy metadata is already repository-relative.  When a hunk
            # follows, its ---/+++ headers describe the same file: they must
            # neither split the entry nor override the metadata paths.
            old = None if meta_old is _ABSENT else meta_old
            new = None if meta_new is _ABSENT else meta_new
        else:
            git_old = git_new = _ABSENT
            if git_raw is not None and (raw_old is _ABSENT or raw_new is _ABSENT):
                git_old, git_new = _split_git_diff_paths(git_raw)
            old = (
                raw_old
                if raw_old is not _ABSENT
                else (meta_old if meta_old is not _ABSENT else git_old)
            )
            new = (
                raw_new
                if raw_new is not _ABSENT
                else (meta_new if meta_new is not _ABSENT else git_new)
            )
            old = None if old is _ABSENT else old
            new = None if new is _ABSENT else new
            if kind is None:
                if old is None:
                    kind = "create"
                elif new is None:
                    kind = "delete"
                else:
                    kind = "modify"
        entries.append(PatchEntry(old, new, kind, cur.get("mode")))
        cur = None

    for line in patch.splitlines():
        if cur is not None and cur.get("binary_body"):
            if line.startswith("diff --git "):
                cur["binary_body"] = False
            else:
                continue
        if old_remaining > 0 or new_remaining > 0:
            if line.startswith("\\"):  # "\ No newline at end of file"
                continue
            if line.startswith("+"):
                new_remaining -= 1
                continue
            if line.startswith("-"):
                old_remaining -= 1
                continue
            if line.startswith(" ") or line == "":
                old_remaining -= 1
                new_remaining -= 1
                continue
            # Malformed count: fall through and treat it as a header again.

        hunk = _HUNK_RE.match(line)
        if hunk:
            old_remaining = int(hunk.group(2)) if hunk.group(2) is not None else 1
            new_remaining = int(hunk.group(4)) if hunk.group(4) is not None else 1
            continue
        if line.startswith("diff --git "):
            flush()
            cur = {}
            cur["git_raw"] = line[len("diff --git "):]
            continue
        if line.startswith("--- "):
            if cur is not None and ("raw_old" in cur or "raw_new" in cur):
                flush()
            if cur is None:
                cur = {}
            raw = _header_path(line[4:])
            cur["raw_old"] = None if raw == "/dev/null" else raw
            continue
        if line.startswith("+++ "):
            if cur is None:
                cur = {}
            raw = _header_path(line[4:])
            cur["raw_new"] = None if raw == "/dev/null" else raw
            continue
        extended = next(
            (
                (prefix.strip(), line[len(prefix):].strip())
                for prefix in ("new file mode ", "deleted file mode ", "old mode ", "new mode ")
                if line.startswith(prefix)
            ),
            None,
        )
        if extended is not None:
            # Concatenated diffs may omit "diff --git": an extended header
            # after a finished ---/+++ section starts a new entry.
            if cur is not None and ("raw_old" in cur or "raw_new" in cur):
                flush()
            if cur is None:
                cur = {}
            key, value = extended
            if key == "new file mode":
                cur["mode"] = value
                cur["kind"] = cur.get("kind") or "create"
            elif key == "deleted file mode":
                cur["mode"] = value
                cur["kind"] = "delete"
            elif key == "old mode":
                cur["kind"] = cur.get("kind") or "mode"
            else:  # "new mode"
                cur["mode"] = value
                cur["kind"] = cur.get("kind") or "mode"
            continue
        if line.startswith("rename from "):
            if cur is None:
                cur = {}
            cur["meta_old"], cur["kind"] = _meta_path(line[len("rename from "):]), "rename"
            continue
        if line.startswith("rename to "):
            if cur is None:
                cur = {}
            cur["meta_new"], cur["kind"] = _meta_path(line[len("rename to "):]), "rename"
            continue
        if line.startswith("copy from "):
            if cur is None:
                cur = {}
            cur["meta_old"], cur["kind"] = _meta_path(line[len("copy from "):]), "copy"
            continue
        if line.startswith("copy to "):
            if cur is None:
                cur = {}
            cur["meta_new"], cur["kind"] = _meta_path(line[len("copy to "):]), "copy"
            continue
        if line.startswith("GIT binary patch"):
            if cur is None:
                cur = {}
            cur["kind"] = "binary"
            cur["binary_body"] = True
            continue
        if line.startswith("Binary files "):
            if cur is None:
                cur = {}
            first, second = _split_binary_paths(line[len("Binary files "):])
            cur["raw_old"], cur["raw_new"], cur["kind"] = first, second, "binary"
            flush()
            continue
    flush()
    return entries


def patch_real_path(header: str) -> str:
    """Return the real target of a patch header path under ``patch -p1``.

    Same semantics as ``patch -p1``: absolute paths, Windows drive prefixes
    and any ``..`` component are refused *before* stripping, then the first
    path component is removed (``a/`` / ``b/`` for Git diffs, any other prefix
    alike).  An empty result is refused too.
    """
    if not isinstance(header, str) or not header.strip():
        raise ValueError(f"unsafe patch path: {header!r} (empty)")
    path = header.strip()
    if path.startswith('"'):
        path = _unquote_c(path)
    if path.startswith("/") or _DRIVE_RE.match(path):
        raise ValueError(f"unsafe patch path: {header!r} (absolute or drive path)")
    parts = path.split("/")
    if any(part == ".." for part in parts):
        raise ValueError(f"unsafe patch path: {header!r} (contains '..')")
    # patch -p1 removes the first component first; only the remainder has its
    # empty / "." components collapsed ("./x" -> "x", "a/./x" -> "x").
    remainder = [part for part in parts[1:] if part not in ("", ".")]
    if not remainder:
        raise ValueError(f"unsafe patch path: {header!r} (nothing left after -p1 strip)")
    real = "/".join(remainder)
    # Re-check what -p1 leaves behind: "a/C:/x" strips to a drive path.
    if _DRIVE_RE.match(real):
        raise ValueError(f"unsafe patch path: {header!r} (drive path after -p1 strip)")
    return real


def patch_target_paths(patch: str) -> list[str]:
    """Real target paths of ``patch`` (old/new ends, ``/dev/null`` dropped).

    Rename/copy metadata paths are already repository-relative and are
    validated as-is; unified-diff header paths go through the ``-p1`` strip.
    """
    targets: list[str] = []
    for entry in parse_patch(patch):
        normalize = check_rel_path if entry.kind in ("rename", "copy") else patch_real_path
        for raw in (entry.old_path, entry.new_path):
            if raw is None:
                continue
            rel = normalize(raw)
            if rel not in targets:
                targets.append(rel)
    return targets


def check_rel_path(rel: str) -> str:
    """Validate an already root-relative path (no ``-p1`` stripping here).

    Refuses empty paths, absolute paths, Windows drive prefixes and any
    ``..`` component; returns the normalised ``a/b`` form.
    """
    if not isinstance(rel, str) or not rel.strip():
        raise ValueError(f"unsafe relative path: {rel!r} (empty)")
    path = rel.strip()
    if path.startswith("/") or _DRIVE_RE.match(path):
        raise ValueError(f"unsafe relative path: {rel!r} (absolute or drive path)")
    parts = [part for part in path.split("/") if part not in ("", ".")]
    if any(part == ".." for part in parts):
        raise ValueError(f"unsafe relative path: {rel!r} (contains '..')")
    if not parts:
        raise ValueError(f"unsafe relative path: {rel!r} (empty)")
    return "/".join(parts)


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


def read_text(path: str | Path, limit: int = MAX_READ_BYTES) -> str:
    p = Path(path)
    if not p.is_file():
        return ""
    with p.open("rb") as fh:
        data = fh.read(limit)  # truncate before decoding, never load the whole file
    return data.decode("utf-8", errors="replace")


def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
    """Case-insensitive regex search across text files under ``root``.

    ``SKIP_DIRS`` and the project's ``.bugfixignore`` globs are both honoured.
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
        parts = path.relative_to(base).parts
        if any(part in SKIP_DIRS for part in parts):
            continue
        if ignores and _matches_ignore(path.relative_to(base).as_posix(), ignores):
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
