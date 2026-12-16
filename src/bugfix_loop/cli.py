"""Command line interface for bugfix-loop.

Output contract for other agents (三锻): JSON on stdout with ``indent=2``,
errors on stderr with exit code 1, thread state under
``<home>/.bugfix-loop/threads/<thread_id>/state.json``.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__, runtime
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

    sub.add_parser("engine", help="print the active graph engine")

    return parser


def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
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
        elif args.command == "engine":
            name, _end, _graph = runtime.resolve_engine()
            _emit({"engine": name})
    except (OSError, ValueError, RuntimeError, KeyError) as exc:
        print(f"bugfix-loop: error: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:  # noqa: BLE001 - never leak a traceback to the CLI contract
        print(f"bugfix-loop: error: {exc}", file=sys.stderr)
        return 1
    return 0
