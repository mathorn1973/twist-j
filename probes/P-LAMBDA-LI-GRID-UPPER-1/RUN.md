# Exact run record

The proof and verifier were publicly pinned and read back before formal execution.

```text
pin_commit: bbc9b9d03c83f83b3bd5bc04aac8c59c4dc4f346
base_commit: aec3b579fe6ec3c77d44a555bc2f773017ded43f
prereg_sha256: bedd0beb78b277a3679cfe50f962129515282e89cb1a6504ccf0d1ad66a718ef
verifier_sha256: 8aae4beeb79d6c6fe56c066798f94b8e2ab37fc96c509dcdbb28cdfb2a451568
command: python3 probes/P-LAMBDA-LI-GRID-UPPER-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-07T11:05:23Z
exit_code: 0
stdout_sha256: 8de85ec93f9df59c30a5c5ff419c54296393448b1a4a064ce1f08659b32065e4
stdout_bytes: 306
stdout_lines: 4
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The aarch64 checkout was clean before and after execution.
A separate x86_64 Debian GNU/Linux 13 replay used Python 3.12.16 at
2026-12-07T11:05:29Z, same verifier SHA-256 and environment, exit 0,
identical output digest and empty stderr.
