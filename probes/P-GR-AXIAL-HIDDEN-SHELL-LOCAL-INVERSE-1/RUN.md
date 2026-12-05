# Formal Linux runs

Both fresh checkouts independently fetched the public branch after readback of its [public issue pin](https://github.com/mathorn1973/twist-j/issues/2216#issuecomment-7447690546), branch reference and both file contents. Each runner detached the exact commit, verified both file digests and checked a clean worktree before and after executing from the repository root.

```text
pin_commit: df40fe9f8f7610acc1bfb8135d2cfe5ccd97c75e
prereg_sha256: 192bae468836c4c114ca81935feb30ad996afc82833ad9b8df9c7fa34ef7b725
prereg_bytes: 10505
verifier_sha256: fc0b6927d45b4f59e9c41d409fb73f49eb17d62bf8080f8174d5ed36052bf3d2
verifier_bytes: 12085
command: python3 probes/P-GR-AXIAL-HIDDEN-SHELL-LOCAL-INVERSE-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T23:35:53Z
exit_code: 0
stdout_sha256: fa7b385b9ce2266fb564003c6a33338d566f3368bc18693047f58d7aab3d5efa
stdout_bytes: 388
stdout_lines: 5
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The x86_64 checkout on Ubuntu 24.04.1 LTS with Python 3.12.3 started at 2026-12-05T23:35:49Z. Both runs set LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0, PYTHONDONTWRITEBYTECODE=1, unset PYTHONOPTIMIZE and used a 540-second ceiling. The x86_64 run returned exit zero with byte-identical complete stdout and empty stderr.
