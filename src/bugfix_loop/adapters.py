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

from typing import Callable

from .tools import DEFAULT_TIMEOUT, run_cmd

TestAdapter = Callable[..., "tuple[int, str]"]

_ADAPTERS: dict[str, TestAdapter] = {}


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

__all__ = [
    "TestAdapter",
    "adapter_names",
    "get_test_adapter",
    "register_test_adapter",
    "run_shell_adapter",
]
