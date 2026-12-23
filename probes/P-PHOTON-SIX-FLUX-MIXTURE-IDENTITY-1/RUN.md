# Independent Linux replays

Two fresh sparse checkouts of the public branch verified its exact pin, both file digests and a clean worktree before running from the repository root. Each remained clean after its run. Both environments set LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. Each timeout was 600 seconds.

```text
pin_commit: 0e17966d80e7203105c8ee24c771b3a9a97e8a9f
prereg_sha256: 95b9f231003f7b1d11d0dd426954d0f842f3d7a6728fa8bb9277392ade8c904c
prereg_bytes: 10609
verifier_sha256: 16ba941e4be2336775654e15a2f2540797000fa45b21e5c1760a346fa9ee32a5
verifier_bytes: 8420
command: python3 probes/P-PHOTON-SIX-FLUX-MIXTURE-IDENTITY-1/verify.py
platform: Ubuntu 24.04.1 LTS
architecture: x86_64
python: 3.12.3
started_utc: 2026-12-06T01:32:44Z
exit_code: 0
stdout_lines: 5
stdout_bytes: 410
stdout_sha256: 8b9cea0f83f59c61889ba0f43217b7418433c03efa08c37e16532da05858543f
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The independent Debian GNU/Linux 12 aarch64 run used Python 3.11.2, started at 2026-12-06T01:32:47Z and exited with code 0. Its exact 410 stdout bytes matched the x86_64 SHA-256; stderr was empty. EXPECTED.txt holds the identical bytes.
