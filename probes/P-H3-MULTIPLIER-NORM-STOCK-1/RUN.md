# First completed run of P-H3-MULTIPLIER-NORM-STOCK-1

The pin was pushed and read back from the public probe branch before this run.
The run used a clean checkout of the pin commit, which held only PREREG.md and
verify.py in the probe directory. The tree stayed clean. It ran from the
repository root with LC_ALL=C, LANG=C, TZ=UTC, PYTHONDONTWRITEBYTECODE=1 and
PYTHONHASHSEED=0. It was the first execution of the gates of `verify.py`.

```text
pin_commit: c1aae939c29603f674c8176c06af8c150e56d22a
pin_tree: d70c3d3a39a76efa53770da9f379a6c36e306b20
prereg_sha256: 588afe4d30bea736ef93973cbe307ddca36bbb5582fe73ac0973d43311c1569f
verifier_sha256: a4d3d1b37bd00071791bc33578eeaeba70eed8b185f4f6bf538d1dd6b645f848
command: python3 probes/P-H3-MULTIPLIER-NORM-STOCK-1/verify.py
```

## Local formal leg

```text
platform: Ubuntu 24.04.5 LTS
architecture: x86_64
python: 3.12.3
start_utc: 2026-12-28T20:16:50Z
finish_utc: 2026-12-28T20:16:50Z
exit_code: 0
stdout_sha256: a91c0a6ba659fbb4f6e1d23e618218620d7b6c6e6e05a5b268fcb8c773b64391
stdout_bytes: 642
stdout_lines: 10
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

## Required GitHub leg

```text
status: PASS
workflow_run_id: 52377475214
run_attempt: 1
job_id: 162009101605
job_url: https://github.com/mathorn1973/twist-j/actions/runs/52377475214/job/162009101605
event: pull_request
tested_head_commit: e474093a3d1c0ec334537016a9e775b3dc48d6cd
platform: GitHub-hosted runner image ubuntu-24.04-arm
architecture: aarch64
python: CPython 3.12.16
verifier_sha256: a4d3d1b37bd00071791bc33578eeaeba70eed8b185f4f6bf538d1dd6b645f848
exit_code: 0
stdout_sha256: a91c0a6ba659fbb4f6e1d23e618218620d7b6c6e6e05a5b268fcb8c773b64391
stderr_bytes: 0
verdict: VERIFY PASS
```

The [x86_64 job](https://github.com/mathorn1973/twist-j/actions/runs/52377475214/job/162009101122)
printed the same two hashes in the same attempt. Both jobs and the aggregate
passed. Adding this record leaves PREREG.md, verify.py and EXPECTED.txt
unchanged.
