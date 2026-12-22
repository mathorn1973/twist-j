# Formal Linux run

The public contents API returned the frozen input bytes and their digests were published before the first formal execution at this pin. This is a known-result audit. [Timestamped input receipt](https://github.com/mathorn1973/twist-j/issues/2158#issuecomment-7258748636)

```text
pin_commit: 7d5a3cd9d44af3a61643eb44b140427c29c82990
command: python3 probes/P-CONTACT-FIVE-ISOLATED-SEGMENT-1/verify.py
platform: Ubuntu 24.04.1 LTS
architecture: x86_64
python: 3.12.3
verifier_sha256: 696d2447bff70d8e3d05de379f84dab962fdae3ce42d83d10c2aa49f3796e7f8
started_utc: 2026-11-29T16:17:49.459689+00:00
ended_utc: 2026-11-29T16:18:06.486748+00:00
exit_code: 0
stdout_bytes: 4004
stdout_lines: 52
stdout_sha256: 52966f7bff5579a4ff8a04e707294b0620f89107038dc1a95b0a68b9e1ad3c8a
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The command ran from the clean repository root with the C locale, UTC, hash seed zero and disabled bytecode writes. The hosted pull-request jobs compare the verifier output with the exact bytes in [EXPECTED.txt](EXPECTED.txt) on Linux x86_64 and aarch64. Their readbacks are linked from [the public reservation](https://github.com/mathorn1973/twist-j/issues/2158).

The first post-pin run used the additional Python `-B` switch. It ran from 16:17:06 through 16:17:23 UTC on 2026-11-29 and produced the same 4,004 bytes with empty stderr and exit zero. The run above used the repository's literal command. Both ran from the clean public pin.
