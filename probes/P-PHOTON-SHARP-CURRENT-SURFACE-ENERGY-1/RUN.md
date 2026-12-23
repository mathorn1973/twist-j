# Deterministic Linux runs

After the pushed candidate was freshly fetched and read back, each independent Linux checkout verified the exact commit, both scientific input digests and worktree cleanliness. The output and stderr were captured outside the worktree, which was again clean after each execution.

```text
pin_commit: 503c3aa31d0496f20c04d83139637fa7dab16b3e
prereg_sha256: 3c6ebf31f4ba5bb8f084619ac09642ad33f5e58ac74bd992dce4bf2cac0129a1
prereg_bytes: 10317
verifier_sha256: 1364fdbd9210eefa79133a22cd45729e638de2fc6136efd62053d042d8378bbc
verifier_bytes: 7219
command: python3 probes/P-PHOTON-SHARP-CURRENT-SURFACE-ENERGY-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T02:57:58Z
exit_code: 0
stdout_sha256: 94cc8d6b1a1660b71b828b315d34d73a971bbac2556c2c61ace6d1b2dc7a4d2c
stdout_bytes: 384
stdout_lines: 4
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The separate Ubuntu 24.04.1 LTS x86_64 run used Python 3.12.3 and started at 2026-12-06T02:58:01Z. Its command, pinned inputs, exit code, stdout bytes and hash and empty stderr were identical. Each invocation fixed LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0, PYTHONDONTWRITEBYTECODE=1, left PYTHONOPTIMIZE unset and used a 600-second timeout.
