# Independent Linux runs

Each fresh network checkout read back the exact branch pin and both file digests. Both were clean before and after execution. Each captured stdout and stderr outside its repository.

```text
pin_commit: 6e3a77b5d83b1e09e7e8525876212aa8070630c3
prereg_sha256: 42b29bb4fd3ee063522f3f20e637f42a1660e7d0ebcdf64c05bb592390fa530c
prereg_bytes: 10783
verifier_sha256: 95ca88a488bc152b2f6108c2c5cd12a4b754a46ef0dd26e05cd172c360228798
verifier_bytes: 7427
command: python3 probes/P-PHOTON-CONNECTED-OCCUPANCY-INFIMUM-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T03:33:50Z
exit_code: 0
stdout_sha256: e80f31f58bdf26550f56a7407b5d1b11e581b1d63b6ba2229214d2feb6817ca2
stdout_bytes: 460
stdout_lines: 6
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The second clean checkout ran Ubuntu 24.04.1 LTS x86_64, Python 3.12.3, beginning 2026-12-06T03:33:47Z. Its scientific inputs, command, return code, complete stdout, length and digest, and empty stderr matched. Each platform set LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0, PYTHONDONTWRITEBYTECODE=1, left PYTHONOPTIMIZE unset and used a 600-second timeout.
