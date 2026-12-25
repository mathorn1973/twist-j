# C-U-NATIVE-JOINT-AUGMENTATION-N: three-tick controlled transfer and its centered factorization

**NON-CANONICAL. No scientific authority and no Canon status.**

This record was written on 2026-12-25, when the package was moved from issue
[#1001](https://github.com/mathorn1973/twist-j/issues/1001) into the repository. The
other files are unchanged originals. Where an original and this record differ, use this
record.

## Result

On the 625 preparations X(s,t,alpha,beta)=(t,alpha,-t-alpha-beta,beta,-s,s) at native
origin zero, the three-tick map U^3 is the word a,c,e. It acts as
(s,t,alpha,beta) -> (s,t+s,alpha,beta), in input and output charts that are fixed but
different.

In the free rational counting representation, the map with a blank receiver restricted
to the zero-sum space H is an isometry. It has three orthogonal sectors of weight 1/5,
1/5 and 3/5. For every source-independent receiver state and every effect 0<=D<=I on
the receiver alone, the induced effects on H are Pi diag(w) Pi with 0<=w_s<=1. The
sharp LOW projector would need the coefficient 5/4, so it is not reached.

Status in the source: candidate-T for the written proof, candidate-C for the finite
audits. Author review only.

## Limits

- U^3 equals the affine word F only on the trace-zero sheet at native origin zero, not
  on all 15625 checkpoints.
- The input and output charts differ. Repeating the rule is not a native repeated shot
  and not a reset.
- Rational combinations of preparations are vectors of a mathematical representation,
  not physical superpositions. The weights 1/5, 1/5 and 3/5 are ratios of norms, not
  probabilities.
- The exclusion covers this coupling, a source-independent receiver state and effects on
  the receiver alone. Joint operations and other encodings are outside it.
- The statement about a preserved local source amplitude is proved for pure receiver
  vectors only.

## Corrections and reading notes

- Section 4 of `PROOF.md` says that QDD LOW is the line Q*1. This holds only in the
  shifted chart A(v)=j*iota_B0(v), in which u_s corresponds to j^s. In the Canon chart
  iota_B0 the LOW line is Q*(-j^4). The charts differ by multiplication by j, which is
  an isometry, so no result changes. The same applies to section 2 of the PROMO file and
  to part B of the issue text.
- The equal summaries of the two programs do not confirm two items twice. Only
  `check.py` computes the invariant-ready dimension 1 and solves for the unique
  coefficients (5/4,0,0,0,0). `audit.py` contains the dimension as a fixed value and
  only checks that the given coefficients reproduce P0. The written proof covers both.
- `RUN.json`, `RUN.md` and the reference ZIP named in the text are not stored. The exact
  command lines of the first runs are not preserved. The issue text gives the options,
  times and output hashes.

## Public Canon v122

`J-SIMPLEX-TIGHT-FRAME-DILATION` [T] already contains the controlled addition and the
compressed tensors; the package adds the derivation from the six native coordinates and
the three-sector restriction. `U-POINT-SOURCE-SHARP-READOUT-NOGO` [T], declared in v86,
proves the same effect class for any five distinct native points and any finite
deterministic protocol, with diagonal reading of the endpoint. The package also allows
non-diagonal effects on the receiver and coherent or mixed receiver states. Neither
statement contains the other. `QDD-INSTRUMENT-APPARATUS` is still [O].

## Used in main

- `probes/P-U-NATIVE-FIXED-READ-1/PROOF.md` (input)
- `notes/C-U-RELATIVE-CONTACT-CHRONOLOGY-N/IMPLICATIONS.md`

## Files

| File | Source |
|---|---|
| `PROOF.md` | Git blob 157dab76 |
| `audit.py` | Git blob a83a9cff |
| `check.py` | Git blob 6f7fa5d9 |
| `PROMO-C-U-NATIVE-JOINT-AUGMENTATION-N.md` | comment 3 of the issue, with a final newline added |
| `EXPECTED-audit.txt`, `EXPECTED-check.txt`, `COMMON.json` | replay of 2026-12-25; the hashes equal those recorded in the issue |
| `ISSUE-1001.md` | issue text and comments, copied on 2026-12-25 |

Where the issues give byte sizes, SHA-256 values or Git blob ids, the stored files match
them. `SHA256SUMS` lists every file except itself.

## Replay

Copy the program into an empty directory, because some programs write summary files
there.

```sh
PYTHONHASHSEED=0 LC_ALL=C.UTF-8 TZ=UTC python3 -I audit.py > out.txt   # equals EXPECTED-audit.txt
PYTHONHASHSEED=0 LC_ALL=C.UTF-8 TZ=UTC python3 -I check.py > out.txt   # equals EXPECTED-check.txt
```

On 2026-12-25 the unchanged programs gave these outputs byte for byte on Linux x86_64
with CPython 3.12.3 and 3.13.18. There is no run on a second architecture.

## What the storage checked

Every derivation was followed. The affine word was recomputed on all 15625 states and
the equality with U^3 on all 3125 states of the trace-zero sheet, with a separate
program. The two sectors of weight 1/5, the invariant-ready theorem and the coefficient
5/4 were checked by hand.

A second reader tried to refute every correction above and read the package again. No
false step was found in the proof. Both readers were assistants of one session, so this
was not an independent scientific review. That review is still missing.
