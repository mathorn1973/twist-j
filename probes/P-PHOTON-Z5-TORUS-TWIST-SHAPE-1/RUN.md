# Linux run records

Each runner independently cloned the public probe branch, required the preregistered commit and a clean checkout, and checked both source hashes before running the verifier. Both checkouts remained clean. The public branch readback matched the immutable pin before the first formal run. Both processes used LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1 with PYTHONOPTIMIZE unset and a 600-second timeout.

```text
pin_commit: cedf874efec2b87b04a61189202d6349e8f6eef1
prereg_bytes: 12969
prereg_sha256: 09b0e168d416f56b791657cbcddb529561b20e954e0aab42da541360aa3b9932
verifier_bytes: 8382
verifier_sha256: 4a5319b75b99b9f73025fd337d1c5961e2528c15708c3adc8a7001a42647651f
command: python3 probes/P-PHOTON-Z5-TORUS-TWIST-SHAPE-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T22:35:58Z
exit_code: 0
stdout_lines: 5
stdout_bytes: 404
stdout_sha256: 71f7d6b20d20d41f8f10c881c4883f05e021d5fff270eecf871d7011e61be0fa
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The x86_64 run began on Ubuntu 24.04.1 LTS with Python 3.12.3 at 2026-12-05T22:36:00Z. It produced exit code zero, empty standard error and the same 404 output bytes. The exact transcript is in [EXPECTED.txt](EXPECTED.txt).
