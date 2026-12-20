#!/usr/bin/env python3
"""Export an OpenCode provider configuration as bugfix-loop ``.env`` values.

Reads OpenCode's ``opencode.json`` (``model`` + ``provider`` definitions) and
``auth.json`` (provider credentials), then writes::

    BUGFIX_LLM_PROVIDER=openai-compatible
    BUGFIX_LLM_BASE_URL=...
    BUGFIX_LLM_API_KEY=...
    BUGFIX_LLM_MODEL=...

The API key is never printed: the summary shows only its length.

Usage::

    python scripts/opencode_env.py                    # provider from "model"
    python scripts/opencode_env.py --provider deepseek --model deepseek-v4-pro
    python scripts/opencode_env.py --out .env --force
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ENV_PREFIX = "BUGFIX_LLM"

#: Built-in OpenCode providers are not listed in opencode.json; this gateway
#: endpoint comes from ``opencode debug config`` (2026-12-20).
KNOWN_BASE_URLS = {"opencode-go": "https://opencode.ai/inference/go/openai/v1"}

_ENV_REF = re.compile(r"\{env:([A-Za-z_][A-Za-z0-9_]*)\}")


def opencode_config_path() -> Path:
    candidates: list[Path] = []
    config_dir = os.environ.get("OPENCODE_CONFIG_DIR", "").strip()
    if config_dir:
        candidates += [Path(config_dir) / "opencode.json", Path(config_dir) / "opencode.jsonc"]
    xdg = os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    candidates += [
        Path(xdg) / "opencode" / "opencode.json",
        Path(xdg) / "opencode" / "opencode.jsonc",
    ]
    for path in candidates:
        if path.is_file():
            return path
    raise SystemExit(
        "error: opencode.json not found (set OPENCODE_CONFIG_DIR or XDG_CONFIG_HOME)"
    )


def auth_path() -> Path | None:
    candidates = [
        Path.home() / ".local" / "share" / "opencode" / "auth.json",
        Path(os.environ.get("LOCALAPPDATA", "") or ".") / "opencode" / "auth.json",
    ]
    for path in candidates:
        if path.is_file():
            return path
    return None


def load_json(path: Path) -> dict:
    """Parse JSON/JSONC (comments and trailing commas tolerated)."""
    text = path.read_text(encoding="utf-8")
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        try:
            data = json.loads(_strip_jsonc(text))
        except json.JSONDecodeError as exc:
            raise SystemExit(f"error: cannot parse {path.name}: {exc}") from None
    if not isinstance(data, dict):
        raise SystemExit(f"error: {path.name} must contain a JSON object")
    return data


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


def resolve_env_ref(value, env) -> str:
    """Resolve ``{env:NAME}`` references against ``env``."""
    text = str(value or "").strip()
    match = _ENV_REF.fullmatch(text)
    if match:
        return str(env.get(match.group(1), ""))
    return text


def build_env(config: dict, auth: dict, provider_name: str, model_name: str, env) -> dict:
    """Return the ``BUGFIX_LLM_*`` mapping for one provider/model."""
    providers = config.get("provider") or {}
    provider = providers.get(provider_name)
    if not isinstance(provider, dict):
        known = ", ".join(sorted(providers)) or "<none>"
        raise SystemExit(
            f"error: provider {provider_name!r} is not defined in opencode.json "
            f"(defined: {known})"
        )
    options = provider.get("options") or {}
    base_url = resolve_env_ref(options.get("baseURL"), env)
    if not base_url:
        base_url = str(env.get(f"{ENV_PREFIX}_BASE_URL", "") or "")
    if not base_url:
        base_url = KNOWN_BASE_URLS.get(provider_name, "")
    if not base_url:
        raise SystemExit(
            f"error: provider {provider_name!r} has no baseURL; "
            f"set {ENV_PREFIX}_BASE_URL manually"
        )
    api_key = resolve_env_ref(options.get("apiKey"), env)
    if not api_key and auth:
        entry = auth.get(provider_name) or {}
        if isinstance(entry, dict) and entry.get("type") == "api":
            api_key = str(entry.get("key") or "")
    if not api_key:
        raise SystemExit(
            f"error: no API key for provider {provider_name!r} "
            "(not in the environment, opencode.json or auth.json)"
        )
    models = provider.get("models") or {}
    model = model_name
    if not model and models:
        model = next(iter(models))
    if not model:
        raise SystemExit("error: no model name; pass --model")
    return {
        f"{ENV_PREFIX}_PROVIDER": "openai-compatible",
        f"{ENV_PREFIX}_BASE_URL": base_url,
        f"{ENV_PREFIX}_API_KEY": api_key,
        f"{ENV_PREFIX}_MODEL": model,
    }


def _git_ignored(path: Path) -> bool | None:
    """True/False when the parent is a git repo, None otherwise."""
    try:
        top = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            cwd=str(path.parent),
            capture_output=True,
            text=True,
        )
    except OSError:
        return None
    if top.returncode != 0:
        return None
    result = subprocess.run(
        ["git", "check-ignore", "-q", str(path)], cwd=str(path.parent)
    )
    return result.returncode == 0


def export_values(provider_name=None, model_name=None, env=None) -> dict:
    """BUGFIX_LLM_* values for one OpenCode provider/model (shared entry)."""
    env = os.environ if env is None else env
    config = load_json(opencode_config_path())
    default_provider, _, default_model = str(config.get("model") or "").partition("/")
    provider_name = provider_name or default_provider
    if not provider_name:
        raise SystemExit("error: no provider selected and opencode.json has no model")
    model_name = model_name or (
        default_model if provider_name == default_provider else ""
    )
    auth_file = auth_path()
    auth = load_json(auth_file) if auth_file else {}
    return build_env(config, auth, provider_name, model_name, env)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Export an OpenCode provider as bugfix-loop .env values."
    )
    parser.add_argument("--provider", help="provider id (default: from opencode.json model)")
    parser.add_argument("--model", help="model id (default: from opencode.json model)")
    parser.add_argument("--out", default=".env", help="output file (default: .env)")
    parser.add_argument("--force", action="store_true", help="overwrite an existing --out file")
    args = parser.parse_args(argv)

    values = export_values(args.provider, args.model)

    out = Path(args.out)
    if out.exists() and not args.force:
        raise SystemExit(f"error: {out} exists; use --force to overwrite")
    ignored = _git_ignored(out)
    if ignored is False:
        raise SystemExit(
            f"error: {out} is not git-ignored; add it to .gitignore first "
            "(the file contains an API key)"
        )
    out.write_text(
        "\n".join(f"{key}={value}" for key, value in values.items()) + "\n",
        encoding="utf-8",
    )
    if os.name != "nt":
        os.chmod(out, 0o600)
    summary = {k: v for k, v in values.items() if not k.endswith("API_KEY")}
    summary[f"{ENV_PREFIX}_API_KEY"] = f"<{len(values[f'{ENV_PREFIX}_API_KEY'])} chars>"
    print(f"wrote {out} (contains a secret: keep it out of version control)")
    for key, value in summary.items():
        print(f"  {key}={value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
