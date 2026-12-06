# Formal Linux run

The public [preregistration readback](https://github.com/mathorn1973/twist-j/issues/2253#issuecomment-7449366746) preceded both runs. Two clean Linux clones independently pulled the exact public commit, checked both source hashes, and ran from the repository root with LANG=C, LC_ALL=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. The invocation allowed 80 seconds; no optimization was enabled. Both clean states were checked again at exit.

```text
pin_commit: 4ca07a04b81dc01cf261b86a2c90253d6ec952c6
prereg_sha256: 4a2cd3fcc2224d3e8c655fa078f851e5a44ff5a8ec4b95c3399e7cb26e0043df
prereg_bytes: 10672
verifier_sha256: a2ae5c4f63f29a0227eb8d796c6fbc9d1d86dc6c02386739bd29ea35a9816252
verifier_bytes: 7042
command: python3 probes/P-PHOTON-PLANAR-MAGNETOMETRY-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T01:41:12Z
exit_code: 0
stdout_bytes: 312
stdout_lines: 3
stdout_sha256: 94e73b1243d30a56473c9a14593470b890c69e2bb9f59504f2e5ba9bd2645579
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64 with Python 3.12.3 started at 2026-12-06T01:41:10Z, exited zero and produced the same stdout and empty stderr digests.
