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

import os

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
        provider = "openai-compatible" if api_key else "mock"
    if provider == "mock":
        return MockLLM()
    if provider == "opencode":
        # Reuse the model OpenCode itself is configured with.  The mapping is
        # passed explicitly so the key never lands in os.environ.
        from .opencode_config import opencode_llm_env, opencode_request_headers

        values = opencode_llm_env()
        base_url = values[f"{ENV_PREFIX}_BASE_URL"]
        return OpenAICompatLLM(
            base_url=base_url,
            api_key=values[f"{ENV_PREFIX}_API_KEY"],
            model=values[f"{ENV_PREFIX}_MODEL"],
            timeout=llm_timeout(),
            extra_headers=opencode_request_headers(base_url),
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
