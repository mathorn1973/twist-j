# Formal Linux runs

Both independent Linux runners fetched the public branch identified in the [pre-execution readback](https://github.com/mathorn1973/twist-j/issues/2225#issuecomment-7448024530). Each confirmed the exact commit, a clean checkout and both file SHA-256 digests before its first invocation. Each ran from the repository root with LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. Each confirmed an unchanged checkout after execution.

| Field | First execution | Independent execution |
|---|---|---|
| Platform | Debian GNU/Linux 12 | Ubuntu 24.04.1 LTS |
| Architecture | aarch64 | x86_64 |
| Python | 3.11.2 | 3.12.3 |
| Start UTC | 2026-12-06T00:02:10Z | 2026-12-06T00:02:16Z |
| Exit code | 0 | 0 |
| Stdout bytes | 419 | 419 |
| Stderr bytes | 0 | 0 |
| Stdout SHA-256 | 8aec65089927dc69166914470e095e8f1b15984726c24b42bd1dd03e623ff379 | 8aec65089927dc69166914470e095e8f1b15984726c24b42bd1dd03e623ff379 |

Both ran commit 37c65decc728f698db75537148bd03d7ce82b190. PREREG.md SHA-256 is f889cfcc7d5e2a36014f7bfb3464d5b61df64dd82ffe3cce5102e3654034f7e4. The verifier SHA-256 is ac68bc427526336f810117bf11da4b492db4700c3d2de5989215438cbdcaec58. Both streams were compared byte for byte with the committed EXPECTED.txt.
