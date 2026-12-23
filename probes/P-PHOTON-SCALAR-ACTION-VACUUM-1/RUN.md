# Formal Linux runs

Both clean Linux clones fetched the [public candidate](https://github.com/mathorn1973/twist-j/issues/2285#issuecomment-7450843762), checked its commit and independently hashed PREREG.md and verify.py before invoking the verifier from repository root. Both ran under LANG=C, LC_ALL=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1 with a timeout of 80 seconds. Both verified unchanged working state after execution.

```text
pin_commit: 52f6dc7c4096c544e1cf5a6729d7fbf7ff272c56
prereg_sha256: f99026644f3ee25ecc93db06e944878005847efd84a7b029b46d83da5c43dd24
prereg_bytes: 13396
verifier_sha256: 8a3c90f54dd03daf68d8ff0c33fabd613dbee979e73af3a15d852689cf695ad1
verifier_bytes: 7884
command: python3 probes/P-PHOTON-SCALAR-ACTION-VACUUM-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T03:37:31Z
exit_code: 0
stdout_bytes: 404
stdout_lines: 4
stdout_sha256: d7f6c7500b3c067af55dfd6216a06213d146b0586c4ca2ba09fb796975280af3
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS x86_64 with Python 3.12.3 started at 2026-12-06T03:37:29Z and exited zero. Its stdout and empty stderr independently matched the listed hashes and byte counts.
