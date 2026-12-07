# Formal two-architecture replays

Independent Linux checkouts fetched the public branch after its [preregistration readback](https://github.com/mathorn1973/twist-j/issues/2229#issuecomment-7448445808). Both matched the commit and both source digests from a clean checkout before executing the pinned verifier from the repository root. The environment supplied PATH=/usr/bin:/bin, LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. The timeout was 600 seconds. Both checkouts remained clean after execution.

```text
pin_commit: 5b78f9e1a0271db07a162f05ca3745032b9d57b5
prereg_sha256: 0c0faaf582fa507af614b4237da6472539bb7376c8934faa84e29676b565a4e7
prereg_bytes: 8268
verifier_sha256: 0f3a5278a4ea9d575f3a34bb4075bb8dc8424a81c34e283bf3d2afe06d167813
verifier_bytes: 5941
command: python3 probes/P-PHOTON-ISOTROPIC-TORUS-GAUSSIAN-OBSTRUCTION-1/verify.py
platform: Ubuntu 24.04.1 LTS
architecture: x86_64
python: 3.12.3
started_utc: 2026-12-06T00:32:32Z
exit_code: 0
stdout_lines: 5
stdout_bytes: 457
stdout_sha256: 12dc9a8232e5b5b52bdfb9658ad75799dd6329d55802f9eea89931a20cf62590
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The independent aarch64 run on Debian GNU/Linux 12, Python 3.11.2 started at 2026-12-06T00:32:29Z. Its five stdout lines were byte-identical to the 457 bytes above and had the same digest, zero exit code and empty stderr. EXPECTED.txt preserves this stdout verbatim.
