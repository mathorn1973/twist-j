# Independent Linux runs

Both fresh public clones followed the [preregistration readback](https://github.com/mathorn1973/twist-j/issues/2255#issuecomment-7449399920). Each clone verified the pinned head, both file hashes and its clean worktree before and after the command. The common environment was `LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1`.

```text
pin_commit: 8643ef3d27923e8dc8433781e9fbbc59f5dd9ae9
prereg_sha256: 57ca33ed5749ed21cf5da349e6817b9afb7be4f306d45a4b29cd0a2aa28d8fa8
prereg_bytes: 10889
verifier_sha256: e54b2a094e2c0b1480ea959aa43be842abbd27cb8028fe0b580bf7a2a98615a0
verifier_bytes: 7923
command: python3 probes/P-PHOTON-SCORE-DEFECT-SOFT-SPECTRUM-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T01:43:52Z
exit_code: 0
stdout_bytes: 332
stdout_lines: 3
stdout_sha256: 1ffa7403d2ea470617693832a1bc99ee5004ca32a427d2405bca02a4b0f46a60
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64 with Python 3.12.3 started at 2026-12-06T01:43:48Z. The independent run produced the same three lines, exit zero and empty stderr. Both exact stdout strings matched before `EXPECTED.txt` was stored.
