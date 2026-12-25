# C-POINT-READOUT-COHERENCE-BARRIER-N: point readout cannot detect a relative phase

**NON-CANONICAL. No scientific authority and no Canon status.**

This record was written on 2026-12-25, when the package was moved from issue
[#1418](https://github.com/mathorn1973/twist-j/issues/1418) into the repository. The
other files are unchanged originals. Where an original and this record differ, use this
record.

## Result

In a fixed finite or countable atomic configuration basis, take any protocol built from
monomial unitaries, diagonal filters, recorded feedback, common independent auxiliaries,
mixtures and discarding. Its record law depends only on the initial diagonal. The two
preparations with relative phase j and j^-1 can therefore not be told apart.

For the endpoint pair, every point-record estimator misses the work means
+/-sin(2pi/5)/2 by at least sin(2pi/5)/2 in the worst case. Any effective Hermitian
score with exactly those means has operator-norm distance at least 1/2 from all diagonal
scores. Two positive local loop Hamiltonians agree at every integer tick but give
opposite rates on the same supplied state, so integer ticks alone do not fix a
continuous generator.

Status in the source: candidate-T for the conditional proof, candidate-C for the audit.
Author review only (`REVIEW.md`).

## Limits

- The negative verdict holds only for a fixed atomic point basis with diagonal records.
  Other encodings, correlated codes, non-diagonal readings and non-atomic carriers are
  outside it.
- Non-detection allows a common coherent auxiliary. The statement that coherence cannot
  be generated needs all initial and appended states to be diagonal.
- The bounds are mathematical bounds on one active pair, not measured energies.
- The loop Hamiltonians are the identity at every integer tick. They are not
  realizations of U or of the Hamiltonian of #1413.
- The statements for arbitrary protocols and continuous time rest on the written proof,
  not on the finite audit.

## Corrections and reading notes

- The paragraph on the branch operator K_h in section 2 of `PROOF.md` applies to one
  fixed complete carrier that already contains every auxiliary. After a coherent ready
  state is inserted, the reduced source operator need not be a partial permutation. The
  author recorded this before the first run, in comment 1 of the issue and in item 2 of
  `REVIEW.md`; `PROOF.md` itself does not say it. The result does not depend on this
  paragraph: the preceding induction on diagonals proves it.
- The PROMO file says that the source IDs are in `PREREG.md`. They are in `RUN.md` (Git
  blobs), `RUN.json` (SHA-256) and comment 1 of the issue (both).
- Statements that this package has no branch, and that #1413, #1415 and #1417 are
  drafts, describe 2026-10-07. Those notes are now in main as
  `notes/C-ENDPOINT-GAUGE-HAMILTONIAN-SEAM-N`, `notes/C-ENDPOINT-NATIVE-PHASE-BRIDGE-N`
  and `notes/C-U-SYNCHRONIZATION-COHERENCE-DILATION-N`. They remain NON-CANONICAL.

## Public Canon v122

No row states this result and none conflicts with it. `U-POINT-SOURCE-SHARP-READOUT-NOGO`
[T] is a different and narrower class. `ACTIVE-ISOSPECTRAL-RECORD` [T] gives different
write probabilities for two preparations with equal populations; its coupling mixes
amplitudes and is not monomial, so it lies outside the class excluded here.
`QDD-INSTRUMENT-APPARATUS` is still [O].

## Used in main

- `notes/C-INTEGER-CYCLOTOMIC-PHASE-WORK-CONTACT-N/PROOF.md` (input; its `CONTRACT.md`
  pins the blob of this `PROOF.md`)
- `notes/C-PHYSICAL-READOUT-CLOSURE-SYNTHESIS-N/README.md`
- `notes/C-J-PHASE-ENERGY-COMPATIBILITY-N/PREREG.md`

## Files

| File | Source |
|---|---|
| `PREREG.md`, `PROOF.md`, `audit.py`, `REVIEW.md`, `RUN.md`, `RUN.json`, `RESULT.md`, `EXPECTED.txt`, `PROMO-C-POINT-READOUT-COHERENCE-BARRIER-N.md` | files of Git tree f73c9156, original names |
| `ISSUE-1418.md` | issue text and comments, copied on 2026-12-25 |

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

Sections 2 to 5 of the proof were followed line by line. The equality of diagonals was
recomputed for 300 random protocols with a coherent auxiliary in exact arithmetic, with
a separate program.

A second reader tried to refute every correction above and read the package again. No
false step was found in the proof. Both readers were assistants of one session, so this
was not an independent scientific review. That review is still missing.
