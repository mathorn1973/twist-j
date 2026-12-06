# Formal Linux run

Two fresh Linux checkouts independently retrieved the [public pin after readback](https://github.com/mathorn1973/twist-j/issues/2203#issuecomment-7446823594). Each verified both file hashes before invoking the checker at the repository root. Both used `LC_ALL=C`, `LANG=C`, `TZ=UTC`, `PYTHONHASHSEED=0`, `PYTHONDONTWRITEBYTECODE=1`, no optimisation and a 180-second timeout. Both worktrees remained clean.

```text
pin_commit: 3350f92fdcd7fe29105b2a23477f04dd6a35464a
prereg_sha256: ecf08dd9a61ae1390dd2c13d03890022564be6ef50473c366e606b1139e0ad8b
prereg_bytes: 13327
verifier_sha256: 8735d296260191a0cd594d403f729fbd86a2783350571df6dd3003d74b7ce037
verifier_bytes: 8912
command: python3 probes/P-PHOTON-LOCAL-DENSE-CURRENT-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T22:32:20Z
exit_code: 0
stdout_bytes: 315
stdout_lines: 4
stdout_sha256: bef1edaac448ae94a08ce3cc21498c99f8ff363124b6d588a58c74d7fef3e497
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

A second Linux run on Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3, began at 2026-12-05T22:32:27Z. It exited zero with empty stderr and byte-identical scientific output. `EXPECTED.txt` contains the exact 315 bytes.
