"""Read-only batch regression mode (#32).

``batch --matrix`` executes a list of CLI commands / probes and writes a
PASS/FAIL/SKIP matrix plus per-entry evidence.  It never generates patches and
never modifies the target repository.  A FAIL entry can be exported as a
``task.json`` for ``bugfix-loop run``.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from .adapters import get_test_adapter
from .tools import DEFAULT_TIMEOUT, archive_artifact, repo_sandbox

_SAFE_ID = re.compile(r"^[A-Za-z0-9._-]+$")

#: Adapters that must drive the live project (e.g. an open Unity editor).
#: All other adapters run inside a throw-away copy so batch is truly read-only.
LIVE_ADAPTERS = frozenset({"uloop-probe"})


@dataclass(frozen=True)
class BatchEntry:
    id: str
    cmd: str
    adapter: str = "shell"
    cwd: str = ""
    timeout: int | None = None
    bug: str = ""
    logs: str = ""
    skip_if: bool = False

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "cmd": self.cmd,
            "adapter": self.adapter,
            "cwd": self.cwd,
            "timeout": self.timeout,
            "bug": self.bug,
            "logs": self.logs,
            "skip_if": self.skip_if,
        }


@dataclass(frozen=True)
class BatchMatrix:
    batch_id: str
    repo: str
    entries: tuple[BatchEntry, ...]

    @classmethod
    def from_dict(cls, data: object) -> "BatchMatrix":
        if not isinstance(data, dict):
            raise ValueError("batch matrix must be a JSON object")
        batch_id = data.get("batch_id")
        repo = data.get("repo") or "."
        raw_entries = data.get("entries")
        if (
            not isinstance(batch_id, str)
            or ".." in batch_id
            or not _SAFE_ID.fullmatch(batch_id)
        ):
            raise ValueError(f"invalid batch_id: {batch_id!r}")
        if not isinstance(repo, str) or not repo.strip():
            raise ValueError("repo must be a non-empty string")
        if not isinstance(raw_entries, list) or not raw_entries:
            raise ValueError("entries must be a non-empty list")
        entries: list[BatchEntry] = []
        seen: set[str] = set()
        for item in raw_entries:
            if not isinstance(item, dict):
                raise ValueError("each entry must be an object")
            entry_id = item.get("id")
            cmd = item.get("cmd")
            if not isinstance(entry_id, str) or not _SAFE_ID.fullmatch(entry_id):
                raise ValueError(f"invalid entry id: {entry_id!r}")
            if entry_id in seen:
                raise ValueError(f"duplicate entry id: {entry_id!r}")
            seen.add(entry_id)
            if not isinstance(cmd, str) or not cmd.strip():
                raise ValueError(f"entry {entry_id!r}: cmd must be a non-empty string")
            adapter = item.get("adapter", "shell")
            if not isinstance(adapter, str) or not adapter.strip():
                raise ValueError(f"entry {entry_id!r}: adapter must be a string")
            timeout = item.get("timeout")
            if timeout is not None and (
                isinstance(timeout, bool) or not isinstance(timeout, int) or timeout < 1
            ):
                raise ValueError(f"entry {entry_id!r}: timeout must be an int >= 1")
            cwd = item.get("cwd", "")
            for field_name in ("cwd", "bug", "logs"):
                if item.get(field_name) is not None and not isinstance(item[field_name], str):
                    raise ValueError(f"entry {entry_id!r}: {field_name} must be a string")
            skip_if = item.get("skip_if", False)
            if not isinstance(skip_if, bool):
                raise ValueError(f"entry {entry_id!r}: skip_if must be a bool")
            entries.append(
                BatchEntry(
                    id=entry_id,
                    cmd=cmd,
                    adapter=adapter.strip(),
                    cwd=cwd or "",
                    timeout=timeout,
                    bug=item.get("bug") or "",
                    logs=item.get("logs") or "",
                    skip_if=skip_if,
                )
            )
        return cls(batch_id=batch_id.strip(), repo=repo.strip(), entries=tuple(entries))

    @classmethod
    def from_file(cls, path: str | Path) -> "BatchMatrix":
        return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))


def _markdown_summary(result: dict) -> str:
    lines = [
        f"# Batch report: {result['batch_id']}",
        "",
        f"- repo: {result['repo']}",
        f"- PASS: {result['counts']['PASS']}  FAIL: {result['counts']['FAIL']}  "
        f"SKIP: {result['counts']['SKIP']}",
        "",
        "| id | status | adapter | evidence |",
        "|----|--------|---------|----------|",
    ]
    for item in result["results"]:
        lines.append(
            f"| {item['id']} | {item['status']} | {item['adapter']} | "
            f"{item.get('artifact') or '-'} |"
        )
    return "\n".join(lines) + "\n"


def run_batch(
    matrix: BatchMatrix,
    *,
    out_dir: str | Path,
    adapter_factory: Callable[[str], Callable] = get_test_adapter,
) -> dict:
    """Run every entry read-only and write JSON + Markdown evidence.

    Non-live adapters execute inside a throw-away copy of ``repo``; a matrix
    command can therefore never modify the target repository. Live adapters
    such as ``uloop-probe`` drive the real open editor without writing source.
    """
    from contextlib import ExitStack

    from .tools import safe_repo_path

    repo_root = Path(matrix.repo).expanduser().resolve()
    out = Path(out_dir).resolve()
    if out == repo_root or repo_root in out.parents:
        raise ValueError(
            f"batch output {out} must not be inside the target repository {repo_root}"
        )
    out.mkdir(parents=True, exist_ok=True)
    counts = {"PASS": 0, "FAIL": 0, "SKIP": 0}
    results: list[dict] = []
    with ExitStack() as stack:
        sandbox = stack.enter_context(repo_sandbox(repo_root))
        for entry in matrix.entries:
            live = entry.adapter in LIVE_ADAPTERS
            if live:
                workdir = str(Path(entry.cwd).resolve() if entry.cwd else repo_root)
            else:
                rel = entry.cwd or "."
                workdir = str(safe_repo_path(str(sandbox), rel))
            row = {
                "id": entry.id,
                "cmd": entry.cmd,
                "adapter": entry.adapter,
                "cwd": workdir,
                "sandbox": not live,
                "status": "SKIP",
                "exit": None,
                "output": "",
                "artifact": None,
                "bug": entry.bug,
                "logs": entry.logs,
            }
            if entry.skip_if:
                row["output"] = "skipped by explicit skip_if"
            elif not live and any(
                candidate.lower() in entry.cmd.lower()
                for candidate in (
                    str(repo_root),
                    str(repo_root).replace("\\", "/"),
                    str(repo_root).replace("/", "\\"),
                )
            ):
                # A sandbox cwd is not enough: shell=True still lets an
                # absolute path write back into the target repo (#32 rev45).
                row["status"] = "FAIL"
                row["exit"] = 1
                row["output"] = (
                    f"batch is read-only: command references the target repository "
                    f"absolute path {repo_root}; use relative paths inside the matrix"
                )
            else:
                try:
                    adapter = adapter_factory(entry.adapter)
                    code, output = adapter(
                        entry.cmd,
                        cwd=workdir,
                        timeout=entry.timeout or DEFAULT_TIMEOUT,
                        max_output=None,
                    )
                    row["exit"] = code
                    row["output"] = str(output or "")
                    row["status"] = "PASS" if code == 0 else "FAIL"
                except Exception as exc:  # noqa: BLE001 - never silently skip a broken env
                    row["status"] = "FAIL"
                    row["exit"] = 1
                    row["output"] = f"{type(exc).__name__}: {exc}"
            artifact = archive_artifact(out, f"{entry.id}.log", row["output"])
            row["artifact"] = artifact["path"]
            counts[row["status"]] += 1
            results.append(row)
    payload = {
        "batch_id": matrix.batch_id,
        "repo": matrix.repo,
        "counts": counts,
        "exit_code": 1 if counts["FAIL"] else 0,
        "results": results,
    }
    (out / "matrix.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (out / "summary.md").write_text(_markdown_summary(payload), encoding="utf-8")
    return payload


#: Adapters safe to run inside verify's isolated sandbox (no live editor).
_SANDBOX_SAFE_ADAPTERS = frozenset({"shell", "godot-headless", "playwright", "unity-batchmode"})


def export_task(matrix_result: dict, entry_id: str, *, out_path: str | Path) -> dict:
    """Turn one FAIL/PASS entry into a ``bugfix-loop run`` task file."""
    matches = [row for row in matrix_result.get("results", []) if row["id"] == entry_id]
    if not matches:
        raise ValueError(f"entry {entry_id!r} not found in batch result")
    row = matches[0]
    if row["status"] == "SKIP":
        raise ValueError(f"entry {entry_id!r} was skipped, nothing to export")
    adapter = row.get("adapter") or "shell"
    bug = row.get("bug") or f"batch entry {entry_id} failed (status={row['status']})"
    if adapter not in _SANDBOX_SAFE_ADAPTERS:
        bug += (
            f"\n[batch] original adapter={adapter!r} requires a live editor "
            "and is not used inside verify's isolated sandbox; "
            f"original command: {row['cmd']}"
        )
    logs = row.get("logs") or str(row.get("output") or "")[-2000:]
    task = {
        "task_id": f"{matrix_result['batch_id']}-{entry_id}",
        "repo": matrix_result["repo"],
        "bug": bug,
        "logs": logs,
        "test_cmd": row["cmd"],
        "allow_write": False,
    }
    if adapter in _SANDBOX_SAFE_ADAPTERS and adapter != "shell":
        task["adapter"] = adapter
    path = Path(out_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(task, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return task
