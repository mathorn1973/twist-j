# C-PHOTON-ALL-FREQUENCY-SECTOR-LOWER-N: sector lower bound at every nonzero axis frequency

**NON-CANONICAL. No scientific authority and no Canon status.**

This record was written on 2026-12-25, when the package was moved from issue
[#1213](https://github.com/mathorn1973/twist-j/issues/1213) into the repository. The
other files are unchanged originals. Where an original and this record differ, use this
record.

## Result

The note combines the positive cyclic mixture of C-PHOTON-P1-AXIAL-TAIL-N (#1133) with
the sector bound of C-PHOTON-SLOW-MODE-SECTOR-MAZUR-N (#1208). For every even L>=4 and
every allowed nonzero axis frequency it proves

    Delta_L(q) >= P_L = L b_L(L/2) >= Gamma_L = L^-2 sum_w p_w (E_w R_i)^2 >= 0.

No positive lower bound on Gamma_L is proved, and P1 stays open.

Status in the source: candidate-T for the written corollary, candidate-C for the audit.
Author review only.

## Limits

- The inequality is false in general at q=0, because Delta_L(0)=0.
- Gamma_L=0 would not disprove P1. The sector projection keeps only part of the
  covariance.
- A uniform positive bound on Gamma_L would not by itself give the ordered local
  coefficient (see the first correction).
- The finite matrix tests are algebraic controls, not equilibrium data for W.

## Corrections and reading notes

- **Scope of the limit step.** The step (12) to (13) in `PROOF.md` is correct for the
  profiles used in its section 4: limits of the finite-volume Fourier values
  Delta_L(q_L) with q_L converging to a fixed nonzero frequency. It does not reach the
  Fourier coefficient of the local infinite-volume state, the order fixed in S1.3 and
  S7.1 of `notes/C-PHOTON-POLE-S1-S7-N/S1-S7.md`. The scalar control b_L(t)=delta/L for
  1<=t<L has Delta_L(q)=P_L=delta at every nonzero allowed q, but b_L(t) tends to zero
  at each fixed t. A separate tail or equivalence estimate is still required for the
  local coefficient. The words "original selected measure and limit scope" must be read
  with this restriction.
- For the same reason, the statement in `RESULT.md` that the weighted-space error is not
  needed holds only for a coefficient defined as a limit of finite-volume Fourier
  values. For the ordered local coefficient, section 10 of
  `notes/C-PHOTON-SLOW-MODE-SECTOR-MAZUR-N/PROOF.md` remains in force.
- Comment 3 in `ISSUE-1213.md` says that "the desired phase requires" rough winding
  entropy. This is not proved. The condition (R3) to (R4) is necessary for a uniform
  positive Gamma_L, that is, for this route. It is not shown to be necessary for a
  positive P1 coefficient or for a massless phase.
- The last output line of the audit is a fixed text. In particular
  `one_sided_limit_transfer=VALID` was not tested by the program.
- The audit starts from the Hermitian electric matrix, so it does not test the sign
  between the raw and the Hermitian covariance. Group 1 of the audit in
  C-PHOTON-P1-AXIAL-TAIL-N tests it. The normalization check uses the test value
  kappa^2=3/2, not the model value.
- The number 45 in the SLOW_BAND line counts single modes with r>=1-1/L. They occur in
  30 of the 45 tested profiles.

## Public Canon v122

No row contains this chain. `PHOTON-CONDITIONAL-VARIANCE-FLOOR` [T] uses the same kind of
limit passage for Fourier profiles and excludes an identification with the Fourier
density of the local weak limit. `PHOTON-MASSLESS-PHASE` is still [O].

## Used in main

- `notes/C-PHOTON-PRIMAL-CUT-TWIST-SCORE-N/README.md` (input)
- `notes/C-PHOTON-DISCRETE-DEFECT-CONTRAST-N/PROOF.md`
- `notes/C-PHOTON-BINARY-FIBER-SECTOR-CAP-N/PROOF.md`

## Files

| File | Source |
|---|---|
| `PROOF.md` | Git blob 90e95d68 |
| `audit.py` | Git blob 122478c1 |
| `RESULT.md` | Git blob acf12638 |
| `EXPECTED.txt` | replay of 2026-12-25; the hash equals the one recorded in the issue |
| `ISSUE-1213.md` | issue text and comments, copied on 2026-12-25 |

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

Sections 1 to 6 and the entropy argument in comment 3 were followed line by line. The
midpoint inequality and the sector bound were recomputed on random positive block
transfer matrices with a separate program.

A second reader tried to refute every correction above and read the package again. No
false step was found in the proof. Both readers were assistants of one session, so this
was not an independent scientific review. That review is still missing.
