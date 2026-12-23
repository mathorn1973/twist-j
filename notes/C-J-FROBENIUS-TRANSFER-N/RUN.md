# Exact local execution record

NON-CANONICAL / NO AUTHORITY. Candidate C-J-FROBENIUS-TRANSFER-N.
Finite audit status: **candidate-C**. Written all-domain proofs remain **candidate-T**.
This records two separately authored implementations on one local architecture.
It is not a public two-architecture gate or independent external confirmation.

## Public pins and prerequisite readback

- Public comparison base: `43831646f7fc4b099a17ddb2897046ac69d4339b`.
- Original preregistration commit: `26487a13127f599d1b7becd82fb9fceaf7cdb6cc`.
- Accepted complete source pin: `c7361cebed567237ea6dd2d09c960b18230fc3b1`.
- Branch: `codex/j-frobenius-transfer-20261129`.
- Owner explicitly authorized the branch transfer and draft PR before publication.
- The original Git commits were published without rewriting their identity.
- PREREG.md was read back from its original public commit before the accepted source readback.
- PREREG.md and both programs were then read back from the accepted public source pin,
  decoded from the GitHub base64 responses, and compared byte for byte with the local sources.
- Public readback completed at `2026-11-29T22:37:26.539575+00:00`, before either execution.
- PREPARATION.md preserves the earlier blocked publication and local-preparation deviation.
  No earlier scientific execution is asserted.

| Frozen file | SHA-256 |
|---|---|
| PREREG.md | `e79334bee09e70acb17e522d8eb2e29d78f3e75d88df225bfeacdd5002ca35c6` |
| break.py | `99e52b154f4ff6f97608d38745cab057a835226a86060a13cc3f262af9455be7` |
| verify.py | `dddc6eeeafdd59c52d9ab9002dde653a16bf6b71999be5019d5803c204ff5f64` |

## Deterministic runtime

Platform: Debian GNU/Linux 13. Architecture: x86_64. Runtime: CPython 3.12.14.
Each program ran once, separately, from the repository root at the accepted pin.
The tracked tree and source hashes were checked before and after each execution.
The first execution started from a clean worktree; before the second, the only
new repository file was the first program's complete EXPECTED.txt.

```text
LC_ALL=C
LANG=C
TZ=UTC
PYTHONHASHSEED=0
PYTHONDONTWRITEBYTECODE=1
```

The exact scientific commands were:

```text
python3 notes/C-J-FROBENIUS-TRANSFER-N/verify.py
python3 notes/C-J-FROBENIUS-TRANSFER-N/break.py
```

A standard-library subprocess wrapper enforced the frozen 600-second ceiling
for each command and captured raw stdout and stderr separately. It did not
import, transform or replace the scientific programs. The durations below are
measured wall-clock execution metadata, not mathematical quantities.

| Field | Primary | Alternate |
|---|---|
| Started UTC | `2026-11-29T22:38:05.366989+00:00` | `2026-11-29T22:38:22.107535+00:00` |
| Finished UTC | `2026-11-29T22:38:10.307756+00:00` | `2026-11-29T22:38:27.650918+00:00` |
| Elapsed seconds | `4.927585` | `5.531855` |
| Exit code | `0` | `0` |
| Timeout ceiling seconds | `600` | `600` |
| Timed out | `False` | `False` |
| Sources unchanged | `True` | `True` |
| Tracked tree unchanged | `True` | `True` |

## Exact output custody

| Stream | Bytes | SHA-256 |
|---|---:|---|
| EXPECTED.txt | 2094 | `7149bad9dbe124d8f17bd12b1c323101df8bcb1766c46ddd8fc72a202d8ac263` |
| BREAK.txt | 8830 | `68a02408ccd0fd2fdfa2b278178015b92020575ccfcda5217e3fd39ca065a55f` |
| Primary stderr | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Alternate stderr | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

Both stderr streams were empty; no nonempty diagnostic stream is omitted.
EXPECTED.txt and BREAK.txt contain the complete raw stdout, including final
PASS markers. Their layouts and internal check counts differ by design.
Compare their scientific domains and results, not byte identity between them.

## Observed execution outcomes

The primary reports failures=0 and undefined_cases=0. The alternate reports
zero violations for every printed condition and no STOP_CASES or violation
examples. Both terminate with their declared PASS marker and exit code zero.
No timeout, source mutation, undefined exact division or stderr occurred.
No source, equation, finite domain, threshold or counterexample was changed
after the public execution pin. No scientific rerun was needed.

RESULT.md compares every frozen block and preserves the scope limits.
Passing repository CI jobs do not execute these notes programs, and must not
be counted as another scientific run. This evidence remains single-architecture.
