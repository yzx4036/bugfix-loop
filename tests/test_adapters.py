"""Iterations #10/#11/#12: engine test adapters (Unity / Godot / Playwright).

Real engines are resolved from the environment; these tests drive fake
executables so the normalisation logic is verified without any engine
installed.

    PYTHONPATH=src python -m unittest tests.test_adapters -v
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
import threading
import unittest
import uuid
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from bugfix_loop import adapters as adapters_mod  # noqa: E402

TESTS_DIR = Path(__file__).parent


def _command(script: str) -> str:
    return f'"{sys.executable}" "{TESTS_DIR / script}"'


class EngineAdapterTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = Path(self._tmp.name) / "repo"
        self.repo.mkdir()

    def tearDown(self):
        self._tmp.cleanup()

    def test_unity_adapter_resolves_and_injects_flags(self):
        with mock.patch.dict(os.environ, {"UNITY_EXE": _command("fake_unity.py")}):
            code, output = adapters_mod.unity_batchmode_adapter(
                "Unity -runTests -testPlatform EditMode",
                cwd=str(self.repo),
                timeout=5,
            )
        self.assertEqual(code, 0, output)
        for flag in (
            "-batchmode",
            "-nographics",
            "-projectPath .",
            "-logFile -",
            "-testResults",
        ):
            self.assertIn(flag, output)
        self.assertTrue((self.repo / "unity-test-results.xml").is_file())
        self.assertIn("unity results: total=2 passed=2 failed=0", output)

    def test_unity_adapter_propagates_failure(self):
        with mock.patch.dict(os.environ, {"UNITY_EXE": _command("fake_unity.py")}):
            code, _output = adapters_mod.unity_batchmode_adapter(
                "Unity -runTests --fake-fail", cwd=str(self.repo), timeout=5
            )
        self.assertEqual(code, 1)

    def test_unity_report_failure_forces_nonzero_exit(self):
        # The process exits 0 but the report says failed=1: the adapter must
        # not trust Unity's exit code.
        with mock.patch.dict(os.environ, {"UNITY_EXE": _command("fake_unity.py")}):
            code, output = adapters_mod.unity_batchmode_adapter(
                "Unity -runTests --fake-zero-exit", cwd=str(self.repo), timeout=5
            )
        self.assertEqual(code, 1, output)
        self.assertIn("forcing a non-zero exit", output)

    def test_unity_missing_report_is_failure(self):
        with mock.patch.dict(os.environ, {"UNITY_EXE": _command("fake_unity.py")}):
            code, output = adapters_mod.unity_batchmode_adapter(
                "Unity -runTests --fake-no-results", cwd=str(self.repo), timeout=5
            )
        self.assertEqual(code, 1, output)
        self.assertIn("no parseable test report", output)

    def test_unity_adapter_respects_the_callers_timeout(self):
        with mock.patch.dict(os.environ, {"UNITY_EXE": _command("fake_unity.py")}), \
                mock.patch.object(adapters_mod, "run_cmd", return_value=(0, "")) as run:
            adapters_mod.unity_batchmode_adapter(
                "Unity -runTests", cwd=str(self.repo), timeout=7
            )
        self.assertEqual(run.call_args.kwargs["timeout"], 7)

    def test_ensure_flag_recognizes_the_equals_form(self):
        self.assertEqual(
            adapters_mod._ensure_flag("Unity -testResults=x.xml", "-testResults", '"y.xml"'),
            "Unity -testResults=x.xml",
        )

    def test_unity_adapter_without_editor(self):
        with mock.patch.dict(
            os.environ,
            {"UNITY_EXE": "", "PROGRAMFILES": str(self.repo / "missing")},
        ):
            with self.assertRaises(ValueError) as raised:
                adapters_mod.unity_batchmode_adapter("Unity -runTests", cwd=str(self.repo))
        self.assertIn("Unity", str(raised.exception))

    def test_godot_adapter_resolves_generic_token(self):
        with mock.patch.dict(os.environ, {"GODOT_EXE": _command("fake_godot.py")}):
            code, output = adapters_mod.godot_headless_adapter(
                "godot -s addons/gut/gut_cmdln.gd", cwd=str(self.repo)
            )
        self.assertEqual(code, 0, output)
        self.assertIn("--headless", output)
        self.assertIn("gut_cmdln.gd", output)

    def test_godot_adapter_without_engine(self):
        with mock.patch.dict(os.environ, {"GODOT_EXE": ""}), mock.patch.object(
            adapters_mod.shutil, "which", return_value=None
        ):
            with self.assertRaises(ValueError):
                adapters_mod.godot_headless_adapter("godot -s x.gd", cwd=str(self.repo))

    def test_playwright_adapter_surfaces_report_dirs(self):
        with mock.patch.dict(os.environ, {"PLAYWRIGHT_CMD": _command("fake_playwright.py")}):
            code, output = adapters_mod.playwright_adapter(
                "npx playwright test", cwd=str(self.repo)
            )
        self.assertEqual(code, 0, output)
        self.assertIn("[artifacts] playwright-report/index.html, test-results", output)

    def test_playwright_adapter_propagates_failure(self):
        with mock.patch.dict(os.environ, {"PLAYWRIGHT_CMD": _command("fake_playwright.py")}):
            code, _output = adapters_mod.playwright_adapter(
                "playwright test --fake-fail", cwd=str(self.repo)
            )
        self.assertEqual(code, 1)

    def test_playwright_stale_reports_are_not_reported(self):
        report = self.repo / "playwright-report"
        report.mkdir()
        stale = report / "index.html"
        stale.write_text("<html/>", encoding="utf-8")
        old = 1_000_000_000.0  # far in the past
        os.utime(stale, (old, old))
        with mock.patch.dict(os.environ, {"PLAYWRIGHT_CMD": _command("fake_playwright.py")}):
            code, output = adapters_mod.playwright_adapter(
                "playwright test --fake-no-report", cwd=str(self.repo)
            )
        self.assertEqual(code, 0, output)
        self.assertNotIn("[artifacts]", output)

    def test_registry_exposes_engine_adapters(self):
        self.assertTrue(
            {"shell", "unity-batchmode", "godot-headless", "playwright"}
            <= set(adapters_mod.adapter_names())
        )


class DeviceAdapterTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.repo = self.root / "repo"
        self.repo.mkdir()
        self.lock_dir = self.root / "locks"
        self.record = self.root / "device.jsonl"

    def tearDown(self):
        self._tmp.cleanup()

    def _env(self, **extra):
        base = {
            "HDC_EXE": _command("fake_hdc.py"),
            "ADB_EXE": _command("fake_adb.py"),
            "BUGFIX_DEVICE_LOCK_DIR": str(self.lock_dir),
            "FAKE_HDC_RECORD": str(self.record),
        }
        base.update(extra)
        return mock.patch.dict(os.environ, base)

    def _records(self):
        if not self.record.exists():
            return []
        return [
            json.loads(line)
            for line in self.record.read_text(encoding="utf-8").splitlines()
        ]

    def test_hdc_adapter_runs_with_connected_device(self):
        with self._env(FAKE_HDC_DEVICE="emulator-5554"):
            code, output = adapters_mod.hdc_adapter(
                "hdc -t emulator-5554 shell am instrument -w", cwd=str(self.repo)
            )
            self.assertEqual(
                adapters_mod.device_lock_path("emulator-5554").parent, self.lock_dir
            )
        self.assertEqual(code, 0, output)
        self.assertEqual(len(self._records()), 1)

    def test_device_lock_path_is_stable_under_concurrency(self):
        # The writability probe used to race on one file name: concurrent
        # callers fell back to the temp dir, splitting the device lock.
        program_data = self.root / "programdata"
        program_data.mkdir()
        paths = []
        errors = []

        def probe():
            try:
                for _ in range(20):
                    paths.append(adapters_mod.device_lock_path("emulator-5554"))
            except Exception as exc:  # noqa: BLE001 - must fail the test
                errors.append(exc)

        environ = {k: v for k, v in os.environ.items() if k != "BUGFIX_DEVICE_LOCK_DIR"}
        environ["PROGRAMDATA"] = str(program_data)
        with mock.patch.dict(os.environ, environ, clear=True):
            threads = [threading.Thread(target=probe) for _ in range(8)]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join()
        self.assertEqual(errors, [])
        self.assertEqual(len(paths), 160)
        self.assertEqual(len(set(paths)), 1, sorted({str(p) for p in paths}))
        self.assertEqual(paths[0].parent, program_data / "bugfix-loop" / "device-locks")

    def test_device_lock_root_probes_once_per_root(self):
        program_data = self.root / "pd-cache"
        program_data.mkdir()
        environ = {k: v for k, v in os.environ.items() if k != "BUGFIX_DEVICE_LOCK_DIR"}
        environ["PROGRAMDATA"] = str(program_data)
        fixed = uuid.UUID(int=0)
        with mock.patch.dict(os.environ, environ, clear=True), mock.patch.object(
            adapters_mod.uuid, "uuid4", side_effect=lambda: fixed
        ) as generator:
            first = adapters_mod.device_lock_path("x")
            second = adapters_mod.device_lock_path("x")
        self.assertEqual(generator.call_count, 1)  # cached: no second probe
        self.assertEqual(first, second)
        self.assertEqual(first.parent, program_data / "bugfix-loop" / "device-locks")

    def test_device_lock_root_retries_after_a_transient_failure(self):
        program_data = self.root / "pd-transient"
        program_data.mkdir()
        environ = {k: v for k, v in os.environ.items() if k != "BUGFIX_DEVICE_LOCK_DIR"}
        environ["PROGRAMDATA"] = str(program_data)
        real_write_text = Path.write_text
        calls = {"n": 0}

        def flaky_write(self_path, *args, **kwargs):
            calls["n"] += 1
            if calls["n"] == 1:
                raise PermissionError("transient")
            return real_write_text(self_path, *args, **kwargs)

        with mock.patch.dict(os.environ, environ, clear=True), mock.patch.object(
            Path, "write_text", flaky_write
        ), mock.patch.object(adapters_mod.time, "monotonic", return_value=1000.0) as clock:
            fallback = Path(tempfile.gettempdir()) / "bugfix-device-locks"
            first = adapters_mod.device_lock_path("x")
            self.assertEqual(first.parent, fallback)
            # within the TTL the failure is remembered, no repeated probing
            second = adapters_mod.device_lock_path("x")
            self.assertEqual(calls["n"], 1)
            self.assertEqual(second, first)
            # after the TTL it retries and can recover the machine-wide root
            clock.return_value = 1000.0 + 61
            third = adapters_mod.device_lock_path("x")
            self.assertEqual(calls["n"], 2)
            self.assertEqual(third.parent, program_data / "bugfix-loop" / "device-locks")

    def test_device_lock_probe_failure_leaves_no_file(self):
        program_data = self.root / "pd-cleanup"
        program_data.mkdir()
        environ = {k: v for k, v in os.environ.items() if k != "BUGFIX_DEVICE_LOCK_DIR"}
        environ["PROGRAMDATA"] = str(program_data)
        real_unlink = Path.unlink
        calls = {"n": 0}

        def flaky_unlink(self_path, *args, **kwargs):
            calls["n"] += 1
            if calls["n"] == 1:
                raise PermissionError("first unlink fails")
            return real_unlink(self_path, *args, **kwargs)

        with mock.patch.dict(os.environ, environ, clear=True), mock.patch.object(
            Path, "unlink", flaky_unlink
        ):
            path = adapters_mod.device_lock_path("x")
        self.assertEqual(path.parent, program_data / "bugfix-loop" / "device-locks")
        leftovers = list((program_data / "bugfix-loop" / "device-locks").glob(".probe-*"))
        self.assertEqual(leftovers, [])

    def test_probe_never_removes_a_directory_it_did_not_create(self):
        # TOCTOU: exists() says "absent" but the mkdir then finds the directory
        # (another process won the race). It must survive our cleanup.
        program_data = self.root / "pd-pre"
        lock_dir = program_data / "bugfix-loop" / "device-locks"
        lock_dir.mkdir(parents=True)
        environ = {k: v for k, v in os.environ.items() if k != "BUGFIX_DEVICE_LOCK_DIR"}
        environ["PROGRAMDATA"] = str(program_data)
        with mock.patch.dict(os.environ, environ, clear=True), mock.patch.object(
            Path, "exists", return_value=False
        ), mock.patch.object(Path, "write_text", side_effect=PermissionError("ro")):
            path = adapters_mod.device_lock_path("x")
        self.assertEqual(path.parent, Path(tempfile.gettempdir()) / "bugfix-device-locks")
        self.assertTrue(lock_dir.is_dir())  # not ours to delete

    def test_hdc_adapter_rejects_missing_device(self):
        with self._env(FAKE_HDC_DEVICE=""):
            code, output = adapters_mod.hdc_adapter(
                "hdc -t ghost shell ls", cwd=str(self.repo)
            )
        self.assertEqual(code, 1)
        self.assertIn("not online", output)
        self.assertEqual(self._records(), [])

    def test_payload_serial_is_not_a_device_selector(self):
        # ``-t`` inside the shell payload must not be mistaken for the selector.
        with self._env(FAKE_HDC_DEVICE="phone"):
            code, output = adapters_mod.hdc_adapter(
                'hdc shell "echo -t ghost"', cwd=str(self.repo)
            )
        self.assertEqual(code, 0, output)
        self.assertEqual(len(self._records()), 1)

    def test_hdc_list_failure_is_reported(self):
        with self._env(FAKE_HDC_DEVICE="phone", FAKE_HDC_LIST_FAIL="1"):
            code, output = adapters_mod.hdc_adapter(
                "hdc -t phone shell ls", cwd=str(self.repo)
            )
        self.assertEqual(code, 1)
        self.assertIn("cannot list devices", output)
        self.assertEqual(self._records(), [])

    def test_implicit_single_device_is_locked(self):
        errors = []
        codes = []
        barrier = threading.Barrier(2)

        def worker():
            try:
                barrier.wait(timeout=10)
                code, _out = adapters_mod.hdc_adapter(
                    "hdc shell input tap 1 1", cwd=str(self.repo), timeout=30
                )
                codes.append(code)
            except BaseException as exc:  # noqa: BLE001 - reported below
                errors.append(exc)

        with self._env(FAKE_HDC_DEVICE="phone", FAKE_HDC_DELAY="0.3"):
            threads = [threading.Thread(target=worker) for _ in range(2)]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join(30)
        self.assertEqual(errors, [])
        self.assertEqual(codes, [0, 0])
        spans = sorted(self._records(), key=lambda span: span["start"])
        self.assertEqual(len(spans), 2)
        self.assertGreaterEqual(spans[1]["start"], spans[0]["end"])

    def test_implicit_ambiguous_devices_are_refused(self):
        with self._env(FAKE_HDC_DEVICE="phone,tablet"):
            code, output = adapters_mod.hdc_adapter(
                "hdc shell ls", cwd=str(self.repo)
            )
        self.assertEqual(code, 1)
        self.assertIn("cannot pick a device implicitly", output)
        self.assertEqual(self._records(), [])

    def test_same_device_commands_are_serialised(self):
        errors = []
        barrier = threading.Barrier(2)

        def worker():
            try:
                barrier.wait(timeout=10)
                adapters_mod.hdc_adapter(
                    "hdc -t phone shell input tap 1 1", cwd=str(self.repo), timeout=30
                )
            except BaseException as exc:  # noqa: BLE001 - reported below
                errors.append(exc)

        with self._env(FAKE_HDC_DEVICE="phone", FAKE_HDC_DELAY="0.3"):
            threads = [threading.Thread(target=worker) for _ in range(2)]
            for thread in threads:
                thread.start()
            for thread in threads:
                thread.join(30)
        self.assertEqual(errors, [])
        spans = sorted(self._records(), key=lambda span: span["start"])
        self.assertEqual(len(spans), 2)
        self.assertGreaterEqual(spans[1]["start"], spans[0]["end"])

    def test_adb_adapter_lists_devices(self):
        with self._env(FAKE_ADB_DEVICE="emulator-5554"):
            code, output = adapters_mod.adb_adapter(
                "adb -s emulator-5554 shell ls", cwd=str(self.repo)
            )
        self.assertEqual(code, 0, output)

    def test_adb_adapter_rejects_missing_device(self):
        with self._env(FAKE_ADB_DEVICE=""):
            code, output = adapters_mod.adb_adapter(
                "adb -s ghost shell ls", cwd=str(self.repo)
            )
        self.assertEqual(code, 1)
        self.assertIn("not online", output)

    def test_adb_offline_device_is_refused(self):
        with self._env(FAKE_ADB_DEVICE="phone", FAKE_ADB_STATE="offline"):
            code, output = adapters_mod.adb_adapter(
                "adb -s phone shell ls", cwd=str(self.repo)
            )
        self.assertEqual(code, 1)
        self.assertIn("not online", output)


if __name__ == "__main__":
    unittest.main()
