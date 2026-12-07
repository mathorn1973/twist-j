"""Exercise scheduling with tiny spawned workers, never scientific replays."""

from __future__ import annotations

from concurrent.futures import Future
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

from tools import check_reproduce as reproductions
from tools import check_verifier as verifier


def tiny_worker(probe: Path) -> verifier.ReplayOutcome:
    """One independent fixture directory records real worker intervals."""
    started = time.monotonic()
    setting = json.loads((probe / "input.json").read_text())
    time.sleep(setting.get("delay", 0.01))
    stopped = time.monotonic()
    (probe / "receipt.json").write_text(json.dumps({
        "start": started, "end": stopped, "pid": os.getpid(),
    }))
    if setting.get("raise"):
        raise RuntimeError("fixture worker exception")
    if setting.get("missing"):
        return None
    return verifier.ReplayOutcome(
        probe.name, f"fixture {probe.name}\n", not setting.get("fail", False),
        stopped - started,
    )


class ParallelReplayTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.environment = patch.dict(os.environ, {"TWISTJ_EVIDENCE_DIR": ""})
        self.environment.start()
        self.addCleanup(self.environment.stop)

    def probe(self, name: str, **settings: object) -> Path:
        path = self.root / name
        path.mkdir()
        (path / "input.json").write_text(json.dumps(settings))
        return path

    def run_selected(self, probes: list[Path], exclusive: set[str] | None = None,
                     *, reorder: bool = True):
        output = StringIO()
        exclusive = exclusive or set()
        with redirect_stdout(output):
            result = verifier.replay_selected(
                probes, worker=tiny_worker,
                eligible=lambda probe: probe.name not in exclusive,
                reorder=lambda: reorder,
            )
        return result, output.getvalue()

    @staticmethod
    def receipt(probe: Path) -> dict:
        return json.loads((probe / "receipt.json").read_text())

    def test_real_workers_bound_coverage_and_sorted_output(self) -> None:
        probes = [self.probe(f"P-{i}", delay=0.20 if i == 0 else 0.08)
                  for i in range(6)]
        result, output = self.run_selected(list(reversed(probes)))
        self.assertTrue(result)
        self.assertEqual([line for line in output.splitlines() if line.startswith("fixture ")],
                         [f"fixture {probe.name}" for probe in probes])
        receipts = [self.receipt(probe) for probe in probes]
        self.assertEqual(len({receipt["pid"] for receipt in receipts}), 2)
        events = sorted((r[key], delta) for r in receipts
                        for key, delta in (("start", 1), ("end", -1)))
        active = maximum = 0
        for _, delta in events:
            active += delta
            maximum = max(maximum, active)
        self.assertEqual(active, 0)
        self.assertEqual(maximum, 2)
        self.assertNotIn(os.getpid(), {r["pid"] for r in receipts})
        self.assertEqual(output.count("VERIFY REPLAY TIME "), len(probes))

    def test_all_read_only_work_drains_before_serial_exclusive_phase(self) -> None:
        probes = [self.probe(f"P-{i}", delay=0.07) for i in range(6)]
        result, output = self.run_selected(probes, exclusive={"P-1", "P-3"})
        self.assertTrue(result)
        receipts = [self.receipt(probe) for probe in probes]
        self.assertLessEqual(max(receipts[i]["end"] for i in (0, 2, 4, 5)),
                             receipts[1]["start"])
        self.assertLessEqual(receipts[1]["end"], receipts[3]["start"])
        self.assertEqual([line for line in output.splitlines() if line.startswith("fixture ")],
                         [f"fixture P-{i}" for i in (0, 2, 4, 5, 1, 3)])

    def test_real_fallback_pool_keeps_lazy_alphabetical_barriers(self) -> None:
        probes = [self.probe(f"P-{i}", delay=0.04) for i in range(5)]
        result, output = self.run_selected(probes, exclusive={"P-2"}, reorder=False)
        self.assertTrue(result)
        self.assertIn("VERIFY REPLAY SCHEDULE alphabetical-barriers\n", output)
        receipts = [self.receipt(probe) for probe in probes]
        self.assertLessEqual(max(r["end"] for r in receipts[:2]), receipts[2]["start"])
        self.assertLessEqual(receipts[2]["end"], min(r["start"] for r in receipts[3:]))
        self.assertEqual([line for line in output.splitlines() if line.startswith("fixture ")],
                         [f"fixture {probe.name}" for probe in probes])

    def test_later_selected_work_and_later_failure_are_not_dropped(self) -> None:
        probes = [self.probe("P-0", fail=True), self.probe("P-1"),
                  self.probe("P-2", fail=True), self.probe("P-3")]
        result, output = self.run_selected(probes, exclusive={"P-2"})
        self.assertFalse(result)
        for probe in probes:
            self.assertTrue((probe / "receipt.json").is_file())
            self.assertEqual(output.count(f"fixture {probe.name}\n"), 1)

    def test_unexpected_worker_exception_is_failure_and_retains_traceback(self) -> None:
        probes = [self.probe("P-0", **{"raise": True}), self.probe("P-1")]
        result, output = self.run_selected(probes)
        self.assertFalse(result)
        self.assertIn("Traceback", output)
        self.assertIn("fixture worker exception", output)
        self.assertIn("fixture P-1\n", output)

    def test_missing_worker_outcome_cannot_pass(self) -> None:
        result, output = self.run_selected([self.probe("P-0", missing=True)])
        self.assertFalse(result)
        self.assertIn("missing or mismatched replay outcome", output)

    def test_empty_selection_starts_no_pool(self) -> None:
        with patch.object(verifier, "ProcessPoolExecutor") as pool:
            result, output = self.run_selected([])
        self.assertTrue(result)
        self.assertEqual(output, "")
        pool.assert_not_called()

    def test_single_selection_runs_once(self) -> None:
        probe = self.probe("P-single")
        result, output = self.run_selected([probe])
        self.assertTrue(result)
        self.assertEqual(output.count("fixture P-single\n"), 1)
        self.assertNotEqual(self.receipt(probe)["pid"], os.getpid())

    def test_duplicate_selection_fails_before_launch(self) -> None:
        probe = self.probe("P-duplicate")
        with patch.object(verifier, "ProcessPoolExecutor") as pool:
            with self.assertRaises(SystemExit), redirect_stdout(StringIO()):
                verifier.replay_selected([probe, probe])
        pool.assert_not_called()

    def test_nonempty_evidence_directory_fails_before_launch_without_rewriting(self) -> None:
        with patch.dict(os.environ, {"TWISTJ_EVIDENCE_DIR": "/fixture/shared"}):
            with patch.object(verifier, "ProcessPoolExecutor") as pool:
                with self.assertRaises(SystemExit), redirect_stdout(StringIO()):
                    verifier.replay_selected([self.probe("P-evidence")])
                pool.assert_not_called()
            self.assertEqual(os.environ["TWISTJ_EVIDENCE_DIR"], "/fixture/shared")

    def test_only_matching_named_verifier_bytes_are_parallel_eligible(self) -> None:
        probe = self.probe("P-known")
        source = b"print('fixture')\n"
        (probe / "verify.py").write_bytes(source)
        with patch.object(verifier, "PARALLEL_SOURCE_SHA256",
                          {probe.name: (verifier.sha256(source),
                                        verifier._probe_tree_sha256(probe))}):
            self.assertTrue(verifier._parallel_eligible(probe))
            (probe / "json.py").write_text("# new module shadow\n")
            self.assertFalse(verifier._parallel_eligible(probe))
            (probe / "json.py").unlink()
            (probe / "shadow").symlink_to(probe / "verify.py")
            self.assertFalse(verifier._parallel_eligible(probe))
            (probe / "shadow").unlink()
            self.assertTrue(verifier._parallel_eligible(probe))
            (probe / "verify.py").write_bytes(source + b"# change\n")
            self.assertFalse(verifier._parallel_eligible(probe))
            self.assertFalse(verifier._parallel_eligible(self.probe("P-future")))
            (probe / "verify.py").unlink()
            self.assertFalse(verifier._parallel_eligible(probe))

    def test_shared_build_and_clean_checkout_probes_are_exclusive(self) -> None:
        for name in ("P-PHOTON-Z5-DUAL-MOBILITY-QUALIFICATION-1",
                     "P-PHOTON-Z5-DUAL-WARD-ENGINE-QUALIFICATION-2"):
            self.assertNotIn(name, verifier.PARALLEL_SOURCE_SHA256)
            self.assertFalse(verifier._parallel_eligible(verifier.PROBES / name))

    def test_h3_inputs_and_import_names_bind_the_whole_group(self) -> None:
        paths = {}
        for relative in verifier.H3_PARALLEL_TREES:
            directory = self.root / relative
            directory.mkdir(parents=True)
            (directory / "verify.py").write_bytes(b"# frozen source\n")
            paths[relative] = directory
        tool_root = self.root / "tools"
        tool_root.mkdir()
        context = tool_root / "context.py"
        context.write_bytes(b"# frozen context\n")
        members = [self.root / "probes" / name for name in sorted(verifier.H3_PARALLEL_REPLAYS)]
        pins = {key: verifier._probe_tree_sha256(path, portable_order=True)
                for key, path in paths.items()}
        with patch.object(verifier, "ROOT", self.root), \
                patch.object(verifier, "_h3_toolchain_eligible", return_value=True), \
                patch.object(verifier, "H3_PARALLEL_TREES", pins), \
                patch.object(verifier, "H3_TOOL_NAMESPACE_SHA256", verifier._tool_namespace_sha256()), \
                patch.object(verifier, "H3_REPLAY_INPUT_SHA256",
                             {"tools/context.py": verifier.sha256(context.read_bytes())}):
            def batches():
                return list(verifier._replay_batches(members, verifier._parallel_eligible))

            singles = [[member] for member in members]
            self.assertEqual(batches(), [members])
            for directory in [*paths.values(), tool_root]:
                with self.subTest(directory=directory):
                    shadow = directory / "json.py"
                    shadow.write_bytes(b"# changed import surface\n")
                    self.assertEqual(batches(), singles)
                    shadow.unlink()
            source = paths["probes/P-H3-RENEWED-WORD-CHOICE-1"] / "verify.py"
            original = source.read_bytes()
            source.unlink()
            self.assertEqual(batches(), singles)
            source.write_bytes(original)
            self.assertEqual(batches(), [members])
            context.write_bytes(b"# changed context\n")
            self.assertEqual(batches(), singles)

    def test_h3_window_preserves_partial_and_intervening_barriers(self) -> None:
        members = [self.probe(name) for name in sorted(verifier.H3_PARALLEL_REPLAYS)]
        before, after = self.probe("P-A"), self.probe("P-Z")
        unknown = self.probe("P-H3-RELAY-CONTINUATION-2")
        paths = sorted([before, *members, unknown, after])
        self.assertEqual(list(verifier._replay_batches(paths, lambda p: p != unknown)),
                         [[before], members[:1], [unknown], members[1:], [after]])
        self.assertEqual(list(verifier._replay_batches([before, members[0], after], lambda p: True)),
                         [[before], members[:1], [after]])
        self.assertEqual(list(verifier._replay_batches(paths, lambda p: p != unknown, reorder=True)),
                         [[before, after], members[:1], [unknown], members[1:2], members[2:]])

        launches = {}
        def submit(worker, probe, **options):
            launches[probe.name] = (worker, options)
            future = Future()
            future.set_result(verifier.ReplayOutcome(probe.name, "", True, 0))
            return future

        with patch.object(verifier, "ProcessPoolExecutor") as pool, redirect_stdout(StringIO()):
            pool.return_value.__enter__.return_value.submit.side_effect = submit
            self.assertTrue(verifier.replay_selected(members, eligible=lambda p: True, reorder=lambda: False))
            self.assertEqual(list(launches), [p.name for p in (members[0], members[2], members[1])])
            self.assertEqual(launches, {p.name: (verifier._replay_worker, {"native_group": True}
                                                if p.name in verifier.H3_NATIVE_REPLAYS else {})
                                       for p in members})
            launches.clear()
            self.assertTrue(verifier.replay_selected(members, eligible=lambda p: False, reorder=lambda: False))
            self.assertEqual(launches, {p.name: (verifier._replay_worker, {}) for p in members})

    @unittest.skipUnless(sys.platform == "linux", "guard for the Linux system compiler")
    def test_h3_compiler_environment_disallows_shared_outputs_and_import_overrides(self) -> None:
        with patch.dict(os.environ, {"PATH": "/usr/bin"}, clear=True), \
                patch.object(verifier.shutil, "which", side_effect=lambda name: f"/usr/bin/{name}"), \
                patch.object(Path, "samefile", autospec=True, side_effect=lambda a, b: a == b):
            self.assertTrue(verifier._h3_toolchain_eligible())
            for name in ("CPATH", "COMPILER_PATH", "LD_PRELOAD", "LD_LIBRARY_PATH", "LD_PROFILE",
                         "PYTHONPATH", "DEPENDENCIES_OUTPUT", "SUNPRO_DEPENDENCIES", "TMPDIR"):
                with self.subTest(name=name), patch.dict(os.environ, {name: str(verifier.ROOT)}):
                    self.assertFalse(verifier._h3_toolchain_eligible())
            with patch.dict(os.environ, {"LD_LIBRARY_PATH": str(Path(sys.base_prefix) / "lib")}):
                self.assertTrue(verifier._h3_toolchain_eligible())
            with patch.object(verifier.shutil, "which", return_value=sys.executable):
                self.assertFalse(verifier._h3_toolchain_eligible())
            with patch.object(verifier.shutil, "which", return_value=None):
                self.assertFalse(verifier._h3_toolchain_eligible())

    @unittest.skipUnless(sys.platform == "linux", "Linux native process groups")
    def test_native_group_captures_bytes_and_stops_the_grandchild_on_timeout(self) -> None:
        import fcntl

        result = verifier._run_native_group(
            [sys.executable, "-c", "import sys; sys.stdout.buffer.write(b'\\x00'); sys.exit(3)"],
            cwd=self.root, env=os.environ.copy(), timeout=5)
        self.assertEqual((result.returncode, result.stdout, result.stderr), (3, b"\0", b""))
        grandchild = ("import fcntl, pathlib, time; f = open('held', 'wb'); "
                      "fcntl.flock(f, fcntl.LOCK_EX); pathlib.Path('ready').touch(); time.sleep(6)")
        driver = "import subprocess,sys; subprocess.run([sys.executable, '-c', sys.argv[1]], check=True)"
        with self.assertRaises(subprocess.TimeoutExpired):
            verifier._run_native_group([sys.executable, "-c", driver, grandchild],
                                       cwd=self.root, env=os.environ.copy(), timeout=1)
        self.assertTrue((self.root / "ready").exists())
        with (self.root / "held").open("rb") as held:
            # SIGKILL can have been sent just before the descendant next runs.
            deadline = time.monotonic() + 1
            while True:
                try:
                    fcntl.flock(held, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if time.monotonic() >= deadline:
                        self.fail("native descendant kept running after its verifier timed out")
                    time.sleep(0.01)

    def test_all_parallel_admission_precedes_any_exclusive_writer(self) -> None:
        probes = [self.probe(f"P-{i}") for i in range(3)]
        source = b"print('fixture')\n"
        bindings = {}
        for probe in probes[1:]:
            (probe / "verify.py").write_bytes(source)
            bindings[probe.name] = (verifier.sha256(source),
                                    verifier._probe_tree_sha256(probe))
        with patch.object(verifier, "PARALLEL_SOURCE_SHA256", bindings):
            batches = verifier._replay_batches(probes, verifier._parallel_eligible,
                                               reorder=True)
            # Both reviewed readers finish before this exclusive writer starts.
            self.assertEqual(next(batches), probes[1:])
            self.assertEqual(next(batches), [probes[0]])
            (probes[1] / "json.py").write_text("# new import surface\n")
            # There is no later parallel admission for the writer to invalidate.
            with self.assertRaises(StopIteration):
                next(batches)
            self.assertFalse(verifier._parallel_eligible(probes[1]))

    def test_fallback_rechecks_eligibility_after_exclusive_mutation(self) -> None:
        probes = [self.probe(f"P-{i}") for i in range(3)]
        source = b"print('fixture')\n"
        bindings = {}
        for probe in probes[1:]:
            (probe / "verify.py").write_bytes(source)
            bindings[probe.name] = (verifier.sha256(source),
                                    verifier._probe_tree_sha256(probe))
        with patch.object(verifier, "PARALLEL_SOURCE_SHA256", bindings):
            batches = verifier._replay_batches(probes, verifier._parallel_eligible)
            self.assertEqual(next(batches), [probes[0]])
            (probes[1] / "json.py").write_text("# new import surface\n")
            self.assertEqual(next(batches), [probes[1]])
            self.assertEqual(next(batches), [probes[2]])
            with self.assertRaises(StopIteration):
                next(batches)

    def test_complete_source_guard_rejects_new_probe_and_changed_context(self) -> None:
        probe_root = self.root / "probes"
        probe_root.mkdir()
        (probe_root / "P-known").mkdir()
        tool_root = self.root / "tools"
        tool_root.mkdir()
        helper = tool_root / "context.py"
        helper.write_bytes(b"# reviewed context\n")
        with patch.object(verifier, "ROOT", self.root), \
                patch.object(verifier, "PROBES", probe_root), \
                patch.object(verifier, "REORDER_PROBES_SHA256",
                             verifier._probe_tree_sha256(probe_root)), \
                patch.object(verifier, "REORDER_TOOL_NAMESPACE_SHA256",
                             verifier._tool_namespace_sha256()), \
                patch.object(verifier, "REORDER_INPUT_SHA256",
                             {"tools/context.py": verifier.sha256(helper.read_bytes())}):
            self.assertTrue(verifier._global_reorder_eligible())
            shadow = tool_root / "json.py"
            shadow.write_bytes(b"# added import shadow\n")
            self.assertFalse(verifier._global_reorder_eligible())
            shadow.unlink()
            cache = tool_root / "__pycache__"
            cache.mkdir()
            (cache / "context.cpython-312.pyc").write_bytes(b"fixture cache\n")
            self.assertTrue(verifier._global_reorder_eligible())
            future = probe_root / "P-unknown"
            future.mkdir()
            self.assertFalse(verifier._global_reorder_eligible())
            future.rmdir()
            self.assertTrue(verifier._global_reorder_eligible())
            helper.write_bytes(b"# changed context\n")
            self.assertFalse(verifier._global_reorder_eligible())
            helper.unlink()
            self.assertFalse(verifier._global_reorder_eligible())

    def test_submission_priority_keeps_exact_coverage_and_sorted_phase_output(self) -> None:
        probes = [self.probe("P-A"),
                  self.probe("P-TWO-USE-TYPED-READOUT-CLOSURE-1"),
                  self.probe("P-CURVATURE-GAUSS-SPLIT-1"), self.probe("P-Z")]
        order = verifier._submission_order(probes)
        self.assertEqual(order, [probes[2], probes[1], probes[0], probes[3]])
        result, output = self.run_selected(probes)
        self.assertTrue(result)
        self.assertEqual([line for line in output.splitlines() if line.startswith("fixture ")],
                         [f"fixture {probe.name}" for probe in sorted(probes)])
        for probe in probes:
            self.assertTrue((probe / "receipt.json").is_file())

    def test_changed_helper_or_manifest_excludes_typed_readout(self) -> None:
        probe = self.probe("P-TWO-USE-TYPED-READOUT-CLOSURE-1")
        source = b"from apparatus import value\nprint(value)\n"
        (probe / "verify.py").write_bytes(source)
        helper = probe / "apparatus.py"
        saved = b"value = 1\n"
        helper.write_bytes(saved)
        (probe / "DOMAIN.tsv").write_bytes(b"original input\n")
        binding = (verifier.sha256(source), verifier._probe_tree_sha256(probe))
        with patch.object(verifier, "PARALLEL_SOURCE_SHA256", {probe.name: binding}):
            self.assertTrue(verifier._parallel_eligible(probe))
            helper.write_bytes(saved + b"\n# changed helper\n")
            self.assertFalse(verifier._parallel_eligible(probe))
            helper.write_bytes(saved)
            (probe / "DOMAIN.tsv").write_bytes(b"changed input\n")
            self.assertFalse(verifier._parallel_eligible(probe))

    def test_priority_name_cannot_bypass_source_admission(self) -> None:
        priority = self.probe("P-CURVATURE-GAUSS-SPLIT-1", delay=0.02)
        readers = [self.probe("P-A", delay=0.05), self.probe("P-Z", delay=0.05)]
        result, output = self.run_selected([priority, *readers],
                                           exclusive={priority.name})
        self.assertTrue(result)
        self.assertLessEqual(max(self.receipt(p)["end"] for p in readers),
                             self.receipt(priority)["start"])
        self.assertEqual(output.count(f"fixture {priority.name}\n"), 1)
        self.assertEqual(verifier._submission_order(readers), readers)

    def test_worker_wrapper_preserves_printed_failure_and_exception(self) -> None:
        probe = self.probe("P-wrapper")
        def failed(_: Path) -> None:
            print("original failure")
            raise SystemExit(1)
        with patch.object(verifier, "reproduce", side_effect=failed):
            outcome = verifier._replay_worker(probe)
        self.assertFalse(outcome.success)
        self.assertIn("original failure", outcome.output)
        with patch.object(verifier, "reproduce", side_effect=ValueError("unexpected")):
            outcome = verifier._replay_worker(probe)
        self.assertFalse(outcome.success)
        self.assertIn("Traceback", outcome.output)
        self.assertIn("ValueError: unexpected", outcome.output)
        with patch.object(verifier, "reproduce", side_effect=SystemExit(0)):
            self.assertFalse(verifier._replay_worker(probe).success)


class MinimalReproductionTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.inventory = self.root / "reproduce"
        self.inventory.mkdir()
        root = patch.object(reproductions, "ROOT", self.root)
        environment = patch.dict(os.environ, {"PYTHONPATH": ""})
        for setting in (root, environment):
            setting.start()
            self.addCleanup(setting.stop)

    def fixture(self, name):
        path = self.inventory / name
        path.mkdir()
        (path / "verify.py").write_bytes(b"import sys\nsys.stdout.buffer.write(b'ok\\x00\\n')\n")
        (path / "EXPECTED.txt").write_bytes(b"ok\x00\n")
        (path / "README.md").write_bytes(b"fixture\n")
        return path

    def pins(self, paths):
        return {p.name: verifier._probe_tree_sha256(p, portable_order=True) for p in paths}

    def test_two_real_interpreters_and_single_path_emit_the_serial_byte_receipts(self):
        paths = [self.fixture(name) for name in ("A", "B")]
        with patch.object(reproductions, "PARALLEL_TREES", self.pins(paths)):
            output_hash = reproductions.sha256(b"ok\x00\n")
            expected = [f"REPRODUCE PASS {p.name} {reproductions.sha256((p/'verify.py').read_bytes())} "
                        f"{output_hash}" for p in paths]
            for selected, workers in ((paths, 1), (paths, 2), (paths[:1], 2), ([], 2)):
                with self.subTest(workers=workers, count=len(selected)), redirect_stdout(StringIO()) as log:
                    reproductions.replay_selected(selected, workers)
                    self.assertEqual(log.getvalue().splitlines(), expected[:len(selected)])

    def test_a_change_to_either_runner_replays_the_inventory(self):
        paths = [self.fixture(name) for name in ("A", "B")]
        for runner in ("tools/check_reproduce.py", "tools/check_verifier.py"):
            diff = subprocess.CompletedProcess([], 0, runner + "\n", "")
            with self.subTest(runner=runner), patch.object(reproductions, "REPRODUCE", self.inventory), \
                 patch.object(subprocess, "run", return_value=diff), redirect_stdout(StringIO()) as log:
                self.assertEqual(reproductions.changed_reproductions("a" * 40), paths)
            self.assertIn("REPRODUCE FULL SWEEP replay scheduler change", log.getvalue())

    def test_two_readers_overlap_but_changed_or_unknown_directories_run_alone(self):
        paths = [self.fixture(name) for name in "ABCDEF"]
        permits = []
        real_eligible = reproductions._parallel_eligible
        def eligible(path):
            ok = real_eligible(path)
            permits.append((path.name, ok))
            return ok

        rendezvous = threading.Barrier(2, timeout=5)
        second_finished = threading.Event()
        lock = threading.Lock()
        active = set()
        peak = 0
        def report(path):
            nonlocal peak
            with lock:
                active.add(path.name)
                peak = max(peak, len(active))
                if path.name in "CD":
                    self.assertEqual(active, {path.name})
            if path.name in "ABEF":
                rendezvous.wait()
            if path.name == "A":
                self.assertTrue(second_finished.wait(5))
            if path.name == "C":
                # An exclusive verifier may alter the import surface of a later one.
                (paths[3] / "fractions.py").write_bytes(b"# shadow\n")
            with lock:
                active.remove(path.name)
            if path.name == "B":
                second_finished.set()
            return "fixture " + path.name

        pins = self.pins(p for p in paths if p.name != "C")
        with patch.object(reproductions, "PARALLEL_TREES", pins), \
             patch.object(reproductions, "_parallel_eligible", side_effect=eligible), \
             patch.object(reproductions, "_report", side_effect=report), redirect_stdout(StringIO()) as log:
            reproductions.replay_selected(paths, 2)
        self.assertEqual(peak, 2)
        self.assertEqual(permits, [(name, name in "ABEF") for name in "ABCDEF"])
        self.assertEqual(log.getvalue().splitlines(), ["fixture " + name for name in "ABCDEF"])

    def test_timeout_failure_stderr_and_wrong_bytes_still_fail(self):
        path = self.fixture("A")
        cases = [
            ({"side_effect": subprocess.TimeoutExpired("fixture", 120)}, "exceeded 120 seconds"),
            ({"return_value": subprocess.CompletedProcess([], 7, b"", b"")}, "exits 7"),
            ({"return_value": subprocess.CompletedProcess([], 0, b"ok\x00\n", b"x")}, "1 stderr bytes"),
            ({"return_value": subprocess.CompletedProcess([], 0, b"ok\x00\r\n", b"")}, "stdout mismatch"),
        ]
        for kwargs, message in cases:
            with self.subTest(message=message), patch.object(subprocess, "run", **kwargs) as command, \
                 redirect_stdout(StringIO()) as log, self.assertRaises(SystemExit) as stopped:
                reproductions.reproduce(path)
            self.assertEqual(stopped.exception.code, 1)
            self.assertIn(message, log.getvalue())
            self.assertNotIn("REPRODUCE PASS", log.getvalue())
            args, options = command.call_args
            self.assertEqual(args[0], [sys.executable, "reproduce/A/verify.py"])
            self.assertEqual(options["cwd"], self.root)
            self.assertEqual(options["timeout"], 120)
            self.assertTrue(options["capture_output"])
            self.assertEqual(options["env"]["PYTHONHASHSEED"], "0")
        (path / "EXPECTED.txt").unlink()
        with redirect_stdout(StringIO()) as log, self.assertRaises(SystemExit):
            reproductions.reproduce(path)
        self.assertIn("lacks EXPECTED.txt", log.getvalue())

    def test_worker_failure_stops_before_exclusive_and_custom_import_path_runs_serially(self):
        paths = [self.fixture(name) for name in "ABC"]
        runs = []
        def report(path):
            runs.append(path.name)
            if path.name == "A":
                raise ValueError("A fixture failure")
            return "fixture " + path.name
        with patch.object(reproductions, "PARALLEL_TREES", self.pins(paths[:2])), \
             patch.object(reproductions, "_report", side_effect=report), redirect_stdout(StringIO()) as log, \
             self.assertRaises(SystemExit):
            reproductions.replay_selected(paths, 2)
        self.assertEqual(log.getvalue().splitlines(), ["FAIL: A fixture failure"])
        self.assertNotIn("C", runs)
        with patch.dict(os.environ, {"PYTHONPATH": str(self.root)}), \
             patch.object(reproductions, "_parallel_eligible", side_effect=AssertionError("unsafe overlap")), \
             redirect_stdout(StringIO()) as log:
            reproductions.replay_selected(paths, 2)
        self.assertEqual(len(log.getvalue().splitlines()), 3)


if __name__ == "__main__":
    unittest.main()
