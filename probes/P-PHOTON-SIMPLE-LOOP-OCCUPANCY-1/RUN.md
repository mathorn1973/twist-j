# Two Linux reproductions

Both systems fetched a new clean sparse clone of the public pin, checked both input hashes before execution, and checked that the worktree was clean afterwards. Standard output and error were captured outside each checkout.

```text
pin_commit: 56a3a6303a0bea5cde82aec37780d6c9159e738a
prereg_sha256: b86f4f0cc9ca3071c4cf26ade9dd6556597dafaec488f3509eb505e911484d7d
prereg_bytes: 16959
verifier_sha256: b10a762f331b80b6deca31530de9460a8d889bbbb24528c53b1601d88caf4070
verifier_bytes: 9468
command: python3 probes/P-PHOTON-SIMPLE-LOOP-OCCUPANCY-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T04:32:25Z
exit_code: 0
stdout_sha256: 8ceba0f520177b6573c2b001c8fdf933ddf62bcae9e4f24f563f85d24d80826a
stdout_bytes: 297
stdout_lines: 4
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The independent Ubuntu 24.04.1 LTS x86_64 run used Python 3.12.3 and started at 2026-12-06T04:32:22Z. It returned zero, with byte-identical stdout and empty stderr. Both systems used LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1, with PYTHONOPTIMIZE unset and a 600-second timeout.
