# Two-architecture execution record

Each runner fetched the public branch into a new repository, checked out the exact pin, checked the clean tree and verified both SHA-256 input hashes before execution. Both ran from the repository root with TZ=UTC, LC_ALL=C, LANG=C, PYTHONDONTWRITEBYTECODE=1 and PYTHONHASHSEED=0. The checkouts were clean after execution. The public readback preceded both runs. [Readback](https://github.com/mathorn1973/twist-j/issues/2325#issuecomment-7452448830)

```text
pin_commit: a0dceba995c1ad26970a82815b8480ef9a609f34
prereg_sha256: adf77aa64903f22eb638adc35b5c6e46f4154daba3011a47005bc0a02b85272f
prereg_bytes: 9701
verifier_sha256: 59f9d6e4602f60da105b9bf50246dd4e31846875669d8001e4b23a02e851ccaf
verifier_bytes: 6923
command: python3 probes/P-LAMBDA-LI-ATOM-LOCALIZATION-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T05:40:35Z
exit_code: 0
stdout_bytes: 413
stdout_lines: 5
stdout_sha256: a7e80631c6c60a41b4723f2fdfd5401f272843aab588ec6cd49dcbb1cf5baf8a
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The independent x86_64 run on Ubuntu 24.04.1 LTS with Python 3.12.3 started at 2026-12-06T05:40:40Z. It returned exit zero, the same five output lines and hashes, and empty stderr.
