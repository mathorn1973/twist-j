# Formal Linux runs

Both independent Linux runners fetched the public branch identified in the [pre-execution readback](https://github.com/mathorn1973/twist-j/issues/2225#issuecomment-7448024530). Each confirmed the exact commit, a clean checkout and both file SHA-256 digests before its first invocation. Each ran from the repository root with LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. Each confirmed an unchanged checkout after execution.

```text
pin_commit: 37c65decc728f698db75537148bd03d7ce82b190
prereg_sha256: f889cfcc7d5e2a36014f7bfb3464d5b61df64dd82ffe3cce5102e3654034f7e4
prereg_bytes: 6713
verifier_sha256: ac68bc427526336f810117bf11da4b492db4700c3d2de5989215438cbdcaec58
verifier_bytes: 5897
command: python3 probes/P-CONTACT-TRIAD-MIDDLE-DEPTH-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T00:02:10Z
exit_code: 0
stdout_lines: 4
stdout_bytes: 419
stdout_sha256: 8aec65089927dc69166914470e095e8f1b15984726c24b42bd1dd03e623ff379
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The independent x86_64 execution on Ubuntu 24.04.1 LTS with Python 3.12.3 started at 2026-12-06T00:02:16Z. It produced the same 419 stdout bytes in four lines, identical SHA-256, zero exit code and empty stderr. Both streams were compared byte for byte with the committed EXPECTED.txt.
