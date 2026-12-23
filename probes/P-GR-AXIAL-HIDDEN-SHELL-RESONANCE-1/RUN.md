# Formal Linux runs

Both fresh checkouts independently fetched the public branch after readback of its [public issue pin](https://github.com/mathorn1973/twist-j/issues/2213#issuecomment-7447210866), branch reference and both file contents. Each runner detached the exact commit, verified the two file digests, and checked a clean worktree before and after executing from the repository root.

```text
pin_commit: 54a59f15f5ec61570a41fab9bf4cce0465848f12
prereg_sha256: f5b0b2ef03626022627faf91a7ad9182e1ed707a6f5a7bd18231883f168d7d8c
prereg_bytes: 14922
verifier_sha256: 211857c531113b99c0931ac44ee7c8b327bf7f0e681a482a41c95d21fd944035
verifier_bytes: 11317
command: python3 probes/P-GR-AXIAL-HIDDEN-SHELL-RESONANCE-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-05T22:59:32Z
exit_code: 0
stdout_sha256: c93c65e0cc94b2d85b6f594a18d17af053e82a3da48930139e8552dcee8ee1ed
stdout_bytes: 387
stdout_lines: 5
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The other run used Ubuntu 24.04.1 LTS, x86_64, Python 3.12.3, starting at 2026-12-05T23:00:16Z. Both runs used LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0, PYTHONDONTWRITEBYTECODE=1, unset PYTHONOPTIMIZE and a 560-second ceiling. The x86_64 run returned exit zero with byte-identical stdout and empty stderr. EXPECTED.txt stores these 387 bytes.
