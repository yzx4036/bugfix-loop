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
