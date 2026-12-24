# Formal replays

Independent Linux checkouts fetched the public branch after its [preregistration readback](https://github.com/mathorn1973/twist-j/issues/2244#issuecomment-7448783856). Each confirmed the exact commit, clean checkout and both source digests before its first formal execution from the repository root. The environment supplied PATH=/usr/bin:/bin, LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. The timeout was 600 seconds. Both checkouts remained clean after running.

```text
pin_commit: c99999f6dbd8048feda28418481d53f1adbdb054
prereg_sha256: c281be91d7ab49e36305d8eb3839ff8b887cffb93514c03dd24460b8bac17ab5
prereg_bytes: 10590
verifier_sha256: b1e1fb945176e32f6241a0ee32a74b27ca6bd2b870eb55a6da73b36685647e6b
verifier_bytes: 8925
command: python3 probes/P-PHOTON-ORDERED-MIXTURE-HULL-TUBE-1/verify.py
platform: Ubuntu 24.04.1 LTS
architecture: x86_64
python: 3.12.3
started_utc: 2026-12-06T00:57:14Z
exit_code: 0
stdout_lines: 5
stdout_bytes: 495
stdout_sha256: 80b576e9c2719228e0a1e20111d6afac19742633a353995d1bf1b09352414b19
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The independent aarch64 run on Debian GNU/Linux 12, Python 3.11.2 started at 2026-12-06T00:57:17Z. Its 495 stdout bytes, digest, zero exit code and empty stderr matched the x86_64 record. EXPECTED.txt preserves the identical stdout.
