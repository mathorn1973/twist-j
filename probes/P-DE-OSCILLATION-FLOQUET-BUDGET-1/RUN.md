# Independent frozen-mode checks

After [public digest readback](https://github.com/mathorn1973/twist-j/issues/2292#issuecomment-7450978392), both Linux runners fetched the pinned branch into clean empty checkouts, compared both file hashes and verified a clean tree before and after running the registered verifier.

```text
pin_commit: 91bf7a2ab4096b11cd8fa6b1e9336a249605aeed
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: 4ec0544bc712f1f5e6945a1b059a604e7a962a5085efb70623b6e8c1e9d8e60f
prereg_bytes: 7802
verifier_sha256: a0052464ba5f890b16c0d24bff5f618089ebf798c07bfd4051fe13d4ae0cba73
verifier_bytes: 4118
command: python3 probes/P-DE-OSCILLATION-FLOQUET-BUDGET-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T03:46:57Z
exit_code: 0
stdout_sha256: 339e707e32af474d9de53c17a17b6b43350b2fa2b53ee9bce29c899ac3e39f70
stdout_bytes: 416
stdout_lines: 4
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

A separate x86_64 Ubuntu 24.04.1 LTS checkout using Python 3.12.3 started at 2026-12-06T03:46:53Z. Its stdout matched byte for byte with exit zero and empty stderr.
