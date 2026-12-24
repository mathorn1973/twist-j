# Clean cross-architecture reproductions

The two runners separately fetched the public branch, required both the checkout and its remote ref to equal the pin, and checked the two SHA-256 hashes. Each wrote stdout and stderr outside the checkout and confirmed a clean worktree before and after execution.

```text
pin_commit: 42dfaaea746a525277026990af8ec32603bf0052
prereg_sha256: 5a5d8a7ae4bd620ee2e464f6ef5e5d4e97edd7e84610524d2509020c63b32d01
prereg_bytes: 13656
verifier_sha256: 54be1a0adfb75a2e0a1b5a5b2e140f3803eee0c57a6df9c59cedf73f830e42b4
verifier_bytes: 8353
command: python3 probes/P-PHOTON-FLUX-LIFT-LAW-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T05:39:28Z
exit_code: 0
stdout_sha256: 96d8e0385e3d500c36386d00a58bbbc71085c0da31403635b65a1d1fd72de355
stdout_bytes: 294
stdout_lines: 3
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The independent Ubuntu 24.04.1 LTS x86_64 run began at 2026-12-06T05:39:23Z with Python 3.12.3. It exited zero with identical 294-byte output and empty stderr. Both environments used LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. PYTHONOPTIMIZE was unset and the timeout was 600 seconds.
