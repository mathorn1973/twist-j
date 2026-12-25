# First completed run of P-H3-CURRENT-COLLISION-COST-1

The first run used a clean sparse checkout fetched directly from the public
probe branch. The commit, whole-tree object and the two SHA-256 digests
were checked before execution. Only PREREG.md and verify.py were present
in the probe at that commit. The tree stayed clean. The run used the
repository root with LC_ALL=C, LANG=C, TZ=UTC, PYTHONDONTWRITEBYTECODE=1
and PYTHONHASHSEED=0.

```text
pin_commit: fee2f61c9be44f5af628254f789d1f76199d7a46
pin_tree: 462d7799d9bd055e52cc70b4441d4cc58ec35f8c
prereg_sha256: 938a8593cd18ad9a305d8d858fbc0efcc81204e6593f5b5f8f2ee8e4bf084555
verifier_sha256: 16f5da33a02b5e5e2e95a3182ee58d8c3db6275372fbf3cec003446d9a67686b
command: python3 probes/P-H3-CURRENT-COLLISION-COST-1/verify.py
```

## Local formal leg

```text
platform: Ubuntu 24.04.1 LTS
architecture: x86_64
python: 3.12.3
start_utc: 2026-12-25T12:09:19Z
finish_utc: 2026-12-25T12:09:20Z
exit_code: 0
stdout_sha256: bd706f4a0c8c391dca5eb9aadc97e0f52bb5d62b3c472c8ab994091bc5e01c4d
stdout_bytes: 300
stdout_lines: 5
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

## Required GitHub leg

```text
status: PASS
workflow_run_id: 51783146637
run_attempt: 1
job_id: 160087036232
job_url: https://github.com/mathorn1973/twist-j/actions/runs/51783146637/job/160087036232
event: pull_request
tested_head_commit: c525ecaa22a2ad629fc66188b9575ae04440aabe
checkout_merge_commit: 0a3b6714f83ab1416e4281c95922e41f81743100
platform: GitHub-hosted runner image ubuntu-24.04-arm
architecture: aarch64
python: CPython 3.12.16
verifier_sha256: 16f5da33a02b5e5e2e95a3182ee58d8c3db6275372fbf3cec003446d9a67686b
exit_code: 0
stdout_sha256: bd706f4a0c8c391dca5eb9aadc97e0f52bb5d62b3c472c8ab994091bc5e01c4d
stderr_bytes: 0
verdict: VERIFY PASS
```

The [x86_64 job](https://github.com/mathorn1973/twist-j/actions/runs/51783146637/job/160087036542)
printed the same two hashes in the same attempt. Both jobs and the
aggregate passed. This record identifies the first successful PR pair.
Adding the record leaves PREREG.md, verify.py and EXPECTED.txt unchanged.
