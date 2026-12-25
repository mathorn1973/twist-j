# C-U-NATIVE-CARRY-WRITE-N: one-shot carry write by the unchanged native map

**NON-CANONICAL. No scientific authority and no Canon status.**

This record was written on 2026-12-25, when the package was moved from issue
[#987](https://github.com/mathorn1973/twist-j/issues/987) into the repository. The other
files are unchanged originals. Where an original and this record differ, use this
record.

## Result

The unchanged native map U acts on one checkpoint in F5^6. It starts from the five
prepared states E(a)=(0,0,0,0,a+1,0) with the clock prefix 011. After three steps
the piston reading W=(p1+p1p)^2 equals the unit carry floor((a+1)/5). From then on
W keeps its value under every later control word.

The package also gives identities for a bank of separately prepared cells. It shows
that waiting cannot reset the bit and that the carry is not an affine function of a.

There is no separate proof file. The proof is in `PROMO-C-U-NATIVE-CARRY-WRITE-N.md`.

Status in the source: candidate-T for the written proof, candidate-C for the finite
audit. Author review only.

## Limits

- The full ready state is needed, not only W=0. The control (0,1,0,0,a,0) has W=0 and
  gives the wrong output 4 at a=4.
- The start phase matters. Of the eight three-bit clock words only 011 and 110 give the
  right table with synchronized endpoints.
- All five outputs are right after two steps, but the protection against any later
  control word starts only after three.
- The endpoints for a=0 and a=1 coincide, and so do those for a=2 and a=3. The original
  digit is lost unless a separate copy is kept.
- Loading the source, supplying fresh receivers and timing them are extra data. U does
  not provide them, and no physical apparatus is shown.

## Corrections and reading notes

- Section 4 of the PROMO file says that "c actually fires at tick one". This means the
  step taken at counter n=1, the second step of the word a,c,e. Section 8 uses "after
  tick one" for the state after the first step. Generator c also fires twice for a=1,
  where the carry is 0, so the firing of c does not mark the carry.
- The PROMO file cites comments by number. Comment 5652485189 is comment 1 in
  `ISSUE-987.md`, and comment 5652509288 is the PROMO file itself.

## Public Canon v122

No row states the carry write. `U-NATIVE-INVARIANT-AND-NOWRITE` [T] covers the
retention part and excludes a permanent write after synchronization; the write here
happens before it. `KERNEL-Z6-SYNCHRONIZATION` [T] agrees with the merged endpoints.
`U-NATIVE-SOURCE-RECEIVER-RECORD` [T], declared in v95, proves another transient
write on the unchanged U, so this is not the only one known.

## Used in main

- `probes/P-U-TWO-TRACE-PORT-CONTACTS-1/PROOF.md` (input)
- `notes/C-U-TRACE-CONTACT-CERTIFICATE-N/BANK.md`
- `notes/C-U-CONTACT-RENEWAL-BOUNDARIES-N/COLLISIONS.md`

## Files

| File | Source |
|---|---|
| `PROMO-C-U-NATIVE-CARRY-WRITE-N.md` | comment 2 of the issue, with a final newline added |
| `audit.py` | code block in comment 1 of the issue |
| `EXPECTED.txt` | output block in comment 2 of the issue |
| `ISSUE-987.md` | issue text and comments, copied on 2026-12-25 |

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

The quotient table, both prefix formulas, the retention argument, the bank identity
and the reset boundary were followed line by line. The table and the formulas were
recomputed on all 15625 states with a separate program.

A second reader tried to refute every correction above and read the package again. No
false step was found in the proof. Both readers were assistants of one session, so this
was not an independent scientific review. That review is still missing.
