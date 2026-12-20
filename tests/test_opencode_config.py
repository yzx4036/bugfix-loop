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
        for other in (
            "https://alpha.example/v1",
            "https://opencode.ai.attacker.example/v1",
            "https://attacker.example/opencode.ai/v1",
        ):
            with self.subTest(other):
                self.assertEqual(
                    opencode_config.opencode_request_headers(other, env={}), {}
                )

    def test_header_values_reject_crlf(self):
        base = opencode_config.KNOWN_BASE_URLS["opencode-go"]
        for bad in ("evil\r\nX: 1", "evil\nX: 1"):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    opencode_config.opencode_request_headers(
                        base, env={"BUGFIX_LLM_SESSION_ID": bad}
                    )

    def test_config_base_url_wins_over_env(self):
        self.write_config(
            {
                "model": "alpha/m1",
                "provider": {
                    "alpha": {
                        "options": {
                            "baseURL": "https://from-config/v1",
                            "apiKey": "{env:ALPHA_KEY}",
                        }
                    }
                },
            }
        )
        values = self.mapping(env={"ALPHA_KEY": SENTINEL, "BUGFIX_LLM_BASE_URL": "https://from-env/v1"})
        self.assertEqual(values["BUGFIX_LLM_BASE_URL"], "https://from-config/v1")

    def test_request_carries_the_extra_headers(self):
        llm = llm_mod.OpenAICompatLLM(
            base_url="https://alpha.example/v1",
            api_key="k",
            model="m",
            extra_headers={"x-opencode-session": "session-1"},
        )
        request = llm._request("s", "u", json_mode=False, stream=False)
        self.assertEqual(request.get_header("X-opencode-session"), "session-1")
        body = json.loads(request.data)
        self.assertNotIn("response_format", body)
        streamed = llm._request("s", "u", json_mode=True, stream=True)
        stream_body = json.loads(streamed.data)
        self.assertEqual(stream_body["response_format"], {"type": "json_object"})
        self.assertTrue(stream_body["stream"])
        self.assertEqual(streamed.get_header("X-opencode-session"), "session-1")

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
