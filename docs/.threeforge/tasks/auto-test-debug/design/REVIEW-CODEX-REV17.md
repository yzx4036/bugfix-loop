OpenAI Codex v0.177.4
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a291c1-64ac-76a0-9dd2-f302119f1d3e
--------
user
绗崄涓冭疆鍥炲锛坮ev17锛夈€傚彧璇诲鏌?E:\_Proj\LangGraphProj\bugfix-loop 鏈彁浜ゅ伐浣滃尯涓殑鏈€鏂板閲忥紙#24 鐨?header 鏀寔锛夛細
- opencode_config.py锛欿NOWN_BASE_URLS锛坥pencode-go 鈫?https://opencode.ai/inference/go/openai/v1锛屾潵婧?opencode debug config锛夈€乷pencode_request_headers锛堜粎 opencode.ai 涓绘満鍔犳祻瑙堝櫒 UA + x-opencode-session锛屽彲鐢?BUGFIX_LLM_USER_AGENT / BUGFIX_LLM_SESSION_ID 瑕嗙洊锛?- llm.py锛歄penAICompatLLM 鏀寔 extra_headers锛堣鐩?_request 娉ㄥ叆锛夛紱get_llm 鐨?opencode 鍒嗘敮鐩存帴鏋勯€犺绫?- scripts/opencode_env.py锛氬悓涓€ known URL 鍥為€€
- README锛歱rovider 琛ㄨ鏄?瀹炶瘉锛歝url 甯?UA + session 澶村缃戝叧杩斿洖 200锛沚ugfix-loop get_llm().complete() 杩斿洖 OK銆?閲嶇偣锛?1. header 娉ㄥ叆鏄惁鍙兘娉勬紡 key锛堜笉搴旓級锛泂ession/UA 瑕嗙洊鍊肩殑娉ㄥ叆闈紙header 鍊兼潵鑷幆澧冨彉閲忥紝鍚崲琛屼細鎬庢牱锛夈€?2. KNOWN_BASE_URLS 纭紪鐮佺殑鍙栬垗涓庤鐩栦紭鍏堢骇锛坈onfig baseURL > env > known锛夈€?3. _request 瑕嗙洊鏄惁鐮村潖妗嗘灦濂戠害锛坰tream/json_mode锛夈€?4. 娴嬭瘯璐ㄩ噺锛歘request 鏂█鏄惁瓒冲锛沢et_llm 娴嬭瘯鏄惁闅旂鐪熷疄 auth.json銆?鍩虹嚎锛歅YTHONPATH=src python -m unittest discover -s tests -q 鈫?Ran 229 tests, OK锛? 涓?Windows 閿佹祴璇?skip锛夈€?杈撳嚭 VERDICT: go | adjust | no-go + MUST_FIX / OPTIONAL / NOTES锛坒ile:line + 鍙瘉浼垽鎹級銆?

hook: SessionStart
hook: SessionStart Completed
hook: UserPromptSubmit
hook: UserPromptSubmit Completed
codex
灏忚搐鍝ワ紝鎴戜細鎸夊彧璇诲鏌ュ鐞嗭細鍏堟牳瀵归」鐩换鍔℃ˉ鎺?瑙勫垯鏂囦欢涓庡伐浣滃尯宸紓锛屽啀娌?header 娉ㄥ叆銆乁RL 浼樺厛绾с€佹鏋跺绾﹀拰娴嬭瘯闅旂閫愰」鎵惧彲璇佷吉鐨勯棶棰樸€?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-Content -Raw -Encoding utf8 C:\\Users\\E_Ye\\.codex\\skills\\project-coder\\SKILL.md; Get-ChildItem -Force docs\\.hermes -ErrorAction SilentlyContinue | Select-Object Name,FullName; git status --short; git diff -- opencode_config.py src scripts README.md tests" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 298ms:
---
name: project-coder
description: Execute scoped software coding tasks from approved requirements or architecture, including features, bug fixes, refactors, tests, gameplay, presentation, and tooling. Use when Codex must inspect project rules, apply an architecture gate, retrieve relevant KnowledgeBase experience when authorized, edit code, run validation, and write a structured Hermes result without redesigning the system.
---

# Project Coder

Implement the smallest complete change allowed by the task. Treat project rules and approved architecture as authoritative.

## Start

1. Resolve the project root and read applicable `AGENTS.md` plus project development rules.
2. Read the active Hermes task when present: `docs/.hermes/tasks/<task-id>/` for automation, otherwise `docs/.hermes/context.md`.
3. Read referenced requirements, architecture, plan, allowed/forbidden paths, and acceptance commands.
4. Do not access KnowledgeBase or Forge unless authorized by the task.

## Architecture gate

- **Architecture-driven**: Implement sufficient architecture and plan without silently changing contracts.
- **Local change**: Without architecture, permit only a narrow bug fix, test, lint/type repair, behavior-preserving refactor, documentation change, or local implementation with no public-contract change. State assumptions.
- **Return for architecture**: Stop with `needs_architecture` for changes to a core module, public API, cross-module contract, data model, persistence, security boundary, deployment architecture, core dependency, or a game鈥檚 core loop/state/save/resource/scene architecture.

Also return when requirements conflict with architecture or a safe local decision is impossible. A merely existing architecture file is not approval.

## Knowledge loop

When KnowledgeBase access is authorized:

1. Before coding, query `memory/_index/online-brain-keywords.md` and read at most three relevant sources.
2. Query incrementally on a meaningful module/framework switch.
3. After build, test, lint, or type-check failure, search matching experience before repeating a repair.
4. On repeated failure, change diagnosis and record attempts.
5. At completion, write reusable sanitized knowledge only to `_KnowledgeBase/_inbox/pending/` and only when writes are authorized.

Authority: `project rules > architecture/plan > Hermes task > Forge docs > KnowledgeBase > model experience`.

Report conflicts; general knowledge never overrides project architecture. Do not persist identifying company-project details.

## Implement and report

Inspect before editing, modify only allowed paths, preserve unrelated changes, add proportionate tests, and run acceptance commands or the safest project-native checks. Pause production deployment, irreversible migration, remote deletion, credential/permission change, paid resources, and destructive rewrite for human approval.

For automation, update `coding-result.md` and request `coding` to `code_review`. For compatibility, update `docs/.hermes/result.md`. Include status, assumptions, files, validation, deviations, risks, sources, and candidate paths. Hermes alone marks final completion.

warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
 M README.md
 M docs/.threeforge/tasks/auto-test-debug/design/00-iteration-map.md
 M src/bugfix_loop/llm.py
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV15.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV16.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV16B.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV17.md
?? scripts/opencode_env.py
?? src/bugfix_loop/opencode_config.py
?? tests/test_opencode_config.py
diff --git a/README.md b/README.md
index 9d402dd..51879e9 100644
--- a/README.md
+++ b/README.md
@@ -159,7 +159,7 @@ adapter 鐨勫紑鍙戜笌寮曟搸鎺ュ叆锛堝惈璋冭瘯鎺㈤拡銆両DE 杈圭晫锛夎 `docs/adap
 
 | 鍙橀噺 | 璇存槑 |
 |------|------|
-| `BUGFIX_LLM_PROVIDER` | `mock` / `openai-compatible` / `anthropic` |
+| `BUGFIX_LLM_PROVIDER` | `mock` / `openai-compatible` / `anthropic` / `opencode`锛堟部鐢?OpenCode 鑷韩閰嶇疆锛岃 `opencode_config.py`锛沷pencode.ai 缃戝叧鑷姩闄勫甫娴忚鍣?UA 涓?`x-opencode-session`锛屽彲鐢?`BUGFIX_LLM_USER_AGENT` / `BUGFIX_LLM_SESSION_ID` 瑕嗙洊锛?|
 | `BUGFIX_LLM_BASE_URL` | OpenAI 鍏煎绔偣锛堥粯璁?`https://api.openai.com/v1`锛?|
 | `BUGFIX_LLM_API_KEY` | API key锛坅nthropic 涔熷彲鐢?`ANTHROPIC_API_KEY`锛?|
 | `BUGFIX_LLM_MODEL` | 妯″瀷鍚?|
diff --git a/src/bugfix_loop/llm.py b/src/bugfix_loop/llm.py
index ff4fb71..ccd4f90 100644
--- a/src/bugfix_loop/llm.py
+++ b/src/bugfix_loop/llm.py
@@ -8,6 +8,8 @@ API key is configured, otherwise openai-compatible):
   - ``anthropic``: Anthropic Messages API via urllib.
   - ``mock``: deterministic offline outputs so the whole graph runs with no
     network and no key.  Used for tests and demos.
+  - ``opencode``: reuse the provider/model configured in OpenCode itself
+    (see :mod:`bugfix_loop.opencode_config`).
 
 Transport, error classification, retries and ``.env`` loading live in the
 framework; this module keeps the project's ``BUGFIX_LLM_*`` environment prefix,
@@ -94,13 +96,24 @@ class MockLLM(MockChatLLM):
 
 
 class OpenAICompatLLM(_OpenAICompatLLM):
-    """OpenAI-compatible provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``."""
+    """OpenAI-compatible provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``.
 
-    def __init__(self, *args, max_retries: int | None = None, **kwargs) -> None:
+    ``extra_headers`` are added to every request (the OpenCode Go gateway
+    needs a browser user agent and an ``x-opencode-session`` header).
+    """
+
+    def __init__(self, *args, max_retries: int | None = None, extra_headers=None, **kwargs) -> None:
         if max_retries is None:
             max_retries = llm_max_retries(ENV_PREFIX)
+        self.extra_headers = dict(extra_headers or {})
         super().__init__(*args, max_retries=max_retries, **kwargs)
 
+    def _request(self, system: str, user: str, *, json_mode: bool, stream: bool):
+        request = super()._request(system, user, json_mode=json_mode, stream=stream)
+        for name, value in self.extra_headers.items():
+            request.add_header(name, value)
+        return request
+
 
 class AnthropicLLM(_AnthropicLLM):
     """Anthropic provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``."""
@@ -130,6 +143,20 @@ def get_llm() -> LLM:
         provider = "openai-compatible" if api_key else "mock"
     if provider == "mock":
         return MockLLM()
+    if provider == "opencode":
+        # Reuse the model OpenCode itself is configured with.  The mapping is
+        # passed explicitly so the key never lands in os.environ.
+        from .opencode_config import opencode_llm_env, opencode_request_headers
+
+        values = opencode_llm_env()
+        base_url = values[f"{ENV_PREFIX}_BASE_URL"]
+        return OpenAICompatLLM(
+            base_url=base_url,
+            api_key=values[f"{ENV_PREFIX}_API_KEY"],
+            model=values[f"{ENV_PREFIX}_MODEL"],
+            timeout=llm_timeout(),
+            extra_headers=opencode_request_headers(base_url),
+        )
     return chat_from_env(prefix=ENV_PREFIX)
 
 

codex
鐩墠宸ヤ綔鍖洪噷闄ょ洰鏍囦唬鐮佸杩樻湁鏃㈠瓨 review 浜х墿鍜岃璁℃枃妗ｆ敼鍔紱鎴戜細鎶婂畠浠涓鸿儗鏅紝鍙鏌ユ湰杞?header 鐩稿叧澧為噺锛屽苟纭椤圭洰妗ユ帴鏂囦欢鏄惁闄愬畾楠屾敹鑼冨洿銆?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-ChildItem -Force AGENTS.md,docs\\.hermes\\context.md,docs\\.hermes\\tasks -ErrorAction SilentlyContinue | Select-Object FullName; Get-Content -Raw -Encoding utf8 src\\bugfix_loop\\opencode_config.py; Get-Content -Raw -Encoding utf8 scripts\\opencode_env.py; Get-Content -Raw -Encoding utf8 tests\\test_opencode_config.py; Get-Content -Raw -Encoding utf8 docs\\.threeforge\\tasks\\auto-test-debug\\design\\REVIEW-CODEX-REV17.md; rg -n \"class _OpenAICompatLLM|def _request|json_mode|stream|extra_headers|KNOWN_BASE_URLS|opencode_request_headers|opencode_llm_env|auth.json\" src tests scripts" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 257ms:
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


def opencode_request_headers(base_url: str, env=None) -> dict:
    """Extra headers the OpenCode Go gateway requires (empty elsewhere).

    Cloudflare in front of the gateway rejects Python-urllib's user agent,
    and requests without ``x-opencode-session`` are refused with
    ``MissingSessionID`` (both verified against the live endpoint).
    """
    env = os.environ if env is None else env
    if "opencode.ai" not in str(base_url):
        return {}
    headers = {
        "User-Agent": (env.get(f"{ENV_PREFIX}_USER_AGENT") or DEFAULT_USER_AGENT)
    }
    session = (env.get(f"{ENV_PREFIX}_SESSION_ID") or "").strip()
    headers["x-opencode-session"] = session or str(uuid.uuid4())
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


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Export an OpenCode provider as bugfix-loop .env values."
    )
    parser.add_argument("--provider", help="provider id (default: from opencode.json model)")
    parser.add_argument("--model", help="model id (default: from opencode.json model)")
    parser.add_argument("--out", default=".env", help="output file (default: .env)")
    parser.add_argument("--force", action="store_true", help="overwrite an existing --out file")
    args = parser.parse_args(argv)

    config = load_json(opencode_config_path())
    default_provider, _, default_model = str(config.get("model") or "").partition("/")
    provider_name = args.provider or default_provider
    if not provider_name:
        raise SystemExit("error: no provider selected and opencode.json has no model")
    model_name = args.model or (
        default_model if provider_name == default_provider else ""
    )

    auth_file = auth_path()
    auth = load_json(auth_file) if auth_file else {}

    values = build_env(config, auth, provider_name, model_name, os.environ)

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

