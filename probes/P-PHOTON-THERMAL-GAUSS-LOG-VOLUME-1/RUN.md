# Independent Linux runs

Each runner used a new sparse checkout from the public branch, verified its frozen pin and both input hashes, and checked cleanliness before and after execution. Both output files were outside those checkouts.

```text
pin_commit: 4d69b0370defd1cfc4625d599da603ddfd712841
prereg_sha256: be72a47fcd0ce5b2111c3d935f3d4cde00dbff263dbd122616df02c43bbe820d
prereg_bytes: 10492
verifier_sha256: ae1d3c8485cb0f7e8cee6ae7af8846d1333c2b73ac21a4232dde53de7a5dfe93
verifier_bytes: 6463
command: python3 probes/P-PHOTON-THERMAL-GAUSS-LOG-VOLUME-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T03:50:08Z
exit_code: 0
stdout_sha256: 95757e7e59e6440e523e8bf1d2eb95b9cc500f97a946ab6def947dd29eee3f7d
stdout_bytes: 448
stdout_lines: 4
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

Ubuntu 24.04.1 LTS x86_64, Python 3.12.3, started at 2026-12-06T03:50:04Z. This second run produced the same 448 bytes, all four lines and both stream hashes, with exit code zero. Both environments used LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1, unset PYTHONOPTIMIZE, and enforced a 600-second timeout.
