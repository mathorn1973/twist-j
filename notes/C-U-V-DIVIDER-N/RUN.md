# Reproducing C-U-V-DIVIDER-N

**NON-CANONICAL · L1 · candidate-C · 2026-12-13**

From the repository root with Python 3.12:

```sh
python -B notes/C-U-V-DIVIDER-N/audit.py
```

The note's script imports the public generator and step definitions at
their pinned hash. It does not call the formal probe's main function.
The [plan](PREREG.md) and [audit](audit.py) were committed and read back
before the two executions below.

| Item | Pin |
|---|---|
| Public base | `a760a5a1e9c886d65e831937baeff71cc4c5264f` |
| Note audit commit | `37389e4be113bcdfb106aa89cd9f2112ec62c33e` |
| PREREG.md SHA-256 | `a1458ba89eb46ed2374a960f4f5d18ffd0c96d7be432486b7208f2dd06792707` |
| audit.py SHA-256 | `dd7dcbe4447b73c1ce6b8152de8b04fb851bfafb534e52a97322eb275c1841bf` |
| Public arithmetic file SHA-256 | `61b84f7d6f9c02f74c2227b29ae43bd90c1253a8056ca2e0a1c4f37266797528` |
| Standard output SHA-256, LF | `47aebb97462d00a652a3cc9bf90f05cee2e283bd9d0336a7bba10e7161d8061e` |

For byte comparison both runs used the following command, setting LF
**before** the audit wrote its output. The script itself is unchanged.

```sh
python -B -c "import sys,runpy; sys.stdout.reconfigure(newline=chr(10)); runpy.run_path('notes/C-U-V-DIVIDER-N/audit.py',run_name='__main__')"
```

| System | Python | Exit | Output bytes | Error bytes |
|---|---|---:|---:|---:|
| Windows x86_64 | 3.12.14 | 0 | 292 | 0 |
| Linux aarch64 | 3.12.3 | 0 | 292 | 0 |

The byte streams have the same digest. These are reproductions of the
same source, outside the formal two-architecture probe protocol.

## What was counted

* All 15,625 six-register cells are available to the source and slot
  filters. Iterative deletion and forward reachability give exactly
  the same 20-state set. The remaining 80 each have one exit from
  the coarse set and one stay.
* Each auxiliary role has 20 sources, 2 driver choices and 2,500
  single-slot inputs. That is 100,000 directly checked transitions
  with inverses per role. All hidden coordinates are retained.
* For each fixed source and bit, each auxiliary update depends only on
  its own slot. Every nonzero contrast has 625 preimages. The audit
  checks that each contrast has a single output contrast, then combines
  all 16 input contrast pairs with their multiplicities. This covers
  250,000,000 joint inputs including the driver by factorization.
  Of these, 125,000,000 have initial ratio 1 or 4. The script never
  claims to have executed 250,000,000 full rounds separately.
* The connected and disconnected runs check every boundary from 0 to
  61. The [table](README.md#4-the-collision-and-its-control-candidate-c)
  gives the collision. The terminal line of a successful run is
  `PASS`.

## Review status

An independent one-machine recalculation was reported before this
audit. It identified the 20-state closure and checked the two
multipliers on nonzero contrasts. Its code and raw output are outside
this note. No blind confirmation or gate credit is assigned to it.
Only counts with an explicit iteration domain reproduced here are
used. A review should keep the scalar wire and the operation schedule
visible when testing any proposed native replacement.