"""Iteration #24: reuse OpenCode's model configuration.

Fake config/auth files only: the real credentials are never read.

    PYTHONPATH=src python -m unittest tests.test_opencode_config -v
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import llm as llm_mod  # noqa: E402
from bugfix_loop import opencode_config  # noqa: E402

SENTINEL = "sentinel-key-123"


class OpencodeConfigTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.config_dir = self.root / "config"
        self.config_dir.mkdir()
        self.config_path = self.config_dir / "opencode.json"
        self.auth_path = self.root / "auth.json"
        self.write_config(
            {
                "model": "alpha/m1",
                "provider": {
                    "alpha": {
                        "options": {
                            "baseURL": "https://alpha.example/v1",
                            "apiKey": "{env:ALPHA_KEY}",
                        }
                    }
                },
            }
        )
        self.write_auth({"alpha": {"type": "api", "key": SENTINEL}})

    def tearDown(self):
        self._tmp.cleanup()

    def write_config(self, data):
        self.config_path.write_text(json.dumps(data), encoding="utf-8")

    def write_auth(self, data):
        self.auth_path.write_text(json.dumps(data), encoding="utf-8")

    def mapping(self, env=None):
        return opencode_config.opencode_llm_env(
            env if env is not None else {"ALPHA_KEY": SENTINEL},
            config_path=self.config_path,
            auth_path=self.auth_path,
        )

    def test_mapping_from_config_and_env(self):
        values = self.mapping()
        self.assertEqual(
            values,
            {
                "BUGFIX_LLM_PROVIDER": "openai-compatible",
                "BUGFIX_LLM_BASE_URL": "https://alpha.example/v1",
                "BUGFIX_LLM_API_KEY": SENTINEL,
                "BUGFIX_LLM_MODEL": "m1",
            },
        )

    def test_key_falls_back_to_auth_json(self):
        self.write_config(
            {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": {"baseURL": "https://alpha.example/v1"}}},
            }
        )
        self.assertEqual(self.mapping(env={})["BUGFIX_LLM_API_KEY"], SENTINEL)

    def test_oauth_credentials_are_refused(self):
        self.write_config(
            {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": {"baseURL": "https://alpha.example/v1"}}},
            }
        )
        self.write_auth({"alpha": {"type": "oauth", "access": SENTINEL}})
        with self.assertRaises(ValueError) as raised:
            self.mapping(env={})
        message = str(raised.exception)
        self.assertIn("oauth", message)
        self.assertIn("auth.json", message)
        self.assertNotIn(SENTINEL, message)

    def test_missing_key_is_actionable(self):
        self.write_config(
            {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": {"baseURL": "https://alpha.example/v1"}}},
            }
        )
        self.write_auth({})
        with self.assertRaises(ValueError) as raised:
            self.mapping(env={})
        self.assertIn("BUGFIX_LLM_API_KEY", str(raised.exception))

    def test_builtin_provider_uses_the_known_gateway(self):
        self.write_config({"model": "opencode-go/subq"})
        self.write_auth({"opencode-go": {"type": "api", "key": SENTINEL}})
        values = self.mapping(env={})
        self.assertEqual(
            values["BUGFIX_LLM_BASE_URL"],
            opencode_config.KNOWN_BASE_URLS["opencode-go"],
        )
        overridden = self.mapping(env={"BUGFIX_LLM_BASE_URL": "https://gateway/v1"})
        self.assertEqual(overridden["BUGFIX_LLM_BASE_URL"], "https://gateway/v1")

    def test_gateway_headers_are_added_only_for_opencode(self):
        base = opencode_config.KNOWN_BASE_URLS["opencode-go"]
        headers = opencode_config.opencode_request_headers(
            base, env={"BUGFIX_LLM_SESSION_ID": "session-1"}
        )
        self.assertEqual(headers["x-opencode-session"], "session-1")
        self.assertTrue(headers["User-Agent"])
        self.assertEqual(
            opencode_config.opencode_request_headers(
                "https://alpha.example/v1", env={}
            ),
            {},
        )

    def test_request_carries_the_extra_headers(self):
        llm = llm_mod.OpenAICompatLLM(
            base_url="https://alpha.example/v1",
            api_key="k",
            model="m",
            extra_headers={"x-opencode-session": "session-1"},
        )
        request = llm._request("s", "u", json_mode=False, stream=False)
        self.assertEqual(request.get_header("X-opencode-session"), "session-1")

    def test_model_falls_back_to_the_provider_list(self):
        self.write_config(
            {
                "model": "alpha/",
                "provider": {
                    "alpha": {
                        "options": {"baseURL": "https://alpha.example/v1"},
                        "models": {"m2": {}},
                    }
                },
            }
        )
        self.assertEqual(self.mapping()["BUGFIX_LLM_MODEL"], "m2")

    def test_find_config_honours_opencode_config_dir(self):
        env = {"OPENCODE_CONFIG_DIR": str(self.config_dir)}
        self.assertEqual(opencode_config.find_config(env), self.config_path)

    def test_jsonc_comments_and_trailing_commas(self):
        self.config_path.write_text(
            "// leading comment\n"
            "{\n"
            '  "model": "alpha/m1", // inline comment\n'
            "  /* block\n"
            "     comment */\n"
            '  "provider": {"alpha": {"options": {"baseURL": "https://a/v1"}}},\n'
            "}\n",
            encoding="utf-8",
        )
        values = opencode_config.opencode_llm_env(
            {"ALPHA_KEY": SENTINEL},
            config_path=self.config_path,
            auth_path=self.auth_path,
        )
        self.assertEqual(values["BUGFIX_LLM_MODEL"], "m1")

    def test_model_env_fallback(self):
        self.write_config(
            {
                "model": "alpha/",
                "provider": {"alpha": {"options": {"baseURL": "https://a/v1"}}},
            }
        )
        values = self.mapping(env={"ALPHA_KEY": SENTINEL, "BUGFIX_LLM_MODEL": "from-env"})
        self.assertEqual(values["BUGFIX_LLM_MODEL"], "from-env")

    def test_unreadable_config_reports_only_the_file_name(self):
        target = self.root / "broken" / "opencode.json"
        target.mkdir(parents=True)  # a directory: read_text raises OSError
        with self.assertRaises(ValueError) as raised:
            opencode_config.load_json_file(target)
        message = str(raised.exception)
        self.assertIn("opencode.json", message)
        self.assertNotIn(str(self.root), message)

    def test_malformed_config_types_are_rejected(self):
        cases = {
            "provider list": {"model": "alpha/m1", "provider": []},
            "options string": {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": "nope"}},
            },
            "models list": {
                "model": "alpha/m1",
                "provider": {"alpha": {"models": []}},
            },
        }
        for label, data in cases.items():
            with self.subTest(label):
                self.write_config(data)
                with self.assertRaises(ValueError):
                    self.mapping()

    def test_get_llm_builds_the_client_without_leaking_the_key(self):
        stdout, stderr = io.StringIO(), io.StringIO()
        environ = {
            "OPENCODE_CONFIG_DIR": str(self.config_dir),
            "BUGFIX_LLM_PROVIDER": "opencode",
            "ALPHA_KEY": SENTINEL,
        }
        before = dict(os.environ)
        with mock.patch.dict(os.environ, environ), contextlib.redirect_stdout(
            stdout
        ), contextlib.redirect_stderr(stderr):
            llm = llm_mod.get_llm()
        self.assertEqual(dict(os.environ), before)  # nothing written back
        self.assertTrue(hasattr(llm, "complete"))
        self.assertEqual(llm.extra_headers, {})  # non-OpenCode host
        self.assertEqual(llm.base_url, "https://alpha.example/v1")
        self.assertEqual(llm.model, "m1")
        self.assertNotIn(SENTINEL, stdout.getvalue() + stderr.getvalue())

    def test_get_llm_adds_gateway_headers_for_opencode_go(self):
        self.write_config({"model": "opencode-go/subq"})
        self.write_auth({"opencode-go": {"type": "api", "key": SENTINEL}})
        environ = {
            "OPENCODE_CONFIG_DIR": str(self.config_dir),
            "BUGFIX_LLM_PROVIDER": "opencode",
            "BUGFIX_LLM_SESSION_ID": "session-1",
        }
        with mock.patch.dict(os.environ, environ), mock.patch.object(
            opencode_config, "find_auth", return_value=self.auth_path
        ):
            llm = llm_mod.get_llm()
        self.assertEqual(
            llm.base_url, opencode_config.KNOWN_BASE_URLS["opencode-go"]
        )
        self.assertEqual(llm.extra_headers["x-opencode-session"], "session-1")
        self.assertTrue(llm.extra_headers["User-Agent"])


if __name__ == "__main__":
    unittest.main()

OpenAI Codex v0.177.4
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a291c1-64ac-76a0-9dd2-f302119f1d3e
--------
user
缁楊剙宕勬稉鍐枂閸ョ偛顓搁敍鍧甧v17閿涘鈧倸褰х拠璇差吀閺?E:\_Proj\LangGraphProj\bugfix-loop 閺堫亝褰佹禍銈呬紣娴ｆ粌灏稉顓犳畱閺堚偓閺傛澘顤冮柌蹇ョ礄#24 閻?header 閺€顖涘瘮閿涘绱?
- opencode_config.py閿涙NOWN_BASE_URLS閿涘潵pencode-go 閳?https://opencode.ai/inference/go/openai/v1閿涘本娼靛┃?opencode debug config閿涘鈧狗pencode_request_headers閿涘牅绮?opencode.ai 娑撶粯婧€閸旂姵绁荤憴鍫濇珤 UA + x-opencode-session閿涘苯褰查悽?BUGFIX_LLM_USER_AGENT / BUGFIX_LLM_SESSION_ID 鐟曞棛娲婇敍?- llm.py閿涙瓌penAICompatLLM 閺€顖涘瘮 extra_headers閿涘牐顩惄?_request 濞夈劌鍙嗛敍澶涚幢get_llm 閻?opencode 閸掑棙鏁惄瀛樺复閺嬪嫰鈧姾顕氱猾?- scripts/opencode_env.py閿涙艾鎮撴稉鈧?known URL 閸ョ偤鈧偓
- README閿涙rovider 鐞涖劏顕╅弰?鐎圭偠鐦夐敍姝漸rl 鐢?UA + session 婢舵潙顕純鎴濆彠鏉╂柨娲?200閿涙矚ugfix-loop get_llm().complete() 鏉╂柨娲?OK閵?闁插秶鍋ｉ敍?1. header 濞夈劌鍙嗛弰顖氭儊閸欘垵鍏樺▔鍕础 key閿涘牅绗夋惔鏃撶礆閿涙硞ession/UA 鐟曞棛娲婇崐鑲╂畱濞夈劌鍙嗛棃顫礄header 閸婂吋娼甸懛顏嗗箚婢у啫褰夐柌蹇ョ礉閸氼偅宕茬悰灞肩窗閹孩鐗遍敍澶堚偓?2. KNOWN_BASE_URLS 绾剛绱惍浣烘畱閸欐牞鍨楁稉搴ゎ洬閻╂牔绱崗鍫㈤獓閿涘潏onfig baseURL > env > known閿涘鈧?3. _request 鐟曞棛娲婇弰顖氭儊閻潙娼栧鍡樼仸婵傛垹瀹抽敍鍧皌ream/json_mode閿涘鈧?4. 濞村鐦拹銊╁櫤閿涙瓨request 閺傤叀鈻堥弰顖氭儊鐡掑啿顧勯敍娌t_llm 濞村鐦弰顖氭儊闂呮梻顬囬惇鐔风杽 auth.json閵?閸╄櫣鍤庨敍姝匶THONPATH=src python -m unittest discover -s tests -q 閳?Ran 229 tests, OK閿? 娑?Windows 闁夸焦绁寸拠?skip閿涘鈧?鏉堟挸鍤?VERDICT: go | adjust | no-go + MUST_FIX / OPTIONAL / NOTES閿涘潚ile:line + 閸欘垵鐦夋导顏勫灲閹诡噯绱氶妴?

hook: SessionStart
hook: SessionStart Completed
hook: UserPromptSubmit
hook: UserPromptSubmit Completed
codex
鐏忓繗鎼愰崫銉礉閹存垳绱伴幐澶婂涧鐠囪顓搁弻銉ヮ槱閻炲棴绱伴崗鍫熺壋鐎靛綊銆嶉惄顔绘崲閸斺剝藟閹?鐟欏嫬鍨弬鍥︽娑撳骸浼愭担婊冨隘瀹割喖绱撻敍灞藉晙濞?header 濞夈劌鍙嗛妴涔丷L 娴兼ê鍘涚痪褋鈧焦顢嬮弸璺侯殩缁撅箑鎷板ù瀣槸闂呮梻顬囬柅鎰般€嶉幍鎯у讲鐠囦椒鍚夐惃鍕６妫版ǜ鈧?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-Content -Raw -Encoding utf8 C:\\Users\\E_Ye\\.codex\\skills\\project-coder\\SKILL.md; Get-ChildItem -Force docs\\.hermes -ErrorAction SilentlyContinue | Select-Object Name,FullName; git status --short; git diff -- opencode_config.py src scripts README.md tests" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 298ms:
---
name: project-coder
description: Execute scoped software coding tasks from approved requirements or architecture, including features, bug fixes, refactors, tests, gameplay, presentation, and tooling. Use when Codex must inspect project rules, apply an architecture gate, retrieve relevant KnowledgeBase experience when authorized, edit code, run validation, and write a structured Hermes result without redesigning the system.
---

# Project Coder

Implement the smallest complete change allowed by the task. Treat project rules and approved architecture as authoritative.

## Start

1. Resolve the project root and read applicable `AGENTS.md` plus project development rules.
2. Read the active Hermes task when present: `docs/.hermes/tasks/<task-id>/` for automation, otherwise `docs/.hermes/context.md`.
3. Read referenced requirements, architecture, plan, allowed/forbidden paths, and acceptance commands.
4. Do not access KnowledgeBase or Forge unless authorized by the task.

## Architecture gate

- **Architecture-driven**: Implement sufficient architecture and plan without silently changing contracts.
- **Local change**: Without architecture, permit only a narrow bug fix, test, lint/type repair, behavior-preserving refactor, documentation change, or local implementation with no public-contract change. State assumptions.
- **Return for architecture**: Stop with `needs_architecture` for changes to a core module, public API, cross-module contract, data model, persistence, security boundary, deployment architecture, core dependency, or a game閳ユ獨 core loop/state/save/resource/scene architecture.

Also return when requirements conflict with architecture or a safe local decision is impossible. A merely existing architecture file is not approval.

## Knowledge loop

When KnowledgeBase access is authorized:

1. Before coding, query `memory/_index/online-brain-keywords.md` and read at most three relevant sources.
2. Query incrementally on a meaningful module/framework switch.
3. After build, test, lint, or type-check failure, search matching experience before repeating a repair.
4. On repeated failure, change diagnosis and record attempts.
5. At completion, write reusable sanitized knowledge only to `_KnowledgeBase/_inbox/pending/` and only when writes are authorized.

Authority: `project rules > architecture/plan > Hermes task > Forge docs > KnowledgeBase > model experience`.

Report conflicts; general knowledge never overrides project architecture. Do not persist identifying company-project details.

## Implement and report

Inspect before editing, modify only allowed paths, preserve unrelated changes, add proportionate tests, and run acceptance commands or the safest project-native checks. Pause production deployment, irreversible migration, remote deletion, credential/permission change, paid resources, and destructive rewrite for human approval.

For automation, update `coding-result.md` and request `coding` to `code_review`. For compatibility, update `docs/.hermes/result.md`. Include status, assumptions, files, validation, deviations, risks, sources, and candidate paths. Hermes alone marks final completion.

warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
 M README.md
 M docs/.threeforge/tasks/auto-test-debug/design/00-iteration-map.md
 M src/bugfix_loop/llm.py
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV15.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV16.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV16B.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV17.md
?? scripts/opencode_env.py
?? src/bugfix_loop/opencode_config.py
?? tests/test_opencode_config.py
diff --git a/README.md b/README.md
index 9d402dd..51879e9 100644
--- a/README.md
+++ b/README.md
@@ -159,7 +159,7 @@ adapter 閻ㄥ嫬绱戦崣鎴滅瑢瀵洘鎼搁幒銉ュ弳閿涘牆鎯堢拫鍐槸閹恒垽鎷￠妴涓E 鏉堝湱鏅敍澶庮潌 `docs/adap
 
 | 閸欐﹢鍣?| 鐠囧瓨妲?|
 |------|------|
-| `BUGFIX_LLM_PROVIDER` | `mock` / `openai-compatible` / `anthropic` |
+| `BUGFIX_LLM_PROVIDER` | `mock` / `openai-compatible` / `anthropic` / `opencode`閿涘牊閮ㄩ悽?OpenCode 閼奉亣闊╅柊宥囩枂閿涘矁顫?`opencode_config.py`閿涙卜pencode.ai 缂冩垵鍙ч懛顏勫З闂勫嫬鐢ù蹇氼潔閸?UA 娑?`x-opencode-session`閿涘苯褰查悽?`BUGFIX_LLM_USER_AGENT` / `BUGFIX_LLM_SESSION_ID` 鐟曞棛娲婇敍?|
 | `BUGFIX_LLM_BASE_URL` | OpenAI 閸忕厧顔愮粩顖滃仯閿涘牓绮拋?`https://api.openai.com/v1`閿?|
 | `BUGFIX_LLM_API_KEY` | API key閿涘潊nthropic 娑旂喎褰查悽?`ANTHROPIC_API_KEY`閿?|
 | `BUGFIX_LLM_MODEL` | 濡€崇€烽崥?|
diff --git a/src/bugfix_loop/llm.py b/src/bugfix_loop/llm.py
index ff4fb71..ccd4f90 100644
--- a/src/bugfix_loop/llm.py
+++ b/src/bugfix_loop/llm.py
@@ -8,6 +8,8 @@ API key is configured, otherwise openai-compatible):
   - ``anthropic``: Anthropic Messages API via urllib.
   - ``mock``: deterministic offline outputs so the whole graph runs with no
     network and no key.  Used for tests and demos.
+  - ``opencode``: reuse the provider/model configured in OpenCode itself
+    (see :mod:`bugfix_loop.opencode_config`).
 
 Transport, error classification, retries and ``.env`` loading live in the
 framework; this module keeps the project's ``BUGFIX_LLM_*`` environment prefix,
@@ -94,13 +96,24 @@ class MockLLM(MockChatLLM):
 
 
 class OpenAICompatLLM(_OpenAICompatLLM):
-    """OpenAI-compatible provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``."""
+    """OpenAI-compatible provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``.
 
