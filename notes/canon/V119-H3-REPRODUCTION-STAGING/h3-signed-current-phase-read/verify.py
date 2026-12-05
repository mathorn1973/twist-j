"""Replay the two frozen signed-current and marked-phase audits."""

import hashlib
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[2]
NOTES = ROOT / "notes/C-H3-SIGNED-CURRENT-PHASE-READ-N"
RUNS = (
    (
        "verify.py",
        "4d6abec12aded0f116978c0a900b054a9b91969be68b5b79e0725e97fd40a0a9",
        "EXPECTED.txt",
        "b70bea0e671c8623d159af4fa429d0a068fb5983f552679da3454f8476fa676b",
    ),
    (
        "break.py",
        "8f94eb9a792c6663f7374973ebd7c0e33954b34a402c788d57a40ebdde8b1ad7",
        "BREAK.txt",
        "bd526aa393ffb06f97430681731cbacf70d3e8b60d9088b038f5abe066808949",
    ),
)
RUN_SCRIPT = (
    "import runpy, sys\n"
    "sys.stdout.reconfigure(encoding='utf-8', newline='\\n')\n"
    "runpy.run_path(sys.argv[1], run_name='__main__')\n"
)


def pinned_bytes(path, expected_hash):
    content = path.read_bytes()
    if hashlib.sha256(content).hexdigest() != expected_hash:
        raise ValueError(f"source or record hash differs for {path.name}")
    return content


def main():
    pinned_bytes(
        ROOT / "reproduce/h3-referenced-record/verify.py",
        "4553945d3bf32574ffd55de917859497e9644394f506aaf01ff9492adb8eeedd",
    )
    scripts = []
    for script, script_hash, record, record_hash in RUNS:
        path = NOTES / script
        pinned_bytes(path, script_hash)
        scripts.append((path, pinned_bytes(NOTES / record, record_hash)))

    for path, expected in scripts:
        result = subprocess.run(
            [sys.executable, "-I", "-B", "-c", RUN_SCRIPT, str(path)],
            cwd=ROOT,
            env={**os.environ, "LC_ALL": "C"},
            capture_output=True,
            timeout=30,
        )
        if result.returncode or result.stderr:
            raise RuntimeError(f"{path.name} exited {result.returncode}: {result.stderr!r}")
        if result.stdout != expected:
            raise ValueError(f"{path.name} stdout differs from its pinned complete record")

    sys.stdout.buffer.write(b"PASS 15 baseline preparations, 45 controls, 240 poststage cuts, 60 two-tick rewinds\n")


if __name__ == "__main__":
    main()
