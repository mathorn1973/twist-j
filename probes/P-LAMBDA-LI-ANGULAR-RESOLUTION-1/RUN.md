# Independent Linux checks of the cutoff-rank certificates

Both hosts fetched the frozen public commit, verified the two source checksums and ran in a clean checkout. Both working trees remained clean.

```text
pin_commit: 7eba17bd049ad0b6f6dfe26653201bdb44075d8c
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: 1a1068542dc3da79518234a3aa0b1edc4396c14041d764b4c1e53c08fbb297c9
verifier_sha256: 855428977cd5d45e948860f521b927d69852907efafda86e7246c24408a1a302
command: python3 probes/P-LAMBDA-LI-ANGULAR-RESOLUTION-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T05:08:38Z
exit_code: 0
stdout_sha256: 137479f3905f889cfcb41920552660121e5a3667d57cb44a5f9beddeb810f057
stdout_bytes: 283
stdout_lines: 3
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64 with Python 3.12.3 started at 2026-12-06T05:08:34Z and produced the same 283 bytes with empty stderr and exit 0. [Public pin](https://github.com/mathorn1973/twist-j/issues/2317#issuecomment-7452039010)
