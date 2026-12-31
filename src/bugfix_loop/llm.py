"""LLM adapter layer (compatibility shim over ``loop_graph_core.llm``).

Three providers, selected by ``BUGFIX_LLM_PROVIDER`` (default: mock when no
API key is configured, otherwise openai-compatible):

  - ``openai-compatible``: any OpenAI-style ``/chat/completions`` endpoint
    (DeepSeek, DashScope, vLLM, LM Studio, ...) via urllib, no SDK needed.
  - ``anthropic``: Anthropic Messages API via urllib.
  - ``mock``: deterministic offline outputs so the whole graph runs with no
    network and no key.  Used for tests and demos.
  - ``opencode``: reuse the provider/model configured in OpenCode itself
    (see :mod:`bugfix_loop.opencode_config`).

Transport, error classification, retries and ``.env`` loading live in the
framework; this module keeps the project's ``BUGFIX_LLM_*`` environment prefix,
the historical class names and the business mock fixtures.

Config resolution order: environment variables > ``.env`` file in the
project root > defaults.
"""

from __future__ import annotations

import base64
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

from loop_graph_core.llm import (
    ANTHROPIC_BASE_URL,
    AnthropicLLM as _AnthropicLLM,
    ChatLLM,
    LLMError,
    LLMPermanentError,
    LLMResponseError,
    LLMTransientError,
    MockChatLLM,
    OpenAICompatLLM as _OpenAICompatLLM,
    chat_from_env,
    env_names,
    llm_max_retries,
    load_env,
    tag_of as _tag_of,
)
from loop_graph_core.llm import (
    llm_timeout as _framework_llm_timeout,
)

#: This project's environment prefix (kept for backwards compatibility).
ENV_PREFIX = "BUGFIX_LLM"

#: The node-facing interface: ``complete(system, user, *, json_mode) -> str``.
LLM = ChatLLM


class MockLLM(MockChatLLM):
    """Deterministic offline responses keyed by the node's system prompt tag."""

    # Each entry is matched by a tag the node puts at the start of its system
    # prompt, e.g. ``[classify]``.  Keeping the mapping here means the nodes
    # use exactly the same code path for mock and real models.
    _RESPONSES = {
        "classify": {
            "category": "logic",
            "severity": "medium",
            "suspects": ["src/compute.py"],
            "summary": "off-by-one in score calculation",
        },
        "locate": {
            "hypothesis": "score() indexes records without bounds check",
            "suspects": ["src/compute.py", "tests/test_compute.py"],
            "evidence": ["IndexError in stack trace", "no guard in score()"],
        },
        "repro": (
            "```python\n"
            "from src.compute import score\n"
            "assert score([1]) == 1  # raises IndexError on empty tail\n"
            "```"
        ),
        "fix": (
            "```diff\n"
            "--- a/src/compute.py\n"
            "+++ b/src/compute.py\n"
            "@@ -4,2 +4,4 @@\n"
            " def score(records):\n"
            "+    if not records:\n"
            "+        return 0\n"
            "     return records[0] + len(records[1:])\n"
            "```"
        ),
        "review": {
            "verdict": "pass",
            "notes": "guard clause addresses the IndexError; no behaviour change for non-empty input",
        },
    }

    def __init__(self) -> None:
        super().__init__(self._RESPONSES)


class OpenAICompatLLM(_OpenAICompatLLM):
    """OpenAI-compatible provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``.

    ``extra_headers`` are added to every request (the OpenCode Go gateway
    needs a browser user agent and an ``x-opencode-session`` header).
    """

    def __init__(self, *args, max_retries: int | None = None, extra_headers=None, **kwargs) -> None:
        if max_retries is None:
            max_retries = llm_max_retries(ENV_PREFIX)
        self.extra_headers = dict(extra_headers or {})
        super().__init__(*args, max_retries=max_retries, **kwargs)

    def _request(self, system: str, user: str, *, json_mode: bool, stream: bool):
        request = super()._request(system, user, json_mode=json_mode, stream=stream)
        for name, value in self.extra_headers.items():
            request.add_header(name, value)
        return request


class AnthropicLLM(_AnthropicLLM):
    """Anthropic provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``."""

    def __init__(self, *args, max_retries: int | None = None, **kwargs) -> None:
        if max_retries is None:
            max_retries = llm_max_retries(ENV_PREFIX)
        super().__init__(*args, max_retries=max_retries, **kwargs)


def llm_timeout() -> float:
    """Single-request timeout from ``BUGFIX_LLM_TIMEOUT`` (seconds)."""
    return _framework_llm_timeout(ENV_PREFIX)


# --------------------------------------------------------------------------- #
# OpenCode server (subscription) plumbing
# --------------------------------------------------------------------------- #

def _service_registration() -> dict:
    """``{hostname, password}`` from OpenCode's service registration file."""
    candidates: list[Path] = []
    config_dir = os.environ.get("OPENCODE_CONFIG_DIR", "").strip()
    if config_dir:
        candidates.append(Path(config_dir) / "service.json")
    xdg = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    candidates.append(Path(xdg) / "opencode" / "service.json")
    for path in candidates:
        if path.is_file():
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                return {}
            return data if isinstance(data, dict) else {}
    return {}


