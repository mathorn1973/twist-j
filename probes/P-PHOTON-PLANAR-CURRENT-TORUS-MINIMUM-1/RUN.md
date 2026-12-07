# Formal Linux runs

Both fresh checkouts independently fetched the named public branch after the [public pin record](https://github.com/mathorn1973/twist-j/issues/2196#issuecomment-7445546733) and independent readback of the issue, branch reference and both public blobs. Each verified a clean source checkout and confirmed the two file digests, ran the stated verifier from the repository root, and confirmed the checkout was still clean.

```text
pin_commit: 21a98da548670b11cad29823a65ccc7482729745
prereg_sha256: 9d294dea61ff3163f235fc0e38c4cd65ff66253a4074985cc025edf3a534cde3
prereg_bytes: 10023
verifier_sha256: 98b2aca6983ebb1e1b9b9a0f2844ad323147136e20dd89cb0cbf9f5ef61ea055
verifier_bytes: 8111
command: python3 probes/P-PHOTON-PLANAR-CURRENT-TORUS-MINIMUM-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T21:20:05Z
exit_code: 0
stdout_sha256: 0b99e66292111bf55011c48d78bc27fbee787b7c6a762fd37be6c9efe7967d14
stdout_bytes: 698
stdout_lines: 12
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The second run used Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3, starting at 2026-12-05T21:20:03Z. Both runs used LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0, PYTHONDONTWRITEBYTECODE=1, unset PYTHONOPTIMIZE and a 180-second ceiling. The x86_64 run returned exit zero with byte-identical stdout and empty stderr. EXPECTED.txt stores these 698 bytes.
