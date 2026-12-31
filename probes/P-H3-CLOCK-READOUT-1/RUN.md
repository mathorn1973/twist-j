# First completed run of P-H3-CLOCK-READOUT-1

The pin was pushed and read back from the public probe branch before this run.
The run used a clean checkout of the pin commit, which held only PREREG.md and
verify.py in the probe directory. The tree stayed clean. It ran from the
repository root with LC_ALL=C, LANG=C, TZ=UTC, PYTHONDONTWRITEBYTECODE=1 and
PYTHONHASHSEED=0. It was the first execution of the gates of `verify.py`.

```text
pin_commit: 12e4e4cea9f3e033f0c3598cb5145690393ce047
pin_tree: 16f5090f8052c373cf73bb4c17da82218e7331b1
prereg_sha256: f27a5f5d1adba4a03a5d9869051294ef316ca6e5ea9900a1d268d8a2265f9402
verifier_sha256: 07d70d0e375b3df42d0cf916ef6bc7c202338b2027fffb9f3613dd1b412cfac6
command: python3 probes/P-H3-CLOCK-READOUT-1/verify.py
```

## Local formal leg

```text
platform: Ubuntu 24.04.5 LTS
architecture: x86_64
python: 3.12.3
start_utc: 2026-12-31T06:02:42Z
finish_utc: 2026-12-31T06:02:46Z
exit_code: 0
stdout_sha256: 29750d4daa6b8e9ee30c16ecb2e9ef8a52463330120fd03d0f5ec3110aa4e0ba
stdout_bytes: 610
stdout_lines: 10
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

## Required GitHub leg

```text
status: PASS
workflow_run_id: 52913571485
run_attempt: 1
job_id: 163816551926
job_url: https://github.com/mathorn1973/twist-j/actions/runs/52913571485/job/163816551926
event: pull_request
tested_head_commit: 2d22cb4dd5a7ccc81b7376f4211b9951715ba426
platform: GitHub-hosted runner image ubuntu-24.04-arm
architecture: aarch64
python: CPython 3.12.16
verifier_sha256: 07d70d0e375b3df42d0cf916ef6bc7c202338b2027fffb9f3613dd1b412cfac6
exit_code: 0
stdout_sha256: 29750d4daa6b8e9ee30c16ecb2e9ef8a52463330120fd03d0f5ec3110aa4e0ba
stderr_bytes: 0
verdict: VERIFY PASS
```

The [x86_64 job](https://github.com/mathorn1973/twist-j/actions/runs/52913571485/job/163816552227)
printed the same two hashes in the same attempt. Both jobs and the aggregate
passed. Adding this record leaves PREREG.md, verify.py and EXPECTED.txt
unchanged.
