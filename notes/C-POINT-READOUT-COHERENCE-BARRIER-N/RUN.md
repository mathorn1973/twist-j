# First exact audit

NON-CANONICAL. One scientific x86_64 execution only.
A. M. Thorn. SPDX-License-Identifier: Apache-2.0.

Public pre-execution receipt: issue #1418, comment 6047564236.
All three sources were public Git blobs and were read back in full before
execution. Their blob IDs match locally hashed source bytes.

- PREREG.md: d5c05cd2fd17e7bae01d470aebd8062e25faa3f0.
- PROOF.md: eb46e1c8d8b5c044c7bc456919a994de12bafe14.
- audit.py: 2f65fcb08a7607b4add47fe82467c1e0deafbbbc.

Command: `python -B audit.py`.
Start UTC: 2026-10-07T21:51:22.381694+00:00.
Platform: Linux, glibc 2.41; architecture x86_64.
Python: CPython 3.13.5, GCC 14.2.0.
Environment: PYTHONHASHSEED=0, LC_ALL=C, TZ=UTC,
PYTHONDONTWRITEBYTECODE=1.
Enforced subprocess timeout: 45 seconds.
Measured elapsed time: 14359 milliseconds (execution metadata only).
Exit: 0. Timeout: false. stderr: empty, 0 bytes.
stdout: 745 bytes, exactly EXPECTED.txt.
stdout SHA-256:
0e00d24b23c67d648cab2a966c1df0ace10b142c822aae8ccd0e0f903597839a.

No corrective run, predecessor execution or altered source. The executable
uses standard-library integers and Fraction, exact cyclotomic matrix
operations and no floating point or numerical exponential.

The finite audit checks 3840 five-point permutation/mask forms on 96000
matrix units, 384 four-point coherent-auxiliary records, 81 Hermitian
score witnesses, the two loop projectors and their quarter-tick powers,
work/detection signs and the sharp trace-gap witness. The code has eight
PASS summaries. Its last lines retain the native-physics boundary.

Universal arbitrary-depth, countable-history and continuous-group claims
rest on PROOF.md, not this finite execution. No independent reviewer,
second scientific architecture, public probe gate or native physical
bridge is claimed. The earlier successful main repository CI is authority
validation, not execution of this new notes audit.