-    def __init__(self, *args, max_retries: int | None = None, **kwargs) -> None:
+    ``extra_headers`` are added to every request (the OpenCode Go gateway
+    needs a browser user agent and an ``x-opencode-session`` header).
+    """
+
+    def __init__(self, *args, max_retries: int | None = None, extra_headers=None, **kwargs) -> None:
         if max_retries is None:
             max_retries = llm_max_retries(ENV_PREFIX)
+        self.extra_headers = dict(extra_headers or {})
         super().__init__(*args, max_retries=max_retries, **kwargs)
 
+    def _request(self, system: str, user: str, *, json_mode: bool, stream: bool):
+        request = super()._request(system, user, json_mode=json_mode, stream=stream)
+        for name, value in self.extra_headers.items():
+            request.add_header(name, value)
+        return request
+
 
 class AnthropicLLM(_AnthropicLLM):
     """Anthropic provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``."""
@@ -130,6 +143,20 @@ def get_llm() -> LLM:
         provider = "openai-compatible" if api_key else "mock"
     if provider == "mock":
         return MockLLM()
+    if provider == "opencode":
+        # Reuse the model OpenCode itself is configured with.  The mapping is
+        # passed explicitly so the key never lands in os.environ.
+        from .opencode_config import opencode_llm_env, opencode_request_headers
+
+        values = opencode_llm_env()
+        base_url = values[f"{ENV_PREFIX}_BASE_URL"]
+        return OpenAICompatLLM(
+            base_url=base_url,
+            api_key=values[f"{ENV_PREFIX}_API_KEY"],
+            model=values[f"{ENV_PREFIX}_MODEL"],
+            timeout=llm_timeout(),
+            extra_headers=opencode_request_headers(base_url),
+        )
     return chat_from_env(prefix=ENV_PREFIX)
 
 

codex
閻╊喖澧犲銉ょ稊閸栨椽鍣烽梽銈囨窗閺嶅洣鍞惍浣割樆鏉╂ɑ婀侀弮銏犵摠 review 娴溠呭⒖閸滃矁顔曠拋鈩冩瀮濡楋絾鏁奸崝顭掔幢閹存垳绱伴幎濠傜暊娴狀剝顫嬫稉楦垮剹閺咁垽绱濋崣顏勵吀閺屻儲婀版潪?header 閻╃鍙ф晶鐐哄櫤閿涘苯鑻熺涵顔款吇妞ゅ湱娲板銉﹀复閺傚洣娆㈤弰顖氭儊闂勬劕鐣炬灞炬暪閼煎啫娲块妴?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-ChildItem -Force AGENTS.md,docs\\.hermes\\context.md,docs\\.hermes\\tasks -ErrorAction SilentlyContinue | Select-Object FullName; Get-Content -Raw -Encoding utf8 src\\bugfix_loop\\opencode_config.py; Get-Content -Raw -Encoding utf8 scripts\\opencode_env.py; Get-Content -Raw -Encoding utf8 tests\\test_opencode_config.py; Get-Content -Raw -Encoding utf8 docs\\.threeforge\\tasks\\auto-test-debug\\design\\REVIEW-CODEX-REV17.md; rg -n \"class _OpenAICompatLLM|def _request|json_mode|stream|extra_headers|KNOWN_BASE_URLS|opencode_request_headers|opencode_llm_env|auth.json\" src tests scripts" in E:\_Proj\LangGraphProj\bugfix-loop

scripts\opencode_env.py:5:``auth.json`` (provider credentials), then writes::
scripts\opencode_env.py:35:KNOWN_BASE_URLS = {"opencode-go": "https://opencode.ai/inference/go/openai/v1"}
scripts\opencode_env.py:60:        Path.home() / ".local" / "share" / "opencode" / "auth.json",
scripts\opencode_env.py:61:        Path(os.environ.get("LOCALAPPDATA", "") or ".") / "opencode" / "auth.json",
scripts\opencode_env.py:148:        base_url = KNOWN_BASE_URLS.get(provider_name, "")
scripts\opencode_env.py:162:            "(not in the environment, opencode.json or auth.json)"
src\bugfix_loop\opencode_config.py:8:and API keys in ``auth.json``::
src\bugfix_loop\opencode_config.py:12::func:`opencode_llm_env` maps that onto the ``BUGFIX_LLM_*`` names.  Secrets
src\bugfix_loop\opencode_config.py:31:KNOWN_BASE_URLS = {
src\bugfix_loop\opencode_config.py:65:    candidates = [Path.home() / ".local" / "share" / "opencode" / "auth.json"]
src\bugfix_loop\opencode_config.py:68:        candidates.append(Path(local) / "opencode" / "auth.json")
src\bugfix_loop\opencode_config.py:150:def opencode_request_headers(base_url: str, env=None) -> dict:
src\bugfix_loop\opencode_config.py:168:def opencode_llm_env(
src\bugfix_loop\opencode_config.py:202:        base_url = KNOWN_BASE_URLS.get(provider_name, "")
src\bugfix_loop\opencode_config.py:227:            f"(checked the environment, opencode.json and auth.json); "
src\bugfix_loop\opencode_config.py:252:    "KNOWN_BASE_URLS",
src\bugfix_loop\opencode_config.py:258:    "opencode_llm_env",
src\bugfix_loop\opencode_config.py:259:    "opencode_request_headers",
src\bugfix_loop\nodes.py:119:    data = _parse_json(llm.complete(system, user, json_mode=True))
src\bugfix_loop\nodes.py:159:    data = _parse_json(llm.complete(system, user, json_mode=True))
src\bugfix_loop\nodes.py:445:    data = _parse_json(llm.complete(system, user, json_mode=True))
tests\fake_dap_adapter.py:16:def read_message(stream):
tests\fake_dap_adapter.py:19:        line = stream.readline()
tests\fake_dap_adapter.py:27:    body = stream.read(size)
tests\fake_dap_adapter.py:29:        chunk = stream.read(size - len(body))
src\bugfix_loop\llm.py:49:#: The node-facing interface: ``complete(system, user, *, json_mode) -> str``.
src\bugfix_loop\llm.py:101:    ``extra_headers`` are added to every request (the OpenCode Go gateway
src\bugfix_loop\llm.py:105:    def __init__(self, *args, max_retries: int | None = None, extra_headers=None, **kwargs) -> None:
src\bugfix_loop\llm.py:108:        self.extra_headers = dict(extra_headers or {})
src\bugfix_loop\llm.py:111:    def _request(self, system: str, user: str, *, json_mode: bool, stream: bool):
src\bugfix_loop\llm.py:112:        request = super()._request(system, user, json_mode=json_mode, stream=stream)
src\bugfix_loop\llm.py:113:        for name, value in self.extra_headers.items():
src\bugfix_loop\llm.py:149:        from .opencode_config import opencode_llm_env, opencode_request_headers
src\bugfix_loop\llm.py:151:        values = opencode_llm_env()
src\bugfix_loop\llm.py:158:            extra_headers=opencode_request_headers(base_url),
src\bugfix_loop\probe.py:576:            for stream in (process.stdin, process.stdout):
src\bugfix_loop\probe.py:578:                    if stream is not None:
src\bugfix_loop\probe.py:579:                        stream.close()
tests\test_opencode_config.py:35:        self.auth_path = self.root / "auth.json"
tests\test_opencode_config.py:61:        return opencode_config.opencode_llm_env(
tests\test_opencode_config.py:79:    def test_key_falls_back_to_auth_json(self):
tests\test_opencode_config.py:100:        self.assertIn("auth.json", message)
tests\test_opencode_config.py:121:            opencode_config.KNOWN_BASE_URLS["opencode-go"],
tests\test_opencode_config.py:127:        base = opencode_config.KNOWN_BASE_URLS["opencode-go"]
tests\test_opencode_config.py:128:        headers = opencode_config.opencode_request_headers(
tests\test_opencode_config.py:134:            opencode_config.opencode_request_headers(
tests\test_opencode_config.py:140:    def test_request_carries_the_extra_headers(self):
tests\test_opencode_config.py:145:            extra_headers={"x-opencode-session": "session-1"},
tests\test_opencode_config.py:147:        request = llm._request("s", "u", json_mode=False, stream=False)
tests\test_opencode_config.py:179:        values = opencode_config.opencode_llm_env(
tests\test_opencode_config.py:237:        self.assertEqual(llm.extra_headers, {})  # non-OpenCode host
tests\test_opencode_config.py:255:            llm.base_url, opencode_config.KNOWN_BASE_URLS["opencode-go"]
tests\test_opencode_config.py:257:        self.assertEqual(llm.extra_headers["x-opencode-session"], "session-1")
tests\test_opencode_config.py:258:        self.assertTrue(llm.extra_headers["User-Agent"])
src\bugfix_loop\dap.py:3:DAP is JSON over a byte stream framed with ``Content-Length`` headers.
src\bugfix_loop\dap.py:29:def read_message(stream) -> dict | None:
src\bugfix_loop\dap.py:30:    """Read one framed message from a binary stream.
src\bugfix_loop\dap.py:38:        line = stream.readline()
src\bugfix_loop\dap.py:41:                raise DAPError("DAP stream ended in the middle of a header")
src\bugfix_loop\dap.py:60:    body = stream.read(size)
src\bugfix_loop\dap.py:62:        chunk = stream.read(size - len(body))
src\bugfix_loop\dap.py:64:            raise DAPError("DAP stream ended in the middle of a message")
tests\test_bugfix_loop.py:307:    def complete(self, system, user, *, json_mode=False):
tests\test_bugfix_loop.py:642:            def complete(self, system, user, *, json_mode=False):
tests\test_bugfix_loop.py:645:                return super().complete(system, user, json_mode=json_mode)

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-Content -Encoding utf8 tests\\test_opencode_config.py | Select-Object -First 280; rg -n \"class _OpenAICompatLLM|def _request\" . --glob \"*.py\" --glob \""'!tests/test_opencode_config.py"; Get-Content -Encoding utf8 src'"\\bugfix_loop\\llm.py | Select-Object -First 180; Get-Content -Encoding utf8 docs\\.threeforge\\tasks\\auto-test-debug\\design\\REVIEW-CODEX-REV17.md; rg -n \"_request\\(|HTTPError|URLError|urlopen|Authorization|stream\" src\\bugfix_loop" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 362ms:
"""Iteration #24: reuse OpenCode's model configuration.

Fake config/auth files only: the real credentials are never read.

    PYTHONPATH=src python -m unittest tests.test_opencode_config -v
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import llm as llm_mod  # noqa: E402
from bugfix_loop import opencode_config  # noqa: E402

SENTINEL = "sentinel-key-123"


class OpencodeConfigTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.config_dir = self.root / "config"
        self.config_dir.mkdir()
        self.config_path = self.config_dir / "opencode.json"
        self.auth_path = self.root / "auth.json"
        self.write_config(
            {
                "model": "alpha/m1",
                "provider": {
                    "alpha": {
                        "options": {
                            "baseURL": "https://alpha.example/v1",
                            "apiKey": "{env:ALPHA_KEY}",
                        }
                    }
                },
            }
        )
        self.write_auth({"alpha": {"type": "api", "key": SENTINEL}})

    def tearDown(self):
        self._tmp.cleanup()

    def write_config(self, data):
        self.config_path.write_text(json.dumps(data), encoding="utf-8")

    def write_auth(self, data):
        self.auth_path.write_text(json.dumps(data), encoding="utf-8")

    def mapping(self, env=None):
        return opencode_config.opencode_llm_env(
            env if env is not None else {"ALPHA_KEY": SENTINEL},
            config_path=self.config_path,
            auth_path=self.auth_path,
        )

    def test_mapping_from_config_and_env(self):
        values = self.mapping()
        self.assertEqual(
            values,
            {
                "BUGFIX_LLM_PROVIDER": "openai-compatible",
                "BUGFIX_LLM_BASE_URL": "https://alpha.example/v1",
                "BUGFIX_LLM_API_KEY": SENTINEL,
                "BUGFIX_LLM_MODEL": "m1",
            },
        )

    def test_key_falls_back_to_auth_json(self):
        self.write_config(
            {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": {"baseURL": "https://alpha.example/v1"}}},
            }
        )
        self.assertEqual(self.mapping(env={})["BUGFIX_LLM_API_KEY"], SENTINEL)

    def test_oauth_credentials_are_refused(self):
        self.write_config(
            {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": {"baseURL": "https://alpha.example/v1"}}},
            }
        )
        self.write_auth({"alpha": {"type": "oauth", "access": SENTINEL}})
        with self.assertRaises(ValueError) as raised:
            self.mapping(env={})
        message = str(raised.exception)
        self.assertIn("oauth", message)
        self.assertIn("auth.json", message)
        self.assertNotIn(SENTINEL, message)

    def test_missing_key_is_actionable(self):
        self.write_config(
            {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": {"baseURL": "https://alpha.example/v1"}}},
            }
        )
        self.write_auth({})
        with self.assertRaises(ValueError) as raised:
            self.mapping(env={})
        self.assertIn("BUGFIX_LLM_API_KEY", str(raised.exception))

    def test_builtin_provider_uses_the_known_gateway(self):
        self.write_config({"model": "opencode-go/subq"})
        self.write_auth({"opencode-go": {"type": "api", "key": SENTINEL}})
        values = self.mapping(env={})
        self.assertEqual(
            values["BUGFIX_LLM_BASE_URL"],
            opencode_config.KNOWN_BASE_URLS["opencode-go"],
        )
        overridden = self.mapping(env={"BUGFIX_LLM_BASE_URL": "https://gateway/v1"})
        self.assertEqual(overridden["BUGFIX_LLM_BASE_URL"], "https://gateway/v1")

    def test_gateway_headers_are_added_only_for_opencode(self):
        base = opencode_config.KNOWN_BASE_URLS["opencode-go"]
        headers = opencode_config.opencode_request_headers(
            base, env={"BUGFIX_LLM_SESSION_ID": "session-1"}
        )
        self.assertEqual(headers["x-opencode-session"], "session-1")
        self.assertTrue(headers["User-Agent"])
        self.assertEqual(
            opencode_config.opencode_request_headers(
                "https://alpha.example/v1", env={}
            ),
            {},
        )

    def test_request_carries_the_extra_headers(self):
        llm = llm_mod.OpenAICompatLLM(
            base_url="https://alpha.example/v1",
            api_key="k",
            model="m",
            extra_headers={"x-opencode-session": "session-1"},
        )
        request = llm._request("s", "u", json_mode=False, stream=False)
        self.assertEqual(request.get_header("X-opencode-session"), "session-1")

    def test_model_falls_back_to_the_provider_list(self):
        self.write_config(
            {
                "model": "alpha/",
                "provider": {
                    "alpha": {
                        "options": {"baseURL": "https://alpha.example/v1"},
                        "models": {"m2": {}},
                    }
                },
            }
        )
        self.assertEqual(self.mapping()["BUGFIX_LLM_MODEL"], "m2")

    def test_find_config_honours_opencode_config_dir(self):
        env = {"OPENCODE_CONFIG_DIR": str(self.config_dir)}
        self.assertEqual(opencode_config.find_config(env), self.config_path)

    def test_jsonc_comments_and_trailing_commas(self):
        self.config_path.write_text(
            "// leading comment\n"
            "{\n"
            '  "model": "alpha/m1", // inline comment\n'
            "  /* block\n"
            "     comment */\n"
            '  "provider": {"alpha": {"options": {"baseURL": "https://a/v1"}}},\n'
            "}\n",
            encoding="utf-8",
        )
        values = opencode_config.opencode_llm_env(
            {"ALPHA_KEY": SENTINEL},
            config_path=self.config_path,
            auth_path=self.auth_path,
        )
        self.assertEqual(values["BUGFIX_LLM_MODEL"], "m1")

    def test_model_env_fallback(self):
        self.write_config(
            {
                "model": "alpha/",
                "provider": {"alpha": {"options": {"baseURL": "https://a/v1"}}},
            }
        )
        values = self.mapping(env={"ALPHA_KEY": SENTINEL, "BUGFIX_LLM_MODEL": "from-env"})
        self.assertEqual(values["BUGFIX_LLM_MODEL"], "from-env")

    def test_unreadable_config_reports_only_the_file_name(self):
        target = self.root / "broken" / "opencode.json"
        target.mkdir(parents=True)  # a directory: read_text raises OSError
        with self.assertRaises(ValueError) as raised:
            opencode_config.load_json_file(target)
        message = str(raised.exception)
        self.assertIn("opencode.json", message)
        self.assertNotIn(str(self.root), message)

    def test_malformed_config_types_are_rejected(self):
        cases = {
            "provider list": {"model": "alpha/m1", "provider": []},
            "options string": {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": "nope"}},
            },
            "models list": {
                "model": "alpha/m1",
                "provider": {"alpha": {"models": []}},
            },
        }
        for label, data in cases.items():
            with self.subTest(label):
                self.write_config(data)
                with self.assertRaises(ValueError):
                    self.mapping()

    def test_get_llm_builds_the_client_without_leaking_the_key(self):
        stdout, stderr = io.StringIO(), io.StringIO()
        environ = {
            "OPENCODE_CONFIG_DIR": str(self.config_dir),
            "BUGFIX_LLM_PROVIDER": "opencode",
            "ALPHA_KEY": SENTINEL,
        }
        before = dict(os.environ)
        with mock.patch.dict(os.environ, environ), contextlib.redirect_stdout(
            stdout
        ), contextlib.redirect_stderr(stderr):
            llm = llm_mod.get_llm()
        self.assertEqual(dict(os.environ), before)  # nothing written back
        self.assertTrue(hasattr(llm, "complete"))
        self.assertEqual(llm.extra_headers, {})  # non-OpenCode host
        self.assertEqual(llm.base_url, "https://alpha.example/v1")
        self.assertEqual(llm.model, "m1")
        self.assertNotIn(SENTINEL, stdout.getvalue() + stderr.getvalue())

    def test_get_llm_adds_gateway_headers_for_opencode_go(self):
        self.write_config({"model": "opencode-go/subq"})
        self.write_auth({"opencode-go": {"type": "api", "key": SENTINEL}})
        environ = {
            "OPENCODE_CONFIG_DIR": str(self.config_dir),
            "BUGFIX_LLM_PROVIDER": "opencode",
            "BUGFIX_LLM_SESSION_ID": "session-1",
        }
        with mock.patch.dict(os.environ, environ), mock.patch.object(
            opencode_config, "find_auth", return_value=self.auth_path
        ):
            llm = llm_mod.get_llm()
        self.assertEqual(
            llm.base_url, opencode_config.KNOWN_BASE_URLS["opencode-go"]
        )
        self.assertEqual(llm.extra_headers["x-opencode-session"], "session-1")
        self.assertTrue(llm.extra_headers["User-Agent"])


if __name__ == "__main__":
    unittest.main()
.\src\bugfix_loop\llm.py:111:    def _request(self, system: str, user: str, *, json_mode: bool, stream: bool):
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
OpenAI Codex v0.177.4
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a291c1-64ac-76a0-9dd2-f302119f1d3e
--------
user
缁楊剙宕勬稉鍐枂閸ョ偛顓搁敍鍧甧v17閿涘鈧倸褰х拠璇差吀閺?E:\_Proj\LangGraphProj\bugfix-loop 閺堫亝褰佹禍銈呬紣娴ｆ粌灏稉顓犳畱閺堚偓閺傛澘顤冮柌蹇ョ礄#24 閻?header 閺€顖涘瘮閿涘绱?
- opencode_config.py閿涙NOWN_BASE_URLS閿涘潵pencode-go 閳?https://opencode.ai/inference/go/openai/v1閿涘本娼靛┃?opencode debug config閿涘鈧狗pencode_request_headers閿涘牅绮?opencode.ai 娑撶粯婧€閸旂姵绁荤憴鍫濇珤 UA + x-opencode-session閿涘苯褰查悽?BUGFIX_LLM_USER_AGENT / BUGFIX_LLM_SESSION_ID 鐟曞棛娲婇敍?- llm.py閿涙瓌penAICompatLLM 閺€顖涘瘮 extra_headers閿涘牐顩惄?_request 濞夈劌鍙嗛敍澶涚幢get_llm 閻?opencode 閸掑棙鏁惄瀛樺复閺嬪嫰鈧姾顕氱猾?- scripts/opencode_env.py閿涙艾鎮撴稉鈧?known URL 閸ョ偤鈧偓
- README閿涙rovider 鐞涖劏顕╅弰?鐎圭偠鐦夐敍姝漸rl 鐢?UA + session 婢舵潙顕純鎴濆彠鏉╂柨娲?200閿涙矚ugfix-loop get_llm().complete() 鏉╂柨娲?OK閵?闁插秶鍋ｉ敍?1. header 濞夈劌鍙嗛弰顖氭儊閸欘垵鍏樺▔鍕础 key閿涘牅绗夋惔鏃撶礆閿涙硞ession/UA 鐟曞棛娲婇崐鑲╂畱濞夈劌鍙嗛棃顫礄header 閸婂吋娼甸懛顏嗗箚婢у啫褰夐柌蹇ョ礉閸氼偅宕茬悰灞肩窗閹孩鐗遍敍澶堚偓?2. KNOWN_BASE_URLS 绾剛绱惍浣烘畱閸欐牞鍨楁稉搴ゎ洬閻╂牔绱崗鍫㈤獓閿涘潏onfig baseURL > env > known閿涘鈧?3. _request 鐟曞棛娲婇弰顖氭儊閻潙娼栧鍡樼仸婵傛垹瀹抽敍鍧皌ream/json_mode閿涘鈧?4. 濞村鐦拹銊╁櫤閿涙瓨request 閺傤叀鈻堥弰顖氭儊鐡掑啿顧勯敍娌t_llm 濞村鐦弰顖氭儊闂呮梻顬囬惇鐔风杽 auth.json閵?閸╄櫣鍤庨敍姝匶THONPATH=src python -m unittest discover -s tests -q 閳?Ran 229 tests, OK閿? 娑?Windows 闁夸焦绁寸拠?skip閿涘鈧?鏉堟挸鍤?VERDICT: go | adjust | no-go + MUST_FIX / OPTIONAL / NOTES閿涘潚ile:line + 閸欘垵鐦夋导顏勫灲閹诡噯绱氶妴?

hook: SessionStart
hook: SessionStart Completed
hook: UserPromptSubmit
hook: UserPromptSubmit Completed
codex
鐏忓繗鎼愰崫銉礉閹存垳绱伴幐澶婂涧鐠囪顓搁弻銉ヮ槱閻炲棴绱伴崗鍫熺壋鐎靛綊銆嶉惄顔绘崲閸斺剝藟閹?鐟欏嫬鍨弬鍥︽娑撳骸浼愭担婊冨隘瀹割喖绱撻敍灞藉晙濞?header 濞夈劌鍙嗛妴涔丷L 娴兼ê鍘涚痪褋鈧焦顢嬮弸璺侯殩缁撅箑鎷板ù瀣槸闂呮梻顬囬柅鎰般€嶉幍鎯у讲鐠囦椒鍚夐惃鍕６妫版ǜ鈧?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-Content -Raw -Encoding utf8 C:\\Users\\E_Ye\\.codex\\skills\\project-coder\\SKILL.md; Get-ChildItem -Force docs\\.hermes -ErrorAction SilentlyContinue | Select-Object Name,FullName; git status --short; git diff -- opencode_config.py src scripts README.md tests" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 298ms:
---
name: project-coder
description: Execute scoped software coding tasks from approved requirements or architecture, including features, bug fixes, refactors, tests, gameplay, presentation, and tooling. Use when Codex must inspect project rules, apply an architecture gate, retrieve relevant KnowledgeBase experience when authorized, edit code, run validation, and write a structured Hermes result without redesigning the system.
---

# Project Coder

Implement the smallest complete change allowed by the task. Treat project rules and approved architecture as authoritative.

## Start

1. Resolve the project root and read applicable `AGENTS.md` plus project development rules.
2. Read the active Hermes task when present: `docs/.hermes/tasks/<task-id>/` for automation, otherwise `docs/.hermes/context.md`.
3. Read referenced requirements, architecture, plan, allowed/forbidden paths, and acceptance commands.
4. Do not access KnowledgeBase or Forge unless authorized by the task.

## Architecture gate

- **Architecture-driven**: Implement sufficient architecture and plan without silently changing contracts.
- **Local change**: Without architecture, permit only a narrow bug fix, test, lint/type repair, behavior-preserving refactor, documentation change, or local implementation with no public-contract change. State assumptions.
- **Return for architecture**: Stop with `needs_architecture` for changes to a core module, public API, cross-module contract, data model, persistence, security boundary, deployment architecture, core dependency, or a game閳ユ獨 core loop/state/save/resource/scene architecture.

Also return when requirements conflict with architecture or a safe local decision is impossible. A merely existing architecture file is not approval.

## Knowledge loop

When KnowledgeBase access is authorized:

1. Before coding, query `memory/_index/online-brain-keywords.md` and read at most three relevant sources.
2. Query incrementally on a meaningful module/framework switch.
3. After build, test, lint, or type-check failure, search matching experience before repeating a repair.
4. On repeated failure, change diagnosis and record attempts.
5. At completion, write reusable sanitized knowledge only to `_KnowledgeBase/_inbox/pending/` and only when writes are authorized.

Authority: `project rules > architecture/plan > Hermes task > Forge docs > KnowledgeBase > model experience`.

Report conflicts; general knowledge never overrides project architecture. Do not persist identifying company-project details.

## Implement and report

Inspect before editing, modify only allowed paths, preserve unrelated changes, add proportionate tests, and run acceptance commands or the safest project-native checks. Pause production deployment, irreversible migration, remote deletion, credential/permission change, paid resources, and destructive rewrite for human approval.

For automation, update `coding-result.md` and request `coding` to `code_review`. For compatibility, update `docs/.hermes/result.md`. Include status, assumptions, files, validation, deviations, risks, sources, and candidate paths. Hermes alone marks final completion.

warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
 M README.md
 M docs/.threeforge/tasks/auto-test-debug/design/00-iteration-map.md
 M src/bugfix_loop/llm.py
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV15.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV16.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV16B.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV17.md
?? scripts/opencode_env.py
?? src/bugfix_loop/opencode_config.py
?? tests/test_opencode_config.py
diff --git a/README.md b/README.md
index 9d402dd..51879e9 100644
--- a/README.md
+++ b/README.md
@@ -159,7 +159,7 @@ adapter 閻ㄥ嫬绱戦崣鎴滅瑢瀵洘鎼搁幒銉ュ弳閿涘牆鎯堢拫鍐槸閹恒垽鎷￠妴涓E 鏉堝湱鏅敍澶庮潌 `docs/adap
 
 | 閸欐﹢鍣?| 鐠囧瓨妲?|
 |------|------|
-| `BUGFIX_LLM_PROVIDER` | `mock` / `openai-compatible` / `anthropic` |
+| `BUGFIX_LLM_PROVIDER` | `mock` / `openai-compatible` / `anthropic` / `opencode`閿涘牊閮ㄩ悽?OpenCode 閼奉亣闊╅柊宥囩枂閿涘矁顫?`opencode_config.py`閿涙卜pencode.ai 缂冩垵鍙ч懛顏勫З闂勫嫬鐢ù蹇氼潔閸?UA 娑?`x-opencode-session`閿涘苯褰查悽?`BUGFIX_LLM_USER_AGENT` / `BUGFIX_LLM_SESSION_ID` 鐟曞棛娲婇敍?|
 | `BUGFIX_LLM_BASE_URL` | OpenAI 閸忕厧顔愮粩顖滃仯閿涘牓绮拋?`https://api.openai.com/v1`閿?|
 | `BUGFIX_LLM_API_KEY` | API key閿涘潊nthropic 娑旂喎褰查悽?`ANTHROPIC_API_KEY`閿?|
 | `BUGFIX_LLM_MODEL` | 濡€崇€烽崥?|
diff --git a/src/bugfix_loop/llm.py b/src/bugfix_loop/llm.py
index ff4fb71..ccd4f90 100644
--- a/src/bugfix_loop/llm.py
+++ b/src/bugfix_loop/llm.py
@@ -8,6 +8,8 @@ API key is configured, otherwise openai-compatible):
   - ``anthropic``: Anthropic Messages API via urllib.
   - ``mock``: deterministic offline outputs so the whole graph runs with no
     network and no key.  Used for tests and demos.
+  - ``opencode``: reuse the provider/model configured in OpenCode itself
+    (see :mod:`bugfix_loop.opencode_config`).
 
 Transport, error classification, retries and ``.env`` loading live in the
 framework; this module keeps the project's ``BUGFIX_LLM_*`` environment prefix,
@@ -94,13 +96,24 @@ class MockLLM(MockChatLLM):
 
 
 class OpenAICompatLLM(_OpenAICompatLLM):
-    """OpenAI-compatible provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``."""
+    """OpenAI-compatible provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``.
 
