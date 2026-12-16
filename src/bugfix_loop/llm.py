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

import http.client
import json
import math
import os
import random
import re
import time
import urllib.error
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
# Errors, retry policy and the shared POST helper
# --------------------------------------------------------------------------- #

DEFAULT_LLM_TIMEOUT = 120.0
DEFAULT_LLM_MAX_RETRIES = 2

#: HTTP statuses worth retrying (rate limits, upstream hiccups).
_TRANSIENT_STATUSES = frozenset({408, 425, 429, 500, 502, 503, 504})
#: HTTP statuses that retrying cannot fix (bad request, auth, missing route).
_PERMANENT_STATUSES = frozenset({400, 401, 403, 404, 422})

#: Indirection so tests can record/forbid real sleeping.
_sleep = time.sleep


class LLMError(RuntimeError):
    """Base class for LLM transport / response failures."""

    def __init__(self, message, *, provider=None, status=None, attempts=None):
        super().__init__(message)
        self.provider = provider
        self.status = status
        self.attempts = attempts


class LLMTransientError(LLMError):
    """Retryable failure: timeout, connection reset, 429 or 5xx."""


class LLMPermanentError(LLMError):
    """Non-retryable failure: bad request, auth failure, unknown route..."""


class LLMResponseError(LLMError):
    """The provider answered but the payload is not the expected shape."""


def _env_number(name: str, default, cast):
    raw = os.environ.get(name, "").strip()
    if not raw:
        return default
    try:
        value = cast(raw)
    except ValueError:
        return default
    if isinstance(value, float) and not math.isfinite(value):
        return default
    return value if value >= 0 else default


def _finite_timeout(value, default: float = DEFAULT_LLM_TIMEOUT) -> float:
    """Accept only finite, non-negative timeouts; anything else falls back."""
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    return number if math.isfinite(number) and number >= 0 else default


def llm_timeout() -> float:
    return float(_env_number("BUGFIX_LLM_TIMEOUT", DEFAULT_LLM_TIMEOUT, float))


def llm_max_retries() -> int:
    return int(_env_number("BUGFIX_LLM_MAX_RETRIES", DEFAULT_LLM_MAX_RETRIES, int))


def _backoff_delay(attempt: int, retry_after: str | None = None) -> float:
    """Seconds to wait before the next attempt (``attempt`` is 1-based)."""
    if retry_after:
        try:
            seconds = float(retry_after)
        except ValueError:
            seconds = None
        if seconds is not None:
            return max(0.0, min(8.0, seconds))
    return min(8.0, 0.5 * 2**attempt) + random.uniform(0.0, 0.1)


def _classify_status(status: int) -> type[LLMError]:
    """Only the documented transient statuses are retried; the rest fail fast."""
    if status in _TRANSIENT_STATUSES:
        return LLMTransientError
    return LLMPermanentError


def _annotate(exc: LLMError, provider: str, attempt: int) -> None:
    if exc.provider is None:
        exc.provider = provider
    if exc.attempts is None:
        exc.attempts = attempt


def _post_with_retry(req, timeout, *, provider: str, decoder):
    """POST ``req`` with error classification, retry and exponential backoff.

    Only transient failures are retried (``BUGFIX_LLM_MAX_RETRIES`` times,
    default 2); permanent and malformed-response errors fail immediately.
    """
    max_retries = llm_max_retries()
    timeout = _finite_timeout(timeout)
    attempt = 0
    while True:
        attempt += 1
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read()
        except urllib.error.HTTPError as exc:
            status = exc.code
            try:
                body = exc.read()  # HTTPError is a file object: read before close
            except Exception:  # noqa: BLE001 - the body is diagnostic only
                body = b""
            headers = exc.headers or {}
            retry_after = headers.get("Retry-After")
            exc.close()
            error_cls = _classify_status(status)
            detail = body[:300].decode("utf-8", "replace") or str(exc.reason)
            message = f"{provider}: HTTP {status}: {detail}"
            if error_cls is LLMPermanentError or attempt > max_retries:
                raise error_cls(
                    message, provider=provider, status=status, attempts=attempt
                ) from None
            _sleep(_backoff_delay(attempt, retry_after))
        except (
            urllib.error.URLError,
            TimeoutError,
            ConnectionError,
            http.client.HTTPException,
        ) as exc:
            reason = getattr(exc, "reason", exc)
            if attempt > max_retries:
                raise LLMTransientError(
                    f"{provider}: request failed after {attempt} attempt(s): {reason}",
                    provider=provider,
                    attempts=attempt,
                ) from exc
            _sleep(_backoff_delay(attempt))
        except LLMError as exc:
            _annotate(exc, provider, attempt)
            raise
        else:
            try:
                return decoder(raw)
            except LLMResponseError as exc:
                _annotate(exc, provider, attempt)
                raise


