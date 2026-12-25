# C-HOMOGENEOUS-CAPTURE-FINITE-INTERFACE-N: storage record

**NON-CANONICAL. No scientific authority and no Canon status.**

This record was written on 2026-12-25, when the package was moved from issue
[#1741](https://github.com/mathorn1973/twist-j/issues/1741) into the repository. The
other files are unchanged originals. Where an original and this record differ, use this
record.

## Result

The package consists of three notes, `OPERATOR_EXTENSION.md`, `FINITE_PROTOCOL.md` and
`READER_INPUT_REVIEW.md`, and the original `README.md`. For the exact model of
`HOMOGENEOUS-CAPTURE-CURRENT-RECORD` they prove:

- 25 U_rec has coefficients in Z[zeta_20], and exactly the multiples of 25 clear the whole step;
- reduction modulo 5 of any such cleared step erases every token input away from the contact;
- a receiver that holds d_1, with the carrier at least L sites beyond it, keeps d_1 for L steps;
- explicit polynomial filters select the bound branch with a stated leakage;
- for a separate capture-time reader: common reader period ten, uniform piston ensembles under the native update and exact support counts of the kernel powers.

Status in the source: Analytical candidate at layer L1. AUTHORED_PROOF and SELF_REVIEWED
by the author. No program belongs to it.

## Limits

- The loss modulo 5 concerns uniform scalar clearings in the fixed coordinate basis.
  Weighted lattices, block-dependent normalization and added labels are not excluded.
- The filter effect E_L is a mathematical operation. It is not Q_full or Q_win, and the
  Canon bound 2/10^28 does not apply to it.
- Buffer protection keeps the receiver label for L steps only. It does not protect the
  binding of the pair and does not show that a capture took place.
- The conditional leakage bound is eps_*^2/p_acc, so a rare acceptance needs
  correspondingly smaller leakage.
- The filter is very long. With the stated degree formula, a bound of 1/100 on each of
  the two errors already needs n>=6396070 and m>=2302586. These degrees are sufficient,
  not proved minimal.
- No finite physical preparation, detector, certified acceptance weight, occurrence law
  or reset cycle is supplied.

## Corrections and reading notes

- `READER_INPUT_REVIEW.md` reviews an attached package, C-READER-CAPTURE-TIME-LAW-1.
  That package is not stored here or elsewhere in main. Statements about its files,
  hashes and run cannot be checked from this repository. They include 21 passed and 2
  falsified predictions and exit code 1. The derivations in sections 3 to 5 do not
  depend on it.
- The phrase "slightly wider" in section 1 of `FINITE_PROTOCOL.md` is imprecise. The
  pass band is |P|<=1/100 and the outer band is |P|<=1/12, which is 25/3 times wider.
  For the bound branch between these values nothing is guaranteed, as section 3 says.
- Line numbers of `canon/CANON.md` refer to commit 892a0b11 (Public Canon v105). In v122
  the section `HOMOGENEOUS-CAPTURE-CURRENT-RECORD` has the same text and starts at line
  34298, so its line numbers increase by 6887.
- The count of 26 live owners (24 O and 2 H) in `README.md` is that of v105. Public
  Canon v122 has 25 (23 O and 2 H). The package closes none of them.
- `README.md` describes the comparison proposal of #1739 as it stood on 2026-10-24. Its
  commit 5ce14091 has since been merged, and the seven claims proposed there are
  registered with status T in v122. They concern isolated components of the model. None
  of them states the denominator 25, the token loss or the buffer bound.
- The sentence that no explicit T, finite box or p_T is given for effect (11) is still
  true. The later notes C-FORWARD-ONLY-CAPTURE-FILTER-N, C-BOUND-PAIR-RESOLVENT-AUDIT-N
  and C-BOUND-PAIR-FINITE-TIME-N treat neighbouring finite questions with other sources
  or filters. Their weights must not be assigned to effect (11).
- The delivery status in `README.md` describes 2026-10-24, when the text existed
  publicly only in the issue. The local commit 42379d04 named in the issue is not in the
  public repository.

## Public Canon v122

The premise `HOMOGENEOUS-CAPTURE-CURRENT-RECORD` is [T], with the same text in v105 and
v122. No row states the denominator 25, the token loss or the buffer bound. The spectral
estimates used by the filter are taken from the Canon section. `QDD-INSTRUMENT-APPARATUS`
is still [O]. No conflict was found.

## Used in main

- `notes/C-FULL-RECORD-SCALE-LIFT-N/PROOF.md` (input)
- `notes/C-FINITE-PHASE-OCCUPIED-RECORD-N/RESOURCES.md` and `CONTACT.md` (input)
- `notes/C-FORWARD-ONLY-CAPTURE-FILTER-N/PROOF.md`

## Files

| File | Source |
|---|---|
| `OPERATOR_EXTENSION.md` | comment 1 of the issue |
| `FINITE_PROTOCOL.md` | comment 2 of the issue |
| `READER_INPUT_REVIEW.md` | comment 3 of the issue |
| `README.md`, `SOURCES.json` | comment 4 of the issue |
| `ISSUE-1741.md` | issue text and comments, copied on 2026-12-25 |

Where the issues give byte sizes, SHA-256 values or Git blob ids, the stored files match
them. `SHA256SUMS` lists every file except itself.

## What the storage checked

All three notes were followed line by line. The integrality of 25 U_rec, the token loss,
the buffer protection for L=1 to 4, the spectral margins and the reader tables were
recomputed with separate exact programs. The spectral estimates inherited from the Canon
section were taken as given.

A second reader tried to refute every correction above and read the package again. No
false step was found in the proof. Both readers were assistants of one session, so this
was not an independent scientific review. That review is still missing.
