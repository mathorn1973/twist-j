# Independent Linux replays

Fresh Linux checkouts fetched the public branch after its [preregistration readback](https://github.com/mathorn1973/twist-j/issues/2246#issuecomment-7448888051). Each confirmed the exact commit, clean checkout and both source digests before its first formal execution from the repository root. The environment supplied PATH=/usr/bin:/bin, LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. The timeout was 600 seconds. Both checkouts remained clean after running.

```text
pin_commit: 162be8e3c8150feed7a12176fd11494cf9082101
prereg_sha256: f074d733b49ddfb0afe4d913b5c5637f97785df181be6dd1c3ec767e543a1d36
prereg_bytes: 9991
verifier_sha256: d2bf7e4deb5a459fa23f4b0b308873cf993f64eac1ff8249c040e551b5ba218f
verifier_bytes: 7864
command: python3 probes/P-PHOTON-COMMON-STIFFNESS-LENGTH-DILATION-1/verify.py
platform: Ubuntu 24.04.1 LTS
architecture: x86_64
python: 3.12.3
started_utc: 2026-12-06T01:04:57Z
exit_code: 0
stdout_lines: 5
stdout_bytes: 444
stdout_sha256: 98467c6da508043d6f3300b12199944d5871a761363c058e46271b880017e47f
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The independent aarch64 run on Debian GNU/Linux 12, Python 3.11.2 started at 2026-12-06T01:05:01Z. Its 444 stdout bytes and digest matched the x86_64 record, with zero exit code and empty stderr. EXPECTED.txt preserves the identical stdout.
