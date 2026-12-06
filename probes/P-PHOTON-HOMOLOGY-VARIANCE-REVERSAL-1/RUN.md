# Verification on two architectures

Two clean Linux checkouts of the public pin independently verified both file hashes and produced the same four lines.

```text
pin_commit: 20f4e1d529eeaba262310d0385c5e82940295490
base_commit: 25a055708bdc3342d6ccd387dbb29b7a02bdfdea
prereg_sha256: aa17c489d2e7a82b59498d3bce1d3629bf0b846ee3b39cf9bde2e27bd3df6755
verifier_sha256: cbe5a9e4e882eedc3c6c8cda24aff516f83419e85632d97d6d3c37c1388c320e
command: python3 probes/P-PHOTON-HOMOLOGY-VARIANCE-REVERSAL-1/verify.py
environment: LC_ALL=C LANG=C TZ=UTC PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T05:45:10Z
exit_code: 0
stdout_sha256: 723fe3a7eb0fef10d0be6606eb411edc3441adfb1a92e7b7aeab1d58aa5a5c91
stdout_bytes: 325
stdout_lines: 4
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64, Python 3.12.3, started 2026-12-06T05:45:05Z. Exit zero, empty stderr and identical stdout. [Public pin](https://github.com/mathorn1973/twist-j/issues/2329#issuecomment-7452500753)
