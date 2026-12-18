"""WeChat DevTools CLI wrapper (Windows).

The developer tools are a GUI program; everything scriptable goes through
``cli.bat`` in the install directory (the real entry is
``微信开发者工具.exe``, not the bundled nw.js runtime).  Two hard facts:

- the CLI needs the IDE's *service port* to be enabled, and
- a logged-out IDE blocks every command (``islogin`` reports it; the QR
  code must be scanned by the user, credentials never enter the loop).

This module only wraps the CLI.  Automation of a running mini-program goes
through ``miniprogram-automator`` (npm) on the ``auto`` WebSocket endpoint;
mini-games do not support the automator and have to use log probes.
"""

from __future__ import annotations

import contextlib
import json
import os
import re
from pathlib import Path

from .adapters import register_test_adapter
from .tools import DEFAULT_TIMEOUT, run_cmd

#: Environment variable pointing at the install directory.
WECHAT_DEVTOOLS_ENV = "WECHAT_DEVTOOLS_HOME"

#: Directories scanned when the environment variable is unset.
ROOT_CANDIDATES = tuple(
    str(path)
    for drive in ("C:", "D:", "E:")
    for path in (
        Path(drive + "\\Program Files (x86)\\Tencent"),
        Path(drive + "\\Program Files\\Tencent"),
    )
)

#: Directory name of the developer tools inside Tencent's install folder.
INSTALL_DIRNAME = "微信web开发者工具"


class WechatDevtoolsError(RuntimeError):
    """The developer tools are missing, logged out or failed."""


#: Characters that are unsafe inside one command-line argument (the CLI is
#: executed through cmd.exe, so these could break out of the argument).
_UNSAFE_ARG_CHARS = set('"&|<>^%!\r\n')


def _quote_cmd_arg(value) -> str:
    """Quote one CLI argument for cmd.exe; refuses shell metacharacters."""
    text = str(value)
    bad = sorted(set(text) & _UNSAFE_ARG_CHARS)
    if bad:
        raise WechatDevtoolsError(
            f"refusing unsafe WeChat CLI argument {text!r} "
            f"(contains {''.join(bad)!r})"
        )
    return f'"{text}"' if " " in text else text


def _login_from_output(output: str) -> bool:
    """True only for a JSON line with ``"login": true`` (fail closed).

    Line-based: banners around the JSON are tolerated, trailing garbage on
    the same line is not.
    """
    for line in output.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            data = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(data, dict) and data.get("login") is True:
            return True
    return False


def find_wechat_devtools(roots=None) -> Path:
    """Install directory: ``$WECHAT_DEVTOOLS_HOME`` first, then a scan."""
    override = os.environ.get(WECHAT_DEVTOOLS_ENV, "").strip()
    if override:
        home = Path(override)
        if not (home / "cli.bat").is_file():
            raise WechatDevtoolsError(f"no cli.bat under {WECHAT_DEVTOOLS_ENV}={home}")
        return home
    for root in roots if roots is not None else ROOT_CANDIDATES:
        candidate = Path(root) / INSTALL_DIRNAME
        if (candidate / "cli.bat").is_file():
            return candidate
    raise WechatDevtoolsError(
        "WeChat DevTools not found: set "
        f"{WECHAT_DEVTOOLS_ENV} to the install directory "
        "(the one containing cli.bat)"
    )


_WS_ENDPOINT_FIELD = re.compile(
    r"wsEndpoint[\"']?\s*[:=]\s*[\"']?(ws://[^\s\"',}\]]+)", re.IGNORECASE
)
_WS_URL = re.compile(r"ws://[^\s\"',}\]]+")

#: Punctuation the CLI may glue to a URL (sentence dots, JSON closers...).
_URL_TRAILING = ".,;)]}'\""


def parse_ws_endpoint(output: str) -> str:
    """The automator WebSocket endpoint printed by ``cli.bat auto``.

    The ``wsEndpoint`` field wins over any other ``ws://`` text in the
    output; JSON-escaped slashes (``ws:\\/\\/``) are decoded.  The printed
    endpoint is authoritative: the actual port may differ from the requested
    ``--auto-port``.
    """
    text = (output or "").replace("\\/", "/")
    match = _WS_ENDPOINT_FIELD.search(text)
    if match:
        return match.group(1).rstrip(_URL_TRAILING)
    fallback = _WS_URL.search(text)
    if fallback:
        return fallback.group(0).rstrip(_URL_TRAILING)
    raise WechatDevtoolsError(
        f"no wsEndpoint in the CLI output: {(output or '')[-2000:]}"
    )


