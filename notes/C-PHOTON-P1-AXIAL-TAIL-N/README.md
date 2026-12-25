# C-PHOTON-P1-AXIAL-TAIL-N: finite-volume bounds for the axial defect trace

**NON-CANONICAL. No scientific authority and no Canon status.**

This record was written on 2026-12-25, when the package was moved from issue
[#1133](https://github.com/mathorn1973/twist-j/issues/1133) into the repository. The
other files are unchanged originals. Where an original and this record differ, use this
record.

## Result

For the fixed five-valued weight W on every even periodic L^4 torus with L>=4, the
positive transfer matrix gives a nonnegative sequence b_L(t), a positive mixture of
r^t+r^(L-t). From it the note proves

- the envelope 0 <= -D_L(t) <= 24a_L/[(t-1)t(t+1)] for the plane-summed defect trace;
- the signed moment identity -24a_L+24L b_L(L/2);
- the floor 2^(1-15L^4)/5^(3L^3) for L b_L(L/2) and for every nonzero axis coefficient.

The floor tends to zero with L.

Status in the source: candidate-T for the written finite-volume proof, candidate-C for
the audit. Author review only.

## Limits

- The bounds hold after the signed sum over the other three coordinates. They do not
  bound absolute values or full matrix kernels.
- Strict positivity at finite volume is not evidence for a positive limiting
  coefficient.
- The estimator L b_L(L/2) is not identified with the ordered continuum coefficient.
  Comment 3 of the issue reports a covariance family with L b_L(L/2)=1/3 for every even
  L and zero coefficient in the local limit.
- P1, P2, S1 and the massless phase stay open.

## Corrections and reading notes

- Two sources named in the text are not stored here and were not checked: #1134, the
  covariance family with zero local coefficient, and #1132, the bound a_L<=602/603. The
  second is optional, because a_L<=1 is enough. The control b_L(t)=delta/L shows the
  same difference and can be checked directly.
- Group 4 of the audit tests the Fourier support, one winding current for L=4, 6 and 8,
  and the arithmetic of the exponents. The eigenvalue bound (7.1) and the trace bound
  (7.3) rest on the written proof.
- The original `SHA256SUMS` named in the PROMO file was not recovered. The checksum file
  here was made during storage.

## Public Canon v122

No row contains the envelope, the midpoint identity or the floor.
`PHOTON-CONDITIONAL-VARIANCE-FLOOR` [T] concerns the same finite measure and states that
no positive P1 contrast is proved, which agrees with this note. `PHOTON-MASSLESS-PHASE`
is still [O].

## Used in main

- `notes/C-PHOTON-SLOW-MODE-SECTOR-MAZUR-N/PROOF.md` (input: sign bookkeeping and
  positivity of b_L)
- `notes/experiments/E-PHOTON-Z5-ORDERED-TESTS-1/PREREG.md`

## Files

| File | Source |
|---|---|
| `PROOF.md` | Git blob 5b17dd1c |
| `audit.py` | Git blob afbd28c3 |
| `RESULT.md` | Git blob c2e84d2d |
| `PROMO-C-PHOTON-P1-AXIAL-TAIL-N.md` | Git blob 265b6762 |
| `EXPECTED.txt` | replay of 2026-12-25; the hash equals the one recorded in the issue |
| `ISSUE-1133.md` | issue text and comments, copied on 2026-12-25 |

Where the issues give byte sizes, SHA-256 values or Git blob ids, the stored files match
them. `SHA256SUMS` lists every file except itself.

## Replay

The program uses only the standard library and writes no files.

```sh
PYTHONHASHSEED=0 LC_ALL=C.UTF-8 TZ=UTC python3 -I audit.py | cmp - EXPECTED.txt
```

On 2026-12-25 the unchanged program gave this output byte for byte on Linux x86_64 with
CPython 3.12.3 and 3.13.18. There is no run on a second architecture.

## What the storage checked

Sections 1 to 9 were followed line by line by two readers. The envelope, the tail bound,
the midpoint identity and the moment bound were recomputed with exact fractions on
random mixtures for even L up to 40. The Gibbs measure itself was not enumerated.

A second reader tried to refute every correction above and read the package again. No
false step was found in the proof. Both readers were assistants of one session, so this
was not an independent scientific review. That review is still missing.