def _service_url() -> str:
    """Server URL printed by ``opencode service status`` (empty on failure)."""
    executable = shutil.which("opencode") or "opencode"
    try:
        proc = subprocess.run(
            [executable, "service", "status"],
            capture_output=True,
            text=True,
            timeout=30,
            encoding="utf-8",
            errors="replace",
        )
    except (OSError, subprocess.TimeoutExpired):
        return ""
    match = re.search(r"https?://\S+", proc.stdout or "")
    return match.group(0).strip() if match else ""


def _service_auth(registration: dict | None = None) -> str:
    """Authorization header for the local server (``Basic opencode:<pw>``)."""
    explicit = (os.environ.get("LOOP_OPENCODE_AUTH") or "").strip()
    if explicit:
        return explicit
    data = _service_registration() if registration is None else registration
    password = str(data.get("password") or "")
    if not password:
        return ""
    token = base64.b64encode(f"opencode:{password}".encode("utf-8")).decode("ascii")
    return f"Basic {token}"


#: Aliases for the subscription free model (the model id expected by the
#: local OpenCode server is ``provider/model``).
MODEL_ALIASES = {
    "subq": "opencode-go/subq-savant-1.4-free",
    "subq-savant": "opencode-go/subq-savant-1.4-free",
    "subq-savant-1.4-free": "opencode-go/subq-savant-1.4-free",
}

#: Explicit values that mean "do not send a model field; use the server default".
DEFAULT_MODEL_MARKERS = frozenset({"default", "auto", "server-default"})


def _opencode_model() -> str:
    """``provider/model`` from the bugfix env or OpenCode's own config.

    An alias (e.g. ``subq``) is expanded; ``default`` / ``auto`` leaves the
    model out of the request so the local server chooses its own configured
    model (#31 item 5). An empty override keeps the historical config fallback.
    """
    override = (os.environ.get(f"{ENV_PREFIX}_MODEL") or "").strip()
    if override.lower() in DEFAULT_MODEL_MARKERS:
        return ""
    if override in MODEL_ALIASES:
        return MODEL_ALIASES[override]
    if override:
        if override.count("/") != 1 or any(not part.strip() for part in override.split("/")):
            raise ValueError(
                f"BUGFIX_LLM_MODEL must be 'provider/model', an alias "
                f"({', '.join(sorted(MODEL_ALIASES))}), or 'default': got {override!r}"
            )
        return override
    try:
        from .opencode_config import find_config, load_json_file

        return str(load_json_file(find_config()).get("model") or "")
    except ValueError:
        return ""


def opencode_model_hint(message: str) -> str:
    """Append actionable guidance to an opencode-server model error (#31 item 5)."""
    text = str(message or "")
    if "ModelNotFoundError" not in text and "404" not in text:
        return text
    if "opencode-server" not in text and "opencode" not in text.lower():
        return text
    return (
        text
        + "\nHint: the running opencode server's model catalog may be stale. "
        "Retry, run `opencode service restart` and confirm the id with "
        "`opencode api get /api/model`, or set BUGFIX_LLM_MODEL=default "
        "so the server chooses its own configured model."
    )


def get_llm() -> LLM:
    """Build the LLM from the environment (see module docstring).

    The mock provider keeps this project's business fixtures: a bare framework
    mock would return free text and the nodes expect structured JSON.
    """
    load_env()
    names = env_names(ENV_PREFIX)
    provider = (os.environ.get(names["provider"]) or "").strip().lower()
    api_key = (os.environ.get(names["api_key"]) or "").strip()
    if not provider:
        provider = "openai-compatible" if api_key else ""
    if not provider:
        # #31 item 4: never silently fall back to fixed mock responses.
        raise ValueError(
            "no LLM provider configured: set BUGFIX_LLM_PROVIDER "
            "(e.g. opencode / openai-compatible) or explicitly "
            "BUGFIX_LLM_PROVIDER=mock for offline fixtures"
        )
    if provider == "mock":
        return MockLLM()
    if provider == "opencode":
        # Subscription model through the local OpenCode server: the login
        # check and the generate endpoint live in the framework.
        from loop_graph_core.subscription import OpenCodeServerLLM

        registration = _service_registration()
        base_url = (os.environ.get("LOOP_OPENCODE_SERVER_URL") or "").strip() or _service_url()
        auth = _service_auth(registration)
        return OpenCodeServerLLM(
            base_url=base_url or None,
            model=_opencode_model() or None,
            headers={"Authorization": auth} if auth else {},
        )
    return chat_from_env(prefix=ENV_PREFIX)


__all__ = [
    "ANTHROPIC_BASE_URL",
    "ENV_PREFIX",
    "LLM",
    "LLMError",
    "LLMPermanentError",
    "LLMResponseError",
    "LLMTransientError",
    "AnthropicLLM",
    "MockLLM",
    "OpenAICompatLLM",
    "env_names",
    "get_llm",
    "llm_timeout",
    "load_env",
]
