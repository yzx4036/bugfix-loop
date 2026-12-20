"""Read OpenCode's model configuration for ``BUGFIX_LLM_PROVIDER=opencode``.

OpenCode keeps providers in ``opencode.json(c)``::

    {"model": "<provider>/<model>",
     "provider": {"<id>": {"options": {"baseURL": "...", "apiKey": "{env:VAR}"}}}}

and API keys in ``auth.json``::

    {"<provider>": {"type": "api", "key": "..."}}

:func:`opencode_llm_env` maps that onto the ``BUGFIX_LLM_*`` names.  Secrets
are never printed or persisted: error messages name files, never values.
"""

from __future__ import annotations

import json
import os
import re
import uuid
from pathlib import Path
from urllib.parse import urlparse

ENV_PREFIX = "BUGFIX_LLM"

CONFIG_FILENAMES = ("opencode.json", "opencode.jsonc")

#: Built-in providers are not listed in opencode.json.  These gateway
#: endpoints were read from ``opencode debug config`` (2026-12-20) and are
#: overridden by ``BUGFIX_LLM_BASE_URL``.
KNOWN_BASE_URLS = {
    "opencode-go": "https://opencode.ai/inference/go/openai/v1",
}

#: The gateway sits behind Cloudflare, which rejects Python-urllib's UA.
DEFAULT_USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"

_ENV_REF = re.compile(r"\{env:([A-Za-z_][A-Za-z0-9_]*)\}")


def config_candidates(env=None) -> list[Path]:
    env = os.environ if env is None else env
    candidates: list[Path] = []
    config_dir = (env.get("OPENCODE_CONFIG_DIR") or "").strip()
    if config_dir:
        candidates += [Path(config_dir) / name for name in CONFIG_FILENAMES]
    xdg = env.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    candidates += [Path(xdg) / "opencode" / name for name in CONFIG_FILENAMES]
    return candidates


def find_config(env=None) -> Path:
    """First existing ``opencode.json(c)``; raises ``ValueError`` otherwise."""
    for path in config_candidates(env):
        if path.is_file():
            return path
    raise ValueError(
        "OpenCode config not found: expected opencode.json under "
        "$OPENCODE_CONFIG_DIR or $XDG_CONFIG_HOME/opencode"
    )


def auth_candidates(env=None) -> list[Path]:
    env = os.environ if env is None else env
    candidates = [Path.home() / ".local" / "share" / "opencode" / "auth.json"]
    local = (env.get("LOCALAPPDATA") or "").strip()
    if local:
        candidates.append(Path(local) / "opencode" / "auth.json")
    return candidates


def find_auth(env=None) -> Path | None:
    for path in auth_candidates(env):
        if path.is_file():
            return path
    return None


def _strip_jsonc(text: str) -> str:
    """Remove ``//`` / ``/* */`` comments and trailing commas (string-safe)."""
    out: list[str] = []
    index, length = 0, len(text)
    in_string = False
    while index < length:
        char = text[index]
        if in_string:
            out.append(char)
            if char == "\\" and index + 1 < length:
                out.append(text[index + 1])
                index += 2
                continue
            if char == '"':
                in_string = False
            index += 1
            continue
        if char == '"':
            in_string = True
            out.append(char)
            index += 1
            continue
        if char == "/" and index + 1 < length and text[index + 1] == "/":
            while index < length and text[index] not in "\r\n":
                index += 1
            continue
        if char == "/" and index + 1 < length and text[index + 1] == "*":
            end = text.find("*/", index + 2)
            index = length if end < 0 else end + 2
            continue
        if char in "}]":
            while out and out[-1] in " \t\r\n":
                out.pop()
            if out and out[-1] == ",":
                out.pop()
        out.append(char)
        index += 1
    return "".join(out)


def load_json_file(path: str | Path) -> dict:
    """Parse a JSON/JSONC file (comments and trailing commas tolerated)."""
    path = Path(path)
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        # Only the file name: absolute paths stay out of error messages.
        raise ValueError(
            f"cannot read {path.name}: {exc.strerror or 'I/O error'}"
        ) from None
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        try:
            data = json.loads(_strip_jsonc(text))
        except json.JSONDecodeError as exc:
            raise ValueError(f"cannot parse {path.name}: {exc}") from None
    if not isinstance(data, dict):
        raise ValueError(f"{path.name} must contain a JSON object")
    return data


def resolve_env_ref(value, env) -> str:
    """Resolve a ``{env:NAME}`` reference against ``env`` (else return as-is)."""
    text = str(value or "").strip()
    match = _ENV_REF.fullmatch(text)
    if match:
        return str(env.get(match.group(1), ""))
    return text


def _is_opencode_host(base_url: str) -> bool:
    """True only for opencode.ai itself or its subdomains."""
    host = (urlparse(str(base_url)).hostname or "").lower()
    return host == "opencode.ai" or host.endswith(".opencode.ai")


