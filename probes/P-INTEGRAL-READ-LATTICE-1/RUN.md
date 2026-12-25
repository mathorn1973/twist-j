# RUN P-INTEGRAL-READ-LATTICE-1

## Immutable pin

```text
pin_commit: 177210f529e6f3af7ec60ddd5dc7cf607d14d905
prereg_sha256: 0dbce67a20209a8a945bc9ea07878d7cd6460cade8289d286b4cac441b6edd14
prereg_bytes: 5290
prereg_blob: 3a3651e94fda9620953a55c63b622656f3615233
verifier_sha256: 2451f9dad563d3c439b6e2e32b1be401dbdb045ef87aa6e887933677b71bcaf9
verifier_bytes: 4354
verifier_blob: 8027751f254904cde93a48ba471266ae9dbef3d0
```

The pin was pushed to the public branch before the formal run. The run used a
fresh clone of that branch at the pin commit. `EXPECTED.txt`, `RUN.md` and
`RESULT.md` were absent there. An identical verifier had passed in incubation
before the pin, as `PREREG.md` states.

## Command

```text
LC_ALL=C LANG=C PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0 TZ=UTC \
  python3 probes/P-INTEGRAL-READ-LATTICE-1/verify.py
```

```text
command: python3 probes/P-INTEGRAL-READ-LATTICE-1/verify.py
```

## Local formal leg

```text
platform: Ubuntu 24.04.5 LTS
architecture: x86_64
python: Python 3.12.3
start_utc: 2026-12-25T02:09:26Z
finish_utc: 2026-12-25T02:09:26Z
deterministic_executions: 1
pre_status_bytes: 0
post_status_bytes: 0
exit_code: 0
stdout_sha256: 385160510688aef12413b2a88c11e3853c0c8cbf618f4b2401ed1693a8c1351d
stdout_bytes: 812
stdout_lines: 14
stderr_sha256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
stderr_bytes: 0
```

`EXPECTED.txt` is the exact stdout of this run.

## Required GitHub leg

```text
status: PASS
workflow_run_id: 51707755278
job_id: 159844256493
job_url: https://github.com/mathorn1973/twist-j/actions/runs/51707755278/job/159844256493
event: pull_request
tested_head_commit: d72de6f295edaa417a450bcae8af40b4e6fdee0e
checkout_merge_commit: 18fc74c09f19195bf397046e50860c3fd8ee6d2d
platform: GitHub-hosted runner image ubuntu-24.04-arm
architecture: aarch64
python: CPython 3.12.16
verifier_sha256: 2451f9dad563d3c439b6e2e32b1be401dbdb045ef87aa6e887933677b71bcaf9
stdout_sha256: 385160510688aef12413b2a88c11e3853c0c8cbf618f4b2401ed1693a8c1351d
verdict: VERIFY PASS
```

The x86_64 job 159844256090 of the same run also printed `VERIFY PASS` with the
same two hashes.

## Two-architecture gate

The local leg is x86_64 and the recorded GitHub leg is aarch64. Both outputs
equal `EXPECTED.txt` byte for byte, so the gate of `POLICY.md` section 4 is
satisfied. This section and the GitHub leg were added after the merge of pull
request 2393. The pinned files are unchanged.
