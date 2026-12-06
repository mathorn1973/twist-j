# Formal two-architecture replays

Independent Linux checkouts fetched the public branch after its [preregistration readback](https://github.com/mathorn1973/twist-j/issues/2236#issuecomment-7448597226). Each confirmed the exact commit, clean checkout and both source digests before its first formal execution from the repository root. The environment supplied PATH=/usr/bin:/bin, LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. The timeout was 600 seconds. Both checkouts remained clean after running.

```text
pin_commit: 3ba1eff26716d6f9ec21ccbe9925c2bb071f778b
prereg_sha256: 44b90130fdd470043f7fef1e62d2a64bd07c601f955a8c253fbaec8862f211fe
prereg_bytes: 8737
verifier_sha256: 5dc4f40bfff6ad1ea50abe92e07aa97df5a444e54d5edfeb34d69252fde2ea9f
verifier_bytes: 6046
command: python3 probes/P-PHOTON-ALL-TORI-TWO-FLUX-GAUSSIAN-EXCLUSION-1/verify.py
platform: Ubuntu 24.04.1 LTS
architecture: x86_64
python: 3.12.3
started_utc: 2026-12-06T00:43:54Z
exit_code: 0
stdout_lines: 5
stdout_bytes: 441
stdout_sha256: 1dbb5fd3f86d6b8e532188f9765f0d511c18e628b3314a1d371a53875fbc23ca
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The independent aarch64 run on Debian GNU/Linux 12, Python 3.11.2 started at 2026-12-06T00:43:56Z. The five stdout lines were byte-identical to the 441 bytes above with the same digest, zero exit code and empty stderr. EXPECTED.txt preserves this stdout verbatim.
