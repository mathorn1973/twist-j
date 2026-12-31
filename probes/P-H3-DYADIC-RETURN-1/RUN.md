# First completed run of P-H3-DYADIC-RETURN-1

The pin was pushed and read back from the public probe branch before this run.
The run used a clean checkout of the pin commit, which held only PREREG.md and
verify.py in the probe directory. The tree stayed clean. It ran from the
repository root with LC_ALL=C, LANG=C, TZ=UTC, PYTHONDONTWRITEBYTECODE=1 and
PYTHONHASHSEED=0. It was the first execution of the gates of `verify.py`.

```text
pin_commit: 7cf38b2ddbe81530bbc4dc51d0d95a6581aa1c37
pin_tree: 2a3e30794686882dc0cfb45b3fafbf0464d2a48d
prereg_sha256: 84fcb918a625d80791bd3805db9e3cf4099e2e56be19a552d18954561c4cbf6a
verifier_sha256: 415760cf81a9c620939c68121a6df538459e6a5c0c2bb31cbe2349c252cecced
command: python3 probes/P-H3-DYADIC-RETURN-1/verify.py
```

## Local formal leg

```text
platform: Ubuntu 24.04.5 LTS
architecture: x86_64
python: 3.12.3
start_utc: 2026-12-31T06:02:42Z
finish_utc: 2026-12-31T06:02:49Z
exit_code: 0
stdout_sha256: 9028b377e4b99a09911f8d39dca7eb481d6f2920710c6408c28da7ea13a1e516
stdout_bytes: 917
stdout_lines: 15
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

## Required GitHub leg

```text
status: PASS
workflow_run_id: 52913559721
run_attempt: 1
job_id: 163816512286
job_url: https://github.com/mathorn1973/twist-j/actions/runs/52913559721/job/163816512286
event: pull_request
tested_head_commit: 89bd429f53062fb1052c882ea22e0ea245e78e09
platform: GitHub-hosted runner image ubuntu-24.04-arm
architecture: aarch64
python: CPython 3.12.16
verifier_sha256: 415760cf81a9c620939c68121a6df538459e6a5c0c2bb31cbe2349c252cecced
exit_code: 0
stdout_sha256: 9028b377e4b99a09911f8d39dca7eb481d6f2920710c6408c28da7ea13a1e516
stderr_bytes: 0
verdict: VERIFY PASS
```

The [x86_64 job](https://github.com/mathorn1973/twist-j/actions/runs/52913559721/job/163816512606)
printed the same two hashes in the same attempt. Both jobs and the aggregate
passed. Adding this record leaves PREREG.md, verify.py and EXPECTED.txt
unchanged.