-    def __init__(self, *args, max_retries: int | None = None, **kwargs) -> None:
+    ``extra_headers`` are added to every request (the OpenCode Go gateway
+    needs a browser user agent and an ``x-opencode-session`` header).
+    """
+
+    def __init__(self, *args, max_retries: int | None = None, extra_headers=None, **kwargs) -> None:
         if max_retries is None:
             max_retries = llm_max_retries(ENV_PREFIX)
+        self.extra_headers = dict(extra_headers or {})
         super().__init__(*args, max_retries=max_retries, **kwargs)
 
+    def _request(self, system: str, user: str, *, json_mode: bool, stream: bool):
+        request = super()._request(system, user, json_mode=json_mode, stream=stream)
+        for name, value in self.extra_headers.items():
+            request.add_header(name, value)
+        return request
+
 
 class AnthropicLLM(_AnthropicLLM):
     """Anthropic provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``."""
@@ -130,6 +143,20 @@ def get_llm() -> LLM:
         provider = "openai-compatible" if api_key else "mock"
     if provider == "mock":
         return MockLLM()
+    if provider == "opencode":
+        # Reuse the model OpenCode itself is configured with.  The mapping is
+        # passed explicitly so the key never lands in os.environ.
+        from .opencode_config import opencode_llm_env, opencode_request_headers
+
+        values = opencode_llm_env()
+        base_url = values[f"{ENV_PREFIX}_BASE_URL"]
+        return OpenAICompatLLM(
+            base_url=base_url,
+            api_key=values[f"{ENV_PREFIX}_API_KEY"],
+            model=values[f"{ENV_PREFIX}_MODEL"],
+            timeout=llm_timeout(),
+            extra_headers=opencode_request_headers(base_url),
+        )
     return chat_from_env(prefix=ENV_PREFIX)
 
 

codex
閻╊喖澧犲銉ょ稊閸栨椽鍣烽梽銈囨窗閺嶅洣鍞惍浣割樆鏉╂ɑ婀侀弮銏犵摠 review 娴溠呭⒖閸滃矁顔曠拋鈩冩瀮濡楋絾鏁奸崝顭掔幢閹存垳绱伴幎濠傜暊娴狀剝顫嬫稉楦垮剹閺咁垽绱濋崣顏勵吀閺屻儲婀版潪?header 閻╃鍙ф晶鐐哄櫤閿涘苯鑻熺涵顔款吇妞ゅ湱娲板銉﹀复閺傚洣娆㈤弰顖氭儊闂勬劕鐣炬灞炬暪閼煎啫娲块妴?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-ChildItem -Force AGENTS.md,docs\\.hermes\\context.md,docs\\.hermes\\tasks -ErrorAction SilentlyContinue | Select-Object FullName; Get-Content -Raw -Encoding utf8 src\\bugfix_loop\\opencode_config.py; Get-Content -Raw -Encoding utf8 scripts\\opencode_env.py; Get-Content -Raw -Encoding utf8 tests\\test_opencode_config.py; Get-Content -Raw -Encoding utf8 docs\\.threeforge\\tasks\\auto-test-debug\\design\\REVIEW-CODEX-REV17.md; rg -n \"class _OpenAICompatLLM|def _request|json_mode|stream|extra_headers|KNOWN_BASE_URLS|opencode_request_headers|opencode_llm_env|auth.json\" src tests scripts" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 257ms:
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


def opencode_request_headers(base_url: str, env=None) -> dict:
    """Extra headers the OpenCode Go gateway requires (empty elsewhere).

    Cloudflare in front of the gateway rejects Python-urllib's user agent,
    and requests without ``x-opencode-session`` are refused with
    ``MissingSessionID`` (both verified against the live endpoint).
    """
    env = os.environ if env is None else env
    if "opencode.ai" not in str(base_url):
        return {}
    headers = {
        "User-Agent": (env.get(f"{ENV_PREFIX}_USER_AGENT") or DEFAULT_USER_AGENT)
    }
    session = (env.get(f"{ENV_PREFIX}_SESSION_ID") or "").strip()
    headers["x-opencode-session"] = session or str(uuid.uuid4())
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


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Export an OpenCode provider as bugfix-loop .env values."
    )
    parser.add_argument("--provider", help="provider id (default: from opencode.json model)")
    parser.add_argument("--model", help="model id (default: from opencode.json model)")
    parser.add_argument("--out", default=".env", help="output file (default: .env)")
    parser.add_argument("--force", action="store_true", help="overwrite an existing --out file")
    args = parser.parse_args(argv)

    config = load_json(opencode_config_path())
    default_provider, _, default_model = str(config.get("model") or "").partition("/")
    provider_name = args.provider or default_provider
    if not provider_name:
        raise SystemExit("error: no provider selected and opencode.json has no model")
    model_name = args.model or (
        default_model if provider_name == default_provider else ""
    )

    auth_file = auth_path()
    auth = load_json(auth_file) if auth_file else {}

    values = build_env(config, auth, provider_name, model_name, os.environ)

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

"""Iteration #24: reuse OpenCode's model configuration.

