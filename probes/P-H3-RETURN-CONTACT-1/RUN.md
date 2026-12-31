# First completed run of P-H3-RETURN-CONTACT-1

The pin was pushed and read back from the public probe branch before this run.
The run used a clean checkout of the pin commit, which held only PREREG.md and
verify.py in the probe directory. The tree stayed clean. It ran from the
repository root with LC_ALL=C, LANG=C, TZ=UTC, PYTHONDONTWRITEBYTECODE=1 and
PYTHONHASHSEED=0. It was the first execution of the gates of `verify.py`.

```text
pin_commit: dea5b5e88dd96c3e267ed18482b85f35c4973c79
pin_tree: 35c38fa272a14b1c85d5aa7efb32b557c8ec16a6
prereg_sha256: b8e163433c94c44ede9d808b1e6603145a1e4fb070ba14671ecf7420b8bb54ef
verifier_sha256: 3b064f726d05c7a0c235297301616204d3f342282e3af11dfc937ceee952cebf
command: python3 probes/P-H3-RETURN-CONTACT-1/verify.py
```

## Local formal leg

```text
platform: Ubuntu 24.04.5 LTS
architecture: x86_64
python: 3.12.3
start_utc: 2026-12-31T06:02:42Z
finish_utc: 2026-12-31T06:02:45Z
exit_code: 0
stdout_sha256: 4b42fa4cb19e1c9c2aff4f88c109a1e99bc05d70df5a24c42c479ff2f341e8b4
stdout_bytes: 582
stdout_lines: 12
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

## Required GitHub leg

```text
status: PASS
workflow_run_id: 52913567192
run_attempt: 1
job_id: 163816537302
job_url: https://github.com/mathorn1973/twist-j/actions/runs/52913567192/job/163816537302
event: pull_request
tested_head_commit: 754944839f4583868fb3560290219d49125d9377
platform: GitHub-hosted runner image ubuntu-24.04-arm
architecture: aarch64
python: CPython 3.12.16
verifier_sha256: 3b064f726d05c7a0c235297301616204d3f342282e3af11dfc937ceee952cebf
exit_code: 0
stdout_sha256: 4b42fa4cb19e1c9c2aff4f88c109a1e99bc05d70df5a24c42c479ff2f341e8b4
stderr_bytes: 0
verdict: VERIFY PASS
```

The [x86_64 job](https://github.com/mathorn1973/twist-j/actions/runs/52913567192/job/163816537529)
printed the same two hashes in the same attempt. Both jobs and the aggregate
passed. Adding this record leaves PREREG.md, verify.py and EXPECTED.txt
unchanged.
