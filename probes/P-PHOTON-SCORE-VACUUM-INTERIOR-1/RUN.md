# Formal Linux run

The [public pin readback](https://github.com/mathorn1973/twist-j/issues/2241#issuecomment-7448833886) preceded both runs. Two clean Linux clones independently checked the public commit and both source digests, then executed from the repository root with LANG=C, LC_ALL=C, TZ=UTC, PYTHONHASHSEED=0, PYTHONDONTWRITEBYTECODE=1, no optimization and a 180-second timeout. Both worktrees remained clean.

```text
pin_commit: a6d7a7b4dc109679360d7a2abd511e01a7dcb1e1
prereg_sha256: b667745db6675d1eca8c10fd287a6c363d33170c46047fffac1896fcde8d04b4
prereg_bytes: 12862
verifier_sha256: 29827e6e56e707fee8566724061a6af7e1ee9b31b648234dca6fa35c4adbce33
verifier_bytes: 7164
command: python3 probes/P-PHOTON-SCORE-VACUUM-INTERIOR-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T01:01:17Z
exit_code: 0
stdout_bytes: 374
stdout_lines: 4
stdout_sha256: 8afca07b9e43c8bb69e9948b200b6ea6774c82243d2546c72af5996fff1defc3
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64 with Python 3.12.3 started at 2026-12-06T01:01:19Z and exited zero. Its stdout and empty stderr had the same respective digests.