Fake config/auth files only: the real credentials are never read.

    PYTHONPATH=src python -m unittest tests.test_opencode_config -v
"""

from __future__ import annotations

import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import llm as llm_mod  # noqa: E402
from bugfix_loop import opencode_config  # noqa: E402

SENTINEL = "sentinel-key-123"


class OpencodeConfigTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.config_dir = self.root / "config"
        self.config_dir.mkdir()
        self.config_path = self.config_dir / "opencode.json"
        self.auth_path = self.root / "auth.json"
        self.write_config(
            {
                "model": "alpha/m1",
                "provider": {
                    "alpha": {
                        "options": {
                            "baseURL": "https://alpha.example/v1",
                            "apiKey": "{env:ALPHA_KEY}",
                        }
                    }
                },
            }
        )
        self.write_auth({"alpha": {"type": "api", "key": SENTINEL}})

    def tearDown(self):
        self._tmp.cleanup()

    def write_config(self, data):
        self.config_path.write_text(json.dumps(data), encoding="utf-8")

    def write_auth(self, data):
        self.auth_path.write_text(json.dumps(data), encoding="utf-8")

    def mapping(self, env=None):
        return opencode_config.opencode_llm_env(
            env if env is not None else {"ALPHA_KEY": SENTINEL},
            config_path=self.config_path,
            auth_path=self.auth_path,
        )

    def test_mapping_from_config_and_env(self):
        values = self.mapping()
        self.assertEqual(
            values,
            {
                "BUGFIX_LLM_PROVIDER": "openai-compatible",
                "BUGFIX_LLM_BASE_URL": "https://alpha.example/v1",
                "BUGFIX_LLM_API_KEY": SENTINEL,
                "BUGFIX_LLM_MODEL": "m1",
            },
        )

    def test_key_falls_back_to_auth_json(self):
        self.write_config(
            {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": {"baseURL": "https://alpha.example/v1"}}},
            }
        )
        self.assertEqual(self.mapping(env={})["BUGFIX_LLM_API_KEY"], SENTINEL)

    def test_oauth_credentials_are_refused(self):
        self.write_config(
            {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": {"baseURL": "https://alpha.example/v1"}}},
            }
        )
        self.write_auth({"alpha": {"type": "oauth", "access": SENTINEL}})
        with self.assertRaises(ValueError) as raised:
            self.mapping(env={})
        message = str(raised.exception)
        self.assertIn("oauth", message)
        self.assertIn("auth.json", message)
        self.assertNotIn(SENTINEL, message)

    def test_missing_key_is_actionable(self):
        self.write_config(
            {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": {"baseURL": "https://alpha.example/v1"}}},
            }
        )
        self.write_auth({})
        with self.assertRaises(ValueError) as raised:
            self.mapping(env={})
        self.assertIn("BUGFIX_LLM_API_KEY", str(raised.exception))

    def test_builtin_provider_uses_the_known_gateway(self):
        self.write_config({"model": "opencode-go/subq"})
        self.write_auth({"opencode-go": {"type": "api", "key": SENTINEL}})
        values = self.mapping(env={})
        self.assertEqual(
            values["BUGFIX_LLM_BASE_URL"],
            opencode_config.KNOWN_BASE_URLS["opencode-go"],
        )
        overridden = self.mapping(env={"BUGFIX_LLM_BASE_URL": "https://gateway/v1"})
        self.assertEqual(overridden["BUGFIX_LLM_BASE_URL"], "https://gateway/v1")

    def test_gateway_headers_are_added_only_for_opencode(self):
        base = opencode_config.KNOWN_BASE_URLS["opencode-go"]
        headers = opencode_config.opencode_request_headers(
            base, env={"BUGFIX_LLM_SESSION_ID": "session-1"}
        )
        self.assertEqual(headers["x-opencode-session"], "session-1")
        self.assertTrue(headers["User-Agent"])
        self.assertEqual(
            opencode_config.opencode_request_headers(
                "https://alpha.example/v1", env={}
            ),
            {},
        )

    def test_request_carries_the_extra_headers(self):
        llm = llm_mod.OpenAICompatLLM(
            base_url="https://alpha.example/v1",
            api_key="k",
            model="m",
            extra_headers={"x-opencode-session": "session-1"},
        )
        request = llm._request("s", "u", json_mode=False, stream=False)
        self.assertEqual(request.get_header("X-opencode-session"), "session-1")

    def test_model_falls_back_to_the_provider_list(self):
        self.write_config(
            {
                "model": "alpha/",
                "provider": {
                    "alpha": {
                        "options": {"baseURL": "https://alpha.example/v1"},
                        "models": {"m2": {}},
                    }
                },
            }
        )
        self.assertEqual(self.mapping()["BUGFIX_LLM_MODEL"], "m2")

    def test_find_config_honours_opencode_config_dir(self):
        env = {"OPENCODE_CONFIG_DIR": str(self.config_dir)}
        self.assertEqual(opencode_config.find_config(env), self.config_path)

    def test_jsonc_comments_and_trailing_commas(self):
        self.config_path.write_text(
            "// leading comment\n"
            "{\n"
            '  "model": "alpha/m1", // inline comment\n'
            "  /* block\n"
            "     comment */\n"
            '  "provider": {"alpha": {"options": {"baseURL": "https://a/v1"}}},\n'
            "}\n",
            encoding="utf-8",
        )
        values = opencode_config.opencode_llm_env(
            {"ALPHA_KEY": SENTINEL},
            config_path=self.config_path,
            auth_path=self.auth_path,
        )
        self.assertEqual(values["BUGFIX_LLM_MODEL"], "m1")

    def test_model_env_fallback(self):
        self.write_config(
            {
                "model": "alpha/",
                "provider": {"alpha": {"options": {"baseURL": "https://a/v1"}}},
            }
        )
        values = self.mapping(env={"ALPHA_KEY": SENTINEL, "BUGFIX_LLM_MODEL": "from-env"})
        self.assertEqual(values["BUGFIX_LLM_MODEL"], "from-env")

    def test_unreadable_config_reports_only_the_file_name(self):
        target = self.root / "broken" / "opencode.json"
        target.mkdir(parents=True)  # a directory: read_text raises OSError
        with self.assertRaises(ValueError) as raised:
            opencode_config.load_json_file(target)
        message = str(raised.exception)
        self.assertIn("opencode.json", message)
        self.assertNotIn(str(self.root), message)

    def test_malformed_config_types_are_rejected(self):
        cases = {
            "provider list": {"model": "alpha/m1", "provider": []},
            "options string": {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": "nope"}},
            },
            "models list": {
                "model": "alpha/m1",
                "provider": {"alpha": {"models": []}},
            },
        }
        for label, data in cases.items():
            with self.subTest(label):
                self.write_config(data)
                with self.assertRaises(ValueError):
                    self.mapping()

    def test_get_llm_builds_the_client_without_leaking_the_key(self):
        stdout, stderr = io.StringIO(), io.StringIO()
        environ = {
            "OPENCODE_CONFIG_DIR": str(self.config_dir),
            "BUGFIX_LLM_PROVIDER": "opencode",
            "ALPHA_KEY": SENTINEL,
        }
        before = dict(os.environ)
        with mock.patch.dict(os.environ, environ), contextlib.redirect_stdout(
            stdout
        ), contextlib.redirect_stderr(stderr):
            llm = llm_mod.get_llm()
        self.assertEqual(dict(os.environ), before)  # nothing written back
        self.assertTrue(hasattr(llm, "complete"))
        self.assertEqual(llm.extra_headers, {})  # non-OpenCode host
        self.assertEqual(llm.base_url, "https://alpha.example/v1")
        self.assertEqual(llm.model, "m1")
        self.assertNotIn(SENTINEL, stdout.getvalue() + stderr.getvalue())

    def test_get_llm_adds_gateway_headers_for_opencode_go(self):
        self.write_config({"model": "opencode-go/subq"})
        self.write_auth({"opencode-go": {"type": "api", "key": SENTINEL}})
        environ = {
            "OPENCODE_CONFIG_DIR": str(self.config_dir),
            "BUGFIX_LLM_PROVIDER": "opencode",
            "BUGFIX_LLM_SESSION_ID": "session-1",
        }
        with mock.patch.dict(os.environ, environ), mock.patch.object(
            opencode_config, "find_auth", return_value=self.auth_path
        ):
            llm = llm_mod.get_llm()
        self.assertEqual(
            llm.base_url, opencode_config.KNOWN_BASE_URLS["opencode-go"]
        )
        self.assertEqual(llm.extra_headers["x-opencode-session"], "session-1")
        self.assertTrue(llm.extra_headers["User-Agent"])


if __name__ == "__main__":
    unittest.main()

OpenAI Codex v0.177.4
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6-luna
provider: openai
approval: never
sandbox: read-only
reasoning effort: high
reasoning summaries: none
session id: 01a291c1-64ac-76a0-9dd2-f302119f1d3e
--------
user
缂佹鍓欏畷鍕▔閸愵厾鏋傞柛銉у仜椤撴悂鏁嶉崸鐢17闁挎稑顦埀顒€鍊歌ぐ褏鎷犵拠宸悁闁?E:\_Proj\LangGraphProj\bugfix-loop 闁哄牜浜濊ぐ浣圭閵堝懍绱ｅù锝嗙矊鐏忣垱绋夐鐘崇暠闁哄牃鍋撻柡鍌涙緲椤ゅ啴鏌岃箛銉х#24 闁?header 闁衡偓椤栨稑鐦柨娑橆檧缁?
- opencode_config.py闁挎稒顑歂OWN_BASE_URLS闁挎稑娼祊encode-go 闁?https://opencode.ai/inference/go/openai/v1闁挎稑鏈闈涒攦?opencode debug config闁挎稑顦埀顑跨嫍pencode_request_headers闁挎稑鐗呯划?opencode.ai 濞戞挾绮┃鈧柛鏃傚У缁佽崵鎲撮崼婵囩彜 UA + x-opencode-session闁挎稑鑻ぐ鏌ユ偨?BUGFIX_LLM_USER_AGENT / BUGFIX_LLM_SESSION_ID 閻熸洖妫涘ú濠囨晬?- llm.py闁挎稒鐡宲enAICompatLLM 闁衡偓椤栨稑鐦?extra_headers闁挎稑鐗愰々顐︽儎?_request 婵炲鍔岄崣鍡涙晬婢舵稓骞et_llm 闁?opencode 闁告帒妫欓弫顕€鎯勭€涙ê澶嶉柡瀣閳ь剛濮鹃姘辩尵?- scripts/opencode_env.py闁挎稒鑹鹃幃鎾寸▔閳?known URL 闁搞儳鍋ら埀顑藉亾
- README闁挎稒顒猺ovider 閻炴稏鍔忛鈺呭及?閻庡湱鍋犻惁澶愭晬濮濇几rl 閻?UA + session 濠㈣埖娼欓顔剧磾閹存繂褰犻弶鈺傛煥濞?200闁挎稒鐭歶gfix-loop get_llm().complete() 閺夆晜鏌ㄥú?OK闁?闂佹彃绉堕崑锝夋晬?1. header 婵炲鍔岄崣鍡涘及椤栨碍鍎婇柛娆樺灥閸忔ê鈻旈崟顒傜 key闁挎稑鐗呯粭澶嬫償閺冩挾绀嗛柨娑欑ession/UA 閻熸洖妫涘ú濠囧磹閼测晜鐣辨繛澶堝妼閸欏棝妫冮～顔剧header 闁稿﹤鍚嬪鐢告嚊椤忓棗绠氬褍鍟ぐ澶愭煂韫囥儳绀夐柛姘煎亝瀹曡尙鎮扮仦鑲╃獥闁诡剙瀛╅悧閬嶆晬婢跺牃鍋?2. KNOWN_BASE_URLS 缁绢収鍓涚槐顏堟儘娴ｇ儤鐣遍柛娆愮墳閸ㄦ绋夋惔銈庢船闁烩晜鐗旂槐顓㈠礂閸垽鐛撻柨娑樻綇onfig baseURL > env > known闁挎稑顦埀?3. _request 閻熸洖妫涘ú濠囧及椤栨碍鍎婇柣顔芥綑濞兼牕顩奸崱妯间桓濠靛倹鍨圭€规娊鏁嶉崸鐨宺eam/json_mode闁挎稑顦埀?4. 婵炴潙顑堥惁顖滄嫻閵娾晛娅ら柨娑欑摠request 闁哄偆鍙€閳诲牓寮伴姘剨閻℃帒鍟块¨鍕晬濞岊晪t_llm 婵炴潙顑堥惁顖炲及椤栨碍鍎婇梻鍛⒒椤洭鎯囬悢椋庢澖 auth.json闁?闁糕晞娅ｉ崵搴ㄦ晬濮濆尪THONPATH=src python -m unittest discover -s tests -q 闁?Ran 229 tests, OK闁? 濞?Windows 闂佸じ鐒︾粊瀵告嫚?skip闁挎稑顦埀?閺夊牊鎸搁崵?VERDICT: go | adjust | no-go + MUST_FIX / OPTIONAL / NOTES闁挎稑娼歩le:line + 闁告瑯鍨甸惁澶嬪椤忓嫬鐏查柟璇″櫙缁辨岸濡?

hook: SessionStart
hook: SessionStart Completed
hook: UserPromptSubmit
hook: UserPromptSubmit Completed
codex
閻忓繐绻楅幖鎰板传閵夘垳绀夐柟瀛樺灣缁变即骞愭径濠傛锭閻犲洩顕ч鎼佸蓟閵夈儺妲遍柣鐐叉４缁变即宕楅崼鐔哄閻庨潧缍婇妴宥夋儎椤旂粯宕查柛鏂哄墲钘熼柟?閻熸瑥瀚崹顖炲棘閸ワ附顐藉☉鎾抽娴兼劖鎷呭鍐ㄩ殬鐎瑰壊鍠栫槐鎾绘晬鐏炶棄鏅欐繛?header 婵炲鍔岄崣鍡涘Υ娑斾阜L 濞村吋锚閸樻稓鐥閳ь兛鐒﹂、瀣几鐠轰警娈╃紒鎾呯畱閹锋澘霉鐎ｎ厾妲搁梻鍛⒒椤洭鏌呴幇鑸偓宥夊箥閹冭閻犲洣妞掗崥澶愭儍閸曨垱锛栧Λ鐗埱滈埀?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-Content -Raw -Encoding utf8 C:\\Users\\E_Ye\\.codex\\skills\\project-coder\\SKILL.md; Get-ChildItem -Force docs\\.hermes -ErrorAction SilentlyContinue | Select-Object Name,FullName; git status --short; git diff -- opencode_config.py src scripts README.md tests" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 298ms:
---
name: project-coder
description: Execute scoped software coding tasks from approved requirements or architecture, including features, bug fixes, refactors, tests, gameplay, presentation, and tooling. Use when Codex must inspect project rules, apply an architecture gate, retrieve relevant KnowledgeBase experience when authorized, edit code, run validation, and write a structured Hermes result without redesigning the system.
---

# Project Coder

Implement the smallest complete change allowed by the task. Treat project rules and approved architecture as authoritative.

## Start

1. Resolve the project root and read applicable `AGENTS.md` plus project development rules.
2. Read the active Hermes task when present: `docs/.hermes/tasks/<task-id>/` for automation, otherwise `docs/.hermes/context.md`.
3. Read referenced requirements, architecture, plan, allowed/forbidden paths, and acceptance commands.
4. Do not access KnowledgeBase or Forge unless authorized by the task.

## Architecture gate

- **Architecture-driven**: Implement sufficient architecture and plan without silently changing contracts.
- **Local change**: Without architecture, permit only a narrow bug fix, test, lint/type repair, behavior-preserving refactor, documentation change, or local implementation with no public-contract change. State assumptions.
- **Return for architecture**: Stop with `needs_architecture` for changes to a core module, public API, cross-module contract, data model, persistence, security boundary, deployment architecture, core dependency, or a game闁炽儲鐛?core loop/state/save/resource/scene architecture.

Also return when requirements conflict with architecture or a safe local decision is impossible. A merely existing architecture file is not approval.

## Knowledge loop

When KnowledgeBase access is authorized:

1. Before coding, query `memory/_index/online-brain-keywords.md` and read at most three relevant sources.
2. Query incrementally on a meaningful module/framework switch.
3. After build, test, lint, or type-check failure, search matching experience before repeating a repair.
4. On repeated failure, change diagnosis and record attempts.
5. At completion, write reusable sanitized knowledge only to `_KnowledgeBase/_inbox/pending/` and only when writes are authorized.

Authority: `project rules > architecture/plan > Hermes task > Forge docs > KnowledgeBase > model experience`.

Report conflicts; general knowledge never overrides project architecture. Do not persist identifying company-project details.

## Implement and report

Inspect before editing, modify only allowed paths, preserve unrelated changes, add proportionate tests, and run acceptance commands or the safest project-native checks. Pause production deployment, irreversible migration, remote deletion, credential/permission change, paid resources, and destructive rewrite for human approval.

For automation, update `coding-result.md` and request `coding` to `code_review`. For compatibility, update `docs/.hermes/result.md`. Include status, assumptions, files, validation, deviations, risks, sources, and candidate paths. Hermes alone marks final completion.

warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
warning: unable to access 'C:\Users\E_Ye/.config/git/ignore': Permission denied
 M README.md
 M docs/.threeforge/tasks/auto-test-debug/design/00-iteration-map.md
 M src/bugfix_loop/llm.py
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV15.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV16.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV16B.md
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV17.md
?? scripts/opencode_env.py
?? src/bugfix_loop/opencode_config.py
?? tests/test_opencode_config.py
diff --git a/README.md b/README.md
index 9d402dd..51879e9 100644
--- a/README.md
+++ b/README.md
@@ -159,7 +159,7 @@ adapter 闁汇劌瀚槐鎴﹀矗閹存粎鐟㈢€殿喗娲橀幖鎼佸箳閵夈儱寮抽柨娑樼墕閹牏鎷崘顓犳Ц闁规亽鍨介幏锟犲Υ娑擃搳E 閺夊牆婀遍弲顐︽晬婢跺寒娼?`docs/adap
 
 | 闁告瑦锕㈤崳?| 閻犲洤鐡ㄥΣ?|
 |------|------|
-| `BUGFIX_LLM_PROVIDER` | `mock` / `openai-compatible` / `anthropic` |
+| `BUGFIX_LLM_PROVIDER` | `mock` / `openai-compatible` / `anthropic` / `opencode`闁挎稑鐗婇柈銊╂偨?OpenCode 闁煎浜ｉ棅鈺呮煀瀹ュ洨鏋傞柨娑樼焷椤?`opencode_config.py`闁挎稒鍗減encode.ai 缂傚啯鍨甸崣褔鎳涢鍕楅梻鍕閻㈩偄霉韫囨凹娼旈柛?UA 濞?`x-opencode-session`闁挎稑鑻ぐ鏌ユ偨?`BUGFIX_LLM_USER_AGENT` / `BUGFIX_LLM_SESSION_ID` 閻熸洖妫涘ú濠囨晬?|
 | `BUGFIX_LLM_BASE_URL` | OpenAI 闁稿繒鍘ч鎰博椤栨粌浠柨娑樼墦缁垳鎷?`https://api.openai.com/v1`闁?|
 | `BUGFIX_LLM_API_KEY` | API key闁挎稑娼妌thropic 濞戞梻鍠庤ぐ鏌ユ偨?`ANTHROPIC_API_KEY`闁?|
 | `BUGFIX_LLM_MODEL` | 婵☆垪鈧磭鈧兘宕?|
diff --git a/src/bugfix_loop/llm.py b/src/bugfix_loop/llm.py
index ff4fb71..ccd4f90 100644
--- a/src/bugfix_loop/llm.py
+++ b/src/bugfix_loop/llm.py
@@ -8,6 +8,8 @@ API key is configured, otherwise openai-compatible):
   - ``anthropic``: Anthropic Messages API via urllib.
   - ``mock``: deterministic offline outputs so the whole graph runs with no
     network and no key.  Used for tests and demos.
+  - ``opencode``: reuse the provider/model configured in OpenCode itself
+    (see :mod:`bugfix_loop.opencode_config`).
 
 Transport, error classification, retries and ``.env`` loading live in the
 framework; this module keeps the project's ``BUGFIX_LLM_*`` environment prefix,
@@ -94,13 +96,24 @@ class MockLLM(MockChatLLM):
 
 
 class OpenAICompatLLM(_OpenAICompatLLM):
-    """OpenAI-compatible provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``."""
+    """OpenAI-compatible provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``.
 
