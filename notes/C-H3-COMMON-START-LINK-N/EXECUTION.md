# Execution contract before the joint source pin

NON-CANONICAL. NO AUTHORITY. L1. Claim #2143.

Both source implementations and every preregistration/clarification file are
included in one public joint pin before either program is executed. The
coordinator records that exact commit and connector readback in the issue.
No scientific code changes are admitted after that pin.

Each program runs from a clean checkout of the same immutable joint pin on
Linux x86_64 and Linux aarch64 with CPython3.12. Set PYTHONHASHSEED=0,
PYTHONDONTWRITEBYTECODE=1, LC_ALL=C and TZ=UTC. The repository-root commands are

```sh
python3 -B -u notes/C-H3-COMMON-START-LINK-N/verify.py
python3 -B -u notes/C-H3-COMMON-START-LINK-N/break.py
```

An outer launcher retains stdout and stderr separately, records the UTC
start/end, interpreter/OS/architecture, process exit, wall duration, byte counts
and SHA256, and applies an1800-second per-process ceiling. The ceiling concerns
only these unregistered incubation programs. It does not change any public
probe/reproduction runner, limit, expected bytes or formal release gate.
Timeout, nonzero exit, unexpected stderr, dirty source, or a source/output
custody disagreement is STOP and receives an explicit disposition.

Both implementations may run concurrently after the joint lock is released.
Every completed scientific run must exit0 with empty stderr. The two
architectures must return byte-identical stdout for each respective program.
The primary and alternate program outputs are separately preserved; their
literal field hashes, label decisions, accounts and exact witnesses are
compared at the scope fixed by PREREG and REPORTING. Measured runtime decimals
belong only in the run record and never in deterministic scientific stdout.

These architecture executions are reproduction of the same source, not
independent confirmation or Canon promotion. The separately authored checker
remains a helper of the same session. Ordinary repository CI is recorded
separately and is not described as running these unregistered note programs.
