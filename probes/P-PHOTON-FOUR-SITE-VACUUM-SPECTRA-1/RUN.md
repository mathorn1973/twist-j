# Formal Linux run

The [claim and public pin readback](https://github.com/mathorn1973/twist-j/issues/2230#issuecomment-7448420888) preceded both runs. Two clean Linux clones independently checked the public commit and both source digests, then executed from the repository root with LANG=C, LC_ALL=C, TZ=UTC, PYTHONHASHSEED=0, PYTHONDONTWRITEBYTECODE=1, no optimization, and a 180-second timeout. Both worktrees remained clean.

```text
pin_commit: d671a6945999aa579e34cdf51fd20e9c5450b0da
prereg_sha256: d93bf9c54cf3ed4fd28c209eb4975236c4bdfea0046536667b90890f9c5296bf
prereg_bytes: 8287
verifier_sha256: 41fe6b7cd3ce28932137e4c78029d09b3a19648a01657afae553db2fb548cd95
verifier_bytes: 7014
command: python3 probes/P-PHOTON-FOUR-SITE-VACUUM-SPECTRA-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T00:30:37Z
exit_code: 0
stdout_bytes: 460
stdout_lines: 6
stdout_sha256: e89c0f1b3f70ab622bce6772531b892063ab02720406ae8a424d924d62b9aaa4
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64 with Python 3.12.3 started at 2026-12-06T00:30:35Z and exited zero. Its 460 stdout bytes and empty stderr had the same respective digests.
