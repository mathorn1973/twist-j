# Exact local execution and custody

**NON-CANONICAL / NO AUTHORITY.** Candidate C-J-RELATION-TOWER-N.
Finite execution status: **candidate-C**. Written all-domain proofs are
**candidate-T**, separately stated in the proof files.

## Public pins and source custody

- Public comparison basis: `43831646f7fc4b099a17ddb2897046ac69d4339b`.
- Original contract: `c48a4efca2b040610a8b26a5134ad0e3eb850de8`.
- Blind opposition source freeze: `256fc5844371b1139f16181592a760dfb738caf1`.
- Separately authored primary source: `5cce03559615c601f2aaf93f781ec240533d6537`.
- Accepted public execution source: `bdcaeb841101ff5d1d6f5f8d3006885bfbb676ba`.
- Branch: `codex/j-relation-tower-20261130`.
- Original complete stdout preserved in `b3aa6470d26fd59afd9a48e79270cbf0bd325c5f`.

The contract was publicly published and read back byte for byte before the
accepted programs were authored. The opposition author did not read the
primary source before freezing break.py. Source handoffs were original Git
commits and integration preserved their ancestry with merge commits. Every
commit retains A. M. Thorn authorship and the named Agent trailer.

All three frozen files were then fetched as complete base64 responses from
GitHub at the execution-source commit, decoded and compared byte for byte to
the local files. Public readback and local remote-ref confirmation completed
at `2026-11-29T23:48:41Z`, before either scientific run. Public main was also
read back unchanged at the stated comparison basis before source publication.

| Frozen file | Bytes | SHA-256 |
|---|---:|---|
| PREREG.md | 15879 | `b14ea000267cd36b9801176e518a1947ca342b71e3907d37c7ff864a766346f3` |
| verify.py | 41943 | `e443ba7570270c0558577e0ccd880b6af29d20194cbadeac4ea7a48b69b3e620` |
| break.py | 36375 | `9ddadda338d208dfad5bb8f1f6498dfaa9956dfb2ed7f8dd493003377c92a80b` |

Only parsing, compilation of source text without execution/import, and static
review preceded the runs. A third same-session helper reviewed the norm
proofs, the four-correction realization and the opposition source. This is
separate authorship and internal opposition, not external independent review.

## Runtime and exact commands

Both programs ran once, in sequence, on Debian GNU/Linux 13, architecture
x86_64, CPython 3.12.14, with the Python standard library. Each started at the
accepted source commit from the repository root. The first worktree was clean;
the only new file before the second run was the first complete EXPECTED.txt.
The tracked tree and all three source hashes were checked before and after
each execution and stayed unchanged.

```text
LC_ALL=C
LANG=C
TZ=UTC
PYTHONHASHSEED=0
PYTHONDONTWRITEBYTECODE=1

python3 notes/C-J-RELATION-TOWER-N/verify.py
python3 notes/C-J-RELATION-TOWER-N/break.py
```

A standard-library subprocess wrapper enforced the frozen 600-second limit
per program and captured raw stdout and stderr separately. It did not import
or rewrite either scientific program. Durations below are measured execution
metadata, not mathematical quantities.

| Field | Primary | Opposition |
|---|---|---|
| Started UTC | `2026-11-29T23:49:12.050607+00:00` | `2026-11-29T23:49:24.868729+00:00` |
| Finished UTC | `2026-11-29T23:49:14.081974+00:00` | `2026-11-29T23:49:26.949787+00:00` |
| Elapsed seconds | `2.021232` | `2.069435` |
| Exit code | `0` | `0` |
| Ceiling seconds | `600` | `600` |
| Timed out | `False` | `False` |
| Frozen sources unchanged | `True` | `True` |
| Tracked tree unchanged | `True` | `True` |

## Complete stream custody

| Stream | Bytes | Lines | SHA-256 |
|---|---:|---:|---|
| EXPECTED.txt | 8910 | 97 | `2163f07e3891c2df30e8d86b750cacb15fc12593e5707eaa305069811f2a6b5e` |
| BREAK.txt | 5023 | 42 | `5c6b9b836be5277715c7f5b0d30738ebf43bd357f9f7a01229d09c72dd4f50a1` |
| Primary stderr | 0 | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Opposition stderr | 0 | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

Both scientific stdout files are complete, unedited first-run outputs. Both
stderr streams were empty. There was no timeout or hidden retry. The programs
reported all A-E parts complete, zero failures and zero undefined cases, and
each ended in its declared PASS marker with exit code zero.

Their layouts and low-level operation counts differ. The scientific comparison
is by frozen domains, fibre distributions, direct observations and the common
ordered witness digest, as detailed in RESULT.md. In particular both report
D3 digest `94683f4621f90d9c8ca94fafd6eeceba2ba31fe3debfd2f2f56678b7aab2350d`
under the preregistered ASCII encoding, and identical 124 input bit lengths.

No preregistered numerical condition, equation, bound, input domain or source
byte changed after the execution pin. The remaining commits record results,
proof clarification and handoff; they do not supply a new scientific run.

## Scope of the confirmation

This is two separately authored finite implementations executed on one actual
architecture. It is not a two-architecture scientific gate. Ordinary repository
CI checks this notes-only change but does not execute these programs. Passing
those jobs supplies repository conformance, not another scientific run.

The unbounded-delay theorem, sharp all-n precision threshold, all-time cycle
blindness and all-stage norm identity rest on their written proofs. The
finite outputs audit the frozen domains and implementations. No external
review, Canon promotion, physical realization or Collatz convergence follows
from this execution record.
