"""LLM adapter layer.

Three providers, selected by ``BUGFIX_LLM_PROVIDER`` (default: mock when no
API key is configured, otherwise openai-compatible):

  - ``openai-compatible``: any OpenAI-style ``/chat/completions`` endpoint
    (DeepSeek, DashScope, vLLM, LM Studio, ...) via urllib, no SDK needed.
  - ``anthropic``: Anthropic Messages API via urllib.
  - ``mock``: deterministic offline outputs so the whole graph runs with no
    network and no key.  Used for tests and demos.

Config resolution order: environment variables > ``.env`` file in the
project root > defaults.
"""

from __future__ import annotations

import json
import os
import re
import urllib.request
from pathlib import Path


# --------------------------------------------------------------------------- #
# .env loading (tiny, no python-dotenv dependency)
# --------------------------------------------------------------------------- #

def load_env(path: Path | None = None) -> None:
    """Load KEY=VALUE pairs from a .env file into os.environ (no override)."""
    path = path or Path.cwd() / ".env"
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key, value = key.strip(), value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


# --------------------------------------------------------------------------- #
# Base interface
# --------------------------------------------------------------------------- #

class LLM:
    """Minimal completion interface used by the graph nodes."""

    name: str = "llm"

    def complete(self, system: str, user: str, *, json_mode: bool = False) -> str:
        raise NotImplementedError


# --------------------------------------------------------------------------- #
# Mock provider
# --------------------------------------------------------------------------- #

class MockLLM(LLM):
    """Deterministic offline responses keyed by the node's system prompt tag."""

    name = "mock"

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
            "@@ -1,3 +1,5 @@\n"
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

    def complete(self, system: str, user: str, *, json_mode: bool = False) -> str:
        tag = _tag_of(system)
        payload = self._RESPONSES.get(tag, f"mock response for [{tag}]")
        if isinstance(payload, dict):
            return json.dumps(payload, ensure_ascii=False)
        return payload


def _tag_of(system: str) -> str:
    match = re.search(r"\[([a-z_]+)\]", system)
    return match.group(1) if match else "unknown"


# --------------------------------------------------------------------------- #
# OpenAI-compatible provider
# --------------------------------------------------------------------------- #

class OpenAICompatLLM(LLM):
    name = "openai-compatible"

    def __init__(self, base_url: str, api_key: str, model: str, timeout: int = 120):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.model = model
        self.timeout = timeout

    def complete(self, system: str, user: str, *, json_mode: bool = False) -> str:
        body = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "temperature": 0.2,
        }
        if json_mode:
            body["response_format"] = {"type": "json_object"}
        req = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=json.dumps(body).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"]


# --------------------------------------------------------------------------- #
# Anthropic provider
# --------------------------------------------------------------------------- #

class AnthropicLLM(LLM):
    name = "anthropic"

    def __init__(self, api_key: str, model: str, timeout: int = 120):
        self.api_key = api_key
        self.model = model
        self.timeout = timeout

    def complete(self, system: str, user: str, *, json_mode: bool = False) -> str:
        body = {
            "model": self.model,
            "max_tokens": 4096,
            "system": system,
            "messages": [{"role": "user", "content": user}],
        }
        req = urllib.request.Request(
            "https://api.anthropic.com/v1/messages",
            data=json.dumps(body).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "x-api-key": self.api_key,
                "anthropic-version": "2023-06-01",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return "".join(block.get("text", "") for block in data.get("content", []))


# --------------------------------------------------------------------------- #
# Factory
# --------------------------------------------------------------------------- #

def get_llm() -> LLM:
    """Build the LLM from the environment (see module docstring)."""
    load_env()
    provider = os.environ.get("BUGFIX_LLM_PROVIDER", "").strip().lower()
    api_key = os.environ.get("BUGFIX_LLM_API_KEY", "").strip()

    if not provider:
        provider = "openai-compatible" if api_key else "mock"

    if provider == "mock":
        return MockLLM()
    if provider == "anthropic":
        return AnthropicLLM(
            api_key=api_key or os.environ.get("ANTHROPIC_API_KEY", ""),
            model=os.environ.get("BUGFIX_LLM_MODEL", "claude-sonnet-4-5"),
        )
    if provider == "openai-compatible":
        return OpenAICompatLLM(
            base_url=os.environ.get("BUGFIX_LLM_BASE_URL", "https://api.openai.com/v1"),
            api_key=api_key or os.environ.get("OPENAI_API_KEY", ""),
            model=os.environ.get("BUGFIX_LLM_MODEL", "gpt-4o-mini"),
        )
    raise ValueError(f"unknown BUGFIX_LLM_PROVIDER: {provider}")
