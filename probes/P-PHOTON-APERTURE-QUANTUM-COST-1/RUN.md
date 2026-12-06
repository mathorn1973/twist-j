# Formal Linux run

The [public pin readback](https://github.com/mathorn1973/twist-j/issues/2215#issuecomment-7447675874) preceded both runs. Two clean Linux checkouts independently retrieved that pin, verified both file digests, and ran the accepted verifier from the repository root with `LC_ALL=C`, `LANG=C`, `TZ=UTC`, `PYTHONHASHSEED=0`, `PYTHONDONTWRITEBYTECODE=1`, no optimisation, and a 180-second timeout. The worktrees remained clean.

```text
pin_commit: a2f79b2b4c82230661596c1db8299b1f7ff8cc7c
prereg_sha256: 52d892d6f83f250fc2fe54d77b66483066ebbcf1ccbc7b4913c1a4ebe7d00174
prereg_bytes: 12294
verifier_sha256: a6a15468ea1bd5ac1e43766e146771936ad113379fadad3d7ff5ae8060a59e38
verifier_bytes: 6947
command: python3 probes/P-PHOTON-APERTURE-QUANTUM-COST-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T23:34:34Z
exit_code: 0
stdout_bytes: 332
stdout_lines: 3
stdout_sha256: cfa8f53d4dda50db1ade20fd38d109812dd68e931ccf00a8781787a328beb5eb
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3, independently started at 2026-12-05T23:34:33Z and returned zero with empty stderr. Its stdout was identical to the exact 332 bytes in `EXPECTED.txt`.