def _header_value(name: str, value) -> str:
    """Header values must not contain CR/LF."""
    text = str(value)
    if "\r" in text or "\n" in text:
        raise ValueError(f"{name} must not contain CR or LF")
    return text


def opencode_request_headers(base_url: str, env=None) -> dict:
    """Extra headers the OpenCode Go gateway requires (empty elsewhere).

    Cloudflare in front of the gateway rejects Python-urllib's user agent,
    and requests without ``x-opencode-session`` are refused with
    ``MissingSessionID`` (both verified against the live endpoint).
    """
    env = os.environ if env is None else env
    if not _is_opencode_host(base_url):
        return {}
    headers = {
        "User-Agent": _header_value(
            "BUGFIX_LLM_USER_AGENT",
            env.get(f"{ENV_PREFIX}_USER_AGENT") or DEFAULT_USER_AGENT,
        )
    }
    session = (env.get(f"{ENV_PREFIX}_SESSION_ID") or "").strip()
    headers["x-opencode-session"] = _header_value(
        "BUGFIX_LLM_SESSION_ID", session or str(uuid.uuid4())
    )
    return headers


def opencode_llm_env(
    env=None, *, config_path=None, auth_path=None
) -> dict:
    """``BUGFIX_LLM_*`` values matching OpenCode's current model.

    Raises ``ValueError`` with an actionable message when the configuration
    cannot be turned into a usable client (missing baseURL, missing key,
    oauth credentials...).  Credential values never appear in the message.
    """
    env = os.environ if env is None else env
    config = load_json_file(config_path or find_config(env))

    provider_name, _, model = str(config.get("model") or "").partition("/")
    if not provider_name:
        raise ValueError(
            "OpenCode config has no 'model' entry (expected 'provider/model')"
        )
    providers = config.get("provider") or {}
    if not isinstance(providers, dict):
        raise ValueError("OpenCode config 'provider' must be a JSON object")
    provider = providers.get(provider_name) or {}
    if not isinstance(provider, dict):
        raise ValueError(f"OpenCode provider {provider_name!r} must be a JSON object")
    options = provider.get("options") or {}
    if not isinstance(options, dict):
        raise ValueError(f"OpenCode provider {provider_name!r} 'options' must be an object")
    models = provider.get("models") or {}
    if not isinstance(models, dict):
        raise ValueError(f"OpenCode provider {provider_name!r} 'models' must be an object")

    base_url = resolve_env_ref(options.get("baseURL"), env)
    if not base_url:
        base_url = (env.get(f"{ENV_PREFIX}_BASE_URL") or "").strip()
    if not base_url:
        base_url = KNOWN_BASE_URLS.get(provider_name, "")
    if not base_url:
        raise ValueError(
            f"OpenCode provider {provider_name!r} has no baseURL in its config "
            f"(built-in providers are not listed); set {ENV_PREFIX}_BASE_URL"
        )

    api_key = resolve_env_ref(options.get("apiKey"), env)
    if not api_key:
        path = Path(auth_path) if auth_path else find_auth(env)
        if path is not None:
            entry = load_json_file(path).get(provider_name) or {}
            if isinstance(entry, dict):
                kind = entry.get("type")
                if kind == "oauth":
                    raise ValueError(
                        f"OpenCode provider {provider_name!r} uses oauth credentials "
                        f"in {path.name}; oauth is not supported here, "
                        f"set {ENV_PREFIX}_API_KEY"
                    )
                if kind == "api":
                    api_key = str(entry.get("key") or "")
    if not api_key:
        raise ValueError(
            f"no API key for OpenCode provider {provider_name!r} "
            f"(checked the environment, opencode.json and auth.json); "
            f"set {ENV_PREFIX}_API_KEY"
        )

    if not model:
        model = next(iter(models), "")
    if not model:
        model = (env.get(f"{ENV_PREFIX}_MODEL") or "").strip()
    if not model:
        raise ValueError(
            f"no model for OpenCode provider {provider_name!r}; "
            f"set {ENV_PREFIX}_MODEL"
        )

    return {
        f"{ENV_PREFIX}_PROVIDER": "openai-compatible",
        f"{ENV_PREFIX}_BASE_URL": base_url,
        f"{ENV_PREFIX}_API_KEY": api_key,
        f"{ENV_PREFIX}_MODEL": model,
    }


__all__ = [
    "CONFIG_FILENAMES",
    "DEFAULT_USER_AGENT",
    "KNOWN_BASE_URLS",
    "auth_candidates",
    "config_candidates",
    "find_auth",
    "find_config",
    "load_json_file",
    "opencode_llm_env",
    "opencode_request_headers",
    "resolve_env_ref",
]
