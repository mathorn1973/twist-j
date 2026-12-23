# Independent Linux reproductions

Both clean Linux clones independently fetched the [public preregistration pin](https://github.com/mathorn1973/twist-j/issues/2297#issuecomment-7451148981) and checked the commit and both tracked source hashes before the first invocation. Each used a 75-second timeout, LANG=C, LC_ALL=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1. Each confirmed the worktree remained clean after the run.

```text
pin_commit: d843f769e426208333910281b3e214f8286363df
prereg_sha256: b12d4ea1715d50c34d021c9e56c34cea685e95ac3083b9819c893f2880189a71
prereg_bytes: 12251
verifier_sha256: dd16c669efee77c18a94308eedf21e317d480c72a2247cd47d74c63ea883f7ce
verifier_bytes: 10693
command: python3 probes/P-PHOTON-BORN-POWER-TRANSFER-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T04:00:23Z
exit_code: 0
stdout_bytes: 416
stdout_lines: 5
stdout_sha256: 19c983b7deba88d9256c3e1a1286990b15b2d2e25ff051ce79579c16c2341177
stderr_bytes: 0
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

Ubuntu 24.04.1 LTS on x86_64 with Python 3.12.3 started at 2026-12-06T04:00:21Z, exited zero, and gave the same 416-byte stdout and empty stderr.
