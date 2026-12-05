# Formal Linux runs

Both clean Linux checkouts independently fetched the public branch after readback of its [public issue pin](https://github.com/mathorn1973/twist-j/issues/2222#issuecomment-7447956021), branch reference and both file contents. Each runner detached the exact commit, verified both file digests, and checked a clean worktree before and after executing from the repository root.

```text
pin_commit: 9a52f04039dcfdca7544ee4e3fcdce7c58aa3d7b
prereg_sha256: 7a346ef61ea7dac5fc677bfcd2a40d903c45cb3b7dd2bd37db412fc65c59c1b2
prereg_bytes: 11426
verifier_sha256: a2b284bb7d5c42b8cc37618dc65740f813d03311a4808d8e26e49383e9f00046
verifier_bytes: 7814
command: python3 probes/P-HODGE-CONIC-QUADRATIC-CUBIC-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T23:56:45Z
exit_code: 0
stdout_sha256: e9ce6cb5d51c1d058437bb15e22b3572a304d7443982e6c4447886f149ff2942
stdout_bytes: 392
stdout_lines: 5
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The independent Ubuntu 24.04.1 LTS x86_64 checkout ran Python 3.12.3, starting at 2026-12-05T23:56:43Z. Both runs set LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0, PYTHONDONTWRITEBYTECODE=1, unset PYTHONOPTIMIZE and used a 180-second ceiling. The x86_64 run returned zero with identical stdout and empty stderr.