def _decode_openai(raw: bytes) -> str:
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise LLMResponseError(f"openai-compatible: response is not JSON: {exc}") from exc
    try:
        content = data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise LLMResponseError(
            "openai-compatible: response is missing choices[0].message.content"
        ) from exc
    if not isinstance(content, str):
        raise LLMResponseError(
            "openai-compatible: choices[0].message.content is not a string"
        )
    return content


def _decode_anthropic(raw: bytes) -> str:
    try:
        data = json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise LLMResponseError(f"anthropic: response is not JSON: {exc}") from exc
    blocks = data.get("content") if isinstance(data, dict) else None
    if not isinstance(blocks, list) or not blocks:
        raise LLMResponseError("anthropic: response is missing a non-empty content[]")
    parts = []
    for block in blocks:
        if not isinstance(block, dict):
            raise LLMResponseError("anthropic: content[] entries must be objects")
        text = block.get("text")
        if not isinstance(text, str):
            raise LLMResponseError(
                "anthropic: content[].text is missing or not a string"
            )
        parts.append(text)
    return "".join(parts)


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

    def __init__(
        self,
        base_url: str,
        api_key: str,
        model: str,
        timeout: float = DEFAULT_LLM_TIMEOUT,
    ):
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
        return _post_with_retry(
            req, self.timeout, provider=self.name, decoder=_decode_openai
        )


# --------------------------------------------------------------------------- #
# Anthropic provider
# --------------------------------------------------------------------------- #

ANTHROPIC_BASE_URL = "https://api.anthropic.com"


class AnthropicLLM(LLM):
    name = "anthropic"

    def __init__(
        self,
        api_key: str,
        model: str,
        timeout: float = DEFAULT_LLM_TIMEOUT,
        base_url: str = ANTHROPIC_BASE_URL,
    ):
        self.api_key = api_key
        self.model = model
        self.timeout = timeout
        # Overridable so tests can point at a local stub server.
        self.base_url = base_url.rstrip("/")

    def complete(self, system: str, user: str, *, json_mode: bool = False) -> str:
        body = {
            "model": self.model,
            "max_tokens": 4096,
            "system": system,
            "messages": [{"role": "user", "content": user}],
        }
        req = urllib.request.Request(
            f"{self.base_url}/v1/messages",
            data=json.dumps(body).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "x-api-key": self.api_key,
                "anthropic-version": "2023-06-01",
            },
            method="POST",
        )
        return _post_with_retry(
            req, self.timeout, provider=self.name, decoder=_decode_anthropic
        )


# --------------------------------------------------------------------------- #
# Factory
# --------------------------------------------------------------------------- #

def get_llm() -> LLM:
    """Build the LLM from the environment (see module docstring)."""
    load_env()
    provider = os.environ.get("BUGFIX_LLM_PROVIDER", "").strip().lower()
    api_key = os.environ.get("BUGFIX_LLM_API_KEY", "").strip()
    timeout = llm_timeout()

    if not provider:
        provider = "openai-compatible" if api_key else "mock"

    if provider == "mock":
        return MockLLM()
    if provider == "anthropic":
        return AnthropicLLM(
            api_key=api_key or os.environ.get("ANTHROPIC_API_KEY", ""),
            model=os.environ.get("BUGFIX_LLM_MODEL", "claude-sonnet-4-5"),
            timeout=timeout,
        )
    if provider == "openai-compatible":
        return OpenAICompatLLM(
            base_url=os.environ.get("BUGFIX_LLM_BASE_URL", "https://api.openai.com/v1"),
            api_key=api_key or os.environ.get("OPENAI_API_KEY", ""),
            model=os.environ.get("BUGFIX_LLM_MODEL", "gpt-4o-mini"),
            timeout=timeout,
        )
    raise ValueError(f"unknown BUGFIX_LLM_PROVIDER: {provider}")
