#!/usr/bin/env python3
"""Replay the five exact NON-CANONICAL continuation audits.

No third-party packages are used. The receipt pins every imported local
source as well as each complete deterministic output. This is an exposed
research replay, not a preregistered public probe or a physical experiment.
"""
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def main():
    if not __debug__:
        raise SystemExit("Run without -O: mathematical assertions are required.")
    here = Path(__file__).resolve().parent
    receipt = json.loads(
        (here / "continuation_verification.json").read_text(encoding="utf-8")
    )
    for name, expected in receipt["source_sha256"].items():
        actual = hashlib.sha256((here / name).read_bytes()).hexdigest()
        if actual != expected:
            raise SystemExit(f"Source hash mismatch: {name}")
    for entry in receipt["runs"]:
        program = here / entry["program"]
        result = subprocess.run(
            [sys.executable, "-B", str(program)],
            cwd=here,
            capture_output=True,
            check=False,
            timeout=300,
        )
        if result.returncode or result.stderr:
            sys.stdout.buffer.write(result.stdout)
            sys.stderr.buffer.write(result.stderr)
            raise SystemExit(f"Failed: {program.name}; exit {result.returncode}")
        expected = (here / entry["output"]).read_bytes()
        digest = hashlib.sha256(result.stdout).hexdigest()
        if (result.stdout != expected
                or digest != entry["stdout_sha256"]
                or len(result.stdout) != entry["stdout_bytes"]):
            raise SystemExit(f"Exact output mismatch: {program.name}")
        print(f"PASS {program.name}: {len(result.stdout)} bytes; SHA256 {digest}",
              flush=True)
    print("ALL FIVE EXACT CONTINUATION AUDITS PASS; NON-CANONICAL")


if __name__ == "__main__":
    main()
