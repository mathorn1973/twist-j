# First completed run of P-H3-ONE-WORD-TWO-QUESTIONS-1

The pin was pushed and read back from the public probe branch before this run.
The run used a clean checkout of the pin commit, which held only PREREG.md and
verify.py in the probe directory. The tree stayed clean. It ran from the
repository root with LC_ALL=C, LANG=C, TZ=UTC, PYTHONDONTWRITEBYTECODE=1 and
PYTHONHASHSEED=0. It was the first execution of the gates of `verify.py`.

```text
pin_commit: 8e32f806b92c5d799fe48564b62952cdae28d2d3
pin_tree: e8d6835bb0c650bed4c2ffcb15213c4f111b35f1
prereg_sha256: d5b68ccc310a42094f5e5cbfb7028871e8ebbe409a1cf2745a364c726ab3a435
verifier_sha256: fa1b9db62f077cf61c6b7147a3557230685a7cf28151cc563ad799e92e584f9e
command: python3 probes/P-H3-ONE-WORD-TWO-QUESTIONS-1/verify.py
```

## Local formal leg

```text
platform: Ubuntu 24.04.5 LTS
architecture: x86_64
python: 3.12.3
start_utc: 2026-12-31T11:11:36Z
finish_utc: 2026-12-31T11:11:37Z
exit_code: 0
stdout_sha256: fc74f9cf2c93f7aac8a71bac5f00df7078311369ddd7f363bd24ffd7cd036308
stdout_bytes: 302
stdout_lines: 5
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

## Required GitHub leg

```text
status: PASS
workflow_run_id: 52954375413
run_attempt: 1
job_id: 163951547218
job_url: https://github.com/mathorn1973/twist-j/actions/runs/52954375413/job/163951547218
event: pull_request
tested_head_commit: 83e8060f3e60e3abed00c2baa75073741f5d7e79
platform: GitHub-hosted runner image ubuntu-24.04-arm
architecture: aarch64
python: CPython 3.12.16
verifier_sha256: fa1b9db62f077cf61c6b7147a3557230685a7cf28151cc563ad799e92e584f9e
exit_code: 0
stdout_sha256: fc74f9cf2c93f7aac8a71bac5f00df7078311369ddd7f363bd24ffd7cd036308
stderr_bytes: 0
verdict: VERIFY PASS
```

The [x86_64 job](https://github.com/mathorn1973/twist-j/actions/runs/52954375413/job/163951546821)
printed the same two hashes in the same attempt. Both jobs and the aggregate
passed. Adding this record leaves PREREG.md, verify.py and EXPECTED.txt
unchanged.
