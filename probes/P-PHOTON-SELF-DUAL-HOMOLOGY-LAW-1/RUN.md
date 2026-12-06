# Clean homology profile checks

Two independent Linux systems fetched and verified the immutable pin before running. Both checkouts were clean before and after execution.

```text
pin_commit: 2d6967996475166f22b830da0c3ebee05e390bac
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: ebe4aee1ed1ca1f5c12a3ccd9a7d8a90c6eab52fde87a1648a608541c5622ded
verifier_sha256: e24b2dfd3d82cc6e7521495ce90d8f7e8b032a5345b9463fbf3511888c86259f
command: python3 probes/P-PHOTON-SELF-DUAL-HOMOLOGY-LAW-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T05:41:28Z
exit_code: 0
stdout_sha256: f07dda7c56cd7bdf0a61731ef0b34994d45df0296cf8e05a713a5094e10b2d9d
stdout_bytes: 263
stdout_lines: 3
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64, Python 3.12.3, started 2026-12-06T05:41:24Z and matched all 263 bytes with empty stderr and exit zero. [Pin readback](https://github.com/mathorn1973/twist-j/issues/2326#issuecomment-7452458116)
