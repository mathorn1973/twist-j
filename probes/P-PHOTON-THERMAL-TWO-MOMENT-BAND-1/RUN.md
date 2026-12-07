# Two independent finite-period moment checks

Each clean Linux checkout read the [public candidate](https://github.com/mathorn1973/twist-j/issues/2307#issuecomment-7451741378), verified its commit and both file hashes before execution, and remained clean after it.

```text
pin_commit: 41d1e280c9b7ebedf10a07c9ce0c6f4688ae5991
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: d8fed6fdbaab5d77b85f3788788faba2c2b6a74d211ab4c7e8ee67081431cf02
prereg_bytes: 8879
verifier_sha256: 4f865196f0e9e04a599415260f88763db329dbdc6b58944b5679f72a30480254
verifier_bytes: 4049
command: python3 probes/P-PHOTON-THERMAL-TWO-MOMENT-BAND-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T04:45:37Z
exit_code: 0
stdout_sha256: 39627b16ba6dac4eef8448fa8ec59b4449c5f767988517242b4b8a89b43a171a
stdout_bytes: 430
stdout_lines: 4
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64 with Python 3.12.3 began at 2026-12-06T04:45:31Z. Exit zero, empty stderr and byte-identical scientific output.