-    def __init__(self, *args, max_retries: int | None = None, **kwargs) -> None:
+    ``extra_headers`` are added to every request (the OpenCode Go gateway
+    needs a browser user agent and an ``x-opencode-session`` header).
+    """
+
+    def __init__(self, *args, max_retries: int | None = None, extra_headers=None, **kwargs) -> None:
         if max_retries is None:
             max_retries = llm_max_retries(ENV_PREFIX)
+        self.extra_headers = dict(extra_headers or {})
         super().__init__(*args, max_retries=max_retries, **kwargs)
 
+    def _request(self, system: str, user: str, *, json_mode: bool, stream: bool):
+        request = super()._request(system, user, json_mode=json_mode, stream=stream)
+        for name, value in self.extra_headers.items():
+            request.add_header(name, value)
+        return request
+
 
 class AnthropicLLM(_AnthropicLLM):
     """Anthropic provider; retries default to ``BUGFIX_LLM_MAX_RETRIES``."""
@@ -130,6 +143,20 @@ def get_llm() -> LLM:
         provider = "openai-compatible" if api_key else "mock"
     if provider == "mock":
         return MockLLM()
+    if provider == "opencode":
+        # Reuse the model OpenCode itself is configured with.  The mapping is
+        # passed explicitly so the key never lands in os.environ.
+        from .opencode_config import opencode_llm_env, opencode_request_headers
+
+        values = opencode_llm_env()
+        base_url = values[f"{ENV_PREFIX}_BASE_URL"]
+        return OpenAICompatLLM(
+            base_url=base_url,
+            api_key=values[f"{ENV_PREFIX}_API_KEY"],
+            model=values[f"{ENV_PREFIX}_MODEL"],
+            timeout=llm_timeout(),
+            extra_headers=opencode_request_headers(base_url),
+        )
     return chat_from_env(prefix=ENV_PREFIX)
 
 

codex
闁烩晩鍠栨晶鐘差啅閵夈倗绋婇柛鏍ㄦそ閸ｇ兘姊介妶鍥ㄧ獥闁哄秴娲ｉ崬顒勬儘娴ｅ壊妯嗛弶鈺偵戝﹢渚€寮姀鐘垫憼 review 濞存籂鍛挅闁告粌鐭侀鏇犳媼閳╁啯鐎俊妤嬬稻閺佸ジ宕濋…鎺斿耿闁瑰瓨鍨崇槐浼村箮婵犲倻鏆婂ù鐙€鍓濋～瀣▔妤﹀灝鍓归柡鍜佸灲缁辨繈宕ｉ鍕靛悁闁哄被鍎插﹢鐗堟姜?header 闁烩晝顭堥崣褎鏅堕悙鍝勬闁挎稑鑻懟鐔烘兜椤旀鍚囧銈呮贡濞叉澘顩奸妷锕€澶嶉柡鍌氭矗濞嗐垽寮伴姘剨闂傚嫭鍔曢悾鐐殽鐏炵偓鏆柤鐓庡暙濞插潡濡?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-ChildItem -Force AGENTS.md,docs\\.hermes\\context.md,docs\\.hermes\\tasks -ErrorAction SilentlyContinue | Select-Object FullName; Get-Content -Raw -Encoding utf8 src\\bugfix_loop\\opencode_config.py; Get-Content -Raw -Encoding utf8 scripts\\opencode_env.py; Get-Content -Raw -Encoding utf8 tests\\test_opencode_config.py; Get-Content -Raw -Encoding utf8 docs\\.threeforge\\tasks\\auto-test-debug\\design\\REVIEW-CODEX-REV17.md; rg -n \"class _OpenAICompatLLM|def _request|json_mode|stream|extra_headers|KNOWN_BASE_URLS|opencode_request_headers|opencode_llm_env|auth.json\" src tests scripts" in E:\_Proj\LangGraphProj\bugfix-loop

scripts\opencode_env.py:5:``auth.json`` (provider credentials), then writes::
scripts\opencode_env.py:35:KNOWN_BASE_URLS = {"opencode-go": "https://opencode.ai/inference/go/openai/v1"}
scripts\opencode_env.py:60:        Path.home() / ".local" / "share" / "opencode" / "auth.json",
scripts\opencode_env.py:61:        Path(os.environ.get("LOCALAPPDATA", "") or ".") / "opencode" / "auth.json",
scripts\opencode_env.py:148:        base_url = KNOWN_BASE_URLS.get(provider_name, "")
scripts\opencode_env.py:162:            "(not in the environment, opencode.json or auth.json)"
src\bugfix_loop\opencode_config.py:8:and API keys in ``auth.json``::
src\bugfix_loop\opencode_config.py:12::func:`opencode_llm_env` maps that onto the ``BUGFIX_LLM_*`` names.  Secrets
src\bugfix_loop\opencode_config.py:31:KNOWN_BASE_URLS = {
src\bugfix_loop\opencode_config.py:65:    candidates = [Path.home() / ".local" / "share" / "opencode" / "auth.json"]
src\bugfix_loop\opencode_config.py:68:        candidates.append(Path(local) / "opencode" / "auth.json")
src\bugfix_loop\opencode_config.py:150:def opencode_request_headers(base_url: str, env=None) -> dict:
src\bugfix_loop\opencode_config.py:168:def opencode_llm_env(
src\bugfix_loop\opencode_config.py:202:        base_url = KNOWN_BASE_URLS.get(provider_name, "")
src\bugfix_loop\opencode_config.py:227:            f"(checked the environment, opencode.json and auth.json); "
src\bugfix_loop\opencode_config.py:252:    "KNOWN_BASE_URLS",
src\bugfix_loop\opencode_config.py:258:    "opencode_llm_env",
src\bugfix_loop\opencode_config.py:259:    "opencode_request_headers",
src\bugfix_loop\nodes.py:119:    data = _parse_json(llm.complete(system, user, json_mode=True))
src\bugfix_loop\nodes.py:159:    data = _parse_json(llm.complete(system, user, json_mode=True))
src\bugfix_loop\nodes.py:445:    data = _parse_json(llm.complete(system, user, json_mode=True))
tests\fake_dap_adapter.py:16:def read_message(stream):
tests\fake_dap_adapter.py:19:        line = stream.readline()
tests\fake_dap_adapter.py:27:    body = stream.read(size)
tests\fake_dap_adapter.py:29:        chunk = stream.read(size - len(body))
src\bugfix_loop\llm.py:49:#: The node-facing interface: ``complete(system, user, *, json_mode) -> str``.
src\bugfix_loop\llm.py:101:    ``extra_headers`` are added to every request (the OpenCode Go gateway
src\bugfix_loop\llm.py:105:    def __init__(self, *args, max_retries: int | None = None, extra_headers=None, **kwargs) -> None:
src\bugfix_loop\llm.py:108:        self.extra_headers = dict(extra_headers or {})
src\bugfix_loop\llm.py:111:    def _request(self, system: str, user: str, *, json_mode: bool, stream: bool):
src\bugfix_loop\llm.py:112:        request = super()._request(system, user, json_mode=json_mode, stream=stream)
src\bugfix_loop\llm.py:113:        for name, value in self.extra_headers.items():
src\bugfix_loop\llm.py:149:        from .opencode_config import opencode_llm_env, opencode_request_headers
src\bugfix_loop\llm.py:151:        values = opencode_llm_env()
src\bugfix_loop\llm.py:158:            extra_headers=opencode_request_headers(base_url),
src\bugfix_loop\probe.py:576:            for stream in (process.stdin, process.stdout):
src\bugfix_loop\probe.py:578:                    if stream is not None:
src\bugfix_loop\probe.py:579:                        stream.close()
tests\test_opencode_config.py:35:        self.auth_path = self.root / "auth.json"
tests\test_opencode_config.py:61:        return opencode_config.opencode_llm_env(
tests\test_opencode_config.py:79:    def test_key_falls_back_to_auth_json(self):
tests\test_opencode_config.py:100:        self.assertIn("auth.json", message)
tests\test_opencode_config.py:121:            opencode_config.KNOWN_BASE_URLS["opencode-go"],
tests\test_opencode_config.py:127:        base = opencode_config.KNOWN_BASE_URLS["opencode-go"]
tests\test_opencode_config.py:128:        headers = opencode_config.opencode_request_headers(
tests\test_opencode_config.py:134:            opencode_config.opencode_request_headers(
tests\test_opencode_config.py:140:    def test_request_carries_the_extra_headers(self):
tests\test_opencode_config.py:145:            extra_headers={"x-opencode-session": "session-1"},
tests\test_opencode_config.py:147:        request = llm._request("s", "u", json_mode=False, stream=False)
tests\test_opencode_config.py:179:        values = opencode_config.opencode_llm_env(
tests\test_opencode_config.py:237:        self.assertEqual(llm.extra_headers, {})  # non-OpenCode host
tests\test_opencode_config.py:255:            llm.base_url, opencode_config.KNOWN_BASE_URLS["opencode-go"]
tests\test_opencode_config.py:257:        self.assertEqual(llm.extra_headers["x-opencode-session"], "session-1")
tests\test_opencode_config.py:258:        self.assertTrue(llm.extra_headers["User-Agent"])
src\bugfix_loop\dap.py:3:DAP is JSON over a byte stream framed with ``Content-Length`` headers.
src\bugfix_loop\dap.py:29:def read_message(stream) -> dict | None:
src\bugfix_loop\dap.py:30:    """Read one framed message from a binary stream.
src\bugfix_loop\dap.py:38:        line = stream.readline()
src\bugfix_loop\dap.py:41:                raise DAPError("DAP stream ended in the middle of a header")
src\bugfix_loop\dap.py:60:    body = stream.read(size)
src\bugfix_loop\dap.py:62:        chunk = stream.read(size - len(body))
src\bugfix_loop\dap.py:64:            raise DAPError("DAP stream ended in the middle of a message")
tests\test_bugfix_loop.py:307:    def complete(self, system, user, *, json_mode=False):
tests\test_bugfix_loop.py:642:            def complete(self, system, user, *, json_mode=False):
tests\test_bugfix_loop.py:645:                return super().complete(system, user, json_mode=json_mode)

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-Content -Encoding utf8 tests\\test_opencode_config.py | Select-Object -First 280; rg -n \"class _OpenAICompatLLM|def _request\" . --glob \"*.py\" --glob \""'!tests/test_opencode_config.py"; Get-Content -Encoding utf8 src'"\\bugfix_loop\\llm.py | Select-Object -First 180; Get-Content -Encoding utf8 docs\\.threeforge\\tasks\\auto-test-debug\\design\\REVIEW-CODEX-REV17.md; rg -n \"_request\\(|HTTPError|URLError|urlopen|Authorization|stream\" src\\bugfix_loop" in E:\_Proj\LangGraphProj\bugfix-loop
src\bugfix_loop\probe.py:576:            for stream in (process.stdin, process.stdout):
src\bugfix_loop\probe.py:578:                    if stream is not None:
src\bugfix_loop\probe.py:579:                        stream.close()
src\bugfix_loop\llm.py:111:    def _request(self, system: str, user: str, *, json_mode: bool, stream: bool):
src\bugfix_loop\llm.py:112:        request = super()._request(system, user, json_mode=json_mode, stream=stream)
src\bugfix_loop\dap.py:3:DAP is JSON over a byte stream framed with ``Content-Length`` headers.
src\bugfix_loop\dap.py:29:def read_message(stream) -> dict | None:
src\bugfix_loop\dap.py:30:    """Read one framed message from a binary stream.
src\bugfix_loop\dap.py:38:        line = stream.readline()
src\bugfix_loop\dap.py:41:                raise DAPError("DAP stream ended in the middle of a header")
src\bugfix_loop\dap.py:60:    body = stream.read(size)
src\bugfix_loop\dap.py:62:        chunk = stream.read(size - len(body))
src\bugfix_loop\dap.py:64:            raise DAPError("DAP stream ended in the middle of a message")
src\bugfix_loop\dap.py:129:    def send_request(self, command: str, arguments: dict | None = None, *, timeout: float | None = None) -> dict:
src\bugfix_loop\dap.py:174:        return self.send_request(
src\bugfix_loop\dap.py:188:        return self.send_request("launch", arguments)
src\bugfix_loop\dap.py:191:        return self.send_request("attach", arguments)
src\bugfix_loop\dap.py:194:        return self.send_request(
src\bugfix_loop\dap.py:200:        return self.send_request("setExceptionBreakpoints", {"filters": filters})
src\bugfix_loop\dap.py:203:        return self.send_request("configurationDone")
src\bugfix_loop\dap.py:206:        return self.send_request("continue", {"threadId": thread_id}).get("body", {})
src\bugfix_loop\dap.py:209:        return self.send_request("next", {"threadId": thread_id})
src\bugfix_loop\dap.py:212:        return self.send_request("stepIn", {"threadId": thread_id})
src\bugfix_loop\dap.py:215:        return self.send_request("stepOut", {"threadId": thread_id})
src\bugfix_loop\dap.py:218:        return self.send_request("stackTrace", {"threadId": thread_id}).get("body", {})
src\bugfix_loop\dap.py:221:        return self.send_request("scopes", {"frameId": frame_id}).get("body", {})
src\bugfix_loop\dap.py:224:        return self.send_request(
src\bugfix_loop\dap.py:232:            return self.send_request(

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "@'
import inspect
import loop_graph_core.llm as m
print(inspect.getsourcefile(m))
print(inspect.getsource(m.OpenAICompatLLM._request))
print(inspect.getsource(m.OpenAICompatLLM.complete))
'@ | python -; rg -n \"if \\\"opencode.ai\\\"|User-Agent|x-opencode-session|KNOWN_BASE_URLS|base_url = resolve_env_ref|base_url = \\(env.get|base_url = KNOWN|def _request|def test_request_carries|def test_get_llm|patch.object\" src\\bugfix_loop\\opencode_config.py src\\bugfix_loop\\llm.py scripts\\opencode_env.py tests\\test_opencode_config.py; Get-Content -Encoding utf8 tests\\test_opencode_config.py | Select-Object -Skip 205 -First 60; Get-ChildItem -Force .\\AGENTS.md,.\\docs\\AGENTS.md,.\\src\\AGENTS.md -ErrorAction SilentlyContinue | Select-Object FullName" in E:\_Proj\LangGraphProj\bugfix-loop
 exited 1 in 305ms:
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
ModuleNotFoundError: No module named 'loop_graph_core'
rg: regex parse error:
    (?:if \)
    ^
error: unclosed group
        cases = {
            "provider list": {"model": "alpha/m1", "provider": []},
            "options string": {
                "model": "alpha/m1",
                "provider": {"alpha": {"options": "nope"}},
            },
            "models list": {
                "model": "alpha/m1",
                "provider": {"alpha": {"models": []}},
            },
        }
        for label, data in cases.items():
            with self.subTest(label):
                self.write_config(data)
                with self.assertRaises(ValueError):
                    self.mapping()

    def test_get_llm_builds_the_client_without_leaking_the_key(self):
        stdout, stderr = io.StringIO(), io.StringIO()
        environ = {
            "OPENCODE_CONFIG_DIR": str(self.config_dir),
            "BUGFIX_LLM_PROVIDER": "opencode",
            "ALPHA_KEY": SENTINEL,
        }
        before = dict(os.environ)
        with mock.patch.dict(os.environ, environ), contextlib.redirect_stdout(
            stdout
        ), contextlib.redirect_stderr(stderr):
            llm = llm_mod.get_llm()
        self.assertEqual(dict(os.environ), before)  # nothing written back
        self.assertTrue(hasattr(llm, "complete"))
        self.assertEqual(llm.extra_headers, {})  # non-OpenCode host
        self.assertEqual(llm.base_url, "https://alpha.example/v1")
        self.assertEqual(llm.model, "m1")
        self.assertNotIn(SENTINEL, stdout.getvalue() + stderr.getvalue())

    def test_get_llm_adds_gateway_headers_for_opencode_go(self):
        self.write_config({"model": "opencode-go/subq"})
        self.write_auth({"opencode-go": {"type": "api", "key": SENTINEL}})
        environ = {
            "OPENCODE_CONFIG_DIR": str(self.config_dir),
            "BUGFIX_LLM_PROVIDER": "opencode",
            "BUGFIX_LLM_SESSION_ID": "session-1",
        }
        with mock.patch.dict(os.environ, environ), mock.patch.object(
            opencode_config, "find_auth", return_value=self.auth_path
        ):
            llm = llm_mod.get_llm()
        self.assertEqual(
            llm.base_url, opencode_config.KNOWN_BASE_URLS["opencode-go"]
        )
        self.assertEqual(llm.extra_headers["x-opencode-session"], "session-1")
        self.assertTrue(llm.extra_headers["User-Agent"])


if __name__ == "__main__":
    unittest.main()

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n -F 'if \"opencode.ai\"' src\\bugfix_loop\\opencode_config.py; rg -n -F 'base_url = resolve_env_ref' src\\bugfix_loop\\opencode_config.py scripts\\opencode_env.py; rg -n -F 'base_url = (env.get' src\\bugfix_loop\\opencode_config.py; rg -n -F 'base_url = KNOWN_BASE_URLS' src\\bugfix_loop\\opencode_config.py scripts\\opencode_env.py; rg -n 'def _request|extra_headers|test_request_carries|test_get_llm|find_auth' src\\bugfix_loop\\llm.py tests\\test_opencode_config.py; rg --files -g 'AGENTS.md' -g 'pyproject.toml' -g 'requirements*.txt' -g 'loop_graph_core*' | Select-Object -First 30; Get-Content -Encoding utf8 pyproject.toml | Select-Object -First 120" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 353ms:
158:    if "opencode.ai" not in str(base_url):
src\bugfix_loop\opencode_config.py:198:    base_url = resolve_env_ref(options.get("baseURL"), env)
scripts\opencode_env.py:144:    base_url = resolve_env_ref(options.get("baseURL"), env)
200:        base_url = (env.get(f"{ENV_PREFIX}_BASE_URL") or "").strip()
scripts\opencode_env.py:148:        base_url = KNOWN_BASE_URLS.get(provider_name, "")
src\bugfix_loop\opencode_config.py:202:        base_url = KNOWN_BASE_URLS.get(provider_name, "")
src\bugfix_loop\llm.py:101:    ``extra_headers`` are added to every request (the OpenCode Go gateway
src\bugfix_loop\llm.py:105:    def __init__(self, *args, max_retries: int | None = None, extra_headers=None, **kwargs) -> None:
src\bugfix_loop\llm.py:108:        self.extra_headers = dict(extra_headers or {})
src\bugfix_loop\llm.py:111:    def _request(self, system: str, user: str, *, json_mode: bool, stream: bool):
src\bugfix_loop\llm.py:113:        for name, value in self.extra_headers.items():
src\bugfix_loop\llm.py:158:            extra_headers=opencode_request_headers(base_url),
tests\test_opencode_config.py:140:    def test_request_carries_the_extra_headers(self):
tests\test_opencode_config.py:145:            extra_headers={"x-opencode-session": "session-1"},
tests\test_opencode_config.py:223:    def test_get_llm_builds_the_client_without_leaking_the_key(self):
tests\test_opencode_config.py:237:        self.assertEqual(llm.extra_headers, {})  # non-OpenCode host
tests\test_opencode_config.py:242:    def test_get_llm_adds_gateway_headers_for_opencode_go(self):
tests\test_opencode_config.py:251:            opencode_config, "find_auth", return_value=self.auth_path
tests\test_opencode_config.py:257:        self.assertEqual(llm.extra_headers["x-opencode-session"], "session-1")
tests\test_opencode_config.py:258:        self.assertTrue(llm.extra_headers["User-Agent"])
pyproject.toml
[build-system]
requires = ["setuptools>=77"]
build-backend = "setuptools.build_meta"

[project]
name = "bugfix-loop"
version = "0.1.0"
description = "LangGraph bug-fix loop with a zero-dependency fallback engine"
requires-python = ">=3.10"
dependencies = ["loop-graph-core>=0.1,<0.3"]
license = "MIT"

[project.optional-dependencies]
langgraph = ["langgraph>=0.2"]
cdp = ["websocket-client>=1.7"]

[project.scripts]
bugfix-loop = "bugfix_loop.cli:main"

[tool.setuptools.packages.find]
where = ["src"]

codex
鍏抽敭杈圭晫宸叉牳瀵癸細API key 浠嶇敱妗嗘灦鎸?Authorization 鍙戝線閰嶇疆鐨?base URL锛涙柊澧?UA/session 涓や釜鍥哄畾 header 鏈韩涓嶆嫾鎺?key銆傚彂鐜颁富鏈哄垽瀹氭槸瀛愪覆鍖归厤锛屽彟澶?CR/LF 浼氬湪鏍囧噯搴撳彂閫侀樁娈佃鎷掔粷鑰岄潪鍐欎笂绾胯矾锛涙垜姝ｅ湪鎶婅繖浜涚粨璁哄拰娴嬭瘯瑕嗙洊缂哄彛鏁寸悊鎴愬甫琛屽彿鐨勫垽鎹€?codex
灏忚搐鍝?
**VERDICT: adjust**

### MUST_FIX

- [opencode_config.py:158](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/opencode_config.py:158) 鈥?`"opencode.ai" in str(base_url)` 涓嶆槸涓绘満鍚嶆牎楠屻€備紶鍏?`https://opencode.ai.attacker.example/v1` 鎴?`https://attacker.example/opencode.ai/v1` 涔熶細闄勫姞 `User-Agent` 鍜?`x-opencode-session`锛屼笌鈥滀粎 opencode.ai 涓绘満鈥濅笉绗︼紝鍙兘鎶?session 鍊煎彂缁欏埆鐨勪富鏈恒€傛敼鐢?URL 瑙ｆ瀽鍚庣殑 `hostname` 绮剧‘鍖归厤锛堟垨鏄庣‘鍏佽鐨勫瓙鍩熷悕瑙勫垯锛夈€? 
  **鍙瘉浼垽鎹細**涓婅堪涓や釜闈?`opencode.ai` 涓绘満閮藉簲杩斿洖绌?header锛涚湡瀹?`https://opencode.ai/...` 浠嶅簲杩斿洖缃戝叧 header銆?
### OPTIONAL

- [opencode_config.py:161](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/opencode_config.py:161) 鈥?UA 瑕嗙洊鍊兼病鏈夊幓闄ゆ垨棰勬 CR/LF锛泂ession 鍙幓闄ら灏剧┖鐧斤紝鍐呴儴 CR/LF 浠嶄細淇濈暀銆傛寜 Python 鏍囧噯搴撶殑 HTTP header 鍐欏叆璺緞锛岃繖绫诲€间細鍦ㄥ彂璇锋眰鏃跺洜闈炴硶 header value 鎶涘嚭 `ValueError`锛屼笉浼氬舰鎴愮嚎涓?header 娉ㄥ叆锛涘綋鍓嶇己灏戞樉寮忔牎楠屽拰鍙閿欒銆傚缓璁瀯閫犺姹傚墠鎷掔粷鍚?`\r` 鎴?`\n` 鐨勫€煎苟琛ユ祴璇曘€?- [llm.py:111](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/llm.py:111) 涓?[test_opencode_config.py:140](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_opencode_config.py:140) 鈥?`_request` 娴嬭瘯鍙鐩?`json_mode=False, stream=False` 鍜屼竴涓?session header銆傚疄鐜版妸涓や釜鍙傛暟鍘熸牱浼犵粰 `super()`锛屼唬鐮佷笂娌℃湁鏀瑰彉妗嗘灦琛屼负锛涜嫢瑕侀攣瀹氬绾︼紝鍙ˉ鍏?`json_mode=True`銆乣stream=True` 鏃惰姹備綋涓?header 鐨勬柇瑷€銆?- [opencode_config.py:198](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/opencode_config.py:198) 鈥?浼樺厛绾у疄鐜颁负 config `baseURL` 鈫?`BUGFIX_LLM_BASE_URL` 鈫?`KNOWN_BASE_URLS`锛岀鍚堣姹傘€傜幇鏈夋祴璇曡鐩栦簡 env 瑕嗙洊 known锛屼絾娌℃湁鐩存帴璇佹槑 config `baseURL` 浼樺厛浜?env銆傚彲琛ヤ竴鏉″垽鍒祴璇曘€?- [scripts/opencode_env.py:35](/E:/_Proj/LangGraphProj/bugfix-loop/scripts/opencode_env.py:35) 鈥?鑴氭湰鍗曠嫭缁存姢涓€浠?known URL锛屼笌妯″潡甯搁噺瀛樺湪婕傜Щ椋庨櫓锛涘綋鍓?URL 鍜屽洖閫€椤哄簭涓€鑷淬€傚彲璁╀袱澶勫叡浜暟鎹紝鎴栧姞涓€鑷存€ф祴璇曘€?
### NOTES

- 褰撳墠鏂板 header 鐨勫悕绉板浐瀹氫负 UA 鍜?session锛涙病鏈夋妸 API key 鏀捐繘杩欎簺 header銆俙OpenAICompatLLM` 鍏堣皟鐢ㄧ埗绫?`_request`锛屽啀鍔?header锛屽洜姝ゆ鏋跺師鏈夌殑 Authorization 澶勭悊浠嶇敱鐖剁被璐熻矗銆侫PI key 浼氭寜鏃㈡湁瀹㈡埛绔绾﹀彂寰€閰嶇疆鐨?base URL銆?- get_llm 闅旂鐪嬭捣鏉ュ厖鍒嗭細[test_opencode_config.py:223](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_opencode_config.py:223) 鐢ㄤ复鏃堕厤缃拰鐜鍙橀噺锛屼笖璇ョ敤渚嬬殑 key 鍙粠 `ALPHA_KEY` 瑙ｆ瀽锛屽洜姝や笉浼氬洖閫€璇诲彇鐪熷疄 `auth.json`锛涚綉鍏崇敤渚嬪湪 [test_opencode_config.py:242](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_opencode_config.py:242) 鏄庣‘鎶?`find_auth` 鎸囧悜涓存椂鏂囦欢銆?- 鏈繍琛屾祴璇曪紱鎸夊彧璇诲鏌ヨ姹傦紝浠呬緷鎹綋鍓嶄唬鐮佸拰浣犳彁渚涚殑 229 椤瑰熀绾跨粨鏋溿€?hook: Stop
hook: Stop Failed
tokens used
32,517
灏忚搐鍝?
**VERDICT: adjust**

### MUST_FIX

- [opencode_config.py:158](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/opencode_config.py:158) 鈥?`"opencode.ai" in str(base_url)` 涓嶆槸涓绘満鍚嶆牎楠屻€備紶鍏?`https://opencode.ai.attacker.example/v1` 鎴?`https://attacker.example/opencode.ai/v1` 涔熶細闄勫姞 `User-Agent` 鍜?`x-opencode-session`锛屼笌鈥滀粎 opencode.ai 涓绘満鈥濅笉绗︼紝鍙兘鎶?session 鍊煎彂缁欏埆鐨勪富鏈恒€傛敼鐢?URL 瑙ｆ瀽鍚庣殑 `hostname` 绮剧‘鍖归厤锛堟垨鏄庣‘鍏佽鐨勫瓙鍩熷悕瑙勫垯锛夈€? 
  **鍙瘉浼垽鎹細**涓婅堪涓や釜闈?`opencode.ai` 涓绘満閮藉簲杩斿洖绌?header锛涚湡瀹?`https://opencode.ai/...` 浠嶅簲杩斿洖缃戝叧 header銆?
### OPTIONAL

- [opencode_config.py:161](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/opencode_config.py:161) 鈥?UA 瑕嗙洊鍊兼病鏈夊幓闄ゆ垨棰勬 CR/LF锛泂ession 鍙幓闄ら灏剧┖鐧斤紝鍐呴儴 CR/LF 浠嶄細淇濈暀銆傛寜 Python 鏍囧噯搴撶殑 HTTP header 鍐欏叆璺緞锛岃繖绫诲€间細鍦ㄥ彂璇锋眰鏃跺洜闈炴硶 header value 鎶涘嚭 `ValueError`锛屼笉浼氬舰鎴愮嚎涓?header 娉ㄥ叆锛涘綋鍓嶇己灏戞樉寮忔牎楠屽拰鍙閿欒銆傚缓璁瀯閫犺姹傚墠鎷掔粷鍚?`\r` 鎴?`\n` 鐨勫€煎苟琛ユ祴璇曘€?- [llm.py:111](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/llm.py:111) 涓?[test_opencode_config.py:140](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_opencode_config.py:140) 鈥?`_request` 娴嬭瘯鍙鐩?`json_mode=False, stream=False` 鍜屼竴涓?session header銆傚疄鐜版妸涓や釜鍙傛暟鍘熸牱浼犵粰 `super()`锛屼唬鐮佷笂娌℃湁鏀瑰彉妗嗘灦琛屼负锛涜嫢瑕侀攣瀹氬绾︼紝鍙ˉ鍏?`json_mode=True`銆乣stream=True` 鏃惰姹備綋涓?header 鐨勬柇瑷€銆?- [opencode_config.py:198](/E:/_Proj/LangGraphProj/bugfix-loop/src/bugfix_loop/opencode_config.py:198) 鈥?浼樺厛绾у疄鐜颁负 config `baseURL` 鈫?`BUGFIX_LLM_BASE_URL` 鈫?`KNOWN_BASE_URLS`锛岀鍚堣姹傘€傜幇鏈夋祴璇曡鐩栦簡 env 瑕嗙洊 known锛屼絾娌℃湁鐩存帴璇佹槑 config `baseURL` 浼樺厛浜?env銆傚彲琛ヤ竴鏉″垽鍒祴璇曘€?- [scripts/opencode_env.py:35](/E:/_Proj/LangGraphProj/bugfix-loop/scripts/opencode_env.py:35) 鈥?鑴氭湰鍗曠嫭缁存姢涓€浠?known URL锛屼笌妯″潡甯搁噺瀛樺湪婕傜Щ椋庨櫓锛涘綋鍓?URL 鍜屽洖閫€椤哄簭涓€鑷淬€傚彲璁╀袱澶勫叡浜暟鎹紝鎴栧姞涓€鑷存€ф祴璇曘€?
### NOTES

- 褰撳墠鏂板 header 鐨勫悕绉板浐瀹氫负 UA 鍜?session锛涙病鏈夋妸 API key 鏀捐繘杩欎簺 header銆俙OpenAICompatLLM` 鍏堣皟鐢ㄧ埗绫?`_request`锛屽啀鍔?header锛屽洜姝ゆ鏋跺師鏈夌殑 Authorization 澶勭悊浠嶇敱鐖剁被璐熻矗銆侫PI key 浼氭寜鏃㈡湁瀹㈡埛绔绾﹀彂寰€閰嶇疆鐨?base URL銆?- get_llm 闅旂鐪嬭捣鏉ュ厖鍒嗭細[test_opencode_config.py:223](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_opencode_config.py:223) 鐢ㄤ复鏃堕厤缃拰鐜鍙橀噺锛屼笖璇ョ敤渚嬬殑 key 鍙粠 `ALPHA_KEY` 瑙ｆ瀽锛屽洜姝や笉浼氬洖閫€璇诲彇鐪熷疄 `auth.json`锛涚綉鍏崇敤渚嬪湪 [test_opencode_config.py:242](/E:/_Proj/LangGraphProj/bugfix-loop/tests/test_opencode_config.py:242) 鏄庣‘鎶?`find_auth` 鎸囧悜涓存椂鏂囦欢銆?- 鏈繍琛屾祴璇曪紱鎸夊彧璇诲鏌ヨ姹傦紝浠呬緷鎹綋鍓嶄唬鐮佸拰浣犳彁渚涚殑 229 椤瑰熀绾跨粨鏋溿€?
