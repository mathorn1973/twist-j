# Formal finite-flux runs

Separate fresh Linux checkouts fetched the named public branch after the [published pin readback](https://github.com/mathorn1973/twist-j/issues/2227#issuecomment-7448230670). Each confirmed the clean checkout, exact commit and both source file SHA-256 digests before its first run from the repository root. The environment supplied PATH=/usr/bin:/bin, LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. The timeout was 600 seconds. Both checkouts remained clean after running.

```text
pin_commit: 42db28fddbf77f9852be8750f3eed8cf9713b128
prereg_sha256: 51bd1b6cf748b57d510e23548564223dca1134ef03cf715c98ac451cf4c6c472
prereg_bytes: 6641
verifier_sha256: ac42a4e809f98fce6a4eed8f888f25fd2b5e93b8cd30826e1f180bab874e8f84
verifier_bytes: 5102
command: python3 probes/P-PHOTON-EXACT-TWIST-GAUSSIAN-OBSTRUCTION-1/verify.py
platform: Ubuntu 24.04.1 LTS
architecture: x86_64
python: 3.12.3
started_utc: 2026-12-06T00:16:49Z
exit_code: 0
stdout_lines: 4
stdout_bytes: 397
stdout_sha256: 6637e45571572ff9dc8d3322df689078f635c0de68ea0b2ad86ec3425b6460cf
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The independent aarch64 run on Debian GNU/Linux 12, Python 3.11.2 started at 2026-12-06T00:16:53Z. It produced the same 397 bytes in four lines, the same SHA-256, zero exit code and empty stderr. EXPECTED.txt was extracted from the byte-identical transcripts.
