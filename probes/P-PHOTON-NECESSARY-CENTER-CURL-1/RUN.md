# Formal native source experiment

Each runner checked out the public candidate in a fresh clean Linux clone after the [public pin readback](https://github.com/mathorn1973/twist-j/issues/2266#issuecomment-7450100900). Both checked the two registered digests, performed the calculation from the repository root, and verified a clean tree afterward.

```text
pin_commit: 3ffd6ab71d49c6c64406bfc6600f5dead8d293db
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: 6724e12773c7c069ce01455c6a8fac0566e18c82b79eeb4a0ef4943d5c02d79b
prereg_bytes: 9578
verifier_sha256: 2d075031739d3d077a7567936c842698b47e817dcebe008cbda91b4e41ae61b6
verifier_bytes: 5597
command: python3 probes/P-PHOTON-NECESSARY-CENTER-CURL-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T02:39:37Z
exit_code: 0
stdout_sha256: 1aeb454900017c5b826863740a7bcf49f60f550941562686aa7d183c440d37db
stdout_bytes: 309
stdout_lines: 3
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The x86_64 runner used Ubuntu 24.04.1 LTS with Python 3.12.3, starting at 2026-12-06T02:39:43Z. Its exit code, full stdout digest and bytes, and empty stderr agreed.
