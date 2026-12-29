OpenAI Codex v0.179.0
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: max
reasoning summaries: none
session id: 01a2bc6d-5114-7b91-829f-7edb03abd934
--------
user
绗洓鍗佸叚杞畾鍚戝瀹★紙rev46锛夛細鍙獙璇?rev45 鐨?M1锛堢粷瀵硅矾寰勫啓鍥炵洰鏍囦粨锛夋槸鍚﹀叧闂€傜洿鎺ヨ宸ヤ綔鍖恒€?淇锛?- batch.run_batch 瀵归潪 live entry锛岃嫢 entry.cmd 鏂囨湰鍖呭惈鐩爣浠撳簱缁濆璺緞锛堟/鍙嶆枩鏉犱袱绉嶅舰寮忥紝澶у皬鍐欎笉鏁忔劅锛夛紝鐩存帴鍒?FAIL 骞剁粰鍑?"batch is read-only: command references the target repository absolute path" 鎻愮ず锛屼笉鎵ц鍛戒护銆?- cli.py --out help 鏇存柊涓虹郴缁熶复鏃剁洰褰曚笌浠撳瑕佹眰銆?- 鍥炲綊 test_batch_never_writes_inside_the_target_repo 鏂板 abs-writer锛堢粷瀵硅矾寰勫啓鍏ュ懡浠わ級锛屾柇瑷€璇ラ」 FAIL 涓旂洰鏍囦粨蹇収涓嶅彉銆?鍩虹嚎锛歅ython 鍏ㄩ噺 326 tests OK锛? skip锛夛紱test_batch 15 OK銆?杈撳嚭锛歏ERDICT: go | adjust | no-go锛汳1 CLOSED/OPEN + 璇佹嵁銆?

codex
鎴戜細鐩存帴妫€鏌?`batch.run_batch`銆丆LI help 鍜屾柊澧炲洖褰掔敤渚嬶紝閲嶇偣纭缁濆璺緞璇嗗埆鏄惁瑕嗙洊姝ｅ弽鏂滄潬涓庡ぇ灏忓啓锛屽苟涓旀嫤鎴彂鐢熷湪鍛戒护鎵ц鍓嶃€?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "def run_batch|batch is read-only|test_batch_never_writes_inside_the_target_repo|--out|abs-writer" .' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 170ms:
.\tests\test_batch.py:70:    def test_batch_never_writes_inside_the_target_repo(self):
.\tests\test_batch.py:83:                            "id": "abs-writer",
.\tests\test_batch.py:93:            self.assertIn("read-only", by_id["abs-writer"]["output"])
.\tests\test_batch.py:305:                code = cli.main(["--home", str(root), "batch", "--matrix", str(matrix), "--out", str(out)])
.\tests\test_batch.py:312:                    ["batch-export", "--result", str(out / "matrix.json"), "--entry", "bad", "--out", str(task_path)]
.\README.md:89:| `bugfix-loop run --task PATH [--thread-id ID] [--auto-approve] [--max-attempts N] [--out FILE]` | 璺戜竴涓换鍔★紝鍋滃湪闂ㄧ鎴栫粓鎬?|
.\scripts\opencode_env.py:18:    python scripts/opencode_env.py --out .env --force
.\scripts\opencode_env.py:219:    parser.add_argument("--out", default=".env", help="output file (default: .env)")
.\scripts\opencode_env.py:220:    parser.add_argument("--force", action="store_true", help="overwrite an existing --out file")
.\acceptance\24-batch\README.md:13:.venv\Scripts\bugfix-loop.exe batch-export --result "$env:TEMP\bugfix-batches\offline-matrix\matrix.json" --entry shell-fail --out "$env:TEMP\bugfix-batches\exported.json"
.\src\bugfix_loop\cli.py:42:    if out:  # write first: a failing --out must not print a success-looking JSON
.\src\bugfix_loop\cli.py:66:    run.add_argument("--out", metavar="FILE", help="also write the result JSON here")
.\src\bugfix_loop\cli.py:91:    batch.add_argument("--out", metavar="DIR", help="output directory (default: system temp/bugfix-batches/<batch_id>; must be outside the target repo)")
.\src\bugfix_loop\cli.py:98:    batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
.\src\bugfix_loop\batch.py:141:def run_batch(
.\src\bugfix_loop\batch.py:203:                    f"batch is read-only: command references the target repository "

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/batch.py | Select-Object -Skip 130 -First 105' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content tests/test_batch.py | Select-Object -Skip 55 -First 65; Get-Content src/bugfix_loop/cli.py | Select-Object -Skip 78 -First 20' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short; git diff -- src/bugfix_loop/batch.py src/bugfix_loop/cli.py tests/test_batch.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 206ms:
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

 succeeded in 192ms:
            self.assertEqual(by_id["ok"]["status"], "PASS")
            self.assertEqual(by_id["bad"]["exit"], 3)
            self.assertEqual(by_id["skip"]["output"], "skipped by explicit skip_if")
            for row in result["results"]:
                self.assertTrue(Path(row["artifact"]).is_file())

    def test_all_green_exit_code_is_zero(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            matrix = batch_mod.BatchMatrix.from_dict(
                {"batch_id": "green", "repo": tmp, "entries": [{"id": "ok", "cmd": "echo ok"}]}
            )
            result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
            self.assertEqual(result["exit_code"], 0)

    def test_batch_never_writes_inside_the_target_repo(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            root = Path(tmp)
            (root / "sentinel.txt").write_text("unchanged", encoding="utf-8")
            before = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
            matrix = batch_mod.BatchMatrix.from_dict(
                {
                    "batch_id": "readonly",
                    "repo": str(root),
                    "entries": [
                        {"id": "writer", "cmd": "echo polluted > polluted.txt"},
                        {"id": "clear", "cmd": "del sentinel.txt"},
                        {
                            "id": "abs-writer",
                            "cmd": f'echo polluted > "{root.resolve() / "polluted.txt"}"',
                        },
                    ],
                }
            )
            result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
            self.assertEqual(result["counts"]["PASS"], 2)
            self.assertEqual(result["counts"]["FAIL"], 1)
            by_id = {row["id"]: row for row in result["results"]}
            self.assertIn("read-only", by_id["abs-writer"]["output"])
            after = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
            self.assertEqual(after, before)
            with self.assertRaises(ValueError):
                batch_mod.run_batch(matrix, out_dir=root / "reports")

    def test_batch_id_rejects_path_separators(self):
        for bad in ("../evil", "a/b", "a\\b", ".."):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    batch_mod.BatchMatrix.from_dict(
                        {"batch_id": bad, "repo": ".", "entries": [{"id": "a", "cmd": "echo x"}]}
                    )

    def test_export_task_from_failed_entry(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            out = Path(out_tmp) / "out"
            matrix = batch_mod.BatchMatrix.from_dict(
                {
                    "batch_id": "b",
                    "repo": tmp,
                    "entries": [
                        {"id": "bad", "cmd": "exit 2", "bug": "custom bug", "logs": "custom log"},
                        {"id": "skip", "cmd": "echo no", "skip_if": True},
                    ],
                }
            )
            result = batch_mod.run_batch(matrix, out_dir=out)
    )
    apply_cmd.add_argument("thread_id", type=_thread_id)
    apply_mode = apply_cmd.add_mutually_exclusive_group()
    apply_mode.add_argument(
        "--write", action="store_true", help="write the patch into the repo (needs allow_write)"
    )
    apply_mode.add_argument(
        "--revert", action="store_true", help="restore the repo from the backup manifest"
    )

    batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
    batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
    batch.add_argument("--out", metavar="DIR", help="output directory (default: system temp/bugfix-batches/<batch_id>; must be outside the target repo)")

    batch_export = sub.add_parser(
        "batch-export", help="export one batch entry as a bugfix-loop run task.json"
    )
    batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
    batch_export.add_argument("--entry", required=True, help="entry id")
    batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")

 succeeded in 291ms:
 M src/bugfix_loop/adapters.py
 M src/bugfix_loop/cli.py
?? acceptance/24-batch/
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV45.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV46.md
?? src/bugfix_loop/batch.py
?? src/bugfix_loop/uloop_probe.py
?? tests/test_batch.py
diff --git a/src/bugfix_loop/cli.py b/src/bugfix_loop/cli.py
index 6c504fe..6692cda 100644
--- a/src/bugfix_loop/cli.py
+++ b/src/bugfix_loop/cli.py
@@ -10,9 +10,11 @@ from __future__ import annotations
 import argparse
 import json
 import sys
+import tempfile
 from pathlib import Path
 
 from . import __version__, runtime
+from .batch import BatchMatrix, export_task, run_batch
 from .runner import apply as apply_thread
 from .runner import inspect as inspect_thread
 from .runner import resume as resume_thread
@@ -84,6 +86,17 @@ def build_parser() -> argparse.ArgumentParser:
         "--revert", action="store_true", help="restore the repo from the backup manifest"
     )
 
+    batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
+    batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
+    batch.add_argument("--out", metavar="DIR", help="output directory (default: system temp/bugfix-batches/<batch_id>; must be outside the target repo)")
+
+    batch_export = sub.add_parser(
+        "batch-export", help="export one batch entry as a bugfix-loop run task.json"
+    )
+    batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
+    batch_export.add_argument("--entry", required=True, help="entry id")
+    batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
+
     sub.add_parser("engine", help="print the active graph engine")
 
     return parser
@@ -92,6 +105,7 @@ def build_parser() -> argparse.ArgumentParser:
 def main(argv=None) -> int:
     parser = build_parser()
     args = parser.parse_args(argv)
+    exit_code = 0
     try:
         if args.command == "run":
             if args.max_attempts is not None and args.max_attempts < 1:
@@ -122,6 +136,20 @@ def main(argv=None) -> int:
                 revert=args.revert,
             )
             _emit(result)
+        elif args.command == "batch":
+            matrix = BatchMatrix.from_file(args.matrix)
+            out = (
+                Path(args.out)
+                if args.out
+                else Path(tempfile.gettempdir()) / "bugfix-batches" / matrix.batch_id
+            )
+            result = run_batch(matrix, out_dir=out)
+            _emit(result)
+            exit_code = result["exit_code"]
+        elif args.command == "batch-export":
+            data = json.loads(Path(args.result).read_text(encoding="utf-8"))
+            task = export_task(data, args.entry, out_path=args.out)
+            _emit({"task": str(Path(args.out)), "task_id": task["task_id"]})
         elif args.command == "engine":
             _emit({"engine": runtime.resolve_engine()})
     except (OSError, ValueError, RuntimeError, KeyError) as exc:
@@ -130,4 +158,4 @@ def main(argv=None) -> int:
     except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
         print(f"bugfix-loop: error: {exc}", file=sys.stderr)
         return 1
-    return 0
+    return exit_code

codex
浠ｇ爜閲屽凡鍑虹幇閽堝缁濆璺緞瀛楃涓茬殑鎷︽埅鍒嗘敮锛屼綅浜?adapter 璋冪敤涔嬪墠锛涙垜缁х画鏍稿璺緞鍙樹綋鐨勫疄闄呰鐩栦互鍙婃祴璇曟槸鍚﹁兘璇佹槑鈥滄嫆缁濅笖鏈啓鍏モ€濄€?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/batch.py | Select-Object -First 145' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV45.md; Get-Content docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV46.md' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/adapters.py | Select-Object -First 220' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 210ms:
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

 succeeded in 216ms:
"""Test adapter registry.

A *test adapter* is the execution strategy for ``test_cmd`` / ``build_cmd``:
the built-in ``shell`` adapter keeps the historical behaviour
(``subprocess`` with ``shell=True``), and engine/browser/device adapters
(registered by later iterations) can add preparation, cleanup or device
locking around the same interface.

Adapter signature::

    adapter(cmd: str, *, cwd: str, timeout: int,
            max_output: int | None = 20_000) -> tuple[int, str]

returning ``(exit_code, combined_output)`` exactly like
:func:`bugfix_loop.tools.run_cmd`.  ``max_output=None`` asks for the full
output (the verify node archives it and keeps only the tail in state).
"""

from __future__ import annotations

import hashlib
import os
import re
import shlex
import shutil
import tempfile
import threading
import time
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Callable

from .tools import DEFAULT_TIMEOUT, run_cmd

TestAdapter = Callable[..., "tuple[int, str]"]

_ADAPTERS: dict[str, TestAdapter] = {}

#: Adapters whose module registers itself on import (keeps optional
#: dependencies out of the core import path).
_LAZY_TEST_ADAPTER_MODULES = {
    "wechat-devtools": "bugfix_loop.wechat",
    "uloop-probe": "bugfix_loop.uloop_probe",
}


def register_test_adapter(name: str, adapter: TestAdapter) -> None:
    """Register (or replace) an adapter under ``name``."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
    if not callable(adapter):
        raise ValueError(f"adapter {name!r} is not callable")
    _ADAPTERS[name.strip()] = adapter


def get_test_adapter(name: str) -> TestAdapter:
    """Look up an adapter by name; unknown names raise ``ValueError``."""
    try:
        return _ADAPTERS[name]
    except KeyError:
        module_name = _LAZY_TEST_ADAPTER_MODULES.get(name)
        if module_name:
            import importlib

            try:
                importlib.import_module(module_name)  # registers itself
            except ImportError:
                pass
            if name in _ADAPTERS:
                return _ADAPTERS[name]
        known = ", ".join(sorted(_ADAPTERS)) or "<none>"
        raise ValueError(
            f"unknown test adapter: {name!r} (registered: {known})"
        ) from None


def adapter_names() -> list[str]:
    return sorted(_ADAPTERS)


def run_shell_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """The built-in adapter: plain shell execution (historical behaviour)."""
    return run_cmd(cmd, cwd=cwd, timeout=timeout, max_output=max_output)


register_test_adapter("shell", run_shell_adapter)


# --------------------------------------------------------------------------- #
# engine adapters
# --------------------------------------------------------------------------- #
#
# An engine adapter resolves the toolchain entry point, guarantees the flags a
# headless/CI run needs, and parses the machine-readable report afterwards.
# The task's ``test_cmd`` stays the source of truth for *what* to run; the
# adapter only normalises *how*.
#
# Note on the verification sandbox: these commands run against a throw-away
# copy of the repo.  Editors that hold the real project open (Unity Play Mode,
# Cocos preview) cannot be driven from that copy: their in-editor paths belong
# to the debug probe / manual verification, not to verify's red-green proof.

#: Environment variables overriding each toolchain entry point.
UNITY_ENV = "UNITY_EXE"
GODOT_ENV = "GODOT_EXE"
PLAYWRIGHT_ENV = "PLAYWRIGHT_CMD"

#: Leading executable token of a generic engine command (rewritten in place).
_UNITY_TOKEN = re.compile(r'^\s*(?:"[^"]*Unity(?:\.exe)?"|\S*Unity(?:\.exe)?)\b', re.I)
_GODOT_TOKEN = re.compile(r"^\s*godot4?\b", re.I)
_PLAYWRIGHT_TOKEN = re.compile(r"^\s*(?:npx\s+)?playwright\b", re.I)


def _resolve_tool(env_name: str, *candidates: str, hint: str) -> str:
    override = os.environ.get(env_name, "").strip()
    if override:
        return override
    for candidate in candidates:
        found = shutil.which(candidate)
        if found:
            return found
    raise ValueError(f"{hint} (or set {env_name})")


def find_unity() -> str:
    override = os.environ.get(UNITY_ENV, "").strip()
    if override:
        return override
    hub = Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Unity" / "Hub" / "Editor"
    editors = sorted(hub.glob("*/Editor/Unity.exe"), reverse=True) if hub.is_dir() else []
    if editors:
        return str(editors[0])
    raise ValueError(
        f"Unity editor not found: install it via Unity Hub or set {UNITY_ENV}"
    )


def _quote_executable(executable: str) -> str:
    """Quote a bare path; leave an already-quoted command string untouched."""
    return executable if '"' in executable else f'"{executable}"'


def _rewrite_leading(cmd: str, pattern: re.Pattern, executable: str) -> str:
    """Replace the generic leading token with the resolved executable."""
    if pattern.match(cmd):
        # A lambda replacement: a path like ``E:\_Proj`` would be parsed as
        # a regex template (``bad escape \_``) if passed as a string.
        replacement = _quote_executable(executable)
        return pattern.sub(lambda _match: replacement, cmd, count=1)
    return cmd


def _ensure_flag(cmd: str, flag: str, value: str | None = None) -> str:
    # Both "-flag value" and "-flag=value" count as the flag being present.
    if re.search(rf"(^|\s){re.escape(flag)}(=|\s|$)", cmd):
        return cmd
    return f"{cmd} {flag}" + (f" {value}" if value is not None else "")


def _parse_unity_results(path: Path) -> dict | None:
    """Parsed summary of a Unity Test Framework results XML (or None)."""
    try:
        root = ET.parse(path).getroot()
    except (OSError, ET.ParseError):
        return None

    def _int(name):
        try:
            return int(root.get(name) or 0)
        except (TypeError, ValueError):
            return 0

    total = root.get("total") or root.get("testcasecount")
    return {"total": total, "passed": _int("passed"), "failed": _int("failed")}


def unity_batchmode_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run the Unity Test Framework in batchmode against the sandbox copy.

    ``cmd`` is the Unity invocation (e.g. ``Unity -runTests -testPlatform
    EditMode``); missing batch flags, ``-projectPath`` and ``-testResults``
    are added.  Requires ``Library/`` to be excluded via ``.bugfixignore`` or
    a full reimport makes the run very slow.
    """
    executable = find_unity()
    command = _rewrite_leading(cmd.strip() or "Unity", _UNITY_TOKEN, executable)
    for flag in ("-batchmode", "-nographics"):
        command = _ensure_flag(command, flag)
    command = _ensure_flag(command, "-projectPath", ".")
    command = _ensure_flag(command, "-logFile", "-")
    results = Path(cwd) / "unity-test-results.xml"
    command = _ensure_flag(command, "-testResults", f'"{results}"')
    code, output = run_cmd(
        command,
        cwd=cwd,
        timeout=int(timeout),
        max_output=max_output,
    )
    report = _parse_unity_results(results) if results.is_file() else None
    if report is None:
        if code == 0:
            # We asked for a report: a clean exit without one proves nothing.
            code = 1
            output += "\nunity adapter: no parseable test report; treating the run as failed"
    else:
        output += (
            f"\nunity results: total={report['total']} "

 succeeded in 1021ms:
OpenAI Codex v0.179.0
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: max
reasoning summaries: none
session id: 01a2bc67-0c4f-7fb0-9924-d54b9558af16
--------
user
缁楊剙娲撻崡浣风安鏉烆喖鐣鹃崥鎴濐槻鐎光槄绱檙ev45閿涘绱伴崣顏堢崣鐠?rev44 閻?M1-M4 娑?OPTIONAL 閺勵垰鎯侀崗鎶芥４閵嗗倻娲块幒銉嚢瀹搞儰缍旈崠鎭掆偓?娣囶喖顦查敍?- M1閿涘牆褰х拠璁崇箽鐠囦緤绱氶敍姝渁tch.run_batch 姒涙顓婚悽?repo_sandbox(repo) 闂呮梻顬囬崜顖涙拱閹笛嗩攽閹碘偓閺堝娼?live adapter閿涙北IVE_ADAPTERS={"uloop-probe"} 閹靛秵澧﹂惇鐔风杽妞ゅ湱娲伴敍娑滅翻閸戣櫣娲拌ぐ鏇℃儰閸?repo 閸愬懎鍨?ValueError閿涙保LI 姒涙顓绘潏鎾冲毉閺€閫涜礋 tempfile.gettempdir()/bugfix-batches/<batch_id>閵嗗倸娲栬ぐ?test_batch_never_writes_inside_the_target_repo閿涘牆鎯堥崘娆忓弳/閸掔娀娅庨崨鎴掓姢閸氬海娲伴弽鍥︾波韫囶偆鍙庢稉宥呭綁 + 鏉堟挸鍤崷銊ょ波閸愬懓顫﹂幏鎺炵礆閵?- M2閿涘潷reflight 娑撳秴鎮堕柨娆欑礆閿涙loop_probe 閻╁瓨甯撮幍褑顢?version / focus-window閿涘奔绗夐崘?try/except閵嗗倸娲栬ぐ?test_preflight_failure_never_becomes_pass閵?- M3閿涘湧lay 婢惰精瑙︽禒?Stop閿涘绱癱ompile/Play/execute 閸忋劌婀?try 閸愬拑绱漟inally Stop閵嗗倸娲栬ぐ?test_stop_is_called_when_play_fails閵?- M4閿涘牆绱撳銉╊浕 verdict 娑撳秵鏁归弫娑崇礆閿涙瓔tart() 鏉烆喛顕?ReadReport 閻╂潙鍩屾潻鐐电敾 2 鏉烆喗妫ら弬鐗堝Г閸涘﹥鍨ㄧ搾鍛閿涘本鏁归梿鍡楀弿闁劍濮ら崨濞库偓鍌氭礀瑜?test_async_reports_do_not_stop_on_first_pass閿涘湧ASS閳墯AIL 娴犲秴鍨界痪顫礆閵?- OPTIONAL閿涙瓬atch_id 閹锋帞绮?.. 娑撳骸鍨庨梾鏃傤儊閵嗗倸娲栬ぐ?test_batch_id_rejects_path_separators閵?閸╄櫣鍤庨敍姝厃thon 閸忋劑鍣?326 tests OK閿? skip閿涘绱盋LI batch exit 1閿涘湧ASS=1 FAIL=1 SKIP=1閿? 妞ょ懓娼庨崷?sandbox閿涘绱眀atch-export exit 0閵?鏉堟挸鍤敍姝廍RDICT: go | adjust | no-go閿涙背1-M4 + OPTIONAL 閸?CLOSED/OPEN + 鐠囦焦宓侀妴?

codex
閹存垳绱伴惄瀛樺复濡偓閺屻儱浼愭担婊冨隘娑擃厾娈戠€圭偟骞囬妴浣告礀瑜版帞鏁ゆ笟瀣嫲 CLI 闁板秶鐤嗛敍宀勨偓鎰般€嶉弽绋款嚠 rev44 閻ㄥ嫬锛愰弰搴涒偓鍌氱秼閸撳秶骞嗘晶鍐╃垼濞夈劋璐熼崣顏囶嚢閿涙稒鍨滈崗鍫⑩€樼拋銈夋饯閹浇鐦夐幑顕嗙礉閸愬秴鍨介弬顓炴憿娴滄盯鐛欑拠浣藉厴閸︺劋绗夐崘娆忎紣娴ｆ粌灏惃鍕閹绘劒绗呴幍褑顢戦妴?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Location; rg --files -g "*.py" -g "*.toml" -g "*.md" -g "*.json" -g "*.yml" -g "*.yaml" -g "*.txt" | Select-Object -First 300' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 216ms:

Path
----
E:\_Proj\LangGraphProj\bugfix-loop
tests\test_wechat.py
tests\test_verification_integrity.py
tests\test_uloop.py
tests\test_tool_agent.py
tests\test_task_spec.py
tests\test_shared_board.py
tests\test_probe.py
tests\test_patch_apply.py
tests\test_opencode_config.py
tests\test_engine_parity.py
tests\test_cdp.py
tests\test_bugfix_loop.py
tests\test_batch.py
tests\test_adapters.py
tests\fake_unity.py
tests\fake_uloop.py
tests\fake_playwright.py
tests\fake_hdc.py
tests\fake_godot.py
tests\fake_dap_adapter.py
tests\fake_adb.py
src\bugfix_loop\__main__.py
src\bugfix_loop\__init__.py
src\bugfix_loop\wechat.py
src\bugfix_loop\uloop_probe.py
src\bugfix_loop\uloop.py
src\bugfix_loop\tool_agent.py
src\bugfix_loop\tools.py
src\bugfix_loop\task.py
src\bugfix_loop\state.py
src\bugfix_loop\runtime.py
src\bugfix_loop\runner.py
src\bugfix_loop\probe.py
src\bugfix_loop\opencode_config.py
src\bugfix_loop\nodes.py
src\bugfix_loop\llm.py
src\bugfix_loop\graph.py
src\bugfix_loop\dap.py
src\bugfix_loop\cli.py
src\bugfix_loop\cdp.py
src\bugfix_loop\batch.py
src\bugfix_loop\adapters.py
scripts\probe_target.py
scripts\opencode_env.py
scripts\fix_env.py
scripts\bootstrap.py
README.md
pyproject.toml
opencode.json
docs\threeforge-integration.md
docs\adapters.md
opencode-plugin\tsconfig.json
acceptance\README.md
opencode-plugin\package.json
opencode-plugin\docs\design.md
acceptance\24-batch\README.md
acceptance\24-batch\matrix.json
examples\task.example.json
acceptance\19-unity.md
acceptance\21-e2e\tests\test_compute.py
acceptance\21-e2e\task.json
acceptance\13-device\smoke.py
acceptance\13-device\README.md
acceptance\21-e2e\README.md
acceptance\21-e2e\src\compute.py
acceptance\11-godot\task.json
acceptance\11-godot\README.md
acceptance\20-dag\README.md
acceptance\10-web\task.json
acceptance\10-web\README.md
acceptance\10-web\package.json
acceptance\10-web\package-lock.json


exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/uloop_probe.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n \"bugfix-batches|batch-export|batch_id|uloop-probe|uloop_probe|run_batch|ReadReport|Start\\(|Stop\\(\" src tests acceptance README.md pyproject.toml" in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/batch.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short; git diff -- src/bugfix_loop/batch.py src/bugfix_loop/uloop_probe.py src/bugfix_loop/cli.py tests/test_batch.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content tests/test_batch.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 216ms:
"""Read-only uloop probe execution for batch mode (#32).

Unlike every other test adapter, ``uloop-probe`` is *never* used inside
verify's isolated sandbox: it drives the live Unity Editor through uloop and
parses PASS/FAIL verdicts from the probe's Result text.
"""

from __future__ import annotations

import re
import time

from .adapters import register_test_adapter
from .tools import DEFAULT_TIMEOUT

#: One verdict per line: "[Tag] PASS", "[Tag] FAIL", "PASS", "FAIL".
_VERDICT_RE = re.compile(r"^\s*(?:\[[^\]]+\]\s*)?(PASS|FAIL)\b", re.M)


def parse_probe_result(text: str) -> tuple[int, int, int]:
    """Return ``(fail, pass, total)`` counts from probe output."""
    verdicts = _VERDICT_RE.findall(str(text or ""))
    return (
        verdicts.count("FAIL"),
        verdicts.count("PASS"),
        len(verdicts),
    )


def _result_text(data: dict) -> str:
    for key in ("Result", "result", "Output", "output", "Message", "message"):
        value = data.get(key)
        if isinstance(value, str):
            return value
    return ""


def uloop_probe_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
    client_factory=None,
    poll_interval: float = 1.0,
):
    """Run a dynamic-code probe against the live Unity editor (read-only).

    ``cmd`` is the C# expression to execute (e.g. ``FooProbe.Run()`` or
    ``FooProbe.Start()``).  For asynchronous ``Start()`` probes the adapter
    waits and calls ``ReadReport()`` until a verdict appears.  A missing or
    unready editor is a loud ``UloopError``, never a silent skip.
    """
    from .uloop import UloopClient, UloopError

    factory = client_factory or (
        lambda project_path, timeout: UloopClient(project_path=project_path, timeout=timeout)
    )
    client = factory(project_path=cwd or None, timeout=timeout)
    status = client.status()
    if status.get("Ready") is not True:
        raise UloopError(
            "Unity editor is not ready for uloop-probe "
            f"(status={status}); open the project in Unity and enable uloop first"
        )
    client.run("version")
    client.run("focus-window")
    deadline = time.monotonic() + timeout
    texts: list[str] = []
    try:
        client.run("compile", "--force-recompile")
        client.run("control-play-mode", "--action", "Play")
        first = client.run("execute-dynamic-code", cmd)
        texts.append(_result_text(first) or str(first))
        if "Start(" in cmd:
            # Async probe: collect all ReadReport() outputs until idle or
            # deadline; a first PASS must not hide a later FAIL (#32 rev44).
            idle = 0
            saw_report = False
            while time.monotonic() < deadline:
                report = client.run("execute-dynamic-code", "ReadReport()")
                text = _result_text(report) or str(report)
                if text and (not texts or text != texts[-1]):
                    texts.append(text)
                    saw_report = True
                    idle = 0
                else:
                    idle += 1
                    if saw_report and idle >= 2:
                        break
                time.sleep(poll_interval)
        else:
            fail, _passed, total = parse_probe_result("\n".join(texts))
            if total == 0:
                texts.append("no probe verdict found (expected PASS/FAIL lines)")
    finally:
        # Stop Play mode; never kill the Unity process.
        try:
            client.run("control-play-mode", "--action", "Stop")
        except UloopError:
            pass

    output = "\n".join(texts)
    if max_output is not None:
        output = output[-max_output:]
    fail, _passed, total = parse_probe_result(output)
    exit_code = fail if fail else (0 if total else 1)
    return exit_code, output


register_test_adapter("uloop-probe", uloop_probe_adapter)

 succeeded in 194ms:
acceptance\24-batch\README.md:13:.venv\Scripts\bugfix-loop.exe batch-export --result "$env:TEMP\bugfix-batches\offline-matrix\matrix.json" --entry shell-fail --out "$env:TEMP\bugfix-batches\exported.json"
acceptance\24-batch\README.md:22:- [x] `uloop-probe` adapter閿涙艾鎮撳?`Run()`/瀵倹顒?`Start()`+`ReadReport()`閵?`[Tag] FAIL` 閸掋倗瀛╅妴浣虹椽鏉堟垵娅掗張顏勭磻閺勫海鈥橀幎銉╂晩閿涘牏顬囩痪?fake client 妤犲矁鐦夐敍?acceptance\24-batch\README.md:26:- `uloop-probe` 娴犲懐鏁ゆ禍搴ょ獓閹?鐠囧﹥鏌囬敍灞肩瑝鏉╂稑鍙?`verify` 閻ㄥ嫰娈х粋璇插閺堫剛瀛╃紒鑳槈閺勫函绱辩€电厧鍤?task.json 閺冩湹绱伴懛顏勫З閸樼粯甯€鐠?adapter 楠炲爼妾敮锕€甯崨鎴掓姢鐠囧瓨妲戦妴?acceptance\24-batch\matrix.json:2:  "batch_id": "offline-matrix",
src\bugfix_loop\uloop_probe.py:3:Unlike every other test adapter, ``uloop-probe`` is *never* used inside
src\bugfix_loop\uloop_probe.py:38:def uloop_probe_adapter(
src\bugfix_loop\uloop_probe.py:50:    ``FooProbe.Start()``).  For asynchronous ``Start()`` probes the adapter
src\bugfix_loop\uloop_probe.py:51:    waits and calls ``ReadReport()`` until a verdict appears.  A missing or
src\bugfix_loop\uloop_probe.py:63:            "Unity editor is not ready for uloop-probe "
src\bugfix_loop\uloop_probe.py:75:        if "Start(" in cmd:
src\bugfix_loop\uloop_probe.py:76:            # Async probe: collect all ReadReport() outputs until idle or
src\bugfix_loop\uloop_probe.py:81:                report = client.run("execute-dynamic-code", "ReadReport()")
src\bugfix_loop\uloop_probe.py:111:register_test_adapter("uloop-probe", uloop_probe_adapter)
tests\test_tool_agent.py:132:        class BrokenStart(FakeAdapter):
tests\test_tool_agent.py:136:        adapter = BrokenStart()
tests\test_batch.py:1:"""#32: read-only batch matrix and uloop-probe adapter."""
tests\test_batch.py:17:from bugfix_loop import uloop_probe  # noqa: E402
tests\test_batch.py:25:            {"batch_id": "b", "entries": []},
tests\test_batch.py:26:            {"batch_id": "b", "entries": [{"id": "../evil", "cmd": "x"}]},
tests\test_batch.py:27:            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x"}, {"id": "a", "cmd": "y"}]},
tests\test_batch.py:28:            {"batch_id": "b", "entries": [{"id": "a", "cmd": ""}]},
tests\test_batch.py:29:            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "timeout": 0}]},
tests\test_batch.py:30:            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "skip_if": "yes"}]},
tests\test_batch.py:36:    def test_run_batch_results_and_evidence(self):
tests\test_batch.py:41:                    "batch_id": "demo",
tests\test_batch.py:50:            result = batch_mod.run_batch(matrix, out_dir=out)
tests\test_batch.py:65:                {"batch_id": "green", "repo": tmp, "entries": [{"id": "ok", "cmd": "echo ok"}]}
tests\test_batch.py:67:            result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
tests\test_batch.py:77:                    "batch_id": "readonly",
tests\test_batch.py:85:            result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
tests\test_batch.py:90:                batch_mod.run_batch(matrix, out_dir=root / "reports")
tests\test_batch.py:92:    def test_batch_id_rejects_path_separators(self):
tests\test_batch.py:97:                        {"batch_id": bad, "repo": ".", "entries": [{"id": "a", "cmd": "echo x"}]}
tests\test_batch.py:105:                    "batch_id": "b",
tests\test_batch.py:113:            result = batch_mod.run_batch(matrix, out_dir=out)
tests\test_batch.py:126:            "batch_id": "unity",
tests\test_batch.py:132:                    "adapter": "uloop-probe",
tests\test_batch.py:141:        self.assertNotIn("adapter", task)  # uloop-probe must not enter verify's sandbox
tests\test_batch.py:142:        self.assertIn("uloop-probe", task["bug"])
tests\test_batch.py:168:            if code == "ReadReport()" and self.reports:
tests\test_batch.py:177:        self.assertEqual(uloop_probe.parse_probe_result(text), (2, 2, 4))
tests\test_batch.py:178:        self.assertEqual(uloop_probe.parse_probe_result("no verdicts"), (0, 0, 0))
tests\test_batch.py:188:        code, output = uloop_probe.uloop_probe_adapter(
tests\test_batch.py:202:        code, output = uloop_probe.uloop_probe_adapter(
tests\test_batch.py:203:            "FooProbe.Start()",
tests\test_batch.py:211:        self.assertTrue(any("ReadReport()" in call for call in client.calls))
tests\test_batch.py:217:            uloop_probe.uloop_probe_adapter(
tests\test_batch.py:233:            uloop_probe.uloop_probe_adapter(
tests\test_batch.py:249:            uloop_probe.uloop_probe_adapter(
tests\test_batch.py:261:                if "execute-dynamic-code" in args and args[-1] == "ReadReport()":
tests\test_batch.py:262:                    self.calls.append("ReadReport()")
tests\test_batch.py:267:        code, output = uloop_probe.uloop_probe_adapter(
tests\test_batch.py:268:            "FooProbe.Start()",
tests\test_batch.py:288:                        "batch_id": "cli-demo",
tests\test_batch.py:305:                    ["batch-export", "--result", str(out / "matrix.json"), "--entry", "bad", "--out", str(task_path)]
src\bugfix_loop\adapters.py:44:    "uloop-probe": "bugfix_loop.uloop_probe",
src\bugfix_loop\batch.py:24:LIVE_ADAPTERS = frozenset({"uloop-probe"})
src\bugfix_loop\batch.py:53:    batch_id: str
src\bugfix_loop\batch.py:61:        batch_id = data.get("batch_id")
src\bugfix_loop\batch.py:65:            not isinstance(batch_id, str)
src\bugfix_loop\batch.py:66:            or ".." in batch_id
src\bugfix_loop\batch.py:67:            or not _SAFE_ID.fullmatch(batch_id)
src\bugfix_loop\batch.py:69:            raise ValueError(f"invalid batch_id: {batch_id!r}")
src\bugfix_loop\batch.py:115:        return cls(batch_id=batch_id.strip(), repo=repo.strip(), entries=tuple(entries))
src\bugfix_loop\batch.py:124:        f"# Batch report: {result['batch_id']}",
src\bugfix_loop\batch.py:141:def run_batch(
src\bugfix_loop\batch.py:151:    such as ``uloop-probe`` drive the real open editor without writing source.
src\bugfix_loop\batch.py:211:        "batch_id": matrix.batch_id,
src\bugfix_loop\batch.py:246:        "task_id": f"{matrix_result['batch_id']}-{entry_id}",
src\bugfix_loop\cli.py:17:from .batch import BatchMatrix, export_task, run_batch
src\bugfix_loop\cli.py:91:    batch.add_argument("--out", metavar="DIR", help="output directory (default: <home>/.bugfix-loop/batches/<batch_id>)")
src\bugfix_loop\cli.py:94:        "batch-export", help="export one batch entry as a bugfix-loop run task.json"
src\bugfix_loop\cli.py:144:                else Path(tempfile.gettempdir()) / "bugfix-batches" / matrix.batch_id
src\bugfix_loop\cli.py:146:            result = run_batch(matrix, out_dir=out)
src\bugfix_loop\cli.py:149:        elif args.command == "batch-export":

 succeeded in 200ms:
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

 succeeded in 218ms:
"""#32: read-only batch matrix and uloop-probe adapter."""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import batch as batch_mod  # noqa: E402
from bugfix_loop import cli  # noqa: E402
from bugfix_loop import uloop_probe  # noqa: E402
from bugfix_loop.runner import load_task  # noqa: E402


class BatchMatrixTests(unittest.TestCase):
    def test_validates_entries(self):
        for bad in (
            {},
            {"batch_id": "b", "entries": []},
            {"batch_id": "b", "entries": [{"id": "../evil", "cmd": "x"}]},
            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x"}, {"id": "a", "cmd": "y"}]},
            {"batch_id": "b", "entries": [{"id": "a", "cmd": ""}]},
            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "timeout": 0}]},
            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "skip_if": "yes"}]},
        ):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    batch_mod.BatchMatrix.from_dict(bad)

    def test_run_batch_results_and_evidence(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            out = Path(out_tmp) / "out"
            matrix = batch_mod.BatchMatrix.from_dict(
                {
                    "batch_id": "demo",
                    "repo": tmp,
                    "entries": [
                        {"id": "ok", "cmd": "echo hi"},
                        {"id": "bad", "cmd": "exit 3"},
                        {"id": "skip", "cmd": "echo never", "skip_if": True},
                    ],
                }
            )
            result = batch_mod.run_batch(matrix, out_dir=out)
            self.assertEqual(result["counts"], {"PASS": 1, "FAIL": 1, "SKIP": 1})
            self.assertEqual(result["exit_code"], 1)
            self.assertTrue((out / "matrix.json").is_file())
            self.assertTrue((out / "summary.md").is_file())
            by_id = {row["id"]: row for row in result["results"]}
            self.assertEqual(by_id["ok"]["status"], "PASS")
            self.assertEqual(by_id["bad"]["exit"], 3)
            self.assertEqual(by_id["skip"]["output"], "skipped by explicit skip_if")
            for row in result["results"]:
                self.assertTrue(Path(row["artifact"]).is_file())

    def test_all_green_exit_code_is_zero(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            matrix = batch_mod.BatchMatrix.from_dict(
                {"batch_id": "green", "repo": tmp, "entries": [{"id": "ok", "cmd": "echo ok"}]}
            )
            result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
            self.assertEqual(result["exit_code"], 0)

    def test_batch_never_writes_inside_the_target_repo(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            root = Path(tmp)
            (root / "sentinel.txt").write_text("unchanged", encoding="utf-8")
            before = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
            matrix = batch_mod.BatchMatrix.from_dict(
                {
                    "batch_id": "readonly",
                    "repo": str(root),
                    "entries": [
                        {"id": "writer", "cmd": "echo polluted > polluted.txt"},
                        {"id": "clear", "cmd": "del sentinel.txt"},
                    ],
                }
            )
            result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
            self.assertEqual(result["counts"]["PASS"], 2)
            after = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
            self.assertEqual(after, before)
            with self.assertRaises(ValueError):
                batch_mod.run_batch(matrix, out_dir=root / "reports")

    def test_batch_id_rejects_path_separators(self):
        for bad in ("../evil", "a/b", "a\\b", ".."):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    batch_mod.BatchMatrix.from_dict(
                        {"batch_id": bad, "repo": ".", "entries": [{"id": "a", "cmd": "echo x"}]}
                    )

    def test_export_task_from_failed_entry(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            out = Path(out_tmp) / "out"
            matrix = batch_mod.BatchMatrix.from_dict(
                {
                    "batch_id": "b",
                    "repo": tmp,
                    "entries": [
                        {"id": "bad", "cmd": "exit 2", "bug": "custom bug", "logs": "custom log"},
                        {"id": "skip", "cmd": "echo no", "skip_if": True},
                    ],
                }
            )
            result = batch_mod.run_batch(matrix, out_dir=out)
            task_path = Path(tmp) / "exported.json"
            task = batch_mod.export_task(result, "bad", out_path=task_path)
            self.assertEqual(task["test_cmd"], "exit 2")
            self.assertEqual(task["bug"], "custom bug")
            self.assertEqual(task["logs"], "custom log")
            loaded = load_task(task_path)
            self.assertEqual(loaded["test_cmd"], "exit 2")
            with self.assertRaises(ValueError):
                batch_mod.export_task(result, "skip", out_path=task_path)

    def test_export_task_from_live_editor_adapter_is_safe(self):
        result = {
            "batch_id": "unity",
            "repo": "E:/proj",
            "results": [
                {
                    "id": "p1",
                    "status": "FAIL",
                    "adapter": "uloop-probe",
                    "cmd": "FooProbe.Run()",
                    "output": "[FooProbe] FAIL",
                }
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "task.json"
            task = batch_mod.export_task(result, "p1", out_path=path)
        self.assertNotIn("adapter", task)  # uloop-probe must not enter verify's sandbox
        self.assertIn("uloop-probe", task["bug"])


class FakeUloopClient:
    def __init__(self, *, project_path, timeout):
        self.project_path = project_path
        self.calls = []
        self.ready = True
        self.reports = []

    def status(self):
        self.calls.append("status")
        return {"Ready": self.ready}

    def run(self, *args):
        self.calls.append(" ".join(args))
        if "version" in args:
            return {"Version": "3.23.0"}
        if "focus-window" in args:
            return {"Success": True}
        if "compile" in args:
            return {"Success": True}
        if "control-play-mode" in args:
            return {"Success": True}
        if "execute-dynamic-code" in args:
            code = args[-1]
            if code == "ReadReport()" and self.reports:
                return {"Result": self.reports.pop(0)}
            return {"Result": "[FooProbe] PASS"}
        raise AssertionError(f"unexpected uloop call: {args}")


class UloopProbeTests(unittest.TestCase):
    def test_parse_probe_result(self):
        text = "[A] PASS\n[B] FAIL\nFAIL: bad\nPASS\n"
        self.assertEqual(uloop_probe.parse_probe_result(text), (2, 2, 4))
        self.assertEqual(uloop_probe.parse_probe_result("no verdicts"), (0, 0, 0))

    def test_sync_probe_lifecycle(self):
        clients = []

        def factory(*, project_path, timeout):
            client = FakeUloopClient(project_path=project_path, timeout=timeout)
            clients.append(client)
            return client

        code, output = uloop_probe.uloop_probe_adapter(
            "FooProbe.Run()", cwd="E:/proj", client_factory=factory, max_output=None
        )
        self.assertEqual(code, 0)
        self.assertIn("[FooProbe] PASS", output)
        calls = clients[0].calls
        self.assertIn("compile --force-recompile", calls)
        self.assertIn("control-play-mode --action Play", calls)
        self.assertIn("execute-dynamic-code FooProbe.Run()", calls)
        self.assertIn("control-play-mode --action Stop", calls)

    def test_async_probe_reads_report_and_counts_failures(self):
        client = FakeUloopClient(project_path="E:/proj", timeout=10)
        client.reports = ["[FooProbe] FAIL", "[FooProbe] PASS"]
        code, output = uloop_probe.uloop_probe_adapter(
            "FooProbe.Start()",
            cwd="E:/proj",
            client_factory=lambda **kw: client,
            poll_interval=0,
            max_output=None,
        )
        self.assertEqual(code, 1)
        self.assertIn("FAIL", output)
        self.assertTrue(any("ReadReport()" in call for call in client.calls))

    def test_unready_editor_fails_loudly(self):
        client = FakeUloopClient(project_path=None, timeout=10)
        client.ready = False
        with self.assertRaises(Exception) as ctx:
            uloop_probe.uloop_probe_adapter(
                "FooProbe.Run()", cwd="", client_factory=lambda **kw: client
            )
        self.assertIn("not ready", str(ctx.exception))

    def test_preflight_failure_never_becomes_pass(self):
        from bugfix_loop.uloop import UloopError

        class BrokenVersion(FakeUloopClient):
            def run(self, *args):
                if "version" in args:
                    raise UloopError("version check failed")
                return super().run(*args)

        client = BrokenVersion(project_path=None, timeout=10)
        with self.assertRaisesRegex(UloopError, "version check failed"):
            uloop_probe.uloop_probe_adapter(
                "FooProbe.Run()", cwd="", client_factory=lambda **kw: client
            )

    def test_stop_is_called_when_play_fails(self):
        from bugfix_loop.uloop import UloopError

        class BrokenPlay(FakeUloopClient):
            def run(self, *args):
                if "control-play-mode --action Play" == " ".join(args):
                    self.calls.append(" ".join(args))
                    raise UloopError("play crashed")
                return super().run(*args)

        client = BrokenPlay(project_path=None, timeout=10)
        with self.assertRaisesRegex(UloopError, "play crashed"):
            uloop_probe.uloop_probe_adapter(
                "FooProbe.Run()", cwd="", client_factory=lambda **kw: client
            )
        self.assertIn("control-play-mode --action Stop", client.calls)

    def test_async_reports_do_not_stop_on_first_pass(self):
        class SequenceReports(FakeUloopClient):
            def __init__(self, **kw):
                super().__init__(**kw)
                self.queue = ["[FooProbe] PASS", "[FooProbe] FAIL"]

            def run(self, *args):
                if "execute-dynamic-code" in args and args[-1] == "ReadReport()":
                    self.calls.append("ReadReport()")
                    return {"Result": self.queue.pop(0) if self.queue else ""}
                return super().run(*args)

        client = SequenceReports(project_path=None, timeout=10)
        code, output = uloop_probe.uloop_probe_adapter(
            "FooProbe.Start()",
            cwd="",
            client_factory=lambda **kw: client,
            poll_interval=0,
            max_output=None,
        )
        self.assertEqual(code, 1)
        self.assertIn("FAIL", output)
        self.assertIn("PASS", output)

    def test_cli_batch_and_export(self):
        import contextlib
        import io

        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            root = Path(tmp)
            matrix = root / "matrix.json"
            matrix.write_text(
                json.dumps(
                    {
                        "batch_id": "cli-demo",
                        "repo": str(root),
                        "entries": [{"id": "bad", "cmd": "exit 1"}],
                    }
                ),
                encoding="utf-8",
            )
            out = Path(out_tmp) / "out"
            stdout = io.StringIO()
            with contextlib.redirect_stdout(stdout):
                code = cli.main(["--home", str(root), "batch", "--matrix", str(matrix), "--out", str(out)])
            self.assertEqual(code, 1)
            payload = json.loads(stdout.getvalue())
            self.assertEqual(payload["counts"]["FAIL"], 1)
            task_path = Path(out_tmp) / "task.json"
            with contextlib.redirect_stdout(io.StringIO()):
                code = cli.main(
                    ["batch-export", "--result", str(out / "matrix.json"), "--entry", "bad", "--out", str(task_path)]
                )
            self.assertEqual(code, 0)
            self.assertEqual(load_task(task_path)["test_cmd"], "exit 1")


if __name__ == "__main__":
    unittest.main()

 succeeded in 299ms:
 M src/bugfix_loop/adapters.py
 M src/bugfix_loop/cli.py
?? acceptance/24-batch/
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV45.md
?? src/bugfix_loop/batch.py
?? src/bugfix_loop/uloop_probe.py
?? tests/test_batch.py
diff --git a/src/bugfix_loop/cli.py b/src/bugfix_loop/cli.py
index 6c504fe..2a565c3 100644
--- a/src/bugfix_loop/cli.py
+++ b/src/bugfix_loop/cli.py
@@ -10,9 +10,11 @@ from __future__ import annotations
 import argparse
 import json
 import sys
+import tempfile
 from pathlib import Path
 
 from . import __version__, runtime
+from .batch import BatchMatrix, export_task, run_batch
 from .runner import apply as apply_thread
 from .runner import inspect as inspect_thread
 from .runner import resume as resume_thread
@@ -84,6 +86,17 @@ def build_parser() -> argparse.ArgumentParser:
         "--revert", action="store_true", help="restore the repo from the backup manifest"
     )
 
+    batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
+    batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
+    batch.add_argument("--out", metavar="DIR", help="output directory (default: <home>/.bugfix-loop/batches/<batch_id>)")
+
+    batch_export = sub.add_parser(
+        "batch-export", help="export one batch entry as a bugfix-loop run task.json"
+    )
+    batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
+    batch_export.add_argument("--entry", required=True, help="entry id")
+    batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
+
     sub.add_parser("engine", help="print the active graph engine")
 
     return parser
@@ -92,6 +105,7 @@ def build_parser() -> argparse.ArgumentParser:
 def main(argv=None) -> int:
     parser = build_parser()
     args = parser.parse_args(argv)
+    exit_code = 0
     try:
         if args.command == "run":
             if args.max_attempts is not None and args.max_attempts < 1:
@@ -122,6 +136,20 @@ def main(argv=None) -> int:
                 revert=args.revert,
             )
             _emit(result)
+        elif args.command == "batch":
+            matrix = BatchMatrix.from_file(args.matrix)
+            out = (
+                Path(args.out)
+                if args.out
+                else Path(tempfile.gettempdir()) / "bugfix-batches" / matrix.batch_id
+            )
+            result = run_batch(matrix, out_dir=out)
+            _emit(result)
+            exit_code = result["exit_code"]
+        elif args.command == "batch-export":
+            data = json.loads(Path(args.result).read_text(encoding="utf-8"))
+            task = export_task(data, args.entry, out_path=args.out)
+            _emit({"task": str(Path(args.out)), "task_id": task["task_id"]})
         elif args.command == "engine":
             _emit({"engine": runtime.resolve_engine()})
     except (OSError, ValueError, RuntimeError, KeyError) as exc:
@@ -130,4 +158,4 @@ def main(argv=None) -> int:
     except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
         print(f"bugfix-loop: error: {exc}", file=sys.stderr)
         return 1
-    return 0
+    return exit_code

codex
闂堟瑦鈧礁鐤勯悳棰佺瑢娴滄柧閲滈崶鐐茬秺閻劋绶ラ柈钘夋躬瀹搞儰缍旈崠杞拌厬閵嗗倸鍨靛銉ф箙閸掗绔存稉顏呮瀮濡楋絼绗夋稉鈧懛杈剧窗`batch --out` 閻?help 娴犲秴鍟撻弮褏娈?home 鐠侯垰绶為敍灞肩稻閹笛嗩攽閸掑棙鏁鑼病娴ｈ法鏁ょ化鑽ょ埠娑撳瓨妞傞惄顔肩秿閿涙稒鍨滅紒褏鐢诲Λ鈧弻?sandbox 鐎圭偤妾梾鏃傤瀲閺傜懓绱￠崪?CLI 閸忔湹缍戠捄顖氱窞閵?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n -C 8 \"def repo_sandbox|def safe_repo_path|def archive_artifact\" src/bugfix_loop/tools.py; rg -n -C 4 \"def build_parser|batch.add_argument|args.command == \\\"batch\\\"|gettempdir\" src/bugfix_loop/cli.py" in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content acceptance/24-batch/matrix.json; Get-Content acceptance/24-batch/README.md' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/adapters.py; rg -n "def .*adapter|def get_test_adapter|subprocess|cwd=" src/bugfix_loop/adapters.py src/bugfix_loop/tools.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md; Get-Content docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV45.md' in E:\_Proj\LangGraphProj\bugfix-loop
 exited 1 in 205ms:
125-        return proc.returncode, (proc.stdout or "") + (proc.stderr or "")
126-    except subprocess.TimeoutExpired:
127-        return 124, f"timeout after {timeout}s: {cmd}"
128-    except OSError as exc:
129-        return 127, f"failed to run {cmd!r}: {exc}"
130-
131-
132-@contextmanager
133:def repo_sandbox(repo: str | Path, extra_ignores=()):
134-    """Yield a throw-away copy of ``repo`` and always clean it up.
135-
136-    ``.git`` is not copied (the copy is not a git worktree: verification uses
137-    ``patch``), nor is the bugfix-loop state or byte-code caches.  Names are
138-    excluded when they match the project's ``.bugfixignore`` (globs, one per
139-    line) or ``extra_ignores`` (task/config level).  Symlinks are preserved as
140-    links; callers must reject links that point outside the copy.
141-    """
--
205-            name
206-            for name in names
207-            if _matches_ignore((rel_parent / name).as_posix(), patterns)
208-        }
209-
210-    return _ignore
211-
212-
213:def archive_artifact(
214-    artifacts_dir: str | Path,
215-    name: str,
216-    data,
217-    *,
218-    kind: str = "file",
219-    source: str = "",
220-) -> dict:
221-    """Write one artifact under ``<artifacts_dir>/artifacts/`` and describe it.
rg: regex parse error:
    (?:def build_parser|batch.add_argument|args.command == \)
    ^
error: unclosed group

 succeeded in 197ms:
{
  "batch_id": "offline-matrix",
  "repo": ".",
  "entries": [
    {
      "id": "shell-pass",
      "cmd": "echo batch-ok",
      "bug": "placeholder",
      "logs": ""
    },
    {
      "id": "shell-fail",
      "cmd": "echo probe-fail && exit 3",
      "bug": "offline failing probe",
      "logs": "probe-fail"
    },
    {
      "id": "explicit-skip",
      "cmd": "echo never",
      "skip_if": true
    }
  ]
}
# 24-batch閿?32 閸欘亣顕伴幍褰掑櫤閸ョ偛缍婄捄鎴炲妤犲本鏁归敍?

閸欘亣绐囬崨鎴掓姢閻晠妯€閵嗕椒绗夐悽鐔稿灇鐞涖儰绔甸妴浣风瑝閺€鍦窗閺嶅洣绮ㄦ惔鎿勭礉鏉堟挸鍤柅鎰般€?PASS/FAIL/SKIP JSON + Markdown 閹芥顩﹂敍?
FAIL 閺夛紕娲伴崣顖欑闁款喖顕遍崙杞拌礋 `bugfix-loop run` 閻?task.json閵?

## 缁傝崵鍤庣捄鎴炵《

```powershell
cd E:\_Proj\LangGraphProj\bugfix-loop
# 姒涙顓绘潏鎾冲毉閸掓壆閮寸紒鐔跺閺冨墎娲拌ぐ鏇礄batch 缂佹繀绗夐崘娆戞窗閺嶅洣绮ㄦ惔鎿勭礆
.venv\Scripts\bugfix-loop.exe batch --matrix acceptance\24-batch\matrix.json
# 閺堢喐婀滈柅鈧崙铏圭垳 1閿涘牆鎯堟稉鈧い?FAIL閿?
.venv\Scripts\bugfix-loop.exe batch-export --result "$env:TEMP\bugfix-batches\offline-matrix\matrix.json" --entry shell-fail --out "$env:TEMP\bugfix-batches\exported.json"
```

## 妤犲本鏁归崚銈嗗祦

- [x] 缁傝崵鍤庨崨鎴掓姢閻晠妯€鏉堟挸鍤?PASS/FAIL/SKIP JSON + Markdown閿涙稑鍙忕紒?0 / 娴犺绔?FAIL 闂?0
- [x] 闂?live 閸涙垝鎶ら崷銊╂缁傝澹囬張顑胯厬閹笛嗩攽閿涙稓娲伴弽鍥︾波鎼存挻妫ら弬鍥︽閸欐ê瀵查敍娑滅翻閸戣櫣娲拌ぐ鏇熷珕缂佹繆鎯ら崷銊ф窗閺嶅洣绮ㄦ惔鎾冲敶
- [x] `batch` 娑撳秳楠囬悽鐔凰夋稉浣碘偓浣风瑝娣囶喗鏁奸惄顔界垼娴犳挸绨遍弬鍥︽
- [x] FAIL 閺夛紕娲扮€电厧鍤惃?task.json 閸欘垵顫?`bugfix-loop run` intake
- [x] `uloop-probe` adapter閿涙艾鎮撳?`Run()`/瀵倹顒?`Start()`+`ReadReport()`閵?`[Tag] FAIL` 閸掋倗瀛╅妴浣虹椽鏉堟垵娅掗張顏勭磻閺勫海鈥橀幎銉╂晩閿涘牏顬囩痪?fake client 妤犲矁鐦夐敍?

## 鐠囧瓨妲?

- `uloop-probe` 娴犲懐鏁ゆ禍搴ょ獓閹?鐠囧﹥鏌囬敍灞肩瑝鏉╂稑鍙?`verify` 閻ㄥ嫰娈х粋璇插閺堫剛瀛╃紒鑳槈閺勫函绱辩€电厧鍤?task.json 閺冩湹绱伴懛顏勫З閸樼粯甯€鐠?adapter 楠炲爼妾敮锕€甯崨鎴掓姢鐠囧瓨妲戦妴?

 succeeded in 243ms:
"""Test adapter registry.

A *test adapter* is the execution strategy for ``test_cmd`` / ``build_cmd``:
the built-in ``shell`` adapter keeps the historical behaviour
(``subprocess`` with ``shell=True``), and engine/browser/device adapters
(registered by later iterations) can add preparation, cleanup or device
locking around the same interface.

Adapter signature::

    adapter(cmd: str, *, cwd: str, timeout: int,
            max_output: int | None = 20_000) -> tuple[int, str]

returning ``(exit_code, combined_output)`` exactly like
:func:`bugfix_loop.tools.run_cmd`.  ``max_output=None`` asks for the full
output (the verify node archives it and keeps only the tail in state).
"""

from __future__ import annotations

import hashlib
import os
import re
import shlex
import shutil
import tempfile
import threading
import time
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Callable

from .tools import DEFAULT_TIMEOUT, run_cmd

TestAdapter = Callable[..., "tuple[int, str]"]

_ADAPTERS: dict[str, TestAdapter] = {}

#: Adapters whose module registers itself on import (keeps optional
#: dependencies out of the core import path).
_LAZY_TEST_ADAPTER_MODULES = {
    "wechat-devtools": "bugfix_loop.wechat",
    "uloop-probe": "bugfix_loop.uloop_probe",
}


def register_test_adapter(name: str, adapter: TestAdapter) -> None:
    """Register (or replace) an adapter under ``name``."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
    if not callable(adapter):
        raise ValueError(f"adapter {name!r} is not callable")
    _ADAPTERS[name.strip()] = adapter


def get_test_adapter(name: str) -> TestAdapter:
    """Look up an adapter by name; unknown names raise ``ValueError``."""
    try:
        return _ADAPTERS[name]
    except KeyError:
        module_name = _LAZY_TEST_ADAPTER_MODULES.get(name)
        if module_name:
            import importlib

            try:
                importlib.import_module(module_name)  # registers itself
            except ImportError:
                pass
            if name in _ADAPTERS:
                return _ADAPTERS[name]
        known = ", ".join(sorted(_ADAPTERS)) or "<none>"
        raise ValueError(
            f"unknown test adapter: {name!r} (registered: {known})"
        ) from None


def adapter_names() -> list[str]:
    return sorted(_ADAPTERS)


def run_shell_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """The built-in adapter: plain shell execution (historical behaviour)."""
    return run_cmd(cmd, cwd=cwd, timeout=timeout, max_output=max_output)


register_test_adapter("shell", run_shell_adapter)


# --------------------------------------------------------------------------- #
# engine adapters
# --------------------------------------------------------------------------- #
#
# An engine adapter resolves the toolchain entry point, guarantees the flags a
# headless/CI run needs, and parses the machine-readable report afterwards.
# The task's ``test_cmd`` stays the source of truth for *what* to run; the
# adapter only normalises *how*.
#
# Note on the verification sandbox: these commands run against a throw-away
# copy of the repo.  Editors that hold the real project open (Unity Play Mode,
# Cocos preview) cannot be driven from that copy: their in-editor paths belong
# to the debug probe / manual verification, not to verify's red-green proof.

#: Environment variables overriding each toolchain entry point.
UNITY_ENV = "UNITY_EXE"
GODOT_ENV = "GODOT_EXE"
PLAYWRIGHT_ENV = "PLAYWRIGHT_CMD"

#: Leading executable token of a generic engine command (rewritten in place).
_UNITY_TOKEN = re.compile(r'^\s*(?:"[^"]*Unity(?:\.exe)?"|\S*Unity(?:\.exe)?)\b', re.I)
_GODOT_TOKEN = re.compile(r"^\s*godot4?\b", re.I)
_PLAYWRIGHT_TOKEN = re.compile(r"^\s*(?:npx\s+)?playwright\b", re.I)


def _resolve_tool(env_name: str, *candidates: str, hint: str) -> str:
    override = os.environ.get(env_name, "").strip()
    if override:
        return override
    for candidate in candidates:
        found = shutil.which(candidate)
        if found:
            return found
    raise ValueError(f"{hint} (or set {env_name})")


def find_unity() -> str:
    override = os.environ.get(UNITY_ENV, "").strip()
    if override:
        return override
    hub = Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Unity" / "Hub" / "Editor"
    editors = sorted(hub.glob("*/Editor/Unity.exe"), reverse=True) if hub.is_dir() else []
    if editors:
        return str(editors[0])
    raise ValueError(
        f"Unity editor not found: install it via Unity Hub or set {UNITY_ENV}"
    )


def _quote_executable(executable: str) -> str:
    """Quote a bare path; leave an already-quoted command string untouched."""
    return executable if '"' in executable else f'"{executable}"'


def _rewrite_leading(cmd: str, pattern: re.Pattern, executable: str) -> str:
    """Replace the generic leading token with the resolved executable."""
    if pattern.match(cmd):
        # A lambda replacement: a path like ``E:\_Proj`` would be parsed as
        # a regex template (``bad escape \_``) if passed as a string.
        replacement = _quote_executable(executable)
        return pattern.sub(lambda _match: replacement, cmd, count=1)
    return cmd


def _ensure_flag(cmd: str, flag: str, value: str | None = None) -> str:
    # Both "-flag value" and "-flag=value" count as the flag being present.
    if re.search(rf"(^|\s){re.escape(flag)}(=|\s|$)", cmd):
        return cmd
    return f"{cmd} {flag}" + (f" {value}" if value is not None else "")


def _parse_unity_results(path: Path) -> dict | None:
    """Parsed summary of a Unity Test Framework results XML (or None)."""
    try:
        root = ET.parse(path).getroot()
    except (OSError, ET.ParseError):
        return None

    def _int(name):
        try:
            return int(root.get(name) or 0)
        except (TypeError, ValueError):
            return 0

    total = root.get("total") or root.get("testcasecount")
    return {"total": total, "passed": _int("passed"), "failed": _int("failed")}


def unity_batchmode_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run the Unity Test Framework in batchmode against the sandbox copy.

    ``cmd`` is the Unity invocation (e.g. ``Unity -runTests -testPlatform
    EditMode``); missing batch flags, ``-projectPath`` and ``-testResults``
    are added.  Requires ``Library/`` to be excluded via ``.bugfixignore`` or
    a full reimport makes the run very slow.
    """
    executable = find_unity()
    command = _rewrite_leading(cmd.strip() or "Unity", _UNITY_TOKEN, executable)
    for flag in ("-batchmode", "-nographics"):
        command = _ensure_flag(command, flag)
    command = _ensure_flag(command, "-projectPath", ".")
    command = _ensure_flag(command, "-logFile", "-")
    results = Path(cwd) / "unity-test-results.xml"
    command = _ensure_flag(command, "-testResults", f'"{results}"')
    code, output = run_cmd(
        command,
        cwd=cwd,
        timeout=int(timeout),
        max_output=max_output,
    )
    report = _parse_unity_results(results) if results.is_file() else None
    if report is None:
        if code == 0:
            # We asked for a report: a clean exit without one proves nothing.
            code = 1
            output += "\nunity adapter: no parseable test report; treating the run as failed"
    else:
        output += (
            f"\nunity results: total={report['total']} "
            f"passed={report['passed']} failed={report['failed']}"
        )
        if report["failed"] and code == 0:
            # Unity's exit code is not trustworthy: the report is the truth.
            code = 1
            output += "\nunity adapter: report contains failures; forcing a non-zero exit"
    return code, output


def godot_headless_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run a Godot test command headless (GUT / gdUnit4 style)."""
    executable = _resolve_tool(GODOT_ENV, "godot", "godot4", hint="Godot executable not found")
    command = _rewrite_leading(cmd.strip() or "godot", _GODOT_TOKEN, executable)
    command = _ensure_flag(command, "--headless")
    return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)


def playwright_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run a Playwright test command and surface its report directories."""
    local = Path(cwd) / "node_modules" / ".bin" / (
        "playwright.cmd" if os.name == "nt" else "playwright"
    )
    executable = _resolve_tool(
        PLAYWRIGHT_ENV,
        str(local),
        "playwright",
        hint="Playwright not found: run npm install",
    )
    command = _rewrite_leading(cmd.strip() or "playwright test", _PLAYWRIGHT_TOKEN, executable)
    started = time.time()
    code, output = run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
    extras = []
    for candidate in ("playwright-report/index.html", "test-results"):
        path = Path(cwd) / candidate
        try:
            # Only this run's reports count: a sandbox copy may carry old ones.
            if path.exists() and path.stat().st_mtime >= started:
                extras.append(candidate)
        except OSError:
            continue
    if extras:
        output = f"{output}\n[artifacts] " + ", ".join(extras)
    return code, output


register_test_adapter("unity-batchmode", unity_batchmode_adapter)
register_test_adapter("godot-headless", godot_headless_adapter)
register_test_adapter("playwright", playwright_adapter)


# --------------------------------------------------------------------------- #
# device adapters (adb / hdc)
# --------------------------------------------------------------------------- #
#
# Devices are machine-global external state: two threads fixing two bugs on the
# same phone must never interleave.  The lock therefore lives outside any one
# project's ``home`` (default: the system temp dir) and is keyed by serial.

HDC_ENV = "HDC_EXE"
ADB_ENV = "ADB_EXE"
DEVICE_LOCK_DIR_ENV = "BUGFIX_DEVICE_LOCK_DIR"

_HDC_TOKEN = re.compile(r"^\s*hdc\b", re.I)
_ADB_TOKEN = re.compile(r"^\s*adb\b", re.I)


#: Probed lock roots per PROGRAMDATA value. The probe writes a file, so it
#: must run once per process: concurrent probes with one fixed name used to
#: delete each other's file and split one device across two lock directories.
#: Values are (root, expiry); expiry is None for a usable root and a short TTL
#: after a failed probe, so a transient failure is retried, not frozen.
_DEVICE_LOCK_ROOTS: dict[str, tuple[Path, float | None]] = {}
_DEVICE_LOCK_ROOTS_GUARD = threading.Lock()
_DEVICE_LOCK_FALLBACK_TTL_S = 60.0


def _probe_device_lock_root(program_data: str) -> tuple[Path, float | None]:
    """Probe writability once: (root, expiry)."""
    fallback = Path(tempfile.gettempdir()) / "bugfix-device-locks"
    if not program_data:
        return fallback, None
    candidate = Path(program_data) / "bugfix-loop" / "device-locks"
    created_here = False
    probe = candidate / f".probe-{os.getpid()}-{uuid.uuid4().hex}"
    try:
        try:
            candidate.mkdir(parents=True)
            created_here = True
        except FileExistsError:
            pass  # another process/thread created it: never ours to remove
        probe.write_text("", encoding="utf-8")
        return candidate, None  # writable: use it for the rest of the process
    except OSError:
        # Do not freeze a transient failure: retry after a short TTL.
        return fallback, time.monotonic() + _DEVICE_LOCK_FALLBACK_TTL_S
    finally:
        # The probe may fail to delete once (antivirus, indexer): retry before
        # giving up, so a failed probe leaves no file behind (rev28 M1).
        for _ in range(2):
            try:
                probe.unlink()
                break
            except OSError:
                continue
        if created_here:
            try:
                candidate.rmdir()  # only succeeds when still empty
            except OSError:
                pass


def _device_lock_root() -> Path:
    """Machine-global lock directory (probed at most once per TTL)."""
    override = os.environ.get(DEVICE_LOCK_DIR_ENV, "").strip()
    if override:
        return Path(override)  # never cached: tests and users switch it freely
    program_data = os.environ.get("PROGRAMDATA", "").strip()
    now = time.monotonic()
    with _DEVICE_LOCK_ROOTS_GUARD:
        cached = _DEVICE_LOCK_ROOTS.get(program_data)
        if cached is not None:
            root, expiry = cached
            if expiry is None or now < expiry:
                return root
        root, expiry = _probe_device_lock_root(program_data)
        _DEVICE_LOCK_ROOTS[program_data] = (root, expiry)
        return root


def device_lock_path(serial: str) -> Path:
    """Machine-global lock file for one device serial."""
    digest = hashlib.sha256(serial.encode("utf-8")).hexdigest()[:16]
    return _device_lock_root() / f"device-{digest}.lock"


def _device_lock(serial: str, timeout: float):
    # Lazy import: runner imports the graph, which imports this module.
    from .runner import file_lock

    return file_lock(device_lock_path(serial), timeout=timeout)


def _device_serial(command: str) -> str | None:
    """Serial from the *top-level* ``-s``/``-t`` selector.

    Only leading options are scanned: ``adb shell "echo -s ghost"`` must not
    be read as selecting ``ghost``.
    """
    try:
        tokens = shlex.split(command)
    except ValueError:
        tokens = command.split()
    index = 1  # token 0 is the executable
    while index < len(tokens):
        token = tokens[index]
        if not token.startswith("-"):
            break  # subcommand reached: everything after it is payload
        if token in ("-s", "-t"):
            return tokens[index + 1] if index + 1 < len(tokens) else None
        if token.startswith(("-s", "-t")) and len(token) > 2:
            return token[2:]
        # Other options may take a value (e.g. adb -H host -P port).
        if index + 1 < len(tokens) and not tokens[index + 1].startswith("-"):
            index += 2
        else:
            index += 1
    return None


def _online_devices(tool: str, output: str) -> set[str]:
    """Serials that are actually usable (adb: state ``device`` only)."""
    online: set[str] = set()
    for line in output.splitlines():
        line = line.strip()
        if not line or line == "[Empty]" or line.lower().startswith("list of devices"):
            continue
        if tool == "adb":
            parts = line.split("\t")
            if len(parts) >= 2 and parts[1].strip() == "device":
                online.add(parts[0].strip())
            continue
        online.add(line.split()[0])
    return online


def _device_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int,
    max_output: int | None,
    env_name: str,
    tool: str,
    token: re.Pattern,
    list_args: str,
    serial_flag: str,
):
    executable = _resolve_tool(env_name, tool, hint=f"{tool} executable not found")
    # Parse the selector from the *task's* command: after the rewrite the
    # leading token may be a multi-token executable override.
    serial = _device_serial(cmd)
    command = _rewrite_leading(cmd.strip() or tool, token, executable)
    list_cmd = f"{_quote_executable(executable)} {list_args}"
    list_code, targets = run_cmd(list_cmd, cwd=cwd, timeout=min(timeout, 60))
    if list_code != 0:
        return list_code, f"{tool}: cannot list devices (exit {list_code}):\n{targets}"
    online = _online_devices(tool, targets)
    if serial is None:
        if len(online) != 1:
            return 1, (
                f"{tool}: cannot pick a device implicitly "
                f"({len(online)} online: {sorted(online)}); "
                f"pass {serial_flag} <serial> in the command"
            )
        serial = next(iter(online))
    elif serial not in online:
        return 1, (
            f"{tool}: device {serial!r} is not online "
            f"(offline/unauthorized devices are refused); "
            f"online={sorted(online)}\n{targets}"
        )
    with _device_lock(serial, timeout):
        return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)


def hdc_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run a HarmonyOS command with a per-device lock (``hdc -t <serial>``)."""
    return _device_adapter(
        cmd,
        cwd=cwd,
        timeout=timeout,
        max_output=max_output,
        env_name=HDC_ENV,
        tool="hdc",
        token=_HDC_TOKEN,
        list_args="list targets",
        serial_flag="-t",
    )


def adb_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run an Android command with a per-device lock (``adb -s <serial>``)."""
    return _device_adapter(
        cmd,
        cwd=cwd,
        timeout=timeout,
        max_output=max_output,
        env_name=ADB_ENV,
        tool="adb",
        token=_ADB_TOKEN,
        list_args="devices",
        serial_flag="-s",
    )


register_test_adapter("hdc", hdc_adapter)
register_test_adapter("adb", adb_adapter)

__all__ = [
    "TestAdapter",
    "adb_adapter",
    "adapter_names",
    "device_lock_path",
    "find_unity",
    "get_test_adapter",
    "godot_headless_adapter",
    "hdc_adapter",
    "playwright_adapter",
    "register_test_adapter",
    "run_shell_adapter",
    "unity_batchmode_adapter",
]
src/bugfix_loop/tools.py:22:import subprocess
src/bugfix_loop/tools.py:97:            cmd, cwd=cwd, timeout=timeout, input_text=input_text
src/bugfix_loop/tools.py:100:    code, output = _run_cmd_full(cmd, cwd=cwd, timeout=timeout, input_text=input_text)
src/bugfix_loop/tools.py:114:        proc = subprocess.run(
src/bugfix_loop/tools.py:117:            cwd=cwd,
src/bugfix_loop/tools.py:126:    except subprocess.TimeoutExpired:
src/bugfix_loop/adapters.py:5:(``subprocess`` with ``shell=True``), and engine/browser/device adapters
src/bugfix_loop/adapters.py:48:def register_test_adapter(name: str, adapter: TestAdapter) -> None:
src/bugfix_loop/adapters.py:57:def get_test_adapter(name: str) -> TestAdapter:
src/bugfix_loop/adapters.py:78:def adapter_names() -> list[str]:
src/bugfix_loop/adapters.py:82:def run_shell_adapter(
src/bugfix_loop/adapters.py:90:    return run_cmd(cmd, cwd=cwd, timeout=timeout, max_output=max_output)
src/bugfix_loop/adapters.py:184:def unity_batchmode_adapter(
src/bugfix_loop/adapters.py:208:        cwd=cwd,
src/bugfix_loop/adapters.py:230:def godot_headless_adapter(
src/bugfix_loop/adapters.py:241:    return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
src/bugfix_loop/adapters.py:244:def playwright_adapter(
src/bugfix_loop/adapters.py:263:    code, output = run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
src/bugfix_loop/adapters.py:418:def _device_adapter(
src/bugfix_loop/adapters.py:436:    list_code, targets = run_cmd(list_cmd, cwd=cwd, timeout=min(timeout, 60))
src/bugfix_loop/adapters.py:455:        return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
src/bugfix_loop/adapters.py:458:def hdc_adapter(
src/bugfix_loop/adapters.py:468:        cwd=cwd,
src/bugfix_loop/adapters.py:479:def adb_adapter(
src/bugfix_loop/adapters.py:489:        cwd=cwd,

 succeeded in 640ms:
OpenAI Codex v0.179.0
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: max
reasoning summaries: none
session id: 01a2bc5e-a309-7100-b421-0546ebea85ff
--------
user
缂佹鍓欏ú鎾诲础娴ｅ憡纾介弶鐑嗗枛濞叉牜鈧厜妲勭槐妾檈v44闁挎稑顧€缁辩増绋夋径鎰毎 B 闁奸潧灏呯槐婵堚偓?iter-24闁?32 闁告瑯浜ｉ浼村箥瑜版帒娅ら柛銉у仜缂嶅﹦鎹勯幋鐐差棗闁挎稑顦板﹢顓㈠箵閹邦亝鍞夐柡鈧悷鏉啃楅柕鍡楀€诲ú鍧楀箳閵夘煈鍤㈢€规悶鍎扮紞鏃堝礌閹巻鍋?闁衡偓閻熸澘袟闁?- src/bugfix_loop/batch.py闁挎稑鐗婇弻濠冩櫠閻戝洨绀嗛柨娑欘儗atchEntry/BatchMatrix 闁哄稄绻濋悰娆撴晬閸ф槴 闁谎嗘閹洟宕￠弴妯峰亾娴ｅ憡鏆滃☉鎾亾闁靛棔鎭璵d 闂傚牏鍋熼埞鏍Υ娑旂彻meout闁靛棔澶焝ip_if闁挎稑顧€缁辩湕un_batch 闁告瑯浜ｉ浼村箥瑜戦、鎴︽晬閸︻檱SS/FAIL/SKIP闁挎稑鐬肩划閿嬬▔瀹ュ楗娑欘焾閻戯附娼婚崶鈺佺畾濠⒀冨暣閺佸﹦鎷犻銈囩闁挎稑鑻紞濠傤浖閿濆棛妲ㄥ?stdout 濞?matrix.json/summary.md闁挎稑鐭傞埀顑藉亾闁告垼娅ｉ悥婊堝礂閵娧嗛浌 0 / 濞寸姾顔婄粩?FAIL 1闁挎稒鐭爔port_task 閻庣數鍘ч崵?task.json闁挎稑娼ve-editor adapter 闁煎浜滄慨鈺呭储缂佹ê绔存鐐茬埣濡绢喚鎷犵€涙ɑ顫栭柨娑橆槶閳?- src/bugfix_loop/uloop_probe.py闁挎稑鐗婇弻濠冩櫠閻戝洨绀嗛柨娑欘劘loop-probe adapter闁挎稑鑻晶鐘电磾?status/version/focus-window闁挎稑鐣眔mpile --force-recompile 闁?control-play-mode Play 闁?execute-dynamic-code 闁?finally Stop闁挎稑鐗呯粭澶愬级閳?Unity闁挎稑顧€缁辫京鎲撮敐鍡欌偓?[Tag] PASS/FAIL 閻炴稑鏈弳鐔告媴濠婂牃鍋撻埀顒勫礄閾忓湱鍨抽柨娑欏tart() 鐎殿喖鍊归鐐存姜椤旀鍤?ReadReport()闁?- src/bugfix_loop/adapters.py闁挎稒鐡↙AZY_TEST_ADAPTER_MODULES 闁?uloop-probe闁?- src/bugfix_loop/cli.py闁挎稒鐡琣tch / batch-export 閻庢稒鍔曢幊鈩冪閵堝繒骞atch 閺夆晜鏌ㄥú?matrix.exit_code闁?- tests/test_batch.py闁挎稑鐗婇弻濠冩櫠?10 濡炪倗娅㈢槐姘舵晬鐎瑰穯ceptance/24-batch/闁挎稑娼癮trix.json + README闁挎稑顦埀?閻庡湱鍋炵粊鎾晬閸︽槃I闁挎稑顧€缁辩櫚atch exit 1闁挎稑鐣眔unts PASS=1 FAIL=1 SKIP=1闁挎稑顔抲mmary.md 濞?artifacts 闁解偓閻ｅ本纾搁柨娑欑煔atch-export 闁汇垻鍠愰崹?task.json闁挎稒绋戠敮顐ｇ閹惧瓨鐎ù鐘哄煐濠€顓㈠绩楠炲簱鍋?闁糕晞娅ｉ崵搴ㄦ晬濮濆巸thon 闁稿繈鍔戦崳?321 tests OK闁? skip闁挎稑顦埀?闁告瑯鍨甸惁澶嬪椤忓嫬鐏查柟璇″櫙缁?
1. batch 缂備焦绻€缁楀绌遍鑺ユ毉闁烩晩鍠楅悥锝嗙閹惧磭姘ㄩ柟瀛樼墱閺佹捇骞嬮幇顖€澶嬬▔娓氬﹦骞㈢€殿喖鍊搁悥鍫曟偝椤栨凹鏆旈梺鎸庣懆椤曘倛绠涢崨娣偓?FAIL 闁兼澘鐭傚?SKIP闁?2. matrix 闁哄稄绻濋悰娆撳箯閹烘梻鍗滈梺鎻掔Т椤?闂傚牏鍋炵涵?id闁靛棔鑳堕埞?cmd闁靛棔杈渋meout<1闁靛棔澶焝ip_if 闂?bool闁?3. 闂侇偀鍋撻柛鎴ｆ閻栨粍绋夋惔锝囨尝闁哄绮堢粩鎾嚊鏉堝墽绀勯柛蹇嬪妿鐠?0 / 濞寸姾顔婄粩?FAIL 闂?0闁挎稑顧€缁辩洦KIP 濞戞挸绉疯闁告瑦鍨甸妵鎴犳嫻閵夛絺鍋?4. export_task 閻?uloop-probe 缂?live-editor adapter 濞戞挸绉寸欢閬嶅礃濞嗗繐寮?task.adapter闁挎稑鐭傛导鈺呭礂瀹ュ牏绠婚柛?verify 闂傚懏姊婚‖鍥礈椤栨稒鎷遍柕?5. uloop-probe闁挎稒姘ㄧ槐顏呮綇閹存繃鐝ら柡鍫簻濮樸劎绱掗鍕畱濡炪倗绮慨蹇涘矗椤栨稒鎯欏ù锝嗙矒閺佸﹦鎷犻銈囧耿Stop 闊洤鎳橀妴蹇涘捶?finally闁挎稒鐭孴ag] FAIL 闁告帇鍊楃€涒晠鏁嶅☉妯肩＝婵?ReadReport 婵繐绲块垾妯绘姜椤旀鍤勯柕?閺夊牊鎸搁崵顓㈡晬濮濆粛RDICT: go | adjust | no-go闁挎稒鑳孶ST_FIX闁挎稑娼歩le:line + 闁告瑯鍨甸惁澶嬪椤忓嫬鐏查柟璇″櫙缁? OPTIONAL / NOTES闁?

codex
闁瑰瓨鍨崇槐浼存儎鐎涙ê澶嶆俊顐熷亾闁哄被鍎辨导鎰媴濠婂啫闅樺☉鎿冨幘濞?diff闁靛棔鑳跺ù澶愬礂閸愯尙鏉介柣婊勬緲閹?acceptance 闁哄秷娓圭欢銉╂晬濞戞瑥鐦荤紓浣圭懃閸ゎ參鎯冮崟顐ゅ敤缂佹儳銇樼粭澶愭煂瀹ュ牏鐛撴繛鏉戭儓閻︻垶鏁嶇仦钘夋锭闁稿宀稿銈夊箑娴ｅ壊鍚€闁哄被鍎遍懟鐔兼偨閵娿儱璁查悗瑙勭煯缂嶅懘鎯冮崟顕呮斀闁告瑥鍢查崹顏堝礄閾忓湱娉㈤悹浣逛航閳?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short; git diff -- src/bugfix_loop/batch.py src/bugfix_loop/uloop_probe.py src/bugfix_loop/adapters.py src/bugfix_loop/cli.py tests/test_batch.py acceptance/24-batch/matrix.json acceptance/24-batch/README.md; rg --files src/bugfix_loop tests acceptance/24-batch' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 243ms:
 M src/bugfix_loop/adapters.py
 M src/bugfix_loop/cli.py
?? acceptance/24-batch/
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md
?? src/bugfix_loop/batch.py
?? src/bugfix_loop/uloop_probe.py
?? tests/test_batch.py
diff --git a/src/bugfix_loop/adapters.py b/src/bugfix_loop/adapters.py
index 262ccaa..3e91703 100644
--- a/src/bugfix_loop/adapters.py
+++ b/src/bugfix_loop/adapters.py
@@ -39,7 +39,10 @@ _ADAPTERS: dict[str, TestAdapter] = {}
 
 #: Adapters whose module registers itself on import (keeps optional
 #: dependencies out of the core import path).
-_LAZY_TEST_ADAPTER_MODULES = {"wechat-devtools": "bugfix_loop.wechat"}
+_LAZY_TEST_ADAPTER_MODULES = {
+    "wechat-devtools": "bugfix_loop.wechat",
+    "uloop-probe": "bugfix_loop.uloop_probe",
+}
 
 
 def register_test_adapter(name: str, adapter: TestAdapter) -> None:
diff --git a/src/bugfix_loop/cli.py b/src/bugfix_loop/cli.py
index 6c504fe..d56e993 100644
--- a/src/bugfix_loop/cli.py
+++ b/src/bugfix_loop/cli.py
@@ -13,6 +13,7 @@ import sys
 from pathlib import Path
 
 from . import __version__, runtime
+from .batch import BatchMatrix, export_task, run_batch
 from .runner import apply as apply_thread
 from .runner import inspect as inspect_thread
 from .runner import resume as resume_thread
@@ -84,6 +85,17 @@ def build_parser() -> argparse.ArgumentParser:
         "--revert", action="store_true", help="restore the repo from the backup manifest"
     )
 
+    batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
+    batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
+    batch.add_argument("--out", metavar="DIR", help="output directory (default: <home>/.bugfix-loop/batches/<batch_id>)")
+
+    batch_export = sub.add_parser(
+        "batch-export", help="export one batch entry as a bugfix-loop run task.json"
+    )
+    batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
+    batch_export.add_argument("--entry", required=True, help="entry id")
+    batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
+
     sub.add_parser("engine", help="print the active graph engine")
 
     return parser
@@ -92,6 +104,7 @@ def build_parser() -> argparse.ArgumentParser:
 def main(argv=None) -> int:
     parser = build_parser()
     args = parser.parse_args(argv)
+    exit_code = 0
     try:
         if args.command == "run":
             if args.max_attempts is not None and args.max_attempts < 1:
@@ -122,6 +135,16 @@ def main(argv=None) -> int:
                 revert=args.revert,
             )
             _emit(result)
+        elif args.command == "batch":
+            matrix = BatchMatrix.from_file(args.matrix)
+            out = Path(args.out) if args.out else Path(args.home) / ".bugfix-loop" / "batches" / matrix.batch_id
+            result = run_batch(matrix, out_dir=out)
+            _emit(result)
+            exit_code = result["exit_code"]
+        elif args.command == "batch-export":
+            data = json.loads(Path(args.result).read_text(encoding="utf-8"))
+            task = export_task(data, args.entry, out_path=args.out)
+            _emit({"task": str(Path(args.out)), "task_id": task["task_id"]})
         elif args.command == "engine":
             _emit({"engine": runtime.resolve_engine()})
     except (OSError, ValueError, RuntimeError, KeyError) as exc:
@@ -130,4 +153,4 @@ def main(argv=None) -> int:
     except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
         print(f"bugfix-loop: error: {exc}", file=sys.stderr)
         return 1
-    return 0
+    return exit_code
acceptance/24-batch\README.md
acceptance/24-batch\matrix.json
src/bugfix_loop\__main__.py
src/bugfix_loop\__init__.py
src/bugfix_loop\wechat.py
src/bugfix_loop\uloop_probe.py
src/bugfix_loop\uloop.py
src/bugfix_loop\tool_agent.py
src/bugfix_loop\tools.py
src/bugfix_loop\task.py
src/bugfix_loop\state.py
src/bugfix_loop\runtime.py
src/bugfix_loop\runner.py
src/bugfix_loop\probe.py
src/bugfix_loop\opencode_config.py
src/bugfix_loop\nodes.py
src/bugfix_loop\llm.py
src/bugfix_loop\graph.py
src/bugfix_loop\dap.py
src/bugfix_loop\cli.py
src/bugfix_loop\cdp.py
src/bugfix_loop\batch.py
src/bugfix_loop\adapters.py
tests\test_cdp.py
tests\test_wechat.py
tests\test_bugfix_loop.py
tests\test_verification_integrity.py
tests\test_batch.py
tests\test_uloop.py
tests\fake_playwright.py
tests\test_tool_agent.py
tests\test_task_spec.py
tests\test_shared_board.py
tests\test_probe.py
tests\test_patch_apply.py
tests\test_opencode_config.py
tests\test_adapters.py
tests\test_engine_parity.py
tests\fake_unity.py
tests\fake_dap_adapter.py
tests\fake_hdc.py
tests\fake_uloop.py
tests\fake_adb.py
tests\fake_godot.py

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/uloop_probe.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/batch.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'tests/test_batch.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/uloop.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/adapters.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'acceptance/24-batch/matrix.json' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/cli.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'acceptance/24-batch/README.md' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 229ms:
   1: """Read-only uloop probe execution for batch mode (#32).
   2: 
   3: Unlike every other test adapter, ``uloop-probe`` is *never* used inside
   4: verify's isolated sandbox: it drives the live Unity Editor through uloop and
   5: parses PASS/FAIL verdicts from the probe's Result text.
   6: """
   7: 
   8: from __future__ import annotations
   9: 
  10: import re
  11: import time
  12: 
  13: from .adapters import register_test_adapter
  14: from .tools import DEFAULT_TIMEOUT
  15: 
  16: #: One verdict per line: "[Tag] PASS", "[Tag] FAIL", "PASS", "FAIL".
  17: _VERDICT_RE = re.compile(r"^\s*(?:\[[^\]]+\]\s*)?(PASS|FAIL)\b", re.M)
  18: 
  19: 
  20: def parse_probe_result(text: str) -> tuple[int, int, int]:
  21:     """Return ``(fail, pass, total)`` counts from probe output."""
  22:     verdicts = _VERDICT_RE.findall(str(text or ""))
  23:     return (
  24:         verdicts.count("FAIL"),
  25:         verdicts.count("PASS"),
  26:         len(verdicts),
  27:     )
  28: 
  29: 
  30: def _result_text(data: dict) -> str:
  31:     for key in ("Result", "result", "Output", "output", "Message", "message"):
  32:         value = data.get(key)
  33:         if isinstance(value, str):
  34:             return value
  35:     return ""
  36: 
  37: 
  38: def uloop_probe_adapter(
  39:     cmd: str,
  40:     *,
  41:     cwd: str,
  42:     timeout: int = DEFAULT_TIMEOUT,
  43:     max_output: int | None = 20_000,
  44:     client_factory=None,
  45:     poll_interval: float = 1.0,
  46: ):
  47:     """Run a dynamic-code probe against the live Unity editor (read-only).
  48: 
  49:     ``cmd`` is the C# expression to execute (e.g. ``FooProbe.Run()`` or
  50:     ``FooProbe.Start()``).  For asynchronous ``Start()`` probes the adapter
  51:     waits and calls ``ReadReport()`` until a verdict appears.  A missing or
  52:     unready editor is a loud ``UloopError``, never a silent skip.
  53:     """
  54:     from .uloop import UloopClient, UloopError
  55: 
  56:     factory = client_factory or (
  57:         lambda project_path, timeout: UloopClient(project_path=project_path, timeout=timeout)
  58:     )
  59:     client = factory(project_path=cwd or None, timeout=timeout)
  60:     status = client.status()
  61:     if status.get("Ready") is not True:
  62:         raise UloopError(
  63:             "Unity editor is not ready for uloop-probe "
  64:             f"(status={status}); open the project in Unity and enable uloop first"
  65:         )
  66:     try:
  67:         client.run("version")
  68:     except UloopError:
  69:         pass  # version is informational only
  70:     try:
  71:         client.run("focus-window")
  72:     except UloopError:
  73:         pass  # best-effort focus recovery (Run In Background discipline)
  74:     client.run("compile", "--force-recompile")
  75:     client.run("control-play-mode", "--action", "Play")
  76: 
  77:     deadline = time.monotonic() + timeout
  78:     texts: list[str] = []
  79:     try:
  80:         first = client.run("execute-dynamic-code", cmd)
  81:         texts.append(_result_text(first) or str(first))
  82:         if "Start(" in cmd:
  83:             # Async probe: poll ReadReport() until a verdict line appears.
  84:             while time.monotonic() < deadline:
  85:                 fail, _passed, total = parse_probe_result("\n".join(texts))
  86:                 if total and fail:
  87:                     break
  88:                 report = client.run("execute-dynamic-code", "ReadReport()")
  89:                 text = _result_text(report) or str(report)
  90:                 if text and (not texts or text != texts[-1]):
  91:                     texts.append(text)
  92:                 if _VERDICT_RE.search(text):
  93:                     break
  94:                 time.sleep(poll_interval)
  95:         else:
  96:             fail, _passed, total = parse_probe_result("\n".join(texts))
  97:             if total == 0:
  98:                 texts.append("no probe verdict found (expected PASS/FAIL lines)")
  99:     finally:
 100:         # Stop Play mode; never kill the Unity process.
 101:         try:
 102:             client.run("control-play-mode", "--action", "Stop")
 103:         except UloopError:
 104:             pass
 105: 
 106:     output = "\n".join(texts)
 107:     if max_output is not None:
 108:         output = output[-max_output:]
 109:     fail, _passed, total = parse_probe_result(output)
 110:     exit_code = fail if fail else (0 if total else 1)
 111:     return exit_code, output
 112: 
 113: 
 114: register_test_adapter("uloop-probe", uloop_probe_adapter)

 succeeded in 225ms:
   1: """Read-only batch regression mode (#32).
   2: 
   3: ``batch --matrix`` executes a list of CLI commands / probes and writes a
   4: PASS/FAIL/SKIP matrix plus per-entry evidence.  It never generates patches and
   5: never modifies the target repository.  A FAIL entry can be exported as a
   6: ``task.json`` for ``bugfix-loop run``.
   7: """
   8: 
   9: from __future__ import annotations
  10: 
  11: import json
  12: import re
  13: from dataclasses import dataclass
  14: from pathlib import Path
  15: from typing import Callable
  16: 
  17: from .adapters import get_test_adapter
  18: from .tools import DEFAULT_TIMEOUT, archive_artifact
  19: 
  20: _SAFE_ID = re.compile(r"^[A-Za-z0-9._-]+$")
  21: 
  22: 
  23: @dataclass(frozen=True)
  24: class BatchEntry:
  25:     id: str
  26:     cmd: str
  27:     adapter: str = "shell"
  28:     cwd: str = ""
  29:     timeout: int | None = None
  30:     bug: str = ""
  31:     logs: str = ""
  32:     skip_if: bool = False
  33: 
  34:     def to_dict(self) -> dict:
  35:         return {
  36:             "id": self.id,
  37:             "cmd": self.cmd,
  38:             "adapter": self.adapter,
  39:             "cwd": self.cwd,
  40:             "timeout": self.timeout,
  41:             "bug": self.bug,
  42:             "logs": self.logs,
  43:             "skip_if": self.skip_if,
  44:         }
  45: 
  46: 
  47: @dataclass(frozen=True)
  48: class BatchMatrix:
  49:     batch_id: str
  50:     repo: str
  51:     entries: tuple[BatchEntry, ...]
  52: 
  53:     @classmethod
  54:     def from_dict(cls, data: object) -> "BatchMatrix":
  55:         if not isinstance(data, dict):
  56:             raise ValueError("batch matrix must be a JSON object")
  57:         batch_id = data.get("batch_id")
  58:         repo = data.get("repo") or "."
  59:         raw_entries = data.get("entries")
  60:         if not isinstance(batch_id, str) or not batch_id.strip():
  61:             raise ValueError("batch_id must be a non-empty string")
  62:         if not isinstance(repo, str) or not repo.strip():
  63:             raise ValueError("repo must be a non-empty string")
  64:         if not isinstance(raw_entries, list) or not raw_entries:
  65:             raise ValueError("entries must be a non-empty list")
  66:         entries: list[BatchEntry] = []
  67:         seen: set[str] = set()
  68:         for item in raw_entries:
  69:             if not isinstance(item, dict):
  70:                 raise ValueError("each entry must be an object")
  71:             entry_id = item.get("id")
  72:             cmd = item.get("cmd")
  73:             if not isinstance(entry_id, str) or not _SAFE_ID.fullmatch(entry_id):
  74:                 raise ValueError(f"invalid entry id: {entry_id!r}")
  75:             if entry_id in seen:
  76:                 raise ValueError(f"duplicate entry id: {entry_id!r}")
  77:             seen.add(entry_id)
  78:             if not isinstance(cmd, str) or not cmd.strip():
  79:                 raise ValueError(f"entry {entry_id!r}: cmd must be a non-empty string")
  80:             adapter = item.get("adapter", "shell")
  81:             if not isinstance(adapter, str) or not adapter.strip():
  82:                 raise ValueError(f"entry {entry_id!r}: adapter must be a string")
  83:             timeout = item.get("timeout")
  84:             if timeout is not None and (
  85:                 isinstance(timeout, bool) or not isinstance(timeout, int) or timeout < 1
  86:             ):
  87:                 raise ValueError(f"entry {entry_id!r}: timeout must be an int >= 1")
  88:             cwd = item.get("cwd", "")
  89:             for field_name in ("cwd", "bug", "logs"):
  90:                 if item.get(field_name) is not None and not isinstance(item[field_name], str):
  91:                     raise ValueError(f"entry {entry_id!r}: {field_name} must be a string")
  92:             skip_if = item.get("skip_if", False)
  93:             if not isinstance(skip_if, bool):
  94:                 raise ValueError(f"entry {entry_id!r}: skip_if must be a bool")
  95:             entries.append(
  96:                 BatchEntry(
  97:                     id=entry_id,
  98:                     cmd=cmd,
  99:                     adapter=adapter.strip(),
 100:                     cwd=cwd or "",
 101:                     timeout=timeout,
 102:                     bug=item.get("bug") or "",
 103:                     logs=item.get("logs") or "",
 104:                     skip_if=skip_if,
 105:                 )
 106:             )
 107:         return cls(batch_id=batch_id.strip(), repo=repo.strip(), entries=tuple(entries))
 108: 
 109:     @classmethod
 110:     def from_file(cls, path: str | Path) -> "BatchMatrix":
 111:         return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))
 112: 
 113: 
 114: def _markdown_summary(result: dict) -> str:
 115:     lines = [
 116:         f"# Batch report: {result['batch_id']}",
 117:         "",
 118:         f"- repo: {result['repo']}",
 119:         f"- PASS: {result['counts']['PASS']}  FAIL: {result['counts']['FAIL']}  "
 120:         f"SKIP: {result['counts']['SKIP']}",
 121:         "",
 122:         "| id | status | adapter | evidence |",
 123:         "|----|--------|---------|----------|",
 124:     ]
 125:     for item in result["results"]:
 126:         lines.append(
 127:             f"| {item['id']} | {item['status']} | {item['adapter']} | "
 128:             f"{item.get('artifact') or '-'} |"
 129:         )
 130:     return "\n".join(lines) + "\n"
 131: 
 132: 
 133: def run_batch(
 134:     matrix: BatchMatrix,
 135:     *,
 136:     out_dir: str | Path,
 137:     adapter_factory: Callable[[str], Callable] = get_test_adapter,
 138: ) -> dict:
 139:     """Run every entry read-only and write JSON + Markdown evidence."""
 140:     out = Path(out_dir)
 141:     out.mkdir(parents=True, exist_ok=True)
 142:     counts = {"PASS": 0, "FAIL": 0, "SKIP": 0}
 143:     results: list[dict] = []
 144:     for entry in matrix.entries:
 145:         row = {
 146:             "id": entry.id,
 147:             "cmd": entry.cmd,
 148:             "adapter": entry.adapter,
 149:             "cwd": entry.cwd or matrix.repo,
 150:             "status": "SKIP",
 151:             "exit": None,
 152:             "output": "",
 153:             "artifact": None,
 154:             "bug": entry.bug,
 155:             "logs": entry.logs,
 156:         }
 157:         if entry.skip_if:
 158:             row["output"] = "skipped by explicit skip_if"
 159:         else:
 160:             try:
 161:                 adapter = adapter_factory(entry.adapter)
 162:                 code, output = adapter(
 163:                     entry.cmd,
 164:                     cwd=row["cwd"],
 165:                     timeout=entry.timeout or DEFAULT_TIMEOUT,
 166:                     max_output=None,
 167:                 )
 168:                 row["exit"] = code
 169:                 row["output"] = str(output or "")
 170:                 row["status"] = "PASS" if code == 0 else "FAIL"
 171:             except Exception as exc:  # noqa: BLE001 - never silently skip a broken env
 172:                 row["status"] = "FAIL"
 173:                 row["exit"] = 1
 174:                 row["output"] = f"{type(exc).__name__}: {exc}"
 175:         artifact = archive_artifact(out, f"{entry.id}.log", row["output"])
 176:         row["artifact"] = artifact["path"]
 177:         counts[row["status"]] += 1
 178:         results.append(row)
 179:     payload = {
 180:         "batch_id": matrix.batch_id,
 181:         "repo": matrix.repo,
 182:         "counts": counts,
 183:         "exit_code": 1 if counts["FAIL"] else 0,
 184:         "results": results,
 185:     }
 186:     (out / "matrix.json").write_text(
 187:         json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
 188:     )
 189:     (out / "summary.md").write_text(_markdown_summary(payload), encoding="utf-8")
 190:     return payload
 191: 
 192: 
 193: #: Adapters safe to run inside verify's isolated sandbox (no live editor).
 194: _SANDBOX_SAFE_ADAPTERS = frozenset({"shell", "godot-headless", "playwright", "unity-batchmode"})
 195: 
 196: 
 197: def export_task(matrix_result: dict, entry_id: str, *, out_path: str | Path) -> dict:
 198:     """Turn one FAIL/PASS entry into a ``bugfix-loop run`` task file."""
 199:     matches = [row for row in matrix_result.get("results", []) if row["id"] == entry_id]
 200:     if not matches:
 201:         raise ValueError(f"entry {entry_id!r} not found in batch result")
 202:     row = matches[0]
 203:     if row["status"] == "SKIP":
 204:         raise ValueError(f"entry {entry_id!r} was skipped, nothing to export")
 205:     adapter = row.get("adapter") or "shell"
 206:     bug = row.get("bug") or f"batch entry {entry_id} failed (status={row['status']})"
 207:     if adapter not in _SANDBOX_SAFE_ADAPTERS:
 208:         bug += (
 209:             f"\n[batch] original adapter={adapter!r} requires a live editor "
 210:             "and is not used inside verify's isolated sandbox; "
 211:             f"original command: {row['cmd']}"
 212:         )
 213:     logs = row.get("logs") or str(row.get("output") or "")[-2000:]
 214:     task = {
 215:         "task_id": f"{matrix_result['batch_id']}-{entry_id}",
 216:         "repo": matrix_result["repo"],
 217:         "bug": bug,
 218:         "logs": logs,
 219:         "test_cmd": row["cmd"],
 220:         "allow_write": False,
 221:     }
 222:     if adapter in _SANDBOX_SAFE_ADAPTERS and adapter != "shell":
 223:         task["adapter"] = adapter
 224:     path = Path(out_path)
 225:     path.parent.mkdir(parents=True, exist_ok=True)
 226:     path.write_text(json.dumps(task, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
 227:     return task

 succeeded in 241ms:
   1: """#32: read-only batch matrix and uloop-probe adapter."""
   2: 
   3: from __future__ import annotations
   4: 
   5: import json
   6: import os
   7: import sys
   8: import tempfile
   9: import unittest
  10: from pathlib import Path
  11: from unittest import mock
  12: 
  13: sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
  14: 
  15: from bugfix_loop import batch as batch_mod  # noqa: E402
  16: from bugfix_loop import cli  # noqa: E402
  17: from bugfix_loop import uloop_probe  # noqa: E402
  18: from bugfix_loop.runner import load_task  # noqa: E402
  19: 
  20: 
  21: class BatchMatrixTests(unittest.TestCase):
  22:     def test_validates_entries(self):
  23:         for bad in (
  24:             {},
  25:             {"batch_id": "b", "entries": []},
  26:             {"batch_id": "b", "entries": [{"id": "../evil", "cmd": "x"}]},
  27:             {"batch_id": "b", "entries": [{"id": "a", "cmd": "x"}, {"id": "a", "cmd": "y"}]},
  28:             {"batch_id": "b", "entries": [{"id": "a", "cmd": ""}]},
  29:             {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "timeout": 0}]},
  30:             {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "skip_if": "yes"}]},
  31:         ):
  32:             with self.subTest(bad=bad):
  33:                 with self.assertRaises(ValueError):
  34:                     batch_mod.BatchMatrix.from_dict(bad)
  35: 
  36:     def test_run_batch_results_and_evidence(self):
  37:         with tempfile.TemporaryDirectory() as tmp:
  38:             out = Path(tmp) / "out"
  39:             matrix = batch_mod.BatchMatrix.from_dict(
  40:                 {
  41:                     "batch_id": "demo",
  42:                     "repo": tmp,
  43:                     "entries": [
  44:                         {"id": "ok", "cmd": "echo hi"},
  45:                         {"id": "bad", "cmd": "exit 3"},
  46:                         {"id": "skip", "cmd": "echo never", "skip_if": True},
  47:                     ],
  48:                 }
  49:             )
  50:             result = batch_mod.run_batch(matrix, out_dir=out)
  51:             self.assertEqual(result["counts"], {"PASS": 1, "FAIL": 1, "SKIP": 1})
  52:             self.assertEqual(result["exit_code"], 1)
  53:             self.assertTrue((out / "matrix.json").is_file())
  54:             self.assertTrue((out / "summary.md").is_file())
  55:             by_id = {row["id"]: row for row in result["results"]}
  56:             self.assertEqual(by_id["ok"]["status"], "PASS")
  57:             self.assertEqual(by_id["bad"]["exit"], 3)
  58:             self.assertEqual(by_id["skip"]["output"], "skipped by explicit skip_if")
  59:             for row in result["results"]:
  60:                 self.assertTrue(Path(row["artifact"]).is_file())
  61: 
  62:     def test_all_green_exit_code_is_zero(self):
  63:         with tempfile.TemporaryDirectory() as tmp:
  64:             matrix = batch_mod.BatchMatrix.from_dict(
  65:                 {"batch_id": "green", "repo": tmp, "entries": [{"id": "ok", "cmd": "echo ok"}]}
  66:             )
  67:             result = batch_mod.run_batch(matrix, out_dir=Path(tmp) / "out")
  68:             self.assertEqual(result["exit_code"], 0)
  69: 
  70:     def test_export_task_from_failed_entry(self):
  71:         with tempfile.TemporaryDirectory() as tmp:
  72:             out = Path(tmp) / "out"
  73:             matrix = batch_mod.BatchMatrix.from_dict(
  74:                 {
  75:                     "batch_id": "b",
  76:                     "repo": tmp,
  77:                     "entries": [
  78:                         {"id": "bad", "cmd": "exit 2", "bug": "custom bug", "logs": "custom log"},
  79:                         {"id": "skip", "cmd": "echo no", "skip_if": True},
  80:                     ],
  81:                 }
  82:             )
  83:             result = batch_mod.run_batch(matrix, out_dir=out)
  84:             task_path = Path(tmp) / "exported.json"
  85:             task = batch_mod.export_task(result, "bad", out_path=task_path)
  86:             self.assertEqual(task["test_cmd"], "exit 2")
  87:             self.assertEqual(task["bug"], "custom bug")
  88:             self.assertEqual(task["logs"], "custom log")
  89:             loaded = load_task(task_path)
  90:             self.assertEqual(loaded["test_cmd"], "exit 2")
  91:             with self.assertRaises(ValueError):
  92:                 batch_mod.export_task(result, "skip", out_path=task_path)
  93: 
  94:     def test_export_task_from_live_editor_adapter_is_safe(self):
  95:         result = {
  96:             "batch_id": "unity",
  97:             "repo": "E:/proj",
  98:             "results": [
  99:                 {
 100:                     "id": "p1",
 101:                     "status": "FAIL",
 102:                     "adapter": "uloop-probe",
 103:                     "cmd": "FooProbe.Run()",
 104:                     "output": "[FooProbe] FAIL",
 105:                 }
 106:             ],
 107:         }
 108:         with tempfile.TemporaryDirectory() as tmp:
 109:             path = Path(tmp) / "task.json"
 110:             task = batch_mod.export_task(result, "p1", out_path=path)
 111:         self.assertNotIn("adapter", task)  # uloop-probe must not enter verify's sandbox
 112:         self.assertIn("uloop-probe", task["bug"])
 113: 
 114: 
 115: class FakeUloopClient:
 116:     def __init__(self, *, project_path, timeout):
 117:         self.project_path = project_path
 118:         self.calls = []
 119:         self.ready = True
 120:         self.reports = []
 121: 
 122:     def status(self):
 123:         self.calls.append("status")
 124:         return {"Ready": self.ready}
 125: 
 126:     def run(self, *args):
 127:         self.calls.append(" ".join(args))
 128:         if "version" in args:
 129:             return {"Version": "3.23.0"}
 130:         if "focus-window" in args:
 131:             return {"Success": True}
 132:         if "compile" in args:
 133:             return {"Success": True}
 134:         if "control-play-mode" in args:
 135:             return {"Success": True}
 136:         if "execute-dynamic-code" in args:
 137:             code = args[-1]
 138:             if code == "ReadReport()" and self.reports:
 139:                 return {"Result": self.reports.pop(0)}
 140:             return {"Result": "[FooProbe] PASS"}
 141:         raise AssertionError(f"unexpected uloop call: {args}")
 142: 
 143: 
 144: class UloopProbeTests(unittest.TestCase):
 145:     def test_parse_probe_result(self):
 146:         text = "[A] PASS\n[B] FAIL\nFAIL: bad\nPASS\n"
 147:         self.assertEqual(uloop_probe.parse_probe_result(text), (2, 2, 4))
 148:         self.assertEqual(uloop_probe.parse_probe_result("no verdicts"), (0, 0, 0))
 149: 
 150:     def test_sync_probe_lifecycle(self):
 151:         clients = []
 152: 
 153:         def factory(*, project_path, timeout):
 154:             client = FakeUloopClient(project_path=project_path, timeout=timeout)
 155:             clients.append(client)
 156:             return client
 157: 
 158:         code, output = uloop_probe.uloop_probe_adapter(
 159:             "FooProbe.Run()", cwd="E:/proj", client_factory=factory, max_output=None
 160:         )
 161:         self.assertEqual(code, 0)
 162:         self.assertIn("[FooProbe] PASS", output)
 163:         calls = clients[0].calls
 164:         self.assertIn("compile --force-recompile", calls)
 165:         self.assertIn("control-play-mode --action Play", calls)
 166:         self.assertIn("execute-dynamic-code FooProbe.Run()", calls)
 167:         self.assertIn("control-play-mode --action Stop", calls)
 168: 
 169:     def test_async_probe_reads_report_and_counts_failures(self):
 170:         client = FakeUloopClient(project_path="E:/proj", timeout=10)
 171:         client.reports = ["[FooProbe] FAIL", "[FooProbe] PASS"]
 172:         code, output = uloop_probe.uloop_probe_adapter(
 173:             "FooProbe.Start()",
 174:             cwd="E:/proj",
 175:             client_factory=lambda **kw: client,
 176:             poll_interval=0,
 177:             max_output=None,
 178:         )
 179:         self.assertEqual(code, 1)
 180:         self.assertIn("FAIL", output)
 181:         self.assertTrue(any("ReadReport()" in call for call in client.calls))
 182: 
 183:     def test_unready_editor_fails_loudly(self):
 184:         client = FakeUloopClient(project_path=None, timeout=10)
 185:         client.ready = False
 186:         with self.assertRaises(Exception) as ctx:
 187:             uloop_probe.uloop_probe_adapter(
 188:                 "FooProbe.Run()", cwd="", client_factory=lambda **kw: client
 189:             )
 190:         self.assertIn("not ready", str(ctx.exception))
 191: 
 192:     def test_cli_batch_and_export(self):
 193:         import contextlib
 194:         import io
 195: 
 196:         with tempfile.TemporaryDirectory() as tmp:
 197:             root = Path(tmp)
 198:             matrix = root / "matrix.json"
 199:             matrix.write_text(
 200:                 json.dumps(
 201:                     {
 202:                         "batch_id": "cli-demo",
 203:                         "repo": str(root),
 204:                         "entries": [{"id": "bad", "cmd": "exit 1"}],
 205:                     }
 206:                 ),
 207:                 encoding="utf-8",
 208:             )
 209:             out = root / "out"
 210:             stdout = io.StringIO()
 211:             with contextlib.redirect_stdout(stdout):
 212:                 code = cli.main(["--home", str(root), "batch", "--matrix", str(matrix), "--out", str(out)])
 213:             self.assertEqual(code, 1)
 214:             payload = json.loads(stdout.getvalue())
 215:             self.assertEqual(payload["counts"]["FAIL"], 1)
 216:             task_path = root / "task.json"
 217:             with contextlib.redirect_stdout(io.StringIO()):
 218:                 code = cli.main(
 219:                     ["batch-export", "--result", str(out / "matrix.json"), "--entry", "bad", "--out", str(task_path)]
 220:                 )
 221:             self.assertEqual(code, 0)
 222:             self.assertEqual(load_task(task_path)["test_cmd"], "exit 1")
 223: 
 224: 
 225: if __name__ == "__main__":
 226:     unittest.main()

 succeeded in 249ms:
   1: """Unity Editor automation through the third-party uloop CLI.
   2: 
   3: uloop (Unity package ``io.github.hatayama.uloopmcp`` plus a CLI) talks to the
   4: editor's CLI Loop Server.  This module wraps it for the debug probe:
   5: 
   6: - :class:`UloopClient` - a thin, injectable subprocess wrapper that parses
   7:   uloop's JSON replies and fails loudly on ``Success != true``;
   8: - :class:`UloopDebugAdapter` - maps pause points, stepping and watch values
   9:   onto the :class:`~bugfix_loop.probe.DebugAdapter` interface.
  10: 
  11: The Unity editor must already be open with the target project loaded;
  12: ``project_path`` points at that project (not at a verification sandbox).
  13: """
  14: 
  15: from __future__ import annotations
  16: 
  17: import json
  18: import os
  19: import re
  20: import subprocess
  21: 
  22: from .probe import DebugAdapter, DebugAdapterError, register_debug_adapter
  23: from .tools import archive_artifact
  24: 
  25: #: Environment variable overriding the uloop executable (or command prefix).
  26: ULOOP_ENV = "ULOOP_EXECUTABLE"
  27: 
  28: _ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")
  29: 
  30: 
  31: class UloopError(DebugAdapterError):
  32:     """uloop is missing, failed, timed out or returned malformed output."""
  33: 
  34: 
  35: def _parse_json(text: str) -> dict:
  36:     """Extract the first JSON object from possibly noisy uloop output."""
  37:     text = _ANSI_RE.sub("", text)
  38:     start, end = text.find("{"), text.rfind("}")
  39:     if start < 0 or end <= start:
  40:         raise UloopError(f"uloop returned no JSON: {text[-2000:]}")
  41:     try:
  42:         data = json.loads(text[start : end + 1])
  43:     except json.JSONDecodeError as exc:
  44:         raise UloopError(f"uloop returned invalid JSON: {exc}: {text[-2000:]}") from exc
  45:     if not isinstance(data, dict):
  46:         raise UloopError(f"uloop returned a non-object JSON payload: {data!r}")
  47:     return data
  48: 
  49: 
  50: class UloopClient:
  51:     """Run uloop commands and parse their JSON replies.
  52: 
  53:     ``executable`` is a command prefix: a string (``"uloop"``) or a list
  54:     (tests use ``[python, fake_uloop.py]``).  Defaults to ``$ULOOP_EXECUTABLE``
  55:     then ``uloop`` on PATH.
  56:     """
  57: 
  58:     def __init__(self, executable=None, *, project_path=None, timeout: float = 120):
  59:         if executable is None:
  60:             executable = os.environ.get(ULOOP_ENV) or "uloop"
  61:         self.command = [executable] if isinstance(executable, str) else list(executable)
  62:         self.project_path = project_path
  63:         self.timeout = timeout
  64: 
  65:     def run(self, *args, timeout: float | None = None) -> dict:
  66:         command = [*self.command, *[str(arg) for arg in args]]
  67:         if self.project_path:
  68:             command += ["--project-path", str(self.project_path)]
  69:         try:
  70:             proc = subprocess.run(
  71:                 command,
  72:                 capture_output=True,
  73:                 text=True,
  74:                 timeout=timeout or self.timeout,
  75:                 encoding="utf-8",
  76:                 errors="replace",
  77:             )
  78:         except (OSError, subprocess.TimeoutExpired) as exc:
  79:             raise UloopError(f"cannot run uloop {args}: {exc}") from exc
  80:         output = (proc.stdout or "") + (proc.stderr or "")
  81:         if proc.returncode != 0:
  82:             raise UloopError(
  83:                 f"uloop {' '.join(str(arg) for arg in args)} failed "
  84:                 f"(exit {proc.returncode}): {output[-2000:]}"
  85:             )
  86:         data = _parse_json(output)
  87:         if "Success" in data and data["Success"] is not True:
  88:             raise UloopError(
  89:                 f"uloop {' '.join(str(arg) for arg in args)} reported failure: "
  90:                 f"{data.get('Error') or data.get('ErrorMessage') or data}"
  91:             )
  92:         return data
  93: 
  94:     def status(self) -> dict:
  95:         return self.run("status")
  96: 
  97: 
  98: class UloopDebugAdapter(DebugAdapter):
  99:     """Probe adapter backed by uloop pause points and watch expressions.
 100: 
 101:     Not DAP: there is no full locals protocol.  Variables come from the watch
 102:     expressions registered in ``start`` (the ``watch`` scope), and the call
 103:     stack from ``execute-dynamic-code``.
 104:     """
 105: 
 106:     name = "uloop-unity"
 107: 
 108:     #: Cap on dynamic-code output kept in the dump (the probe caps again).
 109:     MAX_STACK_CHARS = 20_000
 110: 
 111:     def __init__(
 112:         self,
 113:         client: UloopClient | None = None,
 114:         *,
 115:         watch_expressions=None,
 116:         artifacts_dir: str | None = None,
 117:     ):
 118:         self.client = client or UloopClient()
 119:         self.watch_expressions = list(watch_expressions or [])
 120:         self.artifacts_dir = artifacts_dir
 121:         self._armed = False
 122:         self._paused = False
 123:         self._watch_ids: list[str] = []
 124: 
 125:     def start(self, *, target: str) -> None:
 126:         status = self.client.status()
 127:         if status.get("Ready") is not True:
 128:             raise DebugAdapterError(
 129:                 f"Unity editor is not ready for uloop (status={status}); "
 130:                 "open the project in Unity first"
 131:             )
 132:         for index, expression in enumerate(self.watch_expressions):
 133:             watch_id = f"bugfix-watch-{index}"
 134:             self.client.run("enable-watch", "--expression", expression, "--id", watch_id)
 135:             self._watch_ids.append(watch_id)
 136:         self._armed = False
 137:         self._paused = False
 138: 
 139:     def set_breakpoint(
 140:         self,
 141:         *,
 142:         file: str | None = None,
 143:         line: int | None = None,
 144:         exception: str | None = None,
 145:         condition: str | None = None,
 146:     ) -> None:
 147:         if exception:
 148:             raise DebugAdapterError(
 149:                 "the uloop adapter does not support exception breakpoints"
 150:             )
 151:         if not file or line is None:
 152:             raise DebugAdapterError("a uloop pause point needs both file and line")
 153:         args = ["enable-pause-point", "--file", file, "--line", str(line)]
 154:         if condition:
 155:             args += ["--hit-when", condition]
 156:         self.client.run(*args)
 157:         self._armed = True
 158:         self._paused = False
 159: 
 160:     def continue_(self) -> dict:
 161:         if not self._armed:
 162:             raise DebugAdapterError("no pause point armed; call set_breakpoint first")
 163:         self.client.run("await-pause-point")
 164:         self._paused = True
 165:         self._archive_logs()
 166:         return {"reason": "pause-point", "threadId": 1}
 167: 
 168:     def _archive_logs(self) -> None:
 169:         """Persist the editor log tail next to the dump (best effort)."""
 170:         if not self.artifacts_dir:
 171:             return
 172:         try:
 173:             logs = self.client.run("get-logs")
 174:         except UloopError:
 175:             return
 176:         try:
 177:             archive_artifact(
 178:                 self.artifacts_dir,
 179:                 "unity-editor-logs.json",
 180:                 json.dumps(logs, ensure_ascii=False, indent=2),
 181:                 kind="log",
 182:                 source="uloop get-logs",
 183:             )
 184:         except OSError:
 185:             # Archiving is best effort: it must never break the debug session.
 186:             return
 187: 
 188:     def step(self, kind: str = "next") -> dict:
 189:         if not self._paused:
 190:             raise DebugAdapterError("not paused; cannot step")
 191:         if kind not in ("next", "in", "out"):
 192:             raise ValueError(f"unknown step kind: {kind!r} (expected next/in/out)")
 193:         # Unity's Play Mode offers a single frame step; all kinds map to it.
 194:         self.client.run("control-play-mode", "--action", "Step")
 195:         return {"reason": "step", "threadId": 1}
 196: 
 197:     def get_stack(self) -> list[dict]:
 198:         data = self.client.run(
 199:             "execute-dynamic-code", "--code", "return System.Environment.StackTrace;"
 200:         )
 201:         text = str(data.get("Result") or "")[: self.MAX_STACK_CHARS]
 202:         frames: list[dict] = []
 203:         for raw in text.splitlines():
 204:             line = raw.strip()
 205:             if not line.startswith("at "):
 206:                 continue
 207:             location = line[3:]
 208:             file_name, number = None, None
 209:             match = re.search(r"\bin ([^()]+?):(\d+)$", location) or re.search(
 210:                 r"\(([^()]+?):(\d+)\)$", location
 211:             )
 212:             if match:
 213:                 file_name, number = match.group(1), int(match.group(2))
 214:             frames.append(
 215:                 {
 216:                     "frame_id": len(frames) + 1,
 217:                     "name": location,
 218:                     "file": file_name,
 219:                     "line": number,
 220:                 }
 221:             )
 222:         return frames
 223: 
 224:     def get_scopes(self, frame_id: int) -> list[dict]:
 225:         if not self._watch_ids:
 226:             return []
 227:         return [{"name": "watch", "variables_reference": 1}]
 228: 
 229:     def get_variables(self, variables_reference: int) -> list[dict]:
 230:         if variables_reference != 1 or not self._watch_ids:
 231:             return []
 232:         data = self.client.run("get-watch-values")
 233:         variables = []
 234:         for item in data.get("Values") or data.get("Watches") or []:
 235:             if not isinstance(item, dict):
 236:                 continue
 237:             variables.append(
 238:                 {
 239:                     "name": str(item.get("Id") or item.get("Expression") or "watch"),
 240:                     "type": str(item.get("Type") or ""),
 241:                     "value": str(item.get("Value")),
 242:                 }
 243:             )
 244:         return variables
 245: 
 246: 
 247: register_debug_adapter("uloop-unity", UloopDebugAdapter)
 248: 
 249: __all__ = ["ULOOP_ENV", "UloopClient", "UloopDebugAdapter", "UloopError"]

 succeeded in 273ms:
   1: OpenAI Codex v0.179.0
   2: --------
   3: workdir: E:\_Proj\LangGraphProj\bugfix-loop
   4: model: gpt-6-luna
   5: provider: openai
   6: approval: never
   7: sandbox: read-only
   8: reasoning effort: max
   9: reasoning summaries: none
  10: session id: 01a2bc5e-a309-7100-b421-0546ebea85ff
  11: --------
  12: user
  13: 缂備焦顨忛崜娆徝洪幘璇茬濞达絽鎲＄壕浠嬪级閻戝棗鏋涙繛鍙夌墱閳ь剙鍘滃Σ鍕濡炬獔v44闂佹寧绋戦¨鈧紒杈╁缁嬪寰勯幇顓熸瘞 B 闂佸ジ娼х亸鍛濠靛牃鍋?iter-24闂?32 闂佸憡鐟禍锝夘敋娴兼潙绠ョ憸鐗堝笒濞呫倝鏌涢妷褍浠滅紓宥咃功閹瑰嫰骞嬮悙宸闂佹寧绋戦ˇ鏉匡耿椤撱垹绠甸柟閭︿簼閸炲鏌￠埀顒勬偡閺夊晝妤呮煏閸℃鈧煤閸ф绠抽柕澶樼厛閸ゃ垻鈧鎮堕崕鎵礊閺冨牆绀岄柟顓熷坊閸?闂佽　鍋撻柣鐔告緲琚熼梺?- src/bugfix_loop/batch.py闂佹寧绋戦悧濠囧蓟婵犲啯娅犻柣鎴濇川缁€鍡涙煥濞戞瑯鍎梐tchEntry/BatchMatrix 闂佸搫绋勭换婵嬫偘濞嗘挻鏅柛褎妲?闂佽皫鍡橆棄闁诡喗娲熷畷锟犲即濡嘲浜惧ù锝呮啞閺嗘粌鈽夐幘顖氫壕闂侀潧妫旈幁鐠礵 闂傚倸鐗忛崑鐔煎煘閺嶎厼违濞戞梻褰籱eout闂侀潧妫旀径鐒漣p_if闂佹寧绋戦¨鈧紒杈╂箷un_batch 闂佸憡鐟禍锝夘敋娴兼潙绠ョ憸鎴︺€侀幋锔芥櫖闁革富妾盨S/FAIL/SKIP闂佹寧绋戦惉鑲╁垝闁垮鈻旂€广儱顦版顖氼潡濞戞瑯鐒鹃柣鎴檮濞煎宕堕埡浣虹暰婵犫拃鍐ㄦ殻闁轰礁锕﹂幏鐘活敍閵堝洨顦梺鎸庣☉閼活垳绱炴繝鍌ゆ禆闁挎繂妫涘Σ銊ヮ渻?stdout 婵?matrix.json/summary.md闂佹寧绋戦惌鍌炲焵椤戣棄浜鹃梺鍛婂灱濞咃綁鎮ュ鍫濈闁靛ě鍡涙祵 0 / 婵炲濮鹃濠勭博?FAIL 1闂佹寧绋掗惌鐖攑ort_task 闁诲海鏁搁崢褔宕?task.json闂佹寧绋戝顦弙e-editor adapter 闂佺厧顨庢禍婊勬叏閳哄懎鍌ㄧ紓浣姑粩瀛橆殽閻愯尙鍩ｆ俊缁㈠枤閹风姷鈧稒蓱椤牠鏌ㄥ☉姗嗘Ф闁?- src/bugfix_loop/uloop_probe.py闂佹寧绋戦悧濠囧蓟婵犲啯娅犻柣鎴濇川缁€鍡涙煥濞戞瑯鍔榣oop-probe adapter闂佹寧绋戦懟顖涙櫠閻樼數纾?status/version/focus-window闂佹寧绋戦悾鐪攎pile --force-recompile 闂?control-play-mode Play 闂?execute-dynamic-code 闂?finally Stop闂佹寧绋戦悧鍛箔婢舵劕绾ч柍?Unity闂佹寧绋戦¨鈧紒杈含閹叉挳鏁愰崱娆屽亾?[Tag] PASS/FAIL 闁荤偞绋戦張顒勫汲閻斿憡濯存繝濠傜墐閸嬫捇鍩€椤掑嫬绀勯柧蹇撴贡閸ㄦ娊鏌ㄥ☉娆忣殭tart() 閻庢鍠栭崐褰掝敆閻愬瓨濮滄い鏃€顑欓崵?ReadReport()闂?- src/bugfix_loop/adapters.py闂佹寧绋掗悺鈫橝ZY_TEST_ADAPTER_MODULES 闂?uloop-probe闂?- src/bugfix_loop/cli.py闂佹寧绋掗悺鐞ch / batch-export 闁诲孩绋掗崝鏇㈠箠閳╁啰顩烽柕鍫濈箳楠烆晥atch 闁哄鏅滈弻銊ッ?matrix.exit_code闂?- tests/test_batch.py闂佹寧绋戦悧濠囧蓟婵犲啯娅?10 婵＄偑鍊楀▍銏㈡濮樿埖鏅悗鐟扮┋ceptance/24-batch/闂佹寧绋戝鐧畉rix.json + README闂佹寧绋戦ˇ顓㈠焵?闁诲骸婀遍崑鐐电矈閹绢喗鏅柛锔芥I闂佹寧绋戦¨鈧紒杈╂珰atch exit 1闂佹寧绋戦悾鐪攗nts PASS=1 FAIL=1 SKIP=1闂佹寧绋戦鎶瞞mary.md 婵?artifacts 闂佽В鍋撻柣锝呮湰绾炬悂鏌ㄥ☉娆戠厰atch-export 闂佹眹鍨婚崰鎰板垂?task.json闂佹寧绋掔粙鎴犳暜椤愶絿顩烽柟鎯х摠閻庮喖霉閻樺搫鐓愭繝鈧銏犵哗妤犵偛绨遍崑?闂佺硶鏅炲▍锝夊吹鎼淬劍鏅慨婵嗗犯thon 闂佺绻堥崝鎴﹀闯?321 tests OK闂? skip闂佹寧绋戦ˇ顓㈠焵?闂佸憡鐟崹鐢告儊婢跺顕辨い蹇撳閻忔煡鏌熺拠鈥虫珯缂?
  14: 1. batch 缂傚倷鐒︾换鈧紒妤€顦扮粚閬嶎敊閼恒儲姣夐梺鐑╂櫓閸犳鎮ラ敐鍡欘浄闁规儳纾銊╂煙鐎涙澧遍柡浣规崌楠炲骞囬鈧径瀣枖濞撴艾锕﹂獮銏⑩偓娈垮枛閸婃悂鎮ラ崼鏇熷仢妞ゆ牗鍑归弳鏃堟⒑閹稿海鎳嗘い鏇樺€涚粻娑㈠川濞ｎ兘鍋?FAIL 闂佸吋婢橀惌鍌氼焽?SKIP闂?2. matrix 闂佸搫绋勭换婵嬫偘濞嗘挸绠柟鐑樻⒒閸楁粓姊洪幓鎺斝㈡い?闂傚倸鐗忛崑鐐垫兜?id闂侀潧妫旈懗鍫曞煘?cmd闂侀潧妫旀潏娓媘eout<1闂侀潧妫旀径鐒漣p_if 闂?bool闂?3. 闂備緡鍋€閸嬫捇鏌涢幋锝嗩仩闁绘牗绮嶇粙澶嬫償閿濆洦灏濋梺鍝勵儐缁牏绮╅幘顔藉殜閺夊牆澧界粈鍕煕韫囧濡块悹?0 / 婵炲濮鹃濠勭博?FAIL 闂?0闂佹寧绋戦¨鈧紒杈╂处KIP 婵炴垶鎸哥粔鐤杺闂佸憡鐟﹂崹鐢稿Φ閹寸姵瀚婚柕澶涚岛閸?4. export_task 闁?uloop-probe 缂?live-editor adapter 婵炴垶鎸哥粔瀵告闁秴绀冩繛鍡楃箰瀵?task.adapter闂佹寧绋戦惌鍌涘閳哄懎绀傜€广儱鐗忕粻濠氭煕?verify 闂傚倸鎳忓濠氣€栭崶顒€绀堟い鏍ㄧ⊕閹烽亶鏌?5. uloop-probe闂佹寧绋掑銊ф椤忓懏缍囬柟瀛樼箖閻濄倝鏌￠崼顐＄盎婵ǜ鍔庣槐鎺楊敂閸曨厾鐣辨俊鐐€楃划顖涙叏韫囨稑鐭楁い鏍ㄧ⊕閹瑥霉閿濆棛鐭掗柡浣革功閹风娀顢涢妶鍥ц€縎top 闂婎偄娲ら幊姗€濡磋箛娑樻嵍?finally闂佹寧绋掗惌瀛碼g] FAIL 闂佸憡甯囬崐妤冣偓娑掓櫊閺佸秴鈽夊Ο鑲╋紳濠?ReadReport 濠殿喗绻愮徊鍧楀灳濡粯濮滄い鏃€顑欓崵鍕煏?闁哄鐗婇幐鎼佸吹椤撱垺鏅慨婵嗙矝RDICT: go | adjust | no-go闂佹寧绋掗懗瀛禨T_FIX闂佹寧绋戝姝﹍e:line + 闂佸憡鐟崹鐢告儊婢跺顕辨い蹇撳閻忔煡鏌熺拠鈥虫珯缂? OPTIONAL / NOTES闂?
  15: 
  16: codex
  17: 闂佺懓鐡ㄩ崹宕囨娴煎瓨鍎庨悗娑櫭径宥嗕繆椤愮喎浜鹃梺鍝勮閸庤鲸瀵奸幇顓熷婵犲﹤鍟梾妯衡槈閹垮啫骞樻繛?diff闂侀潧妫旈懗璺好规径鎰闁告劘灏欓弶浠嬫煟濠婂嫭绶查柟?acceptance 闂佸搫绉峰〒鍦閵夆晜鏅繛鎴炵懃閻﹁崵绱撴担鍦噧闁搞値鍙冮幆鍐礋椤愩倕鏁ょ紓浣瑰劤閵囨绮径鎰厒鐎广儱鐗忛悰鎾寸箾閺夋埈鍎撻柣锔诲灦閺佸秶浠﹂挊澶嬮敪闂佺顑嗗畝绋款焽閵堝绠戝ù锝呭閸氣偓闂佸搫琚崕閬嶆嚐閻斿吋鍋ㄩ柕濞垮劚鐠佹煡鎮楃憴鍕叝缂傚秴鎳橀幆鍐礋椤曞懏鏂€闂佸憡鐟ラ崲鏌ュ垂椤忓牆绀勯柧蹇撴贡濞夈垽鎮规担閫涜埅闁?exec
  18: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short; git diff -- src/bugfix_loop/batch.py src/bugfix_loop/uloop_probe.py src/bugfix_loop/adapters.py src/bugfix_loop/cli.py tests/test_batch.py acceptance/24-batch/matrix.json acceptance/24-batch/README.md; rg --files src/bugfix_loop tests acceptance/24-batch' in E:\_Proj\LangGraphProj\bugfix-loop
  19:  succeeded in 243ms:
  20:  M src/bugfix_loop/adapters.py
  21:  M src/bugfix_loop/cli.py
  22: ?? acceptance/24-batch/
  23: ?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md
  24: ?? src/bugfix_loop/batch.py
  25: ?? src/bugfix_loop/uloop_probe.py
  26: ?? tests/test_batch.py
  27: diff --git a/src/bugfix_loop/adapters.py b/src/bugfix_loop/adapters.py
  28: index 262ccaa..3e91703 100644
  29: --- a/src/bugfix_loop/adapters.py
  30: +++ b/src/bugfix_loop/adapters.py
  31: @@ -39,7 +39,10 @@ _ADAPTERS: dict[str, TestAdapter] = {}
  32:  
  33:  #: Adapters whose module registers itself on import (keeps optional
  34:  #: dependencies out of the core import path).
  35: -_LAZY_TEST_ADAPTER_MODULES = {"wechat-devtools": "bugfix_loop.wechat"}
  36: +_LAZY_TEST_ADAPTER_MODULES = {
  37: +    "wechat-devtools": "bugfix_loop.wechat",
  38: +    "uloop-probe": "bugfix_loop.uloop_probe",
  39: +}
  40:  
  41:  
  42:  def register_test_adapter(name: str, adapter: TestAdapter) -> None:
  43: diff --git a/src/bugfix_loop/cli.py b/src/bugfix_loop/cli.py
  44: index 6c504fe..d56e993 100644
  45: --- a/src/bugfix_loop/cli.py
  46: +++ b/src/bugfix_loop/cli.py
  47: @@ -13,6 +13,7 @@ import sys
  48:  from pathlib import Path
  49:  
  50:  from . import __version__, runtime
  51: +from .batch import BatchMatrix, export_task, run_batch
  52:  from .runner import apply as apply_thread
  53:  from .runner import inspect as inspect_thread
  54:  from .runner import resume as resume_thread
  55: @@ -84,6 +85,17 @@ def build_parser() -> argparse.ArgumentParser:
  56:          "--revert", action="store_true", help="restore the repo from the backup manifest"
  57:      )
  58:  
  59: +    batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
  60: +    batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
  61: +    batch.add_argument("--out", metavar="DIR", help="output directory (default: <home>/.bugfix-loop/batches/<batch_id>)")
  62: +
  63: +    batch_export = sub.add_parser(
  64: +        "batch-export", help="export one batch entry as a bugfix-loop run task.json"
  65: +    )
  66: +    batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
  67: +    batch_export.add_argument("--entry", required=True, help="entry id")
  68: +    batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
  69: +
  70:      sub.add_parser("engine", help="print the active graph engine")
  71:  
  72:      return parser
  73: @@ -92,6 +104,7 @@ def build_parser() -> argparse.ArgumentParser:
  74:  def main(argv=None) -> int:
  75:      parser = build_parser()
  76:      args = parser.parse_args(argv)
  77: +    exit_code = 0
  78:      try:
  79:          if args.command == "run":
  80:              if args.max_attempts is not None and args.max_attempts < 1:
  81: @@ -122,6 +135,16 @@ def main(argv=None) -> int:
  82:                  revert=args.revert,
  83:              )
  84:              _emit(result)
  85: +        elif args.command == "batch":
  86: +            matrix = BatchMatrix.from_file(args.matrix)
  87: +            out = Path(args.out) if args.out else Path(args.home) / ".bugfix-loop" / "batches" / matrix.batch_id
  88: +            result = run_batch(matrix, out_dir=out)
  89: +            _emit(result)
  90: +            exit_code = result["exit_code"]
  91: +        elif args.command == "batch-export":
  92: +            data = json.loads(Path(args.result).read_text(encoding="utf-8"))
  93: +            task = export_task(data, args.entry, out_path=args.out)
  94: +            _emit({"task": str(Path(args.out)), "task_id": task["task_id"]})
  95:          elif args.command == "engine":
  96:              _emit({"engine": runtime.resolve_engine()})
  97:      except (OSError, ValueError, RuntimeError, KeyError) as exc:
  98: @@ -130,4 +153,4 @@ def main(argv=None) -> int:
  99:      except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
 100:          print(f"bugfix-loop: error: {exc}", file=sys.stderr)
 101:          return 1
 102: -    return 0
 103: +    return exit_code
 104: acceptance/24-batch\README.md
 105: acceptance/24-batch\matrix.json
 106: src/bugfix_loop\__main__.py
 107: src/bugfix_loop\__init__.py
 108: src/bugfix_loop\wechat.py
 109: src/bugfix_loop\uloop_probe.py
 110: src/bugfix_loop\uloop.py
 111: src/bugfix_loop\tool_agent.py
 112: src/bugfix_loop\tools.py
 113: src/bugfix_loop\task.py
 114: src/bugfix_loop\state.py
 115: src/bugfix_loop\runtime.py
 116: src/bugfix_loop\runner.py
 117: src/bugfix_loop\probe.py
 118: src/bugfix_loop\opencode_config.py
 119: src/bugfix_loop\nodes.py
 120: src/bugfix_loop\llm.py
 121: src/bugfix_loop\graph.py
 122: src/bugfix_loop\dap.py
 123: src/bugfix_loop\cli.py
 124: src/bugfix_loop\cdp.py
 125: src/bugfix_loop\batch.py
 126: src/bugfix_loop\adapters.py
 127: tests\test_cdp.py
 128: tests\test_wechat.py
 129: tests\test_bugfix_loop.py
 130: tests\test_verification_integrity.py
 131: tests\test_batch.py
 132: tests\test_uloop.py
 133: tests\fake_playwright.py
 134: tests\test_tool_agent.py
 135: tests\test_task_spec.py
 136: tests\test_shared_board.py
 137: tests\test_probe.py
 138: tests\test_patch_apply.py
 139: tests\test_opencode_config.py
 140: tests\test_adapters.py
 141: tests\test_engine_parity.py
 142: tests\fake_unity.py
 143: tests\fake_dap_adapter.py
 144: tests\fake_hdc.py
 145: tests\fake_uloop.py
 146: tests\fake_adb.py
 147: tests\fake_godot.py
 148: 
 149: exec
 150: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/uloop_probe.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 151: exec
 152: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/batch.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 153: exec
 154: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'tests/test_batch.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 155: exec
 156: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 157: exec
 158: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/uloop.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 159: exec
 160: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/adapters.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 161: exec
 162: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'acceptance/24-batch/matrix.json' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 163: exec
 164: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/cli.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 165: exec
 166: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'acceptance/24-batch/README.md' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 167:  succeeded in 229ms:
 168:    1: """Read-only uloop probe execution for batch mode (#32).
 169:    2: 
 170:    3: Unlike every other test adapter, ``uloop-probe`` is *never* used inside
 171:    4: verify's isolated sandbox: it drives the live Unity Editor through uloop and
 172:    5: parses PASS/FAIL verdicts from the probe's Result text.
 173:    6: """
 174:    7: 
 175:    8: from __future__ import annotations
 176:    9: 
 177:   10: import re
 178:   11: import time
 179:   12: 
 180:   13: from .adapters import register_test_adapter
 181:   14: from .tools import DEFAULT_TIMEOUT
 182:   15: 
 183:   16: #: One verdict per line: "[Tag] PASS", "[Tag] FAIL", "PASS", "FAIL".
 184:   17: _VERDICT_RE = re.compile(r"^\s*(?:\[[^\]]+\]\s*)?(PASS|FAIL)\b", re.M)
 185:   18: 
 186:   19: 
 187:   20: def parse_probe_result(text: str) -> tuple[int, int, int]:
 188:   21:     """Return ``(fail, pass, total)`` counts from probe output."""
 189:   22:     verdicts = _VERDICT_RE.findall(str(text or ""))
 190:   23:     return (
 191:   24:         verdicts.count("FAIL"),
 192:   25:         verdicts.count("PASS"),
 193:   26:         len(verdicts),
 194:   27:     )
 195:   28: 
 196:   29: 
 197:   30: def _result_text(data: dict) -> str:
 198:   31:     for key in ("Result", "result", "Output", "output", "Message", "message"):
 199:   32:         value = data.get(key)
 200:   33:         if isinstance(value, str):
 201:   34:             return value
 202:   35:     return ""
 203:   36: 
 204:   37: 
 205:   38: def uloop_probe_adapter(
 206:   39:     cmd: str,
 207:   40:     *,
 208:   41:     cwd: str,
 209:   42:     timeout: int = DEFAULT_TIMEOUT,
 210:   43:     max_output: int | None = 20_000,
 211:   44:     client_factory=None,
 212:   45:     poll_interval: float = 1.0,
 213:   46: ):
 214:   47:     """Run a dynamic-code probe against the live Unity editor (read-only).
 215:   48: 
 216:   49:     ``cmd`` is the C# expression to execute (e.g. ``FooProbe.Run()`` or
 217:   50:     ``FooProbe.Start()``).  For asynchronous ``Start()`` probes the adapter
 218:   51:     waits and calls ``ReadReport()`` until a verdict appears.  A missing or
 219:   52:     unready editor is a loud ``UloopError``, never a silent skip.
 220:   53:     """
 221:   54:     from .uloop import UloopClient, UloopError
 222:   55: 
 223:   56:     factory = client_factory or (
 224:   57:         lambda project_path, timeout: UloopClient(project_path=project_path, timeout=timeout)
 225:   58:     )
 226:   59:     client = factory(project_path=cwd or None, timeout=timeout)
 227:   60:     status = client.status()
 228:   61:     if status.get("Ready") is not True:
 229:   62:         raise UloopError(
 230:   63:             "Unity editor is not ready for uloop-probe "
 231:   64:             f"(status={status}); open the project in Unity and enable uloop first"
 232:   65:         )
 233:   66:     try:
 234:   67:         client.run("version")
 235:   68:     except UloopError:
 236:   69:         pass  # version is informational only
 237:   70:     try:
 238:   71:         client.run("focus-window")
 239:   72:     except UloopError:
 240:   73:         pass  # best-effort focus recovery (Run In Background discipline)
 241:   74:     client.run("compile", "--force-recompile")
 242:   75:     client.run("control-play-mode", "--action", "Play")
 243:   76: 
 244:   77:     deadline = time.monotonic() + timeout
 245:   78:     texts: list[str] = []
 246:   79:     try:
 247:   80:         first = client.run("execute-dynamic-code", cmd)
 248:   81:         texts.append(_result_text(first) or str(first))
 249:   82:         if "Start(" in cmd:
 250:   83:             # Async probe: poll ReadReport() until a verdict line appears.
 251:   84:             while time.monotonic() < deadline:
 252:   85:                 fail, _passed, total = parse_probe_result("\n".join(texts))
 253:   86:                 if total and fail:
 254:   87:                     break
 255:   88:                 report = client.run("execute-dynamic-code", "ReadReport()")
 256:   89:                 text = _result_text(report) or str(report)
 257:   90:                 if text and (not texts or text != texts[-1]):
 258:   91:                     texts.append(text)
 259:   92:                 if _VERDICT_RE.search(text):
 260:   93:                     break
 261:   94:                 time.sleep(poll_interval)
 262:   95:         else:
 263:   96:             fail, _passed, total = parse_probe_result("\n".join(texts))
 264:   97:             if total == 0:
 265:   98:                 texts.append("no probe verdict found (expected PASS/FAIL lines)")
 266:   99:     finally:
 267:  100:         # Stop Play mode; never kill the Unity process.
 268:  101:         try:
 269:  102:             client.run("control-play-mode", "--action", "Stop")
 270:  103:         except UloopError:
 271:  104:             pass
 272:  105: 
 273:  106:     output = "\n".join(texts)
 274:  107:     if max_output is not None:
 275:  108:         output = output[-max_output:]
 276:  109:     fail, _passed, total = parse_probe_result(output)
 277:  110:     exit_code = fail if fail else (0 if total else 1)
 278:  111:     return exit_code, output
 279:  112: 
 280:  113: 
 281:  114: register_test_adapter("uloop-probe", uloop_probe_adapter)
 282: 
 283:  succeeded in 225ms:
 284:    1: """Read-only batch regression mode (#32).
 285:    2: 
 286:    3: ``batch --matrix`` executes a list of CLI commands / probes and writes a
 287:    4: PASS/FAIL/SKIP matrix plus per-entry evidence.  It never generates patches and
 288:    5: never modifies the target repository.  A FAIL entry can be exported as a
 289:    6: ``task.json`` for ``bugfix-loop run``.
 290:    7: """
 291:    8: 
 292:    9: from __future__ import annotations
 293:   10: 
 294:   11: import json
 295:   12: import re
 296:   13: from dataclasses import dataclass
 297:   14: from pathlib import Path
 298:   15: from typing import Callable
 299:   16: 
 300:   17: from .adapters import get_test_adapter
 301:   18: from .tools import DEFAULT_TIMEOUT, archive_artifact
 302:   19: 
 303:   20: _SAFE_ID = re.compile(r"^[A-Za-z0-9._-]+$")
 304:   21: 
 305:   22: 
 306:   23: @dataclass(frozen=True)
 307:   24: class BatchEntry:
 308:   25:     id: str
 309:   26:     cmd: str
 310:   27:     adapter: str = "shell"
 311:   28:     cwd: str = ""
 312:   29:     timeout: int | None = None
 313:   30:     bug: str = ""
 314:   31:     logs: str = ""
 315:   32:     skip_if: bool = False
 316:   33: 
 317:   34:     def to_dict(self) -> dict:
 318:   35:         return {
 319:   36:             "id": self.id,
 320:   37:             "cmd": self.cmd,
 321:   38:             "adapter": self.adapter,
 322:   39:             "cwd": self.cwd,
 323:   40:             "timeout": self.timeout,
 324:   41:             "bug": self.bug,
 325:   42:             "logs": self.logs,
 326:   43:             "skip_if": self.skip_if,
 327:   44:         }
 328:   45: 
 329:   46: 
 330:   47: @dataclass(frozen=True)
 331:   48: class BatchMatrix:
 332:   49:     batch_id: str
 333:   50:     repo: str
 334:   51:     entries: tuple[BatchEntry, ...]
 335:   52: 
 336:   53:     @classmethod
 337:   54:     def from_dict(cls, data: object) -> "BatchMatrix":
 338:   55:         if not isinstance(data, dict):
 339:   56:             raise ValueError("batch matrix must be a JSON object")
 340:   57:         batch_id = data.get("batch_id")
 341:   58:         repo = data.get("repo") or "."
 342:   59:         raw_entries = data.get("entries")
 343:   60:         if not isinstance(batch_id, str) or not batch_id.strip():
 344:   61:             raise ValueError("batch_id must be a non-empty string")
 345:   62:         if not isinstance(repo, str) or not repo.strip():
 346:   63:             raise ValueError("repo must be a non-empty string")
 347:   64:         if not isinstance(raw_entries, list) or not raw_entries:
 348:   65:             raise ValueError("entries must be a non-empty list")
 349:   66:         entries: list[BatchEntry] = []
 350:   67:         seen: set[str] = set()
 351:   68:         for item in raw_entries:
 352:   69:             if not isinstance(item, dict):
 353:   70:                 raise ValueError("each entry must be an object")
 354:   71:             entry_id = item.get("id")
 355:   72:             cmd = item.get("cmd")
 356:   73:             if not isinstance(entry_id, str) or not _SAFE_ID.fullmatch(entry_id):
 357:   74:                 raise ValueError(f"invalid entry id: {entry_id!r}")
 358:   75:             if entry_id in seen:
 359:   76:                 raise ValueError(f"duplicate entry id: {entry_id!r}")
 360:   77:             seen.add(entry_id)
 361:   78:             if not isinstance(cmd, str) or not cmd.strip():
 362:   79:                 raise ValueError(f"entry {entry_id!r}: cmd must be a non-empty string")
 363:   80:             adapter = item.get("adapter", "shell")
 364:   81:             if not isinstance(adapter, str) or not adapter.strip():
 365:   82:                 raise ValueError(f"entry {entry_id!r}: adapter must be a string")
 366:   83:             timeout = item.get("timeout")
 367:   84:             if timeout is not None and (
 368:   85:                 isinstance(timeout, bool) or not isinstance(timeout, int) or timeout < 1
 369:   86:             ):
 370:   87:                 raise ValueError(f"entry {entry_id!r}: timeout must be an int >= 1")
 371:   88:             cwd = item.get("cwd", "")
 372:   89:             for field_name in ("cwd", "bug", "logs"):
 373:   90:                 if item.get(field_name) is not None and not isinstance(item[field_name], str):
 374:   91:                     raise ValueError(f"entry {entry_id!r}: {field_name} must be a string")
 375:   92:             skip_if = item.get("skip_if", False)
 376:   93:             if not isinstance(skip_if, bool):
 377:   94:                 raise ValueError(f"entry {entry_id!r}: skip_if must be a bool")
 378:   95:             entries.append(
 379:   96:                 BatchEntry(
 380:   97:                     id=entry_id,
 381:   98:                     cmd=cmd,
 382:   99:                     adapter=adapter.strip(),
 383:  100:                     cwd=cwd or "",
 384:  101:                     timeout=timeout,
 385:  102:                     bug=item.get("bug") or "",
 386:  103:                     logs=item.get("logs") or "",
 387:  104:                     skip_if=skip_if,
 388:  105:                 )
 389:  106:             )
 390:  107:         return cls(batch_id=batch_id.strip(), repo=repo.strip(), entries=tuple(entries))
 391:  108: 
 392:  109:     @classmethod
 393:  110:     def from_file(cls, path: str | Path) -> "BatchMatrix":
 394:  111:         return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))
 395:  112: 
 396:  113: 
 397:  114: def _markdown_summary(result: dict) -> str:
 398:  115:     lines = [
 399:  116:         f"# Batch report: {result['batch_id']}",
 400:  117:         "",
 401:  118:         f"- repo: {result['repo']}",
 402:  119:         f"- PASS: {result['counts']['PASS']}  FAIL: {result['counts']['FAIL']}  "
 403:  120:         f"SKIP: {result['counts']['SKIP']}",
 404:  121:         "",
 405:  122:         "| id | status | adapter | evidence |",
 406:  123:         "|----|--------|---------|----------|",
 407:  124:     ]
 408:  125:     for item in result["results"]:
 409:  126:         lines.append(
 410:  127:             f"| {item['id']} | {item['status']} | {item['adapter']} | "
 411:  128:             f"{item.get('artifact') or '-'} |"
 412:  129:         )
 413:  130:     return "\n".join(lines) + "\n"
 414:  131: 
 415:  132: 
 416:  133: def run_batch(
 417:  134:     matrix: BatchMatrix,
 418:  135:     *,
 419:  136:     out_dir: str | Path,
 420:  137:     adapter_factory: Callable[[str], Callable] = get_test_adapter,
 421:  138: ) -> dict:
 422:  139:     """Run every entry read-only and write JSON + Markdown evidence."""
 423:  140:     out = Path(out_dir)
 424:  141:     out.mkdir(parents=True, exist_ok=True)
 425:  142:     counts = {"PASS": 0, "FAIL": 0, "SKIP": 0}
 426:  143:     results: list[dict] = []
 427:  144:     for entry in matrix.entries:
 428:  145:         row = {
 429:  146:             "id": entry.id,
 430:  147:             "cmd": entry.cmd,
 431:  148:             "adapter": entry.adapter,
 432:  149:             "cwd": entry.cwd or matrix.repo,
 433:  150:             "status": "SKIP",
 434:  151:             "exit": None,
 435:  152:             "output": "",
 436:  153:             "artifact": None,
 437:  154:             "bug": entry.bug,
 438:  155:             "logs": entry.logs,
 439:  156:         }
 440:  157:         if entry.skip_if:
 441:  158:             row["output"] = "skipped by explicit skip_if"
 442:  159:         else:
 443:  160:             try:
 444:  161:                 adapter = adapter_factory(entry.adapter)
 445:  162:                 code, output = adapter(
 446:  163:                     entry.cmd,
 447:  164:                     cwd=row["cwd"],
 448:  165:                     timeout=entry.timeout or DEFAULT_TIMEOUT,
 449:  166:                     max_output=None,
 450:  167:                 )
 451:  168:                 row["exit"] = code
 452:  169:                 row["output"] = str(output or "")
 453:  170:                 row["status"] = "PASS" if code == 0 else "FAIL"
 454:  171:             except Exception as exc:  # noqa: BLE001 - never silently skip a broken env
 455:  172:                 row["status"] = "FAIL"
 456:  173:                 row["exit"] = 1
 457:  174:                 row["output"] = f"{type(exc).__name__}: {exc}"
 458:  175:         artifact = archive_artifact(out, f"{entry.id}.log", row["output"])
 459:  176:         row["artifact"] = artifact["path"]
 460:  177:         counts[row["status"]] += 1
 461:  178:         results.append(row)
 462:  179:     payload = {
 463:  180:         "batch_id": matrix.batch_id,
 464:  181:         "repo": matrix.repo,
 465:  182:         "counts": counts,
 466:  183:         "exit_code": 1 if counts["FAIL"] else 0,
 467:  184:         "results": results,
 468:  185:     }
 469:  186:     (out / "matrix.json").write_text(
 470:  187:         json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
 471:  188:     )
 472:  189:     (out / "summary.md").write_text(_markdown_summary(payload), encoding="utf-8")
 473:  190:     return payload
 474:  191: 
 475:  192: 
 476:  193: #: Adapters safe to run inside verify's isolated sandbox (no live editor).
 477:  194: _SANDBOX_SAFE_ADAPTERS = frozenset({"shell", "godot-headless", "playwright", "unity-batchmode"})
 478:  195: 
 479:  196: 
 480:  197: def export_task(matrix_result: dict, entry_id: str, *, out_path: str | Path) -> dict:
 481:  198:     """Turn one FAIL/PASS entry into a ``bugfix-loop run`` task file."""
 482:  199:     matches = [row for row in matrix_result.get("results", []) if row["id"] == entry_id]
 483:  200:     if not matches:
 484:  201:         raise ValueError(f"entry {entry_id!r} not found in batch result")
 485:  202:     row = matches[0]
 486:  203:     if row["status"] == "SKIP":
 487:  204:         raise ValueError(f"entry {entry_id!r} was skipped, nothing to export")
 488:  205:     adapter = row.get("adapter") or "shell"
 489:  206:     bug = row.get("bug") or f"batch entry {entry_id} failed (status={row['status']})"
 490:  207:     if adapter not in _SANDBOX_SAFE_ADAPTERS:
 491:  208:         bug += (
 492:  209:             f"\n[batch] original adapter={adapter!r} requires a live editor "
 493:  210:             "and is not used inside verify's isolated sandbox; "
 494:  211:             f"original command: {row['cmd']}"
 495:  212:         )
 496:  213:     logs = row.get("logs") or str(row.get("output") or "")[-2000:]
 497:  214:     task = {
 498:  215:         "task_id": f"{matrix_result['batch_id']}-{entry_id}",
 499:  216:         "repo": matrix_result["repo"],
 500:  217:         "bug": bug,
 501:  218:         "logs": logs,
 502:  219:         "test_cmd": row["cmd"],
 503:  220:         "allow_write": False,
 504:  221:     }
 505:  222:     if adapter in _SANDBOX_SAFE_ADAPTERS and adapter != "shell":
 506:  223:         task["adapter"] = adapter
 507:  224:     path = Path(out_path)
 508:  225:     path.parent.mkdir(parents=True, exist_ok=True)
 509:  226:     path.write_text(json.dumps(task, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
 510:  227:     return task
 511: 
 512:  succeeded in 241ms:
 513:    1: """#32: read-only batch matrix and uloop-probe adapter."""
 514:    2: 
 515:    3: from __future__ import annotations
 516:    4: 
 517:    5: import json
 518:    6: import os
 519:    7: import sys
 520:    8: import tempfile
 521:    9: import unittest
 522:   10: from pathlib import Path
 523:   11: from unittest import mock
 524:   12: 
 525:   13: sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
 526:   14: 
 527:   15: from bugfix_loop import batch as batch_mod  # noqa: E402
 528:   16: from bugfix_loop import cli  # noqa: E402
 529:   17: from bugfix_loop import uloop_probe  # noqa: E402
 530:   18: from bugfix_loop.runner import load_task  # noqa: E402
 531:   19: 
 532:   20: 
 533:   21: class BatchMatrixTests(unittest.TestCase):
 534:   22:     def test_validates_entries(self):
 535:   23:         for bad in (
 536:   24:             {},
 537:   25:             {"batch_id": "b", "entries": []},
 538:   26:             {"batch_id": "b", "entries": [{"id": "../evil", "cmd": "x"}]},
 539:   27:             {"batch_id": "b", "entries": [{"id": "a", "cmd": "x"}, {"id": "a", "cmd": "y"}]},
 540:   28:             {"batch_id": "b", "entries": [{"id": "a", "cmd": ""}]},
 541:   29:             {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "timeout": 0}]},
 542:   30:             {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "skip_if": "yes"}]},
 543:   31:         ):
 544:   32:             with self.subTest(bad=bad):
 545:   33:                 with self.assertRaises(ValueError):
 546:   34:                     batch_mod.BatchMatrix.from_dict(bad)
 547:   35: 
 548:   36:     def test_run_batch_results_and_evidence(self):
 549:   37:         with tempfile.TemporaryDirectory() as tmp:
 550:   38:             out = Path(tmp) / "out"
 551:   39:             matrix = batch_mod.BatchMatrix.from_dict(
 552:   40:                 {
 553:   41:                     "batch_id": "demo",
 554:   42:                     "repo": tmp,
 555:   43:                     "entries": [
 556:   44:                         {"id": "ok", "cmd": "echo hi"},
 557:   45:                         {"id": "bad", "cmd": "exit 3"},
 558:   46:                         {"id": "skip", "cmd": "echo never", "skip_if": True},
 559:   47:                     ],
 560:   48:                 }
 561:   49:             )
 562:   50:             result = batch_mod.run_batch(matrix, out_dir=out)
 563:   51:             self.assertEqual(result["counts"], {"PASS": 1, "FAIL": 1, "SKIP": 1})
 564:   52:             self.assertEqual(result["exit_code"], 1)
 565:   53:             self.assertTrue((out / "matrix.json").is_file())
 566:   54:             self.assertTrue((out / "summary.md").is_file())
 567:   55:             by_id = {row["id"]: row for row in result["results"]}
 568:   56:             self.assertEqual(by_id["ok"]["status"], "PASS")
 569:   57:             self.assertEqual(by_id["bad"]["exit"], 3)
 570:   58:             self.assertEqual(by_id["skip"]["output"], "skipped by explicit skip_if")
 571:   59:             for row in result["results"]:
 572:   60:                 self.assertTrue(Path(row["artifact"]).is_file())
 573:   61: 
 574:   62:     def test_all_green_exit_code_is_zero(self):
 575:   63:         with tempfile.TemporaryDirectory() as tmp:
 576:   64:             matrix = batch_mod.BatchMatrix.from_dict(
 577:   65:                 {"batch_id": "green", "repo": tmp, "entries": [{"id": "ok", "cmd": "echo ok"}]}
 578:   66:             )
 579:   67:             result = batch_mod.run_batch(matrix, out_dir=Path(tmp) / "out")
 580:   68:             self.assertEqual(result["exit_code"], 0)
 581:   69: 
 582:   70:     def test_export_task_from_failed_entry(self):
 583:   71:         with tempfile.TemporaryDirectory() as tmp:
 584:   72:             out = Path(tmp) / "out"
 585:   73:             matrix = batch_mod.BatchMatrix.from_dict(
 586:   74:                 {
 587:   75:                     "batch_id": "b",
 588:   76:                     "repo": tmp,
 589:   77:                     "entries": [
 590:   78:                         {"id": "bad", "cmd": "exit 2", "bug": "custom bug", "logs": "custom log"},
 591:   79:                         {"id": "skip", "cmd": "echo no", "skip_if": True},
 592:   80:                     ],
 593:   81:                 }
 594:   82:             )
 595:   83:             result = batch_mod.run_batch(matrix, out_dir=out)
 596:   84:             task_path = Path(tmp) / "exported.json"
 597:   85:             task = batch_mod.export_task(result, "bad", out_path=task_path)
 598:   86:             self.assertEqual(task["test_cmd"], "exit 2")
 599:   87:             self.assertEqual(task["bug"], "custom bug")
 600:   88:             self.assertEqual(task["logs"], "custom log")
 601:   89:             loaded = load_task(task_path)
 602:   90:             self.assertEqual(loaded["test_cmd"], "exit 2")
 603:   91:             with self.assertRaises(ValueError):
 604:   92:                 batch_mod.export_task(result, "skip", out_path=task_path)
 605:   93: 
 606:   94:     def test_export_task_from_live_editor_adapter_is_safe(self):
 607:   95:         result = {
 608:   96:             "batch_id": "unity",
 609:   97:             "repo": "E:/proj",
 610:   98:             "results": [
 611:   99:                 {
 612:  100:                     "id": "p1",
 613:  101:                     "status": "FAIL",
 614:  102:                     "adapter": "uloop-probe",
 615:  103:                     "cmd": "FooProbe.Run()",
 616:  104:                     "output": "[FooProbe] FAIL",
 617:  105:                 }
 618:  106:             ],
 619:  107:         }
 620:  108:         with tempfile.TemporaryDirectory() as tmp:
 621:  109:             path = Path(tmp) / "task.json"
 622:  110:             task = batch_mod.export_task(result, "p1", out_path=path)
 623:  111:         self.assertNotIn("adapter", task)  # uloop-probe must not enter verify's sandbox
 624:  112:         self.assertIn("uloop-probe", task["bug"])
 625:  113: 
 626:  114: 
 627:  115: class FakeUloopClient:
 628:  116:     def __init__(self, *, project_path, timeout):
 629:  117:         self.project_path = project_path
 630:  118:         self.calls = []
 631:  119:         self.ready = True
 632:  120:         self.reports = []
 633:  121: 
 634:  122:     def status(self):
 635:  123:         self.calls.append("status")
 636:  124:         return {"Ready": self.ready}
 637:  125: 
 638:  126:     def run(self, *args):
 639:  127:         self.calls.append(" ".join(args))
 640:  128:         if "version" in args:
 641:  129:             return {"Version": "3.23.0"}
 642:  130:         if "focus-window" in args:
 643:  131:             return {"Success": True}
 644:  132:         if "compile" in args:
 645:  133:             return {"Success": True}
 646:  134:         if "control-play-mode" in args:
 647:  135:             return {"Success": True}
 648:  136:         if "execute-dynamic-code" in args:
 649:  137:             code = args[-1]
 650:  138:             if code == "ReadReport()" and self.reports:
 651:  139:                 return {"Result": self.reports.pop(0)}
 652:  140:             return {"Result": "[FooProbe] PASS"}
 653:  141:         raise AssertionError(f"unexpected uloop call: {args}")
 654:  142: 
 655:  143: 
 656:  144: class UloopProbeTests(unittest.TestCase):
 657:  145:     def test_parse_probe_result(self):
 658:  146:         text = "[A] PASS\n[B] FAIL\nFAIL: bad\nPASS\n"
 659:  147:         self.assertEqual(uloop_probe.parse_probe_result(text), (2, 2, 4))
 660:  148:         self.assertEqual(uloop_probe.parse_probe_result("no verdicts"), (0, 0, 0))
 661:  149: 
 662:  150:     def test_sync_probe_lifecycle(self):
 663:  151:         clients = []
 664:  152: 
 665:  153:         def factory(*, project_path, timeout):
 666:  154:             client = FakeUloopClient(project_path=project_path, timeout=timeout)
 667:  155:             clients.append(client)
 668:  156:             return client
 669:  157: 
 670:  158:         code, output = uloop_probe.uloop_probe_adapter(
 671:  159:             "FooProbe.Run()", cwd="E:/proj", client_factory=factory, max_output=None
 672:  160:         )
 673:  161:         self.assertEqual(code, 0)
 674:  162:         self.assertIn("[FooProbe] PASS", output)
 675:  163:         calls = clients[0].calls
 676:  164:         self.assertIn("compile --force-recompile", calls)
 677:  165:         self.assertIn("control-play-mode --action Play", calls)
 678:  166:         self.assertIn("execute-dynamic-code FooProbe.Run()", calls)
 679:  167:         self.assertIn("control-play-mode --action Stop", calls)
 680:  168: 
 681:  169:     def test_async_probe_reads_report_and_counts_failures(self):
 682:  170:         client = FakeUloopClient(project_path="E:/proj", timeout=10)
 683:  171:         client.reports = ["[FooProbe] FAIL", "[FooProbe] PASS"]
 684:  172:         code, output = uloop_probe.uloop_probe_adapter(
 685:  173:             "FooProbe.Start()",
 686:  174:             cwd="E:/proj",
 687:  175:             client_factory=lambda **kw: client,
 688:  176:             poll_interval=0,
 689:  177:             max_output=None,
 690:  178:         )
 691:  179:         self.assertEqual(code, 1)
 692:  180:         self.assertIn("FAIL", output)
 693:  181:         self.assertTrue(any("ReadReport()" in call for call in client.calls))
 694:  182: 
 695:  183:     def test_unready_editor_fails_loudly(self):
 696:  184:         client = FakeUloopClient(project_path=None, timeout=10)
 697:  185:         client.ready = False
 698:  186:         with self.assertRaises(Exception) as ctx:
 699:  187:             uloop_probe.uloop_probe_adapter(
 700:  188:                 "FooProbe.Run()", cwd="", client_factory=lambda **kw: client
 701:  189:             )
 702:  190:         self.assertIn("not ready", str(ctx.exception))
 703:  191: 
 704:  192:     def test_cli_batch_and_export(self):
 705:  193:         import contextlib
 706:  194:         import io
 707:  195: 
 708:  196:         with tempfile.TemporaryDirectory() as tmp:
 709:  197:             root = Path(tmp)
 710:  198:             matrix = root / "matrix.json"
 711:  199:             matrix.write_text(
 712:  200:                 json.dumps(
 713:  201:                     {
 714:  202:                         "batch_id": "cli-demo",
 715:  203:                         "repo": str(root),
 716:  204:                         "entries": [{"id": "bad", "cmd": "exit 1"}],
 717:  205:                     }
 718:  206:                 ),
 719:  207:                 encoding="utf-8",
 720:  208:             )
 721:  209:             out = root / "out"
 722:  210:             stdout = io.StringIO()
 723:  211:             with contextlib.redirect_stdout(stdout):
 724:  212:                 code = cli.main(["--home", str(root), "batch", "--matrix", str(matrix), "--out", str(out)])
 725:  213:             self.assertEqual(code, 1)
 726:  214:             payload = json.loads(stdout.getvalue())
 727:  215:             self.assertEqual(payload["counts"]["FAIL"], 1)
 728:  216:             task_path = root / "task.json"
 729:  217:             with contextlib.redirect_stdout(io.StringIO()):
 730:  218:                 code = cli.main(
 731:  219:                     ["batch-export", "--result", str(out / "matrix.json"), "--entry", "bad", "--out", str(task_path)]
 732:  220:                 )
 733:  221:             self.assertEqual(code, 0)
 734:  222:             self.assertEqual(load_task(task_path)["test_cmd"], "exit 1")
 735:  223: 
 736:  224: 
 737:  225: if __name__ == "__main__":
 738:  226:     unittest.main()
 739: 

 succeeded in 255ms:
   1: """Test adapter registry.
   2: 
   3: A *test adapter* is the execution strategy for ``test_cmd`` / ``build_cmd``:
   4: the built-in ``shell`` adapter keeps the historical behaviour
   5: (``subprocess`` with ``shell=True``), and engine/browser/device adapters
   6: (registered by later iterations) can add preparation, cleanup or device
   7: locking around the same interface.
   8: 
   9: Adapter signature::
  10: 
  11:     adapter(cmd: str, *, cwd: str, timeout: int,
  12:             max_output: int | None = 20_000) -> tuple[int, str]
  13: 
  14: returning ``(exit_code, combined_output)`` exactly like
  15: :func:`bugfix_loop.tools.run_cmd`.  ``max_output=None`` asks for the full
  16: output (the verify node archives it and keeps only the tail in state).
  17: """
  18: 
  19: from __future__ import annotations
  20: 
  21: import hashlib
  22: import os
  23: import re
  24: import shlex
  25: import shutil
  26: import tempfile
  27: import threading
  28: import time
  29: import uuid
  30: import xml.etree.ElementTree as ET
  31: from pathlib import Path
  32: from typing import Callable
  33: 
  34: from .tools import DEFAULT_TIMEOUT, run_cmd
  35: 
  36: TestAdapter = Callable[..., "tuple[int, str]"]
  37: 
  38: _ADAPTERS: dict[str, TestAdapter] = {}
  39: 
  40: #: Adapters whose module registers itself on import (keeps optional
  41: #: dependencies out of the core import path).
  42: _LAZY_TEST_ADAPTER_MODULES = {
  43:     "wechat-devtools": "bugfix_loop.wechat",
  44:     "uloop-probe": "bugfix_loop.uloop_probe",
  45: }
  46: 
  47: 
  48: def register_test_adapter(name: str, adapter: TestAdapter) -> None:
  49:     """Register (or replace) an adapter under ``name``."""
  50:     if not isinstance(name, str) or not name.strip():
  51:         raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
  52:     if not callable(adapter):
  53:         raise ValueError(f"adapter {name!r} is not callable")
  54:     _ADAPTERS[name.strip()] = adapter
  55: 
  56: 
  57: def get_test_adapter(name: str) -> TestAdapter:
  58:     """Look up an adapter by name; unknown names raise ``ValueError``."""
  59:     try:
  60:         return _ADAPTERS[name]
  61:     except KeyError:
  62:         module_name = _LAZY_TEST_ADAPTER_MODULES.get(name)
  63:         if module_name:
  64:             import importlib
  65: 
  66:             try:
  67:                 importlib.import_module(module_name)  # registers itself
  68:             except ImportError:
  69:                 pass
  70:             if name in _ADAPTERS:
  71:                 return _ADAPTERS[name]
  72:         known = ", ".join(sorted(_ADAPTERS)) or "<none>"
  73:         raise ValueError(
  74:             f"unknown test adapter: {name!r} (registered: {known})"
  75:         ) from None
  76: 
  77: 
  78: def adapter_names() -> list[str]:
  79:     return sorted(_ADAPTERS)
  80: 
  81: 
  82: def run_shell_adapter(
  83:     cmd: str,
  84:     *,
  85:     cwd: str,
  86:     timeout: int = DEFAULT_TIMEOUT,
  87:     max_output: int | None = 20_000,
  88: ):
  89:     """The built-in adapter: plain shell execution (historical behaviour)."""
  90:     return run_cmd(cmd, cwd=cwd, timeout=timeout, max_output=max_output)
  91: 
  92: 
  93: register_test_adapter("shell", run_shell_adapter)
  94: 
  95: 
  96: # --------------------------------------------------------------------------- #
  97: # engine adapters
  98: # --------------------------------------------------------------------------- #
  99: #
 100: # An engine adapter resolves the toolchain entry point, guarantees the flags a
 101: # headless/CI run needs, and parses the machine-readable report afterwards.
 102: # The task's ``test_cmd`` stays the source of truth for *what* to run; the
 103: # adapter only normalises *how*.
 104: #
 105: # Note on the verification sandbox: these commands run against a throw-away
 106: # copy of the repo.  Editors that hold the real project open (Unity Play Mode,
 107: # Cocos preview) cannot be driven from that copy: their in-editor paths belong
 108: # to the debug probe / manual verification, not to verify's red-green proof.
 109: 
 110: #: Environment variables overriding each toolchain entry point.
 111: UNITY_ENV = "UNITY_EXE"
 112: GODOT_ENV = "GODOT_EXE"
 113: PLAYWRIGHT_ENV = "PLAYWRIGHT_CMD"
 114: 
 115: #: Leading executable token of a generic engine command (rewritten in place).
 116: _UNITY_TOKEN = re.compile(r'^\s*(?:"[^"]*Unity(?:\.exe)?"|\S*Unity(?:\.exe)?)\b', re.I)
 117: _GODOT_TOKEN = re.compile(r"^\s*godot4?\b", re.I)
 118: _PLAYWRIGHT_TOKEN = re.compile(r"^\s*(?:npx\s+)?playwright\b", re.I)
 119: 
 120: 
 121: def _resolve_tool(env_name: str, *candidates: str, hint: str) -> str:
 122:     override = os.environ.get(env_name, "").strip()
 123:     if override:
 124:         return override
 125:     for candidate in candidates:
 126:         found = shutil.which(candidate)
 127:         if found:
 128:             return found
 129:     raise ValueError(f"{hint} (or set {env_name})")
 130: 
 131: 
 132: def find_unity() -> str:
 133:     override = os.environ.get(UNITY_ENV, "").strip()
 134:     if override:
 135:         return override
 136:     hub = Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Unity" / "Hub" / "Editor"
 137:     editors = sorted(hub.glob("*/Editor/Unity.exe"), reverse=True) if hub.is_dir() else []
 138:     if editors:
 139:         return str(editors[0])
 140:     raise ValueError(
 141:         f"Unity editor not found: install it via Unity Hub or set {UNITY_ENV}"
 142:     )
 143: 
 144: 
 145: def _quote_executable(executable: str) -> str:
 146:     """Quote a bare path; leave an already-quoted command string untouched."""
 147:     return executable if '"' in executable else f'"{executable}"'
 148: 
 149: 
 150: def _rewrite_leading(cmd: str, pattern: re.Pattern, executable: str) -> str:
 151:     """Replace the generic leading token with the resolved executable."""
 152:     if pattern.match(cmd):
 153:         # A lambda replacement: a path like ``E:\_Proj`` would be parsed as
 154:         # a regex template (``bad escape \_``) if passed as a string.
 155:         replacement = _quote_executable(executable)
 156:         return pattern.sub(lambda _match: replacement, cmd, count=1)
 157:     return cmd
 158: 
 159: 
 160: def _ensure_flag(cmd: str, flag: str, value: str | None = None) -> str:
 161:     # Both "-flag value" and "-flag=value" count as the flag being present.
 162:     if re.search(rf"(^|\s){re.escape(flag)}(=|\s|$)", cmd):
 163:         return cmd
 164:     return f"{cmd} {flag}" + (f" {value}" if value is not None else "")
 165: 
 166: 
 167: def _parse_unity_results(path: Path) -> dict | None:
 168:     """Parsed summary of a Unity Test Framework results XML (or None)."""
 169:     try:
 170:         root = ET.parse(path).getroot()
 171:     except (OSError, ET.ParseError):
 172:         return None
 173: 
 174:     def _int(name):
 175:         try:
 176:             return int(root.get(name) or 0)
 177:         except (TypeError, ValueError):
 178:             return 0
 179: 
 180:     total = root.get("total") or root.get("testcasecount")
 181:     return {"total": total, "passed": _int("passed"), "failed": _int("failed")}
 182: 
 183: 
 184: def unity_batchmode_adapter(
 185:     cmd: str,
 186:     *,
 187:     cwd: str,
 188:     timeout: int = DEFAULT_TIMEOUT,
 189:     max_output: int | None = 20_000,
 190: ):
 191:     """Run the Unity Test Framework in batchmode against the sandbox copy.
 192: 
 193:     ``cmd`` is the Unity invocation (e.g. ``Unity -runTests -testPlatform
 194:     EditMode``); missing batch flags, ``-projectPath`` and ``-testResults``
 195:     are added.  Requires ``Library/`` to be excluded via ``.bugfixignore`` or
 196:     a full reimport makes the run very slow.
 197:     """
 198:     executable = find_unity()
 199:     command = _rewrite_leading(cmd.strip() or "Unity", _UNITY_TOKEN, executable)
 200:     for flag in ("-batchmode", "-nographics"):
 201:         command = _ensure_flag(command, flag)
 202:     command = _ensure_flag(command, "-projectPath", ".")
 203:     command = _ensure_flag(command, "-logFile", "-")
 204:     results = Path(cwd) / "unity-test-results.xml"
 205:     command = _ensure_flag(command, "-testResults", f'"{results}"')
 206:     code, output = run_cmd(
 207:         command,
 208:         cwd=cwd,
 209:         timeout=int(timeout),
 210:         max_output=max_output,
 211:     )
 212:     report = _parse_unity_results(results) if results.is_file() else None
 213:     if report is None:
 214:         if code == 0:
 215:             # We asked for a report: a clean exit without one proves nothing.
 216:             code = 1
 217:             output += "\nunity adapter: no parseable test report; treating the run as failed"
 218:     else:
 219:         output += (
 220:             f"\nunity results: total={report['total']} "
 221:             f"passed={report['passed']} failed={report['failed']}"
 222:         )
 223:         if report["failed"] and code == 0:
 224:             # Unity's exit code is not trustworthy: the report is the truth.
 225:             code = 1
 226:             output += "\nunity adapter: report contains failures; forcing a non-zero exit"
 227:     return code, output
 228: 
 229: 
 230: def godot_headless_adapter(
 231:     cmd: str,
 232:     *,
 233:     cwd: str,
 234:     timeout: int = DEFAULT_TIMEOUT,
 235:     max_output: int | None = 20_000,
 236: ):
 237:     """Run a Godot test command headless (GUT / gdUnit4 style)."""
 238:     executable = _resolve_tool(GODOT_ENV, "godot", "godot4", hint="Godot executable not found")
 239:     command = _rewrite_leading(cmd.strip() or "godot", _GODOT_TOKEN, executable)
 240:     command = _ensure_flag(command, "--headless")
 241:     return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
 242: 
 243: 
 244: def playwright_adapter(
 245:     cmd: str,
 246:     *,
 247:     cwd: str,
 248:     timeout: int = DEFAULT_TIMEOUT,
 249:     max_output: int | None = 20_000,
 250: ):
 251:     """Run a Playwright test command and surface its report directories."""
 252:     local = Path(cwd) / "node_modules" / ".bin" / (
 253:         "playwright.cmd" if os.name == "nt" else "playwright"
 254:     )
 255:     executable = _resolve_tool(
 256:         PLAYWRIGHT_ENV,
 257:         str(local),
 258:         "playwright",
 259:         hint="Playwright not found: run npm install",
 260:     )
 261:     command = _rewrite_leading(cmd.strip() or "playwright test", _PLAYWRIGHT_TOKEN, executable)
 262:     started = time.time()
 263:     code, output = run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
 264:     extras = []
 265:     for candidate in ("playwright-report/index.html", "test-results"):
 266:         path = Path(cwd) / candidate
 267:         try:
 268:             # Only this run's reports count: a sandbox copy may carry old ones.
 269:             if path.exists() and path.stat().st_mtime >= started:
 270:                 extras.append(candidate)
 271:         except OSError:
 272:             continue
 273:     if extras:
 274:         output = f"{output}\n[artifacts] " + ", ".join(extras)
 275:     return code, output
 276: 
 277: 
 278: register_test_adapter("unity-batchmode", unity_batchmode_adapter)
 279: register_test_adapter("godot-headless", godot_headless_adapter)
 280: register_test_adapter("playwright", playwright_adapter)
 281: 
 282: 
 283: # --------------------------------------------------------------------------- #
 284: # device adapters (adb / hdc)
 285: # --------------------------------------------------------------------------- #
 286: #
 287: # Devices are machine-global external state: two threads fixing two bugs on the
 288: # same phone must never interleave.  The lock therefore lives outside any one
 289: # project's ``home`` (default: the system temp dir) and is keyed by serial.
 290: 
 291: HDC_ENV = "HDC_EXE"
 292: ADB_ENV = "ADB_EXE"
 293: DEVICE_LOCK_DIR_ENV = "BUGFIX_DEVICE_LOCK_DIR"
 294: 
 295: _HDC_TOKEN = re.compile(r"^\s*hdc\b", re.I)
 296: _ADB_TOKEN = re.compile(r"^\s*adb\b", re.I)
 297: 
 298: 
 299: #: Probed lock roots per PROGRAMDATA value. The probe writes a file, so it
 300: #: must run once per process: concurrent probes with one fixed name used to
 301: #: delete each other's file and split one device across two lock directories.
 302: #: Values are (root, expiry); expiry is None for a usable root and a short TTL
 303: #: after a failed probe, so a transient failure is retried, not frozen.
 304: _DEVICE_LOCK_ROOTS: dict[str, tuple[Path, float | None]] = {}
 305: _DEVICE_LOCK_ROOTS_GUARD = threading.Lock()
 306: _DEVICE_LOCK_FALLBACK_TTL_S = 60.0
 307: 
 308: 
 309: def _probe_device_lock_root(program_data: str) -> tuple[Path, float | None]:
 310:     """Probe writability once: (root, expiry)."""
 311:     fallback = Path(tempfile.gettempdir()) / "bugfix-device-locks"
 312:     if not program_data:
 313:         return fallback, None
 314:     candidate = Path(program_data) / "bugfix-loop" / "device-locks"
 315:     created_here = False
 316:     probe = candidate / f".probe-{os.getpid()}-{uuid.uuid4().hex}"
 317:     try:
 318:         try:
 319:             candidate.mkdir(parents=True)
 320:             created_here = True
 321:         except FileExistsError:
 322:             pass  # another process/thread created it: never ours to remove
 323:         probe.write_text("", encoding="utf-8")
 324:         return candidate, None  # writable: use it for the rest of the process
 325:     except OSError:
 326:         # Do not freeze a transient failure: retry after a short TTL.
 327:         return fallback, time.monotonic() + _DEVICE_LOCK_FALLBACK_TTL_S
 328:     finally:
 329:         # The probe may fail to delete once (antivirus, indexer): retry before
 330:         # giving up, so a failed probe leaves no file behind (rev28 M1).
 331:         for _ in range(2):
 332:             try:
 333:                 probe.unlink()
 334:                 break
 335:             except OSError:
 336:                 continue
 337:         if created_here:
 338:             try:
 339:                 candidate.rmdir()  # only succeeds when still empty
 340:             except OSError:
 341:                 pass
 342: 
 343: 
 344: def _device_lock_root() -> Path:
 345:     """Machine-global lock directory (probed at most once per TTL)."""
 346:     override = os.environ.get(DEVICE_LOCK_DIR_ENV, "").strip()
 347:     if override:
 348:         return Path(override)  # never cached: tests and users switch it freely
 349:     program_data = os.environ.get("PROGRAMDATA", "").strip()
 350:     now = time.monotonic()
 351:     with _DEVICE_LOCK_ROOTS_GUARD:
 352:         cached = _DEVICE_LOCK_ROOTS.get(program_data)
 353:         if cached is not None:
 354:             root, expiry = cached
 355:             if expiry is None or now < expiry:
 356:                 return root
 357:         root, expiry = _probe_device_lock_root(program_data)
 358:         _DEVICE_LOCK_ROOTS[program_data] = (root, expiry)
 359:         return root
 360: 
 361: 
 362: def device_lock_path(serial: str) -> Path:
 363:     """Machine-global lock file for one device serial."""
 364:     digest = hashlib.sha256(serial.encode("utf-8")).hexdigest()[:16]
 365:     return _device_lock_root() / f"device-{digest}.lock"
 366: 
 367: 
 368: def _device_lock(serial: str, timeout: float):
 369:     # Lazy import: runner imports the graph, which imports this module.
 370:     from .runner import file_lock
 371: 
 372:     return file_lock(device_lock_path(serial), timeout=timeout)
 373: 
 374: 
 375: def _device_serial(command: str) -> str | None:
 376:     """Serial from the *top-level* ``-s``/``-t`` selector.
 377: 
 378:     Only leading options are scanned: ``adb shell "echo -s ghost"`` must not
 379:     be read as selecting ``ghost``.
 380:     """
 381:     try:
 382:         tokens = shlex.split(command)
 383:     except ValueError:
 384:         tokens = command.split()
 385:     index = 1  # token 0 is the executable
 386:     while index < len(tokens):
 387:         token = tokens[index]
 388:         if not token.startswith("-"):
 389:             break  # subcommand reached: everything after it is payload
 390:         if token in ("-s", "-t"):
 391:             return tokens[index + 1] if index + 1 < len(tokens) else None
 392:         if token.startswith(("-s", "-t")) and len(token) > 2:
 393:             return token[2:]
 394:         # Other options may take a value (e.g. adb -H host -P port).
 395:         if index + 1 < len(tokens) and not tokens[index + 1].startswith("-"):
 396:             index += 2
 397:         else:
 398:             index += 1
 399:     return None
 400: 
 401: 
 402: def _online_devices(tool: str, output: str) -> set[str]:
 403:     """Serials that are actually usable (adb: state ``device`` only)."""
 404:     online: set[str] = set()
 405:     for line in output.splitlines():
 406:         line = line.strip()
 407:         if not line or line == "[Empty]" or line.lower().startswith("list of devices"):
 408:             continue
 409:         if tool == "adb":
 410:             parts = line.split("\t")
 411:             if len(parts) >= 2 and parts[1].strip() == "device":
 412:                 online.add(parts[0].strip())
 413:             continue
 414:         online.add(line.split()[0])
 415:     return online
 416: 
 417: 
 418: def _device_adapter(
 419:     cmd: str,
 420:     *,
 421:     cwd: str,
 422:     timeout: int,
 423:     max_output: int | None,
 424:     env_name: str,
 425:     tool: str,
 426:     token: re.Pattern,
 427:     list_args: str,
 428:     serial_flag: str,
 429: ):
 430:     executable = _resolve_tool(env_name, tool, hint=f"{tool} executable not found")
 431:     # Parse the selector from the *task's* command: after the rewrite the
 432:     # leading token may be a multi-token executable override.
 433:     serial = _device_serial(cmd)
 434:     command = _rewrite_leading(cmd.strip() or tool, token, executable)
 435:     list_cmd = f"{_quote_executable(executable)} {list_args}"
 436:     list_code, targets = run_cmd(list_cmd, cwd=cwd, timeout=min(timeout, 60))
 437:     if list_code != 0:
 438:         return list_code, f"{tool}: cannot list devices (exit {list_code}):\n{targets}"
 439:     online = _online_devices(tool, targets)
 440:     if serial is None:
 441:         if len(online) != 1:
 442:             return 1, (
 443:                 f"{tool}: cannot pick a device implicitly "
 444:                 f"({len(online)} online: {sorted(online)}); "
 445:                 f"pass {serial_flag} <serial> in the command"
 446:             )
 447:         serial = next(iter(online))
 448:     elif serial not in online:
 449:         return 1, (
 450:             f"{tool}: device {serial!r} is not online "
 451:             f"(offline/unauthorized devices are refused); "
 452:             f"online={sorted(online)}\n{targets}"
 453:         )
 454:     with _device_lock(serial, timeout):
 455:         return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
 456: 
 457: 
 458: def hdc_adapter(
 459:     cmd: str,
 460:     *,
 461:     cwd: str,
 462:     timeout: int = DEFAULT_TIMEOUT,
 463:     max_output: int | None = 20_000,
 464: ):
 465:     """Run a HarmonyOS command with a per-device lock (``hdc -t <serial>``)."""
 466:     return _device_adapter(
 467:         cmd,
 468:         cwd=cwd,
 469:         timeout=timeout,
 470:         max_output=max_output,
 471:         env_name=HDC_ENV,
 472:         tool="hdc",
 473:         token=_HDC_TOKEN,
 474:         list_args="list targets",
 475:         serial_flag="-t",
 476:     )
 477: 
 478: 
 479: def adb_adapter(
 480:     cmd: str,
 481:     *,
 482:     cwd: str,
 483:     timeout: int = DEFAULT_TIMEOUT,
 484:     max_output: int | None = 20_000,
 485: ):
 486:     """Run an Android command with a per-device lock (``adb -s <serial>``)."""
 487:     return _device_adapter(
 488:         cmd,
 489:         cwd=cwd,
 490:         timeout=timeout,
 491:         max_output=max_output,
 492:         env_name=ADB_ENV,
 493:         tool="adb",
 494:         token=_ADB_TOKEN,
 495:         list_args="devices",
 496:         serial_flag="-s",
 497:     )
 498: 
 499: 
 500: register_test_adapter("hdc", hdc_adapter)
 501: register_test_adapter("adb", adb_adapter)
 502: 
 503: __all__ = [
 504:     "TestAdapter",
 505:     "adb_adapter",
 506:     "adapter_names",
 507:     "device_lock_path",
 508:     "find_unity",
 509:     "get_test_adapter",
 510:     "godot_headless_adapter",
 511:     "hdc_adapter",
 512:     "playwright_adapter",
 513:     "register_test_adapter",
 514:     "run_shell_adapter",
 515:     "unity_batchmode_adapter",
 516: ]

 succeeded in 224ms:
   1: {
   2:   "batch_id": "offline-matrix",
   3:   "repo": ".",
   4:   "entries": [
   5:     {
   6:       "id": "shell-pass",
   7:       "cmd": "echo batch-ok",
   8:       "bug": "placeholder",
   9:       "logs": ""
  10:     },
  11:     {
  12:       "id": "shell-fail",
  13:       "cmd": "echo probe-fail && exit 3",
  14:       "bug": "offline failing probe",
  15:       "logs": "probe-fail"
  16:     },
  17:     {
  18:       "id": "explicit-skip",
  19:       "cmd": "echo never",
  20:       "skip_if": true
  21:     }
  22:   ]
  23: }

 succeeded in 223ms:
   1: """Command line interface for bugfix-loop.
   2: 
   3: Output contract for other agents (濞戞挸顦甸弫?: JSON on stdout with ``indent=2``,
   4: errors on stderr with exit code 1, thread state under
   5: ``<home>/.bugfix-loop/threads/<thread_id>/state.json``.
   6: """
   7: 
   8: from __future__ import annotations
   9: 
  10: import argparse
  11: import json
  12: import sys
  13: from pathlib import Path
  14: 
  15: from . import __version__, runtime
  16: from .batch import BatchMatrix, export_task, run_batch
  17: from .runner import apply as apply_thread
  18: from .runner import inspect as inspect_thread
  19: from .runner import resume as resume_thread
  20: from .runner import run_task, validate_thread_id
  21: 
  22: 
  23: class Parser(argparse.ArgumentParser):
  24:     """ArgumentParser that exits 1 (not argparse's 2) on usage errors."""
  25: 
  26:     def error(self, message):
  27:         self.print_usage(sys.stderr)
  28:         print(f"{self.prog}: error: {message}", file=sys.stderr)
  29:         raise SystemExit(1)
  30: 
  31: 
  32: def _thread_id(value: str) -> str:
  33:     try:
  34:         return validate_thread_id(value)
  35:     except ValueError as exc:
  36:         raise argparse.ArgumentTypeError(str(exc)) from exc
  37: 
  38: 
  39: def _emit(payload: dict, out: str | None = None) -> None:
  40:     text = json.dumps(payload, ensure_ascii=False, indent=2)
  41:     if out:  # write first: a failing --out must not print a success-looking JSON
  42:         Path(out).write_text(text + "\n", encoding="utf-8")
  43:     print(text)
  44: 
  45: 
  46: def build_parser() -> argparse.ArgumentParser:
  47:     parser = Parser(
  48:         prog="bugfix-loop",
  49:         description="LangGraph bug-fix loop with a zero-dependency fallback engine.",
  50:     )
  51:     parser.add_argument(
  52:         "--home",
  53:         default=".",
  54:         help="directory holding .bugfix-loop/threads (default: current directory)",
  55:     )
  56:     parser.add_argument("--version", action="version", version=f"bugfix-loop {__version__}")
  57: 
  58:     sub = parser.add_subparsers(dest="command", required=True)
  59: 
  60:     run = sub.add_parser("run", help="run a task file")
  61:     run.add_argument("--task", required=True, metavar="PATH", help="task JSON file")
  62:     run.add_argument("--thread-id", type=_thread_id, help="explicit thread id (default: generated)")
  63:     run.add_argument("--auto-approve", action="store_true", help="skip the human gate")
  64:     run.add_argument("--max-attempts", type=int, help="override task max_attempts")
  65:     run.add_argument("--out", metavar="FILE", help="also write the result JSON here")
  66: 
  67:     resume = sub.add_parser("resume", help="approve or reject a gated thread")
  68:     resume.add_argument("thread_id", type=_thread_id)
  69:     decision = resume.add_mutually_exclusive_group(required=True)
  70:     decision.add_argument("--approve", action="store_true", help="accept the patch")
  71:     decision.add_argument("--reject", metavar="REASON", help="send the loop back for rework")
  72: 
  73:     inspect = sub.add_parser("inspect", help="show a thread summary")
  74:     inspect.add_argument("thread_id", type=_thread_id)
  75: 
  76:     apply_cmd = sub.add_parser(
  77:         "apply", help="preview / write / revert an approved thread's patch"
  78:     )
  79:     apply_cmd.add_argument("thread_id", type=_thread_id)
  80:     apply_mode = apply_cmd.add_mutually_exclusive_group()
  81:     apply_mode.add_argument(
  82:         "--write", action="store_true", help="write the patch into the repo (needs allow_write)"
  83:     )
  84:     apply_mode.add_argument(
  85:         "--revert", action="store_true", help="restore the repo from the backup manifest"
  86:     )
  87: 
  88:     batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
  89:     batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
  90:     batch.add_argument("--out", metavar="DIR", help="output directory (default: <home>/.bugfix-loop/batches/<batch_id>)")
  91: 
  92:     batch_export = sub.add_parser(
  93:         "batch-export", help="export one batch entry as a bugfix-loop run task.json"
  94:     )
  95:     batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
  96:     batch_export.add_argument("--entry", required=True, help="entry id")
  97:     batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
  98: 
  99:     sub.add_parser("engine", help="print the active graph engine")
 100: 
 101:     return parser
 102: 
 103: 
 104: def main(argv=None) -> int:
 105:     parser = build_parser()
 106:     args = parser.parse_args(argv)
 107:     exit_code = 0
 108:     try:
 109:         if args.command == "run":
 110:             if args.max_attempts is not None and args.max_attempts < 1:
 111:                 raise ValueError("--max-attempts must be >= 1")
 112:             result = run_task(
 113:                 args.task,
 114:                 home=args.home,
 115:                 thread_id=args.thread_id,
 116:                 auto_approve=args.auto_approve,
 117:                 max_attempts=args.max_attempts,
 118:             )
 119:             _emit(result, args.out)
 120:         elif args.command == "resume":
 121:             result = resume_thread(
 122:                 args.thread_id,
 123:                 approved=bool(args.approve),
 124:                 reason=args.reject or "",
 125:                 home=args.home,
 126:             )
 127:             _emit(result)
 128:         elif args.command == "inspect":
 129:             _emit(inspect_thread(args.thread_id, home=args.home))
 130:         elif args.command == "apply":
 131:             result = apply_thread(
 132:                 args.thread_id,
 133:                 home=args.home,
 134:                 dry_run=not (args.write or args.revert),
 135:                 revert=args.revert,
 136:             )
 137:             _emit(result)
 138:         elif args.command == "batch":
 139:             matrix = BatchMatrix.from_file(args.matrix)
 140:             out = Path(args.out) if args.out else Path(args.home) / ".bugfix-loop" / "batches" / matrix.batch_id
 141:             result = run_batch(matrix, out_dir=out)
 142:             _emit(result)
 143:             exit_code = result["exit_code"]
 144:         elif args.command == "batch-export":
 145:             data = json.loads(Path(args.result).read_text(encoding="utf-8"))
 146:             task = export_task(data, args.entry, out_path=args.out)
 147:             _emit({"task": str(Path(args.out)), "task_id": task["task_id"]})
 148:         elif args.command == "engine":
 149:             _emit({"engine": runtime.resolve_engine()})
 150:     except (OSError, ValueError, RuntimeError, KeyError) as exc:
 151:         print(f"bugfix-loop: error: {exc}", file=sys.stderr)
 152:         return 1
 153:     except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
 154:         print(f"bugfix-loop: error: {exc}", file=sys.stderr)
 155:         return 1
 156:     return exit_code

 succeeded in 221ms:
   1: # 24-batch闁?32 闁告瑯浜ｉ浼村箥瑜版帒娅ら柛銉у仜缂嶅﹦鎹勯幋鐐差棗濡ょ姴鏈弫褰掓晬?
   2: 
   3: 闁告瑯浜ｇ粣鍥川閹存帗濮㈤柣顓涙櫊濡偓闁靛棔妞掔粭澶愭偨閻旂鐏囬悶娑栧劙缁旂敻濡存担椋庣憹闁衡偓閸︻厽绐楅柡宥呮矗缁劍鎯旈幙鍕閺夊牊鎸搁崵顓㈡焻閹拌埇鈧?PASS/FAIL/SKIP JSON + Markdown 闁硅姤顭堥々锕傛晬?
   4: FAIL 闁哄绱曞ú浼村矗椤栨瑧顏遍梺娆惧枛椤曢亶宕欐潪鎷岀 `bugfix-loop run` 闁?task.json闁?
   5: 
   6: ## 缂佸倽宕甸崵搴ｆ崉閹寸偟銆?
   7: 
   8: ```powershell
   9: cd E:\_Proj\LangGraphProj\bugfix-loop
  10: .venv\Scripts\bugfix-loop.exe --home $env:TEMP\batch-home batch --matrix acceptance\24-batch\matrix.json
  11: # 闁哄牏鍠愬﹢婊堟焻閳ь剟宕欓搹鍦灣 1闁挎稑鐗嗛幆鍫熺▔閳ь剚銇?FAIL闁?
  12: .venv\Scripts\bugfix-loop.exe batch-export --result "$env:TEMP\batch-home\.bugfix-loop\batches\offline-matrix\matrix.json" --entry shell-fail --out "$env:TEMP\batch-home\exported.json"
  13: ```
  14: 
  15: ## 濡ょ姴鏈弫褰掑礆閵堝棗绁?
  16: 
  17: - [x] 缂佸倽宕甸崵搴ㄥ川閹存帗濮㈤柣顓涙櫊濡偓閺夊牊鎸搁崵?PASS/FAIL/SKIP JSON + Markdown闁挎稒绋戦崣蹇曠磼?0 / 濞寸姾顔婄粩?FAIL 闂?0
  18: - [x] 婵絽绻橀妴?stdout 鐟滅増甯楅妴鍌炲礆?`artifacts/<id>.log`
  19: - [x] `batch` 濞戞挸绉虫鍥偨閻斿嚢澶嬬▔娴ｇ鍋撴担椋庣憹濞ｅ浂鍠楅弫濂告儎椤旂晫鍨煎ù鐘虫尭缁ㄩ亶寮崶锔筋偨
  20: - [x] FAIL 闁哄绱曞ú鎵偓鐢靛帶閸ゎ參鎯?task.json 闁告瑯鍨甸～?`bugfix-loop run` intake
  21: - [x] `uloop-probe` adapter闁挎稒鑹鹃幃鎾愁潰?`Run()`/鐎殿喖鍊归?`Start()`+`ReadReport()`闁?`[Tag] FAIL` 闁告帇鍊楃€涒晠濡存担铏规そ閺夊牊鍨靛▍鎺楀嫉椤忓嫮纾婚柡鍕捣閳ユ﹢骞庨妷鈺傛櫓闁挎稑鐗忛‖鍥╃棯?fake client 濡ょ姴鐭侀惁澶愭晬?
  22: 
  23: ## 閻犲洤鐡ㄥΣ?
  24: 
  25: - `uloop-probe` 濞寸姴鎳愰弫銈嗙鎼淬倗鐛撻柟?閻犲洤锕ラ弻鍥晬鐏炶偐鐟濋弶鈺傜☉閸?`verify` 闁汇劌瀚板▓褏绮嬬拠鎻掝棇闁哄牜鍓涚€涒晝绱掗懗顖滄闁哄嫬鍑界槐杈┾偓鐢靛帶閸?task.json 闁哄啯婀圭槐浼存嚊椤忓嫬袟闁告绮敮鈧悹?adapter 妤犵偛鐖煎顔炬暜閿曗偓鐢偊宕ㄩ幋鎺撳Б閻犲洤鐡ㄥΣ鎴﹀Υ?

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/runner.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'acceptance/24-batch/matrix.json' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/uloop.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/tools.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'acceptance/24-batch/README.md' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/adapters.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 220ms:
   1: {
   2:   "batch_id": "offline-matrix",
   3:   "repo": ".",
   4:   "entries": [
   5:     {
   6:       "id": "shell-pass",
   7:       "cmd": "echo batch-ok",
   8:       "bug": "placeholder",
   9:       "logs": ""
  10:     },
  11:     {
  12:       "id": "shell-fail",
  13:       "cmd": "echo probe-fail && exit 3",
  14:       "bug": "offline failing probe",
  15:       "logs": "probe-fail"
  16:     },
  17:     {
  18:       "id": "explicit-skip",
  19:       "cmd": "echo never",
  20:       "skip_if": true
  21:     }
  22:   ]
  23: }

 succeeded in 236ms:
   1: """Unity Editor automation through the third-party uloop CLI.
   2: 
   3: uloop (Unity package ``io.github.hatayama.uloopmcp`` plus a CLI) talks to the
   4: editor's CLI Loop Server.  This module wraps it for the debug probe:
   5: 
   6: - :class:`UloopClient` - a thin, injectable subprocess wrapper that parses
   7:   uloop's JSON replies and fails loudly on ``Success != true``;
   8: - :class:`UloopDebugAdapter` - maps pause points, stepping and watch values
   9:   onto the :class:`~bugfix_loop.probe.DebugAdapter` interface.
  10: 
  11: The Unity editor must already be open with the target project loaded;
  12: ``project_path`` points at that project (not at a verification sandbox).
  13: """
  14: 
  15: from __future__ import annotations
  16: 
  17: import json
  18: import os
  19: import re
  20: import subprocess
  21: 
  22: from .probe import DebugAdapter, DebugAdapterError, register_debug_adapter
  23: from .tools import archive_artifact
  24: 
  25: #: Environment variable overriding the uloop executable (or command prefix).
  26: ULOOP_ENV = "ULOOP_EXECUTABLE"
  27: 
  28: _ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")
  29: 
  30: 
  31: class UloopError(DebugAdapterError):
  32:     """uloop is missing, failed, timed out or returned malformed output."""
  33: 
  34: 
  35: def _parse_json(text: str) -> dict:
  36:     """Extract the first JSON object from possibly noisy uloop output."""
  37:     text = _ANSI_RE.sub("", text)
  38:     start, end = text.find("{"), text.rfind("}")
  39:     if start < 0 or end <= start:
  40:         raise UloopError(f"uloop returned no JSON: {text[-2000:]}")
  41:     try:
  42:         data = json.loads(text[start : end + 1])
  43:     except json.JSONDecodeError as exc:
  44:         raise UloopError(f"uloop returned invalid JSON: {exc}: {text[-2000:]}") from exc
  45:     if not isinstance(data, dict):
  46:         raise UloopError(f"uloop returned a non-object JSON payload: {data!r}")
  47:     return data
  48: 
  49: 
  50: class UloopClient:
  51:     """Run uloop commands and parse their JSON replies.
  52: 
  53:     ``executable`` is a command prefix: a string (``"uloop"``) or a list
  54:     (tests use ``[python, fake_uloop.py]``).  Defaults to ``$ULOOP_EXECUTABLE``
  55:     then ``uloop`` on PATH.
  56:     """
  57: 
  58:     def __init__(self, executable=None, *, project_path=None, timeout: float = 120):
  59:         if executable is None:
  60:             executable = os.environ.get(ULOOP_ENV) or "uloop"
  61:         self.command = [executable] if isinstance(executable, str) else list(executable)
  62:         self.project_path = project_path
  63:         self.timeout = timeout
  64: 
  65:     def run(self, *args, timeout: float | None = None) -> dict:
  66:         command = [*self.command, *[str(arg) for arg in args]]
  67:         if self.project_path:
  68:             command += ["--project-path", str(self.project_path)]
  69:         try:
  70:             proc = subprocess.run(
  71:                 command,
  72:                 capture_output=True,
  73:                 text=True,
  74:                 timeout=timeout or self.timeout,
  75:                 encoding="utf-8",
  76:                 errors="replace",
  77:             )
  78:         except (OSError, subprocess.TimeoutExpired) as exc:
  79:             raise UloopError(f"cannot run uloop {args}: {exc}") from exc
  80:         output = (proc.stdout or "") + (proc.stderr or "")
  81:         if proc.returncode != 0:
  82:             raise UloopError(
  83:                 f"uloop {' '.join(str(arg) for arg in args)} failed "
  84:                 f"(exit {proc.returncode}): {output[-2000:]}"
  85:             )
  86:         data = _parse_json(output)
  87:         if "Success" in data and data["Success"] is not True:
  88:             raise UloopError(
  89:                 f"uloop {' '.join(str(arg) for arg in args)} reported failure: "
  90:                 f"{data.get('Error') or data.get('ErrorMessage') or data}"
  91:             )
  92:         return data
  93: 
  94:     def status(self) -> dict:
  95:         return self.run("status")
  96: 
  97: 
  98: class UloopDebugAdapter(DebugAdapter):
  99:     """Probe adapter backed by uloop pause points and watch expressions.
 100: 
 101:     Not DAP: there is no full locals protocol.  Variables come from the watch
 102:     expressions registered in ``start`` (the ``watch`` scope), and the call
 103:     stack from ``execute-dynamic-code``.
 104:     """
 105: 
 106:     name = "uloop-unity"
 107: 
 108:     #: Cap on dynamic-code output kept in the dump (the probe caps again).
 109:     MAX_STACK_CHARS = 20_000
 110: 
 111:     def __init__(
 112:         self,
 113:         client: UloopClient | None = None,
 114:         *,
 115:         watch_expressions=None,
 116:         artifacts_dir: str | None = None,
 117:     ):
 118:         self.client = client or UloopClient()
 119:         self.watch_expressions = list(watch_expressions or [])
 120:         self.artifacts_dir = artifacts_dir
 121:         self._armed = False
 122:         self._paused = False
 123:         self._watch_ids: list[str] = []
 124: 
 125:     def start(self, *, target: str) -> None:
 126:         status = self.client.status()
 127:         if status.get("Ready") is not True:
 128:             raise DebugAdapterError(
 129:                 f"Unity editor is not ready for uloop (status={status}); "
 130:                 "open the project in Unity first"
 131:             )
 132:         for index, expression in enumerate(self.watch_expressions):
 133:             watch_id = f"bugfix-watch-{index}"
 134:             self.client.run("enable-watch", "--expression", expression, "--id", watch_id)
 135:             self._watch_ids.append(watch_id)
 136:         self._armed = False
 137:         self._paused = False
 138: 
 139:     def set_breakpoint(
 140:         self,
 141:         *,
 142:         file: str | None = None,
 143:         line: int | None = None,
 144:         exception: str | None = None,
 145:         condition: str | None = None,
 146:     ) -> None:
 147:         if exception:
 148:             raise DebugAdapterError(
 149:                 "the uloop adapter does not support exception breakpoints"
 150:             )
 151:         if not file or line is None:
 152:             raise DebugAdapterError("a uloop pause point needs both file and line")
 153:         args = ["enable-pause-point", "--file", file, "--line", str(line)]
 154:         if condition:
 155:             args += ["--hit-when", condition]
 156:         self.client.run(*args)
 157:         self._armed = True
 158:         self._paused = False
 159: 
 160:     def continue_(self) -> dict:
 161:         if not self._armed:
 162:             raise DebugAdapterError("no pause point armed; call set_breakpoint first")
 163:         self.client.run("await-pause-point")
 164:         self._paused = True
 165:         self._archive_logs()
 166:         return {"reason": "pause-point", "threadId": 1}
 167: 
 168:     def _archive_logs(self) -> None:
 169:         """Persist the editor log tail next to the dump (best effort)."""
 170:         if not self.artifacts_dir:
 171:             return
 172:         try:
 173:             logs = self.client.run("get-logs")
 174:         except UloopError:
 175:             return
 176:         try:
 177:             archive_artifact(
 178:                 self.artifacts_dir,
 179:                 "unity-editor-logs.json",
 180:                 json.dumps(logs, ensure_ascii=False, indent=2),
 181:                 kind="log",
 182:                 source="uloop get-logs",
 183:             )
 184:         except OSError:
 185:             # Archiving is best effort: it must never break the debug session.
 186:             return
 187: 
 188:     def step(self, kind: str = "next") -> dict:
 189:         if not self._paused:
 190:             raise DebugAdapterError("not paused; cannot step")
 191:         if kind not in ("next", "in", "out"):
 192:             raise ValueError(f"unknown step kind: {kind!r} (expected next/in/out)")
 193:         # Unity's Play Mode offers a single frame step; all kinds map to it.
 194:         self.client.run("control-play-mode", "--action", "Step")
 195:         return {"reason": "step", "threadId": 1}
 196: 
 197:     def get_stack(self) -> list[dict]:
 198:         data = self.client.run(
 199:             "execute-dynamic-code", "--code", "return System.Environment.StackTrace;"
 200:         )
 201:         text = str(data.get("Result") or "")[: self.MAX_STACK_CHARS]
 202:         frames: list[dict] = []
 203:         for raw in text.splitlines():
 204:             line = raw.strip()
 205:             if not line.startswith("at "):
 206:                 continue
 207:             location = line[3:]
 208:             file_name, number = None, None
 209:             match = re.search(r"\bin ([^()]+?):(\d+)$", location) or re.search(
 210:                 r"\(([^()]+?):(\d+)\)$", location
 211:             )
 212:             if match:
 213:                 file_name, number = match.group(1), int(match.group(2))
 214:             frames.append(
 215:                 {
 216:                     "frame_id": len(frames) + 1,
 217:                     "name": location,
 218:                     "file": file_name,
 219:                     "line": number,
 220:                 }
 221:             )
 222:         return frames
 223: 
 224:     def get_scopes(self, frame_id: int) -> list[dict]:
 225:         if not self._watch_ids:
 226:             return []
 227:         return [{"name": "watch", "variables_reference": 1}]
 228: 
 229:     def get_variables(self, variables_reference: int) -> list[dict]:
 230:         if variables_reference != 1 or not self._watch_ids:
 231:             return []
 232:         data = self.client.run("get-watch-values")
 233:         variables = []
 234:         for item in data.get("Values") or data.get("Watches") or []:
 235:             if not isinstance(item, dict):
 236:                 continue
 237:             variables.append(
 238:                 {
 239:                     "name": str(item.get("Id") or item.get("Expression") or "watch"),
 240:                     "type": str(item.get("Type") or ""),
 241:                     "value": str(item.get("Value")),
 242:                 }
 243:             )
 244:         return variables
 245: 
 246: 
 247: register_debug_adapter("uloop-unity", UloopDebugAdapter)
 248: 
 249: __all__ = ["ULOOP_ENV", "UloopClient", "UloopDebugAdapter", "UloopError"]

 succeeded in 224ms:
   1: """Small deterministic helpers used by graph nodes.
   2: 
   3: The general-purpose pieces live in ``loop_graph_core.toolkit`` and are
   4: re-exported here under their historical names (``process`` / ``repo`` /
   5: ``patch``).  Only the bugfix-loop specific extensions stay local:
   6: 
   7: - ``run_cmd`` adds the ``max_output`` knob: ``None`` asks for the full text,
   8:   which the upstream command cannot return (it always caps at ``MAX_OUTPUT``);
   9: - ``repo_sandbox`` / ``grep_repo`` honour the project's ``.bugfixignore``
  10:   (repo-relative globs -- the upstream ``ignore=`` matches bare names only and
  11:   its grep only takes directory names), and the sandbox keeps the
  12:   ``bugfix-sandbox-`` temp prefix that verify output is normalised against;
  13: - ``archive_artifact`` is this project's artifact archiver.
  14: """
  15: 
  16: from __future__ import annotations
  17: 
  18: import fnmatch
  19: import os
  20: import re
  21: import shutil
  22: import subprocess
  23: import tempfile
  24: from contextlib import contextmanager
  25: from pathlib import Path
  26: 
  27: from loop_graph_core.toolkit import process as _process
  28: from loop_graph_core.toolkit import repo as _repo
  29: from loop_graph_core.toolkit.patch import (
  30:     PatchEntry,
  31:     check_rel_path,
  32:     find_patch,
  33:     parse_patch,
  34:     patch_real_path,
  35:     patch_target_paths,
  36:     patch_unavailable_reason,
  37: )
  38: 
  39: DEFAULT_TIMEOUT = _process.DEFAULT_TIMEOUT
  40: MAX_READ_BYTES = _repo.MAX_READ_BYTES
  41: MAX_GREP_BYTES = _repo.MAX_GREP_BYTES
  42: SKIP_DIRS = _repo.SKIP_DIRS
  43: 
  44: #: Directories grep_repo never descends into: VCS/deps (SKIP_DIRS) plus this
  45: #: project's own state, virtualenv and build output. Thread artifacts contain
  46: #: old patches; searching them feeds hallucinations into the next round.
  47: _GREP_SKIP_DIRS = frozenset(
  48:     os.path.normcase(name)
  49:     for name in {
  50:         *SKIP_DIRS,
  51:         ".git",
  52:         ".bugfix-loop",
  53:         ".venv",
  54:         "venv",
  55:         "node_modules",
  56:         "__pycache__",
  57:         "dist",
  58:         "build",
  59:         ".cache",
  60:     }
  61: )
  62: 
  63: #: Upstream helpers re-exported under the names this project has always used.
  64: read_text = _repo.read_text
  65: safe_repo_path = _repo.safe_repo_path
  66: extract_keywords = _repo.extract_keywords
  67: 
  68: #: Project-level ignore file (one glob per line, ``#`` comments, ``dir/`` ok).
  69: BUGFIXIGNORE_FILENAME = ".bugfixignore"
  70: 
  71: #: Always excluded from the verification sandbox, regardless of the project.
  72: _DEFAULT_SANDBOX_IGNORES = (".git", ".bugfix-loop", "__pycache__", "*.pyc")
  73: 
  74: #: Binary suffixes the grepper skips.
  75: _BINARY_SUFFIXES = frozenset(
  76:     {".png", ".jpg", ".jpeg", ".gif", ".webp", ".fbx", ".wav", ".mp3", ".zip"}
  77: )
  78: 
  79: 
  80: def run_cmd(
  81:     cmd: str,
  82:     cwd: str | None = None,
  83:     timeout: int = DEFAULT_TIMEOUT,
  84:     input_text: str | None = None,
  85:     max_output: int | None = 20_000,
  86: ) -> tuple[int, str]:
  87:     """Run a shell command, returning (exit_code, combined_output).
  88: 
  89:     Thin wrapper over ``loop_graph_core.toolkit.process.run_cmd``;
  90:     ``input_text`` is fed to the command on stdin (used to pipe a patch into
  91:     ``patch`` / ``git apply``).  ``max_output`` is the local extension: it
  92:     keeps the tail of the output, and ``None`` (or a cap above the upstream
  93:     ``MAX_OUTPUT``) needs the uncapped local call below.
  94:     """
  95:     if max_output is not None and 0 < max_output <= _process.MAX_OUTPUT:
  96:         code, output = _process.run_cmd(
  97:             cmd, cwd=cwd, timeout=timeout, input_text=input_text
  98:         )
  99:         return code, output[-max_output:]
 100:     code, output = _run_cmd_full(cmd, cwd=cwd, timeout=timeout, input_text=input_text)
 101:     if max_output is not None:
 102:         output = output[-max_output:] if max_output else output
 103:     return code, output
 104: 
 105: 
 106: def _run_cmd_full(
 107:     cmd: str,
 108:     cwd: str | None = None,
 109:     timeout: int = DEFAULT_TIMEOUT,
 110:     input_text: str | None = None,
 111: ) -> tuple[int, str]:
 112:     """Uncapped ``run_cmd`` (the upstream helper always truncates at 20k)."""
 113:     try:
 114:         proc = subprocess.run(
 115:             cmd,
 116:             shell=True,
 117:             cwd=cwd,
 118:             capture_output=True,
 119:             input=input_text,
 120:             text=True,
 121:             timeout=timeout,
 122:             encoding="utf-8",
 123:             errors="replace",
 124:         )
 125:         return proc.returncode, (proc.stdout or "") + (proc.stderr or "")
 126:     except subprocess.TimeoutExpired:
 127:         return 124, f"timeout after {timeout}s: {cmd}"
 128:     except OSError as exc:
 129:         return 127, f"failed to run {cmd!r}: {exc}"
 130: 
 131: 
 132: @contextmanager
 133: def repo_sandbox(repo: str | Path, extra_ignores=()):
 134:     """Yield a throw-away copy of ``repo`` and always clean it up.
 135: 
 136:     ``.git`` is not copied (the copy is not a git worktree: verification uses
 137:     ``patch``), nor is the bugfix-loop state or byte-code caches.  Names are
 138:     excluded when they match the project's ``.bugfixignore`` (globs, one per
 139:     line) or ``extra_ignores`` (task/config level).  Symlinks are preserved as
 140:     links; callers must reject links that point outside the copy.
 141:     """
 142:     source = Path(repo).expanduser().resolve()
 143:     if not source.is_dir():
 144:         raise ValueError(f"repository is not a directory: {source}")
 145:     patterns = [*_DEFAULT_SANDBOX_IGNORES, *load_bugfixignore(source), *extra_ignores]
 146:     ignore = _ignore_matcher(patterns, source)
 147:     sandbox = Path(tempfile.mkdtemp(prefix="bugfix-sandbox-"))
 148:     try:
 149:         shutil.copytree(
 150:             source,
 151:             sandbox,
 152:             symlinks=True,
 153:             dirs_exist_ok=True,
 154:             ignore=ignore,
 155:         )
 156:         yield sandbox
 157:     finally:
 158:         shutil.rmtree(sandbox, ignore_errors=True)
 159: 
 160: 
 161: def load_bugfixignore(root: str | Path) -> list[str]:
 162:     """Patterns from ``<root>/.bugfixignore`` (blank lines and ``#`` skipped)."""
 163:     path = Path(root) / BUGFIXIGNORE_FILENAME
 164:     if not path.is_file():
 165:         return []
 166:     patterns: list[str] = []
 167:     for line in path.read_text(encoding="utf-8").splitlines():
 168:         line = line.strip()
 169:         if line and not line.startswith("#"):
 170:             patterns.append(line)
 171:     return patterns
 172: 
 173: 
 174: def _matches_ignore(name: str, patterns) -> bool:
 175:     """Glob match for one repo-relative path (or a bare file name).
 176: 
 177:     A pattern containing ``/`` is matched against the whole relative path
 178:     (``logs/*.log``); any other pattern is matched against every path
 179:     component (``build``, ``*.log``).  ``dir/`` is treated as ``dir``.
 180:     """
 181:     path = str(name).replace("\\", "/").strip("/")
 182:     parts = [part for part in path.split("/") if part]
 183:     for pattern in patterns:
 184:         pattern = pattern.rstrip("/")
 185:         if not pattern:
 186:             continue
 187:         if "/" in pattern:
 188:             if fnmatch.fnmatch(path, pattern):
 189:                 return True
 190:         elif any(fnmatch.fnmatch(part, pattern) for part in parts):
 191:             return True
 192:     return False
 193: 
 194: 
 195: def _ignore_matcher(patterns, root):
 196:     """``shutil.copytree`` ignore callback for repo-relative glob patterns."""
 197:     root_path = Path(root).resolve()
 198: 
 199:     def _ignore(directory, names):
 200:         try:
 201:             rel_parent = Path(directory).resolve().relative_to(root_path)
 202:         except ValueError:  # pragma: no cover - copytree always passes children
 203:             rel_parent = Path()
 204:         return {
 205:             name
 206:             for name in names
 207:             if _matches_ignore((rel_parent / name).as_posix(), patterns)
 208:         }
 209: 
 210:     return _ignore
 211: 
 212: 
 213: def archive_artifact(
 214:     artifacts_dir: str | Path,
 215:     name: str,
 216:     data,
 217:     *,
 218:     kind: str = "file",
 219:     source: str = "",
 220: ) -> dict:
 221:     """Write one artifact under ``<artifacts_dir>/artifacts/`` and describe it.
 222: 
 223:     ``data`` is ``bytes`` or ``str`` (UTF-8).  Colliding names get a numeric
 224:     suffix, so repeated archives never overwrite each other.  The returned
 225:     manifest entry is ``{"path", "kind", "size", "source"}``.
 226:     """
 227:     base = Path(artifacts_dir) / "artifacts"
 228:     base.mkdir(parents=True, exist_ok=True)
 229:     safe = re.sub(r"[^A-Za-z0-9._-]+", "-", Path(name).name) or "artifact"
 230:     target = base / safe
 231:     counter = 1
 232:     while target.exists():
 233:         counter += 1
 234:         target = base / f"{Path(safe).stem}-{counter}{Path(safe).suffix}"
 235:     if isinstance(data, str):
 236:         data = data.encode("utf-8")
 237:     target.write_bytes(data)
 238:     return {"path": str(target), "kind": kind, "size": len(data), "source": source}
 239: 
 240: 
 241: def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
 242:     """Case-insensitive regex search across text files under ``root``.
 243: 
 244:     ``SKIP_DIRS``闁挎稑鐗嗘慨鐐寸▔婵犲啯鎷卞銈呮贡濞蹭即鎯?state / 闁惧繑纰嶇€氭瑩鎮抽姘兼殧 / 闁哄瀚紓鎾寸瑜忔晶鍧楁儎椤旇偐绉块柨娑橆槷缁楀本銇勯崷顓熺獥闁?
 245:     ``.bugfixignore`` globs 闂侇喗鍨濈槐鎵偖椤愶缚绱ラ悗鐟扮墑閳?
 246:     Kept local: the upstream grep only accepts directory names to skip, while
 247:     ``.bugfixignore`` patterns are repo-relative globs that must apply during
 248:     the walk to keep the exact order/limit contract.
 249:     """
 250:     try:
 251:         rx = re.compile(pattern, re.IGNORECASE)
 252:     except re.error:
 253:         rx = re.compile(re.escape(pattern), re.IGNORECASE)
 254:     hits: list[dict] = []
 255:     base = Path(root)
 256:     base_resolved = base.resolve()
 257:     ignores = load_bugfixignore(base)
 258:     for path in base.rglob("*"):
 259:         if len(hits) >= limit:
 260:             break
 261:         if not path.is_file():
 262:             continue
 263:         # Only skip directories that are actually *below* root: SKIP_DIRS
 264:         # must not match ancestors of the repo itself.
 265:         # Only directory components: a file literally named "build" is fine.
 266:         parts = path.relative_to(base).parts[:-1]
 267:         if any(os.path.normcase(part) in _GREP_SKIP_DIRS for part in parts):
 268:             continue
 269:         if ignores and _matches_ignore(path.relative_to(base).as_posix(), ignores):
 270:             continue
 271:         # Refuse symlinks that point outside the repository.
 272:         resolved = path.resolve()
 273:         if base_resolved != resolved and base_resolved not in resolved.parents:
 274:             continue
 275:         if path.suffix.lower() in _BINARY_SUFFIXES:
 276:             continue
 277:         try:
 278:             if path.stat().st_size > MAX_GREP_BYTES:
 279:                 continue
 280:             text = read_text(path, limit=MAX_GREP_BYTES)
 281:         except OSError:
 282:             continue
 283:         for lineno, line in enumerate(text.splitlines(), 1):
 284:             if rx.search(line):
 285:                 hits.append(
 286:                     {
 287:                         "file": str(path.relative_to(base)),
 288:                         "line": lineno,
 289:                         "text": line.strip()[:200],
 290:                     }
 291:                 )
 292:                 if len(hits) >= limit:
 293:                     break
 294:     return hits

 succeeded in 203ms:
   1: # 24-batch闁?32 闁告瑯浜ｉ浼村箥瑜版帒娅ら柛銉у仜缂嶅﹦鎹勯幋鐐差棗濡ょ姴鏈弫褰掓晬?
   2: 
   3: 闁告瑯浜ｇ粣鍥川閹存帗濮㈤柣顓涙櫊濡偓闁靛棔妞掔粭澶愭偨閻旂鐏囬悶娑栧劙缁旂敻濡存担椋庣憹闁衡偓閸︻厽绐楅柡宥呮矗缁劍鎯旈幙鍕閺夊牊鎸搁崵顓㈡焻閹拌埇鈧?PASS/FAIL/SKIP JSON + Markdown 闁硅姤顭堥々锕傛晬?
   4: FAIL 闁哄绱曞ú浼村矗椤栨瑧顏遍梺娆惧枛椤曢亶宕欐潪鎷岀 `bugfix-loop run` 闁?task.json闁?
   5: 
   6: ## 缂佸倽宕甸崵搴ｆ崉閹寸偟銆?
   7: 
   8: ```powershell
   9: cd E:\_Proj\LangGraphProj\bugfix-loop
  10: .venv\Scripts\bugfix-loop.exe --home $env:TEMP\batch-home batch --matrix acceptance\24-batch\matrix.json
  11: # 闁哄牏鍠愬﹢婊堟焻閳ь剟宕欓搹鍦灣 1闁挎稑鐗嗛幆鍫熺▔閳ь剚銇?FAIL闁?
  12: .venv\Scripts\bugfix-loop.exe batch-export --result "$env:TEMP\batch-home\.bugfix-loop\batches\offline-matrix\matrix.json" --entry shell-fail --out "$env:TEMP\batch-home\exported.json"
  13: ```
  14: 
  15: ## 濡ょ姴鏈弫褰掑礆閵堝棗绁?
  16: 
  17: - [x] 缂佸倽宕甸崵搴ㄥ川閹存帗濮㈤柣顓涙櫊濡偓閺夊牊鎸搁崵?PASS/FAIL/SKIP JSON + Markdown闁挎稒绋戦崣蹇曠磼?0 / 濞寸姾顔婄粩?FAIL 闂?0
  18: - [x] 婵絽绻橀妴?stdout 鐟滅増甯楅妴鍌炲礆?`artifacts/<id>.log`
  19: - [x] `batch` 濞戞挸绉虫鍥偨閻斿嚢澶嬬▔娴ｇ鍋撴担椋庣憹濞ｅ浂鍠楅弫濂告儎椤旂晫鍨煎ù鐘虫尭缁ㄩ亶寮崶锔筋偨
  20: - [x] FAIL 闁哄绱曞ú鎵偓鐢靛帶閸ゎ參鎯?task.json 闁告瑯鍨甸～?`bugfix-loop run` intake
  21: - [x] `uloop-probe` adapter闁挎稒鑹鹃幃鎾愁潰?`Run()`/鐎殿喖鍊归?`Start()`+`ReadReport()`闁?`[Tag] FAIL` 闁告帇鍊楃€涒晠濡存担铏规そ閺夊牊鍨靛▍鎺楀嫉椤忓嫮纾婚柡鍕捣閳ユ﹢骞庨妷鈺傛櫓闁挎稑鐗忛‖鍥╃棯?fake client 濡ょ姴鐭侀惁澶愭晬?
  22: 
  23: ## 閻犲洤鐡ㄥΣ?
  24: 
  25: - `uloop-probe` 濞寸姴鎳愰弫銈嗙鎼淬倗鐛撻柟?閻犲洤锕ラ弻鍥晬鐏炶偐鐟濋弶鈺傜☉閸?`verify` 闁汇劌瀚板▓褏绮嬬拠鎻掝棇闁哄牜鍓涚€涒晝绱掗懗顖滄闁哄嫬鍑界槐杈┾偓鐢靛帶閸?task.json 闁哄啯婀圭槐浼存嚊椤忓嫬袟闁告绮敮鈧悹?adapter 妤犵偛鐖煎顔炬暜閿曗偓鐢偊宕ㄩ幋鎺撳Б閻犲洤鐡ㄥΣ鎴﹀Υ?

 succeeded in 296ms:
   1: """Thread persistence and the high-level task runner.
   2: 
   3: A *thread* is one bug-fix run.  Its full state lives in
   4: ``<home>/.bugfix-loop/threads/<thread_id>/state.json``; that file is the
   5: cross-process checkpoint shared by ``run`` / ``resume`` / ``inspect``, which
   6: is what lets human approval live in the CLI instead of a graph interrupt.
   7: 
   8: Storage, the thread lock and the apply/revert engine come from
   9: ``loop_graph_core`` (``store`` / ``session`` / ``toolkit.apply``); this module
  10: keeps the thread-shaped glue and the bugfix-loop specific extensions: the
  11: ``schema_version`` stamp with its migration table, ``BUGFIX_THREAD_LOCK_TIMEOUT``
  12: handling, the file-based repository lock, and the ``mode`` based human gate.
  13: """
  14: 
  15: from __future__ import annotations
  16: 
  17: import json
  18: import math
  19: import os
  20: import re
  21: import shutil
  22: import stat
  23: import sys
  24: import threading
  25: import time
  26: import uuid
  27: from contextlib import ExitStack, contextmanager
  28: from pathlib import Path
  29: 
  30: from loop_graph_core import session as _session
  31: from loop_graph_core import store as _store
  32: from loop_graph_core.toolkit import apply as _patch_apply
  33: 
  34: from .graph import build_graph, router_targets
  35: from .llm import get_llm
  36: from .nodes import DEFAULT_MAX_ATTEMPTS
  37: from .task import DagSpec, TaskSpec, check_task_types as _check_task_types, validate_dag
  38: from .tools import patch_unavailable_reason, safe_repo_path
  39: 
  40: THREADS_DIRNAME = ".bugfix-loop"
  41: 
  42: #: Version of the on-disk ``state.json`` schema.  Threads written before the
  43: #: field existed are treated as version 1.  Bump this whenever a persisted
  44: #: field changes shape and register a migration step below.
  45: STATE_SCHEMA_VERSION = 1
  46: 
  47: #: Migration steps keyed by the version they upgrade *from* (v -> v + 1).
  48: _STATE_MIGRATIONS: dict[int, object] = {}
  49: 
  50: #: No state size cap locally: the upstream default guard (256 KB) would
  51: #: reject states this project has always been able to persist.
  52: _UNLIMITED_STATE_BYTES = sys.maxsize
  53: 
  54: 
  55: #: thread ids become directory names: path-safe characters only, no ``..``.
  56: THREAD_ID_RE = re.compile(r"[A-Za-z0-9._-]+")
  57: THREAD_ID_MAX_LEN = 60
  58: 
  59: #: Lock file living next to ``state.json``; never part of the thread payload.
  60: LOCK_FILENAME = _store.LOCK_FILE
  61: 
  62: #: Default upper bound (seconds) for waiting on a thread lock.
  63: DEFAULT_THREAD_LOCK_TIMEOUT = _store.DEFAULT_LOCK_TIMEOUT_S
  64: 
  65: #: Upper bound for the in-process mutex wait (see ``file_lock``): keeps huge
  66: #: finite timeouts from overflowing ``threading.Lock.acquire``.
  67: _MAX_MUTEX_WAIT = 3600.0
  68: 
  69: #: Fields surfaced to CLI consumers; everything else stays in state.json.
  70: _RESULT_FIELDS = (
  71:     "status",
  72:     "thread_id",
  73:     "attempts",
  74:     "verify_ok",
  75:     "category",
  76:     "severity",
  77:     "review_verdict",
  78:     "patch_files",
  79:     "report",
  80:     "artifacts",
  81: )
  82: 
  83: #: Task fields that must be strings when present (validated in task.py).
  84: 
  85: #: Optional project-level config (task fields always win over it).
  86: PROJECT_CONFIG_FILENAME = ".bugfix-loop.toml"
  87: 
  88: 
  89: # --------------------------------------------------------------------------- #
  90: # paths
  91: # --------------------------------------------------------------------------- #
  92: 
  93: def threads_root(home: str | Path) -> Path:
  94:     return _store.threads_root(Path(home).expanduser(), THREADS_DIRNAME)
  95: 
  96: 
  97: def validate_thread_id(thread_id: str) -> str:
  98:     """Reject thread ids that could escape the threads directory or overflow it.
  99: 
 100:     Kept local instead of ``store.validate_thread_id``: this project caps ids
 101:     at 60 characters and forbids ``..`` anywhere, while the upstream regex
 102:     allows up to 64 and only rejects ids that fail its pattern.
 103:     """
 104:     if (
 105:         not isinstance(thread_id, str)
 106:         or not THREAD_ID_RE.fullmatch(thread_id)
 107:         or ".." in thread_id
 108:     ):
 109:         raise ValueError(
 110:             f"invalid thread id: {thread_id!r} "
 111:             "(allowed: letters, digits, '.', '_', '-'; '..' is forbidden)"
 112:         )
 113:     if len(thread_id) > THREAD_ID_MAX_LEN:
 114:         raise ValueError(
 115:             f"invalid thread id: {len(thread_id)} characters exceeds the limit of "
 116:             f"{THREAD_ID_MAX_LEN}"
 117:         )
 118:     return thread_id
 119: 
 120: 
 121: def thread_dir(home: str | Path, thread_id: str) -> Path:
 122:     return threads_root(home) / validate_thread_id(thread_id)
 123: 
 124: 
 125: def state_path(home: str | Path, thread_id: str) -> Path:
 126:     return thread_dir(home, thread_id) / _store.STATE_FILE
 127: 
 128: 
 129: def thread_lock_path(home: str | Path, thread_id: str) -> Path:
 130:     return thread_dir(home, thread_id) / LOCK_FILENAME
 131: 
 132: 
 133: # --------------------------------------------------------------------------- #
 134: # cross-process thread lock
 135: # --------------------------------------------------------------------------- #
 136: #
 137: # ``state.json`` writes are atomic, but every read-modify-write (resume, run)
 138: # still needs mutual exclusion.  The lock is an advisory OS lock on
 139: # ``<thread_dir>/.lock``: released automatically when the process dies, so a
 140: # crashed holder never leaves a stale lock behind.
 141: #
 142: # ``thread_lock`` (below the helpers) is loop_graph_core's implementation.
 143: # The bare-file lock kept here backs the repository lock
 144: # (``repo_lock_path``) and the machine-global device locks
 145: # (``adapters.device_lock_path``): upstream only models a lock on
 146: # ``<directory>/.lock``, not an arbitrary lock file.
 147: 
 148: if os.name == "nt":  # Windows branch: exercised by the windows-latest CI job
 149:     import msvcrt
 150: 
 151:     _LOCK_IMPL = "msvcrt"
 152: 
 153:     def _try_lock(fd: int) -> None:
 154:         os.lseek(fd, 0, os.SEEK_SET)
 155:         # Lock a byte that exists (same as loop_graph_core.store): writing to an
 156:         # empty file avoids locking a region past EOF, which another holder's
 157:         # byte-range lock would reject with PermissionError on write.
 158:         if os.fstat(fd).st_size == 0:
 159:             os.write(fd, b"\0")
 160:             os.lseek(fd, 0, os.SEEK_SET)
 161:         msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
 162: 
 163:     def _release_lock(fd: int) -> None:
 164:         os.lseek(fd, 0, os.SEEK_SET)
 165:         msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
 166: 
 167: else:
 168:     import fcntl
 169: 
 170:     _LOCK_IMPL = "fcntl"
 171: 
 172:     def _try_lock(fd: int) -> None:
 173:         fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
 174: 
 175:     def _release_lock(fd: int) -> None:
 176:         fcntl.flock(fd, fcntl.LOCK_UN)
 177: 
 178: 
 179: def _coerce_timeout(
 180:     value, default: float = DEFAULT_THREAD_LOCK_TIMEOUT
 181: ) -> float:
 182:     """Accept only finite, non-negative timeouts; anything else falls back."""
 183:     try:
 184:         number = float(value)
 185:     except (TypeError, ValueError):
 186:         return default
 187:     return number if math.isfinite(number) and number >= 0 else default
 188: 
 189: 
 190: def _thread_lock_timeout() -> float:
 191:     raw = os.environ.get("BUGFIX_THREAD_LOCK_TIMEOUT", "").strip()
 192:     return _coerce_timeout(raw or None, DEFAULT_THREAD_LOCK_TIMEOUT)
 193: 
 194: 
 195: #: Per-path mutexes serialising threads of *this* process.  OS advisory locks
 196: #: alone are not a reliable intra-process mutex: ``flock`` is per open file
 197: #: description and Windows ``msvcrt`` byte-range locks are granted per handle,
 198: #: so two threads opening the same lock file can both believe they hold it.
 199: #: Keys are normalised paths; the dict is bounded by the number of distinct
 200: #: lock files a process ever touches.
 201: _process_locks: dict[str, threading.Lock] = {}
 202: _process_locks_guard = threading.Lock()
 203: 
 204: 
 205: def _process_lock_for(path: Path) -> threading.Lock:
 206:     """One mutex per lock-file path (case-insensitive on Windows)."""
 207:     key = os.path.normcase(os.path.abspath(os.fspath(path)))
 208:     with _process_locks_guard:
 209:         lock = _process_locks.get(key)
 210:         if lock is None:
 211:             lock = _process_locks[key] = threading.Lock()
 212:         return lock
 213: 
 214: 
 215: def _same_inode(fd: int, path: Path) -> bool:
 216:     """True when the open ``fd`` still refers to the file at ``path``."""
 217:     try:
 218:         on_disk = os.stat(path)
 219:     except FileNotFoundError:
 220:         return False
 221:     held = os.fstat(fd)
 222:     return (on_disk.st_dev, on_disk.st_ino) == (held.st_dev, held.st_ino)
 223: 
 224: 
 225: def _acquire_lock(path: Path, *, timeout: float) -> int:
 226:     """Open and lock ``path``, retrying across concurrent directory cleanup.
 227: 
 228:     The parent directory is (re)created on every attempt: an empty-thread
 229:     cleanup may remove it between our ``mkdir`` and ``os.open``, or even
 230:     between ``os.mkdir``'s ``EEXIST`` and pathlib's ``is_dir()`` confirmation
 231:     (which surfaces as ``FileExistsError``).  Both races are retried within
 232:     the same finite deadline instead of leaking a non-deadline exception; a
 233:     lock file unlinked while we waited is detected by the inode re-check.
 234:     """
 235:     deadline = time.monotonic() + timeout
 236:     delay = 0.01
 237:     while True:
 238:         try:
 239:             path.parent.mkdir(parents=True, exist_ok=True)
 240:             fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
 241:         except (FileNotFoundError, FileExistsError):
 242:             remaining = deadline - time.monotonic()
 243:             if remaining <= 0:
 244:                 raise TimeoutError(
 245:                     f"timed out after {timeout:g}s waiting for the file lock: {path}"
 246:                 ) from None
 247:             time.sleep(min(delay, remaining))
 248:             delay = min(0.2, delay * 2)
 249:             continue
 250:         try:
 251:             while True:
 252:                 try:
 253:                     _try_lock(fd)
 254:                     break
 255:                 except OSError:
 256:                     remaining = deadline - time.monotonic()
 257:                     if remaining <= 0:
 258:                         raise TimeoutError(
 259:                             f"timed out after {timeout:g}s waiting for the file "
 260:                             f"lock: {path}"
 261:                         ) from None
 262:                     time.sleep(min(delay, remaining))
 263:                     delay = min(0.2, delay * 2)
 264:             if _same_inode(fd, path):
 265:                 return fd
 266:         except BaseException:
 267:             os.close(fd)
 268:             raise
 269:         # The lock file was removed while we waited (empty-thread cleanup):
 270:         # retry on whatever now lives at the path instead of a stale inode.
 271:         _release_lock(fd)
 272:         os.close(fd)
 273:         if time.monotonic() >= deadline:
 274:             raise TimeoutError(
 275:                 f"timed out after {timeout:g}s waiting for the file lock: {path}"
 276:             )
 277: 
 278: 
 279: @contextmanager
 280: def file_lock(path: str | Path, *, timeout: float = DEFAULT_THREAD_LOCK_TIMEOUT):
 281:     """Hold an exclusive advisory lock on ``path`` for the duration of the block.
 282: 
 283:     Takes a process-wide mutex for the path first (OS locks do not reliably
 284:     exclude threads of one process, see ``_process_lock_for``), then polls a
 285:     non-blocking OS lock (``fcntl.flock`` on POSIX, ``msvcrt.locking`` on
 286:     Windows).  Raises ``TimeoutError`` once ``timeout`` seconds elapse.
 287:     """
 288:     path = Path(path)
 289:     timeout = _coerce_timeout(timeout, DEFAULT_THREAD_LOCK_TIMEOUT)
 290:     deadline = time.monotonic() + timeout
 291:     mutex = _process_lock_for(path)
 292:     # The mutex only spans a short critical section, and Lock.acquire()
 293:     # overflows on huge finite timeouts (it converts them to a platform
 294:     # timestamp), so the wait is clamped instead of unbounded.
 295:     if not mutex.acquire(timeout=min(timeout, _MAX_MUTEX_WAIT)):
 296:         raise TimeoutError(
 297:             f"timed out after {timeout:g}s waiting for the file lock: {path}"
 298:         )
 299:     try:
 300:         fd = _acquire_lock(path, timeout=max(0.0, deadline - time.monotonic()))
 301:         try:
 302:             yield path
 303:         finally:
 304:             _release_lock(fd)
 305:             os.close(fd)
 306:     finally:
 307:         mutex.release()
 308: 
 309: 
 310: def _remove_unused_thread_dir(lock_path: Path) -> None:
 311:     """Drop ``<thread_dir>/.lock`` + the dir when no state was ever written.
 312: 
 313:     Runs while the lock is still held: waiters notice the unlinked inode and
 314:     retry on the fresh path (see ``_acquire_lock``), so the lock cannot split
 315:     into two independent inodes.  Best effort: on Windows an open lock file
 316:     cannot be deleted.
 317:     """
 318:     directory = lock_path.parent
 319:     try:
 320:         if (directory / _store.STATE_FILE).exists():
 321:             return
 322:         if any(child.name != LOCK_FILENAME for child in directory.iterdir()):
 323:             return
 324:         try:
 325:             lock_path.unlink()
 326:         except OSError:
 327:             return
 328:         directory.rmdir()
 329:     except OSError:
 330:         pass
 331: 
 332: 
 333: @contextmanager
 334: def thread_lock(
 335:     home: str | Path,
 336:     thread_id: str,
 337:     *,
 338:     timeout: float | None = None,
 339:     cleanup_if_unused: bool = False,
 340: ):
 341:     """Serialise read-modify-write access to one thread's state.
 342: 
 343:     Thin wrapper over ``loop_graph_core.store.thread_lock`` (same
 344:     ``<thread_dir>/.lock`` advisory lock).  ``timeout`` defaults to
 345:     ``BUGFIX_THREAD_LOCK_TIMEOUT`` (seconds, default 10); non-finite or
 346:     negative values fall back to the default.  With ``cleanup_if_unused`` the
 347:     thread directory is removed again when the block ends without a
 348:     ``state.json`` (so probing a missing thread leaves no ``<thread_id>/.lock``
 349:     behind).
 350:     """
 351:     thread_id = validate_thread_id(thread_id)
 352:     lock_timeout = (
 353:         _thread_lock_timeout()
 354:         if timeout is None
 355:         else _coerce_timeout(timeout, DEFAULT_THREAD_LOCK_TIMEOUT)
 356:     )
 357:     path = thread_lock_path(home, thread_id)
 358:     with ExitStack() as stack:
 359:         try:
 360:             stack.enter_context(
 361:                 _store.thread_lock(
 362:                     path.parent,
 363:                     timeout_s=lock_timeout,
 364:                     cleanup_if_unused=cleanup_if_unused,
 365:                 )
 366:             )
 367:         except _store.LockTimeoutError as exc:
 368:             raise TimeoutError(
 369:                 f"timed out after {lock_timeout:g}s waiting for thread "
 370:                 f"{thread_id!r} lock: {path}"
 371:             ) from exc
 372:         yield path
 373: 
 374: 
 375: # --------------------------------------------------------------------------- #
 376: # task input / thread ids
 377: # --------------------------------------------------------------------------- #
 378: 
 379: def load_project_config(repo: str | Path) -> dict:
 380:     """Read ``<repo>/.bugfix-loop.toml`` into task-field-shaped defaults.
 381: 
 382:     Recognised keys (all optional)::
 383: 
 384:         [test]
 385:         timeout = 600        # -> test_timeout
 386:         repeat = 3           # -> repeat
 387:         adapter = "shell"    # -> adapter
 388:         ignore = ["Library", "Temp"]  # -> ignore
 389: 
 390:         [dag]                # -> dag (per-task stage graph, #30)
 391:         entry = "intake"
 392:         [[dag.nodes]]
 393:         stage = "intake"
 394:         # ...
 395: 
 396:     Task fields always win over these defaults.  On Python 3.10 (no
 397:     ``tomllib``) the config is skipped with a stderr warning instead of
 398:     failing the run.
 399:     """
 400:     path = Path(repo).expanduser() / PROJECT_CONFIG_FILENAME
 401:     if not path.is_file():
 402:         return {}
 403:     try:
 404:         import tomllib
 405:     except ModuleNotFoundError:  # Python 3.10: no stdlib TOML parser
 406:         print(
 407:             f"bugfix-loop: warning: {PROJECT_CONFIG_FILENAME} ignored "
 408:             "(TOML config needs Python 3.11+)",
 409:             file=sys.stderr,
 410:         )
 411:         return {}
 412:     try:
 413:         data = tomllib.loads(path.read_text(encoding="utf-8"))
 414:     except (OSError, ValueError) as exc:
 415:         raise ValueError(f"cannot read {path}: {exc}") from exc
 416:     test = data.get("test") or {}
 417:     if not isinstance(test, dict):
 418:         raise ValueError(f"{path}: [test] must be a table")
 419:     config: dict = {}
 420:     for key, field in (("timeout", "test_timeout"), ("repeat", "repeat"), ("adapter", "adapter")):
 421:         if key in test:
 422:             config[field] = test[key]
 423:     if "ignore" in test:
 424:         config["ignore"] = test["ignore"]
 425:     dag = data.get("dag")
 426:     if dag is not None:
 427:         if not isinstance(dag, dict):
 428:             raise ValueError(f"{path}: [dag] must be a table")
 429:         config["dag"] = dag
 430:     return config
 431: 
 432: 
 433: def _apply_project_config(task: dict, config: dict) -> dict:
 434:     """Fill task fields from project config (explicit task fields win)."""
 435:     merged = dict(task)
 436:     for key, value in config.items():
 437:         merged.setdefault(key, value)
 438:     return merged
 439: 
 440: 
 441: def load_task(path: str | Path) -> dict:
 442:     """Read a task JSON file, fill defaults and validate field types.
 443: 
 444:     ``bug`` is only type-checked here; its *presence* is validated by the
 445:     intake node rather than here: an invalid task still opens a thread and
 446:     ends with ``status == "failed"`` (with the reason in ``log``) instead of
 447:     crashing.
 448:     """
 449:     path = Path(path)
 450:     data = json.loads(path.read_text(encoding="utf-8"))
 451:     if not isinstance(data, dict):
 452:         raise ValueError(f"task file must contain a JSON object: {path}")
 453:     data.setdefault("repo", ".")
 454:     data.setdefault("allow_write", False)
 455:     _check_task_types(data)
 456:     return data
 457: 
 458: 
 459: def _sanitize_component(value: str) -> str:
 460:     """Turn arbitrary text into one safe thread-id component."""
 461:     cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", value)
 462:     cleaned = re.sub(r"\.{2,}", "-", cleaned)  # '..' would read as a path escape
 463:     return cleaned[:THREAD_ID_MAX_LEN] or "task"
 464: 
 465: 
 466: def new_thread_id(task: dict) -> str:
 467:     base = _sanitize_component(str(task.get("task_id") or "task"))
 468:     stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
 469:     suffix = f"-{stamp}-{uuid.uuid4().hex[:8]}"
 470:     # Keep the whole id within THREAD_ID_MAX_LEN (the suffix is fixed-length).
 471:     return f"{base[: THREAD_ID_MAX_LEN - len(suffix)]}{suffix}"
 472: 
 473: 
 474: def _recursion_limit(state: dict) -> int:
 475:     """LangGraph counts super-steps; budget scales with the retry allowance."""
 476:     max_attempts = state.get("max_attempts") or DEFAULT_MAX_ATTEMPTS
 477:     return 16 + int(max_attempts) * 6
 478: 
 479: 
 480: # --------------------------------------------------------------------------- #
 481: # state persistence
 482: # --------------------------------------------------------------------------- #
 483: 
 484: def save_state(home: str | Path, thread_id: str, state: dict) -> Path:
 485:     """Persist ``state`` atomically, minus private keys (e.g. ``_llm``).
 486: 
 487:     The serialisable view comes from ``loop_graph_core.session`` and the
 488:     atomic write from ``loop_graph_core.store``; stamping ``schema_version``
 489:     is this project's extension.
 490:     """
 491:     try:
 492:         clean = _session.persistable_state(state)
 493:     except _session.SessionError as exc:
 494:         raise ValueError(str(exc)) from exc
 495:     clean["schema_version"] = STATE_SCHEMA_VERSION
 496:     path = state_path(home, thread_id)
 497:     _store.save_state(path.parent, clean, max_bytes=_UNLIMITED_STATE_BYTES)
 498:     return path
 499: 
 500: 
 501: def _thread_not_found(home: str | Path, thread_id: str) -> FileNotFoundError:
 502:     path = state_path(home, thread_id)
 503:     return FileNotFoundError(
 504:         f"thread {thread_id!r} not found: {path} does not exist "
 505:         f"(threads live under {threads_root(home)})"
 506:     )
 507: 
 508: 
 509: def load_state(home: str | Path, thread_id: str) -> dict:
 510:     path = state_path(home, thread_id)
 511:     if not path.is_file():
 512:         raise _thread_not_found(home, thread_id)
 513:     return migrate_state(_store.load_state(thread_dir(home, thread_id)), thread_id)
 514: 
 515: 
 516: def migrate_state(state: dict, thread_id: str = "?") -> dict:
 517:     """Upgrade ``state`` to :data:`STATE_SCHEMA_VERSION`, or refuse loudly.
 518: 
 519:     A missing version means a legacy thread (version 1).  Newer versions are
 520:     rejected instead of being silently misread, and every downgrade step must
 521:     exist in ``_STATE_MIGRATIONS``.
 522:     """
 523:     version = state.get("schema_version", 1)
 524:     if isinstance(version, bool) or not isinstance(version, int) or version < 1:
 525:         raise ValueError(
 526:             f"thread {thread_id!r} has an invalid schema_version: {version!r}"
 527:         )
 528:     if version > STATE_SCHEMA_VERSION:
 529:         raise ValueError(
 530:             f"thread {thread_id!r} was written by a newer bugfix-loop "
 531:             f"(schema_version={version}, this build supports up to "
 532:             f"{STATE_SCHEMA_VERSION}); upgrade the CLI to open it"
 533:         )
 534:     migrated = dict(state)
 535:     while version < STATE_SCHEMA_VERSION:
 536:         step = _STATE_MIGRATIONS.get(version)
 537:         if step is None:
 538:             raise ValueError(
 539:                 f"thread {thread_id!r} has schema_version={version} but no "
 540:                 f"migration step to {version + 1} is registered"
 541:             )
 542:         migrated = step(migrated)
 543:         version += 1
 544:     migrated["schema_version"] = STATE_SCHEMA_VERSION
 545:     # Older checkpoints have no blackboard: a node's first patch must still go
 546:     # through merge_shared (size limit, versioning), not a raw assignment.
 547:     migrated.setdefault("shared", {"version": 0, "values": {}, "history": []})
 548:     return migrated
 549: 
 550: 
 551: # --------------------------------------------------------------------------- #
 552: # runner
 553: # --------------------------------------------------------------------------- #
 554: 
 555: def to_result(state: dict) -> dict:
 556:     return _session.project(state, _RESULT_FIELDS)
 557: 
 558: 
 559: def _failed_snapshot(state: dict, exc: BaseException) -> dict:
 560:     """State persisted when the graph (or its setup) blows up mid-run."""
 561:     log = list(state.get("log") or [])
 562:     log.append(f"invoke_error: {type(exc).__name__}: {exc}")
 563:     return {**state, "status": "failed", "log": log}
 564: 
 565: 
 566: def _save_failure_snapshot(
 567:     home: str | Path, thread_id: str, state: dict, exc: BaseException
 568: ) -> None:
 569:     """Best-effort snapshot; a failing save must never mask the original error."""
 570:     try:
 571:         save_state(home, thread_id, _failed_snapshot(state, exc))
 572:     except Exception as save_exc:  # noqa: BLE001 - the original exception wins
 573:         print(
 574:             f"bugfix-loop: error: could not persist the failure snapshot for "
 575:             f"thread {thread_id!r}: {save_exc}",
 576:             file=sys.stderr,
 577:         )
 578: 
 579: 
 580: # ``run_task`` / ``resume`` stay local instead of using ``session.run_thread``
 581: # / ``resume_thread``: this project's human gate is the ``mode`` field (fix /
 582: # finalize / rework) rather than ``entry_mode``, the failure snapshot keeps its
 583: # ``invoke_error`` audit line, and a thread conflict must stay a ``ValueError``
 584: # -- all part of the CLI/state contract.  The reusable pieces (persistable
 585: # view, result projection, thread lock, atomic state writes) are the
 586: # framework's.
 587: 
 588: def _opencode_session_id() -> str:
 589:     """Session id injected by OpenCode's shell tool (empty outside OpenCode)."""
 590:     return (os.environ.get("OPENCODE_SESSION_ID") or "").strip()
 591: 
 592: 
 593: def _dag_from_state(state: dict):
 594:     """The DAG persisted in a thread's state (None = the default graph)."""
 595:     raw = state.get("dag")
 596:     return DagSpec.from_dict(raw) if raw else None
 597: 
 598: 
 599: def run_task(
 600:     task_path: str | Path,
 601:     home: str | Path = ".",
 602:     thread_id: str | None = None,
 603:     auto_approve: bool = False,
 604:     max_attempts: int | None = None,
 605:     llm=None,
 606:     session_id: str | None = None,
 607: ) -> dict:
 608:     """Run one task to a terminal state (or the human gate) and persist it.
 609: 
 610:     ``session_id`` records the OpenCode session that launched the run so the
 611:     TUI plugin can attribute the thread (default: ``OPENCODE_SESSION_ID``).
 612:     """
 613:     task = load_task(task_path)
 614:     task = _apply_project_config(task, load_project_config(task.get("repo") or "."))
 615:     _check_task_types(task)
 616:     spec = TaskSpec.from_task_dict(task)
 617:     # The state keeps the resolved budget (load_task no longer injects it, so
 618:     # the explicit flag stays truthful -- rev32 M3).
 619:     task.setdefault("max_attempts", spec.max_attempts)
 620:     if spec.dag is not None:
 621:         # Fail before opening a thread: a bad DAG is a task error, not a run.
 622:         # A cyclic DAG needs an explicit retry budget (rev31 M3).
 623:         validate_dag(
 624:             spec.dag,
 625:             max_attempts=spec.max_attempts if spec.max_attempts_explicit else None,
 626:             router_targets=router_targets(),
 627:         )
 628:     if max_attempts is not None:
 629:         if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
 630:             raise ValueError(f"max_attempts must be an int >= 1, got {max_attempts!r}")
 631:         task["max_attempts"] = max_attempts
 632:     thread_id = validate_thread_id(thread_id or new_thread_id(task))
 633:     artifacts_dir = thread_dir(home, thread_id)
 634:     with thread_lock(home, thread_id):
 635:         # ``.lock`` itself lives in this directory and must not count as payload.
 636:         if artifacts_dir.exists() and any(
 637:             child.name != LOCK_FILENAME for child in artifacts_dir.iterdir()
 638:         ):
 639:             raise ValueError(
 640:                 f"thread directory already exists and is not empty: {artifacts_dir}; "
 641:                 "pick another thread id"
 642:             )
 643:         artifacts_dir.mkdir(parents=True, exist_ok=True)
 644: 
 645:         state = {
 646:             **task,
 647:             "mode": "fix",
 648:             "attempts": 0,
 649:             "thread_id": thread_id,
 650:             "artifacts_dir": str(artifacts_dir),
 651:             "artifacts": [],
 652:             "log": [],
 653:         }
 654:         # Attribution is written from trusted sources only: a task.json field
 655:         # must never impersonate an OpenCode session (review rev22, M1).
 656:         state.pop("session_id", None)
 657:         # A task.json cannot pre-seed the blackboard either (rev31 M5): the
 658:         # initial board is always empty, so every write goes through the reducer.
 659:         state.pop("shared", None)
 660:         state["shared"] = {"version": 0, "values": {}, "history": []}
 661:         recorded_session = _opencode_session_id() if session_id is None else session_id.strip()
 662:         if recorded_session:
 663:             state["session_id"] = recorded_session
 664:         if spec.dag is not None:
 665:             # Persist the actual DAG so inspect / resume use the same graph.
 666:             state["dag"] = spec.dag.to_dict()
 667:         # The plugin compares this absolute path; task repo may stay "." (M5).
 668:         state["project_dir"] = str(Path(task.get("repo") or ".").expanduser().resolve())
 669:         # Checkpoint the thread before the graph runs so a crash mid-invoke
 670:         # still leaves something on disk (overwritten by the failure snapshot).
 671:         save_state(home, thread_id, state)
 672: 
 673:         config = {"recursion_limit": _recursion_limit(state)}
 674:         try:
 675:             active_llm = llm or get_llm()
 676:             state["llm_provider"] = getattr(active_llm, "name", None) or type(active_llm).__name__
 677:             graph = build_graph(active_llm, dag=spec.dag)
 678:             result = graph.invoke(state, config=config)
 679:             if auto_approve and result.get("status") == "awaiting_approval":
 680:                 result = graph.invoke({**result, "mode": "finalize"}, config=config)
 681:         except Exception as exc:
 682:             # The snapshot save happens while the thread lock is still held.
 683:             _save_failure_snapshot(home, thread_id, state, exc)
 684:             raise
 685: 
 686:         save_state(home, thread_id, result)
 687:     return to_result(result)
 688: 
 689: 
 690: def resume(
 691:     thread_id: str,
 692:     approved: bool,
 693:     reason: str = "",
 694:     home: str | Path = ".",
 695:     llm=None,
 696: ) -> dict:
 697:     """Human decision on a gated thread: approve 闁?finalize, reject 闁?rework."""
 698:     thread_id = validate_thread_id(thread_id)
 699:     # The existence decision lives inside the lock: a concurrent ``run`` may
 700:     # still be initialising this thread (lock held, state not yet written).
 701:     # ``cleanup_if_unused`` removes a freshly created empty thread dir again
 702:     # when there turns out to be no state to resume.
 703:     with thread_lock(home, thread_id, cleanup_if_unused=True):
 704:         state = load_state(home, thread_id)
 705:         if state.get("status") != "awaiting_approval":
 706:             raise ValueError(
 707:                 f"thread {thread_id!r} is not awaiting approval "
 708:                 f"(status={state.get('status')!r}); nothing to resume"
 709:             )
 710:         # Never trust the persisted path: it may come from another machine/home.
 711:         state["artifacts_dir"] = str(thread_dir(home, thread_id))
 712:         if approved:
 713:             state["mode"] = "finalize"
 714:         else:
 715:             state["mode"] = "rework"
 716:             state["attempts"] = int(state.get("attempts", 0)) + 1
 717:             state["reject_reason"] = reason
 718:             state["verify_ok"] = False
 719:             state["review_verdict"] = ""
 720:             state["review_notes"] = ""
 721:             note = f"rejected by reviewer: {reason}" if reason else "rejected by reviewer"
 722:             previous = str(state.get("verify_output") or "")
 723:             state["verify_output"] = f"{previous}\n{note}".strip()
 724:             # Append-only audit trail; ``reject_reason`` only keeps the latest.
 725:             state["log"] = [*(state.get("log") or []), f"resume: {note}"]
 726: 
 727:         config = {"recursion_limit": _recursion_limit(state)}
 728:         try:
 729:             graph = build_graph(llm or get_llm(), dag=_dag_from_state(state))
 730:             result = graph.invoke(state, config=config)
 731:         except Exception as exc:
 732:             _save_failure_snapshot(home, thread_id, state, exc)
 733:             raise
 734: 
 735:         save_state(home, thread_id, result)
 736:     return to_result(result)
 737: 
 738: 
 739: def inspect(thread_id: str, home: str | Path = ".") -> dict:
 740:     """Compact thread summary (status + last 10 log lines)."""
 741:     thread_id = validate_thread_id(thread_id)
 742:     state = load_state(home, thread_id)
 743:     log = state.get("log") or []
 744:     return {
 745:         "thread_id": thread_id,
 746:         "status": state.get("status"),
 747:         "attempts": state.get("attempts"),
 748:         "category": state.get("category"),
 749:         "review_verdict": state.get("review_verdict"),
 750:         "report": state.get("report"),
 751:         "artifacts": state.get("artifacts"),
 752:         "artifact_manifest": state.get("artifact_manifest") or [],
 753:         "log": log[-10:],
 754:     }
 755: 
 756: 
 757: # --------------------------------------------------------------------------- #
 758: # patch application (apply subcommand)
 759: # --------------------------------------------------------------------------- #
 760: #
 761: # Applying a patch writes the repository, so it needs two locks: the thread
 762: # lock (state is read-modify-written) and a repo-scoped lock shared by every
 763: # thread that targets the same repository.  Lock order is always
 764: # thread -> repo in every entry point, never the reverse.
 765: #
 766: # ``_apply_locked`` composes the upstream ``toolkit.apply`` helpers
 767: # (validation, backend cross-check, manifest, backups, rollback, mode fix-up)
 768: # rather than calling ``apply_patch`` wholesale: the thread state
 769: # (``apply_output`` / ``backup_dir`` / applied flags) is committed under the
 770: # same lock, and the check/apply commands stay visible step by step in the
 771: # CLI output.
 772: 
 773: #: Directory (under ``<home>/.bugfix-loop``) holding repo-scoped lock files.
 774: LOCKS_DIRNAME = _store.LOCKS_DIRNAME
 775: 
 776: #: Directory (under a thread dir) holding per-apply manifests and backups.
 777: BACKUP_DIRNAME = "backup"
 778: 
 779: #: Git file modes this project is willing to materialise.
 780: _MODE_TO_CHMOD = _patch_apply.MODE_TO_CHMOD
 781: 
 782: #: The apply/revert engine lives in ``loop_graph_core.toolkit.apply``; these
 783: #: aliases keep the historical private names used by the glue below (and by
 784: #: the tests) while the implementation itself is upstream.
 785: _file_mode = _patch_apply._file_mode
 786: _assert_no_symlink = _patch_apply._assert_no_symlink
 787: _validate_patch_for_apply = _patch_apply._validate_patch_for_apply
 788: _run_patch_cmd = _patch_apply._run_patch_cmd
 789: _patch_commands = _patch_apply._patch_commands
 790: _backend_targets = _patch_apply._backend_targets
 791: _manifest_item = _patch_apply._manifest_item
 792: _verify_backup = _patch_apply._verify_backup
 793: _rollback = _patch_apply._rollback
 794: 
 795: 
 796: def repo_lock_path(home: str | Path, repo: str | Path) -> Path:
 797:     """Lock file serialising apply/revert across threads on one repository.
 798: 
 799:     ``store.repo_lock_dir`` derives the same ``locks/repo-<sha256[:16]>`` path
 800:     from the resolved repository; the ``.lock`` suffix keeps this project's
 801:     single-file lock (a directory lock would not exclude an older process
 802:     still running against the same repository).
 803:     """
 804:     lock_dir = _store.repo_lock_dir(
 805:         Path(home).expanduser(), Path(repo), app_dir=THREADS_DIRNAME
 806:     )
 807:     return lock_dir.with_name(f"{lock_dir.name}.lock")
 808: 
 809: 
 810: def _mode_matches(path: Path, mode: int) -> bool:
 811:     """True when ``path`` carries ``mode`` (on Windows: the read-only bit).
 812: 
 813:     Windows has no POSIX permission bits: ``chmod`` only toggles the
 814:     read-only flag and ``stat`` reports a synthetic mode (0o666 writable /
 815:     0o444 read-only).  Comparing full modes there would reject every write,
 816:     so only the one bit the platform actually stores is asserted.
 817:     """
 818:     actual = _file_mode(path)
 819:     if os.name == "nt":
 820:         return bool(actual & stat.S_IWRITE) == bool(mode & stat.S_IWRITE)
 821:     return actual == mode
 822: 
 823: 
 824: def _revert_locked(
 825:     thread_id: str, home: str | Path, state: dict, repo: Path, dry_run: bool
 826: ) -> dict:
 827:     """Restore the repository from the thread's backup manifest.
 828: 
 829:     The restore engine is upstream ``toolkit.apply.revert_patch``; the checks
 830:     kept here are the thread-shaped ones: the persisted ``backup_dir`` must
 831:     stay under this thread's backup root, and the dry-run result reports
 832:     ``state["applied"]`` (the manifest has no such field).
 833:     """
 834:     backup_raw = state.get("backup_dir")
 835:     if not backup_raw:
 836:         raise ValueError(f"thread {thread_id!r} has no backup manifest to revert from")
 837:     backup_root = (thread_dir(home, thread_id) / BACKUP_DIRNAME).resolve()
 838:     backup_dir = Path(backup_raw).expanduser().resolve()
 839:     # The persisted path is not trusted: it must stay under this thread's
 840:     # backup root (protects against a tampered state/manifest).
 841:     if backup_dir != backup_root and backup_root not in backup_dir.parents:
 842:         raise ValueError(
 843:             f"backup_dir escapes the thread backup root: {backup_dir} "
 844:             f"(expected under {backup_root})"
 845:         )
 846:     manifest_path = backup_dir / _patch_apply.MANIFEST_FILE
 847:     if not manifest_path.is_file():
 848:         raise ValueError(f"backup manifest not found: {manifest_path}")
 849: 
 850:     result = _patch_apply.revert_patch(
 851:         repo,
 852:         # Address exactly ``backup_dir/manifest.json`` (already vetted above);
 853:         # the upstream helper takes a root plus an apply id.
 854:         backup_root=backup_dir.parent,
 855:         apply_id=backup_dir.name,
 856:         dry_run=dry_run,
 857:         allow_write=state.get("allow_write") is True,
 858:     )
 859:     if dry_run:
 860:         return {
 861:             "thread_id": thread_id,
 862:             "applied": bool(state.get("applied")),
 863:             "dry_run": True,
 864:             "files": list(result.files),
 865:             "output": result.output,
 866:         }
 867: 
 868:     state = dict(state)
 869:     state["applied"] = False
 870:     state["applied_files"] = []
 871:     state["apply_output"] = result.output
 872:     save_state(home, thread_id, state)
 873:     return {
 874:         "thread_id": thread_id,
 875:         "applied": False,
 876:         "dry_run": False,
 877:         "files": list(result.files),
 878:         "output": result.output,
 879:     }
 880: 
 881: 
 882: def _apply_locked(
 883:     thread_id: str,
 884:     home: str | Path,
 885:     state: dict,
 886:     repo: Path,
 887:     *,
 888:     dry_run: bool,
 889:     revert: bool,
 890: ) -> dict:
 891:     if state.get("status") != "done":
 892:         raise ValueError(
 893:             f"thread {thread_id!r} is not done (status={state.get('status')!r}); "
 894:             "only approved, finished threads can be applied"
 895:         )
 896:     if state.get("approved") is not True:
 897:         raise ValueError(
 898:             f"thread {thread_id!r} is not approved (approved={state.get('approved')!r})"
 899:         )
 900:     if not dry_run and state.get("allow_write") is not True:
 901:         raise ValueError(
 902:             f"allow_write is not enabled for thread {thread_id!r}; refusing to write"
 903:         )
 904:     if revert:
 905:         return _revert_locked(thread_id, home, state, repo, dry_run)
 906: 
 907:     patch = state.get("patch") or ""
 908:     if not patch.strip():
 909:         raise ValueError(f"thread {thread_id!r} has no patch to apply")
 910:     parsed = _validate_patch_for_apply(patch, state.get("patch_files"))
 911:     files = sorted(parsed)
 912:     for rel in files:
 913:         safe_repo_path(str(repo), rel)
 914:         _assert_no_symlink(repo, rel)
 915: 
 916:     check_cmd, real_cmd, is_git = _patch_commands(repo)
 917:     if not is_git:
 918:         patch_problem = patch_unavailable_reason()
 919:         if patch_problem:
 920:             raise ValueError(f"cannot apply patch: {patch_problem}")
 921:     code, output = _run_patch_cmd(check_cmd, repo, patch)
 922:     if code != 0:
 923:         raise ValueError(f"patch does not apply cleanly (dry run failed):\n{output}")
 924:     # The parser must agree with what the backend actually writes, measured
 925:     # by applying the patch in a throw-away copy (no self-certification).
 926:     _backend_targets(repo, patch, parsed, real_cmd)
 927:     if dry_run:
 928:         return {
 929:             "thread_id": thread_id,
 930:             "applied": bool(state.get("applied")),
 931:             "dry_run": True,
 932:             "files": files,
 933:             "output": output,
 934:         }
 935: 
 936:     apply_id = time.strftime("%Y%m%dT%H%M%S", time.gmtime()) + "-" + uuid.uuid4().hex[:8]
 937:     backup_dir = thread_dir(home, thread_id) / BACKUP_DIRNAME / apply_id
 938:     items = [_manifest_item(repo, rel) for rel in files]
 939:     manifest = {
 940:         "apply_id": apply_id,
 941:         "thread_id": thread_id,
 942:         "repo": str(repo),
 943:         "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
 944:         "items": items,
 945:     }
 946:     backup_dir.mkdir(parents=True, exist_ok=True)
 947:     (backup_dir / _patch_apply.MANIFEST_FILE).write_text(
 948:         json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
 949:     )
 950:     # Phase 1: backups. The repository has not been written yet, so a bad
 951:     # backup aborts here without any restore attempt.
 952:     for item in items:
 953:         if not item["existed_before"]:
 954:             continue
 955:         destination = backup_dir / item["backup"]
 956:         destination.parent.mkdir(parents=True, exist_ok=True)
 957:         shutil.copy2(repo / item["path"], destination)
 958:         _verify_backup(destination, item)
 959: 
 960:     # Phase 2: repository writes; any failure is rolled back from the manifest.
 961:     try:
 962:         for item in items:
 963:             for directory in item["created_dirs"]:
 964:                 (repo / directory).mkdir(parents=True, exist_ok=True)
 965: 
 966:         code, real_output = _run_patch_cmd(real_cmd, repo, patch)
 967:         output = f"{output}\n{real_output}"
 968:         if code != 0:
 969:             raise ValueError(f"patch application failed (exit {code}):\n{real_output}")
 970: 
 971:         for rel, (kind, mode) in parsed.items():
 972:             if kind != "create" or mode not in _MODE_TO_CHMOD:
 973:                 continue
 974:             expected = _MODE_TO_CHMOD[mode]
 975:             target = repo / rel
 976:             os.chmod(target, expected)
 977:             if not _mode_matches(target, expected):
 978:                 raise ValueError(
 979:                     f"failed to set mode {oct(expected)} on {rel} "
 980:                     f"(got {oct(_file_mode(target))})"
 981:                 )
 982: 
 983:         state = dict(state)
 984:         state["applied"] = True
 985:         state["applied_files"] = files
 986:         state["apply_output"] = output
 987:         # Store the canonical path: callers (and error messages) resolve it
 988:         # later, and an 8.3 short name on Windows would never compare equal.
 989:         state["backup_dir"] = str(backup_dir.resolve())
 990:         save_state(home, thread_id, state)
 991:         return {
 992:             "thread_id": thread_id,
 993:             "applied": True,
 994:             "dry_run": False,
 995:             "files": files,
 996:             "output": output,
 997:         }
 998:     except BaseException as exc:
 999:         errors = _rollback(repo, backup_dir, items)
1000:         if errors:
1001:             raise ValueError(
1002:                 f"apply failed ({exc}) and rollback was incomplete: {'; '.join(errors)}"
1003:             ) from exc
1004:         raise
1005: 
1006: 
1007: def apply(
1008:     thread_id: str,
1009:     home: str | Path = ".",
1010:     dry_run: bool = True,
1011:     revert: bool = False,
1012: ) -> dict:
1013:     """Preview, write or revert an approved thread's patch.
1014: 
1015:     Locks are taken in the same order as every other entry point: the thread
1016:     lock first, then the repository lock (``repo_lock_path``).
1017:     """
1018:     thread_id = validate_thread_id(thread_id)
1019:     with thread_lock(home, thread_id, cleanup_if_unused=True):
1020:         state = load_state(home, thread_id)
1021:         repo_raw = state.get("repo")
1022:         if not repo_raw:
1023:             raise ValueError(f"thread {thread_id!r} has no repo path")
1024:         repo = Path(repo_raw).expanduser().resolve()
1025:         if not repo.is_dir():
1026:             raise ValueError(f"repository does not exist: {repo}")
1027:         with file_lock(repo_lock_path(home, repo), timeout=_thread_lock_timeout()):
1028:             return _apply_locked(
1029:                 thread_id, home, state, repo, dry_run=dry_run, revert=revert
1030:             )

 succeeded in 258ms:
   1: """Test adapter registry.
   2: 
   3: A *test adapter* is the execution strategy for ``test_cmd`` / ``build_cmd``:
   4: the built-in ``shell`` adapter keeps the historical behaviour
   5: (``subprocess`` with ``shell=True``), and engine/browser/device adapters
   6: (registered by later iterations) can add preparation, cleanup or device
   7: locking around the same interface.
   8: 
   9: Adapter signature::
  10: 
  11:     adapter(cmd: str, *, cwd: str, timeout: int,
  12:             max_output: int | None = 20_000) -> tuple[int, str]
  13: 
  14: returning ``(exit_code, combined_output)`` exactly like
  15: :func:`bugfix_loop.tools.run_cmd`.  ``max_output=None`` asks for the full
  16: output (the verify node archives it and keeps only the tail in state).
  17: """
  18: 
  19: from __future__ import annotations
  20: 
  21: import hashlib
  22: import os
  23: import re
  24: import shlex
  25: import shutil
  26: import tempfile
  27: import threading
  28: import time
  29: import uuid
  30: import xml.etree.ElementTree as ET
  31: from pathlib import Path
  32: from typing import Callable
  33: 
  34: from .tools import DEFAULT_TIMEOUT, run_cmd
  35: 
  36: TestAdapter = Callable[..., "tuple[int, str]"]
  37: 
  38: _ADAPTERS: dict[str, TestAdapter] = {}
  39: 
  40: #: Adapters whose module registers itself on import (keeps optional
  41: #: dependencies out of the core import path).
  42: _LAZY_TEST_ADAPTER_MODULES = {
  43:     "wechat-devtools": "bugfix_loop.wechat",
  44:     "uloop-probe": "bugfix_loop.uloop_probe",
  45: }
  46: 
  47: 
  48: def register_test_adapter(name: str, adapter: TestAdapter) -> None:
  49:     """Register (or replace) an adapter under ``name``."""
  50:     if not isinstance(name, str) or not name.strip():
  51:         raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
  52:     if not callable(adapter):
  53:         raise ValueError(f"adapter {name!r} is not callable")
  54:     _ADAPTERS[name.strip()] = adapter
  55: 
  56: 
  57: def get_test_adapter(name: str) -> TestAdapter:
  58:     """Look up an adapter by name; unknown names raise ``ValueError``."""
  59:     try:
  60:         return _ADAPTERS[name]
  61:     except KeyError:
  62:         module_name = _LAZY_TEST_ADAPTER_MODULES.get(name)
  63:         if module_name:
  64:             import importlib
  65: 
  66:             try:
  67:                 importlib.import_module(module_name)  # registers itself
  68:             except ImportError:
  69:                 pass
  70:             if name in _ADAPTERS:
  71:                 return _ADAPTERS[name]
  72:         known = ", ".join(sorted(_ADAPTERS)) or "<none>"
  73:         raise ValueError(
  74:             f"unknown test adapter: {name!r} (registered: {known})"
  75:         ) from None
  76: 
  77: 
  78: def adapter_names() -> list[str]:
  79:     return sorted(_ADAPTERS)
  80: 
  81: 
  82: def run_shell_adapter(
  83:     cmd: str,
  84:     *,
  85:     cwd: str,
  86:     timeout: int = DEFAULT_TIMEOUT,
  87:     max_output: int | None = 20_000,
  88: ):
  89:     """The built-in adapter: plain shell execution (historical behaviour)."""
  90:     return run_cmd(cmd, cwd=cwd, timeout=timeout, max_output=max_output)
  91: 
  92: 
  93: register_test_adapter("shell", run_shell_adapter)
  94: 
  95: 
  96: # --------------------------------------------------------------------------- #
  97: # engine adapters
  98: # --------------------------------------------------------------------------- #
  99: #
 100: # An engine adapter resolves the toolchain entry point, guarantees the flags a
 101: # headless/CI run needs, and parses the machine-readable report afterwards.
 102: # The task's ``test_cmd`` stays the source of truth for *what* to run; the
 103: # adapter only normalises *how*.
 104: #
 105: # Note on the verification sandbox: these commands run against a throw-away
 106: # copy of the repo.  Editors that hold the real project open (Unity Play Mode,
 107: # Cocos preview) cannot be driven from that copy: their in-editor paths belong
 108: # to the debug probe / manual verification, not to verify's red-green proof.
 109: 
 110: #: Environment variables overriding each toolchain entry point.
 111: UNITY_ENV = "UNITY_EXE"
 112: GODOT_ENV = "GODOT_EXE"
 113: PLAYWRIGHT_ENV = "PLAYWRIGHT_CMD"
 114: 
 115: #: Leading executable token of a generic engine command (rewritten in place).
 116: _UNITY_TOKEN = re.compile(r'^\s*(?:"[^"]*Unity(?:\.exe)?"|\S*Unity(?:\.exe)?)\b', re.I)
 117: _GODOT_TOKEN = re.compile(r"^\s*godot4?\b", re.I)
 118: _PLAYWRIGHT_TOKEN = re.compile(r"^\s*(?:npx\s+)?playwright\b", re.I)
 119: 
 120: 
 121: def _resolve_tool(env_name: str, *candidates: str, hint: str) -> str:
 122:     override = os.environ.get(env_name, "").strip()
 123:     if override:
 124:         return override
 125:     for candidate in candidates:
 126:         found = shutil.which(candidate)
 127:         if found:
 128:             return found
 129:     raise ValueError(f"{hint} (or set {env_name})")
 130: 
 131: 
 132: def find_unity() -> str:
 133:     override = os.environ.get(UNITY_ENV, "").strip()
 134:     if override:
 135:         return override
 136:     hub = Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Unity" / "Hub" / "Editor"
 137:     editors = sorted(hub.glob("*/Editor/Unity.exe"), reverse=True) if hub.is_dir() else []
 138:     if editors:
 139:         return str(editors[0])
 140:     raise ValueError(
 141:         f"Unity editor not found: install it via Unity Hub or set {UNITY_ENV}"
 142:     )
 143: 
 144: 
 145: def _quote_executable(executable: str) -> str:
 146:     """Quote a bare path; leave an already-quoted command string untouched."""
 147:     return executable if '"' in executable else f'"{executable}"'
 148: 
 149: 
 150: def _rewrite_leading(cmd: str, pattern: re.Pattern, executable: str) -> str:
 151:     """Replace the generic leading token with the resolved executable."""
 152:     if pattern.match(cmd):
 153:         # A lambda replacement: a path like ``E:\_Proj`` would be parsed as
 154:         # a regex template (``bad escape \_``) if passed as a string.
 155:         replacement = _quote_executable(executable)
 156:         return pattern.sub(lambda _match: replacement, cmd, count=1)
 157:     return cmd
 158: 
 159: 
 160: def _ensure_flag(cmd: str, flag: str, value: str | None = None) -> str:
 161:     # Both "-flag value" and "-flag=value" count as the flag being present.
 162:     if re.search(rf"(^|\s){re.escape(flag)}(=|\s|$)", cmd):
 163:         return cmd
 164:     return f"{cmd} {flag}" + (f" {value}" if value is not None else "")
 165: 
 166: 
 167: def _parse_unity_results(path: Path) -> dict | None:
 168:     """Parsed summary of a Unity Test Framework results XML (or None)."""
 169:     try:
 170:         root = ET.parse(path).getroot()
 171:     except (OSError, ET.ParseError):
 172:         return None
 173: 
 174:     def _int(name):
 175:         try:
 176:             return int(root.get(name) or 0)
 177:         except (TypeError, ValueError):
 178:             return 0
 179: 
 180:     total = root.get("total") or root.get("testcasecount")
 181:     return {"total": total, "passed": _int("passed"), "failed": _int("failed")}
 182: 
 183: 
 184: def unity_batchmode_adapter(
 185:     cmd: str,
 186:     *,
 187:     cwd: str,
 188:     timeout: int = DEFAULT_TIMEOUT,
 189:     max_output: int | None = 20_000,
 190: ):
 191:     """Run the Unity Test Framework in batchmode against the sandbox copy.
 192: 
 193:     ``cmd`` is the Unity invocation (e.g. ``Unity -runTests -testPlatform
 194:     EditMode``); missing batch flags, ``-projectPath`` and ``-testResults``
 195:     are added.  Requires ``Library/`` to be excluded via ``.bugfixignore`` or
 196:     a full reimport makes the run very slow.
 197:     """
 198:     executable = find_unity()
 199:     command = _rewrite_leading(cmd.strip() or "Unity", _UNITY_TOKEN, executable)
 200:     for flag in ("-batchmode", "-nographics"):
 201:         command = _ensure_flag(command, flag)
 202:     command = _ensure_flag(command, "-projectPath", ".")
 203:     command = _ensure_flag(command, "-logFile", "-")
 204:     results = Path(cwd) / "unity-test-results.xml"
 205:     command = _ensure_flag(command, "-testResults", f'"{results}"')
 206:     code, output = run_cmd(
 207:         command,
 208:         cwd=cwd,
 209:         timeout=int(timeout),
 210:         max_output=max_output,
 211:     )
 212:     report = _parse_unity_results(results) if results.is_file() else None
 213:     if report is None:
 214:         if code == 0:
 215:             # We asked for a report: a clean exit without one proves nothing.
 216:             code = 1
 217:             output += "\nunity adapter: no parseable test report; treating the run as failed"
 218:     else:
 219:         output += (
 220:             f"\nunity results: total={report['total']} "
 221:             f"passed={report['passed']} failed={report['failed']}"
 222:         )
 223:         if report["failed"] and code == 0:
 224:             # Unity's exit code is not trustworthy: the report is the truth.
 225:             code = 1
 226:             output += "\nunity adapter: report contains failures; forcing a non-zero exit"
 227:     return code, output
 228: 
 229: 
 230: def godot_headless_adapter(
 231:     cmd: str,
 232:     *,
 233:     cwd: str,
 234:     timeout: int = DEFAULT_TIMEOUT,
 235:     max_output: int | None = 20_000,
 236: ):
 237:     """Run a Godot test command headless (GUT / gdUnit4 style)."""
 238:     executable = _resolve_tool(GODOT_ENV, "godot", "godot4", hint="Godot executable not found")
 239:     command = _rewrite_leading(cmd.strip() or "godot", _GODOT_TOKEN, executable)
 240:     command = _ensure_flag(command, "--headless")
 241:     return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
 242: 
 243: 
 244: def playwright_adapter(
 245:     cmd: str,
 246:     *,
 247:     cwd: str,
 248:     timeout: int = DEFAULT_TIMEOUT,
 249:     max_output: int | None = 20_000,
 250: ):
 251:     """Run a Playwright test command and surface its report directories."""
 252:     local = Path(cwd) / "node_modules" / ".bin" / (
 253:         "playwright.cmd" if os.name == "nt" else "playwright"
 254:     )
 255:     executable = _resolve_tool(
 256:         PLAYWRIGHT_ENV,
 257:         str(local),
 258:         "playwright",
 259:         hint="Playwright not found: run npm install",
 260:     )
 261:     command = _rewrite_leading(cmd.strip() or "playwright test", _PLAYWRIGHT_TOKEN, executable)
 262:     started = time.time()
 263:     code, output = run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
 264:     extras = []
 265:     for candidate in ("playwright-report/index.html", "test-results"):
 266:         path = Path(cwd) / candidate
 267:         try:
 268:             # Only this run's reports count: a sandbox copy may carry old ones.
 269:             if path.exists() and path.stat().st_mtime >= started:
 270:                 extras.append(candidate)
 271:         except OSError:
 272:             continue
 273:     if extras:
 274:         output = f"{output}\n[artifacts] " + ", ".join(extras)
 275:     return code, output
 276: 
 277: 
 278: register_test_adapter("unity-batchmode", unity_batchmode_adapter)
 279: register_test_adapter("godot-headless", godot_headless_adapter)
 280: register_test_adapter("playwright", playwright_adapter)
 281: 
 282: 
 283: # --------------------------------------------------------------------------- #
 284: # device adapters (adb / hdc)
 285: # --------------------------------------------------------------------------- #
 286: #
 287: # Devices are machine-global external state: two threads fixing two bugs on the
 288: # same phone must never interleave.  The lock therefore lives outside any one
 289: # project's ``home`` (default: the system temp dir) and is keyed by serial.
 290: 
 291: HDC_ENV = "HDC_EXE"
 292: ADB_ENV = "ADB_EXE"
 293: DEVICE_LOCK_DIR_ENV = "BUGFIX_DEVICE_LOCK_DIR"
 294: 
 295: _HDC_TOKEN = re.compile(r"^\s*hdc\b", re.I)
 296: _ADB_TOKEN = re.compile(r"^\s*adb\b", re.I)
 297: 
 298: 
 299: #: Probed lock roots per PROGRAMDATA value. The probe writes a file, so it
 300: #: must run once per process: concurrent probes with one fixed name used to
 301: #: delete each other's file and split one device across two lock directories.
 302: #: Values are (root, expiry); expiry is None for a usable root and a short TTL
 303: #: after a failed probe, so a transient failure is retried, not frozen.
 304: _DEVICE_LOCK_ROOTS: dict[str, tuple[Path, float | None]] = {}
 305: _DEVICE_LOCK_ROOTS_GUARD = threading.Lock()
 306: _DEVICE_LOCK_FALLBACK_TTL_S = 60.0
 307: 
 308: 
 309: def _probe_device_lock_root(program_data: str) -> tuple[Path, float | None]:
 310:     """Probe writability once: (root, expiry)."""
 311:     fallback = Path(tempfile.gettempdir()) / "bugfix-device-locks"
 312:     if not program_data:
 313:         return fallback, None
 314:     candidate = Path(program_data) / "bugfix-loop" / "device-locks"
 315:     created_here = False
 316:     probe = candidate / f".probe-{os.getpid()}-{uuid.uuid4().hex}"
 317:     try:
 318:         try:
 319:             candidate.mkdir(parents=True)
 320:             created_here = True
 321:         except FileExistsError:
 322:             pass  # another process/thread created it: never ours to remove
 323:         probe.write_text("", encoding="utf-8")
 324:         return candidate, None  # writable: use it for the rest of the process
 325:     except OSError:
 326:         # Do not freeze a transient failure: retry after a short TTL.
 327:         return fallback, time.monotonic() + _DEVICE_LOCK_FALLBACK_TTL_S
 328:     finally:
 329:         # The probe may fail to delete once (antivirus, indexer): retry before
 330:         # giving up, so a failed probe leaves no file behind (rev28 M1).
 331:         for _ in range(2):
 332:             try:
 333:                 probe.unlink()
 334:                 break
 335:             except OSError:
 336:                 continue
 337:         if created_here:
 338:             try:
 339:                 candidate.rmdir()  # only succeeds when still empty
 340:             except OSError:
 341:                 pass
 342: 
 343: 
 344: def _device_lock_root() -> Path:
 345:     """Machine-global lock directory (probed at most once per TTL)."""
 346:     override = os.environ.get(DEVICE_LOCK_DIR_ENV, "").strip()
 347:     if override:
 348:         return Path(override)  # never cached: tests and users switch it freely
 349:     program_data = os.environ.get("PROGRAMDATA", "").strip()
 350:     now = time.monotonic()
 351:     with _DEVICE_LOCK_ROOTS_GUARD:
 352:         cached = _DEVICE_LOCK_ROOTS.get(program_data)
 353:         if cached is not None:
 354:             root, expiry = cached
 355:             if expiry is None or now < expiry:
 356:                 return root
 357:         root, expiry = _probe_device_lock_root(program_data)
 358:         _DEVICE_LOCK_ROOTS[program_data] = (root, expiry)
 359:         return root
 360: 
 361: 
 362: def device_lock_path(serial: str) -> Path:
 363:     """Machine-global lock file for one device serial."""
 364:     digest = hashlib.sha256(serial.encode("utf-8")).hexdigest()[:16]
 365:     return _device_lock_root() / f"device-{digest}.lock"
 366: 
 367: 
 368: def _device_lock(serial: str, timeout: float):
 369:     # Lazy import: runner imports the graph, which imports this module.
 370:     from .runner import file_lock
 371: 
 372:     return file_lock(device_lock_path(serial), timeout=timeout)
 373: 
 374: 
 375: def _device_serial(command: str) -> str | None:
 376:     """Serial from the *top-level* ``-s``/``-t`` selector.
 377: 
 378:     Only leading options are scanned: ``adb shell "echo -s ghost"`` must not
 379:     be read as selecting ``ghost``.
 380:     """
 381:     try:
 382:         tokens = shlex.split(command)
 383:     except ValueError:
 384:         tokens = command.split()
 385:     index = 1  # token 0 is the executable
 386:     while index < len(tokens):
 387:         token = tokens[index]
 388:         if not token.startswith("-"):
 389:             break  # subcommand reached: everything after it is payload
 390:         if token in ("-s", "-t"):
 391:             return tokens[index + 1] if index + 1 < len(tokens) else None
 392:         if token.startswith(("-s", "-t")) and len(token) > 2:
 393:             return token[2:]
 394:         # Other options may take a value (e.g. adb -H host -P port).
 395:         if index + 1 < len(tokens) and not tokens[index + 1].startswith("-"):
 396:             index += 2
 397:         else:
 398:             index += 1
 399:     return None
 400: 
 401: 
 402: def _online_devices(tool: str, output: str) -> set[str]:
 403:     """Serials that are actually usable (adb: state ``device`` only)."""
 404:     online: set[str] = set()
 405:     for line in output.splitlines():
 406:         line = line.strip()
 407:         if not line or line == "[Empty]" or line.lower().startswith("list of devices"):
 408:             continue
 409:         if tool == "adb":
 410:             parts = line.split("\t")
 411:             if len(parts) >= 2 and parts[1].strip() == "device":
 412:                 online.add(parts[0].strip())
 413:             continue
 414:         online.add(line.split()[0])
 415:     return online
 416: 
 417: 
 418: def _device_adapter(
 419:     cmd: str,
 420:     *,
 421:     cwd: str,
 422:     timeout: int,
 423:     max_output: int | None,
 424:     env_name: str,
 425:     tool: str,
 426:     token: re.Pattern,
 427:     list_args: str,
 428:     serial_flag: str,
 429: ):
 430:     executable = _resolve_tool(env_name, tool, hint=f"{tool} executable not found")
 431:     # Parse the selector from the *task's* command: after the rewrite the
 432:     # leading token may be a multi-token executable override.
 433:     serial = _device_serial(cmd)
 434:     command = _rewrite_leading(cmd.strip() or tool, token, executable)
 435:     list_cmd = f"{_quote_executable(executable)} {list_args}"
 436:     list_code, targets = run_cmd(list_cmd, cwd=cwd, timeout=min(timeout, 60))
 437:     if list_code != 0:
 438:         return list_code, f"{tool}: cannot list devices (exit {list_code}):\n{targets}"
 439:     online = _online_devices(tool, targets)
 440:     if serial is None:
 441:         if len(online) != 1:
 442:             return 1, (
 443:                 f"{tool}: cannot pick a device implicitly "
 444:                 f"({len(online)} online: {sorted(online)}); "
 445:                 f"pass {serial_flag} <serial> in the command"
 446:             )
 447:         serial = next(iter(online))
 448:     elif serial not in online:
 449:         return 1, (
 450:             f"{tool}: device {serial!r} is not online "
 451:             f"(offline/unauthorized devices are refused); "
 452:             f"online={sorted(online)}\n{targets}"
 453:         )
 454:     with _device_lock(serial, timeout):
 455:         return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
 456: 
 457: 
 458: def hdc_adapter(
 459:     cmd: str,
 460:     *,
 461:     cwd: str,
 462:     timeout: int = DEFAULT_TIMEOUT,
 463:     max_output: int | None = 20_000,
 464: ):
 465:     """Run a HarmonyOS command with a per-device lock (``hdc -t <serial>``)."""
 466:     return _device_adapter(
 467:         cmd,
 468:         cwd=cwd,
 469:         timeout=timeout,
 470:         max_output=max_output,
 471:         env_name=HDC_ENV,
 472:         tool="hdc",
 473:         token=_HDC_TOKEN,
 474:         list_args="list targets",
 475:         serial_flag="-t",
 476:     )
 477: 
 478: 
 479: def adb_adapter(
 480:     cmd: str,
 481:     *,
 482:     cwd: str,
 483:     timeout: int = DEFAULT_TIMEOUT,
 484:     max_output: int | None = 20_000,
 485: ):
 486:     """Run an Android command with a per-device lock (``adb -s <serial>``)."""
 487:     return _device_adapter(
 488:         cmd,
 489:         cwd=cwd,
 490:         timeout=timeout,
 491:         max_output=max_output,
 492:         env_name=ADB_ENV,
 493:         tool="adb",
 494:         token=_ADB_TOKEN,
 495:         list_args="devices",
 496:         serial_flag="-s",
 497:     )
 498: 
 499: 
 500: register_test_adapter("hdc", hdc_adapter)
 501: register_test_adapter("adb", adb_adapter)
 502: 
 503: __all__ = [
 504:     "TestAdapter",
 505:     "adb_adapter",
 506:     "adapter_names",
 507:     "device_lock_path",
 508:     "find_unity",
 509:     "get_test_adapter",
 510:     "godot_headless_adapter",
 511:     "hdc_adapter",
 512:     "playwright_adapter",
 513:     "register_test_adapter",
 514:     "run_shell_adapter",
 515:     "unity_batchmode_adapter",
 516: ]

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n \"ReadReport|Start\\(\\)|uloop-probe|run_batch|archive_artifact|def run_cmd\" src tests docs acceptance; rg -n \"async|report|Result|control-play-mode|focus-window|version\" src/bugfix_loop/uloop.py tests/fake_uloop.py tests/test_uloop.py src/bugfix_loop/probe.py" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 176ms:
tests\test_uloop.py:142:                uloop, "archive_artifact", side_effect=OSError("disk full")
tests\test_tool_agent.py:136:        adapter = BrokenStart()
src\bugfix_loop\uloop_probe.py:3:Unlike every other test adapter, ``uloop-probe`` is *never* used inside
src\bugfix_loop\uloop_probe.py:50:    ``FooProbe.Start()``).  For asynchronous ``Start()`` probes the adapter
src\bugfix_loop\uloop_probe.py:51:    waits and calls ``ReadReport()`` until a verdict appears.  A missing or
src\bugfix_loop\uloop_probe.py:63:            "Unity editor is not ready for uloop-probe "
src\bugfix_loop\uloop_probe.py:83:            # Async probe: poll ReadReport() until a verdict line appears.
src\bugfix_loop\uloop_probe.py:88:                report = client.run("execute-dynamic-code", "ReadReport()")
src\bugfix_loop\uloop_probe.py:114:register_test_adapter("uloop-probe", uloop_probe_adapter)
src\bugfix_loop\uloop.py:23:from .tools import archive_artifact
src\bugfix_loop\uloop.py:177:            archive_artifact(
src\bugfix_loop\cli.py:16:from .batch import BatchMatrix, export_task, run_batch
src\bugfix_loop\cli.py:141:            result = run_batch(matrix, out_dir=out)
src\bugfix_loop\tools.py:13:- ``archive_artifact`` is this project's artifact archiver.
src\bugfix_loop\tools.py:80:def run_cmd(
src\bugfix_loop\tools.py:213:def archive_artifact(
src\bugfix_loop\nodes.py:20:    archive_artifact,
src\bugfix_loop\nodes.py:405:            archive_artifact(artifacts_dir, name, data, kind=kind, source=source)
src\bugfix_loop\batch.py:18:from .tools import DEFAULT_TIMEOUT, archive_artifact
src\bugfix_loop\batch.py:133:def run_batch(
src\bugfix_loop\batch.py:175:        artifact = archive_artifact(out, f"{entry.id}.log", row["output"])
src\bugfix_loop\adapters.py:44:    "uloop-probe": "bugfix_loop.uloop_probe",
tests\test_batch.py:1:"""#32: read-only batch matrix and uloop-probe adapter."""
tests\test_batch.py:36:    def test_run_batch_results_and_evidence(self):
tests\test_batch.py:50:            result = batch_mod.run_batch(matrix, out_dir=out)
tests\test_batch.py:67:            result = batch_mod.run_batch(matrix, out_dir=Path(tmp) / "out")
tests\test_batch.py:83:            result = batch_mod.run_batch(matrix, out_dir=out)
tests\test_batch.py:102:                    "adapter": "uloop-probe",
tests\test_batch.py:111:        self.assertNotIn("adapter", task)  # uloop-probe must not enter verify's sandbox
tests\test_batch.py:112:        self.assertIn("uloop-probe", task["bug"])
tests\test_batch.py:138:            if code == "ReadReport()" and self.reports:
tests\test_batch.py:173:            "FooProbe.Start()",
tests\test_batch.py:181:        self.assertTrue(any("ReadReport()" in call for call in client.calls))
acceptance\24-batch\README.md:21:- [x] `uloop-probe` adapter闁挎稒鑹鹃幃鎾愁潰?`Run()`/鐎殿喖鍊归?`Start()`+`ReadReport()`闁?`[Tag] FAIL` 闁告帇鍊楃€涒晠濡存担铏规そ閺夊牊鍨靛▍鎺楀嫉椤忓嫮纾婚柡鍕捣閳ユ﹢骞庨妷鈺傛櫓闁挎稑鐗忛‖鍥╃棯?fake client 濡ょ姴鐭侀惁澶愭晬?acceptance\24-batch\README.md:25:- `uloop-probe` 濞寸姴鎳愰弫銈嗙鎼淬倗鐛撻柟?閻犲洤锕ラ弻鍥晬鐏炶偐鐟濋弶鈺傜☉閸?`verify` 闁汇劌瀚板▓褏绮嬬拠鎻掝棇闁哄牜鍓涚€涒晝绱掗懗顖滄闁哄嫬鍑界槐杈┾偓鐢靛帶閸?task.json 闁哄啯婀圭槐浼存嚊椤忓嫬袟闁告绮敮鈧悹?adapter 妤犵偛鐖煎顔炬暜閿曗偓鐢偊宕ㄩ幋鎺撳Б閻犲洤鐡ㄥΣ鎴﹀Υ?tests/test_uloop.py:113:        self.assertTrue(any("control-play-mode --action Step" in call for call in executed))
src/bugfix_loop/uloop.py:89:                f"uloop {' '.join(str(arg) for arg in args)} reported failure: "
src/bugfix_loop/uloop.py:194:        self.client.run("control-play-mode", "--action", "Step")
src/bugfix_loop/uloop.py:201:        text = str(data.get("Result") or "")[: self.MAX_STACK_CHARS]
src/bugfix_loop/probe.py:9:- the versioned dump schema (:func:`make_dump` / :func:`validate_dump`),
src/bugfix_loop/probe.py:174:    """Build a versioned dump.
src/bugfix_loop/probe.py:179:          "schema_version": 1,
src/bugfix_loop/probe.py:191:        "schema_version": DUMP_SCHEMA_VERSION,
src/bugfix_loop/probe.py:214:    "schema_version": int,
src/bugfix_loop/probe.py:251:    if dump["schema_version"] != DUMP_SCHEMA_VERSION:
src/bugfix_loop/probe.py:253:            f"unsupported debug dump schema_version: {dump['schema_version']} "
src/bugfix_loop/probe.py:690:        launch = {"version": "0.2.0", "configurations": []}
src/bugfix_loop/probe.py:704:        tasks = {"version": "2.0.0", "tasks": []}
tests/fake_uloop.py:33:elif command == "control-play-mode":
tests/fake_uloop.py:46:    print(json.dumps({"Success": True, "Result": result}))

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/uloop.py'; "'$a=Get-Content -LiteralPath $p; for($i=1;$i -le 120;$i++){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md'; Get-Content -LiteralPath "'$p -Raw' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/cli.py'; "'$a=Get-Content -LiteralPath $p; for($i=1;$i -le 175;$i++){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/tools.py'; "'$a=Get-Content -LiteralPath $p; for($i=70;$i -le 125;$i++){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] }; for($i=205;$i -le 260;$i++){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 177ms:
   1: """Unity Editor automation through the third-party uloop CLI.
   2: 
   3: uloop (Unity package ``io.github.hatayama.uloopmcp`` plus a CLI) talks to the
   4: editor's CLI Loop Server.  This module wraps it for the debug probe:
   5: 
   6: - :class:`UloopClient` - a thin, injectable subprocess wrapper that parses
   7:   uloop's JSON replies and fails loudly on ``Success != true``;
   8: - :class:`UloopDebugAdapter` - maps pause points, stepping and watch values
   9:   onto the :class:`~bugfix_loop.probe.DebugAdapter` interface.
  10: 
  11: The Unity editor must already be open with the target project loaded;
  12: ``project_path`` points at that project (not at a verification sandbox).
  13: """
  14: 
  15: from __future__ import annotations
  16: 
  17: import json
  18: import os
  19: import re
  20: import subprocess
  21: 
  22: from .probe import DebugAdapter, DebugAdapterError, register_debug_adapter
  23: from .tools import archive_artifact
  24: 
  25: #: Environment variable overriding the uloop executable (or command prefix).
  26: ULOOP_ENV = "ULOOP_EXECUTABLE"
  27: 
  28: _ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")
  29: 
  30: 
  31: class UloopError(DebugAdapterError):
  32:     """uloop is missing, failed, timed out or returned malformed output."""
  33: 
  34: 
  35: def _parse_json(text: str) -> dict:
  36:     """Extract the first JSON object from possibly noisy uloop output."""
  37:     text = _ANSI_RE.sub("", text)
  38:     start, end = text.find("{"), text.rfind("}")
  39:     if start < 0 or end <= start:
  40:         raise UloopError(f"uloop returned no JSON: {text[-2000:]}")
  41:     try:
  42:         data = json.loads(text[start : end + 1])
  43:     except json.JSONDecodeError as exc:
  44:         raise UloopError(f"uloop returned invalid JSON: {exc}: {text[-2000:]}") from exc
  45:     if not isinstance(data, dict):
  46:         raise UloopError(f"uloop returned a non-object JSON payload: {data!r}")
  47:     return data
  48: 
  49: 
  50: class UloopClient:
  51:     """Run uloop commands and parse their JSON replies.
  52: 
  53:     ``executable`` is a command prefix: a string (``"uloop"``) or a list
  54:     (tests use ``[python, fake_uloop.py]``).  Defaults to ``$ULOOP_EXECUTABLE``
  55:     then ``uloop`` on PATH.
  56:     """
  57: 
  58:     def __init__(self, executable=None, *, project_path=None, timeout: float = 120):
  59:         if executable is None:
  60:             executable = os.environ.get(ULOOP_ENV) or "uloop"
  61:         self.command = [executable] if isinstance(executable, str) else list(executable)
  62:         self.project_path = project_path
  63:         self.timeout = timeout
  64: 
  65:     def run(self, *args, timeout: float | None = None) -> dict:
  66:         command = [*self.command, *[str(arg) for arg in args]]
  67:         if self.project_path:
  68:             command += ["--project-path", str(self.project_path)]
  69:         try:
  70:             proc = subprocess.run(
  71:                 command,
  72:                 capture_output=True,
  73:                 text=True,
  74:                 timeout=timeout or self.timeout,
  75:                 encoding="utf-8",
  76:                 errors="replace",
  77:             )
  78:         except (OSError, subprocess.TimeoutExpired) as exc:
  79:             raise UloopError(f"cannot run uloop {args}: {exc}") from exc
  80:         output = (proc.stdout or "") + (proc.stderr or "")
  81:         if proc.returncode != 0:
  82:             raise UloopError(
  83:                 f"uloop {' '.join(str(arg) for arg in args)} failed "
  84:                 f"(exit {proc.returncode}): {output[-2000:]}"
  85:             )
  86:         data = _parse_json(output)
  87:         if "Success" in data and data["Success"] is not True:
  88:             raise UloopError(
  89:                 f"uloop {' '.join(str(arg) for arg in args)} reported failure: "
  90:                 f"{data.get('Error') or data.get('ErrorMessage') or data}"
  91:             )
  92:         return data
  93: 
  94:     def status(self) -> dict:
  95:         return self.run("status")
  96: 
  97: 
  98: class UloopDebugAdapter(DebugAdapter):
  99:     """Probe adapter backed by uloop pause points and watch expressions.
 100: 
 101:     Not DAP: there is no full locals protocol.  Variables come from the watch
 102:     expressions registered in ``start`` (the ``watch`` scope), and the call
 103:     stack from ``execute-dynamic-code``.
 104:     """
 105: 
 106:     name = "uloop-unity"
 107: 
 108:     #: Cap on dynamic-code output kept in the dump (the probe caps again).
 109:     MAX_STACK_CHARS = 20_000
 110: 
 111:     def __init__(
 112:         self,
 113:         client: UloopClient | None = None,
 114:         *,
 115:         watch_expressions=None,
 116:         artifacts_dir: str | None = None,
 117:     ):
 118:         self.client = client or UloopClient()
 119:         self.watch_expressions = list(watch_expressions or [])
 120:         self.artifacts_dir = artifacts_dir

 succeeded in 172ms:
OpenAI Codex v0.179.0
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: max
reasoning summaries: none
session id: 01a2bc5e-a309-7100-b421-0546ebea85ff
--------
user
缂備焦顨忛崜娆徝洪幘璇茬濞达絽鎲＄壕浠嬪级閻戝棗鏋涙繛鍙夌墱閳ь剙鍘滃Σ鍕濡炬獔v44闂佹寧绋戦¨鈧紒杈╁缁嬪寰勯幇顓熸瘞 B 闂佸ジ娼х亸鍛濠靛牃鍋?iter-24闂?32 闂佸憡鐟禍锝夘敋娴兼潙绠ョ憸鐗堝笒濞呫倝鏌涢妷褍浠滅紓宥咃功閹瑰嫰骞嬮悙宸闂佹寧绋戦ˇ鏉匡耿椤撱垹绠甸柟閭︿簼閸炲鏌￠埀顒勬偡閺夊晝妤呮煏閸℃鈧煤閸ф绠抽柕澶樼厛閸ゃ垻鈧鎮堕崕鎵礊閺冨牆绀岄柟顓熷坊閸?闂佽　鍋撻柣鐔告緲琚熼梺?- src/bugfix_loop/batch.py闂佹寧绋戦悧濠囧蓟婵犲啯娅犻柣鎴濇川缁€鍡涙煥濞戞瑯鍎梐tchEntry/BatchMatrix 闂佸搫绋勭换婵嬫偘濞嗘挻鏅柛褎妲?闂佽皫鍡橆棄闁诡喗娲熷畷锟犲即濡嘲浜惧ù锝呮啞閺嗘粌鈽夐幘顖氫壕闂侀潧妫旈幁鐠礵 闂傚倸鐗忛崑鐔煎煘閺嶎厼违濞戞梻褰籱eout闂侀潧妫旀径鐒漣p_if闂佹寧绋戦¨鈧紒杈╂箷un_batch 闂佸憡鐟禍锝夘敋娴兼潙绠ョ憸鎴︺€侀幋锔芥櫖闁革富妾盨S/FAIL/SKIP闂佹寧绋戦惉鑲╁垝闁垮鈻旂€广儱顦版顖氼潡濞戞瑯鐒鹃柣鎴檮濞煎宕堕埡浣虹暰婵犫拃鍐ㄦ殻闁轰礁锕﹂幏鐘活敍閵堝洨顦梺鎸庣☉閼活垳绱炴繝鍌ゆ禆闁挎繂妫涘Σ銊ヮ渻?stdout 婵?matrix.json/summary.md闂佹寧绋戦惌鍌炲焵椤戣棄浜鹃梺鍛婂灱濞咃綁鎮ュ鍫濈闁靛ě鍡涙祵 0 / 婵炲濮鹃濠勭博?FAIL 1闂佹寧绋掗惌鐖攑ort_task 闁诲海鏁搁崢褔宕?task.json闂佹寧绋戝顦弙e-editor adapter 闂佺厧顨庢禍婊勬叏閳哄懎鍌ㄧ紓浣姑粩瀛橆殽閻愯尙鍩ｆ俊缁㈠枤閹风姷鈧稒蓱椤牠鏌ㄥ☉姗嗘Ф闁?- src/bugfix_loop/uloop_probe.py闂佹寧绋戦悧濠囧蓟婵犲啯娅犻柣鎴濇川缁€鍡涙煥濞戞瑯鍔榣oop-probe adapter闂佹寧绋戦懟顖涙櫠閻樼數纾?status/version/focus-window闂佹寧绋戦悾鐪攎pile --force-recompile 闂?control-play-mode Play 闂?execute-dynamic-code 闂?finally Stop闂佹寧绋戦悧鍛箔婢舵劕绾ч柍?Unity闂佹寧绋戦¨鈧紒杈含閹叉挳鏁愰崱娆屽亾?[Tag] PASS/FAIL 闁荤偞绋戦張顒勫汲閻斿憡濯存繝濠傜墐閸嬫捇鍩€椤掑嫬绀勯柧蹇撴贡閸ㄦ娊鏌ㄥ☉娆忣殭tart() 閻庢鍠栭崐褰掝敆閻愬瓨濮滄い鏃€顑欓崵?ReadReport()闂?- src/bugfix_loop/adapters.py闂佹寧绋掗悺鈫橝ZY_TEST_ADAPTER_MODULES 闂?uloop-probe闂?- src/bugfix_loop/cli.py闂佹寧绋掗悺鐞ch / batch-export 闁诲孩绋掗崝鏇㈠箠閳╁啰顩烽柕鍫濈箳楠烆晥atch 闁哄鏅滈弻銊ッ?matrix.exit_code闂?- tests/test_batch.py闂佹寧绋戦悧濠囧蓟婵犲啯娅?10 婵＄偑鍊楀▍銏㈡濮樿埖鏅悗鐟扮┋ceptance/24-batch/闂佹寧绋戝鐧畉rix.json + README闂佹寧绋戦ˇ顓㈠焵?闁诲骸婀遍崑鐐电矈閹绢喗鏅柛锔芥I闂佹寧绋戦¨鈧紒杈╂珰atch exit 1闂佹寧绋戦悾鐪攗nts PASS=1 FAIL=1 SKIP=1闂佹寧绋戦鎶瞞mary.md 婵?artifacts 闂佽В鍋撻柣锝呮湰绾炬悂鏌ㄥ☉娆戠厰atch-export 闂佹眹鍨婚崰鎰板垂?task.json闂佹寧绋掔粙鎴犳暜椤愶絿顩烽柟鎯х摠閻庮喖霉閻樺搫鐓愭繝鈧銏犵哗妤犵偛绨遍崑?闂佺硶鏅炲▍锝夊吹鎼淬劍鏅慨婵嗗犯thon 闂佺绻堥崝鎴﹀闯?321 tests OK闂? skip闂佹寧绋戦ˇ顓㈠焵?闂佸憡鐟崹鐢告儊婢跺顕辨い蹇撳閻忔煡鏌熺拠鈥虫珯缂?
1. batch 缂傚倷鐒︾换鈧紒妤€顦扮粚閬嶎敊閼恒儲姣夐梺鐑╂櫓閸犳鎮ラ敐鍡欘浄闁规儳纾銊╂煙鐎涙澧遍柡浣规崌楠炲骞囬鈧径瀣枖濞撴艾锕﹂獮銏⑩偓娈垮枛閸婃悂鎮ラ崼鏇熷仢妞ゆ牗鍑归弳鏃堟⒑閹稿海鎳嗘い鏇樺€涚粻娑㈠川濞ｎ兘鍋?FAIL 闂佸吋婢橀惌鍌氼焽?SKIP闂?2. matrix 闂佸搫绋勭换婵嬫偘濞嗘挸绠柟鐑樻⒒閸楁粓姊洪幓鎺斝㈡い?闂傚倸鐗忛崑鐐垫兜?id闂侀潧妫旈懗鍫曞煘?cmd闂侀潧妫旀潏娓媘eout<1闂侀潧妫旀径鐒漣p_if 闂?bool闂?3. 闂備緡鍋€閸嬫捇鏌涢幋锝嗩仩闁绘牗绮嶇粙澶嬫償閿濆洦灏濋梺鍝勵儐缁牏绮╅幘顔藉殜閺夊牆澧界粈鍕煕韫囧濡块悹?0 / 婵炲濮鹃濠勭博?FAIL 闂?0闂佹寧绋戦¨鈧紒杈╂处KIP 婵炴垶鎸哥粔鐤杺闂佸憡鐟﹂崹鐢稿Φ閹寸姵瀚婚柕澶涚岛閸?4. export_task 闁?uloop-probe 缂?live-editor adapter 婵炴垶鎸哥粔瀵告闁秴绀冩繛鍡楃箰瀵?task.adapter闂佹寧绋戦惌鍌涘閳哄懎绀傜€广儱鐗忕粻濠氭煕?verify 闂傚倸鎳忓濠氣€栭崶顒€绀堟い鏍ㄧ⊕閹烽亶鏌?5. uloop-probe闂佹寧绋掑銊ф椤忓懏缍囬柟瀛樼箖閻濄倝鏌￠崼顐＄盎婵ǜ鍔庣槐鎺楊敂閸曨厾鐣辨俊鐐€楃划顖涙叏韫囨稑鐭楁い鏍ㄧ⊕閹瑥霉閿濆棛鐭掗柡浣革功閹风娀顢涢妶鍥ц€縎top 闂婎偄娲ら幊姗€濡磋箛娑樻嵍?finally闂佹寧绋掗惌瀛碼g] FAIL 闂佸憡甯囬崐妤冣偓娑掓櫊閺佸秴鈽夊Ο鑲╋紳濠?ReadReport 濠殿喗绻愮徊鍧楀灳濡粯濮滄い鏃€顑欓崵鍕煏?闁哄鐗婇幐鎼佸吹椤撱垺鏅慨婵嗙矝RDICT: go | adjust | no-go闂佹寧绋掗懗瀛禨T_FIX闂佹寧绋戝姝﹍e:line + 闂佸憡鐟崹鐢告儊婢跺顕辨い蹇撳閻忔煡鏌熺拠鈥虫珯缂? OPTIONAL / NOTES闂?

codex
闂佺懓鐡ㄩ崹宕囨娴煎瓨鍎庨悗娑櫭径宥嗕繆椤愮喎浜鹃梺鍝勮閸庤鲸瀵奸幇顓熷婵犲﹤鍟梾妯衡槈閹垮啫骞樻繛?diff闂侀潧妫旈懗璺好规径鎰闁告劘灏欓弶浠嬫煟濠婂嫭绶查柟?acceptance 闂佸搫绉峰〒鍦閵夆晜鏅繛鎴炵懃閻﹁崵绱撴担鍦噧闁搞値鍙冮幆鍐礋椤愩倕鏁ょ紓浣瑰劤閵囨绮径鎰厒鐎广儱鐗忛悰鎾寸箾閺夋埈鍎撻柣锔诲灦閺佸秶浠﹂挊澶嬮敪闂佺顑嗗畝绋款焽閵堝绠戝ù锝呭閸氣偓闂佸搫琚崕閬嶆嚐閻斿吋鍋ㄩ柕濞垮劚鐠佹煡鎮楃憴鍕叝缂傚秴鎳橀幆鍐礋椤曞懏鏂€闂佸憡鐟ラ崲鏌ュ垂椤忓牆绀勯柧蹇撴贡濞夈垽鎮规担閫涜埅闁?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short; git diff -- src/bugfix_loop/batch.py src/bugfix_loop/uloop_probe.py src/bugfix_loop/adapters.py src/bugfix_loop/cli.py tests/test_batch.py acceptance/24-batch/matrix.json acceptance/24-batch/README.md; rg --files src/bugfix_loop tests acceptance/24-batch' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 243ms:
 M src/bugfix_loop/adapters.py
 M src/bugfix_loop/cli.py
?? acceptance/24-batch/
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md
?? src/bugfix_loop/batch.py
?? src/bugfix_loop/uloop_probe.py
?? tests/test_batch.py
diff --git a/src/bugfix_loop/adapters.py b/src/bugfix_loop/adapters.py
index 262ccaa..3e91703 100644
--- a/src/bugfix_loop/adapters.py
+++ b/src/bugfix_loop/adapters.py
@@ -39,7 +39,10 @@ _ADAPTERS: dict[str, TestAdapter] = {}
 
 #: Adapters whose module registers itself on import (keeps optional
 #: dependencies out of the core import path).
-_LAZY_TEST_ADAPTER_MODULES = {"wechat-devtools": "bugfix_loop.wechat"}
+_LAZY_TEST_ADAPTER_MODULES = {
+    "wechat-devtools": "bugfix_loop.wechat",
+    "uloop-probe": "bugfix_loop.uloop_probe",
+}
 
 
 def register_test_adapter(name: str, adapter: TestAdapter) -> None:
diff --git a/src/bugfix_loop/cli.py b/src/bugfix_loop/cli.py
index 6c504fe..d56e993 100644
--- a/src/bugfix_loop/cli.py
+++ b/src/bugfix_loop/cli.py
@@ -13,6 +13,7 @@ import sys
 from pathlib import Path
 
 from . import __version__, runtime
+from .batch import BatchMatrix, export_task, run_batch
 from .runner import apply as apply_thread
 from .runner import inspect as inspect_thread
 from .runner import resume as resume_thread
@@ -84,6 +85,17 @@ def build_parser() -> argparse.ArgumentParser:
         "--revert", action="store_true", help="restore the repo from the backup manifest"
     )
 
+    batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
+    batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
+    batch.add_argument("--out", metavar="DIR", help="output directory (default: <home>/.bugfix-loop/batches/<batch_id>)")
+
+    batch_export = sub.add_parser(
+        "batch-export", help="export one batch entry as a bugfix-loop run task.json"
+    )
+    batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
+    batch_export.add_argument("--entry", required=True, help="entry id")
+    batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
+
     sub.add_parser("engine", help="print the active graph engine")
 
     return parser
@@ -92,6 +104,7 @@ def build_parser() -> argparse.ArgumentParser:
 def main(argv=None) -> int:
     parser = build_parser()
     args = parser.parse_args(argv)
+    exit_code = 0
     try:
         if args.command == "run":
             if args.max_attempts is not None and args.max_attempts < 1:
@@ -122,6 +135,16 @@ def main(argv=None) -> int:
                 revert=args.revert,
             )
             _emit(result)
+        elif args.command == "batch":
+            matrix = BatchMatrix.from_file(args.matrix)
+            out = Path(args.out) if args.out else Path(args.home) / ".bugfix-loop" / "batches" / matrix.batch_id
+            result = run_batch(matrix, out_dir=out)
+            _emit(result)
+            exit_code = result["exit_code"]
+        elif args.command == "batch-export":
+            data = json.loads(Path(args.result).read_text(encoding="utf-8"))
+            task = export_task(data, args.entry, out_path=args.out)
+            _emit({"task": str(Path(args.out)), "task_id": task["task_id"]})
         elif args.command == "engine":
             _emit({"engine": runtime.resolve_engine()})
     except (OSError, ValueError, RuntimeError, KeyError) as exc:
@@ -130,4 +153,4 @@ def main(argv=None) -> int:
     except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
         print(f"bugfix-loop: error: {exc}", file=sys.stderr)
         return 1
-    return 0
+    return exit_code
acceptance/24-batch\README.md
acceptance/24-batch\matrix.json
src/bugfix_loop\__main__.py
src/bugfix_loop\__init__.py
src/bugfix_loop\wechat.py
src/bugfix_loop\uloop_probe.py
src/bugfix_loop\uloop.py
src/bugfix_loop\tool_agent.py
src/bugfix_loop\tools.py
src/bugfix_loop\task.py
src/bugfix_loop\state.py
src/bugfix_loop\runtime.py
src/bugfix_loop\runner.py
src/bugfix_loop\probe.py
src/bugfix_loop\opencode_config.py
src/bugfix_loop\nodes.py
src/bugfix_loop\llm.py
src/bugfix_loop\graph.py
src/bugfix_loop\dap.py
src/bugfix_loop\cli.py
src/bugfix_loop\cdp.py
src/bugfix_loop\batch.py
src/bugfix_loop\adapters.py
tests\test_cdp.py
tests\test_wechat.py
tests\test_bugfix_loop.py
tests\test_verification_integrity.py
tests\test_batch.py
tests\test_uloop.py
tests\fake_playwright.py
tests\test_tool_agent.py
tests\test_task_spec.py
tests\test_shared_board.py
tests\test_probe.py
tests\test_patch_apply.py
tests\test_opencode_config.py
tests\test_adapters.py
tests\test_engine_parity.py
tests\fake_unity.py
tests\fake_dap_adapter.py
tests\fake_hdc.py
tests\fake_uloop.py
tests\fake_adb.py
tests\fake_godot.py

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/uloop_probe.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/batch.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'tests/test_batch.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/uloop.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/adapters.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'acceptance/24-batch/matrix.json' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/cli.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'acceptance/24-batch/README.md' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 229ms:
   1: """Read-only uloop probe execution for batch mode (#32).
   2: 
   3: Unlike every other test adapter, ``uloop-probe`` is *never* used inside
   4: verify's isolated sandbox: it drives the live Unity Editor through uloop and
   5: parses PASS/FAIL verdicts from the probe's Result text.
   6: """
   7: 
   8: from __future__ import annotations
   9: 
  10: import re
  11: import time
  12: 
  13: from .adapters import register_test_adapter
  14: from .tools import DEFAULT_TIMEOUT
  15: 
  16: #: One verdict per line: "[Tag] PASS", "[Tag] FAIL", "PASS", "FAIL".
  17: _VERDICT_RE = re.compile(r"^\s*(?:\[[^\]]+\]\s*)?(PASS|FAIL)\b", re.M)
  18: 
  19: 
  20: def parse_probe_result(text: str) -> tuple[int, int, int]:
  21:     """Return ``(fail, pass, total)`` counts from probe output."""
  22:     verdicts = _VERDICT_RE.findall(str(text or ""))
  23:     return (
  24:         verdicts.count("FAIL"),
  25:         verdicts.count("PASS"),
  26:         len(verdicts),
  27:     )
  28: 
  29: 
  30: def _result_text(data: dict) -> str:
  31:     for key in ("Result", "result", "Output", "output", "Message", "message"):
  32:         value = data.get(key)
  33:         if isinstance(value, str):
  34:             return value
  35:     return ""
  36: 
  37: 
  38: def uloop_probe_adapter(
  39:     cmd: str,
  40:     *,
  41:     cwd: str,
  42:     timeout: int = DEFAULT_TIMEOUT,
  43:     max_output: int | None = 20_000,
  44:     client_factory=None,
  45:     poll_interval: float = 1.0,
  46: ):
  47:     """Run a dynamic-code probe against the live Unity editor (read-only).
  48: 
  49:     ``cmd`` is the C# expression to execute (e.g. ``FooProbe.Run()`` or
  50:     ``FooProbe.Start()``).  For asynchronous ``Start()`` probes the adapter
  51:     waits and calls ``ReadReport()`` until a verdict appears.  A missing or
  52:     unready editor is a loud ``UloopError``, never a silent skip.
  53:     """
  54:     from .uloop import UloopClient, UloopError
  55: 
  56:     factory = client_factory or (
  57:         lambda project_path, timeout: UloopClient(project_path=project_path, timeout=timeout)
  58:     )
  59:     client = factory(project_path=cwd or None, timeout=timeout)
  60:     status = client.status()
  61:     if status.get("Ready") is not True:
  62:         raise UloopError(
  63:             "Unity editor is not ready for uloop-probe "
  64:             f"(status={status}); open the project in Unity and enable uloop first"
  65:         )
  66:     try:
  67:         client.run("version")
  68:     except UloopError:
  69:         pass  # version is informational only
  70:     try:
  71:         client.run("focus-window")
  72:     except UloopError:
  73:         pass  # best-effort focus recovery (Run In Background discipline)
  74:     client.run("compile", "--force-recompile")
  75:     client.run("control-play-mode", "--action", "Play")
  76: 
  77:     deadline = time.monotonic() + timeout
  78:     texts: list[str] = []
  79:     try:
  80:         first = client.run("execute-dynamic-code", cmd)
  81:         texts.append(_result_text(first) or str(first))
  82:         if "Start(" in cmd:
  83:             # Async probe: poll ReadReport() until a verdict line appears.
  84:             while time.monotonic() < deadline:
  85:                 fail, _passed, total = parse_probe_result("\n".join(texts))
  86:                 if total and fail:
  87:                     break
  88:                 report = client.run("execute-dynamic-code", "ReadReport()")
  89:                 text = _result_text(report) or str(report)
  90:                 if text and (not texts or text != texts[-1]):
  91:                     texts.append(text)
  92:                 if _VERDICT_RE.search(text):
  93:                     break
  94:                 time.sleep(poll_interval)
  95:         else:
  96:             fail, _passed, total = parse_probe_result("\n".join(texts))
  97:             if total == 0:
  98:                 texts.append("no probe verdict found (expected PASS/FAIL lines)")
  99:     finally:
 100:         # Stop Play mode; never kill the Unity process.
 101:         try:
 102:             client.run("control-play-mode", "--action", "Stop")
 103:         except UloopError:
 104:             pass
 105: 
 106:     output = "\n".join(texts)
 107:     if max_output is not None:
 108:         output = output[-max_output:]
 109:     fail, _passed, total = parse_probe_result(output)
 110:     exit_code = fail if fail else (0 if total else 1)
 111:     return exit_code, output
 112: 
 113: 
 114: register_test_adapter("uloop-probe", uloop_probe_adapter)

 succeeded in 225ms:
   1: """Read-only batch regression mode (#32).
   2: 
   3: ``batch --matrix`` executes a list of CLI commands / probes and writes a
   4: PASS/FAIL/SKIP matrix plus per-entry evidence.  It never generates patches and
   5: never modifies the target repository.  A FAIL entry can be exported as a
   6: ``task.json`` for ``bugfix-loop run``.
   7: """
   8: 
   9: from __future__ import annotations
  10: 
  11: import json
  12: import re
  13: from dataclasses import dataclass
  14: from pathlib import Path
  15: from typing import Callable
  16: 
  17: from .adapters import get_test_adapter
  18: from .tools import DEFAULT_TIMEOUT, archive_artifact
  19: 
  20: _SAFE_ID = re.compile(r"^[A-Za-z0-9._-]+$")
  21: 
  22: 
  23: @dataclass(frozen=True)
  24: class BatchEntry:
  25:     id: str
  26:     cmd: str
  27:     adapter: str = "shell"
  28:     cwd: str = ""
  29:     timeout: int | None = None
  30:     bug: str = ""
  31:     logs: str = ""
  32:     skip_if: bool = False
  33: 
  34:     def to_dict(self) -> dict:
  35:         return {
  36:             "id": self.id,
  37:             "cmd": self.cmd,
  38:             "adapter": self.adapter,
  39:             "cwd": self.cwd,
  40:             "timeout": self.timeout,
  41:             "bug": self.bug,
  42:             "logs": self.logs,
  43:             "skip_if": self.skip_if,
  44:         }
  45: 
  46: 
  47: @dataclass(frozen=True)
  48: class BatchMatrix:
  49:     batch_id: str
  50:     repo: str
  51:     entries: tuple[BatchEntry, ...]
  52: 
  53:     @classmethod
  54:     def from_dict(cls, data: object) -> "BatchMatrix":
  55:         if not isinstance(data, dict):
  56:             raise ValueError("batch matrix must be a JSON object")
  57:         batch_id = data.get("batch_id")
  58:         repo = data.get("repo") or "."
  59:         raw_entries = data.get("entries")
  60:         if not isinstance(batch_id, str) or not batch_id.strip():
  61:             raise ValueError("batch_id must be a non-empty string")
  62:         if not isinstance(repo, str) or not repo.strip():
  63:             raise ValueError("repo must be a non-empty string")
  64:         if not isinstance(raw_entries, list) or not raw_entries:
  65:             raise ValueError("entries must be a non-empty list")
  66:         entries: list[BatchEntry] = []
  67:         seen: set[str] = set()
  68:         for item in raw_entries:
  69:             if not isinstance(item, dict):
  70:                 raise ValueError("each entry must be an object")
  71:             entry_id = item.get("id")
  72:             cmd = item.get("cmd")
  73:             if not isinstance(entry_id, str) or not _SAFE_ID.fullmatch(entry_id):
  74:                 raise ValueError(f"invalid entry id: {entry_id!r}")
  75:             if entry_id in seen:
  76:                 raise ValueError(f"duplicate entry id: {entry_id!r}")
  77:             seen.add(entry_id)
  78:             if not isinstance(cmd, str) or not cmd.strip():
  79:                 raise ValueError(f"entry {entry_id!r}: cmd must be a non-empty string")
  80:             adapter = item.get("adapter", "shell")
  81:             if not isinstance(adapter, str) or not adapter.strip():
  82:                 raise ValueError(f"entry {entry_id!r}: adapter must be a string")
  83:             timeout = item.get("timeout")
  84:             if timeout is not None and (
  85:                 isinstance(timeout, bool) or not isinstance(timeout, int) or timeout < 1
  86:             ):
  87:                 raise ValueError(f"entry {entry_id!r}: timeout must be an int >= 1")
  88:             cwd = item.get("cwd", "")
  89:             for field_name in ("cwd", "bug", "logs"):
  90:                 if item.get(field_name) is not None and not isinstance(item[field_name], str):
  91:                     raise ValueError(f"entry {entry_id!r}: {field_name} must be a string")
  92:             skip_if = item.get("skip_if", False)
  93:             if not isinstance(skip_if, bool):
  94:                 raise ValueError(f"entry {entry_id!r}: skip_if must be a bool")
  95:             entries.append(
  96:                 BatchEntry(
  97:                     id=entry_id,
  98:                     cmd=cmd,
  99:                     adapter=adapter.strip(),
 100:                     cwd=cwd or "",
 101:                     timeout=timeout,
 102:                     bug=item.get("bug") or "",
 103:                     logs=item.get("logs") or "",
 104:                     skip_if=skip_if,
 105:                 )
 106:             )
 107:         return cls(batch_id=batch_id.strip(), repo=repo.strip(), entries=tuple(entries))
 108: 
 109:     @classmethod
 110:     def from_file(cls, path: str | Path) -> "BatchMatrix":
 111:         return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))
 112: 
 113: 
 114: def _markdown_summary(result: dict) -> str:
 115:     lines = [
 116:         f"# Batch report: {result['batch_id']}",
 117:         "",
 118:         f"- repo: {result['repo']}",
 119:         f"- PASS: {result['counts']['PASS']}  FAIL: {result['counts']['FAIL']}  "
 120:         f"SKIP: {result['counts']['SKIP']}",
 121:         "",
 122:         "| id | status | adapter | evidence |",
 123:         "|----|--------|---------|----------|",
 124:     ]
 125:     for item in result["results"]:
 126:         lines.append(
 127:             f"| {item['id']} | {item['status']} | {item['adapter']} | "
 128:             f"{item.get('artifact') or '-'} |"
 129:         )
 130:     return "\n".join(lines) + "\n"
 131: 
 132: 
 133: def run_batch(
 134:     matrix: BatchMatrix,
 135:     *,
 136:     out_dir: str | Path,
 137:     adapter_factory: Callable[[str], Callable] = get_test_adapter,
 138: ) -> dict:
 139:     """Run every entry read-only and write JSON + Markdown evidence."""
 140:     out = Path(out_dir)
 141:     out.mkdir(parents=True, exist_ok=True)
 142:     counts = {"PASS": 0, "FAIL": 0, "SKIP": 0}
 143:     results: list[dict] = []
 144:     for entry in matrix.entries:
 145:         row = {
 146:             "id": entry.id,
 147:             "cmd": entry.cmd,
 148:             "adapter": entry.adapter,
 149:             "cwd": entry.cwd or matrix.repo,
 150:             "status": "SKIP",
 151:             "exit": None,
 152:             "output": "",
 153:             "artifact": None,
 154:             "bug": entry.bug,
 155:             "logs": entry.logs,
 156:         }
 157:         if entry.skip_if:
 158:             row["output"] = "skipped by explicit skip_if"
 159:         else:
 160:             try:
 161:                 adapter = adapter_factory(entry.adapter)
 162:                 code, output = adapter(
 163:                     entry.cmd,
 164:                     cwd=row["cwd"],
 165:                     timeout=entry.timeout or DEFAULT_TIMEOUT,
 166:                     max_output=None,
 167:                 )
 168:                 row["exit"] = code
 169:                 row["output"] = str(output or "")
 170:                 row["status"] = "PASS" if code == 0 else "FAIL"
 171:             except Exception as exc:  # noqa: BLE001 - never silently skip a broken env
 172:                 row["status"] = "FAIL"
 173:                 row["exit"] = 1
 174:                 row["output"] = f"{type(exc).__name__}: {exc}"
 175:         artifact = archive_artifact(out, f"{entry.id}.log", row["output"])
 176:         row["artifact"] = artifact["path"]
 177:         counts[row["status"]] += 1
 178:         results.append(row)
 179:     payload = {
 180:         "batch_id": matrix.batch_id,
 181:         "repo": matrix.repo,
 182:         "counts": counts,
 183:         "exit_code": 1 if counts["FAIL"] else 0,
 184:         "results": results,
 185:     }
 186:     (out / "matrix.json").write_text(
 187:         json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
 188:     )
 189:     (out / "summary.md").write_text(_markdown_summary(payload), encoding="utf-8")
 190:     return payload
 191: 
 192: 
 193: #: Adapters safe to run inside verify's isolated sandbox (no live editor).
 194: _SANDBOX_SAFE_ADAPTERS = frozenset({"shell", "godot-headless", "playwright", "unity-batchmode"})
 195: 
 196: 
 197: def export_task(matrix_result: dict, entry_id: str, *, out_path: str | Path) -> dict:
 198:     """Turn one FAIL/PASS entry into a ``bugfix-loop run`` task file."""
 199:     matches = [row for row in matrix_result.get("results", []) if row["id"] == entry_id]
 200:     if not matches:
 201:         raise ValueError(f"entry {entry_id!r} not found in batch result")
 202:     row = matches[0]
 203:     if row["status"] == "SKIP":
 204:         raise ValueError(f"entry {entry_id!r} was skipped, nothing to export")
 205:     adapter = row.get("adapter") or "shell"
 206:     bug = row.get("bug") or f"batch entry {entry_id} failed (status={row['status']})"
 207:     if adapter not in _SANDBOX_SAFE_ADAPTERS:
 208:         bug += (
 209:             f"\n[batch] original adapter={adapter!r} requires a live editor "
 210:             "and is not used inside verify's isolated sandbox; "
 211:             f"original command: {row['cmd']}"
 212:         )
 213:     logs = row.get("logs") or str(row.get("output") or "")[-2000:]
 214:     task = {
 215:         "task_id": f"{matrix_result['batch_id']}-{entry_id}",
 216:         "repo": matrix_result["repo"],
 217:         "bug": bug,
 218:         "logs": logs,
 219:         "test_cmd": row["cmd"],
 220:         "allow_write": False,
 221:     }
 222:     if adapter in _SANDBOX_SAFE_ADAPTERS and adapter != "shell":
 223:         task["adapter"] = adapter
 224:     path = Path(out_path)
 225:     path.parent.mkdir(parents=True, exist_ok=True)
 226:     path.write_text(json.dumps(task, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
 227:     return task

 succeeded in 241ms:
   1: """#32: read-only batch matrix and uloop-probe adapter."""
   2: 
   3: from __future__ import annotations
   4: 
   5: import json
   6: import os
   7: import sys
   8: import tempfile
   9: import unittest
  10: from pathlib import Path
  11: from unittest import mock
  12: 
  13: sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
  14: 
  15: from bugfix_loop import batch as batch_mod  # noqa: E402
  16: from bugfix_loop import cli  # noqa: E402
  17: from bugfix_loop import uloop_probe  # noqa: E402
  18: from bugfix_loop.runner import load_task  # noqa: E402
  19: 
  20: 
  21: class BatchMatrixTests(unittest.TestCase):
  22:     def test_validates_entries(self):
  23:         for bad in (
  24:             {},
  25:             {"batch_id": "b", "entries": []},
  26:             {"batch_id": "b", "entries": [{"id": "../evil", "cmd": "x"}]},
  27:             {"batch_id": "b", "entries": [{"id": "a", "cmd": "x"}, {"id": "a", "cmd": "y"}]},
  28:             {"batch_id": "b", "entries": [{"id": "a", "cmd": ""}]},
  29:             {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "timeout": 0}]},
  30:             {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "skip_if": "yes"}]},
  31:         ):
  32:             with self.subTest(bad=bad):
  33:                 with self.assertRaises(ValueError):
  34:                     batch_mod.BatchMatrix.from_dict(bad)
  35: 
  36:     def test_run_batch_results_and_evidence(self):
  37:         with tempfile.TemporaryDirectory() as tmp:
  38:             out = Path(tmp) / "out"
  39:             matrix = batch_mod.BatchMatrix.from_dict(
  40:                 {
  41:                     "batch_id": "demo",
  42:                     "repo": tmp,
  43:                     "entries": [
  44:                         {"id": "ok", "cmd": "echo hi"},
  45:                         {"id": "bad", "cmd": "exit 3"},
  46:                         {"id": "skip", "cmd": "echo never", "skip_if": True},
  47:                     ],
  48:                 }
  49:             )
  50:             result = batch_mod.run_batch(matrix, out_dir=out)
  51:             self.assertEqual(result["counts"], {"PASS": 1, "FAIL": 1, "SKIP": 1})
  52:             self.assertEqual(result["exit_code"], 1)
  53:             self.assertTrue((out / "matrix.json").is_file())
  54:             self.assertTrue((out / "summary.md").is_file())
  55:             by_id = {row["id"]: row for row in result["results"]}
  56:             self.assertEqual(by_id["ok"]["status"], "PASS")
  57:             self.assertEqual(by_id["bad"]["exit"], 3)
  58:             self.assertEqual(by_id["skip"]["output"], "skipped by explicit skip_if")
  59:             for row in result["results"]:
  60:                 self.assertTrue(Path(row["artifact"]).is_file())
  61: 
  62:     def test_all_green_exit_code_is_zero(self):
  63:         with tempfile.TemporaryDirectory() as tmp:
  64:             matrix = batch_mod.BatchMatrix.from_dict(
  65:                 {"batch_id": "green", "repo": tmp, "entries": [{"id": "ok", "cmd": "echo ok"}]}
  66:             )
  67:             result = batch_mod.run_batch(matrix, out_dir=Path(tmp) / "out")
  68:             self.assertEqual(result["exit_code"], 0)
  69: 
  70:     def test_export_task_from_failed_entry(self):
  71:         with tempfile.TemporaryDirectory() as tmp:
  72:             out = Path(tmp) / "out"
  73:             matrix = batch_mod.BatchMatrix.from_dict(
  74:                 {
  75:                     "batch_id": "b",
  76:                     "repo": tmp,
  77:                     "entries": [
  78:                         {"id": "bad", "cmd": "exit 2", "bug": "custom bug", "logs": "custom log"},
  79:                         {"id": "skip", "cmd": "echo no", "skip_if": True},
  80:                     ],
  81:                 }
  82:             )
  83:             result = batch_mod.run_batch(matrix, out_dir=out)
  84:             task_path = Path(tmp) / "exported.json"
  85:             task = batch_mod.export_task(result, "bad", out_path=task_path)
  86:             self.assertEqual(task["test_cmd"], "exit 2")
  87:             self.assertEqual(task["bug"], "custom bug")
  88:             self.assertEqual(task["logs"], "custom log")
  89:             loaded = load_task(task_path)
  90:             self.assertEqual(loaded["test_cmd"], "exit 2")
  91:             with self.assertRaises(ValueError):
  92:                 batch_mod.export_task(result, "skip", out_path=task_path)
  93: 
  94:     def test_export_task_from_live_editor_adapter_is_safe(self):
  95:         result = {
  96:             "batch_id": "unity",
  97:             "repo": "E:/proj",
  98:             "results": [
  99:                 {
 100:                     "id": "p1",
 101:                     "status": "FAIL",
 102:                     "adapter": "uloop-probe",
 103:                     "cmd": "FooProbe.Run()",
 104:                     "output": "[FooProbe] FAIL",
 105:                 }
 106:             ],
 107:         }
 108:         with tempfile.TemporaryDirectory() as tmp:
 109:             path = Path(tmp) / "task.json"
 110:             task = batch_mod.export_task(result, "p1", out_path=path)
 111:         self.assertNotIn("adapter", task)  # uloop-probe must not enter verify's sandbox
 112:         self.assertIn("uloop-probe", task["bug"])
 113: 
 114: 
 115: class FakeUloopClient:
 116:     def __init__(self, *, project_path, timeout):
 117:         self.project_path = project_path
 118:         self.calls = []
 119:         self.ready = True
 120:         self.reports = []
 121: 
 122:     def status(self):
 123:         self.calls.append("status")
 124:         return {"Ready": self.ready}
 125: 
 126:     def run(self, *args):
 127:         self.calls.append(" ".join(args))
 128:         if "version" in args:
 129:             return {"Version": "3.23.0"}
 130:         if "focus-window" in args:
 131:             return {"Success": True}
 132:         if "compile" in args:
 133:             return {"Success": True}
 134:         if "control-play-mode" in args:
 135:             return {"Success": True}
 136:         if "execute-dynamic-code" in args:
 137:             code = args[-1]
 138:             if code == "ReadReport()" and self.reports:
 139:                 return {"Result": self.reports.pop(0)}
 140:             return {"Result": "[FooProbe] PASS"}
 141:         raise AssertionError(f"unexpected uloop call: {args}")
 142: 
 143: 
 144: class UloopProbeTests(unittest.TestCase):
 145:     def test_parse_probe_result(self):
 146:         text = "[A] PASS\n[B] FAIL\nFAIL: bad\nPASS\n"
 147:         self.assertEqual(uloop_probe.parse_probe_result(text), (2, 2, 4))
 148:         self.assertEqual(uloop_probe.parse_probe_result("no verdicts"), (0, 0, 0))
 149: 
 150:     def test_sync_probe_lifecycle(self):
 151:         clients = []
 152: 
 153:         def factory(*, project_path, timeout):
 154:             client = FakeUloopClient(project_path=project_path, timeout=timeout)
 155:             clients.append(client)
 156:             return client
 157: 
 158:         code, output = uloop_probe.uloop_probe_adapter(
 159:             "FooProbe.Run()", cwd="E:/proj", client_factory=factory, max_output=None
 160:         )
 161:         self.assertEqual(code, 0)
 162:         self.assertIn("[FooProbe] PASS", output)
 163:         calls = clients[0].calls
 164:         self.assertIn("compile --force-recompile", calls)
 165:         self.assertIn("control-play-mode --action Play", calls)
 166:         self.assertIn("execute-dynamic-code FooProbe.Run()", calls)
 167:         self.assertIn("control-play-mode --action Stop", calls)
 168: 
 169:     def test_async_probe_reads_report_and_counts_failures(self):
 170:         client = FakeUloopClient(project_path="E:/proj", timeout=10)
 171:         client.reports = ["[FooProbe] FAIL", "[FooProbe] PASS"]
 172:         code, output = uloop_probe.uloop_probe_adapter(
 173:             "FooProbe.Start()",
 174:             cwd="E:/proj",
 175:             client_factory=lambda **kw: client,
 176:             poll_interval=0,
 177:             max_output=None,
 178:         )
 179:         self.assertEqual(code, 1)
 180:         self.assertIn("FAIL", output)
 181:         self.assertTrue(any("ReadReport()" in call for call in client.calls))
 182: 
 183:     def test_unready_editor_fails_loudly(self):
 184:         client = FakeUloopClient(project_path=None, timeout=10)
 185:         client.ready = False
 186:         with self.assertRaises(Exception) as ctx:
 187:             uloop_probe.uloop_probe_adapter(
 188:                 "FooProbe.Run()", cwd="", client_factory=lambda **kw: client
 189:             )
 190:         self.assertIn("not ready", str(ctx.exception))
 191: 
 192:     def test_cli_batch_and_export(self):
 193:         import contextlib
 194:         import io
 195: 
 196:         with tempfile.TemporaryDirectory() as tmp:
 197:             root = Path(tmp)
 198:             matrix = root / "matrix.json"
 199:             matrix.write_text(
 200:                 json.dumps(
 201:                     {
 202:                         "batch_id": "cli-demo",
 203:                         "repo": str(root),
 204:                         "entries": [{"id": "bad", "cmd": "exit 1"}],
 205:                     }
 206:                 ),
 207:                 encoding="utf-8",
 208:             )
 209:             out = root / "out"
 210:             stdout = io.StringIO()
 211:             with contextlib.redirect_stdout(stdout):
 212:                 code = cli.main(["--home", str(root), "batch", "--matrix", str(matrix), "--out", str(out)])
 213:             self.assertEqual(code, 1)
 214:             payload = json.loads(stdout.getvalue())
 215:             self.assertEqual(payload["counts"]["FAIL"], 1)
 216:             task_path = root / "task.json"
 217:             with contextlib.redirect_stdout(io.StringIO()):
 218:                 code = cli.main(
 219:                     ["batch-export", "--result", str(out / "matrix.json"), "--entry", "bad", "--out", str(task_path)]
 220:                 )
 221:             self.assertEqual(code, 0)
 222:             self.assertEqual(load_task(task_path)["test_cmd"], "exit 1")
 223: 
 224: 
 225: if __name__ == "__main__":
 226:     unittest.main()

 succeeded in 249ms:
   1: """Unity Editor automation through the third-party uloop CLI.
   2: 
   3: uloop (Unity package ``io.github.hatayama.uloopmcp`` plus a CLI) talks to the
   4: editor's CLI Loop Server.  This module wraps it for the debug probe:
   5: 
   6: - :class:`UloopClient` - a thin, injectable subprocess wrapper that parses
   7:   uloop's JSON replies and fails loudly on ``Success != true``;
   8: - :class:`UloopDebugAdapter` - maps pause points, stepping and watch values
   9:   onto the :class:`~bugfix_loop.probe.DebugAdapter` interface.
  10: 
  11: The Unity editor must already be open with the target project loaded;
  12: ``project_path`` points at that project (not at a verification sandbox).
  13: """
  14: 
  15: from __future__ import annotations
  16: 
  17: import json
  18: import os
  19: import re
  20: import subprocess
  21: 
  22: from .probe import DebugAdapter, DebugAdapterError, register_debug_adapter
  23: from .tools import archive_artifact
  24: 
  25: #: Environment variable overriding the uloop executable (or command prefix).
  26: ULOOP_ENV = "ULOOP_EXECUTABLE"
  27: 
  28: _ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")
  29: 
  30: 
  31: class UloopError(DebugAdapterError):
  32:     """uloop is missing, failed, timed out or returned malformed output."""
  33: 
  34: 
  35: def _parse_json(text: str) -> dict:
  36:     """Extract the first JSON object from possibly noisy uloop output."""
  37:     text = _ANSI_RE.sub("", text)
  38:     start, end = text.find("{"), text.rfind("}")
  39:     if start < 0 or end <= start:
  40:         raise UloopError(f"uloop returned no JSON: {text[-2000:]}")
  41:     try:
  42:         data = json.loads(text[start : end + 1])
  43:     except json.JSONDecodeError as exc:
  44:         raise UloopError(f"uloop returned invalid JSON: {exc}: {text[-2000:]}") from exc
  45:     if not isinstance(data, dict):
  46:         raise UloopError(f"uloop returned a non-object JSON payload: {data!r}")
  47:     return data
  48: 
  49: 
  50: class UloopClient:
  51:     """Run uloop commands and parse their JSON replies.
  52: 
  53:     ``executable`` is a command prefix: a string (``"uloop"``) or a list
  54:     (tests use ``[python, fake_uloop.py]``).  Defaults to ``$ULOOP_EXECUTABLE``
  55:     then ``uloop`` on PATH.
  56:     """
  57: 
  58:     def __init__(self, executable=None, *, project_path=None, timeout: float = 120):
  59:         if executable is None:
  60:             executable = os.environ.get(ULOOP_ENV) or "uloop"
  61:         self.command = [executable] if isinstance(executable, str) else list(executable)
  62:         self.project_path = project_path
  63:         self.timeout = timeout
  64: 
  65:     def run(self, *args, timeout: float | None = None) -> dict:
  66:         command = [*self.command, *[str(arg) for arg in args]]
  67:         if self.project_path:
  68:             command += ["--project-path", str(self.project_path)]
  69:         try:
  70:             proc = subprocess.run(
  71:                 command,
  72:                 capture_output=True,
  73:                 text=True,
  74:                 timeout=timeout or self.timeout,
  75:                 encoding="utf-8",
  76:                 errors="replace",
  77:             )
  78:         except (OSError, subprocess.TimeoutExpired) as exc:
  79:             raise UloopError(f"cannot run uloop {args}: {exc}") from exc
  80:         output = (proc.stdout or "") + (proc.stderr or "")
  81:         if proc.returncode != 0:
  82:             raise UloopError(
  83:                 f"uloop {' '.join(str(arg) for arg in args)} failed "
  84:                 f"(exit {proc.returncode}): {output[-2000:]}"
  85:             )
  86:         data = _parse_json(output)
  87:         if "Success" in data and data["Success"] is not True:
  88:             raise UloopError(
  89:                 f"uloop {' '.join(str(arg) for arg in args)} reported failure: "
  90:                 f"{data.get('Error') or data.get('ErrorMessage') or data}"
  91:             )
  92:         return data
  93: 
  94:     def status(self) -> dict:
  95:         return self.run("status")
  96: 
  97: 
  98: class UloopDebugAdapter(DebugAdapter):
  99:     """Probe adapter backed by uloop pause points and watch expressions.
 100: 
 101:     Not DAP: there is no full locals protocol.  Variables come from the watch
 102:     expressions registered in ``start`` (the ``watch`` scope), and the call
 103:     stack from ``execute-dynamic-code``.
 104:     """
 105: 
 106:     name = "uloop-unity"
 107: 
 108:     #: Cap on dynamic-code output kept in the dump (the probe caps again).
 109:     MAX_STACK_CHARS = 20_000
 110: 
 111:     def __init__(
 112:         self,
 113:         client: UloopClient | None = None,
 114:         *,
 115:         watch_expressions=None,
 116:         artifacts_dir: str | None = None,
 117:     ):
 118:         self.client = client or UloopClient()
 119:         self.watch_expressions = list(watch_expressions or [])
 120:         self.artifacts_dir = artifacts_dir
 121:         self._armed = False
 122:         self._paused = False
 123:         self._watch_ids: list[str] = []
 124: 
 125:     def start(self, *, target: str) -> None:
 126:         status = self.client.status()
 127:         if status.get("Ready") is not True:
 128:             raise DebugAdapterError(
 129:                 f"Unity editor is not ready for uloop (status={status}); "
 130:                 "open the project in Unity first"
 131:             )
 132:         for index, expression in enumerate(self.watch_expressions):
 133:             watch_id = f"bugfix-watch-{index}"
 134:             self.client.run("enable-watch", "--expression", expression, "--id", watch_id)
 135:             self._watch_ids.append(watch_id)
 136:         self._armed = False
 137:         self._paused = False
 138: 
 139:     def set_breakpoint(
 140:         self,
 141:         *,
 142:         file: str | None = None,
 143:         line: int | None = None,
 144:         exception: str | None = None,
 145:         condition: str | None = None,
 146:     ) -> None:
 147:         if exception:
 148:             raise DebugAdapterError(
 149:                 "the uloop adapter does not support exception breakpoints"
 150:             )
 151:         if not file or line is None:
 152:             raise DebugAdapterError("a uloop pause point needs both file and line")
 153:         args = ["enable-pause-point", "--file", file, "--line", str(line)]
 154:         if condition:
 155:             args += ["--hit-when", condition]
 156:         self.client.run(*args)
 157:         self._armed = True
 158:         self._paused = False
 159: 
 160:     def continue_(self) -> dict:
 161:         if not self._armed:
 162:             raise DebugAdapterError("no pause point armed; call set_breakpoint first")
 163:         self.client.run("await-pause-point")
 164:         self._paused = True
 165:         self._archive_logs()
 166:         return {"reason": "pause-point", "threadId": 1}
 167: 
 168:     def _archive_logs(self) -> None:
 169:         """Persist the editor log tail next to the dump (best effort)."""
 170:         if not self.artifacts_dir:
 171:             return
 172:         try:
 173:             logs = self.client.run("get-logs")
 174:         except UloopError:
 175:             return
 176:         try:
 177:             archive_artifact(
 178:                 self.artifacts_dir,
 179:                 "unity-editor-logs.json",
 180:                 json.dumps(logs, ensure_ascii=False, indent=2),
 181:                 kind="log",
 182:                 source="uloop get-logs",
 183:             )
 184:         except OSError:
 185:             # Archiving is best effort: it must never break the debug session.
 186:             return
 187: 
 188:     def step(self, kind: str = "next") -> dict:
 189:         if not self._paused:
 190:             raise DebugAdapterError("not paused; cannot step")
 191:         if kind not in ("next", "in", "out"):
 192:             raise ValueError(f"unknown step kind: {kind!r} (expected next/in/out)")
 193:         # Unity's Play Mode offers a single frame step; all kinds map to it.
 194:         self.client.run("control-play-mode", "--action", "Step")
 195:         return {"reason": "step", "threadId": 1}
 196: 
 197:     def get_stack(self) -> list[dict]:
 198:         data = self.client.run(
 199:             "execute-dynamic-code", "--code", "return System.Environment.StackTrace;"
 200:         )
 201:         text = str(data.get("Result") or "")[: self.MAX_STACK_CHARS]
 202:         frames: list[dict] = []
 203:         for raw in text.splitlines():
 204:             line = raw.strip()
 205:             if not line.startswith("at "):
 206:                 continue
 207:             location = line[3:]
 208:             file_name, number = None, None
 209:             match = re.search(r"\bin ([^()]+?):(\d+)$", location) or re.search(
 210:                 r"\(([^()]+?):(\d+)\)$", location
 211:             )
 212:             if match:
 213:                 file_name, number = match.group(1), int(match.group(2))
 214:             frames.append(
 215:                 {
 216:                     "frame_id": len(frames) + 1,
 217:                     "name": location,
 218:                     "file": file_name,
 219:                     "line": number,
 220:                 }
 221:             )
 222:         return frames
 223: 
 224:     def get_scopes(self, frame_id: int) -> list[dict]:
 225:         if not self._watch_ids:
 226:             return []
 227:         return [{"name": "watch", "variables_reference": 1}]
 228: 
 229:     def get_variables(self, variables_reference: int) -> list[dict]:
 230:         if variables_reference != 1 or not self._watch_ids:
 231:             return []
 232:         data = self.client.run("get-watch-values")
 233:         variables = []
 234:         for item in data.get("Values") or data.get("Watches") or []:
 235:             if not isinstance(item, dict):
 236:                 continue
 237:             variables.append(
 238:                 {
 239:                     "name": str(item.get("Id") or item.get("Expression") or "watch"),
 240:                     "type": str(item.get("Type") or ""),
 241:                     "value": str(item.get("Value")),
 242:                 }
 243:             )
 244:         return variables
 245: 
 246: 
 247: register_debug_adapter("uloop-unity", UloopDebugAdapter)
 248: 
 249: __all__ = ["ULOOP_ENV", "UloopClient", "UloopDebugAdapter", "UloopError"]

 succeeded in 273ms:
   1: OpenAI Codex v0.179.0
   2: --------
   3: workdir: E:\_Proj\LangGraphProj\bugfix-loop
   4: model: gpt-6-luna
   5: provider: openai
   6: approval: never
   7: sandbox: read-only
   8: reasoning effort: max
   9: reasoning summaries: none
  10: session id: 01a2bc5e-a309-7100-b421-0546ebea85ff
  11: --------
  12: user
  13: 缂傚倷鐒﹂〃蹇涘礈濞嗗緷娲箻鐠囪尙顢呮繛杈剧到閹诧紕澹曟禒瀣骇闁绘垵妫楅弸娑欑箾閸欏澧遍柍褜鍓欓崢婊兾ｉ崟顓燁潟婵＄偓鐛攙44闂備焦瀵х粙鎴βㄩ埀顒傜磼鏉堚晛顣肩紒瀣槹瀵板嫰骞囬鐔哥槥 B 闂備礁銈稿褏浜搁崨顖涱潟婵犻潧鐗冮崑?iter-24闂?32 闂備礁鎲￠悷顖涚閿濆鏁嬪ù鍏兼綑缁犮儳鎲搁悧鍫濈瑨婵炲懌鍊濋弻娑㈠Ψ瑜嶆禒婊呯磽瀹ュ拑鍔熼柟鐟板楠炲鎮欏顔筋棞闂備焦瀵х粙鎴λ囬弶鍖¤€挎い鎾卞灩缁犵敻鏌熼柇锔跨凹闁哥偛顦甸弻锟犲焵椤掑嫭鍋￠柡澶婃櫇濡ゅ懏鐓忛柛鈩冾殔閳ь剝顕х叅闁秆勵殔缁犳娊鏌曟径妯煎帥闁搞們鍨婚埀顒冾潐閹爼宕曢幍顔剧闁哄啫鐗嗙粈宀勬煙椤撶喎鍧婇柛?闂備浇銆€閸嬫捇鏌ｉ悢鍛婄凡鐞氱喖姊?- src/bugfix_loop/batch.py闂備焦瀵х粙鎴︽偋婵犲洤钃熷┑鐘插暞濞呯娀鏌ｉ幋婵囧窛缂佲偓閸℃稒鐓ユ繛鎴炵懐閸庢tchEntry/BatchMatrix 闂備礁鎼粙鍕崲濠靛鍋樻繛鍡樻尰閺咁剟鏌涜濡?闂備浇鐨崱姗嗘闂佽鍠楀ú鐔风暦閿熺姴鍗虫俊顖氬槻娴滄儳霉閿濆懏鍟為柡鍡樼矊閳藉骞橀姘闂備線娼уΛ鏃堝箒閻犵さ 闂傚倸鍊搁悧蹇涘磻閻旂厧鐓橀柡宥庡幖杩濇繛鎴炴⒒瑜扮北eout闂備線娼уΛ鏃€寰勯悞婕_if闂備焦瀵х粙鎴βㄩ埀顒傜磼鏉堚晜绠穟n_batch 闂備礁鎲￠悷顖涚閿濆鏁嬪ù鍏兼綑缁犮儳鎲搁幋锔衡偓渚€骞嬮敂鑺ユ珫闂侀潻瀵屽鐩⊿/FAIL/SKIP闂備焦瀵х粙鎴︽儔閼测晛鍨濋梺鍨儑閳绘梻鈧箍鍎遍ˇ鐗堫殰椤栨凹娼℃繛鎴炵懐閻掗箖鏌ｉ幋顖炴婵炵厧顭峰畷鍫曞煛娴ｈ櫣鏆板┑鐘媰閸愩劍娈婚梺杞扮閿曪箓骞忛悩娲绘晬闁靛牆娲ㄩˇ顐︽⒑閹稿海鈽夐柤娲诲灣缁辩偞绻濋崒銈嗙闂佹寧绻傚Λ娑樜ｉ妸銉富?stdout 濠?matrix.json/summary.md闂備焦瀵х粙鎴︽儗閸岀偛鐒垫い鎴ｆ娴滈箖姊洪崨濠傜伇婵炲拑缍侀幃銉ヮ煥閸繄顦ч梺闈浤涢崱娑欑サ 0 / 濠电偛顕慨楣冾敊婵犲嫮鍗?FAIL 1闂備焦瀵х粙鎺楁儗閻栨攽ort_task 闂佽娴烽弫鎼佸储瑜斿畷?task.json闂備焦瀵х粙鎴濐焽椤﹀紮e-editor adapter 闂備胶鍘ч〃搴㈢濠婂嫭鍙忛柍鍝勬噹閸屻劎绱撴担濮戭亞绮╃€涙﹩娈介柣鎰皺閸╋絾淇婄紒銏犳灓闁归濮烽埀顒佺⊕钃辨い顐ｇ墵閺屻劌鈽夊鍡樞ら梺?- src/bugfix_loop/uloop_probe.py闂備焦瀵х粙鎴︽偋婵犲洤钃熷┑鐘插暞濞呯娀鏌ｉ幋婵囧窛缂佲偓閸℃稒鐓ユ繛鎴炵懐閸旀Γoop-probe adapter闂備焦瀵х粙鎴︽嚐椤栨稒娅犻柣妯兼暩绾?status/version/focus-window闂備焦瀵х粙鎴︽偩閻攷pile --force-recompile 闂?control-play-mode Play 闂?execute-dynamic-code 闂?finally Stop闂備焦瀵х粙鎴︽偋閸涱垳绠斿鑸靛姇缁狙囨煃?Unity闂備焦瀵х粙鎴βㄩ埀顒傜磼鏉堫偂鍚柟鍙夋尦閺佹劙宕卞▎灞戒壕?[Tag] PASS/FAIL 闂佽崵鍋炵粙鎴﹀嫉椤掑嫬姹查柣鏂挎啞婵瓨绻濇繝鍌滃闁稿鎹囬崺鈧い鎺戝缁€鍕煣韫囨挻璐￠柛銊﹀▕閺屻劌鈽夊▎蹇ｆtart() 闁诲孩顔栭崰鏍磹瑜版帩鏁嗛柣鎰摠婵粍銇勯弮鈧娆撳吹?ReadReport()闂?- src/bugfix_loop/adapters.py闂備焦瀵х粙鎺楁偤閳ZY_TEST_ADAPTER_MODULES 闂?uloop-probe闂?- src/bugfix_loop/cli.py闂備焦瀵х粙鎺楁偤閻烆柡ch / batch-export 闂佽瀛╃粙鎺楀礉閺囥垹绠犻柍鈺佸暟椤╃兘鏌曢崼婵堢妤犵儐鏅tch 闂佸搫顦弲婊堝蓟閵娿儍?matrix.exit_code闂?- tests/test_batch.py闂備焦瀵х粙鎴︽偋婵犲洤钃熷┑鐘插暞濞?10 濠碉紕鍋戦崐妤€鈻嶉姀銏☆潟婵鍩栭弲顒勬倵閻熸壆鈹媍eptance/24-batch/闂備焦瀵х粙鎴濐焽閻х晧rix.json + README闂備焦瀵х粙鎴λ囬銏犵劦?闂佽楠稿﹢閬嶅磻閻愮數鐭堥柟缁㈠枟閺咁剟鏌涢敂鑺ヮ潏I闂備焦瀵х粙鎴βㄩ埀顒傜磼鏉堚晜鐝癮tch exit 1闂備焦瀵х粙鎴︽偩閻敆nts PASS=1 FAIL=1 SKIP=1闂備焦瀵х粙鎴︻敊閹剁灋mary.md 濠?artifacts 闂備浇袙閸嬫捇鏌ｉ敐鍛拱缁剧偓鎮傞弻銊モ槈濞嗘垹鍘癮tch-export 闂備焦鐪归崹濠氬窗閹版澘鍨?task.json闂備焦瀵х粙鎺旂矙閹寸姵鏆滄い鎰剁悼椤╃兘鏌熼幆褏鎽犻柣搴枛闇夐柣妯烘惈閻撴劖绻濋埀顒勵敇閵忕姷鍝楀Δ鐘靛仜缁ㄩ亶宕?闂備胶纭堕弲鐐测枍閿濆鍚归幖娣妽閺咁剚鎱ㄥ┑鍡楃姱thon 闂備胶顭堢换鍫ュ礉閹达箑闂?321 tests OK闂? skip闂備焦瀵х粙鎴λ囬銏犵劦?闂備礁鎲￠悷顖炲垂閻㈠憡鍎婂璺侯儏椤曡鲸銇勮箛鎾愁仼闁诲繑鐓￠弻鐔烘嫚閳ヨ櫕鐝紓?
  14: 1. batch 缂傚倸鍊烽悞锔炬崲閳ь剛绱掑Δ鈧ˇ鎵矚闁稁鏁婇柤鎭掑劜濮ｅ姊洪悜鈺傛珦闁哥姵顨婇幃銉╂晲閸℃瑯娴勯梺瑙勫劤绾绢厼顫濋妸鈺傜厵閻庢稒顭囨晶閬嶆煛娴ｈ宕屾鐐差儔楠炲洭顢涢埀顒佸緞鐎ｎ兘鏋栨繛鎾磋壘閿曪箓鐛姀鈶╁亾濞堝灝鏋涢柛濠冩倐閹儵宕奸弴鐔蜂虎濡炪倖鐗楅崙褰掑汲閺冨牊鈷戦柟绋挎捣閹冲棙銇勯弴妯衡偓娑氱不濞戙垹宸濇繛锝庡厴閸?FAIL 闂備礁鍚嬪姗€鎯岄崒姘肩劷?SKIP闂?2. matrix 闂備礁鎼粙鍕崲濠靛鍋樻繛鍡樻尭缁狀垶鏌熼悜妯烩拻闁告绮撳娲箵閹烘枬銏°亜?闂傚倸鍊搁悧蹇涘磻閻愬灚鍏?id闂備線娼уΛ鏃堟嚄閸洖鐓?cmd闂備線娼уΛ鏃€娼忓〒濯榚out<1闂備線娼уΛ鏃€寰勯悞婕_if 闂?bool闂?3. 闂傚倷绶￠崑鈧柛瀣崌閺屾盯骞嬮敐鍡╀哗闂佺粯鐗楃划宥囩矙婢跺鍎熼柨婵嗘处鐏忔繈姊洪崫鍕靛剱缂侇喖鐗忕划鈺呭箻椤旇棄娈滈柡澶婄墕婢х晫绮堥崟顖涚厱闊洤顑呮俊鍧楁偣?0 / 濠电偛顕慨楣冾敊婵犲嫮鍗?FAIL 闂?0闂備焦瀵х粙鎴βㄩ埀顒傜磼鏉堚晜澶凨IP 濠电偞鍨堕幐鍝ョ矓閻ゎ垼鏉洪梻浣告啞閻燂箓宕归悽绋课﹂柟瀵稿У鐎氬鏌曟径娑氬矝闁?4. export_task 闂?uloop-probe 缂?live-editor adapter 濠电偞鍨堕幐鍝ョ矓鐎靛憡顐介梺顒€绉寸粈鍐╃箾閸℃绠扮€?task.adapter闂備焦瀵х粙鎴︽儗閸屾稑顕遍柍鍝勬噹缁€鍌溾偓骞垮劚閻楀繒绮绘繝姘厱?verify 闂傚倸鍊搁幊蹇擃潖婵犳埃鈧牠宕堕鈧粈鍫熴亜閺嶃劎鈯曢柟鐑戒憾閺?5. uloop-probe闂備焦瀵х粙鎺戭潩閵娧勵潟妞ゅ繐鎳忕紞鍥煙鐎涙绠栭柣婵勫€濋弻锟犲醇椤愶紕鐩庡┑顔角滈崝搴ｆ閹烘鏁傞柛鏇ㄥ幘閻ｈ鲸淇婇悙顏勨偓妤冨垝椤栨稒鍙忛煫鍥ㄧ☉閻銇勯弽銊р姇闁诡垱鐟ラ湁闁挎繂妫涢惌鎺楁煛娴ｉ潻鍔熼柟椋庡█椤㈡盯濡堕崶褑鈧笌top 闂傚鍋勫ú銈夊箠濮椻偓婵＄绠涘☉妯诲祶?finally闂備焦瀵х粙鎺楁儗鐎涚⒓g] FAIL 闂備礁鎲＄敮鍥磹濡ゅ啠鍋撳☉鎺撴珚闁轰礁绉撮埥澶娢熼懖鈺嬬闯婵?ReadReport 婵犳鍠楃换鎰緤閸ф鐏虫俊顖滅帛婵粍銇勯弮鈧娆撳吹閸曨垱鐓?闂佸搫顦悧濠囧箰閹间礁鍚规い鎾卞灪閺咁剚鎱ㄥ┑鍡欑煗RDICT: go | adjust | no-go闂備焦瀵х粙鎺楁嚄鐎涚ΘT_FIX闂備焦瀵х粙鎴濐焽濮濓箥e:line + 闂備礁鎲￠悷顖炲垂閻㈠憡鍎婂璺侯儏椤曡鲸銇勮箛鎾愁仼闁诲繑鐓￠弻鐔烘嫚閳ヨ櫕鐝紓? OPTIONAL / NOTES闂?
  15: 
  16: codex
  17: 闂備胶鎳撻悺銊╁垂瀹曞洦顫曞ù鐓庣摠閸庡酣鎮楀☉娅亝寰勫鍡曠箚妞ゆ劗鍠庢禍楣冩⒑閸濆嫯顫﹂柛搴ら哺鐎靛ジ骞囬鐔奉€撳┑鐘诧工閸燁偊姊惧Ο琛℃闁瑰灝鍟獮妯荤箾?diff闂備線娼уΛ鏃堟嚄鐠哄ソ瑙勫緞閹邦剛顦ч梺鍛婂姌鐏忔瑩寮舵禒瀣厽婵犲﹤瀚欢鏌ユ煙?acceptance 闂備礁鎼粔宄般€掗崷顓燁偨闁靛鏅滈弲顒佺箾閹寸偟鎳冮柣锕佸吹缁辨挻鎷呴崷顓熷櫑闂佹悶鍊ら崣鍐箚閸愵喖绀嬫い鎰╁€曢弫銈囩磽娴ｇ懓鍔ら柕鍥焽缁厽寰勯幇顓犲帓閻庡箍鍎遍悧蹇涙偘閹惧绠鹃柡澶嬪焾閸庢捇鏌ｉ敂璇茬仸闁轰礁绉舵禒锕傛寠婢跺鏁梻浣侯焾椤戝棗鐣濈粙娆剧劷闁靛牆顦粻鎴澝归敐鍛棌闁告埃鍋撻梻浣告惈鐞氼偊宕曢柆宥嗗殣闁绘柨鍚嬮崑銊╂煏婵炲灝鍔氶悹浣圭叀閹鎲撮崟顓犲彎缂傚倸绉撮幊姗€骞嗛崘顔肩妞ゆ洖鎳忛弬鈧梻浣告啞閻熴儵宕查弻銉ュ瀭妞ゅ繐鐗嗙粈鍕煣韫囨挻璐℃繛澶堝灲閹鎷呴柅娑滃焻闂?exec
  18: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short; git diff -- src/bugfix_loop/batch.py src/bugfix_loop/uloop_probe.py src/bugfix_loop/adapters.py src/bugfix_loop/cli.py tests/test_batch.py acceptance/24-batch/matrix.json acceptance/24-batch/README.md; rg --files src/bugfix_loop tests acceptance/24-batch' in E:\_Proj\LangGraphProj\bugfix-loop
  19:  succeeded in 243ms:
  20:  M src/bugfix_loop/adapters.py
  21:  M src/bugfix_loop/cli.py
  22: ?? acceptance/24-batch/
  23: ?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md
  24: ?? src/bugfix_loop/batch.py
  25: ?? src/bugfix_loop/uloop_probe.py
  26: ?? tests/test_batch.py
  27: diff --git a/src/bugfix_loop/adapters.py b/src/bugfix_loop/adapters.py
  28: index 262ccaa..3e91703 100644
  29: --- a/src/bugfix_loop/adapters.py
  30: +++ b/src/bugfix_loop/adapters.py
  31: @@ -39,7 +39,10 @@ _ADAPTERS: dict[str, TestAdapter] = {}
  32:  
  33:  #: Adapters whose module registers itself on import (keeps optional
  34:  #: dependencies out of the core import path).
  35: -_LAZY_TEST_ADAPTER_MODULES = {"wechat-devtools": "bugfix_loop.wechat"}
  36: +_LAZY_TEST_ADAPTER_MODULES = {
  37: +    "wechat-devtools": "bugfix_loop.wechat",
  38: +    "uloop-probe": "bugfix_loop.uloop_probe",
  39: +}
  40:  
  41:  
  42:  def register_test_adapter(name: str, adapter: TestAdapter) -> None:
  43: diff --git a/src/bugfix_loop/cli.py b/src/bugfix_loop/cli.py
  44: index 6c504fe..d56e993 100644
  45: --- a/src/bugfix_loop/cli.py
  46: +++ b/src/bugfix_loop/cli.py
  47: @@ -13,6 +13,7 @@ import sys
  48:  from pathlib import Path
  49:  
  50:  from . import __version__, runtime
  51: +from .batch import BatchMatrix, export_task, run_batch
  52:  from .runner import apply as apply_thread
  53:  from .runner import inspect as inspect_thread
  54:  from .runner import resume as resume_thread
  55: @@ -84,6 +85,17 @@ def build_parser() -> argparse.ArgumentParser:
  56:          "--revert", action="store_true", help="restore the repo from the backup manifest"
  57:      )
  58:  
  59: +    batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
  60: +    batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
  61: +    batch.add_argument("--out", metavar="DIR", help="output directory (default: <home>/.bugfix-loop/batches/<batch_id>)")
  62: +
  63: +    batch_export = sub.add_parser(
  64: +        "batch-export", help="export one batch entry as a bugfix-loop run task.json"
  65: +    )
  66: +    batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
  67: +    batch_export.add_argument("--entry", required=True, help="entry id")
  68: +    batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
  69: +
  70:      sub.add_parser("engine", help="print the active graph engine")
  71:  
  72:      return parser
  73: @@ -92,6 +104,7 @@ def build_parser() -> argparse.ArgumentParser:
  74:  def main(argv=None) -> int:
  75:      parser = build_parser()
  76:      args = parser.parse_args(argv)
  77: +    exit_code = 0
  78:      try:
  79:          if args.command == "run":
  80:              if args.max_attempts is not None and args.max_attempts < 1:
  81: @@ -122,6 +135,16 @@ def main(argv=None) -> int:
  82:                  revert=args.revert,
  83:              )
  84:              _emit(result)
  85: +        elif args.command == "batch":
  86: +            matrix = BatchMatrix.from_file(args.matrix)
  87: +            out = Path(args.out) if args.out else Path(args.home) / ".bugfix-loop" / "batches" / matrix.batch_id
  88: +            result = run_batch(matrix, out_dir=out)
  89: +            _emit(result)
  90: +            exit_code = result["exit_code"]
  91: +        elif args.command == "batch-export":
  92: +            data = json.loads(Path(args.result).read_text(encoding="utf-8"))
  93: +            task = export_task(data, args.entry, out_path=args.out)
  94: +            _emit({"task": str(Path(args.out)), "task_id": task["task_id"]})
  95:          elif args.command == "engine":
  96:              _emit({"engine": runtime.resolve_engine()})
  97:      except (OSError, ValueError, RuntimeError, KeyError) as exc:
  98: @@ -130,4 +153,4 @@ def main(argv=None) -> int:
  99:      except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
 100:          print(f"bugfix-loop: error: {exc}", file=sys.stderr)
 101:          return 1
 102: -    return 0
 103: +    return exit_code
 104: acceptance/24-batch\README.md
 105: acceptance/24-batch\matrix.json
 106: src/bugfix_loop\__main__.py
 107: src/bugfix_loop\__init__.py
 108: src/bugfix_loop\wechat.py
 109: src/bugfix_loop\uloop_probe.py
 110: src/bugfix_loop\uloop.py
 111: src/bugfix_loop\tool_agent.py
 112: src/bugfix_loop\tools.py
 113: src/bugfix_loop\task.py
 114: src/bugfix_loop\state.py
 115: src/bugfix_loop\runtime.py
 116: src/bugfix_loop\runner.py
 117: src/bugfix_loop\probe.py
 118: src/bugfix_loop\opencode_config.py
 119: src/bugfix_loop\nodes.py
 120: src/bugfix_loop\llm.py
 121: src/bugfix_loop\graph.py
 122: src/bugfix_loop\dap.py
 123: src/bugfix_loop\cli.py
 124: src/bugfix_loop\cdp.py
 125: src/bugfix_loop\batch.py
 126: src/bugfix_loop\adapters.py
 127: tests\test_cdp.py
 128: tests\test_wechat.py
 129: tests\test_bugfix_loop.py
 130: tests\test_verification_integrity.py
 131: tests\test_batch.py
 132: tests\test_uloop.py
 133: tests\fake_playwright.py
 134: tests\test_tool_agent.py
 135: tests\test_task_spec.py
 136: tests\test_shared_board.py
 137: tests\test_probe.py
 138: tests\test_patch_apply.py
 139: tests\test_opencode_config.py
 140: tests\test_adapters.py
 141: tests\test_engine_parity.py
 142: tests\fake_unity.py
 143: tests\fake_dap_adapter.py
 144: tests\fake_hdc.py
 145: tests\fake_uloop.py
 146: tests\fake_adb.py
 147: tests\fake_godot.py
 148: 
 149: exec
 150: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/uloop_probe.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 151: exec
 152: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/batch.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 153: exec
 154: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'tests/test_batch.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 155: exec
 156: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 157: exec
 158: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/uloop.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 159: exec
 160: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/adapters.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 161: exec
 162: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'acceptance/24-batch/matrix.json' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 163: exec
 164: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/cli.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 165: exec
 166: "C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'acceptance/24-batch/README.md' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 167:  succeeded in 229ms:
 168:    1: """Read-only uloop probe execution for batch mode (#32).
 169:    2: 
 170:    3: Unlike every other test adapter, ``uloop-probe`` is *never* used inside
 171:    4: verify's isolated sandbox: it drives the live Unity Editor through uloop and
 172:    5: parses PASS/FAIL verdicts from the probe's Result text.
 173:    6: """
 174:    7: 
 175:    8: from __future__ import annotations
 176:    9: 
 177:   10: import re
 178:   11: import time
 179:   12: 
 180:   13: from .adapters import register_test_adapter
 181:   14: from .tools import DEFAULT_TIMEOUT
 182:   15: 
 183:   16: #: One verdict per line: "[Tag] PASS", "[Tag] FAIL", "PASS", "FAIL".
 184:   17: _VERDICT_RE = re.compile(r"^\s*(?:\[[^\]]+\]\s*)?(PASS|FAIL)\b", re.M)
 185:   18: 
 186:   19: 
 187:   20: def parse_probe_result(text: str) -> tuple[int, int, int]:
 188:   21:     """Return ``(fail, pass, total)`` counts from probe output."""
 189:   22:     verdicts = _VERDICT_RE.findall(str(text or ""))
 190:   23:     return (
 191:   24:         verdicts.count("FAIL"),
 192:   25:         verdicts.count("PASS"),
 193:   26:         len(verdicts),
 194:   27:     )
 195:   28: 
 196:   29: 
 197:   30: def _result_text(data: dict) -> str:
 198:   31:     for key in ("Result", "result", "Output", "output", "Message", "message"):
 199:   32:         value = data.get(key)
 200:   33:         if isinstance(value, str):
 201:   34:             return value
 202:   35:     return ""
 203:   36: 
 204:   37: 
 205:   38: def uloop_probe_adapter(
 206:   39:     cmd: str,
 207:   40:     *,
 208:   41:     cwd: str,
 209:   42:     timeout: int = DEFAULT_TIMEOUT,
 210:   43:     max_output: int | None = 20_000,
 211:   44:     client_factory=None,
 212:   45:     poll_interval: float = 1.0,
 213:   46: ):
 214:   47:     """Run a dynamic-code probe against the live Unity editor (read-only).
 215:   48: 
 216:   49:     ``cmd`` is the C# expression to execute (e.g. ``FooProbe.Run()`` or
 217:   50:     ``FooProbe.Start()``).  For asynchronous ``Start()`` probes the adapter
 218:   51:     waits and calls ``ReadReport()`` until a verdict appears.  A missing or
 219:   52:     unready editor is a loud ``UloopError``, never a silent skip.
 220:   53:     """
 221:   54:     from .uloop import UloopClient, UloopError
 222:   55: 
 223:   56:     factory = client_factory or (
 224:   57:         lambda project_path, timeout: UloopClient(project_path=project_path, timeout=timeout)
 225:   58:     )
 226:   59:     client = factory(project_path=cwd or None, timeout=timeout)
 227:   60:     status = client.status()
 228:   61:     if status.get("Ready") is not True:
 229:   62:         raise UloopError(
 230:   63:             "Unity editor is not ready for uloop-probe "
 231:   64:             f"(status={status}); open the project in Unity and enable uloop first"
 232:   65:         )
 233:   66:     try:
 234:   67:         client.run("version")
 235:   68:     except UloopError:
 236:   69:         pass  # version is informational only
 237:   70:     try:
 238:   71:         client.run("focus-window")
 239:   72:     except UloopError:
 240:   73:         pass  # best-effort focus recovery (Run In Background discipline)
 241:   74:     client.run("compile", "--force-recompile")
 242:   75:     client.run("control-play-mode", "--action", "Play")
 243:   76: 
 244:   77:     deadline = time.monotonic() + timeout
 245:   78:     texts: list[str] = []
 246:   79:     try:
 247:   80:         first = client.run("execute-dynamic-code", cmd)
 248:   81:         texts.append(_result_text(first) or str(first))
 249:   82:         if "Start(" in cmd:
 250:   83:             # Async probe: poll ReadReport() until a verdict line appears.
 251:   84:             while time.monotonic() < deadline:
 252:   85:                 fail, _passed, total = parse_probe_result("\n".join(texts))
 253:   86:                 if total and fail:
 254:   87:                     break
 255:   88:                 report = client.run("execute-dynamic-code", "ReadReport()")
 256:   89:                 text = _result_text(report) or str(report)
 257:   90:                 if text and (not texts or text != texts[-1]):
 258:   91:                     texts.append(text)
 259:   92:                 if _VERDICT_RE.search(text):
 260:   93:                     break
 261:   94:                 time.sleep(poll_interval)
 262:   95:         else:
 263:   96:             fail, _passed, total = parse_probe_result("\n".join(texts))
 264:   97:             if total == 0:
 265:   98:                 texts.append("no probe verdict found (expected PASS/FAIL lines)")
 266:   99:     finally:
 267:  100:         # Stop Play mode; never kill the Unity process.
 268:  101:         try:
 269:  102:             client.run("control-play-mode", "--action", "Stop")
 270:  103:         except UloopError:
 271:  104:             pass
 272:  105: 
 273:  106:     output = "\n".join(texts)
 274:  107:     if max_output is not None:
 275:  108:         output = output[-max_output:]
 276:  109:     fail, _passed, total = parse_probe_result(output)
 277:  110:     exit_code = fail if fail else (0 if total else 1)
 278:  111:     return exit_code, output
 279:  112: 
 280:  113: 
 281:  114: register_test_adapter("uloop-probe", uloop_probe_adapter)
 282: 
 283:  succeeded in 225ms:
 284:    1: """Read-only batch regression mode (#32).
 285:    2: 
 286:    3: ``batch --matrix`` executes a list of CLI commands / probes and writes a
 287:    4: PASS/FAIL/SKIP matrix plus per-entry evidence.  It never generates patches and
 288:    5: never modifies the target repository.  A FAIL entry can be exported as a
 289:    6: ``task.json`` for ``bugfix-loop run``.
 290:    7: """
 291:    8: 
 292:    9: from __future__ import annotations
 293:   10: 
 294:   11: import json
 295:   12: import re
 296:   13: from dataclasses import dataclass
 297:   14: from pathlib import Path
 298:   15: from typing import Callable
 299:   16: 
 300:   17: from .adapters import get_test_adapter
 301:   18: from .tools import DEFAULT_TIMEOUT, archive_artifact
 302:   19: 
 303:   20: _SAFE_ID = re.compile(r"^[A-Za-z0-9._-]+$")
 304:   21: 
 305:   22: 
 306:   23: @dataclass(frozen=True)
 307:   24: class BatchEntry:
 308:   25:     id: str
 309:   26:     cmd: str
 310:   27:     adapter: str = "shell"
 311:   28:     cwd: str = ""
 312:   29:     timeout: int | None = None
 313:   30:     bug: str = ""
 314:   31:     logs: str = ""
 315:   32:     skip_if: bool = False
 316:   33: 
 317:   34:     def to_dict(self) -> dict:
 318:   35:         return {
 319:   36:             "id": self.id,
 320:   37:             "cmd": self.cmd,
 321:   38:             "adapter": self.adapter,
 322:   39:             "cwd": self.cwd,
 323:   40:             "timeout": self.timeout,
 324:   41:             "bug": self.bug,
 325:   42:             "logs": self.logs,
 326:   43:             "skip_if": self.skip_if,
 327:   44:         }
 328:   45: 
 329:   46: 
 330:   47: @dataclass(frozen=True)
 331:   48: class BatchMatrix:
 332:   49:     batch_id: str
 333:   50:     repo: str
 334:   51:     entries: tuple[BatchEntry, ...]
 335:   52: 
 336:   53:     @classmethod
 337:   54:     def from_dict(cls, data: object) -> "BatchMatrix":
 338:   55:         if not isinstance(data, dict):
 339:   56:             raise ValueError("batch matrix must be a JSON object")
 340:   57:         batch_id = data.get("batch_id")
 341:   58:         repo = data.get("repo") or "."
 342:   59:         raw_entries = data.get("entries")
 343:   60:         if not isinstance(batch_id, str) or not batch_id.strip():
 344:   61:             raise ValueError("batch_id must be a non-empty string")
 345:   62:         if not isinstance(repo, str) or not repo.strip():
 346:   63:             raise ValueError("repo must be a non-empty string")
 347:   64:         if not isinstance(raw_entries, list) or not raw_entries:
 348:   65:             raise ValueError("entries must be a non-empty list")
 349:   66:         entries: list[BatchEntry] = []
 350:   67:         seen: set[str] = set()
 351:   68:         for item in raw_entries:
 352:   69:             if not isinstance(item, dict):
 353:   70:                 raise ValueError("each entry must be an object")
 354:   71:             entry_id = item.get("id")
 355:   72:             cmd = item.get("cmd")
 356:   73:             if not isinstance(entry_id, str) or not _SAFE_ID.fullmatch(entry_id):
 357:   74:                 raise ValueError(f"invalid entry id: {entry_id!r}")
 358:   75:             if entry_id in seen:
 359:   76:                 raise ValueError(f"duplicate entry id: {entry_id!r}")
 360:   77:             seen.add(entry_id)
 361:   78:             if not isinstance(cmd, str) or not cmd.strip():
 362:   79:                 raise ValueError(f"entry {entry_id!r}: cmd must be a non-empty string")
 363:   80:             adapter = item.get("adapter", "shell")
 364:   81:             if not isinstance(adapter, str) or not adapter.strip():
 365:   82:                 raise ValueError(f"entry {entry_id!r}: adapter must be a string")
 366:   83:             timeout = item.get("timeout")
 367:   84:             if timeout is not None and (
 368:   85:                 isinstance(timeout, bool) or not isinstance(timeout, int) or timeout < 1
 369:   86:             ):
 370:   87:                 raise ValueError(f"entry {entry_id!r}: timeout must be an int >= 1")
 371:   88:             cwd = item.get("cwd", "")
 372:   89:             for field_name in ("cwd", "bug", "logs"):
 373:   90:                 if item.get(field_name) is not None and not isinstance(item[field_name], str):
 374:   91:                     raise ValueError(f"entry {entry_id!r}: {field_name} must be a string")
 375:   92:             skip_if = item.get("skip_if", False)
 376:   93:             if not isinstance(skip_if, bool):
 377:   94:                 raise ValueError(f"entry {entry_id!r}: skip_if must be a bool")
 378:   95:             entries.append(
 379:   96:                 BatchEntry(
 380:   97:                     id=entry_id,
 381:   98:                     cmd=cmd,
 382:   99:                     adapter=adapter.strip(),
 383:  100:                     cwd=cwd or "",
 384:  101:                     timeout=timeout,
 385:  102:                     bug=item.get("bug") or "",
 386:  103:                     logs=item.get("logs") or "",
 387:  104:                     skip_if=skip_if,
 388:  105:                 )
 389:  106:             )
 390:  107:         return cls(batch_id=batch_id.strip(), repo=repo.strip(), entries=tuple(entries))
 391:  108: 
 392:  109:     @classmethod
 393:  110:     def from_file(cls, path: str | Path) -> "BatchMatrix":
 394:  111:         return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))
 395:  112: 
 396:  113: 
 397:  114: def _markdown_summary(result: dict) -> str:
 398:  115:     lines = [
 399:  116:         f"# Batch report: {result['batch_id']}",
 400:  117:         "",
 401:  118:         f"- repo: {result['repo']}",
 402:  119:         f"- PASS: {result['counts']['PASS']}  FAIL: {result['counts']['FAIL']}  "
 403:  120:         f"SKIP: {result['counts']['SKIP']}",
 404:  121:         "",
 405:  122:         "| id | status | adapter | evidence |",
 406:  123:         "|----|--------|---------|----------|",
 407:  124:     ]
 408:  125:     for item in result["results"]:
 409:  126:         lines.append(
 410:  127:             f"| {item['id']} | {item['status']} | {item['adapter']} | "
 411:  128:             f"{item.get('artifact') or '-'} |"
 412:  129:         )
 413:  130:     return "\n".join(lines) + "\n"
 414:  131: 
 415:  132: 
 416:  133: def run_batch(
 417:  134:     matrix: BatchMatrix,
 418:  135:     *,
 419:  136:     out_dir: str | Path,
 420:  137:     adapter_factory: Callable[[str], Callable] = get_test_adapter,
 421:  138: ) -> dict:
 422:  139:     """Run every entry read-only and write JSON + Markdown evidence."""
 423:  140:     out = Path(out_dir)
 424:  141:     out.mkdir(parents=True, exist_ok=True)
 425:  142:     counts = {"PASS": 0, "FAIL": 0, "SKIP": 0}
 426:  143:     results: list[dict] = []
 427:  144:     for entry in matrix.entries:
 428:  145:         row = {
 429:  146:             "id": entry.id,
 430:  147:             "cmd": entry.cmd,
 431:  148:             "adapter": entry.adapter,
 432:  149:             "cwd": entry.cwd or matrix.repo,
 433:  150:             "status": "SKIP",
 434:  151:             "exit": None,
 435:  152:             "output": "",
 436:  153:             "artifact": None,
 437:  154:             "bug": entry.bug,
 438:  155:             "logs": entry.logs,
 439:  156:         }
 440:  157:         if entry.skip_if:
 441:  158:             row["output"] = "skipped by explicit skip_if"
 442:  159:         else:
 443:  160:             try:
 444:  161:                 adapter = adapter_factory(entry.adapter)
 445:  162:                 code, output = adapter(
 446:  163:                     entry.cmd,
 447:  164:                     cwd=row["cwd"],
 448:  165:                     timeout=entry.timeout or DEFAULT_TIMEOUT,
 449:  166:                     max_output=None,
 450:  167:                 )
 451:  168:                 row["exit"] = code
 452:  169:                 row["output"] = str(output or "")
 453:  170:                 row["status"] = "PASS" if code == 0 else "FAIL"
 454:  171:             except Exception as exc:  # noqa: BLE001 - never silently skip a broken env
 455:  172:                 row["status"] = "FAIL"
 456:  173:                 row["exit"] = 1
 457:  174:                 row["output"] = f"{type(exc).__name__}: {exc}"
 458:  175:         artifact = archive_artifact(out, f"{entry.id}.log", row["output"])
 459:  176:         row["artifact"] = artifact["path"]
 460:  177:         counts[row["status"]] += 1
 461:  178:         results.append(row)
 462:  179:     payload = {
 463:  180:         "batch_id": matrix.batch_id,
 464:  181:         "repo": matrix.repo,
 465:  182:         "counts": counts,
 466:  183:         "exit_code": 1 if counts["FAIL"] else 0,
 467:  184:         "results": results,
 468:  185:     }
 469:  186:     (out / "matrix.json").write_text(
 470:  187:         json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
 471:  188:     )
 472:  189:     (out / "summary.md").write_text(_markdown_summary(payload), encoding="utf-8")
 473:  190:     return payload
 474:  191: 
 475:  192: 
 476:  193: #: Adapters safe to run inside verify's isolated sandbox (no live editor).
 477:  194: _SANDBOX_SAFE_ADAPTERS = frozenset({"shell", "godot-headless", "playwright", "unity-batchmode"})
 478:  195: 
 479:  196: 
 480:  197: def export_task(matrix_result: dict, entry_id: str, *, out_path: str | Path) -> dict:
 481:  198:     """Turn one FAIL/PASS entry into a ``bugfix-loop run`` task file."""
 482:  199:     matches = [row for row in matrix_result.get("results", []) if row["id"] == entry_id]
 483:  200:     if not matches:
 484:  201:         raise ValueError(f"entry {entry_id!r} not found in batch result")
 485:  202:     row = matches[0]
 486:  203:     if row["status"] == "SKIP":
 487:  204:         raise ValueError(f"entry {entry_id!r} was skipped, nothing to export")
 488:  205:     adapter = row.get("adapter") or "shell"
 489:  206:     bug = row.get("bug") or f"batch entry {entry_id} failed (status={row['status']})"
 490:  207:     if adapter not in _SANDBOX_SAFE_ADAPTERS:
 491:  208:         bug += (
 492:  209:             f"\n[batch] original adapter={adapter!r} requires a live editor "
 493:  210:             "and is not used inside verify's isolated sandbox; "
 494:  211:             f"original command: {row['cmd']}"
 495:  212:         )
 496:  213:     logs = row.get("logs") or str(row.get("output") or "")[-2000:]
 497:  214:     task = {
 498:  215:         "task_id": f"{matrix_result['batch_id']}-{entry_id}",
 499:  216:         "repo": matrix_result["repo"],
 500:  217:         "bug": bug,
 501:  218:         "logs": logs,
 502:  219:         "test_cmd": row["cmd"],
 503:  220:         "allow_write": False,
 504:  221:     }
 505:  222:     if adapter in _SANDBOX_SAFE_ADAPTERS and adapter != "shell":
 506:  223:         task["adapter"] = adapter
 507:  224:     path = Path(out_path)
 508:  225:     path.parent.mkdir(parents=True, exist_ok=True)
 509:  226:     path.write_text(json.dumps(task, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
 510:  227:     return task
 511: 
 512:  succeeded in 241ms:
 513:    1: """#32: read-only batch matrix and uloop-probe adapter."""
 514:    2: 
 515:    3: from __future__ import annotations
 516:    4: 
 517:    5: import json
 518:    6: import os
 519:    7: import sys
 520:    8: import tempfile
 521:    9: import unittest
 522:   10: from pathlib import Path
 523:   11: from unittest import mock
 524:   12: 
 525:   13: sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
 526:   14: 
 527:   15: from bugfix_loop import batch as batch_mod  # noqa: E402
 528:   16: from bugfix_loop import cli  # noqa: E402
 529:   17: from bugfix_loop import uloop_probe  # noqa: E402
 530:   18: from bugfix_loop.runner import load_task  # noqa: E402
 531:   19: 
 532:   20: 
 533:   21: class BatchMatrixTests(unittest.TestCase):
 534:   22:     def test_validates_entries(self):
 535:   23:         for bad in (
 536:   24:             {},
 537:   25:             {"batch_id": "b", "entries": []},
 538:   26:             {"batch_id": "b", "entries": [{"id": "../evil", "cmd": "x"}]},
 539:   27:             {"batch_id": "b", "entries": [{"id": "a", "cmd": "x"}, {"id": "a", "cmd": "y"}]},
 540:   28:             {"batch_id": "b", "entries": [{"id": "a", "cmd": ""}]},
 541:   29:             {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "timeout": 0}]},
 542:   30:             {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "skip_if": "yes"}]},
 543:   31:         ):
 544:   32:             with self.subTest(bad=bad):
 545:   33:                 with self.assertRaises(ValueError):
 546:   34:                     batch_mod.BatchMatrix.from_dict(bad)
 547:   35: 
 548:   36:     def test_run_batch_results_and_evidence(self):
 549:   37:         with tempfile.TemporaryDirectory() as tmp:
 550:   38:             out = Path(tmp) / "out"
 551:   39:             matrix = batch_mod.BatchMatrix.from_dict(
 552:   40:                 {
 553:   41:                     "batch_id": "demo",
 554:   42:                     "repo": tmp,
 555:   43:                     "entries": [
 556:   44:                         {"id": "ok", "cmd": "echo hi"},
 557:   45:                         {"id": "bad", "cmd": "exit 3"},
 558:   46:                         {"id": "skip", "cmd": "echo never", "skip_if": True},
 559:   47:                     ],
 560:   48:                 }
 561:   49:             )
 562:   50:             result = batch_mod.run_batch(matrix, out_dir=out)
 563:   51:             self.assertEqual(result["counts"], {"PASS": 1, "FAIL": 1, "SKIP": 1})
 564:   52:             self.assertEqual(result["exit_code"], 1)
 565:   53:             self.assertTrue((out / "matrix.json").is_file())
 566:   54:             self.assertTrue((out / "summary.md").is_file())
 567:   55:             by_id = {row["id"]: row for row in result["results"]}
 568:   56:             self.assertEqual(by_id["ok"]["status"], "PASS")
 569:   57:             self.assertEqual(by_id["bad"]["exit"], 3)
 570:   58:             self.assertEqual(by_id["skip"]["output"], "skipped by explicit skip_if")
 571:   59:             for row in result["results"]:
 572:   60:                 self.assertTrue(Path(row["artifact"]).is_file())
 573:   61: 
 574:   62:     def test_all_green_exit_code_is_zero(self):
 575:   63:         with tempfile.TemporaryDirectory() as tmp:
 576:   64:             matrix = batch_mod.BatchMatrix.from_dict(
 577:   65:                 {"batch_id": "green", "repo": tmp, "entries": [{"id": "ok", "cmd": "echo ok"}]}
 578:   66:             )
 579:   67:             result = batch_mod.run_batch(matrix, out_dir=Path(tmp) / "out")
 580:   68:             self.assertEqual(result["exit_code"], 0)
 581:   69: 
 582:   70:     def test_export_task_from_failed_entry(self):
 583:   71:         with tempfile.TemporaryDirectory() as tmp:
 584:   72:             out = Path(tmp) / "out"
 585:   73:             matrix = batch_mod.BatchMatrix.from_dict(
 586:   74:                 {
 587:   75:                     "batch_id": "b",
 588:   76:                     "repo": tmp,
 589:   77:                     "entries": [
 590:   78:                         {"id": "bad", "cmd": "exit 2", "bug": "custom bug", "logs": "custom log"},
 591:   79:                         {"id": "skip", "cmd": "echo no", "skip_if": True},
 592:   80:                     ],
 593:   81:                 }
 594:   82:             )
 595:   83:             result = batch_mod.run_batch(matrix, out_dir=out)
 596:   84:             task_path = Path(tmp) / "exported.json"
 597:   85:             task = batch_mod.export_task(result, "bad", out_path=task_path)
 598:   86:             self.assertEqual(task["test_cmd"], "exit 2")
 599:   87:             self.assertEqual(task["bug"], "custom bug")
 600:   88:             self.assertEqual(task["logs"], "custom log")
 601:   89:             loaded = load_task(task_path)
 602:   90:             self.assertEqual(loaded["test_cmd"], "exit 2")
 603:   91:             with self.assertRaises(ValueError):
 604:   92:                 batch_mod.export_task(result, "skip", out_path=task_path)
 605:   93: 
 606:   94:     def test_export_task_from_live_editor_adapter_is_safe(self):
 607:   95:         result = {
 608:   96:             "batch_id": "unity",
 609:   97:             "repo": "E:/proj",
 610:   98:             "results": [
 611:   99:                 {
 612:  100:                     "id": "p1",
 613:  101:                     "status": "FAIL",
 614:  102:                     "adapter": "uloop-probe",
 615:  103:                     "cmd": "FooProbe.Run()",
 616:  104:                     "output": "[FooProbe] FAIL",
 617:  105:                 }
 618:  106:             ],
 619:  107:         }
 620:  108:         with tempfile.TemporaryDirectory() as tmp:
 621:  109:             path = Path(tmp) / "task.json"
 622:  110:             task = batch_mod.export_task(result, "p1", out_path=path)
 623:  111:         self.assertNotIn("adapter", task)  # uloop-probe must not enter verify's sandbox
 624:  112:         self.assertIn("uloop-probe", task["bug"])
 625:  113: 
 626:  114: 
 627:  115: class FakeUloopClient:
 628:  116:     def __init__(self, *, project_path, timeout):
 629:  117:         self.project_path = project_path
 630:  118:         self.calls = []
 631:  119:         self.ready = True
 632:  120:         self.reports = []
 633:  121: 
 634:  122:     def status(self):
 635:  123:         self.calls.append("status")
 636:  124:         return {"Ready": self.ready}
 637:  125: 
 638:  126:     def run(self, *args):
 639:  127:         self.calls.append(" ".join(args))
 640:  128:         if "version" in args:
 641:  129:             return {"Version": "3.23.0"}
 642:  130:         if "focus-window" in args:
 643:  131:             return {"Success": True}
 644:  132:         if "compile" in args:
 645:  133:             return {"Success": True}
 646:  134:         if "control-play-mode" in args:
 647:  135:             return {"Success": True}
 648:  136:         if "execute-dynamic-code" in args:
 649:  137:             code = args[-1]
 650:  138:             if code == "ReadReport()" and self.reports:
 651:  139:                 return {"Result": self.reports.pop(0)}
 652:  140:             return {"Result": "[FooProbe] PASS"}
 653:  141:         raise AssertionError(f"unexpected uloop call: {args}")
 654:  142: 
 655:  143: 
 656:  144: class UloopProbeTests(unittest.TestCase):
 657:  145:     def test_parse_probe_result(self):
 658:  146:         text = "[A] PASS\n[B] FAIL\nFAIL: bad\nPASS\n"
 659:  147:         self.assertEqual(uloop_probe.parse_probe_result(text), (2, 2, 4))
 660:  148:         self.assertEqual(uloop_probe.parse_probe_result("no verdicts"), (0, 0, 0))
 661:  149: 
 662:  150:     def test_sync_probe_lifecycle(self):
 663:  151:         clients = []
 664:  152: 
 665:  153:         def factory(*, project_path, timeout):
 666:  154:             client = FakeUloopClient(project_path=project_path, timeout=timeout)
 667:  155:             clients.append(client)
 668:  156:             return client
 669:  157: 
 670:  158:         code, output = uloop_probe.uloop_probe_adapter(
 671:  159:             "FooProbe.Run()", cwd="E:/proj", client_factory=factory, max_output=None
 672:  160:         )
 673:  161:         self.assertEqual(code, 0)
 674:  162:         self.assertIn("[FooProbe] PASS", output)
 675:  163:         calls = clients[0].calls
 676:  164:         self.assertIn("compile --force-recompile", calls)
 677:  165:         self.assertIn("control-play-mode --action Play", calls)
 678:  166:         self.assertIn("execute-dynamic-code FooProbe.Run()", calls)
 679:  167:         self.assertIn("control-play-mode --action Stop", calls)
 680:  168: 
 681:  169:     def test_async_probe_reads_report_and_counts_failures(self):
 682:  170:         client = FakeUloopClient(project_path="E:/proj", timeout=10)
 683:  171:         client.reports = ["[FooProbe] FAIL", "[FooProbe] PASS"]
 684:  172:         code, output = uloop_probe.uloop_probe_adapter(
 685:  173:             "FooProbe.Start()",
 686:  174:             cwd="E:/proj",
 687:  175:             client_factory=lambda **kw: client,
 688:  176:             poll_interval=0,
 689:  177:             max_output=None,
 690:  178:         )
 691:  179:         self.assertEqual(code, 1)
 692:  180:         self.assertIn("FAIL", output)
 693:  181:         self.assertTrue(any("ReadReport()" in call for call in client.calls))
 694:  182: 
 695:  183:     def test_unready_editor_fails_loudly(self):
 696:  184:         client = FakeUloopClient(project_path=None, timeout=10)
 697:  185:         client.ready = False
 698:  186:         with self.assertRaises(Exception) as ctx:
 699:  187:             uloop_probe.uloop_probe_adapter(
 700:  188:                 "FooProbe.Run()", cwd="", client_factory=lambda **kw: client
 701:  189:             )
 702:  190:         self.assertIn("not ready", str(ctx.exception))
 703:  191: 
 704:  192:     def test_cli_batch_and_export(self):
 705:  193:         import contextlib
 706:  194:         import io
 707:  195: 
 708:  196:         with tempfile.TemporaryDirectory() as tmp:
 709:  197:             root = Path(tmp)
 710:  198:             matrix = root / "matrix.json"
 711:  199:             matrix.write_text(
 712:  200:                 json.dumps(
 713:  201:                     {
 714:  202:                         "batch_id": "cli-demo",
 715:  203:                         "repo": str(root),
 716:  204:                         "entries": [{"id": "bad", "cmd": "exit 1"}],
 717:  205:                     }
 718:  206:                 ),
 719:  207:                 encoding="utf-8",
 720:  208:             )
 721:  209:             out = root / "out"
 722:  210:             stdout = io.StringIO()
 723:  211:             with contextlib.redirect_stdout(stdout):
 724:  212:                 code = cli.main(["--home", str(root), "batch", "--matrix", str(matrix), "--out", str(out)])
 725:  213:             self.assertEqual(code, 1)
 726:  214:             payload = json.loads(stdout.getvalue())
 727:  215:             self.assertEqual(payload["counts"]["FAIL"], 1)
 728:  216:             task_path = root / "task.json"
 729:  217:             with contextlib.redirect_stdout(io.StringIO()):
 730:  218:                 code = cli.main(
 731:  219:                     ["batch-export", "--result", str(out / "matrix.json"), "--entry", "bad", "--out", str(task_path)]
 732:  220:                 )
 733:  221:             self.assertEqual(code, 0)
 734:  222:             self.assertEqual(load_task(task_path)["test_cmd"], "exit 1")
 735:  223: 
 736:  224: 
 737:  225: if __name__ == "__main__":
 738:  226:     unittest.main()
 739: 

 succeeded in 255ms:
   1: """Test adapter registry.
   2: 
   3: A *test adapter* is the execution strategy for ``test_cmd`` / ``build_cmd``:
   4: the built-in ``shell`` adapter keeps the historical behaviour
   5: (``subprocess`` with ``shell=True``), and engine/browser/device adapters
   6: (registered by later iterations) can add preparation, cleanup or device
   7: locking around the same interface.
   8: 
   9: Adapter signature::
  10: 
  11:     adapter(cmd: str, *, cwd: str, timeout: int,
  12:             max_output: int | None = 20_000) -> tuple[int, str]
  13: 
  14: returning ``(exit_code, combined_output)`` exactly like
  15: :func:`bugfix_loop.tools.run_cmd`.  ``max_output=None`` asks for the full
  16: output (the verify node archives it and keeps only the tail in state).
  17: """
  18: 
  19: from __future__ import annotations
  20: 
  21: import hashlib
  22: import os
  23: import re
  24: import shlex
  25: import shutil
  26: import tempfile
  27: import threading
  28: import time
  29: import uuid
  30: import xml.etree.ElementTree as ET
  31: from pathlib import Path
  32: from typing import Callable
  33: 
  34: from .tools import DEFAULT_TIMEOUT, run_cmd
  35: 
  36: TestAdapter = Callable[..., "tuple[int, str]"]
  37: 
  38: _ADAPTERS: dict[str, TestAdapter] = {}
  39: 
  40: #: Adapters whose module registers itself on import (keeps optional
  41: #: dependencies out of the core import path).
  42: _LAZY_TEST_ADAPTER_MODULES = {
  43:     "wechat-devtools": "bugfix_loop.wechat",
  44:     "uloop-probe": "bugfix_loop.uloop_probe",
  45: }
  46: 
  47: 
  48: def register_test_adapter(name: str, adapter: TestAdapter) -> None:
  49:     """Register (or replace) an adapter under ``name``."""
  50:     if not isinstance(name, str) or not name.strip():
  51:         raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
  52:     if not callable(adapter):
  53:         raise ValueError(f"adapter {name!r} is not callable")
  54:     _ADAPTERS[name.strip()] = adapter
  55: 
  56: 
  57: def get_test_adapter(name: str) -> TestAdapter:
  58:     """Look up an adapter by name; unknown names raise ``ValueError``."""
  59:     try:
  60:         return _ADAPTERS[name]
  61:     except KeyError:
  62:         module_name = _LAZY_TEST_ADAPTER_MODULES.get(name)
  63:         if module_name:
  64:             import importlib
  65: 
  66:             try:
  67:                 importlib.import_module(module_name)  # registers itself
  68:             except ImportError:
  69:                 pass
  70:             if name in _ADAPTERS:
  71:                 return _ADAPTERS[name]
  72:         known = ", ".join(sorted(_ADAPTERS)) or "<none>"
  73:         raise ValueError(
  74:             f"unknown test adapter: {name!r} (registered: {known})"
  75:         ) from None
  76: 
  77: 
  78: def adapter_names() -> list[str]:
  79:     return sorted(_ADAPTERS)
  80: 
  81: 
  82: def run_shell_adapter(
  83:     cmd: str,
  84:     *,
  85:     cwd: str,
  86:     timeout: int = DEFAULT_TIMEOUT,
  87:     max_output: int | None = 20_000,
  88: ):
  89:     """The built-in adapter: plain shell execution (historical behaviour)."""
  90:     return run_cmd(cmd, cwd=cwd, timeout=timeout, max_output=max_output)
  91: 
  92: 
  93: register_test_adapter("shell", run_shell_adapter)
  94: 
  95: 
  96: # --------------------------------------------------------------------------- #
  97: # engine adapters
  98: # --------------------------------------------------------------------------- #
  99: #
 100: # An engine adapter resolves the toolchain entry point, guarantees the flags a
 101: # headless/CI run needs, and parses the machine-readable report afterwards.
 102: # The task's ``test_cmd`` stays the source of truth for *what* to run; the
 103: # adapter only normalises *how*.
 104: #
 105: # Note on the verification sandbox: these commands run against a throw-away
 106: # copy of the repo.  Editors that hold the real project open (Unity Play Mode,
 107: # Cocos preview) cannot be driven from that copy: their in-editor paths belong
 108: # to the debug probe / manual verification, not to verify's red-green proof.
 109: 
 110: #: Environment variables overriding each toolchain entry point.
 111: UNITY_ENV = "UNITY_EXE"
 112: GODOT_ENV = "GODOT_EXE"
 113: PLAYWRIGHT_ENV = "PLAYWRIGHT_CMD"
 114: 
 115: #: Leading executable token of a generic engine command (rewritten in place).
 116: _UNITY_TOKEN = re.compile(r'^\s*(?:"[^"]*Unity(?:\.exe)?"|\S*Unity(?:\.exe)?)\b', re.I)
 117: _GODOT_TOKEN = re.compile(r"^\s*godot4?\b", re.I)
 118: _PLAYWRIGHT_TOKEN = re.compile(r"^\s*(?:npx\s+)?playwright\b", re.I)
 119: 
 120: 
 121: def _resolve_tool(env_name: str, *candidates: str, hint: str) -> str:
 122:     override = os.environ.get(env_name, "").strip()
 123:     if override:
 124:         return override
 125:     for candidate in candidates:
 126:         found = shutil.which(candidate)
 127:         if found:
 128:             return found
 129:     raise ValueError(f"{hint} (or set {env_name})")
 130: 
 131: 
 132: def find_unity() -> str:
 133:     override = os.environ.get(UNITY_ENV, "").strip()
 134:     if override:
 135:         return override
 136:     hub = Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Unity" / "Hub" / "Editor"
 137:     editors = sorted(hub.glob("*/Editor/Unity.exe"), reverse=True) if hub.is_dir() else []
 138:     if editors:
 139:         return str(editors[0])
 140:     raise ValueError(
 141:         f"Unity editor not found: install it via Unity Hub or set {UNITY_ENV}"
 142:     )
 143: 
 144: 
 145: def _quote_executable(executable: str) -> str:
 146:     """Quote a bare path; leave an already-quoted command string untouched."""
 147:     return executable if '"' in executable else f'"{executable}"'
 148: 
 149: 
 150: def _rewrite_leading(cmd: str, pattern: re.Pattern, executable: str) -> str:
 151:     """Replace the generic leading token with the resolved executable."""
 152:     if pattern.match(cmd):
 153:         # A lambda replacement: a path like ``E:\_Proj`` would be parsed as
 154:         # a regex template (``bad escape \_``) if passed as a string.
 155:         replacement = _quote_executable(executable)
 156:         return pattern.sub(lambda _match: replacement, cmd, count=1)
 157:     return cmd
 158: 
 159: 
 160: def _ensure_flag(cmd: str, flag: str, value: str | None = None) -> str:
 161:     # Both "-flag value" and "-flag=value" count as the flag being present.
 162:     if re.search(rf"(^|\s){re.escape(flag)}(=|\s|$)", cmd):
 163:         return cmd
 164:     return f"{cmd} {flag}" + (f" {value}" if value is not None else "")
 165: 
 166: 
 167: def _parse_unity_results(path: Path) -> dict | None:
 168:     """Parsed summary of a Unity Test Framework results XML (or None)."""
 169:     try:
 170:         root = ET.parse(path).getroot()
 171:     except (OSError, ET.ParseError):
 172:         return None
 173: 
 174:     def _int(name):
 175:         try:
 176:             return int(root.get(name) or 0)
 177:         except (TypeError, ValueError):
 178:             return 0
 179: 
 180:     total = root.get("total") or root.get("testcasecount")
 181:     return {"total": total, "passed": _int("passed"), "failed": _int("failed")}
 182: 
 183: 
 184: def unity_batchmode_adapter(
 185:     cmd: str,
 186:     *,
 187:     cwd: str,
 188:     timeout: int = DEFAULT_TIMEOUT,
 189:     max_output: int | None = 20_000,
 190: ):
 191:     """Run the Unity Test Framework in batchmode against the sandbox copy.
 192: 
 193:     ``cmd`` is the Unity invocation (e.g. ``Unity -runTests -testPlatform
 194:     EditMode``); missing batch flags, ``-projectPath`` and ``-testResults``
 195:     are added.  Requires ``Library/`` to be excluded via ``.bugfixignore`` or
 196:     a full reimport makes the run very slow.
 197:     """
 198:     executable = find_unity()
 199:     command = _rewrite_leading(cmd.strip() or "Unity", _UNITY_TOKEN, executable)
 200:     for flag in ("-batchmode", "-nographics"):
 201:         command = _ensure_flag(command, flag)
 202:     command = _ensure_flag(command, "-projectPath", ".")
 203:     command = _ensure_flag(command, "-logFile", "-")
 204:     results = Path(cwd) / "unity-test-results.xml"
 205:     command = _ensure_flag(command, "-testResults", f'"{results}"')
 206:     code, output = run_cmd(
 207:         command,
 208:         cwd=cwd,
 209:         timeout=int(timeout),
 210:         max_output=max_output,
 211:     )
 212:     report = _parse_unity_results(results) if results.is_file() else None
 213:     if report is None:
 214:         if code == 0:
 215:             # We asked for a report: a clean exit without one proves nothing.
 216:             code = 1
 217:             output += "\nunity adapter: no parseable test report; treating the run as failed"
 218:     else:
 219:         output += (
 220:             f"\nunity results: total={report['total']} "
 221:             f"passed={report['passed']} failed={report['failed']}"
 222:         )
 223:         if report["failed"] and code == 0:
 224:             # Unity's exit code is not trustworthy: the report is the truth.
 225:             code = 1
 226:             output += "\nunity adapter: report contains failures; forcing a non-zero exit"
 227:     return code, output
 228: 
 229: 
 230: def godot_headless_adapter(
 231:     cmd: str,
 232:     *,
 233:     cwd: str,
 234:     timeout: int = DEFAULT_TIMEOUT,
 235:     max_output: int | None = 20_000,
 236: ):
 237:     """Run a Godot test command headless (GUT / gdUnit4 style)."""
 238:     executable = _resolve_tool(GODOT_ENV, "godot", "godot4", hint="Godot executable not found")
 239:     command = _rewrite_leading(cmd.strip() or "godot", _GODOT_TOKEN, executable)
 240:     command = _ensure_flag(command, "--headless")
 241:     return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
 242: 
 243: 
 244: def playwright_adapter(
 245:     cmd: str,
 246:     *,
 247:     cwd: str,
 248:     timeout: int = DEFAULT_TIMEOUT,
 249:     max_output: int | None = 20_000,
 250: ):
 251:     """Run a Playwright test command and surface its report directories."""
 252:     local = Path(cwd) / "node_modules" / ".bin" / (
 253:         "playwright.cmd" if os.name == "nt" else "playwright"
 254:     )
 255:     executable = _resolve_tool(
 256:         PLAYWRIGHT_ENV,
 257:         str(local),
 258:         "playwright",
 259:         hint="Playwright not found: run npm install",
 260:     )
 261:     command = _rewrite_leading(cmd.strip() or "playwright test", _PLAYWRIGHT_TOKEN, executable)
 262:     started = time.time()
 263:     code, output = run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
 264:     extras = []
 265:     for candidate in ("playwright-report/index.html", "test-results"):
 266:         path = Path(cwd) / candidate
 267:         try:
 268:             # Only this run's reports count: a sandbox copy may carry old ones.
 269:             if path.exists() and path.stat().st_mtime >= started:
 270:                 extras.append(candidate)
 271:         except OSError:
 272:             continue
 273:     if extras:
 274:         output = f"{output}\n[artifacts] " + ", ".join(extras)
 275:     return code, output
 276: 
 277: 
 278: register_test_adapter("unity-batchmode", unity_batchmode_adapter)
 279: register_test_adapter("godot-headless", godot_headless_adapter)
 280: register_test_adapter("playwright", playwright_adapter)
 281: 
 282: 
 283: # --------------------------------------------------------------------------- #
 284: # device adapters (adb / hdc)
 285: # --------------------------------------------------------------------------- #
 286: #
 287: # Devices are machine-global external state: two threads fixing two bugs on the
 288: # same phone must never interleave.  The lock therefore lives outside any one
 289: # project's ``home`` (default: the system temp dir) and is keyed by serial.
 290: 
 291: HDC_ENV = "HDC_EXE"
 292: ADB_ENV = "ADB_EXE"
 293: DEVICE_LOCK_DIR_ENV = "BUGFIX_DEVICE_LOCK_DIR"
 294: 
 295: _HDC_TOKEN = re.compile(r"^\s*hdc\b", re.I)
 296: _ADB_TOKEN = re.compile(r"^\s*adb\b", re.I)
 297: 
 298: 
 299: #: Probed lock roots per PROGRAMDATA value. The probe writes a file, so it
 300: #: must run once per process: concurrent probes with one fixed name used to
 301: #: delete each other's file and split one device across two lock directories.
 302: #: Values are (root, expiry); expiry is None for a usable root and a short TTL
 303: #: after a failed probe, so a transient failure is retried, not frozen.
 304: _DEVICE_LOCK_ROOTS: dict[str, tuple[Path, float | None]] = {}
 305: _DEVICE_LOCK_ROOTS_GUARD = threading.Lock()
 306: _DEVICE_LOCK_FALLBACK_TTL_S = 60.0
 307: 
 308: 
 309: def _probe_device_lock_root(program_data: str) -> tuple[Path, float | None]:
 310:     """Probe writability once: (root, expiry)."""
 311:     fallback = Path(tempfile.gettempdir()) / "bugfix-device-locks"
 312:     if not program_data:
 313:         return fallback, None
 314:     candidate = Path(program_data) / "bugfix-loop" / "device-locks"
 315:     created_here = False
 316:     probe = candidate / f".probe-{os.getpid()}-{uuid.uuid4().hex}"
 317:     try:
 318:         try:
 319:             candidate.mkdir(parents=True)
 320:             created_here = True
 321:         except FileExistsError:
 322:             pass  # another process/thread created it: never ours to remove
 323:         probe.write_text("", encoding="utf-8")
 324:         return candidate, None  # writable: use it for the rest of the process
 325:     except OSError:
 326:         # Do not freeze a transient failure: retry after a short TTL.
 327:         return fallback, time.monotonic() + _DEVICE_LOCK_FALLBACK_TTL_S
 328:     finally:
 329:         # The probe may fail to delete once (antivirus, indexer): retry before
 330:         # giving up, so a failed probe leaves no file behind (rev28 M1).
 331:         for _ in range(2):
 332:             try:
 333:                 probe.unlink()
 334:                 break
 335:             except OSError:
 336:                 continue
 337:         if created_here:
 338:             try:
 339:                 candidate.rmdir()  # only succeeds when still empty
 340:             except OSError:
 341:                 pass
 342: 
 343: 
 344: def _device_lock_root() -> Path:
 345:     """Machine-global lock directory (probed at most once per TTL)."""
 346:     override = os.environ.get(DEVICE_LOCK_DIR_ENV, "").strip()
 347:     if override:
 348:         return Path(override)  # never cached: tests and users switch it freely
 349:     program_data = os.environ.get("PROGRAMDATA", "").strip()
 350:     now = time.monotonic()
 351:     with _DEVICE_LOCK_ROOTS_GUARD:
 352:         cached = _DEVICE_LOCK_ROOTS.get(program_data)
 353:         if cached is not None:
 354:             root, expiry = cached
 355:             if expiry is None or now < expiry:
 356:                 return root
 357:         root, expiry = _probe_device_lock_root(program_data)
 358:         _DEVICE_LOCK_ROOTS[program_data] = (root, expiry)
 359:         return root
 360: 
 361: 
 362: def device_lock_path(serial: str) -> Path:
 363:     """Machine-global lock file for one device serial."""
 364:     digest = hashlib.sha256(serial.encode("utf-8")).hexdigest()[:16]
 365:     return _device_lock_root() / f"device-{digest}.lock"
 366: 
 367: 
 368: def _device_lock(serial: str, timeout: float):
 369:     # Lazy import: runner imports the graph, which imports this module.
 370:     from .runner import file_lock
 371: 
 372:     return file_lock(device_lock_path(serial), timeout=timeout)
 373: 
 374: 
 375: def _device_serial(command: str) -> str | None:
 376:     """Serial from the *top-level* ``-s``/``-t`` selector.
 377: 
 378:     Only leading options are scanned: ``adb shell "echo -s ghost"`` must not
 379:     be read as selecting ``ghost``.
 380:     """
 381:     try:
 382:         tokens = shlex.split(command)
 383:     except ValueError:
 384:         tokens = command.split()
 385:     index = 1  # token 0 is the executable
 386:     while index < len(tokens):
 387:         token = tokens[index]
 388:         if not token.startswith("-"):
 389:             break  # subcommand reached: everything after it is payload
 390:         if token in ("-s", "-t"):
 391:             return tokens[index + 1] if index + 1 < len(tokens) else None
 392:         if token.startswith(("-s", "-t")) and len(token) > 2:
 393:             return token[2:]
 394:         # Other options may take a value (e.g. adb -H host -P port).
 395:         if index + 1 < len(tokens) and not tokens[index + 1].startswith("-"):
 396:             index += 2
 397:         else:
 398:             index += 1
 399:     return None
 400: 
 401: 
 402: def _online_devices(tool: str, output: str) -> set[str]:
 403:     """Serials that are actually usable (adb: state ``device`` only)."""
 404:     online: set[str] = set()
 405:     for line in output.splitlines():
 406:         line = line.strip()
 407:         if not line or line == "[Empty]" or line.lower().startswith("list of devices"):
 408:             continue
 409:         if tool == "adb":
 410:             parts = line.split("\t")
 411:             if len(parts) >= 2 and parts[1].strip() == "device":
 412:                 online.add(parts[0].strip())
 413:             continue
 414:         online.add(line.split()[0])
 415:     return online
 416: 
 417: 
 418: def _device_adapter(
 419:     cmd: str,
 420:     *,
 421:     cwd: str,
 422:     timeout: int,
 423:     max_output: int | None,
 424:     env_name: str,
 425:     tool: str,
 426:     token: re.Pattern,
 427:     list_args: str,
 428:     serial_flag: str,
 429: ):
 430:     executable = _resolve_tool(env_name, tool, hint=f"{tool} executable not found")
 431:     # Parse the selector from the *task's* command: after the rewrite the
 432:     # leading token may be a multi-token executable override.
 433:     serial = _device_serial(cmd)
 434:     command = _rewrite_leading(cmd.strip() or tool, token, executable)
 435:     list_cmd = f"{_quote_executable(executable)} {list_args}"
 436:     list_code, targets = run_cmd(list_cmd, cwd=cwd, timeout=min(timeout, 60))
 437:     if list_code != 0:
 438:         return list_code, f"{tool}: cannot list devices (exit {list_code}):\n{targets}"
 439:     online = _online_devices(tool, targets)
 440:     if serial is None:
 441:         if len(online) != 1:
 442:             return 1, (
 443:                 f"{tool}: cannot pick a device implicitly "
 444:                 f"({len(online)} online: {sorted(online)}); "
 445:                 f"pass {serial_flag} <serial> in the command"
 446:             )
 447:         serial = next(iter(online))
 448:     elif serial not in online:
 449:         return 1, (
 450:             f"{tool}: device {serial!r} is not online "
 451:             f"(offline/unauthorized devices are refused); "
 452:             f"online={sorted(online)}\n{targets}"
 453:         )
 454:     with _device_lock(serial, timeout):
 455:         return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
 456: 
 457: 
 458: def hdc_adapter(
 459:     cmd: str,
 460:     *,
 461:     cwd: str,
 462:     timeout: int = DEFAULT_TIMEOUT,
 463:     max_output: int | None = 20_000,
 464: ):
 465:     """Run a HarmonyOS command with a per-device lock (``hdc -t <serial>``)."""
 466:     return _device_adapter(
 467:         cmd,
 468:         cwd=cwd,
 469:         timeout=timeout,
 470:         max_output=max_output,
 471:         env_name=HDC_ENV,
 472:         tool="hdc",
 473:         token=_HDC_TOKEN,
 474:         list_args="list targets",
 475:         serial_flag="-t",
 476:     )
 477: 
 478: 
 479: def adb_adapter(
 480:     cmd: str,
 481:     *,
 482:     cwd: str,
 483:     timeout: int = DEFAULT_TIMEOUT,
 484:     max_output: int | None = 20_000,
 485: ):
 486:     """Run an Android command with a per-device lock (``adb -s <serial>``)."""
 487:     return _device_adapter(
 488:         cmd,
 489:         cwd=cwd,
 490:         timeout=timeout,
 491:         max_output=max_output,
 492:         env_name=ADB_ENV,
 493:         tool="adb",
 494:         token=_ADB_TOKEN,
 495:         list_args="devices",
 496:         serial_flag="-s",
 497:     )
 498: 
 499: 
 500: register_test_adapter("hdc", hdc_adapter)
 501: register_test_adapter("adb", adb_adapter)
 502: 
 503: __all__ = [
 504:     "TestAdapter",
 505:     "adb_adapter",
 506:     "adapter_names",
 507:     "device_lock_path",
 508:     "find_unity",
 509:     "get_test_adapter",
 510:     "godot_headless_adapter",
 511:     "hdc_adapter",
 512:     "playwright_adapter",
 513:     "register_test_adapter",
 514:     "run_shell_adapter",
 515:     "unity_batchmode_adapter",
 516: ]

 succeeded in 224ms:
   1: {
   2:   "batch_id": "offline-matrix",
   3:   "repo": ".",
   4:   "entries": [
   5:     {
   6:       "id": "shell-pass",
   7:       "cmd": "echo batch-ok",
   8:       "bug": "placeholder",
   9:       "logs": ""
  10:     },
  11:     {
  12:       "id": "shell-fail",
  13:       "cmd": "echo probe-fail && exit 3",
  14:       "bug": "offline failing probe",
  15:       "logs": "probe-fail"
  16:     },
  17:     {
  18:       "id": "explicit-skip",
  19:       "cmd": "echo never",
  20:       "skip_if": true
  21:     }
  22:   ]
  23: }

 succeeded in 223ms:
   1: """Command line interface for bugfix-loop.
   2: 
   3: Output contract for other agents (婵炴垶鎸搁ˇ鐢稿极?: JSON on stdout with ``indent=2``,
   4: errors on stderr with exit code 1, thread state under
   5: ``<home>/.bugfix-loop/threads/<thread_id>/state.json``.
   6: """
   7: 
   8: from __future__ import annotations
   9: 
  10: import argparse
  11: import json
  12: import sys
  13: from pathlib import Path
  14: 
  15: from . import __version__, runtime
  16: from .batch import BatchMatrix, export_task, run_batch
  17: from .runner import apply as apply_thread
  18: from .runner import inspect as inspect_thread
  19: from .runner import resume as resume_thread
  20: from .runner import run_task, validate_thread_id
  21: 
  22: 
  23: class Parser(argparse.ArgumentParser):
  24:     """ArgumentParser that exits 1 (not argparse's 2) on usage errors."""
  25: 
  26:     def error(self, message):
  27:         self.print_usage(sys.stderr)
  28:         print(f"{self.prog}: error: {message}", file=sys.stderr)
  29:         raise SystemExit(1)
  30: 
  31: 
  32: def _thread_id(value: str) -> str:
  33:     try:
  34:         return validate_thread_id(value)
  35:     except ValueError as exc:
  36:         raise argparse.ArgumentTypeError(str(exc)) from exc
  37: 
  38: 
  39: def _emit(payload: dict, out: str | None = None) -> None:
  40:     text = json.dumps(payload, ensure_ascii=False, indent=2)
  41:     if out:  # write first: a failing --out must not print a success-looking JSON
  42:         Path(out).write_text(text + "\n", encoding="utf-8")
  43:     print(text)
  44: 
  45: 
  46: def build_parser() -> argparse.ArgumentParser:
  47:     parser = Parser(
  48:         prog="bugfix-loop",
  49:         description="LangGraph bug-fix loop with a zero-dependency fallback engine.",
  50:     )
  51:     parser.add_argument(
  52:         "--home",
  53:         default=".",
  54:         help="directory holding .bugfix-loop/threads (default: current directory)",
  55:     )
  56:     parser.add_argument("--version", action="version", version=f"bugfix-loop {__version__}")
  57: 
  58:     sub = parser.add_subparsers(dest="command", required=True)
  59: 
  60:     run = sub.add_parser("run", help="run a task file")
  61:     run.add_argument("--task", required=True, metavar="PATH", help="task JSON file")
  62:     run.add_argument("--thread-id", type=_thread_id, help="explicit thread id (default: generated)")
  63:     run.add_argument("--auto-approve", action="store_true", help="skip the human gate")
  64:     run.add_argument("--max-attempts", type=int, help="override task max_attempts")
  65:     run.add_argument("--out", metavar="FILE", help="also write the result JSON here")
  66: 
  67:     resume = sub.add_parser("resume", help="approve or reject a gated thread")
  68:     resume.add_argument("thread_id", type=_thread_id)
  69:     decision = resume.add_mutually_exclusive_group(required=True)
  70:     decision.add_argument("--approve", action="store_true", help="accept the patch")
  71:     decision.add_argument("--reject", metavar="REASON", help="send the loop back for rework")
  72: 
  73:     inspect = sub.add_parser("inspect", help="show a thread summary")
  74:     inspect.add_argument("thread_id", type=_thread_id)
  75: 
  76:     apply_cmd = sub.add_parser(
  77:         "apply", help="preview / write / revert an approved thread's patch"
  78:     )
  79:     apply_cmd.add_argument("thread_id", type=_thread_id)
  80:     apply_mode = apply_cmd.add_mutually_exclusive_group()
  81:     apply_mode.add_argument(
  82:         "--write", action="store_true", help="write the patch into the repo (needs allow_write)"
  83:     )
  84:     apply_mode.add_argument(
  85:         "--revert", action="store_true", help="restore the repo from the backup manifest"
  86:     )
  87: 
  88:     batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
  89:     batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
  90:     batch.add_argument("--out", metavar="DIR", help="output directory (default: <home>/.bugfix-loop/batches/<batch_id>)")
  91: 
  92:     batch_export = sub.add_parser(
  93:         "batch-export", help="export one batch entry as a bugfix-loop run task.json"
  94:     )
  95:     batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
  96:     batch_export.add_argument("--entry", required=True, help="entry id")
  97:     batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
  98: 
  99:     sub.add_parser("engine", help="print the active graph engine")
 100: 
 101:     return parser
 102: 
 103: 
 104: def main(argv=None) -> int:
 105:     parser = build_parser()
 106:     args = parser.parse_args(argv)
 107:     exit_code = 0
 108:     try:
 109:         if args.command == "run":
 110:             if args.max_attempts is not None and args.max_attempts < 1:
 111:                 raise ValueError("--max-attempts must be >= 1")
 112:             result = run_task(
 113:                 args.task,
 114:                 home=args.home,
 115:                 thread_id=args.thread_id,
 116:                 auto_approve=args.auto_approve,
 117:                 max_attempts=args.max_attempts,
 118:             )
 119:             _emit(result, args.out)
 120:         elif args.command == "resume":
 121:             result = resume_thread(
 122:                 args.thread_id,
 123:                 approved=bool(args.approve),
 124:                 reason=args.reject or "",
 125:                 home=args.home,
 126:             )
 127:             _emit(result)
 128:         elif args.command == "inspect":
 129:             _emit(inspect_thread(args.thread_id, home=args.home))
 130:         elif args.command == "apply":
 131:             result = apply_thread(
 132:                 args.thread_id,
 133:                 home=args.home,
 134:                 dry_run=not (args.write or args.revert),
 135:                 revert=args.revert,
 136:             )
 137:             _emit(result)
 138:         elif args.command == "batch":
 139:             matrix = BatchMatrix.from_file(args.matrix)
 140:             out = Path(args.out) if args.out else Path(args.home) / ".bugfix-loop" / "batches" / matrix.batch_id
 141:             result = run_batch(matrix, out_dir=out)
 142:             _emit(result)
 143:             exit_code = result["exit_code"]
 144:         elif args.command == "batch-export":
 145:             data = json.loads(Path(args.result).read_text(encoding="utf-8"))
 146:             task = export_task(data, args.entry, out_path=args.out)
 147:             _emit({"task": str(Path(args.out)), "task_id": task["task_id"]})
 148:         elif args.command == "engine":
 149:             _emit({"engine": runtime.resolve_engine()})
 150:     except (OSError, ValueError, RuntimeError, KeyError) as exc:
 151:         print(f"bugfix-loop: error: {exc}", file=sys.stderr)
 152:         return 1
 153:     except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
 154:         print(f"bugfix-loop: error: {exc}", file=sys.stderr)
 155:         return 1
 156:     return exit_code

 succeeded in 221ms:
   1: # 24-batch闂?32 闂佸憡鐟禍锝夘敋娴兼潙绠ョ憸鐗堝笒濞呫倝鏌涢妷褍浠滅紓宥咃功閹瑰嫰骞嬮悙宸婵°倗濮撮張顒勫极瑜版帗鏅?
   2: 
   3: 闂佸憡鐟禍锝囩玻閸ヮ剙宸濋柟瀛樺笚婵垽鏌ｉ娑欐珚婵☆垪鍋撻梺闈涙濡炴帞绮径鎰仺闁绘梻顭堥悘鍥偠濞戞牕鍔欑紒鏃傛暬婵″瓨鎷呮搴ｆ喒闂佽　鍋撻柛锔诲幗缁愭鏌″鍛煑缂侇喓鍔嶉幆鏃堝箼閸曨厾顦柡澶婄墛閹告悂宕甸銏＄劵闁规媽鍩囬埀?PASS/FAIL/SKIP JSON + Markdown 闂佺濮ら…鍫ャ€呴敃鍌涙櫖?
   4: FAIL 闂佸搫顧€缁辨洖煤娴兼潙鐭楁い鏍ㄧ懅椤忛亶姊哄▎鎯ф灈妞ゆ洟浜跺畷娆愭姜閹峰瞼顦?`bugfix-loop run` 闂?task.json闂?
   5: 
   6: ## 缂備礁鍊藉畷鐢稿吹鎼达絾宕夐柟瀵稿仧閵?
   7: 
   8: ```powershell
   9: cd E:\_Proj\LangGraphProj\bugfix-loop
  10: .venv\Scripts\bugfix-loop.exe --home $env:TEMP\batch-home batch --matrix acceptance\24-batch\matrix.json
  11: # 闂佸搫鐗忛崰鎰耿濠婂牊鐒婚柍褜鍓熷畷娆撴惞閸︻厼鐏?1闂佹寧绋戦悧鍡涘箚閸喓鈻旈柍褜鍓氶妵?FAIL闂?
  12: .venv\Scripts\bugfix-loop.exe batch-export --result "$env:TEMP\batch-home\.bugfix-loop\batches\offline-matrix\matrix.json" --entry shell-fail --out "$env:TEMP\batch-home\exported.json"
  13: ```
  14: 
  15: ## 婵°倗濮撮張顒勫极瑜版帒绀嗛柕鍫濇缁?
  16: 
  17: - [x] 缂備礁鍊藉畷鐢稿吹鎼淬劌宸濋柟瀛樺笚婵垽鏌ｉ娑欐珚婵☆垪鍋撻柡澶婄墛閹告悂宕?PASS/FAIL/SKIP JSON + Markdown闂佹寧绋掔粙鎴﹀矗韫囨洜纾?0 / 婵炲濮鹃濠勭博?FAIL 闂?0
  18: - [x] 濠殿噯绲界换姗€濡?stdout 閻熸粎澧楃敮妤呭Υ閸岀偛绀?`artifacts/<id>.log`
  19: - [x] `batch` 婵炴垶鎸哥粔铏殽閸ヮ剚鍋ㄩ柣鏂垮殺婢跺鈻斿ù锝囶暯閸嬫挻鎷呮搴ｆ喒婵烇絽娴傞崰妤呭极婵傚憡鍎庢い鏃傛櫕閸ㄧ厧霉閻樿櫕灏紒銊╀憾瀵剟宕堕敂绛嬪仺
  20: - [x] FAIL 闂佸搫顧€缁辨洖煤閹殿喒鍋撻悽闈涘付闁搞値鍙冮幆?task.json 闂佸憡鐟崹鐢革綖?`bugfix-loop run` intake
  21: - [x] `uloop-probe` adapter闂佹寧绋掗懝楣冨箖閹炬剚娼?`Run()`/閻庢鍠栭崐褰掝敆?`Start()`+`ReadReport()`闂?`[Tag] FAIL` 闂佸憡甯囬崐妤冣偓娑掓櫊婵″瓨鎷呴搹瑙勩仢闁哄鐗婇崹闈涒枍閹烘瀚夋い蹇撳绾惧鏌￠崟顐ｆ崳闁炽儲锕㈤獮搴ㄥΨ閳哄倹娅撻梺鎸庣☉閻楀繘鈥栭崶鈺冩／?fake client 婵°倗濮撮惌渚€鎯佹径鎰櫖?
  22: 
  23: ## 闁荤姴娲ら悺銊ノ?
  24: 
  25: - `uloop-probe` 婵炲濮撮幊鎰板极閵堝棛顩查幖娣€楅悰鎾绘煙?闁荤姴娲ら敃銉╁蓟閸ヮ剚鏅悘鐐跺亹閻熸繈寮堕埡鍌溾槈闁?`verify` 闂佹眹鍔岀€氭澘鈻撹缁鎷犻幓鎺濇闂佸搫鐗滈崜娑氣偓娑掓櫇缁辨帡鎳楅婊勵潔闂佸搫瀚崙鐣屾鏉堚斁鍋撻悽闈涘付闁?task.json 闂佸搫鍟﹢鍦娴煎瓨鍤婃い蹇撳琚熼梺鍛婎焽缁垳鏁埀顒勬偣?adapter 濡ょ姷鍋涢悥鐓庮瀶椤旂偓鏆滈柨鏇楀亾閻㈩垼鍋婂畷銊╁箣閹烘挸袘闁荤姴娲ら悺銊ノｉ幋锕€违?

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/runner.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'acceptance/24-batch/matrix.json' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/uloop.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/tools.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'acceptance/24-batch/README.md' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content -LiteralPath '"'src/bugfix_loop/adapters.py' | ForEach-Object { "'$n++; '"'{0,4}: {1}' -f "'$n, $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 220ms:
   1: {
   2:   "batch_id": "offline-matrix",
   3:   "repo": ".",
   4:   "entries": [
   5:     {
   6:       "id": "shell-pass",
   7:       "cmd": "echo batch-ok",
   8:       "bug": "placeholder",
   9:       "logs": ""
  10:     },
  11:     {
  12:       "id": "shell-fail",
  13:       "cmd": "echo probe-fail && exit 3",
  14:       "bug": "offline failing probe",
  15:       "logs": "probe-fail"
  16:     },
  17:     {
  18:       "id": "explicit-skip",
  19:       "cmd": "echo never",
  20:       "skip_if": true
  21:     }
  22:   ]
  23: }

 succeeded in 236ms:
   1: """Unity Editor automation through the third-party uloop CLI.
   2: 
   3: uloop (Unity package ``io.github.hatayama.uloopmcp`` plus a CLI) talks to the
   4: editor's CLI Loop Server.  This module wraps it for the debug probe:
   5: 
   6: - :class:`UloopClient` - a thin, injectable subprocess wrapper that parses
   7:   uloop's JSON replies and fails loudly on ``Success != true``;
   8: - :class:`UloopDebugAdapter` - maps pause points, stepping and watch values
   9:   onto the :class:`~bugfix_loop.probe.DebugAdapter` interface.
  10: 
  11: The Unity editor must already be open with the target project loaded;
  12: ``project_path`` points at that project (not at a verification sandbox).
  13: """
  14: 
  15: from __future__ import annotations
  16: 
  17: import json
  18: import os
  19: import re
  20: import subprocess
  21: 
  22: from .probe import DebugAdapter, DebugAdapterError, register_debug_adapter
  23: from .tools import archive_artifact
  24: 
  25: #: Environment variable overriding the uloop executable (or command prefix).
  26: ULOOP_ENV = "ULOOP_EXECUTABLE"
  27: 
  28: _ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")
  29: 
  30: 
  31: class UloopError(DebugAdapterError):
  32:     """uloop is missing, failed, timed out or returned malformed output."""
  33: 
  34: 
  35: def _parse_json(text: str) -> dict:
  36:     """Extract the first JSON object from possibly noisy uloop output."""
  37:     text = _ANSI_RE.sub("", text)
  38:     start, end = text.find("{"), text.rfind("}")
  39:     if start < 0 or end <= start:
  40:         raise UloopError(f"uloop returned no JSON: {text[-2000:]}")
  41:     try:
  42:         data = json.loads(text[start : end + 1])
  43:     except json.JSONDecodeError as exc:
  44:         raise UloopError(f"uloop returned invalid JSON: {exc}: {text[-2000:]}") from exc
  45:     if not isinstance(data, dict):
  46:         raise UloopError(f"uloop returned a non-object JSON payload: {data!r}")
  47:     return data
  48: 
  49: 
  50: class UloopClient:
  51:     """Run uloop commands and parse their JSON replies.
  52: 
  53:     ``executable`` is a command prefix: a string (``"uloop"``) or a list
  54:     (tests use ``[python, fake_uloop.py]``).  Defaults to ``$ULOOP_EXECUTABLE``
  55:     then ``uloop`` on PATH.
  56:     """
  57: 
  58:     def __init__(self, executable=None, *, project_path=None, timeout: float = 120):
  59:         if executable is None:
  60:             executable = os.environ.get(ULOOP_ENV) or "uloop"
  61:         self.command = [executable] if isinstance(executable, str) else list(executable)
  62:         self.project_path = project_path
  63:         self.timeout = timeout
  64: 
  65:     def run(self, *args, timeout: float | None = None) -> dict:
  66:         command = [*self.command, *[str(arg) for arg in args]]
  67:         if self.project_path:
  68:             command += ["--project-path", str(self.project_path)]
  69:         try:
  70:             proc = subprocess.run(
  71:                 command,
  72:                 capture_output=True,
  73:                 text=True,
  74:                 timeout=timeout or self.timeout,
  75:                 encoding="utf-8",
  76:                 errors="replace",
  77:             )
  78:         except (OSError, subprocess.TimeoutExpired) as exc:
  79:             raise UloopError(f"cannot run uloop {args}: {exc}") from exc
  80:         output = (proc.stdout or "") + (proc.stderr or "")
  81:         if proc.returncode != 0:
  82:             raise UloopError(
  83:                 f"uloop {' '.join(str(arg) for arg in args)} failed "
  84:                 f"(exit {proc.returncode}): {output[-2000:]}"
  85:             )
  86:         data = _parse_json(output)
  87:         if "Success" in data and data["Success"] is not True:
  88:             raise UloopError(
  89:                 f"uloop {' '.join(str(arg) for arg in args)} reported failure: "
  90:                 f"{data.get('Error') or data.get('ErrorMessage') or data}"
  91:             )
  92:         return data
  93: 
  94:     def status(self) -> dict:
  95:         return self.run("status")
  96: 
  97: 
  98: class UloopDebugAdapter(DebugAdapter):
  99:     """Probe adapter backed by uloop pause points and watch expressions.
 100: 
 101:     Not DAP: there is no full locals protocol.  Variables come from the watch
 102:     expressions registered in ``start`` (the ``watch`` scope), and the call
 103:     stack from ``execute-dynamic-code``.
 104:     """
 105: 
 106:     name = "uloop-unity"
 107: 
 108:     #: Cap on dynamic-code output kept in the dump (the probe caps again).
 109:     MAX_STACK_CHARS = 20_000
 110: 
 111:     def __init__(
 112:         self,
 113:         client: UloopClient | None = None,
 114:         *,
 115:         watch_expressions=None,
 116:         artifacts_dir: str | None = None,
 117:     ):
 118:         self.client = client or UloopClient()
 119:         self.watch_expressions = list(watch_expressions or [])
 120:         self.artifacts_dir = artifacts_dir
 121:         self._armed = False
 122:         self._paused = False
 123:         self._watch_ids: list[str] = []
 124: 
 125:     def start(self, *, target: str) -> None:
 126:         status = self.client.status()
 127:         if status.get("Ready") is not True:
 128:             raise DebugAdapterError(
 129:                 f"Unity editor is not ready for uloop (status={status}); "
 130:                 "open the project in Unity first"
 131:             )
 132:         for index, expression in enumerate(self.watch_expressions):
 133:             watch_id = f"bugfix-watch-{index}"
 134:             self.client.run("enable-watch", "--expression", expression, "--id", watch_id)
 135:             self._watch_ids.append(watch_id)
 136:         self._armed = False
 137:         self._paused = False
 138: 
 139:     def set_breakpoint(
 140:         self,
 141:         *,
 142:         file: str | None = None,
 143:         line: int | None = None,
 144:         exception: str | None = None,
 145:         condition: str | None = None,
 146:     ) -> None:
 147:         if exception:
 148:             raise DebugAdapterError(
 149:                 "the uloop adapter does not support exception breakpoints"
 150:             )
 151:         if not file or line is None:
 152:             raise DebugAdapterError("a uloop pause point needs both file and line")
 153:         args = ["enable-pause-point", "--file", file, "--line", str(line)]
 154:         if condition:
 155:             args += ["--hit-when", condition]
 156:         self.client.run(*args)
 157:         self._armed = True
 158:         self._paused = False
 159: 
 160:     def continue_(self) -> dict:
 161:         if not self._armed:
 162:             raise DebugAdapterError("no pause point armed; call set_breakpoint first")
 163:         self.client.run("await-pause-point")
 164:         self._paused = True
 165:         self._archive_logs()
 166:         return {"reason": "pause-point", "threadId": 1}
 167: 
 168:     def _archive_logs(self) -> None:
 169:         """Persist the editor log tail next to the dump (best effort)."""
 170:         if not self.artifacts_dir:
 171:             return
 172:         try:
 173:             logs = self.client.run("get-logs")
 174:         except UloopError:
 175:             return
 176:         try:
 177:             archive_artifact(
 178:                 self.artifacts_dir,
 179:                 "unity-editor-logs.json",
 180:                 json.dumps(logs, ensure_ascii=False, indent=2),
 181:                 kind="log",
 182:                 source="uloop get-logs",
 183:             )
 184:         except OSError:
 185:             # Archiving is best effort: it must never break the debug session.
 186:             return
 187: 
 188:     def step(self, kind: str = "next") -> dict:
 189:         if not self._paused:
 190:             raise DebugAdapterError("not paused; cannot step")
 191:         if kind not in ("next", "in", "out"):
 192:             raise ValueError(f"unknown step kind: {kind!r} (expected next/in/out)")
 193:         # Unity's Play Mode offers a single frame step; all kinds map to it.
 194:         self.client.run("control-play-mode", "--action", "Step")
 195:         return {"reason": "step", "threadId": 1}
 196: 
 197:     def get_stack(self) -> list[dict]:
 198:         data = self.client.run(
 199:             "execute-dynamic-code", "--code", "return System.Environment.StackTrace;"
 200:         )
 201:         text = str(data.get("Result") or "")[: self.MAX_STACK_CHARS]
 202:         frames: list[dict] = []
 203:         for raw in text.splitlines():
 204:             line = raw.strip()
 205:             if not line.startswith("at "):
 206:                 continue
 207:             location = line[3:]
 208:             file_name, number = None, None
 209:             match = re.search(r"\bin ([^()]+?):(\d+)$", location) or re.search(
 210:                 r"\(([^()]+?):(\d+)\)$", location
 211:             )
 212:             if match:
 213:                 file_name, number = match.group(1), int(match.group(2))
 214:             frames.append(
 215:                 {
 216:                     "frame_id": len(frames) + 1,
 217:                     "name": location,
 218:                     "file": file_name,
 219:                     "line": number,
 220:                 }
 221:             )
 222:         return frames
 223: 
 224:     def get_scopes(self, frame_id: int) -> list[dict]:
 225:         if not self._watch_ids:
 226:             return []
 227:         return [{"name": "watch", "variables_reference": 1}]
 228: 
 229:     def get_variables(self, variables_reference: int) -> list[dict]:
 230:         if variables_reference != 1 or not self._watch_ids:
 231:             return []
 232:         data = self.client.run("get-watch-values")
 233:         variables = []
 234:         for item in data.get("Values") or data.get("Watches") or []:
 235:             if not isinstance(item, dict):
 236:                 continue
 237:             variables.append(
 238:                 {
 239:                     "name": str(item.get("Id") or item.get("Expression") or "watch"),
 240:                     "type": str(item.get("Type") or ""),
 241:                     "value": str(item.get("Value")),
 242:                 }
 243:             )
 244:         return variables
 245: 
 246: 
 247: register_debug_adapter("uloop-unity", UloopDebugAdapter)
 248: 
 249: __all__ = ["ULOOP_ENV", "UloopClient", "UloopDebugAdapter", "UloopError"]

 succeeded in 224ms:
   1: """Small deterministic helpers used by graph nodes.
   2: 
   3: The general-purpose pieces live in ``loop_graph_core.toolkit`` and are
   4: re-exported here under their historical names (``process`` / ``repo`` /
   5: ``patch``).  Only the bugfix-loop specific extensions stay local:
   6: 
   7: - ``run_cmd`` adds the ``max_output`` knob: ``None`` asks for the full text,
   8:   which the upstream command cannot return (it always caps at ``MAX_OUTPUT``);
   9: - ``repo_sandbox`` / ``grep_repo`` honour the project's ``.bugfixignore``
  10:   (repo-relative globs -- the upstream ``ignore=`` matches bare names only and
  11:   its grep only takes directory names), and the sandbox keeps the
  12:   ``bugfix-sandbox-`` temp prefix that verify output is normalised against;
  13: - ``archive_artifact`` is this project's artifact archiver.
  14: """
  15: 
  16: from __future__ import annotations
  17: 
  18: import fnmatch
  19: import os
  20: import re
  21: import shutil
  22: import subprocess
  23: import tempfile
  24: from contextlib import contextmanager
  25: from pathlib import Path
  26: 
  27: from loop_graph_core.toolkit import process as _process
  28: from loop_graph_core.toolkit import repo as _repo
  29: from loop_graph_core.toolkit.patch import (
  30:     PatchEntry,
  31:     check_rel_path,
  32:     find_patch,
  33:     parse_patch,
  34:     patch_real_path,
  35:     patch_target_paths,
  36:     patch_unavailable_reason,
  37: )
  38: 
  39: DEFAULT_TIMEOUT = _process.DEFAULT_TIMEOUT
  40: MAX_READ_BYTES = _repo.MAX_READ_BYTES
  41: MAX_GREP_BYTES = _repo.MAX_GREP_BYTES
  42: SKIP_DIRS = _repo.SKIP_DIRS
  43: 
  44: #: Directories grep_repo never descends into: VCS/deps (SKIP_DIRS) plus this
  45: #: project's own state, virtualenv and build output. Thread artifacts contain
  46: #: old patches; searching them feeds hallucinations into the next round.
  47: _GREP_SKIP_DIRS = frozenset(
  48:     os.path.normcase(name)
  49:     for name in {
  50:         *SKIP_DIRS,
  51:         ".git",
  52:         ".bugfix-loop",
  53:         ".venv",
  54:         "venv",
  55:         "node_modules",
  56:         "__pycache__",
  57:         "dist",
  58:         "build",
  59:         ".cache",
  60:     }
  61: )
  62: 
  63: #: Upstream helpers re-exported under the names this project has always used.
  64: read_text = _repo.read_text
  65: safe_repo_path = _repo.safe_repo_path
  66: extract_keywords = _repo.extract_keywords
  67: 
  68: #: Project-level ignore file (one glob per line, ``#`` comments, ``dir/`` ok).
  69: BUGFIXIGNORE_FILENAME = ".bugfixignore"
  70: 
  71: #: Always excluded from the verification sandbox, regardless of the project.
  72: _DEFAULT_SANDBOX_IGNORES = (".git", ".bugfix-loop", "__pycache__", "*.pyc")
  73: 
  74: #: Binary suffixes the grepper skips.
  75: _BINARY_SUFFIXES = frozenset(
  76:     {".png", ".jpg", ".jpeg", ".gif", ".webp", ".fbx", ".wav", ".mp3", ".zip"}
  77: )
  78: 
  79: 
  80: def run_cmd(
  81:     cmd: str,
  82:     cwd: str | None = None,
  83:     timeout: int = DEFAULT_TIMEOUT,
  84:     input_text: str | None = None,
  85:     max_output: int | None = 20_000,
  86: ) -> tuple[int, str]:
  87:     """Run a shell command, returning (exit_code, combined_output).
  88: 
  89:     Thin wrapper over ``loop_graph_core.toolkit.process.run_cmd``;
  90:     ``input_text`` is fed to the command on stdin (used to pipe a patch into
  91:     ``patch`` / ``git apply``).  ``max_output`` is the local extension: it
  92:     keeps the tail of the output, and ``None`` (or a cap above the upstream
  93:     ``MAX_OUTPUT``) needs the uncapped local call below.
  94:     """
  95:     if max_output is not None and 0 < max_output <= _process.MAX_OUTPUT:
  96:         code, output = _process.run_cmd(
  97:             cmd, cwd=cwd, timeout=timeout, input_text=input_text
  98:         )
  99:         return code, output[-max_output:]
 100:     code, output = _run_cmd_full(cmd, cwd=cwd, timeout=timeout, input_text=input_text)
 101:     if max_output is not None:
 102:         output = output[-max_output:] if max_output else output
 103:     return code, output
 104: 
 105: 
 106: def _run_cmd_full(
 107:     cmd: str,
 108:     cwd: str | None = None,
 109:     timeout: int = DEFAULT_TIMEOUT,
 110:     input_text: str | None = None,
 111: ) -> tuple[int, str]:
 112:     """Uncapped ``run_cmd`` (the upstream helper always truncates at 20k)."""
 113:     try:
 114:         proc = subprocess.run(
 115:             cmd,
 116:             shell=True,
 117:             cwd=cwd,
 118:             capture_output=True,
 119:             input=input_text,
 120:             text=True,
 121:             timeout=timeout,
 122:             encoding="utf-8",
 123:             errors="replace",
 124:         )
 125:         return proc.returncode, (proc.stdout or "") + (proc.stderr or "")
 126:     except subprocess.TimeoutExpired:
 127:         return 124, f"timeout after {timeout}s: {cmd}"
 128:     except OSError as exc:
 129:         return 127, f"failed to run {cmd!r}: {exc}"
 130: 
 131: 
 132: @contextmanager
 133: def repo_sandbox(repo: str | Path, extra_ignores=()):
 134:     """Yield a throw-away copy of ``repo`` and always clean it up.
 135: 
 136:     ``.git`` is not copied (the copy is not a git worktree: verification uses
 137:     ``patch``), nor is the bugfix-loop state or byte-code caches.  Names are
 138:     excluded when they match the project's ``.bugfixignore`` (globs, one per
 139:     line) or ``extra_ignores`` (task/config level).  Symlinks are preserved as
 140:     links; callers must reject links that point outside the copy.
 141:     """
 142:     source = Path(repo).expanduser().resolve()
 143:     if not source.is_dir():
 144:         raise ValueError(f"repository is not a directory: {source}")
 145:     patterns = [*_DEFAULT_SANDBOX_IGNORES, *load_bugfixignore(source), *extra_ignores]
 146:     ignore = _ignore_matcher(patterns, source)
 147:     sandbox = Path(tempfile.mkdtemp(prefix="bugfix-sandbox-"))
 148:     try:
 149:         shutil.copytree(
 150:             source,
 151:             sandbox,
 152:             symlinks=True,
 153:             dirs_exist_ok=True,
 154:             ignore=ignore,
 155:         )
 156:         yield sandbox
 157:     finally:
 158:         shutil.rmtree(sandbox, ignore_errors=True)
 159: 
 160: 
 161: def load_bugfixignore(root: str | Path) -> list[str]:
 162:     """Patterns from ``<root>/.bugfixignore`` (blank lines and ``#`` skipped)."""
 163:     path = Path(root) / BUGFIXIGNORE_FILENAME
 164:     if not path.is_file():
 165:         return []
 166:     patterns: list[str] = []
 167:     for line in path.read_text(encoding="utf-8").splitlines():
 168:         line = line.strip()
 169:         if line and not line.startswith("#"):
 170:             patterns.append(line)
 171:     return patterns
 172: 
 173: 
 174: def _matches_ignore(name: str, patterns) -> bool:
 175:     """Glob match for one repo-relative path (or a bare file name).
 176: 
 177:     A pattern containing ``/`` is matched against the whole relative path
 178:     (``logs/*.log``); any other pattern is matched against every path
 179:     component (``build``, ``*.log``).  ``dir/`` is treated as ``dir``.
 180:     """
 181:     path = str(name).replace("\\", "/").strip("/")
 182:     parts = [part for part in path.split("/") if part]
 183:     for pattern in patterns:
 184:         pattern = pattern.rstrip("/")
 185:         if not pattern:
 186:             continue
 187:         if "/" in pattern:
 188:             if fnmatch.fnmatch(path, pattern):
 189:                 return True
 190:         elif any(fnmatch.fnmatch(part, pattern) for part in parts):
 191:             return True
 192:     return False
 193: 
 194: 
 195: def _ignore_matcher(patterns, root):
 196:     """``shutil.copytree`` ignore callback for repo-relative glob patterns."""
 197:     root_path = Path(root).resolve()
 198: 
 199:     def _ignore(directory, names):
 200:         try:
 201:             rel_parent = Path(directory).resolve().relative_to(root_path)
 202:         except ValueError:  # pragma: no cover - copytree always passes children
 203:             rel_parent = Path()
 204:         return {
 205:             name
 206:             for name in names
 207:             if _matches_ignore((rel_parent / name).as_posix(), patterns)
 208:         }
 209: 
 210:     return _ignore
 211: 
 212: 
 213: def archive_artifact(
 214:     artifacts_dir: str | Path,
 215:     name: str,
 216:     data,
 217:     *,
 218:     kind: str = "file",
 219:     source: str = "",
 220: ) -> dict:
 221:     """Write one artifact under ``<artifacts_dir>/artifacts/`` and describe it.
 222: 
 223:     ``data`` is ``bytes`` or ``str`` (UTF-8).  Colliding names get a numeric
 224:     suffix, so repeated archives never overwrite each other.  The returned
 225:     manifest entry is ``{"path", "kind", "size", "source"}``.
 226:     """
 227:     base = Path(artifacts_dir) / "artifacts"
 228:     base.mkdir(parents=True, exist_ok=True)
 229:     safe = re.sub(r"[^A-Za-z0-9._-]+", "-", Path(name).name) or "artifact"
 230:     target = base / safe
 231:     counter = 1
 232:     while target.exists():
 233:         counter += 1
 234:         target = base / f"{Path(safe).stem}-{counter}{Path(safe).suffix}"
 235:     if isinstance(data, str):
 236:         data = data.encode("utf-8")
 237:     target.write_bytes(data)
 238:     return {"path": str(target), "kind": kind, "size": len(data), "source": source}
 239: 
 240: 
 241: def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
 242:     """Case-insensitive regex search across text files under ``root``.
 243: 
 244:     ``SKIP_DIRS``闂佹寧绋戦悧鍡樻叏閻愬鈻斿┑鐘插暞閹峰崬顪冮妶鍛础婵炶弓鍗抽幆?state / 闂佹儳绻戠喊宥団偓姘懇閹娊顢涘鍏兼 / 闂佸搫顑呯€氼剛绱撻幘瀵割洸鐟滃繑鏅堕崸妤佸剮妞ゆ棁鍋愮粔鍧楁煥濞戞﹩妲风紒妤€鏈妵鍕捶椤撶喓鐛ラ梺?
 245:     ``.bugfixignore`` globs 闂備緡鍠楅崹婵堟閹殿喗鍋栨い鎰剁細缁便儵鎮楅悷鎵闁?
 246:     Kept local: the upstream grep only accepts directory names to skip, while
 247:     ``.bugfixignore`` patterns are repo-relative globs that must apply during
 248:     the walk to keep the exact order/limit contract.
 249:     """
 250:     try:
 251:         rx = re.compile(pattern, re.IGNORECASE)
 252:     except re.error:
 253:         rx = re.compile(re.escape(pattern), re.IGNORECASE)
 254:     hits: list[dict] = []
 255:     base = Path(root)
 256:     base_resolved = base.resolve()
 257:     ignores = load_bugfixignore(base)
 258:     for path in base.rglob("*"):
 259:         if len(hits) >= limit:
 260:             break
 261:         if not path.is_file():
 262:             continue
 263:         # Only skip directories that are actually *below* root: SKIP_DIRS
 264:         # must not match ancestors of the repo itself.
 265:         # Only directory components: a file literally named "build" is fine.
 266:         parts = path.relative_to(base).parts[:-1]
 267:         if any(os.path.normcase(part) in _GREP_SKIP_DIRS for part in parts):
 268:             continue
 269:         if ignores and _matches_ignore(path.relative_to(base).as_posix(), ignores):
 270:             continue
 271:         # Refuse symlinks that point outside the repository.
 272:         resolved = path.resolve()
 273:         if base_resolved != resolved and base_resolved not in resolved.parents:
 274:             continue
 275:         if path.suffix.lower() in _BINARY_SUFFIXES:
 276:             continue
 277:         try:
 278:             if path.stat().st_size > MAX_GREP_BYTES:
 279:                 continue
 280:             text = read_text(path, limit=MAX_GREP_BYTES)
 281:         except OSError:
 282:             continue
 283:         for lineno, line in enumerate(text.splitlines(), 1):
 284:             if rx.search(line):
 285:                 hits.append(
 286:                     {
 287:                         "file": str(path.relative_to(base)),
 288:                         "line": lineno,
 289:                         "text": line.strip()[:200],
 290:                     }
 291:                 )
 292:                 if len(hits) >= limit:
 293:                     break
 294:     return hits

 succeeded in 203ms:
   1: # 24-batch闂?32 闂佸憡鐟禍锝夘敋娴兼潙绠ョ憸鐗堝笒濞呫倝鏌涢妷褍浠滅紓宥咃功閹瑰嫰骞嬮悙宸婵°倗濮撮張顒勫极瑜版帗鏅?
   2: 
   3: 闂佸憡鐟禍锝囩玻閸ヮ剙宸濋柟瀛樺笚婵垽鏌ｉ娑欐珚婵☆垪鍋撻梺闈涙濡炴帞绮径鎰仺闁绘梻顭堥悘鍥偠濞戞牕鍔欑紒鏃傛暬婵″瓨鎷呮搴ｆ喒闂佽　鍋撻柛锔诲幗缁愭鏌″鍛煑缂侇喓鍔嶉幆鏃堝箼閸曨厾顦柡澶婄墛閹告悂宕甸銏＄劵闁规媽鍩囬埀?PASS/FAIL/SKIP JSON + Markdown 闂佺濮ら…鍫ャ€呴敃鍌涙櫖?
   4: FAIL 闂佸搫顧€缁辨洖煤娴兼潙鐭楁い鏍ㄧ懅椤忛亶姊哄▎鎯ф灈妞ゆ洟浜跺畷娆愭姜閹峰瞼顦?`bugfix-loop run` 闂?task.json闂?
   5: 
   6: ## 缂備礁鍊藉畷鐢稿吹鎼达絾宕夐柟瀵稿仧閵?
   7: 
   8: ```powershell
   9: cd E:\_Proj\LangGraphProj\bugfix-loop
  10: .venv\Scripts\bugfix-loop.exe --home $env:TEMP\batch-home batch --matrix acceptance\24-batch\matrix.json
  11: # 闂佸搫鐗忛崰鎰耿濠婂牊鐒婚柍褜鍓熷畷娆撴惞閸︻厼鐏?1闂佹寧绋戦悧鍡涘箚閸喓鈻旈柍褜鍓氶妵?FAIL闂?
  12: .venv\Scripts\bugfix-loop.exe batch-export --result "$env:TEMP\batch-home\.bugfix-loop\batches\offline-matrix\matrix.json" --entry shell-fail --out "$env:TEMP\batch-home\exported.json"
  13: ```
  14: 
  15: ## 婵°倗濮撮張顒勫极瑜版帒绀嗛柕鍫濇缁?
  16: 
  17: - [x] 缂備礁鍊藉畷鐢稿吹鎼淬劌宸濋柟瀛樺笚婵垽鏌ｉ娑欐珚婵☆垪鍋撻柡澶婄墛閹告悂宕?PASS/FAIL/SKIP JSON + Markdown闂佹寧绋掔粙鎴﹀矗韫囨洜纾?0 / 婵炲濮鹃濠勭博?FAIL 闂?0
  18: - [x] 濠殿噯绲界换姗€濡?stdout 閻熸粎澧楃敮妤呭Υ閸岀偛绀?`artifacts/<id>.log`
  19: - [x] `batch` 婵炴垶鎸哥粔铏殽閸ヮ剚鍋ㄩ柣鏂垮殺婢跺鈻斿ù锝囶暯閸嬫挻鎷呮搴ｆ喒婵烇絽娴傞崰妤呭极婵傚憡鍎庢い鏃傛櫕閸ㄧ厧霉閻樿櫕灏紒銊╀憾瀵剟宕堕敂绛嬪仺
  20: - [x] FAIL 闂佸搫顧€缁辨洖煤閹殿喒鍋撻悽闈涘付闁搞値鍙冮幆?task.json 闂佸憡鐟崹鐢革綖?`bugfix-loop run` intake
  21: - [x] `uloop-probe` adapter闂佹寧绋掗懝楣冨箖閹炬剚娼?`Run()`/閻庢鍠栭崐褰掝敆?`Start()`+`ReadReport()`闂?`[Tag] FAIL` 闂佸憡甯囬崐妤冣偓娑掓櫊婵″瓨鎷呴搹瑙勩仢闁哄鐗婇崹闈涒枍閹烘瀚夋い蹇撳绾惧鏌￠崟顐ｆ崳闁炽儲锕㈤獮搴ㄥΨ閳哄倹娅撻梺鎸庣☉閻楀繘鈥栭崶鈺冩／?fake client 婵°倗濮撮惌渚€鎯佹径鎰櫖?
  22: 
  23: ## 闁荤姴娲ら悺銊ノ?
  24: 
  25: - `uloop-probe` 婵炲濮撮幊鎰板极閵堝棛顩查幖娣€楅悰鎾绘煙?闁荤姴娲ら敃銉╁蓟閸ヮ剚鏅悘鐐跺亹閻熸繈寮堕埡鍌溾槈闁?`verify` 闂佹眹鍔岀€氭澘鈻撹缁鎷犻幓鎺濇闂佸搫鐗滈崜娑氣偓娑掓櫇缁辨帡鎳楅婊勵潔闂佸搫瀚崙鐣屾鏉堚斁鍋撻悽闈涘付闁?task.json 闂佸搫鍟﹢鍦娴煎瓨鍤婃い蹇撳琚熼梺鍛婎焽缁垳鏁埀顒勬偣?adapter 濡ょ姷鍋涢悥鐓庮瀶椤旂偓鏆滈柨鏇楀亾閻㈩垼鍋婂畷銊╁箣閹烘挸袘闁荤姴娲ら悺銊ノｉ幋锕€违?

 succeeded in 296ms:
   1: """Thread persistence and the high-level task runner.
   2: 
   3: A *thread* is one bug-fix run.  Its full state lives in
   4: ``<home>/.bugfix-loop/threads/<thread_id>/state.json``; that file is the
   5: cross-process checkpoint shared by ``run`` / ``resume`` / ``inspect``, which
   6: is what lets human approval live in the CLI instead of a graph interrupt.
   7: 
   8: Storage, the thread lock and the apply/revert engine come from
   9: ``loop_graph_core`` (``store`` / ``session`` / ``toolkit.apply``); this module
  10: keeps the thread-shaped glue and the bugfix-loop specific extensions: the
  11: ``schema_version`` stamp with its migration table, ``BUGFIX_THREAD_LOCK_TIMEOUT``
  12: handling, the file-based repository lock, and the ``mode`` based human gate.
  13: """
  14: 
  15: from __future__ import annotations
  16: 
  17: import json
  18: import math
  19: import os
  20: import re
  21: import shutil
  22: import stat
  23: import sys
  24: import threading
  25: import time
  26: import uuid
  27: from contextlib import ExitStack, contextmanager
  28: from pathlib import Path
  29: 
  30: from loop_graph_core import session as _session
  31: from loop_graph_core import store as _store
  32: from loop_graph_core.toolkit import apply as _patch_apply
  33: 
  34: from .graph import build_graph, router_targets
  35: from .llm import get_llm
  36: from .nodes import DEFAULT_MAX_ATTEMPTS
  37: from .task import DagSpec, TaskSpec, check_task_types as _check_task_types, validate_dag
  38: from .tools import patch_unavailable_reason, safe_repo_path
  39: 
  40: THREADS_DIRNAME = ".bugfix-loop"
  41: 
  42: #: Version of the on-disk ``state.json`` schema.  Threads written before the
  43: #: field existed are treated as version 1.  Bump this whenever a persisted
  44: #: field changes shape and register a migration step below.
  45: STATE_SCHEMA_VERSION = 1
  46: 
  47: #: Migration steps keyed by the version they upgrade *from* (v -> v + 1).
  48: _STATE_MIGRATIONS: dict[int, object] = {}
  49: 
  50: #: No state size cap locally: the upstream default guard (256 KB) would
  51: #: reject states this project has always been able to persist.
  52: _UNLIMITED_STATE_BYTES = sys.maxsize
  53: 
  54: 
  55: #: thread ids become directory names: path-safe characters only, no ``..``.
  56: THREAD_ID_RE = re.compile(r"[A-Za-z0-9._-]+")
  57: THREAD_ID_MAX_LEN = 60
  58: 
  59: #: Lock file living next to ``state.json``; never part of the thread payload.
  60: LOCK_FILENAME = _store.LOCK_FILE
  61: 
  62: #: Default upper bound (seconds) for waiting on a thread lock.
  63: DEFAULT_THREAD_LOCK_TIMEOUT = _store.DEFAULT_LOCK_TIMEOUT_S
  64: 
  65: #: Upper bound for the in-process mutex wait (see ``file_lock``): keeps huge
  66: #: finite timeouts from overflowing ``threading.Lock.acquire``.
  67: _MAX_MUTEX_WAIT = 3600.0
  68: 
  69: #: Fields surfaced to CLI consumers; everything else stays in state.json.
  70: _RESULT_FIELDS = (
  71:     "status",
  72:     "thread_id",
  73:     "attempts",
  74:     "verify_ok",
  75:     "category",
  76:     "severity",
  77:     "review_verdict",
  78:     "patch_files",
  79:     "report",
  80:     "artifacts",
  81: )
  82: 
  83: #: Task fields that must be strings when present (validated in task.py).
  84: 
  85: #: Optional project-level config (task fields always win over it).
  86: PROJECT_CONFIG_FILENAME = ".bugfix-loop.toml"
  87: 
  88: 
  89: # --------------------------------------------------------------------------- #
  90: # paths
  91: # --------------------------------------------------------------------------- #
  92: 
  93: def threads_root(home: str | Path) -> Path:
  94:     return _store.threads_root(Path(home).expanduser(), THREADS_DIRNAME)
  95: 
  96: 
  97: def validate_thread_id(thread_id: str) -> str:
  98:     """Reject thread ids that could escape the threads directory or overflow it.
  99: 
 100:     Kept local instead of ``store.validate_thread_id``: this project caps ids
 101:     at 60 characters and forbids ``..`` anywhere, while the upstream regex
 102:     allows up to 64 and only rejects ids that fail its pattern.
 103:     """
 104:     if (
 105:         not isinstance(thread_id, str)
 106:         or not THREAD_ID_RE.fullmatch(thread_id)
 107:         or ".." in thread_id
 108:     ):
 109:         raise ValueError(
 110:             f"invalid thread id: {thread_id!r} "
 111:             "(allowed: letters, digits, '.', '_', '-'; '..' is forbidden)"
 112:         )
 113:     if len(thread_id) > THREAD_ID_MAX_LEN:
 114:         raise ValueError(
 115:             f"invalid thread id: {len(thread_id)} characters exceeds the limit of "
 116:             f"{THREAD_ID_MAX_LEN}"
 117:         )
 118:     return thread_id
 119: 
 120: 
 121: def thread_dir(home: str | Path, thread_id: str) -> Path:
 122:     return threads_root(home) / validate_thread_id(thread_id)
 123: 
 124: 
 125: def state_path(home: str | Path, thread_id: str) -> Path:
 126:     return thread_dir(home, thread_id) / _store.STATE_FILE
 127: 
 128: 
 129: def thread_lock_path(home: str | Path, thread_id: str) -> Path:
 130:     return thread_dir(home, thread_id) / LOCK_FILENAME
 131: 
 132: 
 133: # --------------------------------------------------------------------------- #
 134: # cross-process thread lock
 135: # --------------------------------------------------------------------------- #
 136: #
 137: # ``state.json`` writes are atomic, but every read-modify-write (resume, run)
 138: # still needs mutual exclusion.  The lock is an advisory OS lock on
 139: # ``<thread_dir>/.lock``: released automatically when the process dies, so a
 140: # crashed holder never leaves a stale lock behind.
 141: #
 142: # ``thread_lock`` (below the helpers) is loop_graph_core's implementation.
 143: # The bare-file lock kept here backs the repository lock
 144: # (``repo_lock_path``) and the machine-global device locks
 145: # (``adapters.device_lock_path``): upstream only models a lock on
 146: # ``<directory>/.lock``, not an arbitrary lock file.
 147: 
 148: if os.name == "nt":  # Windows branch: exercised by the windows-latest CI job
 149:     import msvcrt
 150: 
 151:     _LOCK_IMPL = "msvcrt"
 152: 
 153:     def _try_lock(fd: int) -> None:
 154:         os.lseek(fd, 0, os.SEEK_SET)
 155:         # Lock a byte that exists (same as loop_graph_core.store): writing to an
 156:         # empty file avoids locking a region past EOF, which another holder's
 157:         # byte-range lock would reject with PermissionError on write.
 158:         if os.fstat(fd).st_size == 0:
 159:             os.write(fd, b"\0")
 160:             os.lseek(fd, 0, os.SEEK_SET)
 161:         msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
 162: 
 163:     def _release_lock(fd: int) -> None:
 164:         os.lseek(fd, 0, os.SEEK_SET)
 165:         msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
 166: 
 167: else:
 168:     import fcntl
 169: 
 170:     _LOCK_IMPL = "fcntl"
 171: 
 172:     def _try_lock(fd: int) -> None:
 173:         fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
 174: 
 175:     def _release_lock(fd: int) -> None:
 176:         fcntl.flock(fd, fcntl.LOCK_UN)
 177: 
 178: 
 179: def _coerce_timeout(
 180:     value, default: float = DEFAULT_THREAD_LOCK_TIMEOUT
 181: ) -> float:
 182:     """Accept only finite, non-negative timeouts; anything else falls back."""
 183:     try:
 184:         number = float(value)
 185:     except (TypeError, ValueError):
 186:         return default
 187:     return number if math.isfinite(number) and number >= 0 else default
 188: 
 189: 
 190: def _thread_lock_timeout() -> float:
 191:     raw = os.environ.get("BUGFIX_THREAD_LOCK_TIMEOUT", "").strip()
 192:     return _coerce_timeout(raw or None, DEFAULT_THREAD_LOCK_TIMEOUT)
 193: 
 194: 
 195: #: Per-path mutexes serialising threads of *this* process.  OS advisory locks
 196: #: alone are not a reliable intra-process mutex: ``flock`` is per open file
 197: #: description and Windows ``msvcrt`` byte-range locks are granted per handle,
 198: #: so two threads opening the same lock file can both believe they hold it.
 199: #: Keys are normalised paths; the dict is bounded by the number of distinct
 200: #: lock files a process ever touches.
 201: _process_locks: dict[str, threading.Lock] = {}
 202: _process_locks_guard = threading.Lock()
 203: 
 204: 
 205: def _process_lock_for(path: Path) -> threading.Lock:
 206:     """One mutex per lock-file path (case-insensitive on Windows)."""
 207:     key = os.path.normcase(os.path.abspath(os.fspath(path)))
 208:     with _process_locks_guard:
 209:         lock = _process_locks.get(key)
 210:         if lock is None:
 211:             lock = _process_locks[key] = threading.Lock()
 212:         return lock
 213: 
 214: 
 215: def _same_inode(fd: int, path: Path) -> bool:
 216:     """True when the open ``fd`` still refers to the file at ``path``."""
 217:     try:
 218:         on_disk = os.stat(path)
 219:     except FileNotFoundError:
 220:         return False
 221:     held = os.fstat(fd)
 222:     return (on_disk.st_dev, on_disk.st_ino) == (held.st_dev, held.st_ino)
 223: 
 224: 
 225: def _acquire_lock(path: Path, *, timeout: float) -> int:
 226:     """Open and lock ``path``, retrying across concurrent directory cleanup.
 227: 
 228:     The parent directory is (re)created on every attempt: an empty-thread
 229:     cleanup may remove it between our ``mkdir`` and ``os.open``, or even
 230:     between ``os.mkdir``'s ``EEXIST`` and pathlib's ``is_dir()`` confirmation
 231:     (which surfaces as ``FileExistsError``).  Both races are retried within
 232:     the same finite deadline instead of leaking a non-deadline exception; a
 233:     lock file unlinked while we waited is detected by the inode re-check.
 234:     """
 235:     deadline = time.monotonic() + timeout
 236:     delay = 0.01
 237:     while True:
 238:         try:
 239:             path.parent.mkdir(parents=True, exist_ok=True)
 240:             fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
 241:         except (FileNotFoundError, FileExistsError):
 242:             remaining = deadline - time.monotonic()
 243:             if remaining <= 0:
 244:                 raise TimeoutError(
 245:                     f"timed out after {timeout:g}s waiting for the file lock: {path}"
 246:                 ) from None
 247:             time.sleep(min(delay, remaining))
 248:             delay = min(0.2, delay * 2)
 249:             continue
 250:         try:
 251:             while True:
 252:                 try:
 253:                     _try_lock(fd)
 254:                     break
 255:                 except OSError:
 256:                     remaining = deadline - time.monotonic()
 257:                     if remaining <= 0:
 258:                         raise TimeoutError(
 259:                             f"timed out after {timeout:g}s waiting for the file "
 260:                             f"lock: {path}"
 261:                         ) from None
 262:                     time.sleep(min(delay, remaining))
 263:                     delay = min(0.2, delay * 2)
 264:             if _same_inode(fd, path):
 265:                 return fd
 266:         except BaseException:
 267:             os.close(fd)
 268:             raise
 269:         # The lock file was removed while we waited (empty-thread cleanup):
 270:         # retry on whatever now lives at the path instead of a stale inode.
 271:         _release_lock(fd)
 272:         os.close(fd)
 273:         if time.monotonic() >= deadline:
 274:             raise TimeoutError(
 275:                 f"timed out after {timeout:g}s waiting for the file lock: {path}"
 276:             )
 277: 
 278: 
 279: @contextmanager
 280: def file_lock(path: str | Path, *, timeout: float = DEFAULT_THREAD_LOCK_TIMEOUT):
 281:     """Hold an exclusive advisory lock on ``path`` for the duration of the block.
 282: 
 283:     Takes a process-wide mutex for the path first (OS locks do not reliably
 284:     exclude threads of one process, see ``_process_lock_for``), then polls a
 285:     non-blocking OS lock (``fcntl.flock`` on POSIX, ``msvcrt.locking`` on
 286:     Windows).  Raises ``TimeoutError`` once ``timeout`` seconds elapse.
 287:     """
 288:     path = Path(path)
 289:     timeout = _coerce_timeout(timeout, DEFAULT_THREAD_LOCK_TIMEOUT)
 290:     deadline = time.monotonic() + timeout
 291:     mutex = _process_lock_for(path)
 292:     # The mutex only spans a short critical section, and Lock.acquire()
 293:     # overflows on huge finite timeouts (it converts them to a platform
 294:     # timestamp), so the wait is clamped instead of unbounded.
 295:     if not mutex.acquire(timeout=min(timeout, _MAX_MUTEX_WAIT)):
 296:         raise TimeoutError(
 297:             f"timed out after {timeout:g}s waiting for the file lock: {path}"
 298:         )
 299:     try:
 300:         fd = _acquire_lock(path, timeout=max(0.0, deadline - time.monotonic()))
 301:         try:
 302:             yield path
 303:         finally:
 304:             _release_lock(fd)
 305:             os.close(fd)
 306:     finally:
 307:         mutex.release()
 308: 
 309: 
 310: def _remove_unused_thread_dir(lock_path: Path) -> None:
 311:     """Drop ``<thread_dir>/.lock`` + the dir when no state was ever written.
 312: 
 313:     Runs while the lock is still held: waiters notice the unlinked inode and
 314:     retry on the fresh path (see ``_acquire_lock``), so the lock cannot split
 315:     into two independent inodes.  Best effort: on Windows an open lock file
 316:     cannot be deleted.
 317:     """
 318:     directory = lock_path.parent
 319:     try:
 320:         if (directory / _store.STATE_FILE).exists():
 321:             return
 322:         if any(child.name != LOCK_FILENAME for child in directory.iterdir()):
 323:             return
 324:         try:
 325:             lock_path.unlink()
 326:         except OSError:
 327:             return
 328:         directory.rmdir()
 329:     except OSError:
 330:         pass
 331: 
 332: 
 333: @contextmanager
 334: def thread_lock(
 335:     home: str | Path,
 336:     thread_id: str,
 337:     *,
 338:     timeout: float | None = None,
 339:     cleanup_if_unused: bool = False,
 340: ):
 341:     """Serialise read-modify-write access to one thread's state.
 342: 
 343:     Thin wrapper over ``loop_graph_core.store.thread_lock`` (same
 344:     ``<thread_dir>/.lock`` advisory lock).  ``timeout`` defaults to
 345:     ``BUGFIX_THREAD_LOCK_TIMEOUT`` (seconds, default 10); non-finite or
 346:     negative values fall back to the default.  With ``cleanup_if_unused`` the
 347:     thread directory is removed again when the block ends without a
 348:     ``state.json`` (so probing a missing thread leaves no ``<thread_id>/.lock``
 349:     behind).
 350:     """
 351:     thread_id = validate_thread_id(thread_id)
 352:     lock_timeout = (
 353:         _thread_lock_timeout()
 354:         if timeout is None
 355:         else _coerce_timeout(timeout, DEFAULT_THREAD_LOCK_TIMEOUT)
 356:     )
 357:     path = thread_lock_path(home, thread_id)
 358:     with ExitStack() as stack:
 359:         try:
 360:             stack.enter_context(
 361:                 _store.thread_lock(
 362:                     path.parent,
 363:                     timeout_s=lock_timeout,
 364:                     cleanup_if_unused=cleanup_if_unused,
 365:                 )
 366:             )
 367:         except _store.LockTimeoutError as exc:
 368:             raise TimeoutError(
 369:                 f"timed out after {lock_timeout:g}s waiting for thread "
 370:                 f"{thread_id!r} lock: {path}"
 371:             ) from exc
 372:         yield path
 373: 
 374: 
 375: # --------------------------------------------------------------------------- #
 376: # task input / thread ids
 377: # --------------------------------------------------------------------------- #
 378: 
 379: def load_project_config(repo: str | Path) -> dict:
 380:     """Read ``<repo>/.bugfix-loop.toml`` into task-field-shaped defaults.
 381: 
 382:     Recognised keys (all optional)::
 383: 
 384:         [test]
 385:         timeout = 600        # -> test_timeout
 386:         repeat = 3           # -> repeat
 387:         adapter = "shell"    # -> adapter
 388:         ignore = ["Library", "Temp"]  # -> ignore
 389: 
 390:         [dag]                # -> dag (per-task stage graph, #30)
 391:         entry = "intake"
 392:         [[dag.nodes]]
 393:         stage = "intake"
 394:         # ...
 395: 
 396:     Task fields always win over these defaults.  On Python 3.10 (no
 397:     ``tomllib``) the config is skipped with a stderr warning instead of
 398:     failing the run.
 399:     """
 400:     path = Path(repo).expanduser() / PROJECT_CONFIG_FILENAME
 401:     if not path.is_file():
 402:         return {}
 403:     try:
 404:         import tomllib
 405:     except ModuleNotFoundError:  # Python 3.10: no stdlib TOML parser
 406:         print(
 407:             f"bugfix-loop: warning: {PROJECT_CONFIG_FILENAME} ignored "
 408:             "(TOML config needs Python 3.11+)",
 409:             file=sys.stderr,
 410:         )
 411:         return {}
 412:     try:
 413:         data = tomllib.loads(path.read_text(encoding="utf-8"))
 414:     except (OSError, ValueError) as exc:
 415:         raise ValueError(f"cannot read {path}: {exc}") from exc
 416:     test = data.get("test") or {}
 417:     if not isinstance(test, dict):
 418:         raise ValueError(f"{path}: [test] must be a table")
 419:     config: dict = {}
 420:     for key, field in (("timeout", "test_timeout"), ("repeat", "repeat"), ("adapter", "adapter")):
 421:         if key in test:
 422:             config[field] = test[key]
 423:     if "ignore" in test:
 424:         config["ignore"] = test["ignore"]
 425:     dag = data.get("dag")
 426:     if dag is not None:
 427:         if not isinstance(dag, dict):
 428:             raise ValueError(f"{path}: [dag] must be a table")
 429:         config["dag"] = dag
 430:     return config
 431: 
 432: 
 433: def _apply_project_config(task: dict, config: dict) -> dict:
 434:     """Fill task fields from project config (explicit task fields win)."""
 435:     merged = dict(task)
 436:     for key, value in config.items():
 437:         merged.setdefault(key, value)
 438:     return merged
 439: 
 440: 
 441: def load_task(path: str | Path) -> dict:
 442:     """Read a task JSON file, fill defaults and validate field types.
 443: 
 444:     ``bug`` is only type-checked here; its *presence* is validated by the
 445:     intake node rather than here: an invalid task still opens a thread and
 446:     ends with ``status == "failed"`` (with the reason in ``log``) instead of
 447:     crashing.
 448:     """
 449:     path = Path(path)
 450:     data = json.loads(path.read_text(encoding="utf-8"))
 451:     if not isinstance(data, dict):
 452:         raise ValueError(f"task file must contain a JSON object: {path}")
 453:     data.setdefault("repo", ".")
 454:     data.setdefault("allow_write", False)
 455:     _check_task_types(data)
 456:     return data
 457: 
 458: 
 459: def _sanitize_component(value: str) -> str:
 460:     """Turn arbitrary text into one safe thread-id component."""
 461:     cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", value)
 462:     cleaned = re.sub(r"\.{2,}", "-", cleaned)  # '..' would read as a path escape
 463:     return cleaned[:THREAD_ID_MAX_LEN] or "task"
 464: 
 465: 
 466: def new_thread_id(task: dict) -> str:
 467:     base = _sanitize_component(str(task.get("task_id") or "task"))
 468:     stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
 469:     suffix = f"-{stamp}-{uuid.uuid4().hex[:8]}"
 470:     # Keep the whole id within THREAD_ID_MAX_LEN (the suffix is fixed-length).
 471:     return f"{base[: THREAD_ID_MAX_LEN - len(suffix)]}{suffix}"
 472: 
 473: 
 474: def _recursion_limit(state: dict) -> int:
 475:     """LangGraph counts super-steps; budget scales with the retry allowance."""
 476:     max_attempts = state.get("max_attempts") or DEFAULT_MAX_ATTEMPTS
 477:     return 16 + int(max_attempts) * 6
 478: 
 479: 
 480: # --------------------------------------------------------------------------- #
 481: # state persistence
 482: # --------------------------------------------------------------------------- #
 483: 
 484: def save_state(home: str | Path, thread_id: str, state: dict) -> Path:
 485:     """Persist ``state`` atomically, minus private keys (e.g. ``_llm``).
 486: 
 487:     The serialisable view comes from ``loop_graph_core.session`` and the
 488:     atomic write from ``loop_graph_core.store``; stamping ``schema_version``
 489:     is this project's extension.
 490:     """
 491:     try:
 492:         clean = _session.persistable_state(state)
 493:     except _session.SessionError as exc:
 494:         raise ValueError(str(exc)) from exc
 495:     clean["schema_version"] = STATE_SCHEMA_VERSION
 496:     path = state_path(home, thread_id)
 497:     _store.save_state(path.parent, clean, max_bytes=_UNLIMITED_STATE_BYTES)
 498:     return path
 499: 
 500: 
 501: def _thread_not_found(home: str | Path, thread_id: str) -> FileNotFoundError:
 502:     path = state_path(home, thread_id)
 503:     return FileNotFoundError(
 504:         f"thread {thread_id!r} not found: {path} does not exist "
 505:         f"(threads live under {threads_root(home)})"
 506:     )
 507: 
 508: 
 509: def load_state(home: str | Path, thread_id: str) -> dict:
 510:     path = state_path(home, thread_id)
 511:     if not path.is_file():
 512:         raise _thread_not_found(home, thread_id)
 513:     return migrate_state(_store.load_state(thread_dir(home, thread_id)), thread_id)
 514: 
 515: 
 516: def migrate_state(state: dict, thread_id: str = "?") -> dict:
 517:     """Upgrade ``state`` to :data:`STATE_SCHEMA_VERSION`, or refuse loudly.
 518: 
 519:     A missing version means a legacy thread (version 1).  Newer versions are
 520:     rejected instead of being silently misread, and every downgrade step must
 521:     exist in ``_STATE_MIGRATIONS``.
 522:     """
 523:     version = state.get("schema_version", 1)
 524:     if isinstance(version, bool) or not isinstance(version, int) or version < 1:
 525:         raise ValueError(
 526:             f"thread {thread_id!r} has an invalid schema_version: {version!r}"
 527:         )
 528:     if version > STATE_SCHEMA_VERSION:
 529:         raise ValueError(
 530:             f"thread {thread_id!r} was written by a newer bugfix-loop "
 531:             f"(schema_version={version}, this build supports up to "
 532:             f"{STATE_SCHEMA_VERSION}); upgrade the CLI to open it"
 533:         )
 534:     migrated = dict(state)
 535:     while version < STATE_SCHEMA_VERSION:
 536:         step = _STATE_MIGRATIONS.get(version)
 537:         if step is None:
 538:             raise ValueError(
 539:                 f"thread {thread_id!r} has schema_version={version} but no "
 540:                 f"migration step to {version + 1} is registered"
 541:             )
 542:         migrated = step(migrated)
 543:         version += 1
 544:     migrated["schema_version"] = STATE_SCHEMA_VERSION
 545:     # Older checkpoints have no blackboard: a node's first patch must still go
 546:     # through merge_shared (size limit, versioning), not a raw assignment.
 547:     migrated.setdefault("shared", {"version": 0, "values": {}, "history": []})
 548:     return migrated
 549: 
 550: 
 551: # --------------------------------------------------------------------------- #
 552: # runner
 553: # --------------------------------------------------------------------------- #
 554: 
 555: def to_result(state: dict) -> dict:
 556:     return _session.project(state, _RESULT_FIELDS)
 557: 
 558: 
 559: def _failed_snapshot(state: dict, exc: BaseException) -> dict:
 560:     """State persisted when the graph (or its setup) blows up mid-run."""
 561:     log = list(state.get("log") or [])
 562:     log.append(f"invoke_error: {type(exc).__name__}: {exc}")
 563:     return {**state, "status": "failed", "log": log}
 564: 
 565: 
 566: def _save_failure_snapshot(
 567:     home: str | Path, thread_id: str, state: dict, exc: BaseException
 568: ) -> None:
 569:     """Best-effort snapshot; a failing save must never mask the original error."""
 570:     try:
 571:         save_state(home, thread_id, _failed_snapshot(state, exc))
 572:     except Exception as save_exc:  # noqa: BLE001 - the original exception wins
 573:         print(
 574:             f"bugfix-loop: error: could not persist the failure snapshot for "
 575:             f"thread {thread_id!r}: {save_exc}",
 576:             file=sys.stderr,
 577:         )
 578: 
 579: 
 580: # ``run_task`` / ``resume`` stay local instead of using ``session.run_thread``
 581: # / ``resume_thread``: this project's human gate is the ``mode`` field (fix /
 582: # finalize / rework) rather than ``entry_mode``, the failure snapshot keeps its
 583: # ``invoke_error`` audit line, and a thread conflict must stay a ``ValueError``
 584: # -- all part of the CLI/state contract.  The reusable pieces (persistable
 585: # view, result projection, thread lock, atomic state writes) are the
 586: # framework's.
 587: 
 588: def _opencode_session_id() -> str:
 589:     """Session id injected by OpenCode's shell tool (empty outside OpenCode)."""
 590:     return (os.environ.get("OPENCODE_SESSION_ID") or "").strip()
 591: 
 592: 
 593: def _dag_from_state(state: dict):
 594:     """The DAG persisted in a thread's state (None = the default graph)."""
 595:     raw = state.get("dag")
 596:     return DagSpec.from_dict(raw) if raw else None
 597: 
 598: 
 599: def run_task(
 600:     task_path: str | Path,
 601:     home: str | Path = ".",
 602:     thread_id: str | None = None,
 603:     auto_approve: bool = False,
 604:     max_attempts: int | None = None,
 605:     llm=None,
 606:     session_id: str | None = None,
 607: ) -> dict:
 608:     """Run one task to a terminal state (or the human gate) and persist it.
 609: 
 610:     ``session_id`` records the OpenCode session that launched the run so the
 611:     TUI plugin can attribute the thread (default: ``OPENCODE_SESSION_ID``).
 612:     """
 613:     task = load_task(task_path)
 614:     task = _apply_project_config(task, load_project_config(task.get("repo") or "."))
 615:     _check_task_types(task)
 616:     spec = TaskSpec.from_task_dict(task)
 617:     # The state keeps the resolved budget (load_task no longer injects it, so
 618:     # the explicit flag stays truthful -- rev32 M3).
 619:     task.setdefault("max_attempts", spec.max_attempts)
 620:     if spec.dag is not None:
 621:         # Fail before opening a thread: a bad DAG is a task error, not a run.
 622:         # A cyclic DAG needs an explicit retry budget (rev31 M3).
 623:         validate_dag(
 624:             spec.dag,
 625:             max_attempts=spec.max_attempts if spec.max_attempts_explicit else None,
 626:             router_targets=router_targets(),
 627:         )
 628:     if max_attempts is not None:
 629:         if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
 630:             raise ValueError(f"max_attempts must be an int >= 1, got {max_attempts!r}")
 631:         task["max_attempts"] = max_attempts
 632:     thread_id = validate_thread_id(thread_id or new_thread_id(task))
 633:     artifacts_dir = thread_dir(home, thread_id)
 634:     with thread_lock(home, thread_id):
 635:         # ``.lock`` itself lives in this directory and must not count as payload.
 636:         if artifacts_dir.exists() and any(
 637:             child.name != LOCK_FILENAME for child in artifacts_dir.iterdir()
 638:         ):
 639:             raise ValueError(
 640:                 f"thread directory already exists and is not empty: {artifacts_dir}; "
 641:                 "pick another thread id"
 642:             )
 643:         artifacts_dir.mkdir(parents=True, exist_ok=True)
 644: 
 645:         state = {
 646:             **task,
 647:             "mode": "fix",
 648:             "attempts": 0,
 649:             "thread_id": thread_id,
 650:             "artifacts_dir": str(artifacts_dir),
 651:             "artifacts": [],
 652:             "log": [],
 653:         }
 654:         # Attribution is written from trusted sources only: a task.json field
 655:         # must never impersonate an OpenCode session (review rev22, M1).
 656:         state.pop("session_id", None)
 657:         # A task.json cannot pre-seed the blackboard either (rev31 M5): the
 658:         # initial board is always empty, so every write goes through the reducer.
 659:         state.pop("shared", None)
 660:         state["shared"] = {"version": 0, "values": {}, "history": []}
 661:         recorded_session = _opencode_session_id() if session_id is None else session_id.strip()
 662:         if recorded_session:
 663:             state["session_id"] = recorded_session
 664:         if spec.dag is not None:
 665:             # Persist the actual DAG so inspect / resume use the same graph.
 666:             state["dag"] = spec.dag.to_dict()
 667:         # The plugin compares this absolute path; task repo may stay "." (M5).
 668:         state["project_dir"] = str(Path(task.get("repo") or ".").expanduser().resolve())
 669:         # Checkpoint the thread before the graph runs so a crash mid-invoke
 670:         # still leaves something on disk (overwritten by the failure snapshot).
 671:         save_state(home, thread_id, state)
 672: 
 673:         config = {"recursion_limit": _recursion_limit(state)}
 674:         try:
 675:             active_llm = llm or get_llm()
 676:             state["llm_provider"] = getattr(active_llm, "name", None) or type(active_llm).__name__
 677:             graph = build_graph(active_llm, dag=spec.dag)
 678:             result = graph.invoke(state, config=config)
 679:             if auto_approve and result.get("status") == "awaiting_approval":
 680:                 result = graph.invoke({**result, "mode": "finalize"}, config=config)
 681:         except Exception as exc:
 682:             # The snapshot save happens while the thread lock is still held.
 683:             _save_failure_snapshot(home, thread_id, state, exc)
 684:             raise
 685: 
 686:         save_state(home, thread_id, result)
 687:     return to_result(result)
 688: 
 689: 
 690: def resume(
 691:     thread_id: str,
 692:     approved: bool,
 693:     reason: str = "",
 694:     home: str | Path = ".",
 695:     llm=None,
 696: ) -> dict:
 697:     """Human decision on a gated thread: approve 闂?finalize, reject 闂?rework."""
 698:     thread_id = validate_thread_id(thread_id)
 699:     # The existence decision lives inside the lock: a concurrent ``run`` may
 700:     # still be initialising this thread (lock held, state not yet written).
 701:     # ``cleanup_if_unused`` removes a freshly created empty thread dir again
 702:     # when there turns out to be no state to resume.
 703:     with thread_lock(home, thread_id, cleanup_if_unused=True):
 704:         state = load_state(home, thread_id)
 705:         if state.get("status") != "awaiting_approval":
 706:             raise ValueError(
 707:                 f"thread {thread_id!r} is not awaiting approval "
 708:                 f"(status={state.get('status')!r}); nothing to resume"
 709:             )
 710:         # Never trust the persisted path: it may come from another machine/home.
 711:         state["artifacts_dir"] = str(thread_dir(home, thread_id))
 712:         if approved:
 713:             state["mode"] = "finalize"
 714:         else:
 715:             state["mode"] = "rework"
 716:             state["attempts"] = int(state.get("attempts", 0)) + 1
 717:             state["reject_reason"] = reason
 718:             state["verify_ok"] = False
 719:             state["review_verdict"] = ""
 720:             state["review_notes"] = ""
 721:             note = f"rejected by reviewer: {reason}" if reason else "rejected by reviewer"
 722:             previous = str(state.get("verify_output") or "")
 723:             state["verify_output"] = f"{previous}\n{note}".strip()
 724:             # Append-only audit trail; ``reject_reason`` only keeps the latest.
 725:             state["log"] = [*(state.get("log") or []), f"resume: {note}"]
 726: 
 727:         config = {"recursion_limit": _recursion_limit(state)}
 728:         try:
 729:             graph = build_graph(llm or get_llm(), dag=_dag_from_state(state))
 730:             result = graph.invoke(state, config=config)
 731:         except Exception as exc:
 732:             _save_failure_snapshot(home, thread_id, state, exc)
 733:             raise
 734: 
 735:         save_state(home, thread_id, result)
 736:     return to_result(result)
 737: 
 738: 
 739: def inspect(thread_id: str, home: str | Path = ".") -> dict:
 740:     """Compact thread summary (status + last 10 log lines)."""
 741:     thread_id = validate_thread_id(thread_id)
 742:     state = load_state(home, thread_id)
 743:     log = state.get("log") or []
 744:     return {
 745:         "thread_id": thread_id,
 746:         "status": state.get("status"),
 747:         "attempts": state.get("attempts"),
 748:         "category": state.get("category"),
 749:         "review_verdict": state.get("review_verdict"),
 750:         "report": state.get("report"),
 751:         "artifacts": state.get("artifacts"),
 752:         "artifact_manifest": state.get("artifact_manifest") or [],
 753:         "log": log[-10:],
 754:     }
 755: 
 756: 
 757: # --------------------------------------------------------------------------- #
 758: # patch application (apply subcommand)
 759: # --------------------------------------------------------------------------- #
 760: #
 761: # Applying a patch writes the repository, so it needs two locks: the thread
 762: # lock (state is read-modify-written) and a repo-scoped lock shared by every
 763: # thread that targets the same repository.  Lock order is always
 764: # thread -> repo in every entry point, never the reverse.
 765: #
 766: # ``_apply_locked`` composes the upstream ``toolkit.apply`` helpers
 767: # (validation, backend cross-check, manifest, backups, rollback, mode fix-up)
 768: # rather than calling ``apply_patch`` wholesale: the thread state
 769: # (``apply_output`` / ``backup_dir`` / applied flags) is committed under the
 770: # same lock, and the check/apply commands stay visible step by step in the
 771: # CLI output.
 772: 
 773: #: Directory (under ``<home>/.bugfix-loop``) holding repo-scoped lock files.
 774: LOCKS_DIRNAME = _store.LOCKS_DIRNAME
 775: 
 776: #: Directory (under a thread dir) holding per-apply manifests and backups.
 777: BACKUP_DIRNAME = "backup"
 778: 
 779: #: Git file modes this project is willing to materialise.
 780: _MODE_TO_CHMOD = _patch_apply.MODE_TO_CHMOD
 781: 
 782: #: The apply/revert engine lives in ``loop_graph_core.toolkit.apply``; these
 783: #: aliases keep the historical private names used by the glue below (and by
 784: #: the tests) while the implementation itself is upstream.
 785: _file_mode = _patch_apply._file_mode
 786: _assert_no_symlink = _patch_apply._assert_no_symlink
 787: _validate_patch_for_apply = _patch_apply._validate_patch_for_apply
 788: _run_patch_cmd = _patch_apply._run_patch_cmd
 789: _patch_commands = _patch_apply._patch_commands
 790: _backend_targets = _patch_apply._backend_targets
 791: _manifest_item = _patch_apply._manifest_item
 792: _verify_backup = _patch_apply._verify_backup
 793: _rollback = _patch_apply._rollback
 794: 
 795: 
 796: def repo_lock_path(home: str | Path, repo: str | Path) -> Path:
 797:     """Lock file serialising apply/revert across threads on one repository.
 798: 
 799:     ``store.repo_lock_dir`` derives the same ``locks/repo-<sha256[:16]>`` path
 800:     from the resolved repository; the ``.lock`` suffix keeps this project's
 801:     single-file lock (a directory lock would not exclude an older process
 802:     still running against the same repository).
 803:     """
 804:     lock_dir = _store.repo_lock_dir(
 805:         Path(home).expanduser(), Path(repo), app_dir=THREADS_DIRNAME
 806:     )
 807:     return lock_dir.with_name(f"{lock_dir.name}.lock")
 808: 
 809: 
 810: def _mode_matches(path: Path, mode: int) -> bool:
 811:     """True when ``path`` carries ``mode`` (on Windows: the read-only bit).
 812: 
 813:     Windows has no POSIX permission bits: ``chmod`` only toggles the
 814:     read-only flag and ``stat`` reports a synthetic mode (0o666 writable /
 815:     0o444 read-only).  Comparing full modes there would reject every write,
 816:     so only the one bit the platform actually stores is asserted.
 817:     """
 818:     actual = _file_mode(path)
 819:     if os.name == "nt":
 820:         return bool(actual & stat.S_IWRITE) == bool(mode & stat.S_IWRITE)
 821:     return actual == mode
 822: 
 823: 
 824: def _revert_locked(
 825:     thread_id: str, home: str | Path, state: dict, repo: Path, dry_run: bool
 826: ) -> dict:
 827:     """Restore the repository from the thread's backup manifest.
 828: 
 829:     The restore engine is upstream ``toolkit.apply.revert_patch``; the checks
 830:     kept here are the thread-shaped ones: the persisted ``backup_dir`` must
 831:     stay under this thread's backup root, and the dry-run result reports
 832:     ``state["applied"]`` (the manifest has no such field).
 833:     """
 834:     backup_raw = state.get("backup_dir")
 835:     if not backup_raw:
 836:         raise ValueError(f"thread {thread_id!r} has no backup manifest to revert from")
 837:     backup_root = (thread_dir(home, thread_id) / BACKUP_DIRNAME).resolve()
 838:     backup_dir = Path(backup_raw).expanduser().resolve()
 839:     # The persisted path is not trusted: it must stay under this thread's
 840:     # backup root (protects against a tampered state/manifest).
 841:     if backup_dir != backup_root and backup_root not in backup_dir.parents:
 842:         raise ValueError(
 843:             f"backup_dir escapes the thread backup root: {backup_dir} "
 844:             f"(expected under {backup_root})"
 845:         )
 846:     manifest_path = backup_dir / _patch_apply.MANIFEST_FILE
 847:     if not manifest_path.is_file():
 848:         raise ValueError(f"backup manifest not found: {manifest_path}")
 849: 
 850:     result = _patch_apply.revert_patch(
 851:         repo,
 852:         # Address exactly ``backup_dir/manifest.json`` (already vetted above);
 853:         # the upstream helper takes a root plus an apply id.
 854:         backup_root=backup_dir.parent,
 855:         apply_id=backup_dir.name,
 856:         dry_run=dry_run,
 857:         allow_write=state.get("allow_write") is True,
 858:     )
 859:     if dry_run:
 860:         return {
 861:             "thread_id": thread_id,
 862:             "applied": bool(state.get("applied")),
 863:             "dry_run": True,
 864:             "files": list(result.files),
 865:             "output": result.output,
 866:         }
 867: 
 868:     state = dict(state)
 869:     state["applied"] = False
 870:     state["applied_files"] = []
 871:     state["apply_output"] = result.output
 872:     save_state(home, thread_id, state)
 873:     return {
 874:         "thread_id": thread_id,
 875:         "applied": False,
 876:         "dry_run": False,
 877:         "files": list(result.files),
 878:         "output": result.output,
 879:     }
 880: 
 881: 
 882: def _apply_locked(
 883:     thread_id: str,
 884:     home: str | Path,
 885:     state: dict,
 886:     repo: Path,
 887:     *,
 888:     dry_run: bool,
 889:     revert: bool,
 890: ) -> dict:
 891:     if state.get("status") != "done":
 892:         raise ValueError(
 893:             f"thread {thread_id!r} is not done (status={state.get('status')!r}); "
 894:             "only approved, finished threads can be applied"
 895:         )
 896:     if state.get("approved") is not True:
 897:         raise ValueError(
 898:             f"thread {thread_id!r} is not approved (approved={state.get('approved')!r})"
 899:         )
 900:     if not dry_run and state.get("allow_write") is not True:
 901:         raise ValueError(
 902:             f"allow_write is not enabled for thread {thread_id!r}; refusing to write"
 903:         )
 904:     if revert:
 905:         return _revert_locked(thread_id, home, state, repo, dry_run)
 906: 
 907:     patch = state.get("patch") or ""
 908:     if not patch.strip():
 909:         raise ValueError(f"thread {thread_id!r} has no patch to apply")
 910:     parsed = _validate_patch_for_apply(patch, state.get("patch_files"))
 911:     files = sorted(parsed)
 912:     for rel in files:
 913:         safe_repo_path(str(repo), rel)
 914:         _assert_no_symlink(repo, rel)
 915: 
 916:     check_cmd, real_cmd, is_git = _patch_commands(repo)
 917:     if not is_git:
 918:         patch_problem = patch_unavailable_reason()
 919:         if patch_problem:
 920:             raise ValueError(f"cannot apply patch: {patch_problem}")
 921:     code, output = _run_patch_cmd(check_cmd, repo, patch)
 922:     if code != 0:
 923:         raise ValueError(f"patch does not apply cleanly (dry run failed):\n{output}")
 924:     # The parser must agree with what the backend actually writes, measured
 925:     # by applying the patch in a throw-away copy (no self-certification).
 926:     _backend_targets(repo, patch, parsed, real_cmd)
 927:     if dry_run:
 928:         return {
 929:             "thread_id": thread_id,
 930:             "applied": bool(state.get("applied")),
 931:             "dry_run": True,
 932:             "files": files,
 933:             "output": output,
 934:         }
 935: 
 936:     apply_id = time.strftime("%Y%m%dT%H%M%S", time.gmtime()) + "-" + uuid.uuid4().hex[:8]
 937:     backup_dir = thread_dir(home, thread_id) / BACKUP_DIRNAME / apply_id
 938:     items = [_manifest_item(repo, rel) for rel in files]
 939:     manifest = {
 940:         "apply_id": apply_id,
 941:         "thread_id": thread_id,
 942:         "repo": str(repo),
 943:         "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
 944:         "items": items,
 945:     }
 946:     backup_dir.mkdir(parents=True, exist_ok=True)
 947:     (backup_dir / _patch_apply.MANIFEST_FILE).write_text(
 948:         json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
 949:     )
 950:     # Phase 1: backups. The repository has not been written yet, so a bad
 951:     # backup aborts here without any restore attempt.
 952:     for item in items:
 953:         if not item["existed_before"]:
 954:             continue
 955:         destination = backup_dir / item["backup"]
 956:         destination.parent.mkdir(parents=True, exist_ok=True)
 957:         shutil.copy2(repo / item["path"], destination)
 958:         _verify_backup(destination, item)
 959: 
 960:     # Phase 2: repository writes; any failure is rolled back from the manifest.
 961:     try:
 962:         for item in items:
 963:             for directory in item["created_dirs"]:
 964:                 (repo / directory).mkdir(parents=True, exist_ok=True)
 965: 
 966:         code, real_output = _run_patch_cmd(real_cmd, repo, patch)
 967:         output = f"{output}\n{real_output}"
 968:         if code != 0:
 969:             raise ValueError(f"patch application failed (exit {code}):\n{real_output}")
 970: 
 971:         for rel, (kind, mode) in parsed.items():
 972:             if kind != "create" or mode not in _MODE_TO_CHMOD:
 973:                 continue
 974:             expected = _MODE_TO_CHMOD[mode]
 975:             target = repo / rel
 976:             os.chmod(target, expected)
 977:             if not _mode_matches(target, expected):
 978:                 raise ValueError(
 979:                     f"failed to set mode {oct(expected)} on {rel} "
 980:                     f"(got {oct(_file_mode(target))})"
 981:                 )
 982: 
 983:         state = dict(state)
 984:         state["applied"] = True
 985:         state["applied_files"] = files
 986:         state["apply_output"] = output
 987:         # Store the canonical path: callers (and error messages) resolve it
 988:         # later, and an 8.3 short name on Windows would never compare equal.
 989:         state["backup_dir"] = str(backup_dir.resolve())
 990:         save_state(home, thread_id, state)
 991:         return {
 992:             "thread_id": thread_id,
 993:             "applied": True,
 994:             "dry_run": False,
 995:             "files": files,
 996:             "output": output,
 997:         }
 998:     except BaseException as exc:
 999:         errors = _rollback(repo, backup_dir, items)
1000:         if errors:
1001:             raise ValueError(
1002:                 f"apply failed ({exc}) and rollback was incomplete: {'; '.join(errors)}"
1003:             ) from exc
1004:         raise
1005: 
1006: 
1007: def apply(
1008:     thread_id: str,
1009:     home: str | Path = ".",
1010:     dry_run: bool = True,
1011:     revert: bool = False,
1012: ) -> dict:
1013:     """Preview, write or revert an approved thread's patch.
1014: 
1015:     Locks are taken in the same order as every other entry point: the thread
1016:     lock first, then the repository lock (``repo_lock_path``).
1017:     """
1018:     thread_id = validate_thread_id(thread_id)
1019:     with thread_lock(home, thread_id, cleanup_if_unused=True):
1020:         state = load_state(home, thread_id)
1021:         repo_raw = state.get("repo")
1022:         if not repo_raw:
1023:             raise ValueError(f"thread {thread_id!r} has no repo path")
1024:         repo = Path(repo_raw).expanduser().resolve()
1025:         if not repo.is_dir():
1026:             raise ValueError(f"repository does not exist: {repo}")
1027:         with file_lock(repo_lock_path(home, repo), timeout=_thread_lock_timeout()):
1028:             return _apply_locked(
1029:                 thread_id, home, state, repo, dry_run=dry_run, revert=revert
1030:             )

 succeeded in 258ms:
   1: """Test adapter registry.
   2: 
   3: A *test adapter* is the execution strategy for ``test_cmd`` / ``build_cmd``:
   4: the built-in ``shell`` adapter keeps the historical behaviour
   5: (``subprocess`` with ``shell=True``), and engine/browser/device adapters
   6: (registered by later iterations) can add preparation, cleanup or device
   7: locking around the same interface.
   8: 
   9: Adapter signature::
  10: 
  11:     adapter(cmd: str, *, cwd: str, timeout: int,
  12:             max_output: int | None = 20_000) -> tuple[int, str]
  13: 
  14: returning ``(exit_code, combined_output)`` exactly like
  15: :func:`bugfix_loop.tools.run_cmd`.  ``max_output=None`` asks for the full
  16: output (the verify node archives it and keeps only the tail in state).
  17: """
  18: 
  19: from __future__ import annotations
  20: 
  21: import hashlib
  22: import os
  23: import re
  24: import shlex
  25: import shutil
  26: import tempfile
  27: import threading
  28: import time
  29: import uuid
  30: import xml.etree.ElementTree as ET
  31: from pathlib import Path
  32: from typing import Callable
  33: 
  34: from .tools import DEFAULT_TIMEOUT, run_cmd
  35: 
  36: TestAdapter = Callable[..., "tuple[int, str]"]
  37: 
  38: _ADAPTERS: dict[str, TestAdapter] = {}
  39: 
  40: #: Adapters whose module registers itself on import (keeps optional
  41: #: dependencies out of the core import path).
  42: _LAZY_TEST_ADAPTER_MODULES = {
  43:     "wechat-devtools": "bugfix_loop.wechat",
  44:     "uloop-probe": "bugfix_loop.uloop_probe",
  45: }
  46: 
  47: 
  48: def register_test_adapter(name: str, adapter: TestAdapter) -> None:
  49:     """Register (or replace) an adapter under ``name``."""
  50:     if not isinstance(name, str) or not name.strip():
  51:         raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
  52:     if not callable(adapter):
  53:         raise ValueError(f"adapter {name!r} is not callable")
  54:     _ADAPTERS[name.strip()] = adapter
  55: 
  56: 
  57: def get_test_adapter(name: str) -> TestAdapter:
  58:     """Look up an adapter by name; unknown names raise ``ValueError``."""
  59:     try:
  60:         return _ADAPTERS[name]
  61:     except KeyError:
  62:         module_name = _LAZY_TEST_ADAPTER_MODULES.get(name)
  63:         if module_name:
  64:             import importlib
  65: 
  66:             try:
  67:                 importlib.import_module(module_name)  # registers itself
  68:             except ImportError:
  69:                 pass
  70:             if name in _ADAPTERS:
  71:                 return _ADAPTERS[name]
  72:         known = ", ".join(sorted(_ADAPTERS)) or "<none>"
  73:         raise ValueError(
  74:             f"unknown test adapter: {name!r} (registered: {known})"
  75:         ) from None
  76: 
  77: 
  78: def adapter_names() -> list[str]:
  79:     return sorted(_ADAPTERS)
  80: 
  81: 
  82: def run_shell_adapter(
  83:     cmd: str,
  84:     *,
  85:     cwd: str,
  86:     timeout: int = DEFAULT_TIMEOUT,
  87:     max_output: int | None = 20_000,
  88: ):
  89:     """The built-in adapter: plain shell execution (historical behaviour)."""
  90:     return run_cmd(cmd, cwd=cwd, timeout=timeout, max_output=max_output)
  91: 
  92: 
  93: register_test_adapter("shell", run_shell_adapter)
  94: 
  95: 
  96: # --------------------------------------------------------------------------- #
  97: # engine adapters
  98: # --------------------------------------------------------------------------- #
  99: #
 100: # An engine adapter resolves the toolchain entry point, guarantees the flags a
 101: # headless/CI run needs, and parses the machine-readable report afterwards.
 102: # The task's ``test_cmd`` stays the source of truth for *what* to run; the
 103: # adapter only normalises *how*.
 104: #
 105: # Note on the verification sandbox: these commands run against a throw-away
 106: # copy of the repo.  Editors that hold the real project open (Unity Play Mode,
 107: # Cocos preview) cannot be driven from that copy: their in-editor paths belong
 108: # to the debug probe / manual verification, not to verify's red-green proof.
 109: 
 110: #: Environment variables overriding each toolchain entry point.
 111: UNITY_ENV = "UNITY_EXE"
 112: GODOT_ENV = "GODOT_EXE"
 113: PLAYWRIGHT_ENV = "PLAYWRIGHT_CMD"
 114: 
 115: #: Leading executable token of a generic engine command (rewritten in place).
 116: _UNITY_TOKEN = re.compile(r'^\s*(?:"[^"]*Unity(?:\.exe)?"|\S*Unity(?:\.exe)?)\b', re.I)
 117: _GODOT_TOKEN = re.compile(r"^\s*godot4?\b", re.I)
 118: _PLAYWRIGHT_TOKEN = re.compile(r"^\s*(?:npx\s+)?playwright\b", re.I)
 119: 
 120: 
 121: def _resolve_tool(env_name: str, *candidates: str, hint: str) -> str:
 122:     override = os.environ.get(env_name, "").strip()
 123:     if override:
 124:         return override
 125:     for candidate in candidates:
 126:         found = shutil.which(candidate)
 127:         if found:
 128:             return found
 129:     raise ValueError(f"{hint} (or set {env_name})")
 130: 
 131: 
 132: def find_unity() -> str:
 133:     override = os.environ.get(UNITY_ENV, "").strip()
 134:     if override:
 135:         return override
 136:     hub = Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Unity" / "Hub" / "Editor"
 137:     editors = sorted(hub.glob("*/Editor/Unity.exe"), reverse=True) if hub.is_dir() else []
 138:     if editors:
 139:         return str(editors[0])
 140:     raise ValueError(
 141:         f"Unity editor not found: install it via Unity Hub or set {UNITY_ENV}"
 142:     )
 143: 
 144: 
 145: def _quote_executable(executable: str) -> str:
 146:     """Quote a bare path; leave an already-quoted command string untouched."""
 147:     return executable if '"' in executable else f'"{executable}"'
 148: 
 149: 
 150: def _rewrite_leading(cmd: str, pattern: re.Pattern, executable: str) -> str:
 151:     """Replace the generic leading token with the resolved executable."""
 152:     if pattern.match(cmd):
 153:         # A lambda replacement: a path like ``E:\_Proj`` would be parsed as
 154:         # a regex template (``bad escape \_``) if passed as a string.
 155:         replacement = _quote_executable(executable)
 156:         return pattern.sub(lambda _match: replacement, cmd, count=1)
 157:     return cmd
 158: 
 159: 
 160: def _ensure_flag(cmd: str, flag: str, value: str | None = None) -> str:
 161:     # Both "-flag value" and "-flag=value" count as the flag being present.
 162:     if re.search(rf"(^|\s){re.escape(flag)}(=|\s|$)", cmd):
 163:         return cmd
 164:     return f"{cmd} {flag}" + (f" {value}" if value is not None else "")
 165: 
 166: 
 167: def _parse_unity_results(path: Path) -> dict | None:
 168:     """Parsed summary of a Unity Test Framework results XML (or None)."""
 169:     try:
 170:         root = ET.parse(path).getroot()
 171:     except (OSError, ET.ParseError):
 172:         return None
 173: 
 174:     def _int(name):
 175:         try:
 176:             return int(root.get(name) or 0)
 177:         except (TypeError, ValueError):
 178:             return 0
 179: 
 180:     total = root.get("total") or root.get("testcasecount")
 181:     return {"total": total, "passed": _int("passed"), "failed": _int("failed")}
 182: 
 183: 
 184: def unity_batchmode_adapter(
 185:     cmd: str,
 186:     *,
 187:     cwd: str,
 188:     timeout: int = DEFAULT_TIMEOUT,
 189:     max_output: int | None = 20_000,
 190: ):
 191:     """Run the Unity Test Framework in batchmode against the sandbox copy.
 192: 
 193:     ``cmd`` is the Unity invocation (e.g. ``Unity -runTests -testPlatform
 194:     EditMode``); missing batch flags, ``-projectPath`` and ``-testResults``
 195:     are added.  Requires ``Library/`` to be excluded via ``.bugfixignore`` or
 196:     a full reimport makes the run very slow.
 197:     """
 198:     executable = find_unity()
 199:     command = _rewrite_leading(cmd.strip() or "Unity", _UNITY_TOKEN, executable)
 200:     for flag in ("-batchmode", "-nographics"):
 201:         command = _ensure_flag(command, flag)
 202:     command = _ensure_flag(command, "-projectPath", ".")
 203:     command = _ensure_flag(command, "-logFile", "-")
 204:     results = Path(cwd) / "unity-test-results.xml"
 205:     command = _ensure_flag(command, "-testResults", f'"{results}"')
 206:     code, output = run_cmd(
 207:         command,
 208:         cwd=cwd,
 209:         timeout=int(timeout),
 210:         max_output=max_output,
 211:     )
 212:     report = _parse_unity_results(results) if results.is_file() else None
 213:     if report is None:
 214:         if code == 0:
 215:             # We asked for a report: a clean exit without one proves nothing.
 216:             code = 1
 217:             output += "\nunity adapter: no parseable test report; treating the run as failed"
 218:     else:
 219:         output += (
 220:             f"\nunity results: total={report['total']} "
 221:             f"passed={report['passed']} failed={report['failed']}"
 222:         )
 223:         if report["failed"] and code == 0:
 224:             # Unity's exit code is not trustworthy: the report is the truth.
 225:             code = 1
 226:             output += "\nunity adapter: report contains failures; forcing a non-zero exit"
 227:     return code, output
 228: 
 229: 
 230: def godot_headless_adapter(
 231:     cmd: str,
 232:     *,
 233:     cwd: str,
 234:     timeout: int = DEFAULT_TIMEOUT,
 235:     max_output: int | None = 20_000,
 236: ):
 237:     """Run a Godot test command headless (GUT / gdUnit4 style)."""
 238:     executable = _resolve_tool(GODOT_ENV, "godot", "godot4", hint="Godot executable not found")
 239:     command = _rewrite_leading(cmd.strip() or "godot", _GODOT_TOKEN, executable)
 240:     command = _ensure_flag(command, "--headless")
 241:     return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
 242: 
 243: 
 244: def playwright_adapter(
 245:     cmd: str,
 246:     *,
 247:     cwd: str,
 248:     timeout: int = DEFAULT_TIMEOUT,
 249:     max_output: int | None = 20_000,
 250: ):
 251:     """Run a Playwright test command and surface its report directories."""
 252:     local = Path(cwd) / "node_modules" / ".bin" / (
 253:         "playwright.cmd" if os.name == "nt" else "playwright"
 254:     )
 255:     executable = _resolve_tool(
 256:         PLAYWRIGHT_ENV,
 257:         str(local),
 258:         "playwright",
 259:         hint="Playwright not found: run npm install",
 260:     )
 261:     command = _rewrite_leading(cmd.strip() or "playwright test", _PLAYWRIGHT_TOKEN, executable)
 262:     started = time.time()
 263:     code, output = run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
 264:     extras = []
 265:     for candidate in ("playwright-report/index.html", "test-results"):
 266:         path = Path(cwd) / candidate
 267:         try:
 268:             # Only this run's reports count: a sandbox copy may carry old ones.
 269:             if path.exists() and path.stat().st_mtime >= started:
 270:                 extras.append(candidate)
 271:         except OSError:
 272:             continue
 273:     if extras:
 274:         output = f"{output}\n[artifacts] " + ", ".join(extras)
 275:     return code, output
 276: 
 277: 
 278: register_test_adapter("unity-batchmode", unity_batchmode_adapter)
 279: register_test_adapter("godot-headless", godot_headless_adapter)
 280: register_test_adapter("playwright", playwright_adapter)
 281: 
 282: 
 283: # --------------------------------------------------------------------------- #
 284: # device adapters (adb / hdc)
 285: # --------------------------------------------------------------------------- #
 286: #
 287: # Devices are machine-global external state: two threads fixing two bugs on the
 288: # same phone must never interleave.  The lock therefore lives outside any one
 289: # project's ``home`` (default: the system temp dir) and is keyed by serial.
 290: 
 291: HDC_ENV = "HDC_EXE"
 292: ADB_ENV = "ADB_EXE"
 293: DEVICE_LOCK_DIR_ENV = "BUGFIX_DEVICE_LOCK_DIR"
 294: 
 295: _HDC_TOKEN = re.compile(r"^\s*hdc\b", re.I)
 296: _ADB_TOKEN = re.compile(r"^\s*adb\b", re.I)
 297: 
 298: 
 299: #: Probed lock roots per PROGRAMDATA value. The probe writes a file, so it
 300: #: must run once per process: concurrent probes with one fixed name used to
 301: #: delete each other's file and split one device across two lock directories.
 302: #: Values are (root, expiry); expiry is None for a usable root and a short TTL
 303: #: after a failed probe, so a transient failure is retried, not frozen.
 304: _DEVICE_LOCK_ROOTS: dict[str, tuple[Path, float | None]] = {}
 305: _DEVICE_LOCK_ROOTS_GUARD = threading.Lock()
 306: _DEVICE_LOCK_FALLBACK_TTL_S = 60.0
 307: 
 308: 
 309: def _probe_device_lock_root(program_data: str) -> tuple[Path, float | None]:
 310:     """Probe writability once: (root, expiry)."""
 311:     fallback = Path(tempfile.gettempdir()) / "bugfix-device-locks"
 312:     if not program_data:
 313:         return fallback, None
 314:     candidate = Path(program_data) / "bugfix-loop" / "device-locks"
 315:     created_here = False
 316:     probe = candidate / f".probe-{os.getpid()}-{uuid.uuid4().hex}"
 317:     try:
 318:         try:
 319:             candidate.mkdir(parents=True)
 320:             created_here = True
 321:         except FileExistsError:
 322:             pass  # another process/thread created it: never ours to remove
 323:         probe.write_text("", encoding="utf-8")
 324:         return candidate, None  # writable: use it for the rest of the process
 325:     except OSError:
 326:         # Do not freeze a transient failure: retry after a short TTL.
 327:         return fallback, time.monotonic() + _DEVICE_LOCK_FALLBACK_TTL_S
 328:     finally:
 329:         # The probe may fail to delete once (antivirus, indexer): retry before
 330:         # giving up, so a failed probe leaves no file behind (rev28 M1).
 331:         for _ in range(2):
 332:             try:
 333:                 probe.unlink()
 334:                 break
 335:             except OSError:
 336:                 continue
 337:         if created_here:
 338:             try:
 339:                 candidate.rmdir()  # only succeeds when still empty
 340:             except OSError:
 341:                 pass
 342: 
 343: 
 344: def _device_lock_root() -> Path:
 345:     """Machine-global lock directory (probed at most once per TTL)."""
 346:     override = os.environ.get(DEVICE_LOCK_DIR_ENV, "").strip()
 347:     if override:
 348:         return Path(override)  # never cached: tests and users switch it freely
 349:     program_data = os.environ.get("PROGRAMDATA", "").strip()
 350:     now = time.monotonic()
 351:     with _DEVICE_LOCK_ROOTS_GUARD:
 352:         cached = _DEVICE_LOCK_ROOTS.get(program_data)
 353:         if cached is not None:
 354:             root, expiry = cached
 355:             if expiry is None or now < expiry:
 356:                 return root
 357:         root, expiry = _probe_device_lock_root(program_data)
 358:         _DEVICE_LOCK_ROOTS[program_data] = (root, expiry)
 359:         return root
 360: 
 361: 
 362: def device_lock_path(serial: str) -> Path:
 363:     """Machine-global lock file for one device serial."""
 364:     digest = hashlib.sha256(serial.encode("utf-8")).hexdigest()[:16]
 365:     return _device_lock_root() / f"device-{digest}.lock"
 366: 
 367: 
 368: def _device_lock(serial: str, timeout: float):
 369:     # Lazy import: runner imports the graph, which imports this module.
 370:     from .runner import file_lock
 371: 
 372:     return file_lock(device_lock_path(serial), timeout=timeout)
 373: 
 374: 
 375: def _device_serial(command: str) -> str | None:
 376:     """Serial from the *top-level* ``-s``/``-t`` selector.
 377: 
 378:     Only leading options are scanned: ``adb shell "echo -s ghost"`` must not
 379:     be read as selecting ``ghost``.
 380:     """
 381:     try:
 382:         tokens = shlex.split(command)
 383:     except ValueError:
 384:         tokens = command.split()
 385:     index = 1  # token 0 is the executable
 386:     while index < len(tokens):
 387:         token = tokens[index]
 388:         if not token.startswith("-"):
 389:             break  # subcommand reached: everything after it is payload
 390:         if token in ("-s", "-t"):
 391:             return tokens[index + 1] if index + 1 < len(tokens) else None
 392:         if token.startswith(("-s", "-t")) and len(token) > 2:
 393:             return token[2:]
 394:         # Other options may take a value (e.g. adb -H host -P port).
 395:         if index + 1 < len(tokens) and not tokens[index + 1].startswith("-"):
 396:             index += 2
 397:         else:
 398:             index += 1
 399:     return None
 400: 
 401: 
 402: def _online_devices(tool: str, output: str) -> set[str]:
 403:     """Serials that are actually usable (adb: state ``device`` only)."""
 404:     online: set[str] = set()
 405:     for line in output.splitlines():
 406:         line = line.strip()
 407:         if not line or line == "[Empty]" or line.lower().startswith("list of devices"):
 408:             continue
 409:         if tool == "adb":
 410:             parts = line.split("\t")
 411:             if len(parts) >= 2 and parts[1].strip() == "device":
 412:                 online.add(parts[0].strip())
 413:             continue
 414:         online.add(line.split()[0])
 415:     return online
 416: 
 417: 
 418: def _device_adapter(
 419:     cmd: str,
 420:     *,
 421:     cwd: str,
 422:     timeout: int,
 423:     max_output: int | None,
 424:     env_name: str,
 425:     tool: str,
 426:     token: re.Pattern,
 427:     list_args: str,
 428:     serial_flag: str,
 429: ):
 430:     executable = _resolve_tool(env_name, tool, hint=f"{tool} executable not found")
 431:     # Parse the selector from the *task's* command: after the rewrite the
 432:     # leading token may be a multi-token executable override.
 433:     serial = _device_serial(cmd)
 434:     command = _rewrite_leading(cmd.strip() or tool, token, executable)
 435:     list_cmd = f"{_quote_executable(executable)} {list_args}"
 436:     list_code, targets = run_cmd(list_cmd, cwd=cwd, timeout=min(timeout, 60))
 437:     if list_code != 0:
 438:         return list_code, f"{tool}: cannot list devices (exit {list_code}):\n{targets}"
 439:     online = _online_devices(tool, targets)
 440:     if serial is None:
 441:         if len(online) != 1:
 442:             return 1, (
 443:                 f"{tool}: cannot pick a device implicitly "
 444:                 f"({len(online)} online: {sorted(online)}); "
 445:                 f"pass {serial_flag} <serial> in the command"
 446:             )
 447:         serial = next(iter(online))
 448:     elif serial not in online:
 449:         return 1, (
 450:             f"{tool}: device {serial!r} is not online "
 451:             f"(offline/unauthorized devices are refused); "
 452:             f"online={sorted(online)}\n{targets}"
 453:         )
 454:     with _device_lock(serial, timeout):
 455:         return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
 456: 
 457: 
 458: def hdc_adapter(
 459:     cmd: str,
 460:     *,
 461:     cwd: str,
 462:     timeout: int = DEFAULT_TIMEOUT,
 463:     max_output: int | None = 20_000,
 464: ):
 465:     """Run a HarmonyOS command with a per-device lock (``hdc -t <serial>``)."""
 466:     return _device_adapter(
 467:         cmd,
 468:         cwd=cwd,
 469:         timeout=timeout,
 470:         max_output=max_output,
 471:         env_name=HDC_ENV,
 472:         tool="hdc",
 473:         token=_HDC_TOKEN,
 474:         list_args="list targets",
 475:         serial_flag="-t",
 476:     )
 477: 
 478: 
 479: def adb_adapter(
 480:     cmd: str,
 481:     *,
 482:     cwd: str,
 483:     timeout: int = DEFAULT_TIMEOUT,
 484:     max_output: int | None = 20_000,
 485: ):
 486:     """Run an Android command with a per-device lock (``adb -s <serial>``)."""
 487:     return _device_adapter(
 488:         cmd,
 489:         cwd=cwd,
 490:         timeout=timeout,
 491:         max_output=max_output,
 492:         env_name=ADB_ENV,
 493:         tool="adb",
 494:         token=_ADB_TOKEN,
 495:         list_args="devices",
 496:         serial_flag="-s",
 497:     )
 498: 
 499: 
 500: register_test_adapter("hdc", hdc_adapter)
 501: register_test_adapter("adb", adb_adapter)
 502: 
 503: __all__ = [
 504:     "TestAdapter",
 505:     "adb_adapter",
 506:     "adapter_names",
 507:     "device_lock_path",
 508:     "find_unity",
 509:     "get_test_adapter",
 510:     "godot_headless_adapter",
 511:     "hdc_adapter",
 512:     "playwright_adapter",
 513:     "register_test_adapter",
 514:     "run_shell_adapter",
 515:     "unity_batchmode_adapter",
 516: ]

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n \"ReadReport|Start\\(\\)|uloop-probe|run_batch|archive_artifact|def run_cmd\" src tests docs acceptance; rg -n \"async|report|Result|control-play-mode|focus-window|version\" src/bugfix_loop/uloop.py tests/fake_uloop.py tests/test_uloop.py src/bugfix_loop/probe.py" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 176ms:
tests\test_uloop.py:142:                uloop, "archive_artifact", side_effect=OSError("disk full")
tests\test_tool_agent.py:136:        adapter = BrokenStart()
src\bugfix_loop\uloop_probe.py:3:Unlike every other test adapter, ``uloop-probe`` is *never* used inside
src\bugfix_loop\uloop_probe.py:50:    ``FooProbe.Start()``).  For asynchronous ``Start()`` probes the adapter
src\bugfix_loop\uloop_probe.py:51:    waits and calls ``ReadReport()`` until a verdict appears.  A missing or
src\bugfix_loop\uloop_probe.py:63:            "Unity editor is not ready for uloop-probe "
src\bugfix_loop\uloop_probe.py:83:            # Async probe: poll ReadReport() until a verdict line appears.
src\bugfix_loop\uloop_probe.py:88:                report = client.run("execute-dynamic-code", "ReadReport()")
src\bugfix_loop\uloop_probe.py:114:register_test_adapter("uloop-probe", uloop_probe_adapter)
src\bugfix_loop\uloop.py:23:from .tools import archive_artifact
src\bugfix_loop\uloop.py:177:            archive_artifact(
src\bugfix_loop\cli.py:16:from .batch import BatchMatrix, export_task, run_batch
src\bugfix_loop\cli.py:141:            result = run_batch(matrix, out_dir=out)
src\bugfix_loop\tools.py:13:- ``archive_artifact`` is this project's artifact archiver.
src\bugfix_loop\tools.py:80:def run_cmd(
src\bugfix_loop\tools.py:213:def archive_artifact(
src\bugfix_loop\nodes.py:20:    archive_artifact,
src\bugfix_loop\nodes.py:405:            archive_artifact(artifacts_dir, name, data, kind=kind, source=source)
src\bugfix_loop\batch.py:18:from .tools import DEFAULT_TIMEOUT, archive_artifact
src\bugfix_loop\batch.py:133:def run_batch(
src\bugfix_loop\batch.py:175:        artifact = archive_artifact(out, f"{entry.id}.log", row["output"])
src\bugfix_loop\adapters.py:44:    "uloop-probe": "bugfix_loop.uloop_probe",
tests\test_batch.py:1:"""#32: read-only batch matrix and uloop-probe adapter."""
tests\test_batch.py:36:    def test_run_batch_results_and_evidence(self):
tests\test_batch.py:50:            result = batch_mod.run_batch(matrix, out_dir=out)
tests\test_batch.py:67:            result = batch_mod.run_batch(matrix, out_dir=Path(tmp) / "out")
tests\test_batch.py:83:            result = batch_mod.run_batch(matrix, out_dir=out)
tests\test_batch.py:102:                    "adapter": "uloop-probe",
tests\test_batch.py:111:        self.assertNotIn("adapter", task)  # uloop-probe must not enter verify's sandbox
tests\test_batch.py:112:        self.assertIn("uloop-probe", task["bug"])
tests\test_batch.py:138:            if code == "ReadReport()" and self.reports:
tests\test_batch.py:173:            "FooProbe.Start()",
tests\test_batch.py:181:        self.assertTrue(any("ReadReport()" in call for call in client.calls))
acceptance\24-batch\README.md:21:- [x] `uloop-probe` adapter闂佹寧绋掗懝楣冨箖閹炬剚娼?`Run()`/閻庢鍠栭崐褰掝敆?`Start()`+`ReadReport()`闂?`[Tag] FAIL` 闂佸憡甯囬崐妤冣偓娑掓櫊婵″瓨鎷呴搹瑙勩仢闁哄鐗婇崹闈涒枍閹烘瀚夋い蹇撳绾惧鏌￠崟顐ｆ崳闁炽儲锕㈤獮搴ㄥΨ閳哄倹娅撻梺鎸庣☉閻楀繘鈥栭崶鈺冩／?fake client 婵°倗濮撮惌渚€鎯佹径鎰櫖?acceptance\24-batch\README.md:25:- `uloop-probe` 婵炲濮撮幊鎰板极閵堝棛顩查幖娣€楅悰鎾绘煙?闁荤姴娲ら敃銉╁蓟閸ヮ剚鏅悘鐐跺亹閻熸繈寮堕埡鍌溾槈闁?`verify` 闂佹眹鍔岀€氭澘鈻撹缁鎷犻幓鎺濇闂佸搫鐗滈崜娑氣偓娑掓櫇缁辨帡鎳楅婊勵潔闂佸搫瀚崙鐣屾鏉堚斁鍋撻悽闈涘付闁?task.json 闂佸搫鍟﹢鍦娴煎瓨鍤婃い蹇撳琚熼梺鍛婎焽缁垳鏁埀顒勬偣?adapter 濡ょ姷鍋涢悥鐓庮瀶椤旂偓鏆滈柨鏇楀亾閻㈩垼鍋婂畷銊╁箣閹烘挸袘闁荤姴娲ら悺銊ノｉ幋锕€违?tests/test_uloop.py:113:        self.assertTrue(any("control-play-mode --action Step" in call for call in executed))
src/bugfix_loop/uloop.py:89:                f"uloop {' '.join(str(arg) for arg in args)} reported failure: "
src/bugfix_loop/uloop.py:194:        self.client.run("control-play-mode", "--action", "Step")
src/bugfix_loop/uloop.py:201:        text = str(data.get("Result") or "")[: self.MAX_STACK_CHARS]
src/bugfix_loop/probe.py:9:- the versioned dump schema (:func:`make_dump` / :func:`validate_dump`),
src/bugfix_loop/probe.py:174:    """Build a versioned dump.
src/bugfix_loop/probe.py:179:          "schema_version": 1,
src/bugfix_loop/probe.py:191:        "schema_version": DUMP_SCHEMA_VERSION,
src/bugfix_loop/probe.py:214:    "schema_version": int,
src/bugfix_loop/probe.py:251:    if dump["schema_version"] != DUMP_SCHEMA_VERSION:
src/bugfix_loop/probe.py:253:            f"unsupported debug dump schema_version: {dump['schema_version']} "
src/bugfix_loop/probe.py:690:        launch = {"version": "0.2.0", "configurations": []}
src/bugfix_loop/probe.py:704:        tasks = {"version": "2.0.0", "tasks": []}
tests/fake_uloop.py:33:elif command == "control-play-mode":
tests/fake_uloop.py:46:    print(json.dumps({"Success": True, "Result": result}))

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/uloop.py'; "'$a=Get-Content -LiteralPath $p; for($i=1;$i -le 120;$i++){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md'; Get-Content -LiteralPath "'$p -Raw' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/cli.py'; "'$a=Get-Content -LiteralPath $p; for($i=1;$i -le 175;$i++){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$p='"'src/bugfix_loop/tools.py'; "'$a=Get-Content -LiteralPath $p; for($i=70;$i -le 125;$i++){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] }; for($i=205;$i -le 260;$i++){ '"'{0,4}: {1}' -f "'$i,$a[$i-1] }' in E:\_Proj\LangGraphProj\bugfix-loop


 succeeded in 178ms:
   1: """Command line interface for bugfix-loop.
   2: 
   3: Output contract for other agents (濞戞挸顦甸弫?: JSON on stdout with ``indent=2``,
   4: errors on stderr with exit code 1, thread state under
   5: ``<home>/.bugfix-loop/threads/<thread_id>/state.json``.
   6: """
   7: 
   8: from __future__ import annotations
   9: 
  10: import argparse
  11: import json
  12: import sys
  13: from pathlib import Path
  14: 
  15: from . import __version__, runtime
  16: from .batch import BatchMatrix, export_task, run_batch
  17: from .runner import apply as apply_thread
  18: from .runner import inspect as inspect_thread
  19: from .runner import resume as resume_thread
  20: from .runner import run_task, validate_thread_id
  21: 
  22: 
  23: class Parser(argparse.ArgumentParser):
  24:     """ArgumentParser that exits 1 (not argparse's 2) on usage errors."""
  25: 
  26:     def error(self, message):
  27:         self.print_usage(sys.stderr)
  28:         print(f"{self.prog}: error: {message}", file=sys.stderr)
  29:         raise SystemExit(1)
  30: 
  31: 
  32: def _thread_id(value: str) -> str:
  33:     try:
  34:         return validate_thread_id(value)
  35:     except ValueError as exc:
  36:         raise argparse.ArgumentTypeError(str(exc)) from exc
  37: 
  38: 
  39: def _emit(payload: dict, out: str | None = None) -> None:
  40:     text = json.dumps(payload, ensure_ascii=False, indent=2)
  41:     if out:  # write first: a failing --out must not print a success-looking JSON
  42:         Path(out).write_text(text + "\n", encoding="utf-8")
  43:     print(text)
  44: 
  45: 
  46: def build_parser() -> argparse.ArgumentParser:
  47:     parser = Parser(
  48:         prog="bugfix-loop",
  49:         description="LangGraph bug-fix loop with a zero-dependency fallback engine.",
  50:     )
  51:     parser.add_argument(
  52:         "--home",
  53:         default=".",
  54:         help="directory holding .bugfix-loop/threads (default: current directory)",
  55:     )
  56:     parser.add_argument("--version", action="version", version=f"bugfix-loop {__version__}")
  57: 
  58:     sub = parser.add_subparsers(dest="command", required=True)
  59: 
  60:     run = sub.add_parser("run", help="run a task file")
  61:     run.add_argument("--task", required=True, metavar="PATH", help="task JSON file")
  62:     run.add_argument("--thread-id", type=_thread_id, help="explicit thread id (default: generated)")
  63:     run.add_argument("--auto-approve", action="store_true", help="skip the human gate")
  64:     run.add_argument("--max-attempts", type=int, help="override task max_attempts")
  65:     run.add_argument("--out", metavar="FILE", help="also write the result JSON here")
  66: 
  67:     resume = sub.add_parser("resume", help="approve or reject a gated thread")
  68:     resume.add_argument("thread_id", type=_thread_id)
  69:     decision = resume.add_mutually_exclusive_group(required=True)
  70:     decision.add_argument("--approve", action="store_true", help="accept the patch")
  71:     decision.add_argument("--reject", metavar="REASON", help="send the loop back for rework")
  72: 
  73:     inspect = sub.add_parser("inspect", help="show a thread summary")
  74:     inspect.add_argument("thread_id", type=_thread_id)
  75: 
  76:     apply_cmd = sub.add_parser(
  77:         "apply", help="preview / write / revert an approved thread's patch"
  78:     )
  79:     apply_cmd.add_argument("thread_id", type=_thread_id)
  80:     apply_mode = apply_cmd.add_mutually_exclusive_group()
  81:     apply_mode.add_argument(
  82:         "--write", action="store_true", help="write the patch into the repo (needs allow_write)"
  83:     )
  84:     apply_mode.add_argument(
  85:         "--revert", action="store_true", help="restore the repo from the backup manifest"
  86:     )
  87: 
  88:     batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
  89:     batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
  90:     batch.add_argument("--out", metavar="DIR", help="output directory (default: <home>/.bugfix-loop/batches/<batch_id>)")
  91: 
  92:     batch_export = sub.add_parser(
  93:         "batch-export", help="export one batch entry as a bugfix-loop run task.json"
  94:     )
  95:     batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
  96:     batch_export.add_argument("--entry", required=True, help="entry id")
  97:     batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
  98: 
  99:     sub.add_parser("engine", help="print the active graph engine")
 100: 
 101:     return parser
 102: 
 103: 
 104: def main(argv=None) -> int:
 105:     parser = build_parser()
 106:     args = parser.parse_args(argv)
 107:     exit_code = 0
 108:     try:
 109:         if args.command == "run":
 110:             if args.max_attempts is not None and args.max_attempts < 1:
 111:                 raise ValueError("--max-attempts must be >= 1")
 112:             result = run_task(
 113:                 args.task,
 114:                 home=args.home,
 115:                 thread_id=args.thread_id,
 116:                 auto_approve=args.auto_approve,
 117:                 max_attempts=args.max_attempts,
 118:             )
 119:             _emit(result, args.out)
 120:         elif args.command == "resume":
 121:             result = resume_thread(
 122:                 args.thread_id,
 123:                 approved=bool(args.approve),
 124:                 reason=args.reject or "",
 125:                 home=args.home,
 126:             )
 127:             _emit(result)
 128:         elif args.command == "inspect":
 129:             _emit(inspect_thread(args.thread_id, home=args.home))
 130:         elif args.command == "apply":
 131:             result = apply_thread(
 132:                 args.thread_id,
 133:                 home=args.home,
 134:                 dry_run=not (args.write or args.revert),
 135:                 revert=args.revert,
 136:             )
 137:             _emit(result)
 138:         elif args.command == "batch":
 139:             matrix = BatchMatrix.from_file(args.matrix)
 140:             out = Path(args.out) if args.out else Path(args.home) / ".bugfix-loop" / "batches" / matrix.batch_id
 141:             result = run_batch(matrix, out_dir=out)
 142:             _emit(result)
 143:             exit_code = result["exit_code"]
 144:         elif args.command == "batch-export":
 145:             data = json.loads(Path(args.result).read_text(encoding="utf-8"))
 146:             task = export_task(data, args.entry, out_path=args.out)
 147:             _emit({"task": str(Path(args.out)), "task_id": task["task_id"]})
 148:         elif args.command == "engine":
 149:             _emit({"engine": runtime.resolve_engine()})
 150:     except (OSError, ValueError, RuntimeError, KeyError) as exc:
 151:         print(f"bugfix-loop: error: {exc}", file=sys.stderr)
 152:         return 1
 153:     except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
 154:         print(f"bugfix-loop: error: {exc}", file=sys.stderr)
 155:         return 1
 156:     return exit_code
 157: 
 158: 
 159: 
 160: 
 161: 
 162: 
 163: 
 164: 
 165: 
 166: 
 167: 
 168: 
 169: 
 170: 
 171: 
 172: 
 173: 
 174: 
 175: 

 succeeded in 188ms:
  70: 
  71: #: Always excluded from the verification sandbox, regardless of the project.
  72: _DEFAULT_SANDBOX_IGNORES = (".git", ".bugfix-loop", "__pycache__", "*.pyc")
  73: 
  74: #: Binary suffixes the grepper skips.
  75: _BINARY_SUFFIXES = frozenset(
  76:     {".png", ".jpg", ".jpeg", ".gif", ".webp", ".fbx", ".wav", ".mp3", ".zip"}
  77: )
  78: 
  79: 
  80: def run_cmd(
  81:     cmd: str,
  82:     cwd: str | None = None,
  83:     timeout: int = DEFAULT_TIMEOUT,
  84:     input_text: str | None = None,
  85:     max_output: int | None = 20_000,
  86: ) -> tuple[int, str]:
  87:     """Run a shell command, returning (exit_code, combined_output).
  88: 
  89:     Thin wrapper over ``loop_graph_core.toolkit.process.run_cmd``;
  90:     ``input_text`` is fed to the command on stdin (used to pipe a patch into
  91:     ``patch`` / ``git apply``).  ``max_output`` is the local extension: it
  92:     keeps the tail of the output, and ``None`` (or a cap above the upstream
  93:     ``MAX_OUTPUT``) needs the uncapped local call below.
  94:     """
  95:     if max_output is not None and 0 < max_output <= _process.MAX_OUTPUT:
  96:         code, output = _process.run_cmd(
  97:             cmd, cwd=cwd, timeout=timeout, input_text=input_text
  98:         )
  99:         return code, output[-max_output:]
 100:     code, output = _run_cmd_full(cmd, cwd=cwd, timeout=timeout, input_text=input_text)
 101:     if max_output is not None:
 102:         output = output[-max_output:] if max_output else output
 103:     return code, output
 104: 
 105: 
 106: def _run_cmd_full(
 107:     cmd: str,
 108:     cwd: str | None = None,
 109:     timeout: int = DEFAULT_TIMEOUT,
 110:     input_text: str | None = None,
 111: ) -> tuple[int, str]:
 112:     """Uncapped ``run_cmd`` (the upstream helper always truncates at 20k)."""
 113:     try:
 114:         proc = subprocess.run(
 115:             cmd,
 116:             shell=True,
 117:             cwd=cwd,
 118:             capture_output=True,
 119:             input=input_text,
 120:             text=True,
 121:             timeout=timeout,
 122:             encoding="utf-8",
 123:             errors="replace",
 124:         )
 125:         return proc.returncode, (proc.stdout or "") + (proc.stderr or "")
 205:             name
 206:             for name in names
 207:             if _matches_ignore((rel_parent / name).as_posix(), patterns)
 208:         }
 209: 
 210:     return _ignore
 211: 
 212: 
 213: def archive_artifact(
 214:     artifacts_dir: str | Path,
 215:     name: str,
 216:     data,
 217:     *,
 218:     kind: str = "file",
 219:     source: str = "",
 220: ) -> dict:
 221:     """Write one artifact under ``<artifacts_dir>/artifacts/`` and describe it.
 222: 
 223:     ``data`` is ``bytes`` or ``str`` (UTF-8).  Colliding names get a numeric
 224:     suffix, so repeated archives never overwrite each other.  The returned
 225:     manifest entry is ``{"path", "kind", "size", "source"}``.
 226:     """
 227:     base = Path(artifacts_dir) / "artifacts"
 228:     base.mkdir(parents=True, exist_ok=True)
 229:     safe = re.sub(r"[^A-Za-z0-9._-]+", "-", Path(name).name) or "artifact"
 230:     target = base / safe
 231:     counter = 1
 232:     while target.exists():
 233:         counter += 1
 234:         target = base / f"{Path(safe).stem}-{counter}{Path(safe).suffix}"
 235:     if isinstance(data, str):
 236:         data = data.encode("utf-8")
 237:     target.write_bytes(data)
 238:     return {"path": str(target), "kind": kind, "size": len(data), "source": source}
 239: 
 240: 
 241: def grep_repo(root: str, pattern: str, limit: int = 40) -> list[dict]:
 242:     """Case-insensitive regex search across text files under ``root``.
 243: 
 244:     ``SKIP_DIRS``闁挎稑鐗嗘慨鐐寸▔婵犲啯鎷卞銈呮贡濞蹭即鎯?state / 闁惧繑纰嶇€氭瑩鎮抽姘兼殧 / 闁哄瀚紓鎾寸瑜忔晶鍧楁儎椤旇偐绉块柨娑橆槷缁楀本銇勯崷顓熺獥闁?
 245:     ``.bugfixignore`` globs 闂侇喗鍨濈槐鎵偖椤愶缚绱ラ悗鐟扮墑閳?
 246:     Kept local: the upstream grep only accepts directory names to skip, while
 247:     ``.bugfixignore`` patterns are repo-relative globs that must apply during
 248:     the walk to keep the exact order/limit contract.
 249:     """
 250:     try:
 251:         rx = re.compile(pattern, re.IGNORECASE)
 252:     except re.error:
 253:         rx = re.compile(re.escape(pattern), re.IGNORECASE)
 254:     hits: list[dict] = []
 255:     base = Path(root)
 256:     base_resolved = base.resolve()
 257:     ignores = load_bugfixignore(base)
 258:     for path in base.rglob("*"):
 259:         if len(hits) >= limit:
 260:             break

codex
VERDICT: no-go

## MUST_FIX

- `[batch.py:160](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:160>)` (160闁?67) executes each command in `repo`闁炽儲鐛?working directory through the selected adapter. The shell adapter uses `shell=True`; a matrix command can write files or run `git apply`, so the no-write guarantee is not enforced. Also, `[cli.py:140](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/cli.py:140>)` defaults output under `--home`, which itself defaults to `.`, and `[batch.py:141](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:141>)` plus 175闁?89 writes artifacts and reports there. **闁告帇鍊栧畵渚€鏁?* 閻庨潧婀卞ú浼村冀閸ワ妇娉㈤幖瀛樻尰婢х晫鎮扮仦鑺ュ創闁告劖鐟ラ崣鍡涘川閹存帗濮㈤柣銊ュ閻撯晠姊奸棃娑欏€甸柨娑樼灱濞蹭即寮介崶锔炬尝閹煎瓨鎸诲Λ銈夊棘閸ワ附顐介柛娆惷€垫煡鏁嶅☉銏㈠笡閻犱降鍊涚欢顓㈠礄閸濆嫭瀚查柟绋挎搐閻ｉ箖宕氭０浣烘尝閹煎瓨鎸搁崬鎾儍閸曨喚缈婚柛鎴ｆ〃缁″啯绋夊鍫濆幋闁衡偓閻熸澘袟闁烩晩鍠楅悥锝嗙閹惧磭姘ㄩ柕?- `[uloop_probe.py:66](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/uloop_probe.py:66>)` (66闁?3) catches and ignores `UloopError` from `version` and `focus-window`. If either preflight command fails and the probe later passes, the environmental failure is hidden. **闁告帇鍊栧畵渚€鏁?* fake client 閻犱讲鏅欓幑銏＄▔閳?preflight 闁?`UloopError` 闁哄啳顔愮槐婵堟嫚閵夛箑顥楁繛鍡節閵嗗秷绠涢崨娣偓蹇涘及?FAIL闁挎稑濂旂粭澶愭嚄閻ｅ本鍩涚紓渚囧幗婵?PASS闁?- `[uloop_probe.py:75](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/uloop_probe.py:75>)` (75闁?9) starts the `try/finally` after `Play`. If the Play command errors after changing editor state, `Stop` is never called. **闁告帇鍊栧畵渚€鏁?* fake client 闁?Play 閻犲鍟伴弫銈嗙▔椤撶偛甯ラ弶鈺傜☉閸?Play 闁绘鍩栭埀顑跨閸熲偓闁硅埖鐩弫濠囧籍鐠佸湱绀夊ù鐘茬Х閸忔鎲撮崒姘辨闁?Stop 閻犲鍟伴弫銈夊Υ?- `[uloop_probe.py:92](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/uloop_probe.py:92>)` breaks on the first verdict from `ReadReport()`. A partial report containing PASS can therefore return success before a later report contains FAIL. **闁告帇鍊栧畵渚€鏁?* fake client 濞撴碍绻冮鍏兼交閺傛寧绀€ `[Tag] PASS`闁靛棔姊梉Tag] FAIL` 闁哄啳顔愮槐婕歞apter 缂備綀鍛暰閺夌儐鍠涢妤呯嵁閹壆绠查柛銉у仱濞碱亪姊跨拋鍦耿闂傚洠鍋撻悷鏇氱劍濠€渚€寮版惔锝傗偓姗€鎯冮崟顒€袚闁告稑锕ら悾顒勫箣閹邦厽钂嬪ù鐘侯啇缁辨繃绋夊鍫濆幋闁硅泛锕々濠氬级?verdict 鐟滅増鎸风紞鏃傗偓鐟版湰閸ㄦ岸濡?
## OPTIONAL

- `[batch.py:57](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:57>)` only checks that `batch_id` is nonempty, but `[cli.py:140](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/cli.py:140>)` uses it as a path segment. Reject separators and `..` so a matrix cannot redirect the default output directory.

## NOTES

- Matrix validation, explicit SKIP handling, exit-code calculation, and omission of the live-editor `adapter` field in exported tasks look consistent with the stated criteria.
- I did not rerun tests; the 321-test baseline is from the supplied report.
- The worktree also contains an unlisted untracked file: `docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md`.
tokens used
52,761
VERDICT: no-go

## MUST_FIX

- `[batch.py:160](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:160>)` (160闁?67) executes each command in `repo`闁炽儲鐛?working directory through the selected adapter. The shell adapter uses `shell=True`; a matrix command can write files or run `git apply`, so the no-write guarantee is not enforced. Also, `[cli.py:140](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/cli.py:140>)` defaults output under `--home`, which itself defaults to `.`, and `[batch.py:141](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:141>)` plus 175闁?89 writes artifacts and reports there. **闁告帇鍊栧畵渚€鏁?* 閻庨潧婀卞ú浼村冀閸ワ妇娉㈤幖瀛樻尰婢х晫鎮扮仦鑺ュ創闁告劖鐟ラ崣鍡涘川閹存帗濮㈤柣銊ュ閻撯晠姊奸棃娑欏€甸柨娑樼灱濞蹭即寮介崶锔炬尝閹煎瓨鎸诲Λ銈夊棘閸ワ附顐介柛娆惷€垫煡鏁嶅☉銏㈠笡閻犱降鍊涚欢顓㈠礄閸濆嫭瀚查柟绋挎搐閻ｉ箖宕氭０浣烘尝閹煎瓨鎸搁崬鎾儍閸曨喚缈婚柛鎴ｆ〃缁″啯绋夊鍫濆幋闁衡偓閻熸澘袟闁烩晩鍠楅悥锝嗙閹惧磭姘ㄩ柕?- `[uloop_probe.py:66](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/uloop_probe.py:66>)` (66闁?3) catches and ignores `UloopError` from `version` and `focus-window`. If either preflight command fails and the probe later passes, the environmental failure is hidden. **闁告帇鍊栧畵渚€鏁?* fake client 閻犱讲鏅欓幑銏＄▔閳?preflight 闁?`UloopError` 闁哄啳顔愮槐婵堟嫚閵夛箑顥楁繛鍡節閵嗗秷绠涢崨娣偓蹇涘及?FAIL闁挎稑濂旂粭澶愭嚄閻ｅ本鍩涚紓渚囧幗婵?PASS闁?- `[uloop_probe.py:75](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/uloop_probe.py:75>)` (75闁?9) starts the `try/finally` after `Play`. If the Play command errors after changing editor state, `Stop` is never called. **闁告帇鍊栧畵渚€鏁?* fake client 闁?Play 閻犲鍟伴弫銈嗙▔椤撶偛甯ラ弶鈺傜☉閸?Play 闁绘鍩栭埀顑跨閸熲偓闁硅埖鐩弫濠囧籍鐠佸湱绀夊ù鐘茬Х閸忔鎲撮崒姘辨闁?Stop 閻犲鍟伴弫銈夊Υ?- `[uloop_probe.py:92](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/uloop_probe.py:92>)` breaks on the first verdict from `ReadReport()`. A partial report containing PASS can therefore return success before a later report contains FAIL. **闁告帇鍊栧畵渚€鏁?* fake client 濞撴碍绻冮鍏兼交閺傛寧绀€ `[Tag] PASS`闁靛棔姊梉Tag] FAIL` 闁哄啳顔愮槐婕歞apter 缂備綀鍛暰閺夌儐鍠涢妤呯嵁閹壆绠查柛銉у仱濞碱亪姊跨拋鍦耿闂傚洠鍋撻悷鏇氱劍濠€渚€寮版惔锝傗偓姗€鎯冮崟顒€袚闁告稑锕ら悾顒勫箣閹邦厽钂嬪ù鐘侯啇缁辨繃绋夊鍫濆幋闁硅泛锕々濠氬级?verdict 鐟滅増鎸风紞鏃傗偓鐟版湰閸ㄦ岸濡?
## OPTIONAL

- `[batch.py:57](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:57>)` only checks that `batch_id` is nonempty, but `[cli.py:140](</E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/cli.py:140>)` uses it as a path segment. Reject separators and `..` so a matrix cannot redirect the default output directory.

## NOTES

- Matrix validation, explicit SKIP handling, exit-code calculation, and omission of the live-editor `adapter` field in exported tasks look consistent with the stated criteria.
- I did not rerun tests; the 321-test baseline is from the supplied report.
- The worktree also contains an unlisted untracked file: `docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md`.
OpenAI Codex v0.179.0
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: max
reasoning summaries: none
session id: 01a2bc67-0c4f-7fb0-9924-d54b9558af16
--------
user
缂佹鍓欏ú鎾诲础娴ｉ瀹夐弶鐑嗗枛閻ｉ箖宕ラ幋婵愭Щ閻庡厜妲勭槐妾檈v45闁挎稑顧€缁变即宕ｉ鍫㈠矗閻?rev44 闁?M1-M4 濞?OPTIONAL 闁哄嫷鍨伴幆渚€宕楅幎鑺ワ紨闁靛棗鍊诲ú鍧楀箳閵夘煈鍤㈢€规悶鍎扮紞鏃堝礌閹巻鍋?濞ｅ浂鍠栭ˇ鏌ユ晬?- M1闁挎稑鐗嗚ぐ褏鎷犵拋宕囩閻犲洣绶ょ槐姘舵晬濮濇竵tch.run_batch 濮掓稒顭堥濠氭偨?repo_sandbox(repo) 闂傚懏姊婚‖鍥礈椤栨稒鎷遍柟绗涘棭鏀介柟纰樺亾闁哄牆顦靛?live adapter闁挎稒鍖桰VE_ADAPTERS={"uloop-probe"} 闁归潧绉垫晶锕傛儑閻旈鏉藉銈呮贡濞蹭即鏁嶅☉婊呯炕闁告垼娅ｅú鎷屻亹閺団剝鍎伴柛?repo 闁告劕鎳庨崹?ValueError闁挎稒淇滾I 濮掓稒顭堥缁樻綇閹惧啿姣夐柡鈧柅娑滅 tempfile.gettempdir()/bugfix-batches/<batch_id>闁靛棗鍊稿ú鏍亹?test_batch_never_writes_inside_the_target_repo闁挎稑鐗嗛幆鍫ュ礃濞嗗繐寮?闁告帞濞€濞呭酣宕ㄩ幋鎺撳Б闁告艾娴峰ú浼村冀閸ワ妇娉㈤煫鍥跺亞閸欏孩绋夊鍛秮 + 閺夊牊鎸搁崵顓㈠捶閵娿倗娉㈤柛鎰嚀椤箓骞忛幒鐐电闁?- M2闁挎稑娼穜eflight 濞戞挸绉撮幃鍫曟煥濞嗘瑧绀嗛柨娑欘劘loop_probe 闁烩晛鐡ㄧ敮鎾箥瑜戦、?version / focus-window闁挎稑濂旂粭澶愬礃?try/except闁靛棗鍊稿ú鏍亹?test_preflight_failure_never_becomes_pass闁?- M3闁挎稑婀ay 濠㈡儼绮剧憴锔界?Stop闁挎稑顧€缁辩櫛ompile/Play/execute 闁稿繈鍔屽﹢?try 闁告劕鎷戠槐婕焛nally Stop闁靛棗鍊稿ú鏍亹?test_stop_is_called_when_play_fails闁?- M4闁挎稑鐗嗙槐鎾愁潰閵夆晩娴?verdict 濞戞挸绉甸弫褰掑极濞戝磭绀嗛柨娑欑摂tart() 閺夌儐鍠涢?ReadReport 闁烩晜娼欓崺灞炬交閻愮數鏁?2 閺夌儐鍠楀Λ銈夊棘閻楀牆袚闁告稑锕ラ崹銊ф惥閸涱喗顦ч柨娑樻湰閺佸綊姊块崱妤€寮块梺顔哄妽婵倝宕ㄦ繛搴撳亾閸屾碍绀€鐟?test_async_reports_do_not_stop_on_first_pass闁挎稑婀SS闁愁偅澧疉IL 濞寸姴绉撮崹鐣岀棯椤喚绀嗛柕?- OPTIONAL闁挎稒鐡琣tch_id 闁归攱甯炵划?.. 濞戞挸楠搁崹搴ㄦ⒕閺冨偆鍎婇柕鍡楀€稿ú鏍亹?test_batch_id_rejects_path_separators闁?闁糕晞娅ｉ崵搴ㄦ晬濮濆巸thon 闁稿繈鍔戦崳?326 tests OK闁? skip闁挎稑顧€缁辩泲LI batch exit 1闁挎稑婀SS=1 FAIL=1 SKIP=1闁? 濡炪倗鎳撳搴ㄥ捶?sandbox闁挎稑顧€缁辩渶atch-export exit 0闁?閺夊牊鎸搁崵顓㈡晬濮濆粛RDICT: go | adjust | no-go闁挎稒鑳?-M4 + OPTIONAL 闁?CLOSED/OPEN + 閻犲洣鐒﹀畵渚€濡?

codex
闁瑰瓨鍨崇槐浼存儎鐎涙ê澶嶆俊顐熷亾闁哄被鍎辨导鎰媴濠婂啫闅樺☉鎿冨幘濞堟垹鈧湱鍋熼獮鍥Υ娴ｅ憡绀€鐟滅増甯為弫銈嗙瑹鐎ｎ亝瀚?CLI 闂佹澘绉堕悿鍡涙晬瀹€鍕ㄥ亾閹拌埇鈧秹寮界粙娆惧殸 rev44 闁汇劌瀚敍鎰板及鎼存稈鍋撻崒姘辩Ъ闁告挸绉堕獮鍡樻櫠閸愨晝鍨兼繛澶堝妺鐠愮喖宕ｉ鍥跺殺闁挎稒绋掗崹婊堝礂閸懇鈧鎷嬮妶澶嬮ク闁诡兛娴囬惁澶愬箲椤曞棛绀夐柛鎰Т閸ㄤ粙寮鐐存喛濞存粍鐩悰娆戞嫚娴ｈ棄鍘撮柛锔哄妺缁楀宕樺▎蹇庣矗濞达絾绮岀亸顖炴儍閸曨偄顤呴柟缁樺姃缁楀懘骞嶈椤㈡垿濡?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Location; rg --files -g "*.py" -g "*.toml" -g "*.md" -g "*.json" -g "*.yml" -g "*.yaml" -g "*.txt" | Select-Object -First 300' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 216ms:

Path
----
E:\_Proj\LangGraphProj\bugfix-loop
tests\test_wechat.py
tests\test_verification_integrity.py
tests\test_uloop.py
tests\test_tool_agent.py
tests\test_task_spec.py
tests\test_shared_board.py
tests\test_probe.py
tests\test_patch_apply.py
tests\test_opencode_config.py
tests\test_engine_parity.py
tests\test_cdp.py
tests\test_bugfix_loop.py
tests\test_batch.py
tests\test_adapters.py
tests\fake_unity.py
tests\fake_uloop.py
tests\fake_playwright.py
tests\fake_hdc.py
tests\fake_godot.py
tests\fake_dap_adapter.py
tests\fake_adb.py
src\bugfix_loop\__main__.py
src\bugfix_loop\__init__.py
src\bugfix_loop\wechat.py
src\bugfix_loop\uloop_probe.py
src\bugfix_loop\uloop.py
src\bugfix_loop\tool_agent.py
src\bugfix_loop\tools.py
src\bugfix_loop\task.py
src\bugfix_loop\state.py
src\bugfix_loop\runtime.py
src\bugfix_loop\runner.py
src\bugfix_loop\probe.py
src\bugfix_loop\opencode_config.py
src\bugfix_loop\nodes.py
src\bugfix_loop\llm.py
src\bugfix_loop\graph.py
src\bugfix_loop\dap.py
src\bugfix_loop\cli.py
src\bugfix_loop\cdp.py
src\bugfix_loop\batch.py
src\bugfix_loop\adapters.py
scripts\probe_target.py
scripts\opencode_env.py
scripts\fix_env.py
scripts\bootstrap.py
README.md
pyproject.toml
opencode.json
docs\threeforge-integration.md
docs\adapters.md
opencode-plugin\tsconfig.json
acceptance\README.md
opencode-plugin\package.json
opencode-plugin\docs\design.md
acceptance\24-batch\README.md
acceptance\24-batch\matrix.json
examples\task.example.json
acceptance\19-unity.md
acceptance\21-e2e\tests\test_compute.py
acceptance\21-e2e\task.json
acceptance\13-device\smoke.py
acceptance\13-device\README.md
acceptance\21-e2e\README.md
acceptance\21-e2e\src\compute.py
acceptance\11-godot\task.json
acceptance\11-godot\README.md
acceptance\20-dag\README.md
acceptance\10-web\task.json
acceptance\10-web\README.md
acceptance\10-web\package.json
acceptance\10-web\package-lock.json


exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/uloop_probe.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n \"bugfix-batches|batch-export|batch_id|uloop-probe|uloop_probe|run_batch|ReadReport|Start\\(|Stop\\(\" src tests acceptance README.md pyproject.toml" in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/batch.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short; git diff -- src/bugfix_loop/batch.py src/bugfix_loop/uloop_probe.py src/bugfix_loop/cli.py tests/test_batch.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content tests/test_batch.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 216ms:
"""Read-only uloop probe execution for batch mode (#32).

Unlike every other test adapter, ``uloop-probe`` is *never* used inside
verify's isolated sandbox: it drives the live Unity Editor through uloop and
parses PASS/FAIL verdicts from the probe's Result text.
"""

from __future__ import annotations

import re
import time

from .adapters import register_test_adapter
from .tools import DEFAULT_TIMEOUT

#: One verdict per line: "[Tag] PASS", "[Tag] FAIL", "PASS", "FAIL".
_VERDICT_RE = re.compile(r"^\s*(?:\[[^\]]+\]\s*)?(PASS|FAIL)\b", re.M)


def parse_probe_result(text: str) -> tuple[int, int, int]:
    """Return ``(fail, pass, total)`` counts from probe output."""
    verdicts = _VERDICT_RE.findall(str(text or ""))
    return (
        verdicts.count("FAIL"),
        verdicts.count("PASS"),
        len(verdicts),
    )


def _result_text(data: dict) -> str:
    for key in ("Result", "result", "Output", "output", "Message", "message"):
        value = data.get(key)
        if isinstance(value, str):
            return value
    return ""


def uloop_probe_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
    client_factory=None,
    poll_interval: float = 1.0,
):
    """Run a dynamic-code probe against the live Unity editor (read-only).

    ``cmd`` is the C# expression to execute (e.g. ``FooProbe.Run()`` or
    ``FooProbe.Start()``).  For asynchronous ``Start()`` probes the adapter
    waits and calls ``ReadReport()`` until a verdict appears.  A missing or
    unready editor is a loud ``UloopError``, never a silent skip.
    """
    from .uloop import UloopClient, UloopError

    factory = client_factory or (
        lambda project_path, timeout: UloopClient(project_path=project_path, timeout=timeout)
    )
    client = factory(project_path=cwd or None, timeout=timeout)
    status = client.status()
    if status.get("Ready") is not True:
        raise UloopError(
            "Unity editor is not ready for uloop-probe "
            f"(status={status}); open the project in Unity and enable uloop first"
        )
    client.run("version")
    client.run("focus-window")
    deadline = time.monotonic() + timeout
    texts: list[str] = []
    try:
        client.run("compile", "--force-recompile")
        client.run("control-play-mode", "--action", "Play")
        first = client.run("execute-dynamic-code", cmd)
        texts.append(_result_text(first) or str(first))
        if "Start(" in cmd:
            # Async probe: collect all ReadReport() outputs until idle or
            # deadline; a first PASS must not hide a later FAIL (#32 rev44).
            idle = 0
            saw_report = False
            while time.monotonic() < deadline:
                report = client.run("execute-dynamic-code", "ReadReport()")
                text = _result_text(report) or str(report)
                if text and (not texts or text != texts[-1]):
                    texts.append(text)
                    saw_report = True
                    idle = 0
                else:
                    idle += 1
                    if saw_report and idle >= 2:
                        break
                time.sleep(poll_interval)
        else:
            fail, _passed, total = parse_probe_result("\n".join(texts))
            if total == 0:
                texts.append("no probe verdict found (expected PASS/FAIL lines)")
    finally:
        # Stop Play mode; never kill the Unity process.
        try:
            client.run("control-play-mode", "--action", "Stop")
        except UloopError:
            pass

    output = "\n".join(texts)
    if max_output is not None:
        output = output[-max_output:]
    fail, _passed, total = parse_probe_result(output)
    exit_code = fail if fail else (0 if total else 1)
    return exit_code, output


register_test_adapter("uloop-probe", uloop_probe_adapter)

 succeeded in 194ms:
acceptance\24-batch\README.md:13:.venv\Scripts\bugfix-loop.exe batch-export --result "$env:TEMP\bugfix-batches\offline-matrix\matrix.json" --entry shell-fail --out "$env:TEMP\bugfix-batches\exported.json"
acceptance\24-batch\README.md:22:- [x] `uloop-probe` adapter闁挎稒鑹鹃幃鎾愁潰?`Run()`/鐎殿喖鍊归?`Start()`+`ReadReport()`闁?`[Tag] FAIL` 闁告帇鍊楃€涒晠濡存担铏规そ閺夊牊鍨靛▍鎺楀嫉椤忓嫮纾婚柡鍕捣閳ユ﹢骞庨妷鈺傛櫓闁挎稑鐗忛‖鍥╃棯?fake client 濡ょ姴鐭侀惁澶愭晬?acceptance\24-batch\README.md:26:- `uloop-probe` 濞寸姴鎳愰弫銈嗙鎼淬倗鐛撻柟?閻犲洤锕ラ弻鍥晬鐏炶偐鐟濋弶鈺傜☉閸?`verify` 闁汇劌瀚板▓褏绮嬬拠鎻掝棇闁哄牜鍓涚€涒晝绱掗懗顖滄闁哄嫬鍑界槐杈┾偓鐢靛帶閸?task.json 闁哄啯婀圭槐浼存嚊椤忓嫬袟闁告绮敮鈧悹?adapter 妤犵偛鐖煎顔炬暜閿曗偓鐢偊宕ㄩ幋鎺撳Б閻犲洤鐡ㄥΣ鎴﹀Υ?acceptance\24-batch\matrix.json:2:  "batch_id": "offline-matrix",
src\bugfix_loop\uloop_probe.py:3:Unlike every other test adapter, ``uloop-probe`` is *never* used inside
src\bugfix_loop\uloop_probe.py:38:def uloop_probe_adapter(
src\bugfix_loop\uloop_probe.py:50:    ``FooProbe.Start()``).  For asynchronous ``Start()`` probes the adapter
src\bugfix_loop\uloop_probe.py:51:    waits and calls ``ReadReport()`` until a verdict appears.  A missing or
src\bugfix_loop\uloop_probe.py:63:            "Unity editor is not ready for uloop-probe "
src\bugfix_loop\uloop_probe.py:75:        if "Start(" in cmd:
src\bugfix_loop\uloop_probe.py:76:            # Async probe: collect all ReadReport() outputs until idle or
src\bugfix_loop\uloop_probe.py:81:                report = client.run("execute-dynamic-code", "ReadReport()")
src\bugfix_loop\uloop_probe.py:111:register_test_adapter("uloop-probe", uloop_probe_adapter)
tests\test_tool_agent.py:132:        class BrokenStart(FakeAdapter):
tests\test_tool_agent.py:136:        adapter = BrokenStart()
tests\test_batch.py:1:"""#32: read-only batch matrix and uloop-probe adapter."""
tests\test_batch.py:17:from bugfix_loop import uloop_probe  # noqa: E402
tests\test_batch.py:25:            {"batch_id": "b", "entries": []},
tests\test_batch.py:26:            {"batch_id": "b", "entries": [{"id": "../evil", "cmd": "x"}]},
tests\test_batch.py:27:            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x"}, {"id": "a", "cmd": "y"}]},
tests\test_batch.py:28:            {"batch_id": "b", "entries": [{"id": "a", "cmd": ""}]},
tests\test_batch.py:29:            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "timeout": 0}]},
tests\test_batch.py:30:            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "skip_if": "yes"}]},
tests\test_batch.py:36:    def test_run_batch_results_and_evidence(self):
tests\test_batch.py:41:                    "batch_id": "demo",
tests\test_batch.py:50:            result = batch_mod.run_batch(matrix, out_dir=out)
tests\test_batch.py:65:                {"batch_id": "green", "repo": tmp, "entries": [{"id": "ok", "cmd": "echo ok"}]}
tests\test_batch.py:67:            result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
tests\test_batch.py:77:                    "batch_id": "readonly",
tests\test_batch.py:85:            result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
tests\test_batch.py:90:                batch_mod.run_batch(matrix, out_dir=root / "reports")
tests\test_batch.py:92:    def test_batch_id_rejects_path_separators(self):
tests\test_batch.py:97:                        {"batch_id": bad, "repo": ".", "entries": [{"id": "a", "cmd": "echo x"}]}
tests\test_batch.py:105:                    "batch_id": "b",
tests\test_batch.py:113:            result = batch_mod.run_batch(matrix, out_dir=out)
tests\test_batch.py:126:            "batch_id": "unity",
tests\test_batch.py:132:                    "adapter": "uloop-probe",
tests\test_batch.py:141:        self.assertNotIn("adapter", task)  # uloop-probe must not enter verify's sandbox
tests\test_batch.py:142:        self.assertIn("uloop-probe", task["bug"])
tests\test_batch.py:168:            if code == "ReadReport()" and self.reports:
tests\test_batch.py:177:        self.assertEqual(uloop_probe.parse_probe_result(text), (2, 2, 4))
tests\test_batch.py:178:        self.assertEqual(uloop_probe.parse_probe_result("no verdicts"), (0, 0, 0))
tests\test_batch.py:188:        code, output = uloop_probe.uloop_probe_adapter(
tests\test_batch.py:202:        code, output = uloop_probe.uloop_probe_adapter(
tests\test_batch.py:203:            "FooProbe.Start()",
tests\test_batch.py:211:        self.assertTrue(any("ReadReport()" in call for call in client.calls))
tests\test_batch.py:217:            uloop_probe.uloop_probe_adapter(
tests\test_batch.py:233:            uloop_probe.uloop_probe_adapter(
tests\test_batch.py:249:            uloop_probe.uloop_probe_adapter(
tests\test_batch.py:261:                if "execute-dynamic-code" in args and args[-1] == "ReadReport()":
tests\test_batch.py:262:                    self.calls.append("ReadReport()")
tests\test_batch.py:267:        code, output = uloop_probe.uloop_probe_adapter(
tests\test_batch.py:268:            "FooProbe.Start()",
tests\test_batch.py:288:                        "batch_id": "cli-demo",
tests\test_batch.py:305:                    ["batch-export", "--result", str(out / "matrix.json"), "--entry", "bad", "--out", str(task_path)]
src\bugfix_loop\adapters.py:44:    "uloop-probe": "bugfix_loop.uloop_probe",
src\bugfix_loop\batch.py:24:LIVE_ADAPTERS = frozenset({"uloop-probe"})
src\bugfix_loop\batch.py:53:    batch_id: str
src\bugfix_loop\batch.py:61:        batch_id = data.get("batch_id")
src\bugfix_loop\batch.py:65:            not isinstance(batch_id, str)
src\bugfix_loop\batch.py:66:            or ".." in batch_id
src\bugfix_loop\batch.py:67:            or not _SAFE_ID.fullmatch(batch_id)
src\bugfix_loop\batch.py:69:            raise ValueError(f"invalid batch_id: {batch_id!r}")
src\bugfix_loop\batch.py:115:        return cls(batch_id=batch_id.strip(), repo=repo.strip(), entries=tuple(entries))
src\bugfix_loop\batch.py:124:        f"# Batch report: {result['batch_id']}",
src\bugfix_loop\batch.py:141:def run_batch(
src\bugfix_loop\batch.py:151:    such as ``uloop-probe`` drive the real open editor without writing source.
src\bugfix_loop\batch.py:211:        "batch_id": matrix.batch_id,
src\bugfix_loop\batch.py:246:        "task_id": f"{matrix_result['batch_id']}-{entry_id}",
src\bugfix_loop\cli.py:17:from .batch import BatchMatrix, export_task, run_batch
src\bugfix_loop\cli.py:91:    batch.add_argument("--out", metavar="DIR", help="output directory (default: <home>/.bugfix-loop/batches/<batch_id>)")
src\bugfix_loop\cli.py:94:        "batch-export", help="export one batch entry as a bugfix-loop run task.json"
src\bugfix_loop\cli.py:144:                else Path(tempfile.gettempdir()) / "bugfix-batches" / matrix.batch_id
src\bugfix_loop\cli.py:146:            result = run_batch(matrix, out_dir=out)
src\bugfix_loop\cli.py:149:        elif args.command == "batch-export":

 succeeded in 200ms:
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

 succeeded in 218ms:
"""#32: read-only batch matrix and uloop-probe adapter."""

from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import batch as batch_mod  # noqa: E402
from bugfix_loop import cli  # noqa: E402
from bugfix_loop import uloop_probe  # noqa: E402
from bugfix_loop.runner import load_task  # noqa: E402


class BatchMatrixTests(unittest.TestCase):
    def test_validates_entries(self):
        for bad in (
            {},
            {"batch_id": "b", "entries": []},
            {"batch_id": "b", "entries": [{"id": "../evil", "cmd": "x"}]},
            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x"}, {"id": "a", "cmd": "y"}]},
            {"batch_id": "b", "entries": [{"id": "a", "cmd": ""}]},
            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "timeout": 0}]},
            {"batch_id": "b", "entries": [{"id": "a", "cmd": "x", "skip_if": "yes"}]},
        ):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    batch_mod.BatchMatrix.from_dict(bad)

    def test_run_batch_results_and_evidence(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            out = Path(out_tmp) / "out"
            matrix = batch_mod.BatchMatrix.from_dict(
                {
                    "batch_id": "demo",
                    "repo": tmp,
                    "entries": [
                        {"id": "ok", "cmd": "echo hi"},
                        {"id": "bad", "cmd": "exit 3"},
                        {"id": "skip", "cmd": "echo never", "skip_if": True},
                    ],
                }
            )
            result = batch_mod.run_batch(matrix, out_dir=out)
            self.assertEqual(result["counts"], {"PASS": 1, "FAIL": 1, "SKIP": 1})
            self.assertEqual(result["exit_code"], 1)
            self.assertTrue((out / "matrix.json").is_file())
            self.assertTrue((out / "summary.md").is_file())
            by_id = {row["id"]: row for row in result["results"]}
            self.assertEqual(by_id["ok"]["status"], "PASS")
            self.assertEqual(by_id["bad"]["exit"], 3)
            self.assertEqual(by_id["skip"]["output"], "skipped by explicit skip_if")
            for row in result["results"]:
                self.assertTrue(Path(row["artifact"]).is_file())

    def test_all_green_exit_code_is_zero(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            matrix = batch_mod.BatchMatrix.from_dict(
                {"batch_id": "green", "repo": tmp, "entries": [{"id": "ok", "cmd": "echo ok"}]}
            )
            result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
            self.assertEqual(result["exit_code"], 0)

    def test_batch_never_writes_inside_the_target_repo(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            root = Path(tmp)
            (root / "sentinel.txt").write_text("unchanged", encoding="utf-8")
            before = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
            matrix = batch_mod.BatchMatrix.from_dict(
                {
                    "batch_id": "readonly",
                    "repo": str(root),
                    "entries": [
                        {"id": "writer", "cmd": "echo polluted > polluted.txt"},
                        {"id": "clear", "cmd": "del sentinel.txt"},
                    ],
                }
            )
            result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
            self.assertEqual(result["counts"]["PASS"], 2)
            after = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
            self.assertEqual(after, before)
            with self.assertRaises(ValueError):
                batch_mod.run_batch(matrix, out_dir=root / "reports")

    def test_batch_id_rejects_path_separators(self):
        for bad in ("../evil", "a/b", "a\\b", ".."):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    batch_mod.BatchMatrix.from_dict(
                        {"batch_id": bad, "repo": ".", "entries": [{"id": "a", "cmd": "echo x"}]}
                    )

    def test_export_task_from_failed_entry(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            out = Path(out_tmp) / "out"
            matrix = batch_mod.BatchMatrix.from_dict(
                {
                    "batch_id": "b",
                    "repo": tmp,
                    "entries": [
                        {"id": "bad", "cmd": "exit 2", "bug": "custom bug", "logs": "custom log"},
                        {"id": "skip", "cmd": "echo no", "skip_if": True},
                    ],
                }
            )
            result = batch_mod.run_batch(matrix, out_dir=out)
            task_path = Path(tmp) / "exported.json"
            task = batch_mod.export_task(result, "bad", out_path=task_path)
            self.assertEqual(task["test_cmd"], "exit 2")
            self.assertEqual(task["bug"], "custom bug")
            self.assertEqual(task["logs"], "custom log")
            loaded = load_task(task_path)
            self.assertEqual(loaded["test_cmd"], "exit 2")
            with self.assertRaises(ValueError):
                batch_mod.export_task(result, "skip", out_path=task_path)

    def test_export_task_from_live_editor_adapter_is_safe(self):
        result = {
            "batch_id": "unity",
            "repo": "E:/proj",
            "results": [
                {
                    "id": "p1",
                    "status": "FAIL",
                    "adapter": "uloop-probe",
                    "cmd": "FooProbe.Run()",
                    "output": "[FooProbe] FAIL",
                }
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "task.json"
            task = batch_mod.export_task(result, "p1", out_path=path)
        self.assertNotIn("adapter", task)  # uloop-probe must not enter verify's sandbox
        self.assertIn("uloop-probe", task["bug"])


class FakeUloopClient:
    def __init__(self, *, project_path, timeout):
        self.project_path = project_path
        self.calls = []
        self.ready = True
        self.reports = []

    def status(self):
        self.calls.append("status")
        return {"Ready": self.ready}

    def run(self, *args):
        self.calls.append(" ".join(args))
        if "version" in args:
            return {"Version": "3.23.0"}
        if "focus-window" in args:
            return {"Success": True}
        if "compile" in args:
            return {"Success": True}
        if "control-play-mode" in args:
            return {"Success": True}
        if "execute-dynamic-code" in args:
            code = args[-1]
            if code == "ReadReport()" and self.reports:
                return {"Result": self.reports.pop(0)}
            return {"Result": "[FooProbe] PASS"}
        raise AssertionError(f"unexpected uloop call: {args}")


class UloopProbeTests(unittest.TestCase):
    def test_parse_probe_result(self):
        text = "[A] PASS\n[B] FAIL\nFAIL: bad\nPASS\n"
        self.assertEqual(uloop_probe.parse_probe_result(text), (2, 2, 4))
        self.assertEqual(uloop_probe.parse_probe_result("no verdicts"), (0, 0, 0))

    def test_sync_probe_lifecycle(self):
        clients = []

        def factory(*, project_path, timeout):
            client = FakeUloopClient(project_path=project_path, timeout=timeout)
            clients.append(client)
            return client

        code, output = uloop_probe.uloop_probe_adapter(
            "FooProbe.Run()", cwd="E:/proj", client_factory=factory, max_output=None
        )
        self.assertEqual(code, 0)
        self.assertIn("[FooProbe] PASS", output)
        calls = clients[0].calls
        self.assertIn("compile --force-recompile", calls)
        self.assertIn("control-play-mode --action Play", calls)
        self.assertIn("execute-dynamic-code FooProbe.Run()", calls)
        self.assertIn("control-play-mode --action Stop", calls)

    def test_async_probe_reads_report_and_counts_failures(self):
        client = FakeUloopClient(project_path="E:/proj", timeout=10)
        client.reports = ["[FooProbe] FAIL", "[FooProbe] PASS"]
        code, output = uloop_probe.uloop_probe_adapter(
            "FooProbe.Start()",
            cwd="E:/proj",
            client_factory=lambda **kw: client,
            poll_interval=0,
            max_output=None,
        )
        self.assertEqual(code, 1)
        self.assertIn("FAIL", output)
        self.assertTrue(any("ReadReport()" in call for call in client.calls))

    def test_unready_editor_fails_loudly(self):
        client = FakeUloopClient(project_path=None, timeout=10)
        client.ready = False
        with self.assertRaises(Exception) as ctx:
            uloop_probe.uloop_probe_adapter(
                "FooProbe.Run()", cwd="", client_factory=lambda **kw: client
            )
        self.assertIn("not ready", str(ctx.exception))

    def test_preflight_failure_never_becomes_pass(self):
        from bugfix_loop.uloop import UloopError

        class BrokenVersion(FakeUloopClient):
            def run(self, *args):
                if "version" in args:
                    raise UloopError("version check failed")
                return super().run(*args)

        client = BrokenVersion(project_path=None, timeout=10)
        with self.assertRaisesRegex(UloopError, "version check failed"):
            uloop_probe.uloop_probe_adapter(
                "FooProbe.Run()", cwd="", client_factory=lambda **kw: client
            )

    def test_stop_is_called_when_play_fails(self):
        from bugfix_loop.uloop import UloopError

        class BrokenPlay(FakeUloopClient):
            def run(self, *args):
                if "control-play-mode --action Play" == " ".join(args):
                    self.calls.append(" ".join(args))
                    raise UloopError("play crashed")
                return super().run(*args)

        client = BrokenPlay(project_path=None, timeout=10)
        with self.assertRaisesRegex(UloopError, "play crashed"):
            uloop_probe.uloop_probe_adapter(
                "FooProbe.Run()", cwd="", client_factory=lambda **kw: client
            )
        self.assertIn("control-play-mode --action Stop", client.calls)

    def test_async_reports_do_not_stop_on_first_pass(self):
        class SequenceReports(FakeUloopClient):
            def __init__(self, **kw):
                super().__init__(**kw)
                self.queue = ["[FooProbe] PASS", "[FooProbe] FAIL"]

            def run(self, *args):
                if "execute-dynamic-code" in args and args[-1] == "ReadReport()":
                    self.calls.append("ReadReport()")
                    return {"Result": self.queue.pop(0) if self.queue else ""}
                return super().run(*args)

        client = SequenceReports(project_path=None, timeout=10)
        code, output = uloop_probe.uloop_probe_adapter(
            "FooProbe.Start()",
            cwd="",
            client_factory=lambda **kw: client,
            poll_interval=0,
            max_output=None,
        )
        self.assertEqual(code, 1)
        self.assertIn("FAIL", output)
        self.assertIn("PASS", output)

    def test_cli_batch_and_export(self):
        import contextlib
        import io

        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            root = Path(tmp)
            matrix = root / "matrix.json"
            matrix.write_text(
                json.dumps(
                    {
                        "batch_id": "cli-demo",
                        "repo": str(root),
                        "entries": [{"id": "bad", "cmd": "exit 1"}],
                    }
                ),
                encoding="utf-8",
            )
            out = Path(out_tmp) / "out"
            stdout = io.StringIO()
            with contextlib.redirect_stdout(stdout):
                code = cli.main(["--home", str(root), "batch", "--matrix", str(matrix), "--out", str(out)])
            self.assertEqual(code, 1)
            payload = json.loads(stdout.getvalue())
            self.assertEqual(payload["counts"]["FAIL"], 1)
            task_path = Path(out_tmp) / "task.json"
            with contextlib.redirect_stdout(io.StringIO()):
                code = cli.main(
                    ["batch-export", "--result", str(out / "matrix.json"), "--entry", "bad", "--out", str(task_path)]
                )
            self.assertEqual(code, 0)
            self.assertEqual(load_task(task_path)["test_cmd"], "exit 1")


if __name__ == "__main__":
    unittest.main()

 succeeded in 299ms:
 M src/bugfix_loop/adapters.py
 M src/bugfix_loop/cli.py
?? acceptance/24-batch/
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV45.md
?? src/bugfix_loop/batch.py
?? src/bugfix_loop/uloop_probe.py
?? tests/test_batch.py
diff --git a/src/bugfix_loop/cli.py b/src/bugfix_loop/cli.py
index 6c504fe..2a565c3 100644
--- a/src/bugfix_loop/cli.py
+++ b/src/bugfix_loop/cli.py
@@ -10,9 +10,11 @@ from __future__ import annotations
 import argparse
 import json
 import sys
+import tempfile
 from pathlib import Path
 
 from . import __version__, runtime
+from .batch import BatchMatrix, export_task, run_batch
 from .runner import apply as apply_thread
 from .runner import inspect as inspect_thread
 from .runner import resume as resume_thread
@@ -84,6 +86,17 @@ def build_parser() -> argparse.ArgumentParser:
         "--revert", action="store_true", help="restore the repo from the backup manifest"
     )
 
+    batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
+    batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
+    batch.add_argument("--out", metavar="DIR", help="output directory (default: <home>/.bugfix-loop/batches/<batch_id>)")
+
+    batch_export = sub.add_parser(
+        "batch-export", help="export one batch entry as a bugfix-loop run task.json"
+    )
+    batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
+    batch_export.add_argument("--entry", required=True, help="entry id")
+    batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
+
     sub.add_parser("engine", help="print the active graph engine")
 
     return parser
@@ -92,6 +105,7 @@ def build_parser() -> argparse.ArgumentParser:
 def main(argv=None) -> int:
     parser = build_parser()
     args = parser.parse_args(argv)
+    exit_code = 0
     try:
         if args.command == "run":
             if args.max_attempts is not None and args.max_attempts < 1:
@@ -122,6 +136,20 @@ def main(argv=None) -> int:
                 revert=args.revert,
             )
             _emit(result)
+        elif args.command == "batch":
+            matrix = BatchMatrix.from_file(args.matrix)
+            out = (
+                Path(args.out)
+                if args.out
+                else Path(tempfile.gettempdir()) / "bugfix-batches" / matrix.batch_id
+            )
+            result = run_batch(matrix, out_dir=out)
+            _emit(result)
+            exit_code = result["exit_code"]
+        elif args.command == "batch-export":
+            data = json.loads(Path(args.result).read_text(encoding="utf-8"))
+            task = export_task(data, args.entry, out_path=args.out)
+            _emit({"task": str(Path(args.out)), "task_id": task["task_id"]})
         elif args.command == "engine":
             _emit({"engine": runtime.resolve_engine()})
     except (OSError, ValueError, RuntimeError, KeyError) as exc:
@@ -130,4 +158,4 @@ def main(argv=None) -> int:
     except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
         print(f"bugfix-loop: error: {exc}", file=sys.stderr)
         return 1
-    return 0
+    return exit_code

codex
闂傚牊鐟﹂埀顑跨閻ゅ嫰鎮虫０浣虹憿濞存粍鏌ч柌婊堝炊閻愯尙绉洪柣顫妺缁躲儵鏌堥挊澶嬭含鐎规悶鍎扮紞鏃堝礌鏉炴媽鍘柕鍡楀€搁崹闈涱潰閵壯勭畽闁告帡顣︾粩瀛樼▔椤忓懏鐎俊妤嬬导缁楀绋夐埀顒勬嚊鏉堝墽绐梎batch --out` 闁?help 濞寸姴绉撮崯鎾诲籍瑜忓▓?home 閻犱警鍨扮欢鐐烘晬鐏炶偐绋婚柟绗涘棭鏀介柛鎺戞閺侇喖顔忛懠顒傜梾濞达綀娉曢弫銈囧寲閼姐倗鍩犲☉鎾崇摠濡炲倿鎯勯鑲╃Э闁挎稒绋掗崹婊呯磼瑜忛悽璇参涢埀顒勫蓟?sandbox 閻庡湱鍋ゅ顖炴⒕閺冨偆鐎查柡鍌滄嚀缁憋繝宕?CLI 闁稿繑婀圭紞鎴犳崉椤栨氨绐為柕?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n -C 8 \"def repo_sandbox|def safe_repo_path|def archive_artifact\" src/bugfix_loop/tools.py; rg -n -C 4 \"def build_parser|batch.add_argument|args.command == \\\"batch\\\"|gettempdir\" src/bugfix_loop/cli.py" in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content acceptance/24-batch/matrix.json; Get-Content acceptance/24-batch/README.md' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/adapters.py; rg -n "def .*adapter|def get_test_adapter|subprocess|cwd=" src/bugfix_loop/adapters.py src/bugfix_loop/tools.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md; Get-Content docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV45.md' in E:\_Proj\LangGraphProj\bugfix-loop
 exited 1 in 205ms:
125-        return proc.returncode, (proc.stdout or "") + (proc.stderr or "")
126-    except subprocess.TimeoutExpired:
127-        return 124, f"timeout after {timeout}s: {cmd}"
128-    except OSError as exc:
129-        return 127, f"failed to run {cmd!r}: {exc}"
130-
131-
132-@contextmanager
133:def repo_sandbox(repo: str | Path, extra_ignores=()):
134-    """Yield a throw-away copy of ``repo`` and always clean it up.
135-
136-    ``.git`` is not copied (the copy is not a git worktree: verification uses
137-    ``patch``), nor is the bugfix-loop state or byte-code caches.  Names are
138-    excluded when they match the project's ``.bugfixignore`` (globs, one per
139-    line) or ``extra_ignores`` (task/config level).  Symlinks are preserved as
140-    links; callers must reject links that point outside the copy.
141-    """
--
205-            name
206-            for name in names
207-            if _matches_ignore((rel_parent / name).as_posix(), patterns)
208-        }
209-
210-    return _ignore
211-
212-
213:def archive_artifact(
214-    artifacts_dir: str | Path,
215-    name: str,
216-    data,
217-    *,
218-    kind: str = "file",
219-    source: str = "",
220-) -> dict:
221-    """Write one artifact under ``<artifacts_dir>/artifacts/`` and describe it.
rg: regex parse error:
    (?:def build_parser|batch.add_argument|args.command == \)
    ^
error: unclosed group

 succeeded in 197ms:
{
  "batch_id": "offline-matrix",
  "repo": ".",
  "entries": [
    {
      "id": "shell-pass",
      "cmd": "echo batch-ok",
      "bug": "placeholder",
      "logs": ""
    },
    {
      "id": "shell-fail",
      "cmd": "echo probe-fail && exit 3",
      "bug": "offline failing probe",
      "logs": "probe-fail"
    },
    {
      "id": "explicit-skip",
      "cmd": "echo never",
      "skip_if": true
    }
  ]
}
# 24-batch闁?32 闁告瑯浜ｉ浼村箥瑜版帒娅ら柛銉у仜缂嶅﹦鎹勯幋鐐差棗濡ょ姴鏈弫褰掓晬?

闁告瑯浜ｇ粣鍥川閹存帗濮㈤柣顓涙櫊濡偓闁靛棔妞掔粭澶愭偨閻旂鐏囬悶娑栧劙缁旂敻濡存担椋庣憹闁衡偓閸︻厽绐楅柡宥呮矗缁劍鎯旈幙鍕閺夊牊鎸搁崵顓㈡焻閹拌埇鈧?PASS/FAIL/SKIP JSON + Markdown 闁硅姤顭堥々锕傛晬?
FAIL 闁哄绱曞ú浼村矗椤栨瑧顏遍梺娆惧枛椤曢亶宕欐潪鎷岀 `bugfix-loop run` 闁?task.json闁?

## 缂佸倽宕甸崵搴ｆ崉閹寸偟銆?

```powershell
cd E:\_Proj\LangGraphProj\bugfix-loop
# 濮掓稒顭堥缁樻綇閹惧啿姣夐柛鎺撳闁绱掗悢璺侯槻闁哄啫澧庡ú鎷屻亹閺囶亞绀刡atch 缂備焦绻€缁楀宕樺▎鎴炵獥闁哄秴娲ｇ划銊︽償閹垮嫮绀?
.venv\Scripts\bugfix-loop.exe batch --matrix acceptance\24-batch\matrix.json
# 闁哄牏鍠愬﹢婊堟焻閳ь剟宕欓搹鍦灣 1闁挎稑鐗嗛幆鍫熺▔閳ь剚銇?FAIL闁?
.venv\Scripts\bugfix-loop.exe batch-export --result "$env:TEMP\bugfix-batches\offline-matrix\matrix.json" --entry shell-fail --out "$env:TEMP\bugfix-batches\exported.json"
```

## 濡ょ姴鏈弫褰掑礆閵堝棗绁?

- [x] 缂佸倽宕甸崵搴ㄥ川閹存帗濮㈤柣顓涙櫊濡偓閺夊牊鎸搁崵?PASS/FAIL/SKIP JSON + Markdown闁挎稒绋戦崣蹇曠磼?0 / 濞寸姾顔婄粩?FAIL 闂?0
- [x] 闂?live 闁告稒鍨濋幎銈夊捶閵娾晜顓剧紒鍌濐嚙婢瑰洭寮甸鑳幀闁圭瑳鍡╂斀闁挎稒绋撳ú浼村冀閸ワ妇娉㈤幖瀛樻尰濡倝寮崶锔筋偨闁告瑦锚鐎垫煡鏁嶅☉婊呯炕闁告垼娅ｅú鎷屻亹閺囩喎鐝曠紓浣圭箚閹倝宕烽妸褎绐楅柡宥呮矗缁劍鎯旈幘鍐叉暥
- [x] `batch` 濞戞挸绉虫鍥偨閻斿嚢澶嬬▔娴ｇ鍋撴担椋庣憹濞ｅ浂鍠楅弫濂告儎椤旂晫鍨煎ù鐘虫尭缁ㄩ亶寮崶锔筋偨
- [x] FAIL 闁哄绱曞ú鎵偓鐢靛帶閸ゎ參鎯?task.json 闁告瑯鍨甸～?`bugfix-loop run` intake
- [x] `uloop-probe` adapter闁挎稒鑹鹃幃鎾愁潰?`Run()`/鐎殿喖鍊归?`Start()`+`ReadReport()`闁?`[Tag] FAIL` 闁告帇鍊楃€涒晠濡存担铏规そ閺夊牊鍨靛▍鎺楀嫉椤忓嫮纾婚柡鍕捣閳ユ﹢骞庨妷鈺傛櫓闁挎稑鐗忛‖鍥╃棯?fake client 濡ょ姴鐭侀惁澶愭晬?

## 閻犲洤鐡ㄥΣ?

- `uloop-probe` 濞寸姴鎳愰弫銈嗙鎼淬倗鐛撻柟?閻犲洤锕ラ弻鍥晬鐏炶偐鐟濋弶鈺傜☉閸?`verify` 闁汇劌瀚板▓褏绮嬬拠鎻掝棇闁哄牜鍓涚€涒晝绱掗懗顖滄闁哄嫬鍑界槐杈┾偓鐢靛帶閸?task.json 闁哄啯婀圭槐浼存嚊椤忓嫬袟闁告绮敮鈧悹?adapter 妤犵偛鐖煎顔炬暜閿曗偓鐢偊宕ㄩ幋鎺撳Б閻犲洤鐡ㄥΣ鎴﹀Υ?

 succeeded in 243ms:
"""Test adapter registry.

A *test adapter* is the execution strategy for ``test_cmd`` / ``build_cmd``:
the built-in ``shell`` adapter keeps the historical behaviour
(``subprocess`` with ``shell=True``), and engine/browser/device adapters
(registered by later iterations) can add preparation, cleanup or device
locking around the same interface.

Adapter signature::

    adapter(cmd: str, *, cwd: str, timeout: int,
            max_output: int | None = 20_000) -> tuple[int, str]

returning ``(exit_code, combined_output)`` exactly like
:func:`bugfix_loop.tools.run_cmd`.  ``max_output=None`` asks for the full
output (the verify node archives it and keeps only the tail in state).
"""

from __future__ import annotations

import hashlib
import os
import re
import shlex
import shutil
import tempfile
import threading
import time
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Callable

from .tools import DEFAULT_TIMEOUT, run_cmd

TestAdapter = Callable[..., "tuple[int, str]"]

_ADAPTERS: dict[str, TestAdapter] = {}

#: Adapters whose module registers itself on import (keeps optional
#: dependencies out of the core import path).
_LAZY_TEST_ADAPTER_MODULES = {
    "wechat-devtools": "bugfix_loop.wechat",
    "uloop-probe": "bugfix_loop.uloop_probe",
}


def register_test_adapter(name: str, adapter: TestAdapter) -> None:
    """Register (or replace) an adapter under ``name``."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
    if not callable(adapter):
        raise ValueError(f"adapter {name!r} is not callable")
    _ADAPTERS[name.strip()] = adapter


def get_test_adapter(name: str) -> TestAdapter:
    """Look up an adapter by name; unknown names raise ``ValueError``."""
    try:
        return _ADAPTERS[name]
    except KeyError:
        module_name = _LAZY_TEST_ADAPTER_MODULES.get(name)
        if module_name:
            import importlib

            try:
                importlib.import_module(module_name)  # registers itself
            except ImportError:
                pass
            if name in _ADAPTERS:
                return _ADAPTERS[name]
        known = ", ".join(sorted(_ADAPTERS)) or "<none>"
        raise ValueError(
            f"unknown test adapter: {name!r} (registered: {known})"
        ) from None


def adapter_names() -> list[str]:
    return sorted(_ADAPTERS)


def run_shell_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """The built-in adapter: plain shell execution (historical behaviour)."""
    return run_cmd(cmd, cwd=cwd, timeout=timeout, max_output=max_output)


register_test_adapter("shell", run_shell_adapter)


# --------------------------------------------------------------------------- #
# engine adapters
# --------------------------------------------------------------------------- #
#
# An engine adapter resolves the toolchain entry point, guarantees the flags a
# headless/CI run needs, and parses the machine-readable report afterwards.
# The task's ``test_cmd`` stays the source of truth for *what* to run; the
# adapter only normalises *how*.
#
# Note on the verification sandbox: these commands run against a throw-away
# copy of the repo.  Editors that hold the real project open (Unity Play Mode,
# Cocos preview) cannot be driven from that copy: their in-editor paths belong
# to the debug probe / manual verification, not to verify's red-green proof.

#: Environment variables overriding each toolchain entry point.
UNITY_ENV = "UNITY_EXE"
GODOT_ENV = "GODOT_EXE"
PLAYWRIGHT_ENV = "PLAYWRIGHT_CMD"

#: Leading executable token of a generic engine command (rewritten in place).
_UNITY_TOKEN = re.compile(r'^\s*(?:"[^"]*Unity(?:\.exe)?"|\S*Unity(?:\.exe)?)\b', re.I)
_GODOT_TOKEN = re.compile(r"^\s*godot4?\b", re.I)
_PLAYWRIGHT_TOKEN = re.compile(r"^\s*(?:npx\s+)?playwright\b", re.I)


def _resolve_tool(env_name: str, *candidates: str, hint: str) -> str:
    override = os.environ.get(env_name, "").strip()
    if override:
        return override
    for candidate in candidates:
        found = shutil.which(candidate)
        if found:
            return found
    raise ValueError(f"{hint} (or set {env_name})")


def find_unity() -> str:
    override = os.environ.get(UNITY_ENV, "").strip()
    if override:
        return override
    hub = Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Unity" / "Hub" / "Editor"
    editors = sorted(hub.glob("*/Editor/Unity.exe"), reverse=True) if hub.is_dir() else []
    if editors:
        return str(editors[0])
    raise ValueError(
        f"Unity editor not found: install it via Unity Hub or set {UNITY_ENV}"
    )


def _quote_executable(executable: str) -> str:
    """Quote a bare path; leave an already-quoted command string untouched."""
    return executable if '"' in executable else f'"{executable}"'


def _rewrite_leading(cmd: str, pattern: re.Pattern, executable: str) -> str:
    """Replace the generic leading token with the resolved executable."""
    if pattern.match(cmd):
        # A lambda replacement: a path like ``E:\_Proj`` would be parsed as
        # a regex template (``bad escape \_``) if passed as a string.
        replacement = _quote_executable(executable)
        return pattern.sub(lambda _match: replacement, cmd, count=1)
    return cmd


def _ensure_flag(cmd: str, flag: str, value: str | None = None) -> str:
    # Both "-flag value" and "-flag=value" count as the flag being present.
    if re.search(rf"(^|\s){re.escape(flag)}(=|\s|$)", cmd):
        return cmd
    return f"{cmd} {flag}" + (f" {value}" if value is not None else "")


def _parse_unity_results(path: Path) -> dict | None:
    """Parsed summary of a Unity Test Framework results XML (or None)."""
    try:
        root = ET.parse(path).getroot()
    except (OSError, ET.ParseError):
        return None

    def _int(name):
        try:
            return int(root.get(name) or 0)
        except (TypeError, ValueError):
            return 0

    total = root.get("total") or root.get("testcasecount")
    return {"total": total, "passed": _int("passed"), "failed": _int("failed")}


def unity_batchmode_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run the Unity Test Framework in batchmode against the sandbox copy.

    ``cmd`` is the Unity invocation (e.g. ``Unity -runTests -testPlatform
    EditMode``); missing batch flags, ``-projectPath`` and ``-testResults``
    are added.  Requires ``Library/`` to be excluded via ``.bugfixignore`` or
    a full reimport makes the run very slow.
    """
    executable = find_unity()
    command = _rewrite_leading(cmd.strip() or "Unity", _UNITY_TOKEN, executable)
    for flag in ("-batchmode", "-nographics"):
        command = _ensure_flag(command, flag)
    command = _ensure_flag(command, "-projectPath", ".")
    command = _ensure_flag(command, "-logFile", "-")
    results = Path(cwd) / "unity-test-results.xml"
    command = _ensure_flag(command, "-testResults", f'"{results}"')
    code, output = run_cmd(
        command,
        cwd=cwd,
        timeout=int(timeout),
        max_output=max_output,
    )
    report = _parse_unity_results(results) if results.is_file() else None
    if report is None:
        if code == 0:
            # We asked for a report: a clean exit without one proves nothing.
            code = 1
            output += "\nunity adapter: no parseable test report; treating the run as failed"
    else:
        output += (
            f"\nunity results: total={report['total']} "
            f"passed={report['passed']} failed={report['failed']}"
        )
        if report["failed"] and code == 0:
            # Unity's exit code is not trustworthy: the report is the truth.
            code = 1
            output += "\nunity adapter: report contains failures; forcing a non-zero exit"
    return code, output


def godot_headless_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run a Godot test command headless (GUT / gdUnit4 style)."""
    executable = _resolve_tool(GODOT_ENV, "godot", "godot4", hint="Godot executable not found")
    command = _rewrite_leading(cmd.strip() or "godot", _GODOT_TOKEN, executable)
    command = _ensure_flag(command, "--headless")
    return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)


def playwright_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run a Playwright test command and surface its report directories."""
    local = Path(cwd) / "node_modules" / ".bin" / (
        "playwright.cmd" if os.name == "nt" else "playwright"
    )
    executable = _resolve_tool(
        PLAYWRIGHT_ENV,
        str(local),
        "playwright",
        hint="Playwright not found: run npm install",
    )
    command = _rewrite_leading(cmd.strip() or "playwright test", _PLAYWRIGHT_TOKEN, executable)
    started = time.time()
    code, output = run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
    extras = []
    for candidate in ("playwright-report/index.html", "test-results"):
        path = Path(cwd) / candidate
        try:
            # Only this run's reports count: a sandbox copy may carry old ones.
            if path.exists() and path.stat().st_mtime >= started:
                extras.append(candidate)
        except OSError:
            continue
    if extras:
        output = f"{output}\n[artifacts] " + ", ".join(extras)
    return code, output


register_test_adapter("unity-batchmode", unity_batchmode_adapter)
register_test_adapter("godot-headless", godot_headless_adapter)
register_test_adapter("playwright", playwright_adapter)


# --------------------------------------------------------------------------- #
# device adapters (adb / hdc)
# --------------------------------------------------------------------------- #
#
# Devices are machine-global external state: two threads fixing two bugs on the
# same phone must never interleave.  The lock therefore lives outside any one
# project's ``home`` (default: the system temp dir) and is keyed by serial.

HDC_ENV = "HDC_EXE"
ADB_ENV = "ADB_EXE"
DEVICE_LOCK_DIR_ENV = "BUGFIX_DEVICE_LOCK_DIR"

_HDC_TOKEN = re.compile(r"^\s*hdc\b", re.I)
_ADB_TOKEN = re.compile(r"^\s*adb\b", re.I)


#: Probed lock roots per PROGRAMDATA value. The probe writes a file, so it
#: must run once per process: concurrent probes with one fixed name used to
#: delete each other's file and split one device across two lock directories.
#: Values are (root, expiry); expiry is None for a usable root and a short TTL
#: after a failed probe, so a transient failure is retried, not frozen.
_DEVICE_LOCK_ROOTS: dict[str, tuple[Path, float | None]] = {}
_DEVICE_LOCK_ROOTS_GUARD = threading.Lock()
_DEVICE_LOCK_FALLBACK_TTL_S = 60.0


def _probe_device_lock_root(program_data: str) -> tuple[Path, float | None]:
    """Probe writability once: (root, expiry)."""
    fallback = Path(tempfile.gettempdir()) / "bugfix-device-locks"
    if not program_data:
        return fallback, None
    candidate = Path(program_data) / "bugfix-loop" / "device-locks"
    created_here = False
    probe = candidate / f".probe-{os.getpid()}-{uuid.uuid4().hex}"
    try:
        try:
            candidate.mkdir(parents=True)
            created_here = True
        except FileExistsError:
            pass  # another process/thread created it: never ours to remove
        probe.write_text("", encoding="utf-8")
        return candidate, None  # writable: use it for the rest of the process
    except OSError:
        # Do not freeze a transient failure: retry after a short TTL.
        return fallback, time.monotonic() + _DEVICE_LOCK_FALLBACK_TTL_S
    finally:
        # The probe may fail to delete once (antivirus, indexer): retry before
        # giving up, so a failed probe leaves no file behind (rev28 M1).
        for _ in range(2):
            try:
                probe.unlink()
                break
            except OSError:
                continue
        if created_here:
            try:
                candidate.rmdir()  # only succeeds when still empty
            except OSError:
                pass


def _device_lock_root() -> Path:
    """Machine-global lock directory (probed at most once per TTL)."""
    override = os.environ.get(DEVICE_LOCK_DIR_ENV, "").strip()
    if override:
        return Path(override)  # never cached: tests and users switch it freely
    program_data = os.environ.get("PROGRAMDATA", "").strip()
    now = time.monotonic()
    with _DEVICE_LOCK_ROOTS_GUARD:
        cached = _DEVICE_LOCK_ROOTS.get(program_data)
        if cached is not None:
            root, expiry = cached
            if expiry is None or now < expiry:
                return root
        root, expiry = _probe_device_lock_root(program_data)
        _DEVICE_LOCK_ROOTS[program_data] = (root, expiry)
        return root


def device_lock_path(serial: str) -> Path:
    """Machine-global lock file for one device serial."""
    digest = hashlib.sha256(serial.encode("utf-8")).hexdigest()[:16]
    return _device_lock_root() / f"device-{digest}.lock"


def _device_lock(serial: str, timeout: float):
    # Lazy import: runner imports the graph, which imports this module.
    from .runner import file_lock

    return file_lock(device_lock_path(serial), timeout=timeout)


def _device_serial(command: str) -> str | None:
    """Serial from the *top-level* ``-s``/``-t`` selector.

    Only leading options are scanned: ``adb shell "echo -s ghost"`` must not
    be read as selecting ``ghost``.
    """
    try:
        tokens = shlex.split(command)
    except ValueError:
        tokens = command.split()
    index = 1  # token 0 is the executable
    while index < len(tokens):
        token = tokens[index]
        if not token.startswith("-"):
            break  # subcommand reached: everything after it is payload
        if token in ("-s", "-t"):
            return tokens[index + 1] if index + 1 < len(tokens) else None
        if token.startswith(("-s", "-t")) and len(token) > 2:
            return token[2:]
        # Other options may take a value (e.g. adb -H host -P port).
        if index + 1 < len(tokens) and not tokens[index + 1].startswith("-"):
            index += 2
        else:
            index += 1
    return None


def _online_devices(tool: str, output: str) -> set[str]:
    """Serials that are actually usable (adb: state ``device`` only)."""
    online: set[str] = set()
    for line in output.splitlines():
        line = line.strip()
        if not line or line == "[Empty]" or line.lower().startswith("list of devices"):
            continue
        if tool == "adb":
            parts = line.split("\t")
            if len(parts) >= 2 and parts[1].strip() == "device":
                online.add(parts[0].strip())
            continue
        online.add(line.split()[0])
    return online


def _device_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int,
    max_output: int | None,
    env_name: str,
    tool: str,
    token: re.Pattern,
    list_args: str,
    serial_flag: str,
):
    executable = _resolve_tool(env_name, tool, hint=f"{tool} executable not found")
    # Parse the selector from the *task's* command: after the rewrite the
    # leading token may be a multi-token executable override.
    serial = _device_serial(cmd)
    command = _rewrite_leading(cmd.strip() or tool, token, executable)
    list_cmd = f"{_quote_executable(executable)} {list_args}"
    list_code, targets = run_cmd(list_cmd, cwd=cwd, timeout=min(timeout, 60))
    if list_code != 0:
        return list_code, f"{tool}: cannot list devices (exit {list_code}):\n{targets}"
    online = _online_devices(tool, targets)
    if serial is None:
        if len(online) != 1:
            return 1, (
                f"{tool}: cannot pick a device implicitly "
                f"({len(online)} online: {sorted(online)}); "
                f"pass {serial_flag} <serial> in the command"
            )
        serial = next(iter(online))
    elif serial not in online:
        return 1, (
            f"{tool}: device {serial!r} is not online "
            f"(offline/unauthorized devices are refused); "
            f"online={sorted(online)}\n{targets}"
        )
    with _device_lock(serial, timeout):
        return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)


def hdc_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run a HarmonyOS command with a per-device lock (``hdc -t <serial>``)."""
    return _device_adapter(
        cmd,
        cwd=cwd,
        timeout=timeout,
        max_output=max_output,
        env_name=HDC_ENV,
        tool="hdc",
        token=_HDC_TOKEN,
        list_args="list targets",
        serial_flag="-t",
    )


def adb_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run an Android command with a per-device lock (``adb -s <serial>``)."""
    return _device_adapter(
        cmd,
        cwd=cwd,
        timeout=timeout,
        max_output=max_output,
        env_name=ADB_ENV,
        tool="adb",
        token=_ADB_TOKEN,
        list_args="devices",
        serial_flag="-s",
    )


register_test_adapter("hdc", hdc_adapter)
register_test_adapter("adb", adb_adapter)

__all__ = [
    "TestAdapter",
    "adb_adapter",
    "adapter_names",
    "device_lock_path",
    "find_unity",
    "get_test_adapter",
    "godot_headless_adapter",
    "hdc_adapter",
    "playwright_adapter",
    "register_test_adapter",
    "run_shell_adapter",
    "unity_batchmode_adapter",
]
src/bugfix_loop/tools.py:22:import subprocess
src/bugfix_loop/tools.py:97:            cmd, cwd=cwd, timeout=timeout, input_text=input_text
src/bugfix_loop/tools.py:100:    code, output = _run_cmd_full(cmd, cwd=cwd, timeout=timeout, input_text=input_text)
src/bugfix_loop/tools.py:114:        proc = subprocess.run(
src/bugfix_loop/tools.py:117:            cwd=cwd,
src/bugfix_loop/tools.py:126:    except subprocess.TimeoutExpired:
src/bugfix_loop/adapters.py:5:(``subprocess`` with ``shell=True``), and engine/browser/device adapters
src/bugfix_loop/adapters.py:48:def register_test_adapter(name: str, adapter: TestAdapter) -> None:
src/bugfix_loop/adapters.py:57:def get_test_adapter(name: str) -> TestAdapter:
src/bugfix_loop/adapters.py:78:def adapter_names() -> list[str]:
src/bugfix_loop/adapters.py:82:def run_shell_adapter(
src/bugfix_loop/adapters.py:90:    return run_cmd(cmd, cwd=cwd, timeout=timeout, max_output=max_output)
src/bugfix_loop/adapters.py:184:def unity_batchmode_adapter(
src/bugfix_loop/adapters.py:208:        cwd=cwd,
src/bugfix_loop/adapters.py:230:def godot_headless_adapter(
src/bugfix_loop/adapters.py:241:    return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
src/bugfix_loop/adapters.py:244:def playwright_adapter(
src/bugfix_loop/adapters.py:263:    code, output = run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
src/bugfix_loop/adapters.py:418:def _device_adapter(
src/bugfix_loop/adapters.py:436:    list_code, targets = run_cmd(list_cmd, cwd=cwd, timeout=min(timeout, 60))
src/bugfix_loop/adapters.py:455:        return run_cmd(command, cwd=cwd, timeout=timeout, max_output=max_output)
src/bugfix_loop/adapters.py:458:def hdc_adapter(
src/bugfix_loop/adapters.py:468:        cwd=cwd,
src/bugfix_loop/adapters.py:479:def adb_adapter(
src/bugfix_loop/adapters.py:489:        cwd=cwd,


exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$x=Get-Content src/bugfix_loop/tools.py; $x[131..195] | ForEach-Object { $_ }; $x[213..245] | ForEach-Object { $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$x=Get-Content src/bugfix_loop/cli.py; $x[84..155] | ForEach-Object { $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$x=Get-Content src/bugfix_loop/batch.py; $x[140..210] | ForEach-Object { $_ }; $x=Get-Content src/bugfix_loop/uloop_probe.py; $x[55..115] | ForEach-Object { $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 161ms:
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

    ``SKIP_DIRS``閿涘牆濮炴稉濠冩拱妞ゅ湱娲伴惃?state / 閾忔碍瀚欓悳顖氼暔 / 閺嬪嫬缂撴禍褏澧块惄顔肩秿閿涘绗屾い鍦窗閻?
    ``.bugfixignore`` globs 闁垝绱扮悮顐︿紥鐎瑰牄鈧?
    Kept local: the upstream grep only accepts directory names to skip, while

 succeeded in 160ms:
    apply_mode.add_argument(
        "--revert", action="store_true", help="restore the repo from the backup manifest"
    )

    batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
    batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
    batch.add_argument("--out", metavar="DIR", help="output directory (default: <home>/.bugfix-loop/batches/<batch_id>)")

    batch_export = sub.add_parser(
        "batch-export", help="export one batch entry as a bugfix-loop run task.json"
    )
    batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
    batch_export.add_argument("--entry", required=True, help="entry id")
    batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")

    sub.add_parser("engine", help="print the active graph engine")

    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    exit_code = 0
    try:
        if args.command == "run":
            if args.max_attempts is not None and args.max_attempts < 1:
                raise ValueError("--max-attempts must be >= 1")
            result = run_task(
                args.task,
                home=args.home,
                thread_id=args.thread_id,
                auto_approve=args.auto_approve,
                max_attempts=args.max_attempts,
            )
            _emit(result, args.out)
        elif args.command == "resume":
            result = resume_thread(
                args.thread_id,
                approved=bool(args.approve),
                reason=args.reject or "",
                home=args.home,
            )
            _emit(result)
        elif args.command == "inspect":
            _emit(inspect_thread(args.thread_id, home=args.home))
        elif args.command == "apply":
            result = apply_thread(
                args.thread_id,
                home=args.home,
                dry_run=not (args.write or args.revert),
                revert=args.revert,
            )
            _emit(result)
        elif args.command == "batch":
            matrix = BatchMatrix.from_file(args.matrix)
            out = (
                Path(args.out)
                if args.out
                else Path(tempfile.gettempdir()) / "bugfix-batches" / matrix.batch_id
            )
            result = run_batch(matrix, out_dir=out)
            _emit(result)
            exit_code = result["exit_code"]
        elif args.command == "batch-export":
            data = json.loads(Path(args.result).read_text(encoding="utf-8"))
            task = export_task(data, args.entry, out_path=args.out)
            _emit({"task": str(Path(args.out)), "task_id": task["task_id"]})
        elif args.command == "engine":
            _emit({"engine": runtime.resolve_engine()})
    except (OSError, ValueError, RuntimeError, KeyError) as exc:
        print(f"bugfix-loop: error: {exc}", file=sys.stderr)

 succeeded in 159ms:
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
    factory = client_factory or (
        lambda project_path, timeout: UloopClient(project_path=project_path, timeout=timeout)
    )
    client = factory(project_path=cwd or None, timeout=timeout)
    status = client.status()
    if status.get("Ready") is not True:
        raise UloopError(
            "Unity editor is not ready for uloop-probe "
            f"(status={status}); open the project in Unity and enable uloop first"
        )
    client.run("version")
    client.run("focus-window")
    deadline = time.monotonic() + timeout
    texts: list[str] = []
    try:
        client.run("compile", "--force-recompile")
        client.run("control-play-mode", "--action", "Play")
        first = client.run("execute-dynamic-code", cmd)
        texts.append(_result_text(first) or str(first))
        if "Start(" in cmd:
            # Async probe: collect all ReadReport() outputs until idle or
            # deadline; a first PASS must not hide a later FAIL (#32 rev44).
            idle = 0
            saw_report = False
            while time.monotonic() < deadline:
                report = client.run("execute-dynamic-code", "ReadReport()")
                text = _result_text(report) or str(report)
                if text and (not texts or text != texts[-1]):
                    texts.append(text)
                    saw_report = True
                    idle = 0
                else:
                    idle += 1
                    if saw_report and idle >= 2:
                        break
                time.sleep(poll_interval)
        else:
            fail, _passed, total = parse_probe_result("\n".join(texts))
            if total == 0:
                texts.append("no probe verdict found (expected PASS/FAIL lines)")
    finally:
        # Stop Play mode; never kill the Unity process.
        try:
            client.run("control-play-mode", "--action", "Stop")
        except UloopError:
            pass

    output = "\n".join(texts)
    if max_output is not None:
        output = output[-max_output:]
    fail, _passed, total = parse_probe_result(output)
    exit_code = fail if fail else (0 if total else 1)
    return exit_code, output


register_test_adapter("uloop-probe", uloop_probe_adapter)

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n -A 35 -B 5 "def safe_repo_path" src/bugfix_loop/tools.py; rg -n "test_(batch_never_writes_inside_the_target_repo|preflight_failure_never_becomes_pass|stop_is_called_when_play_fails|async_reports_do_not_stop_on_first_pass|batch_id_rejects_path_separators)" tests/test_batch.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 162ms:
70:    def test_batch_never_writes_inside_the_target_repo(self):
92:    def test_batch_id_rejects_path_separators(self):
222:    def test_preflight_failure_never_becomes_pass(self):
237:    def test_stop_is_called_when_play_fails(self):
254:    def test_async_reports_do_not_stop_on_first_pass(self):

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "safe_repo_path" src/bugfix_loop; $x=Get-Content src/bugfix_loop/tools.py; $x[0..135] | ForEach-Object { $_ }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 188ms:
src/bugfix_loop\batch.py:155:    from .tools import safe_repo_path
src/bugfix_loop\batch.py:174:                workdir = str(safe_repo_path(str(sandbox), rel))
src/bugfix_loop\runner.py:38:from .tools import patch_unavailable_reason, safe_repo_path
src/bugfix_loop\runner.py:913:        safe_repo_path(str(repo), rel)
src/bugfix_loop\tool_agent.py:29:from .tools import grep_repo, read_text, safe_repo_path
src/bugfix_loop\tool_agent.py:131:        target = safe_repo_path(repo, rel)
src/bugfix_loop\tools.py:65:safe_repo_path = _repo.safe_repo_path
src/bugfix_loop\nodes.py:31:    safe_repo_path,
src/bugfix_loop\nodes.py:191:            resolved = safe_repo_path(repo, normalized)
src/bugfix_loop\nodes.py:259:            path = safe_repo_path(repo, rel)
src/bugfix_loop\nodes.py:508:                safe_repo_path(sandbox_str, rel)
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

codex
閸欘亣顕伴梾鏃傤瀲閻ㄥ嫬鍙ч柨顔跨珶閻ｅ矂娓剁憰浣瑰瘻閳ユ粌鎳℃禒銈堝厴閸氾箓鈧啫鍤?sandbox閳ユ繆鐦庢导甯窗閻滅増婀侀崶鐐茬秺閸欘亝绁撮惄绋款嚠鐠侯垰绶為崘娆忓弳/閸掔娀娅庨敍灞兼崲閹?shell 娴犲秴褰查弰鎯х础閹稿洤鐣鹃惄顔界垼娴犳挸绨辩紒婵嗩嚠鐠侯垰绶為妴鍌氭礈濮濄倖鍨滄导姘Ω M1 閻ㄥ嫰娈х粋缁樺⒔鐞涘奔绗岄惇鐔割劀閻ㄥ嫬鍟撴穱婵囧Б閸掑棗绱戦崚銈呯暰閿涙稑鍙炬担娆忓敶鐎涙ê鐎烽崶鐐茬秺閸欘垯浜掗崷銊ょ瑝閸掓稑缂撻弬鍥︽閻ㄥ嫭鍎忛崘鍏哥瑓閹笛嗩攽閵?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$env:PYTHONDONTWRITEBYTECODE='"'1'; python -B -c \"import importlib.util, pathlib, unittest; spec=importlib.util.spec_from_file_location('rev45_test_batch','tests/test_batch.py'); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); names=['test_preflight_failure_never_becomes_pass','test_stop_is_called_when_play_fails','test_async_reports_do_not_stop_on_first_pass','test_batch_id_rejects_path_separators']; suite=unittest.TestSuite(m.UloopProbeTests(n) if n in dir(m.UloopProbeTests) else m.BatchMatrixTests(n) for n in names); result=unittest.TextTestRunner(verbosity=2).run(suite); raise SystemExit(not result.wasSuccessful())\"" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 409ms:
test_preflight_failure_never_becomes_pass (rev45_test_batch.UloopProbeTests.test_preflight_failure_never_becomes_pass) ... ok
test_stop_is_called_when_play_fails (rev45_test_batch.UloopProbeTests.test_stop_is_called_when_play_fails) ... ok
test_async_reports_do_not_stop_on_first_pass (rev45_test_batch.UloopProbeTests.test_async_reports_do_not_stop_on_first_pass) ... ok
test_batch_id_rejects_path_separators (rev45_test_batch.BatchMatrixTests.test_batch_id_rejects_path_separators) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.001s

OK

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$env:PYTHONDONTWRITEBYTECODE='"'1'; python -B -c \"import sys; from pathlib import Path; sys.path.insert(0,'src'); from bugfix_loop.batch import BatchMatrix, run_batch; root=Path.cwd().resolve(); matrix=BatchMatrix.from_dict({'batch_id':'review45','repo':str(root),'entries':[{'id':'x','cmd':'echo x'}]}); expected='must not be inside the target repository';\\ntry:\\n run_batch(matrix,out_dir=root/'_review45_should_not_be_created')\\nexcept ValueError as exc:\\n assert expected in str(exc), str(exc); print('nested output rejected before any output directory creation')\\nelse:\\n raise AssertionError('nested output was accepted')\"" in E:\_Proj\LangGraphProj\bugfix-loop
 exited 1 in 152ms:
  File "<string>", line 1
    import sys; from pathlib import Path; sys.path.insert(0,'src'); from bugfix_loop.batch import BatchMatrix, run_batch; root=Path.cwd().resolve(); matrix=BatchMatrix.from_dict({'batch_id':'review45','repo':str(root),'entries':[{'id':'x','cmd':'echo x'}]}); expected='must not be inside the target repository';\ntry:\n run_batch(matrix,out_dir=root/'_review45_should_not_be_created')\nexcept ValueError as exc:\n assert expected in str(exc), str(exc); print('nested output rejected before any output directory creation')\nelse:\n raise AssertionError('nested output was accepted')
                                                                                                                                                                                                                                                                                                                        ^
SyntaxError: unexpected character after line continuation character

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$env:PYTHONDONTWRITEBYTECODE='"'1'; python -B -c @'
import sys
from pathlib import Path
sys.path.insert(0, 'src')
from bugfix_loop.batch import BatchMatrix, run_batch
root = Path.cwd().resolve()
matrix = BatchMatrix.from_dict({'batch_id': 'review45', 'repo': str(root), 'entries': [{'id': 'x', 'cmd': 'echo x'}]})
try:
    run_batch(matrix, out_dir=root / '_review45_should_not_be_created')
except ValueError as exc:
    assert 'must not be inside the target repository' in str(exc), str(exc)
    print('nested output rejected before output directory creation')
else:
    raise AssertionError('nested output was accepted')
'@" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 283ms:
nested output rejected before output directory creation

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Test-Path -LiteralPath '_review45_should_not_be_created'; rg -n \"LIVE_ADAPTERS|repo_root =|out = Path\\(out_dir\\)|must not be inside|sandbox = stack|workdir =|Path\\(tempfile.gettempdir\\)|default: <home>\" src/bugfix_loop/batch.py src/bugfix_loop/cli.py; rg -n \"client.run\\(\\\"version\\\"\\)|client.run\\(\\\"focus-window\\\"\\)|try:|finally:|ReadReport|idle >= 2|Stop\\\"\" src/bugfix_loop/uloop_probe.py; rg -n \"def test_batch_never_writes_inside_the_target_repo|def test_batch_id_rejects_path_separators|def test_preflight_failure_never_becomes_pass|def test_stop_is_called_when_play_fails|def test_async_reports_do_not_stop_on_first_pass\" tests/test_batch.py" in E:\_Proj\LangGraphProj\bugfix-loop
 exited 1 in 174ms:
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$paths=@('"'src/bugfix_loop/batch.py','src/bugfix_loop/cli.py','src/bugfix_loop/uloop_probe.py','tests/test_batch.py'); Select-String -Path "'$paths -Pattern '"'LIVE_ADAPTERS|repo_root =|must not be inside|repo_sandbox\\(|workdir =|tempfile.gettempdir|default: <home>|client.run\\(\"version\"\\)|client.run\\(\"focus-window\"\\)|ReadReport\\(\\)|idle >= 2|action\", \"Stop\"|def test_batch_never_writes_inside_the_target_repo|def test_batch_id_rejects_path_separators|def test_preflight_failure_never_becomes_pass|def test_stop_is_called_when_play_fails|def test_async_reports_do_not_stop_on_first_pass' | ForEach-Object { '{0}:{1}: {2}' -f "'$_.Path, $_.LineNumber, $_.Line.Trim() }; '"'nested-output-test-path-exists=' + (Test-Path -LiteralPath '_review45_should_not_be_created')" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 156ms:
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:24: LIVE_ADAPTERS = frozenset({"uloop-probe"})
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:157: repo_root = Path(matrix.repo).expanduser().resolve()
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:161: f"batch output {out} must not be inside the target repository {repo_root}"
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:167: sandbox = stack.enter_context(repo_sandbox(repo_root))
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:169: live = entry.adapter in LIVE_ADAPTERS
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:171: workdir = str(Path(entry.cwd).resolve() if entry.cwd else repo_root)
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:174: workdir = str(safe_repo_path(str(sandbox), rel))
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\cli.py:91: batch.add_argument("--out", metavar="DIR", help="output directory (default: <home>/.bugfix-loop/batches/<batch_id>)")
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\cli.py:144: else Path(tempfile.gettempdir()) / "bugfix-batches" / matrix.batch_id
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:51: waits and calls ``ReadReport()`` until a verdict appears.  A missing or
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:66: client.run("version")
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:67: client.run("focus-window")
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:76: # Async probe: collect all ReadReport() outputs until idle or
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:81: report = client.run("execute-dynamic-code", "ReadReport()")
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:89: if saw_report and idle >= 2:
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:99: client.run("control-play-mode", "--action", "Stop")
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:70: def test_batch_never_writes_inside_the_target_repo(self):
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:92: def test_batch_id_rejects_path_separators(self):
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:168: if code == "ReadReport()" and self.reports:
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:211: self.assertTrue(any("ReadReport()" in call for call in client.calls))
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:222: def test_preflight_failure_never_becomes_pass(self):
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:237: def test_stop_is_called_when_play_fails(self):
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:254: def test_async_reports_do_not_stop_on_first_pass(self):
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:261: if "execute-dynamic-code" in args and args[-1] == "ReadReport()":
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:262: self.calls.append("ReadReport()")
nested-output-test-path-exists=False

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Select-String -Path 'src/bugfix_loop/batch.py','src/bugfix_loop/tools.py','src/bugfix_loop/uloop_probe.py','tests/test_batch.py' -Pattern 'code, output = adapter|entry.cmd,|shell=True|def test_batch_never|before =|polluted.txt|del sentinel.txt|after =|test_async_reports_do_not|queue =|test_preflight_failure|test_stop_is_called|idle = 0|saw_report = False|idle += 1|test_batch_id_rejects' | ForEach-Object { '{0}:{1}: {2}' -f "'$_.Path, $_.LineNumber, $_.Line.Trim() }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 161ms:
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:177: "cmd": entry.cmd,
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:193: code, output = adapter(
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:194: entry.cmd,
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\tools.py:116: shell=True,
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:78: idle = 0
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:79: saw_report = False
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:86: idle = 0
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:70: def test_batch_never_writes_inside_the_target_repo(self):
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:74: before = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:80: {"id": "writer", "cmd": "echo polluted > polluted.txt"},
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:81: {"id": "clear", "cmd": "del sentinel.txt"},
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:87: after = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:92: def test_batch_id_rejects_path_separators(self):
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:222: def test_preflight_failure_never_becomes_pass(self):
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:237: def test_stop_is_called_when_play_fails(self):
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:254: def test_async_reports_do_not_stop_on_first_pass(self):
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:258: self.queue = ["[FooProbe] PASS", "[FooProbe] FAIL"]

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Select-String -Path 'src/bugfix_loop/uloop_probe.py','src/bugfix_loop/batch.py','src/bugfix_loop/cli.py' -Pattern '"'^'"\\s*try:','"'^'"\\s*finally:','client.run\\(\"compile\"','control-play-mode.*Play','execute-dynamic-code\", cmd','repo_root in out.parents','repo_sandbox\\(repo_root\\)','Path\\(tempfile.gettempdir\\(\\)\\)' | ForEach-Object { '{0}:{1}: {2}' -f "'$_.Path, $_.LineNumber, $_.Line.Trim() }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 170ms:
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:70: try:
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:71: client.run("compile", "--force-recompile")
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:72: client.run("control-play-mode", "--action", "Play")
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:73: first = client.run("execute-dynamic-code", cmd)
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:96: finally:
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\uloop_probe.py:98: try:
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:159: if out == repo_root or repo_root in out.parents:
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:167: sandbox = stack.enter_context(repo_sandbox(repo_root))
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:191: try:
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\cli.py:34: try:
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\cli.py:109: try:
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\cli.py:144: else Path(tempfile.gettempdir()) / "bugfix-batches" / matrix.batch_id

codex
VERDICT: adjust

| 妞ゅ湱娲?| 閻樿埖鈧?| 鐠囦焦宓?|
|---|---|---|
| M1 | **OPEN** | 姒涙顓?cwd 閹稿洤鎮?`repo_sandbox` 閸擃垱婀伴敍灞肩波閸愬懓绶崙杞扮窗鐞氼偅瀚嗛敍瀛婰I 姒涙顓绘潏鎾冲毉娑旂喎鍑￠悽銊ч兇缂佺喍澶嶉弮鍓佹窗瑜版洩绱癧batch.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:157>)閵嗕箷cli.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/cli.py:144>)閵嗗倷绲鹃幍褑顢戦弮鏈电矝閹跺﹤甯慨?`entry.cmd` 娴溿倗绮?shell閿涙矖run_cmd` 娴ｈ法鏁?`shell=True`閿涙瓟batch.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:193>)閵嗕箷tools.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/tools.py:116>)閵嗗倸鎳℃禒銈呭讲閻劎绮风€电鐭惧鍕晸閸忋儳娲伴弽鍥︾波閿涘本澧嶆禒銉ュ閺?cwd 閺堫剝闊╂稉宥堝厴娣囨繆鐦夐惄顔界垼娴犳挸褰х拠姹団偓鍌滃箛閺堝鎻╅悡褍娲栬ぐ鎺戝涧鐟曞棛娲婇惄绋款嚠鐠侯垰绶為崘娆忓弳閸滃苯鍨归梽銈忕窗[test_batch.py](<E:/_Proj/LangGraphProj/bugfix-loop/tests/test_batch.py:70>)閵嗗倸褰熸径?CLI `--out` help 娴犲秴鍟撻弮褏娈?home 鐠侯垰绶為敍姝攃li.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/cli.py:91>)閵?|
| M2 | **CLOSED** | `version` 閸?`focus-window` 閻╁瓨甯撮幍褑顢戦敍宀勬晩鐠囶垯绱伴崥鎴滅瑐娴肩姵鎸遍敍姝攗loop_probe.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/uloop_probe.py:66>)閵嗗倸顕惔鏂挎礀瑜版帡鈧俺绻冮妴?|
| M3 | **CLOSED** | compile閵嗕赋lay閵嗕躬xecute 娴ｅ秳绨?`try` 娑擃叏绱漇top 閸?`finally`閿涙瓟uloop_probe.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/uloop_probe.py:70>)閵嗕揪lay 婢惰精瑙︽禒宥堢殶閻?Stop 閻ㄥ嫬娲栬ぐ鎺椻偓姘崇箖閵?|
| M4 | **CLOSED** | 瀵倹顒為幎銉ユ啞瀵邦亞骞嗘导姘辨埛缂侇厽鏁归梿鍡樺Г閸涘绱濇潻鐐电敾娑撱倛鐤嗛弮鐘虫煀閸愬懎顔愰崥搴′粻濮濐澁绱癧uloop_probe.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/uloop_probe.py:78>)閵嗕揪ASS閳墯AIL 閸ョ偛缍婇柅姘崇箖閿涘本娓剁紒鍫濆灲缁绢潿鈧?|
| OPTIONAL | **CLOSED** | `batch_id` 閺嶏繝鐛欓幏鎺旂卜 `..` 閸滃矁鐭惧鍕瀻闂呮梻顑侀敍娑橆嚠鎼存柨娲栬ぐ鎺椻偓姘崇箖閿涙瓟batch.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:64>)閵嗕箷test_batch.py](<E:/_Proj/LangGraphProj/bugfix-loop/tests/test_batch.py:92>)閵?|

閺堫剝鐤嗛幍褑顢戞禍?M2閵嗕府3閵嗕府4閵嗕副PTIONAL 閸ユ稐閲滈崘鍛摠閸ㄥ娲栬ぐ鎺炵礉閸у洭鈧俺绻冮敍娑楃瘍閻╁瓨甯存宀冪槈娴滃棔绮ㄩ崘鍛扮翻閸戦缚鐭惧鍕窗閸︺劌鍨卞铏规窗瑜版洖澧犵悮顐ｅ珕缂佹縿鈧倸褰х拠鑽ゅ箚婢у啩绗呴張顏囩箥鐞涘奔绱伴崚娑樼紦娑撳瓨妞傞弬鍥︽閸?sandbox 閸擃垱婀伴惃?M1 韫囶偆鍙庡ù瀣槸閿涘奔绡冮張顏堝櫢鐠烘垵鍙忛柌蹇擃殰娴犺翰鈧?tokens used
54,472
VERDICT: adjust

| 妞ゅ湱娲?| 閻樿埖鈧?| 鐠囦焦宓?|
|---|---|---|
| M1 | **OPEN** | 姒涙顓?cwd 閹稿洤鎮?`repo_sandbox` 閸擃垱婀伴敍灞肩波閸愬懓绶崙杞扮窗鐞氼偅瀚嗛敍瀛婰I 姒涙顓绘潏鎾冲毉娑旂喎鍑￠悽銊ч兇缂佺喍澶嶉弮鍓佹窗瑜版洩绱癧batch.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:157>)閵嗕箷cli.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/cli.py:144>)閵嗗倷绲鹃幍褑顢戦弮鏈电矝閹跺﹤甯慨?`entry.cmd` 娴溿倗绮?shell閿涙矖run_cmd` 娴ｈ法鏁?`shell=True`閿涙瓟batch.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:193>)閵嗕箷tools.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/tools.py:116>)閵嗗倸鎳℃禒銈呭讲閻劎绮风€电鐭惧鍕晸閸忋儳娲伴弽鍥︾波閿涘本澧嶆禒銉ュ閺?cwd 閺堫剝闊╂稉宥堝厴娣囨繆鐦夐惄顔界垼娴犳挸褰х拠姹団偓鍌滃箛閺堝鎻╅悡褍娲栬ぐ鎺戝涧鐟曞棛娲婇惄绋款嚠鐠侯垰绶為崘娆忓弳閸滃苯鍨归梽銈忕窗[test_batch.py](<E:/_Proj/LangGraphProj/bugfix-loop/tests/test_batch.py:70>)閵嗗倸褰熸径?CLI `--out` help 娴犲秴鍟撻弮褏娈?home 鐠侯垰绶為敍姝攃li.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/cli.py:91>)閵?|
| M2 | **CLOSED** | `version` 閸?`focus-window` 閻╁瓨甯撮幍褑顢戦敍宀勬晩鐠囶垯绱伴崥鎴滅瑐娴肩姵鎸遍敍姝攗loop_probe.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/uloop_probe.py:66>)閵嗗倸顕惔鏂挎礀瑜版帡鈧俺绻冮妴?|
| M3 | **CLOSED** | compile閵嗕赋lay閵嗕躬xecute 娴ｅ秳绨?`try` 娑擃叏绱漇top 閸?`finally`閿涙瓟uloop_probe.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/uloop_probe.py:70>)閵嗕揪lay 婢惰精瑙︽禒宥堢殶閻?Stop 閻ㄥ嫬娲栬ぐ鎺椻偓姘崇箖閵?|
| M4 | **CLOSED** | 瀵倹顒為幎銉ユ啞瀵邦亞骞嗘导姘辨埛缂侇厽鏁归梿鍡樺Г閸涘绱濇潻鐐电敾娑撱倛鐤嗛弮鐘虫煀閸愬懎顔愰崥搴′粻濮濐澁绱癧uloop_probe.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/uloop_probe.py:78>)閵嗕揪ASS閳墯AIL 閸ョ偛缍婇柅姘崇箖閿涘本娓剁紒鍫濆灲缁绢潿鈧?|
| OPTIONAL | **CLOSED** | `batch_id` 閺嶏繝鐛欓幏鎺旂卜 `..` 閸滃矁鐭惧鍕瀻闂呮梻顑侀敍娑橆嚠鎼存柨娲栬ぐ鎺椻偓姘崇箖閿涙瓟batch.py](<E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:64>)閵嗕箷test_batch.py](<E:/_Proj/LangGraphProj/bugfix-loop/tests/test_batch.py:92>)閵?|

閺堫剝鐤嗛幍褑顢戞禍?M2閵嗕府3閵嗕府4閵嗕副PTIONAL 閸ユ稐閲滈崘鍛摠閸ㄥ娲栬ぐ鎺炵礉閸у洭鈧俺绻冮敍娑楃瘍閻╁瓨甯存宀冪槈娴滃棔绮ㄩ崘鍛扮翻閸戦缚鐭惧鍕窗閸︺劌鍨卞铏规窗瑜版洖澧犵悮顐ｅ珕缂佹縿鈧倸褰х拠鑽ゅ箚婢у啩绗呴張顏囩箥鐞涘奔绱伴崚娑樼紦娑撳瓨妞傞弬鍥︽閸?sandbox 閸擃垱婀伴惃?M1 韫囶偆鍙庡ù瀣槸閿涘奔绡冮張顏堝櫢鐠烘垵鍙忛柌蹇擃殰娴犺翰鈧?
OpenAI Codex v0.179.0
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: max
reasoning summaries: none
session id: 01a2bc6d-5114-7b91-829f-7edb03abd934
--------
user
缁楊剙娲撻崡浣稿彋鏉烆喖鐣鹃崥鎴濐槻鐎光槄绱檙ev46閿涘绱伴崣顏堢崣鐠?rev45 閻?M1閿涘牏绮风€电鐭惧鍕晸閸ョ偟娲伴弽鍥︾波閿涘妲搁崥锕€鍙ч梻顓溾偓鍌滄纯閹恒儴顕板銉ょ稊閸栨亽鈧?娣囶喖顦查敍?- batch.run_batch 鐎靛綊娼?live entry閿涘矁瀚?entry.cmd 閺傚洦婀伴崠鍛儓閻╊喗鐖ｆ禒鎾崇氨缂佹繂顕捄顖氱窞閿涘牊顒?閸欏秵鏋╅弶鐘辫⒈缁夊秴鑸板蹇ョ礉婢堆冪毈閸愭瑤绗夐弫蹇斿妳閿涘绱濋惄瀛樺复閸?FAIL 楠炲墎绮伴崙?"batch is read-only: command references the target repository absolute path" 閹绘劗銇氶敍灞肩瑝閹笛嗩攽閸涙垝鎶ら妴?- cli.py --out help 閺囧瓨鏌婃稉铏归兇缂佺喍澶嶉弮鍓佹窗瑜版洑绗屾禒鎾愁樆鐟曚焦鐪伴妴?- 閸ョ偛缍?test_batch_never_writes_inside_the_target_repo 閺傛澘顤?abs-writer閿涘牏绮风€电鐭惧鍕晸閸忋儱鎳℃禒銈忕礆閿涘本鏌囩懛鈧拠銉┿€?FAIL 娑撴梻娲伴弽鍥︾波韫囶偆鍙庢稉宥呭綁閵?閸╄櫣鍤庨敍姝厃thon 閸忋劑鍣?326 tests OK閿? skip閿涘绱眛est_batch 15 OK閵?鏉堟挸鍤敍姝廍RDICT: go | adjust | no-go閿涙背1 CLOSED/OPEN + 鐠囦焦宓侀妴?

codex
閹存垳绱伴惄瀛樺复濡偓閺?`batch.run_batch`閵嗕竼LI help 閸滃本鏌婃晶鐐叉礀瑜版帞鏁ゆ笟瀣剁礉闁插秶鍋ｇ涵顔款吇缂佹繂顕捄顖氱窞鐠囧棗鍩嗛弰顖氭儊鐟曞棛娲婂锝呭冀閺傛粍娼稉搴°亣鐏忓繐鍟撻敍灞借嫙娑撴梹瀚ら幋顏勫絺閻㈢喎婀崨鎴掓姢閹笛嗩攽閸撳秲鈧?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "def run_batch|batch is read-only|test_batch_never_writes_inside_the_target_repo|--out|abs-writer" .' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 170ms:
.\tests\test_batch.py:70:    def test_batch_never_writes_inside_the_target_repo(self):
.\tests\test_batch.py:83:                            "id": "abs-writer",
.\tests\test_batch.py:93:            self.assertIn("read-only", by_id["abs-writer"]["output"])
.\tests\test_batch.py:305:                code = cli.main(["--home", str(root), "batch", "--matrix", str(matrix), "--out", str(out)])
.\tests\test_batch.py:312:                    ["batch-export", "--result", str(out / "matrix.json"), "--entry", "bad", "--out", str(task_path)]
.\README.md:89:| `bugfix-loop run --task PATH [--thread-id ID] [--auto-approve] [--max-attempts N] [--out FILE]` | 鐠烘垳绔存稉顏冩崲閸斺槄绱濋崑婊冩躬闂傘劎顩﹂幋鏍矒閹?|
.\scripts\opencode_env.py:18:    python scripts/opencode_env.py --out .env --force
.\scripts\opencode_env.py:219:    parser.add_argument("--out", default=".env", help="output file (default: .env)")
.\scripts\opencode_env.py:220:    parser.add_argument("--force", action="store_true", help="overwrite an existing --out file")
.\acceptance\24-batch\README.md:13:.venv\Scripts\bugfix-loop.exe batch-export --result "$env:TEMP\bugfix-batches\offline-matrix\matrix.json" --entry shell-fail --out "$env:TEMP\bugfix-batches\exported.json"
.\src\bugfix_loop\cli.py:42:    if out:  # write first: a failing --out must not print a success-looking JSON
.\src\bugfix_loop\cli.py:66:    run.add_argument("--out", metavar="FILE", help="also write the result JSON here")
.\src\bugfix_loop\cli.py:91:    batch.add_argument("--out", metavar="DIR", help="output directory (default: system temp/bugfix-batches/<batch_id>; must be outside the target repo)")
.\src\bugfix_loop\cli.py:98:    batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
.\src\bugfix_loop\batch.py:141:def run_batch(
.\src\bugfix_loop\batch.py:203:                    f"batch is read-only: command references the target repository "

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/batch.py | Select-Object -Skip 130 -First 105' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content tests/test_batch.py | Select-Object -Skip 55 -First 65; Get-Content src/bugfix_loop/cli.py | Select-Object -Skip 78 -First 20' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short; git diff -- src/bugfix_loop/batch.py src/bugfix_loop/cli.py tests/test_batch.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 206ms:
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

 succeeded in 192ms:
            self.assertEqual(by_id["ok"]["status"], "PASS")
            self.assertEqual(by_id["bad"]["exit"], 3)
            self.assertEqual(by_id["skip"]["output"], "skipped by explicit skip_if")
            for row in result["results"]:
                self.assertTrue(Path(row["artifact"]).is_file())

    def test_all_green_exit_code_is_zero(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            matrix = batch_mod.BatchMatrix.from_dict(
                {"batch_id": "green", "repo": tmp, "entries": [{"id": "ok", "cmd": "echo ok"}]}
            )
            result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
            self.assertEqual(result["exit_code"], 0)

    def test_batch_never_writes_inside_the_target_repo(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            root = Path(tmp)
            (root / "sentinel.txt").write_text("unchanged", encoding="utf-8")
            before = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
            matrix = batch_mod.BatchMatrix.from_dict(
                {
                    "batch_id": "readonly",
                    "repo": str(root),
                    "entries": [
                        {"id": "writer", "cmd": "echo polluted > polluted.txt"},
                        {"id": "clear", "cmd": "del sentinel.txt"},
                        {
                            "id": "abs-writer",
                            "cmd": f'echo polluted > "{root.resolve() / "polluted.txt"}"',
                        },
                    ],
                }
            )
            result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
            self.assertEqual(result["counts"]["PASS"], 2)
            self.assertEqual(result["counts"]["FAIL"], 1)
            by_id = {row["id"]: row for row in result["results"]}
            self.assertIn("read-only", by_id["abs-writer"]["output"])
            after = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
            self.assertEqual(after, before)
            with self.assertRaises(ValueError):
                batch_mod.run_batch(matrix, out_dir=root / "reports")

    def test_batch_id_rejects_path_separators(self):
        for bad in ("../evil", "a/b", "a\\b", ".."):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    batch_mod.BatchMatrix.from_dict(
                        {"batch_id": bad, "repo": ".", "entries": [{"id": "a", "cmd": "echo x"}]}
                    )

    def test_export_task_from_failed_entry(self):
        with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
            out = Path(out_tmp) / "out"
            matrix = batch_mod.BatchMatrix.from_dict(
                {
                    "batch_id": "b",
                    "repo": tmp,
                    "entries": [
                        {"id": "bad", "cmd": "exit 2", "bug": "custom bug", "logs": "custom log"},
                        {"id": "skip", "cmd": "echo no", "skip_if": True},
                    ],
                }
            )
            result = batch_mod.run_batch(matrix, out_dir=out)
    )
    apply_cmd.add_argument("thread_id", type=_thread_id)
    apply_mode = apply_cmd.add_mutually_exclusive_group()
    apply_mode.add_argument(
        "--write", action="store_true", help="write the patch into the repo (needs allow_write)"
    )
    apply_mode.add_argument(
        "--revert", action="store_true", help="restore the repo from the backup manifest"
    )

    batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
    batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
    batch.add_argument("--out", metavar="DIR", help="output directory (default: system temp/bugfix-batches/<batch_id>; must be outside the target repo)")

    batch_export = sub.add_parser(
        "batch-export", help="export one batch entry as a bugfix-loop run task.json"
    )
    batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
    batch_export.add_argument("--entry", required=True, help="entry id")
    batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")

 succeeded in 291ms:
 M src/bugfix_loop/adapters.py
 M src/bugfix_loop/cli.py
?? acceptance/24-batch/
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV44.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV45.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV46.md
?? src/bugfix_loop/batch.py
?? src/bugfix_loop/uloop_probe.py
?? tests/test_batch.py
diff --git a/src/bugfix_loop/cli.py b/src/bugfix_loop/cli.py
index 6c504fe..6692cda 100644
--- a/src/bugfix_loop/cli.py
+++ b/src/bugfix_loop/cli.py
@@ -10,9 +10,11 @@ from __future__ import annotations
 import argparse
 import json
 import sys
+import tempfile
 from pathlib import Path
 
 from . import __version__, runtime
+from .batch import BatchMatrix, export_task, run_batch
 from .runner import apply as apply_thread
 from .runner import inspect as inspect_thread
 from .runner import resume as resume_thread
@@ -84,6 +86,17 @@ def build_parser() -> argparse.ArgumentParser:
         "--revert", action="store_true", help="restore the repo from the backup manifest"
     )
 
+    batch = sub.add_parser("batch", help="run a read-only PASS/FAIL/SKIP matrix")
+    batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
+    batch.add_argument("--out", metavar="DIR", help="output directory (default: system temp/bugfix-batches/<batch_id>; must be outside the target repo)")
+
+    batch_export = sub.add_parser(
+        "batch-export", help="export one batch entry as a bugfix-loop run task.json"
+    )
+    batch_export.add_argument("--result", required=True, metavar="FILE", help="matrix.json")
+    batch_export.add_argument("--entry", required=True, help="entry id")
+    batch_export.add_argument("--out", required=True, metavar="FILE", help="task.json path")
+
     sub.add_parser("engine", help="print the active graph engine")
 
     return parser
@@ -92,6 +105,7 @@ def build_parser() -> argparse.ArgumentParser:
 def main(argv=None) -> int:
     parser = build_parser()
     args = parser.parse_args(argv)
+    exit_code = 0
     try:
         if args.command == "run":
             if args.max_attempts is not None and args.max_attempts < 1:
@@ -122,6 +136,20 @@ def main(argv=None) -> int:
                 revert=args.revert,
             )
             _emit(result)
+        elif args.command == "batch":
+            matrix = BatchMatrix.from_file(args.matrix)
+            out = (
+                Path(args.out)
+                if args.out
+                else Path(tempfile.gettempdir()) / "bugfix-batches" / matrix.batch_id
+            )
+            result = run_batch(matrix, out_dir=out)
+            _emit(result)
+            exit_code = result["exit_code"]
+        elif args.command == "batch-export":
+            data = json.loads(Path(args.result).read_text(encoding="utf-8"))
+            task = export_task(data, args.entry, out_path=args.out)
+            _emit({"task": str(Path(args.out)), "task_id": task["task_id"]})
         elif args.command == "engine":
             _emit({"engine": runtime.resolve_engine()})
     except (OSError, ValueError, RuntimeError, KeyError) as exc:
@@ -130,4 +158,4 @@ def main(argv=None) -> int:
     except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
         print(f"bugfix-loop: error: {exc}", file=sys.stderr)
         return 1
-    return 0
+    return exit_code

codex
娴狅絿鐖滈柌灞藉嚒閸戣櫣骞囬柦鍫濐嚠缂佹繂顕捄顖氱窞鐎涙顑佹稉鑼畱閹凤附鍩呴崚鍡樻暜閿涘奔缍呮禍?adapter 鐠嬪啰鏁ゆ稊瀣閿涙稒鍨滅紒褏鐢婚弽绋款嚠鐠侯垰绶為崣妯圭秼閻ㄥ嫬鐤勯梽鍛邦洬閻╂牔浜掗崣濠冪ゴ鐠囨洘妲搁崥锕佸厴鐠囦焦妲戦垾婊勫珕缂佹繀绗栭張顏勫晸閸忋儮鈧縿鈧?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/batch.py | Select-Object -First 145' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV45.md; Get-Content docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV46.md' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'Get-Content src/bugfix_loop/adapters.py | Select-Object -First 220' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 210ms:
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

 succeeded in 216ms:
"""Test adapter registry.

A *test adapter* is the execution strategy for ``test_cmd`` / ``build_cmd``:
the built-in ``shell`` adapter keeps the historical behaviour
(``subprocess`` with ``shell=True``), and engine/browser/device adapters
(registered by later iterations) can add preparation, cleanup or device
locking around the same interface.

Adapter signature::

    adapter(cmd: str, *, cwd: str, timeout: int,
            max_output: int | None = 20_000) -> tuple[int, str]

returning ``(exit_code, combined_output)`` exactly like
:func:`bugfix_loop.tools.run_cmd`.  ``max_output=None`` asks for the full
output (the verify node archives it and keeps only the tail in state).
"""

from __future__ import annotations

import hashlib
import os
import re
import shlex
import shutil
import tempfile
import threading
import time
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Callable

from .tools import DEFAULT_TIMEOUT, run_cmd

TestAdapter = Callable[..., "tuple[int, str]"]

_ADAPTERS: dict[str, TestAdapter] = {}

#: Adapters whose module registers itself on import (keeps optional
#: dependencies out of the core import path).
_LAZY_TEST_ADAPTER_MODULES = {
    "wechat-devtools": "bugfix_loop.wechat",
    "uloop-probe": "bugfix_loop.uloop_probe",
}


def register_test_adapter(name: str, adapter: TestAdapter) -> None:
    """Register (or replace) an adapter under ``name``."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError(f"adapter name must be a non-empty string, got {name!r}")
    if not callable(adapter):
        raise ValueError(f"adapter {name!r} is not callable")
    _ADAPTERS[name.strip()] = adapter


def get_test_adapter(name: str) -> TestAdapter:
    """Look up an adapter by name; unknown names raise ``ValueError``."""
    try:
        return _ADAPTERS[name]
    except KeyError:
        module_name = _LAZY_TEST_ADAPTER_MODULES.get(name)
        if module_name:
            import importlib

            try:
                importlib.import_module(module_name)  # registers itself
            except ImportError:
                pass
            if name in _ADAPTERS:
                return _ADAPTERS[name]
        known = ", ".join(sorted(_ADAPTERS)) or "<none>"
        raise ValueError(
            f"unknown test adapter: {name!r} (registered: {known})"
        ) from None


def adapter_names() -> list[str]:
    return sorted(_ADAPTERS)


def run_shell_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """The built-in adapter: plain shell execution (historical behaviour)."""
    return run_cmd(cmd, cwd=cwd, timeout=timeout, max_output=max_output)


register_test_adapter("shell", run_shell_adapter)


# --------------------------------------------------------------------------- #
# engine adapters
# --------------------------------------------------------------------------- #
#
# An engine adapter resolves the toolchain entry point, guarantees the flags a
# headless/CI run needs, and parses the machine-readable report afterwards.
# The task's ``test_cmd`` stays the source of truth for *what* to run; the
# adapter only normalises *how*.
#
# Note on the verification sandbox: these commands run against a throw-away
# copy of the repo.  Editors that hold the real project open (Unity Play Mode,
# Cocos preview) cannot be driven from that copy: their in-editor paths belong
# to the debug probe / manual verification, not to verify's red-green proof.

#: Environment variables overriding each toolchain entry point.
UNITY_ENV = "UNITY_EXE"
GODOT_ENV = "GODOT_EXE"
PLAYWRIGHT_ENV = "PLAYWRIGHT_CMD"

#: Leading executable token of a generic engine command (rewritten in place).
_UNITY_TOKEN = re.compile(r'^\s*(?:"[^"]*Unity(?:\.exe)?"|\S*Unity(?:\.exe)?)\b', re.I)
_GODOT_TOKEN = re.compile(r"^\s*godot4?\b", re.I)
_PLAYWRIGHT_TOKEN = re.compile(r"^\s*(?:npx\s+)?playwright\b", re.I)


def _resolve_tool(env_name: str, *candidates: str, hint: str) -> str:
    override = os.environ.get(env_name, "").strip()
    if override:
        return override
    for candidate in candidates:
        found = shutil.which(candidate)
        if found:
            return found
    raise ValueError(f"{hint} (or set {env_name})")


def find_unity() -> str:
    override = os.environ.get(UNITY_ENV, "").strip()
    if override:
        return override
    hub = Path(os.environ.get("PROGRAMFILES", r"C:\Program Files")) / "Unity" / "Hub" / "Editor"
    editors = sorted(hub.glob("*/Editor/Unity.exe"), reverse=True) if hub.is_dir() else []
    if editors:
        return str(editors[0])
    raise ValueError(
        f"Unity editor not found: install it via Unity Hub or set {UNITY_ENV}"
    )


def _quote_executable(executable: str) -> str:
    """Quote a bare path; leave an already-quoted command string untouched."""
    return executable if '"' in executable else f'"{executable}"'


def _rewrite_leading(cmd: str, pattern: re.Pattern, executable: str) -> str:
    """Replace the generic leading token with the resolved executable."""
    if pattern.match(cmd):
        # A lambda replacement: a path like ``E:\_Proj`` would be parsed as
        # a regex template (``bad escape \_``) if passed as a string.
        replacement = _quote_executable(executable)
        return pattern.sub(lambda _match: replacement, cmd, count=1)
    return cmd


def _ensure_flag(cmd: str, flag: str, value: str | None = None) -> str:
    # Both "-flag value" and "-flag=value" count as the flag being present.
    if re.search(rf"(^|\s){re.escape(flag)}(=|\s|$)", cmd):
        return cmd
    return f"{cmd} {flag}" + (f" {value}" if value is not None else "")


def _parse_unity_results(path: Path) -> dict | None:
    """Parsed summary of a Unity Test Framework results XML (or None)."""
    try:
        root = ET.parse(path).getroot()
    except (OSError, ET.ParseError):
        return None

    def _int(name):
        try:
            return int(root.get(name) or 0)
        except (TypeError, ValueError):
            return 0

    total = root.get("total") or root.get("testcasecount")
    return {"total": total, "passed": _int("passed"), "failed": _int("failed")}


def unity_batchmode_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Run the Unity Test Framework in batchmode against the sandbox copy.

    ``cmd`` is the Unity invocation (e.g. ``Unity -runTests -testPlatform
    EditMode``); missing batch flags, ``-projectPath`` and ``-testResults``
    are added.  Requires ``Library/`` to be excluded via ``.bugfixignore`` or
    a full reimport makes the run very slow.
    """
    executable = find_unity()
    command = _rewrite_leading(cmd.strip() or "Unity", _UNITY_TOKEN, executable)
    for flag in ("-batchmode", "-nographics"):
        command = _ensure_flag(command, flag)
    command = _ensure_flag(command, "-projectPath", ".")
    command = _ensure_flag(command, "-logFile", "-")
    results = Path(cwd) / "unity-test-results.xml"
    command = _ensure_flag(command, "-testResults", f'"{results}"')
    code, output = run_cmd(
        command,
        cwd=cwd,
        timeout=int(timeout),
        max_output=max_output,
    )
    report = _parse_unity_results(results) if results.is_file() else None
    if report is None:
        if code == 0:
            # We asked for a report: a clean exit without one proves nothing.
            code = 1
            output += "\nunity adapter: no parseable test report; treating the run as failed"
    else:
        output += (
            f"\nunity results: total={report['total']} "


codex
鐩墠鍙戠幇鏂板鍥炲綊鐢ㄤ緥瀵瑰簲鐨勪竴涓?FAIL 灏辨槸 `abs-writer`锛岃€屾嫤鎴垎鏀厛浜?`adapter_factory` 鍜?adapter 鎵ц銆傚啀鍙栧噯纭鍙凤紝纭 CLI help 鏂囨涓庢祴璇曟柇瑷€浣嶇疆鍚庣粰缁撹銆?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n -C 3 \"candidate.lower|batch is read-only|batch.add_argument\\(\\\"--out\\\"|abs-writer|counts\\]\\[\\\"FAIL\\\"\\]|before =|after =|read-only\" src/bugfix_loop/batch.py src/bugfix_loop/cli.py tests/test_batch.py" in E:\_Proj\LangGraphProj\bugfix-loop
 exited 1 in 181ms:
rg: unrecognized flag --out\|abs-writer|counts\]\[\FAIL\\]|before 

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'rg -n "batch.add_argument" src/bugfix_loop/cli.py' in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n \"candidate.lower|batch is read-only|abs-writer|before =|after =|counts\\[\\\"FAIL\\\"\\]\" src/bugfix_loop/batch.py tests/test_batch.py" in E:\_Proj\LangGraphProj\bugfix-loop
 exited 1 in 212ms:
rg: regex parse error:
    (?:candidate.lower|batch is read-only|abs-writer|before =|after =|counts\[\)
    ^
error: unclosed group

 succeeded in 234ms:
90:    batch.add_argument("--matrix", required=True, metavar="FILE", help="batch matrix JSON")
91:    batch.add_argument("--out", metavar="DIR", help="output directory (default: system temp/bugfix-batches/<batch_id>; must be outside the target repo)")

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Select-String -Path src/bugfix_loop/batch.py,tests/test_batch.py -Pattern 'candidate.lower','batch is read-only','abs-writer','before =','after =','counts[\"FAIL\"]' | ForEach-Object { \"{0}:{1}: {2}\" -f "'$_.Path, $_.LineNumber, $_.Line.Trim() }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 239ms:
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:191: candidate.lower() in entry.cmd.lower()
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:203: f"batch is read-only: command references the target repository "
E:\_Proj\LangGraphProj\bugfix-loop\src\bugfix_loop\batch.py:229: "counts": counts,
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:51: self.assertEqual(result["counts"], {"PASS": 1, "FAIL": 1, "SKIP": 1})
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:74: before = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:83: "id": "abs-writer",
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:90: self.assertEqual(result["counts"]["PASS"], 2)
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:91: self.assertEqual(result["counts"]["FAIL"], 1)
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:93: self.assertIn("read-only", by_id["abs-writer"]["output"])
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:94: after = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
E:\_Proj\LangGraphProj\bugfix-loop\tests\test_batch.py:308: self.assertEqual(payload["counts"]["FAIL"], 1)

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command '$n=0; Get-Content src/bugfix_loop/batch.py | ForEach-Object { $n++; if ($n -ge 178 -and $n -le 215) { "{0}: {1}" -f $n, $_ } }; $n=0; Get-Content tests/test_batch.py | ForEach-Object { $n++; if ($n -ge 70 -and $n -le 96) { "test_batch.py:{0}: {1}" -f $n, $_ } }' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 211ms:
178:                 "adapter": entry.adapter,
179:                 "cwd": workdir,
180:                 "sandbox": not live,
181:                 "status": "SKIP",
182:                 "exit": None,
183:                 "output": "",
184:                 "artifact": None,
185:                 "bug": entry.bug,
186:                 "logs": entry.logs,
187:             }
188:             if entry.skip_if:
189:                 row["output"] = "skipped by explicit skip_if"
190:             elif not live and any(
191:                 candidate.lower() in entry.cmd.lower()
192:                 for candidate in (
193:                     str(repo_root),
194:                     str(repo_root).replace("\\", "/"),
195:                     str(repo_root).replace("/", "\\"),
196:                 )
197:             ):
198:                 # A sandbox cwd is not enough: shell=True still lets an
199:                 # absolute path write back into the target repo (#32 rev45).
200:                 row["status"] = "FAIL"
201:                 row["exit"] = 1
202:                 row["output"] = (
203:                     f"batch is read-only: command references the target repository "
204:                     f"absolute path {repo_root}; use relative paths inside the matrix"
205:                 )
206:             else:
207:                 try:
208:                     adapter = adapter_factory(entry.adapter)
209:                     code, output = adapter(
210:                         entry.cmd,
211:                         cwd=workdir,
212:                         timeout=entry.timeout or DEFAULT_TIMEOUT,
213:                         max_output=None,
214:                     )
215:                     row["exit"] = code
test_batch.py:70:     def test_batch_never_writes_inside_the_target_repo(self):
test_batch.py:71:         with tempfile.TemporaryDirectory() as tmp, tempfile.TemporaryDirectory() as out_tmp:
test_batch.py:72:             root = Path(tmp)
test_batch.py:73:             (root / "sentinel.txt").write_text("unchanged", encoding="utf-8")
test_batch.py:74:             before = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
test_batch.py:75:             matrix = batch_mod.BatchMatrix.from_dict(
test_batch.py:76:                 {
test_batch.py:77:                     "batch_id": "readonly",
test_batch.py:78:                     "repo": str(root),
test_batch.py:79:                     "entries": [
test_batch.py:80:                         {"id": "writer", "cmd": "echo polluted > polluted.txt"},
test_batch.py:81:                         {"id": "clear", "cmd": "del sentinel.txt"},
test_batch.py:82:                         {
test_batch.py:83:                             "id": "abs-writer",
test_batch.py:84:                             "cmd": f'echo polluted > "{root.resolve() / "polluted.txt"}"',
test_batch.py:85:                         },
test_batch.py:86:                     ],
test_batch.py:87:                 }
test_batch.py:88:             )
test_batch.py:89:             result = batch_mod.run_batch(matrix, out_dir=Path(out_tmp) / "out")
test_batch.py:90:             self.assertEqual(result["counts"]["PASS"], 2)
test_batch.py:91:             self.assertEqual(result["counts"]["FAIL"], 1)
test_batch.py:92:             by_id = {row["id"]: row for row in result["results"]}
test_batch.py:93:             self.assertIn("read-only", by_id["abs-writer"]["output"])
test_batch.py:94:             after = {p.relative_to(root).as_posix(): p.stat().st_mtime_ns for p in root.rglob("*")}
test_batch.py:95:             self.assertEqual(after, before)
test_batch.py:96:             with self.assertRaises(ValueError):

codex
VERDICT: go  
M1: CLOSED

- [batch.py:190](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:190) 瀵归潪 live entry 妫€鏌ョ洰鏍囦粨璺緞鐨勫師濮嬨€佹鏂滄潬鍜屽弽鏂滄潬褰㈠紡锛屽苟瀵瑰懡浠や笌鍊欓€夎矾寰勭粺涓€灏忓啓姣旇緝銆?- [batch.py:200](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:200) 鍛戒腑鍚庤涓?`FAIL` 骞惰緭鍑烘寚瀹氬彧璇绘彁绀猴紱adapter 璋冪敤浣嶄簬鍚庣画鍒嗘敮锛屽洜姝ゅ懡浠や笉浼氭墽琛屻€?- [cli.py:91](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/cli.py:91) 鐨?`--out` help 宸茶鏄庨粯璁ゅ啓鍏ョ郴缁熶复鏃剁洰褰曪紝涓旇緭鍑虹洰褰曞繀椤讳綅浜庣洰鏍囦粨澶栥€?- [test_batch.py:83](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_batch.py:83) 澧炲姞 `abs-writer`锛涚敤渚嬫柇瑷€涓€椤?FAIL銆佽椤硅緭鍑哄惈 `read-only`锛屽苟鏍稿鎵ц鍓嶅悗鐩爣浠撳揩鐓т竴鑷达紙绗?74銆?4鈥?5 琛岋級銆?
鏈疆渚濇嵁宸ヤ綔鍖轰唬鐮佸拰鐢ㄤ緥鍋氬畾鍚戝鏍革紝鏈噸璺戞祴璇曪紱326/15 椤瑰熀绾挎寜浣犳彁渚涚殑淇℃伅璁板綍銆?tokens used
31,291
VERDICT: go  
M1: CLOSED

- [batch.py:190](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:190) 瀵归潪 live entry 妫€鏌ョ洰鏍囦粨璺緞鐨勫師濮嬨€佹鏂滄潬鍜屽弽鏂滄潬褰㈠紡锛屽苟瀵瑰懡浠や笌鍊欓€夎矾寰勭粺涓€灏忓啓姣旇緝銆?- [batch.py:200](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/batch.py:200) 鍛戒腑鍚庤涓?`FAIL` 骞惰緭鍑烘寚瀹氬彧璇绘彁绀猴紱adapter 璋冪敤浣嶄簬鍚庣画鍒嗘敮锛屽洜姝ゅ懡浠や笉浼氭墽琛屻€?- [cli.py:91](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/cli.py:91) 鐨?`--out` help 宸茶鏄庨粯璁ゅ啓鍏ョ郴缁熶复鏃剁洰褰曪紝涓旇緭鍑虹洰褰曞繀椤讳綅浜庣洰鏍囦粨澶栥€?- [test_batch.py:83](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_batch.py:83) 澧炲姞 `abs-writer`锛涚敤渚嬫柇瑷€涓€椤?FAIL銆佽椤硅緭鍑哄惈 `read-only`锛屽苟鏍稿鎵ц鍓嶅悗鐩爣浠撳揩鐓т竴鑷达紙绗?74銆?4鈥?5 琛岋級銆?
鏈疆渚濇嵁宸ヤ綔鍖轰唬鐮佸拰鐢ㄤ緥鍋氬畾鍚戝鏍革紝鏈噸璺戞祴璇曪紱326/15 椤瑰熀绾挎寜浣犳彁渚涚殑淇℃伅璁板綍銆?
