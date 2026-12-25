# C-U-NATIVE-TWO-SLOT-EXCHANGE-N: exchange of two piston slots inside one checkpoint

**NON-CANONICAL. No scientific authority and no Canon status.**

This record was written on 2026-12-25, when the package was moved from issue
[#994](https://github.com/mathorn1973/twist-j/issues/994) into the repository. The other
files are unchanged originals. Where an original and this record differ, use this
record.

## Result

On the synchronized set z in {1,4} of one native checkpoint, the two piston pairs,
centred at (1,3,4,2), follow the exact law (u',v')=-S^e(u,v). S swaps the pairs, and
e=1 exactly when generator b is selected. After a synchronized step this happens when
two consecutive Thue-Morse clock bits differ, so the gaps between exchanges are one or
two steps.

With a fixed code of six labels, one native step moves any of five payloads, including
zero, into a receiver whose starting coordinates do not depend on the payload. The
package also proves that this is pure transport: the pair of messages never changes,
only its position.

Status in the source: candidate-T for the written proof, candidate-C for the finite
audits. Author review only.

## Limits

- The law holds only on the synchronized set. The initial transient and generator c are
  outside it.
- The slots are two coordinate pairs of one checkpoint, not two cells. Their physical
  separation is not established.
- No new packet and no permanent record arise. A packet sent to a blank slot returns at
  the next exchange.
- For a state assigned at counter 0 the first exchange depends on the chosen trace.
- The code is one choice. It is not derived or unique.

## Corrections and reading notes

- The normal form (1) and the invariant (11) of `PROOF.md` are not new laws. Section 1
  of `probes/P-U-NATIVE-MEMORY-EVENT-1/MEMORY-PROOF.md` already gives the complete
  synchronized step in the chart (z,V,r). With P=S^eta(u,v)=(P1,P2,P3,P4) one has
  V=(P1+P3,P2+P4,P3-P1,P4-P2), an invertible linear change of coordinates over F5. The
  package adds the reading at two fixed slots, the message code, the transfer witnesses
  and the explicit timing.
- The operator set {I,-I,S,-S} is the piston part of the group {I,-I,B,-B} in the row
  `FIRED-COMMUTATOR-NOGO` [T], declared in v15.
- `PROOF.md` says that a change between BLANK and PRESENT "may" need a different q. It
  always needs a change in q, r or the other slot. Otherwise z leaves {1,4} and the law
  does not apply. The test with an identical receiver and identical q and r therefore
  compares payload values only, not a present packet with an absent one.
- The PROMO file names `AUDIT.txt` and `CROSSCHECK.txt`. They are stored here as
  `EXPECTED-audit.txt` and `EXPECTED-crosscheck.txt`. The common summary is
  `COMMON.json`.
- `DETAILS.json` and the reference ZIP are not stored. `audit.py` writes `DETAILS.json`
  again with the recorded 1280140 bytes and SHA-256
  `4c106570501c91695f9ef29dbd84a218f282af1fc87370028bd310a4dad40558`.
- Issues #990 to #993 appear only in comparisons, which were not checked. Equations (1)
  to (11) do not depend on them. Comment 5655552618 is comment 1 in `ISSUE-994.md`.

## Public Canon v122

`U-NATIVE-INVARIANT-AND-NOWRITE` [T] contains the packet invariant in other coordinates
and excludes a permanent write after synchronization, which agrees with the transport
limit. `U-NATIVE-PASSIVE-LINEAR-OBSERVATION-HORIZON` [T], declared in v119, uses the
same step law. No row states the message code or the payload transfer. No conflict was
found.

## Used in main

- `probes/P-NATIVE-TWO-CELL-WORK-ADMISSION-1/PROOF.md` (input)
- `notes/C-U-RELATIVE-CONTACT-CHRONOLOGY-N/IMPLICATIONS.md`
- `probes/P-U-NATIVE-FIXED-READ-1/REVIEW.md`
- `notes/C-U-TRACE-CONTACT-CERTIFICATE-N/CONTACT.md`

## Files

| File | Source |
|---|---|
| `PROOF.md` | Git blob 7e369856 |
| `audit.py` | Git blob c9159984 |
| `crosscheck.py` | Git blob d9dcf8af |
| `PROMO-C-U-NATIVE-TWO-SLOT-EXCHANGE-N.md` | comment 3 of the issue, with a final newline added |
| `EXPECTED-audit.txt`, `EXPECTED-crosscheck.txt`, `COMMON.json` | replay of 2026-12-25; the hashes equal those recorded in the issue |
| `ISSUE-994.md` | issue text and comments, copied on 2026-12-25 |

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

Equations (1) to (11) and the timing argument were followed line by line. The full law
was recomputed on all 6250 synchronized states and both clock bits, and the five
transfers were recomputed literally, with a separate program.

A second reader tried to refute every correction above and read the package again. No
false step was found in the proof. Both readers were assistants of one session, so this
was not an independent scientific review. That review is still missing.