class WechatDevtools:
    """Thin wrapper around ``cli.bat`` (run from the install directory)."""

    def __init__(self, home: str | Path | None = None, *, timeout: int = 120):
        self.home = Path(home) if home is not None else find_wechat_devtools()
        self.timeout = timeout

    def run(self, *args, timeout: int | None = None) -> tuple[int, str]:
        cli = self.home / "cli.bat"
        command = f'"{cli}" ' + " ".join(_quote_cmd_arg(arg) for arg in args)
        return run_cmd(
            command,
            cwd=str(self.home),
            timeout=timeout or self.timeout,
            max_output=None,
        )

    def is_logged_in(self) -> bool:
        code, output = self.run("islogin", timeout=min(self.timeout, 60))
        return code == 0 and _login_from_output(output)

    def open(self, project: str) -> tuple[int, str]:
        return self.run("open", "--project", project)

    def auto(self, project: str, auto_port: int) -> tuple[int, str]:
        return self.run("auto", "--project", project, "--auto-port", auto_port)

    def close(self, project: str) -> tuple[int, str]:
        return self.run("close", "--project", project)

    def automation(self, project: str, auto_port: int) -> str:
        """close → open → auto; returns the automator wsEndpoint.

        The caller owns the session and must close the project afterwards
        (or use :meth:`automation_session`).
        """
        self.close(project)
        code, output = self.open(project)
        if code != 0:
            raise WechatDevtoolsError(f"open failed (exit {code}): {output[-1000:]}")
        code, output = self.auto(project, auto_port)
        if code != 0:
            raise WechatDevtoolsError(f"auto failed (exit {code}): {output[-1000:]}")
        return parse_ws_endpoint(output)

    @contextlib.contextmanager
    def automation_session(self, project: str, auto_port: int):
        """Yield the automator wsEndpoint and always close the project."""
        try:
            yield self.automation(project, auto_port)
        finally:
            self.close(project)


# --------------------------------------------------------------------------- #
# mini-game log probe
# --------------------------------------------------------------------------- #
#
# The automator drives a mini-program's logic layer and page tree; mini-games
# (compileType: game) have no such layer, so evaluate/screenshot time out.
# Their runtime readings come from ``wx.getLogManager`` instead, which the
# simulator writes to:
#   <UserData>/<hash>/WeappSimulator/WeappFileSystem/<appidHash>/usr/miniprogramLog/log1
# The appid hash is derived from the project appid (changes with it), so the
# newest log file is located by mtime instead of guessing the hash.

#: Relative path of the simulator files inside one UserData hash directory.
MINIGAME_LOG_PARENT = ("WeappSimulator", "WeappFileSystem")


def find_minigame_log(user_data_dir: str | Path) -> Path | None:
    """Newest ``miniprogramLog`` file under one UserData hash directory."""
    root = Path(user_data_dir).joinpath(*MINIGAME_LOG_PARENT)
    if not root.is_dir():
        return None
    candidates = [
        path
        for path in root.glob("*/usr/miniprogramLog/log*")
        if path.is_file()
    ]
    if not candidates:
        return None
    # Deterministic tie-break: newest mtime, then the lexicographically
    # largest path (directory enumeration order is not stable).
    return max(candidates, key=lambda path: (path.stat().st_mtime, str(path)))


def read_minigame_log(
    user_data_dir: str | Path, *, max_bytes: int = 200_000
) -> str:
    """Tail of the newest mini-game log (UTF-8, replacement on bad bytes).

    Only ``max_bytes`` bytes are read from disk (never the whole file).
    """
    if isinstance(max_bytes, bool) or not isinstance(max_bytes, int) or max_bytes < 0:
        raise ValueError(f"max_bytes must be an int >= 0, got {max_bytes!r}")
    path = find_minigame_log(user_data_dir)
    if path is None:
        raise WechatDevtoolsError(
            f"no mini-game log under {Path(user_data_dir).joinpath(*MINIGAME_LOG_PARENT)}; "
            "run the mini-game once with wx.getLogManager().log(...) probes"
        )
    if max_bytes == 0:
        return ""
    with path.open("rb") as fh:
        fh.seek(0, os.SEEK_END)
        size = fh.tell()
        fh.seek(max(0, size - max_bytes))
        data = fh.read(max_bytes)  # the file may grow while we read: cap it
    return data.decode("utf-8", "replace")


def wechat_devtools_adapter(
    cmd: str,
    *,
    cwd: str,
    timeout: int = DEFAULT_TIMEOUT,
    max_output: int | None = 20_000,
):
    """Test adapter: require a usable, logged-in IDE, then run ``cmd``.

    The command itself is responsible for the automation session
    (``cli.bat auto`` + ``miniprogram-automator``); this adapter only proves
    the environment is usable instead of failing with a confusing CLI error.
    """
    try:
        devtools = WechatDevtools()
    except WechatDevtoolsError as exc:
        return 1, str(exc)
    if not devtools.is_logged_in():
        return 1, (
            "WeChat DevTools is not logged in (or its service port is closed): "
            "open the IDE, enable the service port and scan the QR code"
        )
    return run_cmd(cmd, cwd=cwd, timeout=timeout, max_output=max_output)


register_test_adapter("wechat-devtools", wechat_devtools_adapter)

__all__ = [
    "INSTALL_DIRNAME",
    "MINIGAME_LOG_PARENT",
    "WECHAT_DEVTOOLS_ENV",
    "WechatDevtools",
    "WechatDevtoolsError",
    "find_minigame_log",
    "find_wechat_devtools",
    "parse_ws_endpoint",
    "read_minigame_log",
    "wechat_devtools_adapter",
]