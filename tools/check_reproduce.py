#!/usr/bin/env python3
"""Run every minimal reproduction changed by a pull request."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys

try:
    from tools.check_verifier import REPLAY_WORKERS, _probe_tree_sha256, _replay_batches
except ImportError:  # Direct invocation from tools/.
    from check_verifier import REPLAY_WORKERS, _probe_tree_sha256, _replay_batches


ROOT = Path(__file__).resolve().parents[1]
REPRODUCE = ROOT / "reproduce"

# Complete directory hashes at 43831646f7fc4b099a17ddb2897046ac69d4339b.
# These programs use only the standard library, write no files and launch no
# children. plenum-full-chain-record also reads its own pinned certificate.
# External verifier imports, subprocesses and checkout-wide scans run alone.
# A changed file or an additional import shadow also makes a directory exclusive.
PARALLEL_TREES = {
    "C-FIELD-J-CONTENT-TRANSPORT-N": "d7299fbc5ae318768eb8d3472844b67dace38901fb71be3fe63e38e549e0ff64",
    "C-FIELD-J-CONTENT-TRANSPORT-REVIEW-N": "7de4690f50ef203c802508a7acd0d2323aebe89c486fadc63a0c0499e8242c87",
    "C-FIELD-J-INTERNAL-CONTROL-N": "4604d4705580b5a1af0a27c9ef2f53cad511012d529d59ba6723b34b58b52f3e",
    "C-FIELD-J-INTERNAL-CONTROL-REVIEW-N": "8216f36328e6e39bcd2c8a4a193fbd4b27c608a970770613f1589abfc4d88838",
    "C-FIELD-J-LOCAL-INSTRUMENT-N": "5257791c0e11224abd211846dc1d1943c1685d22c499f56f530c3b63c3c0599b",
    "C-FIELD-J-LOCAL-INSTRUMENT-REVIEW-N": "64d2d9d4464184c1f0f4ba30dd36e7aa758b92a45378cb5f42ed2315fa0ee2aa",
    "C-FIELD-J-PREPARATION-MECHANISM-N": "dfdb78a8d786034810d3506710f7751a076bfcd2f949914e85333ad71282b843",
    "C-FIELD-J-PREPARATION-MECHANISM-REVIEW-N": "e7c67734265400af4f3403673a462fd2debcb391923907770ece1a01711aa723",
    "C-FORWARD-ONLY-CAPTURE-FILTER-N": "462c3534296ddb8e9448a7e937185969a254612e0cd12c663a522f529a8fd15a",
    "C-HOMOGENEOUS-CAPTURE-CURRENT-RECORD-N": "210411283dcf8f6eee4c496f870fa0fa8607171436e781301dbb54a9ffff7fb7",
    "PHOTON-Z5-EXACT-HEATBATH-KERNEL": "b45c82ed35e286f7c087547e80010c49514a90d80492e1fa51210c0617c3625e",
    "alpha-exact-lemma": "d46b12d59f5b082d12ada5729ba54decaa19cda0caf0dd02839e72965a8747d0",
    "alpha-value": "e0e31558d60672e0585f3efe874d0c619d232570423c89c371cd3edb36e30e7c",
    "born-faces": "6636f4bf49be6ebeae9a789577a50d376223e53253e13d80257852f600194ff9",
    "born-quartet": "4b14eb5a4122c742c2b0d9ad7798d8e7d80af26ed2ad410a0478c774206830b8",
    "census": "e593f6f875ed231f4fe7a58c657c098578b46864bb59143adc7bf4b4df4c754c",
    "color-ladder": "93cded1a5f5205c4f1e0af3741f1ceca197a903ad542830f6bc9c9f1057ad5fb",
    "cosmology-register": "2d921216bd6a252d528cc445533c9ee00cd214cbf220baf6b6c7d09c61eed4fb",
    "coupling-metrology": "c1ec1f7ca7e295b03a667ee031fe15cef23838db85c47a14d18fd1d0e61652ec",
    "dirac-ladder": "4de8156f7dd84b2f610635e1a6162dfa02346d1a418ae86167eda18e7fcaebc7",
    "force-born-dictionary": "6e28bc7fd5bd15faf13ef04d30bcbf4c9a06d6e2867596d309f403600157447d",
    "foundations-places": "41c747483786b89a58eb4726ebdf28f0e99bb9e1214979365597a64cbd140d3e",
    "gravity-chain": "c48a55b295b683cf37af31c345a7eca011b57d2a6c130537cba5c0ac1e626dea",
    "h3-referenced-record": "c1d33d43140bf489a5916c811661d1439d6f3d8d1f461576cc87090fc0f3db00",
    "hyperplane-codec": "3588e51d5c5e8586aa66f00c2a772ba0658f3eebfd4dda60ff4663725a43197c",
    "kernel": "1c280666a22b9c1e87364b1eb2da790c1cd633a48d80c266d5bb53bf3905f34f",
    "kernel-connectivity": "62c407a49801ac75e1dea1c7d70e2035ecab8c1269987012f3495da9b3204ed5",
    "mass-ladder": "7dadd3fbe8be2c2ad9263e7a64e4d586a83fb6bcaf47dd5d94d051d5e719ff03",
    "maxwell": "4d24a367821c7c36c0857c89880f194dd89d6b19a4d7a179747528feb30b00c1",
    "observer-boost": "e712184a8b006e28c2b39526b1acb2f161e39337ff355c2f53d54fbfa619c7ac",
    "pentit-p5-closure": "b3d65da6900db70316d6f5ade358eb3f55dbceaa668c9fe563f793c90b85d5fd",
    "photon-electron": "f23ae77b5522f4abe80b96d1b2516188305504e0f3a90190b715c7c4068827f8",
    "plenum-full-chain-record": "e1c08ea37091c419ab7b015574da2afa95a11d25207671c01b6993d6449bf6b2",
    "qdd-route-a": "56cee97f442ff377be6f14092b1deff8ab32f70afaee214b13ececcadb0f486b",
    "quadratic-affine-alternatives": "0a8b7be4e71edc8a7235f0b7ce9b9079efbfa4762c0a33491a3ceaca9461fc24",
    "quadratic-memory-l5": "4d0a438daf33ddcb49851f4d01a3caf796c51834cb5d11bbc5fabc0f1878a4b3",
    "quadratic-native-word-count": "afd766dc581646f6c7b6cfe0fca81d7fd379d579d7cf1ae49b1dcea036dc4786",
    "relative-contact": "0c333ee92d1b691f954ad6eae3702a7a0e41636eb1f7116eaaa022d5d2c9201f",
    "scalar-hermitian-norm": "ced2cc0a10f3b0a5e7ab522549c1add2b3a2057c74870619c787fb4ece8916a8",
    "u_raw_residue_port": "0ca87a8719ef1da6ab6ef28606b3344860f809034dbc55a740664e091ff13c0d",
    "weinberg": "294e63900dcbeba65c99296be3302fea60563ed43f97ecff8c08a63ed567b74f",
}


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def touches_canon(paths: "list[str]") -> bool:
    """True when a changed path lies under canon/.

    A Canon change can invalidate a verifier that reads canon/ at run time even
    though that verifier's own directory is untouched, so the changed-path
    selection below widens to every directory when this returns True.
    """
    return any(Path(raw).parts[:1] == ("canon",) for raw in paths if raw)


def changed_reproductions(base: str | None) -> list[Path]:
    if not REPRODUCE.exists():
        return []
    if not base:
        return sorted(path for path in REPRODUCE.iterdir() if path.is_dir())
    if not re.fullmatch(r"[0-9a-fA-F]{40}", base):
        fail("base SHA must contain 40 hexadecimal characters")
    result = subprocess.run(
        ["git", "diff", "--name-only", f"{base}...HEAD"],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if result.returncode:
        fail(f"cannot read changed paths: {result.stderr.strip()}")
    changed = result.stdout.splitlines()
    if touches_canon(changed):
        print("REPRODUCE FULL SWEEP canon change")
        return sorted(path for path in REPRODUCE.iterdir() if path.is_dir())
    if ".github/workflows/policy.yml" in changed:
        print("REPRODUCE FULL SWEEP workflow change")
        return sorted(path for path in REPRODUCE.iterdir() if path.is_dir())
    if {"tools/check_reproduce.py", "tools/check_verifier.py"}.intersection(changed):
        print("REPRODUCE FULL SWEEP replay scheduler change")
        return sorted(path for path in REPRODUCE.iterdir() if path.is_dir())
    names = set()
    for raw in changed:
        parts = Path(raw).parts
        if len(parts) >= 3 and parts[0] == "reproduce":
            names.add(parts[1])
    return [REPRODUCE / name for name in sorted(names) if (REPRODUCE / name).exists()]


def _report(path: Path) -> str:
    for name in ("verify.py", "EXPECTED.txt", "README.md"):
        if not (path / name).is_file():
            raise ValueError(f"{path.name} lacks {name}")

    expected = (path / "EXPECTED.txt").read_bytes()
    environment = os.environ.copy()
    environment.update(
        {
            "LC_ALL": "C",
            "LANG": "C",
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONHASHSEED": "0",
            "TZ": "UTC",
        }
    )
    relative = (path / "verify.py").relative_to(ROOT).as_posix()
    try:
        result = subprocess.run(
            [sys.executable, relative],
            cwd=ROOT,
            env=environment,
            capture_output=True,
            timeout=120,
        )
    except subprocess.TimeoutExpired as error:
        raise ValueError(f"{path.name} exceeded 120 seconds") from error
    if result.returncode:
        raise ValueError(f"{path.name} exits {result.returncode}")
    if result.stderr:
        raise ValueError(f"{path.name} writes {len(result.stderr)} stderr bytes")
    if result.stdout != expected:
        raise ValueError(
            f"{path.name} stdout mismatch: expected {sha256(expected)}, "
            f"received {sha256(result.stdout)}"
        )
    return (
        f"REPRODUCE PASS {path.name} "
        f"{sha256((path / 'verify.py').read_bytes())} {sha256(expected)}"
    )


def _parallel_eligible(path: Path) -> bool:
    expected = PARALLEL_TREES.get(path.name)
    if expected is None:
        return False
    try:
        return _probe_tree_sha256(path, portable_order=True) == expected
    except OSError:
        return False


def replay_selected(paths: list[Path], workers: int) -> None:
    """Publish the serial transcript and drain each batch before an exclusive run."""
    if not 1 <= workers <= REPLAY_WORKERS:
        raise ValueError(f"workers must be between 1 and {REPLAY_WORKERS}")
    try:
        # A custom module search path can override the audited standard library
        # imports. Preserve the caller's environment and execute serially.
        if workers == 1 or len(paths) < 2 or os.environ.get("PYTHONPATH"):
            for path in paths:
                print(_report(path), flush=True)
            return
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for batch in _replay_batches(paths, _parallel_eligible):
                if len(batch) == 1:
                    print(_report(batch[0]), flush=True)
                else:
                    # map yields reports in input order. Only its coordinators
                    # use threads; each _report starts the original interpreter.
                    for line in pool.map(_report, batch):
                        print(line, flush=True)
    except (OSError, ValueError) as error:
        fail(str(error))


def reproduce(path: Path) -> None:
    replay_selected([path], 1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base")
    parser.add_argument("--workers", type=int, choices=range(1, REPLAY_WORKERS + 1),
                        default=REPLAY_WORKERS, help="maximum concurrent audited reproductions")
    args = parser.parse_args()
    paths = changed_reproductions(args.base)
    if not paths:
        print("REPRODUCE NOT APPLICABLE")
        return
    replay_selected(paths, args.workers)


if __name__ == "__main__":
    main()
