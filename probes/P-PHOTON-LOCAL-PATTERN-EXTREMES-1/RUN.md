# Independent Linux runs

Each runner used a fresh sparse checkout from the public branch, verified the exact frozen pin and both input hashes and checked the clean worktree before and after execution. Output and stderr were written outside the repositories.

```text
pin_commit: 0ac7eee2bb22f83f7e08b7c6bf71dbb81d100a50
prereg_sha256: 2f7f9cf2eec84b66fd58a92da210861a385c6a37ea7a8c227a8ed9a75501e5dc
prereg_bytes: 11430
verifier_sha256: d7ecf2fcb00def9ac0f7cb0d322d076bac9db34f7374b3ec141f5dc95a58212d
verifier_bytes: 7085
command: python3 probes/P-PHOTON-LOCAL-PATTERN-EXTREMES-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T03:39:19Z
exit_code: 0
stdout_sha256: 322b109cb4548f137065cc49adb15682710aba428b159abf5b5edd892cbcb8a2
stdout_bytes: 415
stdout_lines: 6
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The second independent checkout ran Ubuntu 24.04.1 LTS x86_64, Python 3.12.3, starting at 2026-12-06T03:39:23Z. Its complete output, SHA-256, empty stderr and exit code matched. Both environments set LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0, PYTHONDONTWRITEBYTECODE=1, with PYTHONOPTIMIZE unset and a 600-second timeout.
