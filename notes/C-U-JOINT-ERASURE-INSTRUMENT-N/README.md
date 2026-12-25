# C-U-JOINT-ERASURE-INSTRUMENT-N: conditional phase-erasure instrument and the native boundary

**NON-CANONICAL. No scientific authority and no Canon status.**

This record was written on 2026-12-25, when the package was moved from issue
[#1002](https://github.com/mathorn1973/twist-j/issues/1002) into the repository. The
other files are unchanged originals. Where an original and this record differ, use this
record.

## Result

On the same 625 preparations as in C-U-NATIVE-JOINT-AUGMENTATION-N, the coordinate r
equals (-1)^(n-3)*s + rho_n at every native time n>=3, with rho_n independent of the
preparation. The five source labels therefore stay distinct at every time. Waiting,
followed by an effect on the receiver alone, never gives the sharp LOW projector.

If a phase measurement R_k of the source, a record of k, the receiver correction Z^k and
a final target measurement P_o are all added, the resulting algebraic instrument is
exactly rho -> P_o rho P_o on the zero-sum space H.

Status in the source: candidate-T for the written proof, candidate-C for the finite
audits. The instrument is conditional on added operations. Author review only.

## Limits

- The instrument is conditional. R_k, the record k, the correction Z^k and the
  measurement P_o are added operations, not consequences of U. P_o is an input, so the
  result is no evidence for selecting P_o.
- The statement for all times covers only the 625 preparations at native origin zero, a
  source-independent receiver state and effects on the receiver alone. Adaptive stopping
  and resets are outside it.
- The support obstruction 5 against 25 belongs to the chosen raw representation. It does
  not exclude other encodings or resources.
- Phase recovery is known prior art and is not claimed as new.
- Branch weights are algebraic. No outcome, sampling law or physical measurement is
  supplied.

## Corrections and reading notes

- Theorem 4 of `PROOF.md` reads the number five as the cost of recovery. At least five
  nonzero outcomes are needed for every rank-one family with sum I5, because I5 has rank
  5. The recovery condition adds only that all coordinate magnitudes are equal and that
  each coefficient is at most 1/5.
- The programs do not compute the minimum of five outcomes. They check that the diagonal
  compression has rank 5 and write minimum_rank_one_outcomes=5 as a fixed value. The
  entries eraser_coefficients, poststate and native_measurement in `COMMON.json` are
  fixed values too. The branch norms 1/5 and the post-state identity are tested by
  assertions, but native_measurement is only a label.
- Only `audit.py` computes the 625 norms from the vectors x=Bv. `crosscheck.py`
  evaluates the closed formulas (8), so it is not a second computation of these norms.
- In section 3, "pullbacks" means the operators defined by P0 B=B E_low and P1 B=B
  E_high. The quadratic form is B^*P0B=G E_low=11^T/20, in agreement with formula (8).
- `DETAILS.json` and the reference ZIP are not stored. `audit.py` writes `DETAILS.json`
  again with the recorded 149423 bytes and SHA-256
  `f4eb485b16bc010ec9b898579cd9b4de3ae45890cb3f4b2a7b179d6dd0aedd5f`.

## Public Canon v122

`U-STABLE-PAIRED-PORT-TRANSPORT` [T], declared in v91, gives the same sign rule for the
transported port on the whole stable sheet. `U-POINT-SOURCE-SHARP-READOUT-NOGO` [T]
extends the obstruction to any five distinct native points, with diagonal reading of the
endpoint. No row contains the conditional phase recovery. `QDD-INSTRUMENT-APPARATUS` is
still [O], and this package does not change that.

## Used in main

- `notes/C-QDD-UNINTERRUPTED-RECORD-N/README.md` (signed transport of r)
- `probes/P-QDD-UNINTERRUPTED-RECORD-1/PREREG.md`

## Files

| File | Source |
|---|---|
| `PROOF.md` | Git blob 765b62f5 |
| `audit.py` | Git blob 8a876f28 |
| `crosscheck.py` | Git blob 92fafc54 |
| `PROMO-C-U-JOINT-ERASURE-INSTRUMENT-N.md` | comment 3 of the issue, with a final newline added |
| `EXPECTED-audit.txt`, `EXPECTED-crosscheck.txt`, `COMMON.json` | replay of 2026-12-25; the hashes equal those recorded in the issue |
| `ISSUE-1002.md` | issue text and comments, copied on 2026-12-25 |

Where the issues give byte sizes, SHA-256 values or Git blob ids, the stored files match
them. `SHA256SUMS` lists every file except itself.

## Replay

Copy the program into an empty directory, because some programs write summary files
there.

```sh
PYTHONHASHSEED=0 LC_ALL=C.UTF-8 TZ=UTC python3 -I audit.py > out.txt   # equals EXPECTED-audit.txt
PYTHONHASHSEED=0 LC_ALL=C.UTF-8 TZ=UTC python3 -I crosscheck.py > out.txt   # equals EXPECTED-crosscheck.txt
```

On 2026-12-25 the unchanged programs gave these outputs byte for byte on Linux x86_64
with CPython 3.12.3 and 3.13.18. There is no run on a second architecture.

## What the storage checked

Theorems 1 to 5 were followed line by line. The law for r was recomputed for 600 native
ticks on all 625 preparations, and the erasure formula on random rational inputs, with a
separate program.

A second reader tried to refute every correction above and read the package again. No
false step was found in the proof. Both readers were assistants of one session, so this
was not an independent scientific review. That review is still missing.
