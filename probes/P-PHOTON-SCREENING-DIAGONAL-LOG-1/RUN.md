# Independent Linux runs

Two fresh public clones matched the pin and both blob digests before execution. The [public pin readback](https://github.com/mathorn1973/twist-j/issues/2264#issuecomment-7450013177) preceded both runs. Both worktrees were clean before and after the verifier. The common environment was `LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1`.

```text
pin_commit: a92782a37e18c3b10c9f1f419d3d717b74f9e5d4
prereg_sha256: 3f133f4d94c812ddccd00d7c5dbe858df29fd1807eeeb52e3abda717b732db53
prereg_bytes: 15277
verifier_sha256: 730953ab933b93ae6b5dfdaa33662dcdec67b0030f4290b9582f5cd74ea823c3
verifier_bytes: 6624
command: python3 probes/P-PHOTON-SCREENING-DIAGONAL-LOG-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T02:32:44Z
exit_code: 0
stdout_bytes: 359
stdout_lines: 4
stdout_sha256: 3f40b348e4bda21b71bf6c043bdebe0e724bdfbd625fdb439fa5015f88752e32
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The second run used Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3, starting at 2026-12-06T02:32:51Z. It produced the same four stdout lines and hash, exit zero and empty stderr. The two exact output strings were compared before recording `EXPECTED.txt`.
