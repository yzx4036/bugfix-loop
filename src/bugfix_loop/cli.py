"""Command line interface for bugfix-loop.

Output contract for other agents (三锻): JSON on stdout with ``indent=2``,
errors on stderr with exit code 1, thread state under
``<home>/.bugfix-loop/threads/<thread_id>/state.json``.
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
from pathlib import Path

from . import __version__, runtime
from .llm import opencode_model_hint
from .batch import BatchMatrix, export_task, run_batch
from .runner import apply as apply_thread
from .runner import inspect as inspect_thread
from .runner import resume as resume_thread
from .runner import run_task, validate_thread_id


class Parser(argparse.ArgumentParser):
    """ArgumentParser that exits 1 (not argparse's 2) on usage errors."""

    def error(self, message):
        self.print_usage(sys.stderr)
        print(f"{self.prog}: error: {message}", file=sys.stderr)
        raise SystemExit(1)


def _thread_id(value: str) -> str:
    try:
        return validate_thread_id(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from exc


def _emit(payload: dict, out: str | None = None) -> None:
    text = json.dumps(payload, ensure_ascii=False, indent=2)
    if out:  # write first: a failing --out must not print a success-looking JSON
        Path(out).write_text(text + "\n", encoding="utf-8")
    print(text)


def build_parser() -> argparse.ArgumentParser:
    parser = Parser(
        prog="bugfix-loop",
        description="LangGraph bug-fix loop with a zero-dependency fallback engine.",
    )
    parser.add_argument(
        "--home",
        default=".",
        help="directory holding .bugfix-loop/threads (default: current directory)",
    )
    parser.add_argument("--version", action="version", version=f"bugfix-loop {__version__}")

    sub = parser.add_subparsers(dest="command", required=True)

    run = sub.add_parser("run", help="run a task file")
    run.add_argument("--task", required=True, metavar="PATH", help="task JSON file")
    run.add_argument("--thread-id", type=_thread_id, help="explicit thread id (default: generated)")
    run.add_argument("--auto-approve", action="store_true", help="skip the human gate")
    run.add_argument("--max-attempts", type=int, help="override task max_attempts")
    run.add_argument("--out", metavar="FILE", help="also write the result JSON here")

    resume = sub.add_parser("resume", help="approve or reject a gated thread")
    resume.add_argument("thread_id", type=_thread_id)
    decision = resume.add_mutually_exclusive_group(required=True)
    decision.add_argument("--approve", action="store_true", help="accept the patch")
    decision.add_argument("--reject", metavar="REASON", help="send the loop back for rework")

    inspect = sub.add_parser("inspect", help="show a thread summary")
    inspect.add_argument("thread_id", type=_thread_id)

    apply_cmd = sub.add_parser(
        "apply", help="preview / write / revert an approved thread's patch"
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
        print(f"bugfix-loop: error: {opencode_model_hint(str(exc))}", file=sys.stderr)
        return 1
    except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
        print(f"bugfix-loop: error: {opencode_model_hint(str(exc))}", file=sys.stderr)
        return 1
    return exit_code
