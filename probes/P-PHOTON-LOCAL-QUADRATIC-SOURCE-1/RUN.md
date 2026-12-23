# Independent deterministic Linux runs

Both independent checkouts fetched the pushed candidate, verified the full commit and both source digests, and reported a clean worktree immediately before and after execution. The output files were outside each checkout.

```text
pin_commit: 12de48a1ed2a6ca5ad907ed8c3c357775511fb70
prereg_sha256: c677be447381b42998c698c939cee015abb928fe039e822100ab0fcae6c2f70d
prereg_bytes: 11470
verifier_sha256: e6d1489defb974bf613162db82be0a910b66017d0dad9ce546484efa0f4e2a65
verifier_bytes: 7701
command: python3 probes/P-PHOTON-LOCAL-QUADRATIC-SOURCE-1/verify.py
platform: Debian GNU/Linux 12
architecture: aarch64
python: 3.11.2
started_utc: 2026-12-06T02:32:02Z
exit_code: 0
stdout_sha256: 96265b5cc8613b141520705442a1b4d81b0b29fd475c59e6eb9f630a7edfdb80
stdout_bytes: 450
stdout_lines: 5
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

The independent x86_64 replay ran the identical command and immutable inputs under Ubuntu 24.04.1 LTS, Python 3.12.3, starting 2026-12-06T02:31:59Z. Exit code, stdout bytes and digest, empty stderr and its digest all matched the first block. The environment on each run fixed LC_ALL=C, LANG=C, TZ=UTC, PYTHONHASHSEED=0 and PYTHONDONTWRITEBYTECODE=1, with PYTHONOPTIMIZE unset and a 600-second timeout.
