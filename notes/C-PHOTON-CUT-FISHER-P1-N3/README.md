# C-PHOTON-CUT-FISHER-P1-N3: one-cut Fisher lower bound for the sector signal

**NON-CANONICAL. No scientific authority and no Canon status.**

This record was written on 2026-12-25, when the package was moved from issue
[#1216](https://github.com/mathorn1973/twist-j/issues/1216) into the repository. The
other files are unchanged originals. Where an original and this record differ, use this
record.

## Result

In the finite thermal state of C-PHOTON-SLOW-MODE-SECTOR-MAZUR-N (#1208) the note proves
Gamma_L >= H_L, where H_L=sum_a p_a f_a^2 uses only the flux through one cut and one
winding residue. H_L is the Fisher information of the five residue probabilities under a
source on that cut. The note also proves H_L >= (4/5)(|C_1|^2+|C_2|^2) and
H_L >= |C_k|^2 for the two cut-character derivatives.

The proof was written for #1214 and reused unchanged by #1215 and #1216. The first two
audits gave no result: #1214 stopped at a wrong assertion in the program and #1215 ran
out of its 45 seconds. Their sources are in `failed-1214/` and `failed-1215/`. They are
kept as failed and must not be used as evidence. The audit of #1216 passed.

Status in the source: candidate-T for the written proof, candidate-C for the third audit
only. Author review only.

## Limits

- No positive lower bound on H_L or on a cut-twist derivative is proved for the model.
- The congruence of the cut flux modulo five gives no positivity. Explicit distributions
  have H=0 and positive flux variance.
- A uniform positive H_L does not imply a uniform positive |C_1|^2+|C_2|^2. Section 7 of
  `notes/C-PHOTON-PRIMAL-CUT-TWIST-SCORE-N/README.md` gives a synthetic counterexample.
- H_L is not identified with a conventional helicity modulus or a physical measurement.
- The distributions in the audit are synthetic. They are not samples of the model.

## Corrections and reading notes

- **Scope of the limit step.** Condition (22) in `PROOF.md`, item 5 in the body of
  `ISSUE-1214.md` and the closing chain in `ISSUE-1216.md` give a positive coefficient
  only for limits of the finite-volume Fourier values Delta_L(q_L) at a fixed nonzero
  limiting frequency. They do not settle the ordered local coefficient of S7.1 in
  `notes/C-PHOTON-POLE-S1-S7-N/S1-S7.md`. See the first correction in
  C-PHOTON-ALL-FREQUENCY-SECTOR-LOWER-N.
- **Damaged formulas.** The frozen original of `PROOF.md` lacks almost all backslashes,
  and some commands became control characters. For example, "oxed" stands for \boxed,
  "rac" for \frac, "ight" for \right, "ag" for \tag and "f1" for \bf1, the indicator
  symbol. The bytes equal the values recorded before the first run, so the damage did
  not arise in storage. The body of `ISSUE-1214.md` states the main results in readable
  form.
- The constant 4/5 is correct but not the best one in the repository. The candidate note
  C-PHOTON-BINARY-FIBER-SECTOR-CAP-N proves p_a<=1/4 for every nonzero residue and
  therefore H_L>=(8/5)(|C_1|^2+|C_2|^2).
- The audit does not test the source derivatives, although its last line says
  `twist_derivative_route=EXACT`. The Fisher identity (11) and C_k=Phi_k'(0) rest on the
  short written proof. The formula for |C_1|^2 and |C_2|^2 is entered directly; one
  reader rederived it by hand.
- The NONZERO_CHARACTER line is not a test, because the program enters the values of the
  character sum by hand. The audit in C-PHOTON-ALL-FREQUENCY-SECTOR-LOWER-N tests that
  identity.
- The Fourier part of the audit uses three control distributions, three fixed grid
  examples and ten basis vectors, one of which is zero. The "residue-weight pattern
  classes" of the plan are not defined. The five standard basis vectors are enough by
  linearity.

## Public Canon v122

No row contains Gamma_L >= H_L, the Fisher identity or the derivative bounds.
`PHOTON-CONDITIONAL-VARIANCE-FLOOR` [T] concerns the same finite measure but gives a
variance floor, not a floor for H_L. `PHOTON-MASSLESS-PHASE` is still [O].

## Used in main

- `notes/C-PHOTON-PRIMAL-CUT-TWIST-SCORE-N/README.md` (input; it names the blob of this
  `PROOF.md`)
- `notes/C-PHOTON-DISCRETE-DEFECT-CONTRAST-N/PROOF.md`
- `notes/C-PHOTON-BINARY-FIBER-SECTOR-CAP-N/PROOF.md`

## Files

| File | Source |
|---|---|
| `PROOF.md` | Git blob 0e7bb04f |
| `audit.py` | Git blob 7ac0d28d, the audit of #1216 |
| `EXPECTED.txt` | output block in comment 2 of #1216 |
| `failed-1214/audit.py` | Git blob cd722e41, failed |
| `failed-1215/audit.py` | Git blob c21841d0, no result |
| `ISSUE-1214.md`, `ISSUE-1215.md`, `ISSUE-1216.md` | issue text and comments, copied on 2026-12-25 |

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

Sections 2 to 7 were followed line by line. The synthetic grid was recomputed with a
separate program: 14175 distributions, 14013 strict cases and 30 zero cases. A replay of
`failed-1214/audit.py` stops at the same assertion as recorded. `failed-1215/audit.py`
was not run.

A second reader tried to refute every correction above and read the package again. No
false step was found in the proof. Both readers were assistants of one session, so this
was not an independent scientific review. That review is still missing.
