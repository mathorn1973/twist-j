# Independent Linux replays

Two fresh sparse checkouts of the public branch verified its exact pin, both file digests and a clean worktree before running from the repository root. Both checkouts remained clean. Each environment set PATH=/usr/bin:/bin, LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. The timeout was 600 seconds.

```text
pin_commit: 0c7aa923ccfebf73376f2de863f11ab12e4d2c04
prereg_sha256: b28fafaf2912abaa4733db484eb7d7f28c647f610ee354fc8ddafac0a612c966
prereg_bytes: 12961
verifier_sha256: 6b7e40c30d723c06d1125a351915ec02e01253fac94902cf468fc26c8f3d81eb
verifier_bytes: 8898
command: python3 probes/P-PHOTON-QUANTIZED-FLUX-GEOMETRY-1/verify.py
platform: Ubuntu 24.04.1 LTS
architecture: x86_64
python: 3.12.3
started_utc: 2026-12-06T01:52:24Z
exit_code: 0
stdout_lines: 5
stdout_bytes: 493
stdout_sha256: e08f643615cb2155244d5ea29f11bb465e955b4be8ca54d87effdb64c0b53d4c
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The independent Debian GNU/Linux 12 aarch64 run used Python 3.11.2, started at 2026-12-06T01:52:29Z and exited with code 0. Its 493 standard output bytes matched the x86_64 digest with empty stderr. EXPECTED.txt preserves these bytes.
