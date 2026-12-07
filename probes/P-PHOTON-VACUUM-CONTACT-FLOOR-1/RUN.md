# Formal Linux runs

Two independent clean Linux checkouts fetched the [public immutable source](https://github.com/mathorn1973/twist-j/issues/2280#issuecomment-7450429147). Both compared the commit and both input hashes before execution and verified clean git status afterward. Each ran the pinned verifier at repository root under LANG=C, LC_ALL=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1 with an 80-second timeout.

```text
pin_commit: b49c2f5aa04b3f2f0c2f12f30bb114a84685926d
prereg_sha256: e324484a7ec048aa034ab4a3444a6d9fa8002487d9ff4817fcd5c3a2632a2e47
prereg_bytes: 13871
verifier_sha256: d6eb5e6e62b66c64ec0701481d74a382e4eea9e89a16e7af11776ac7456583bb
verifier_bytes: 8832
command: python3 probes/P-PHOTON-VACUUM-CONTACT-FLOOR-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T03:06:07Z
exit_code: 0
stdout_bytes: 465
stdout_lines: 5
stdout_sha256: f46701e98a0b31ef989fe662f7fbfbab0886c7d2d202ee925a3807528fe55c8d
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64 with Python 3.12.3 started at 2026-12-06T03:06:09Z, exited zero and independently returned the identical stdout and empty stderr hashes.
