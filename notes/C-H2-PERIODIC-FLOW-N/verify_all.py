#!/usr/bin/env python3
"""Replay the NON-CANONICAL h=2 audit; Python standard library only.

The four programs are executed separately. Every source hash and exact output
is compared with the supplied local receipt. This is a local audit bundle,
not a preregistered repository gate or a physical experiment.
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
    receipt = json.loads((here / "verification.json").read_text(encoding="utf-8"))
    for entry in receipt["runs"]:
        program = here / entry["program"]
        source_hash = hashlib.sha256(program.read_bytes()).hexdigest()
        if source_hash != entry["source_sha256"]:
            raise SystemExit(f"Source hash mismatch: {program.name}")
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
        if result.stdout != expected or digest != entry["stdout_sha256"]:
            raise SystemExit(f"Exact output mismatch: {program.name}")
        print(f"PASS {program.name}: {len(result.stdout)} bytes; SHA256 {digest}",
              flush=True)
    print("ALL FOUR EXACT AUDITS PASS; NON-CANONICAL")


if __name__ == "__main__":
    main()
