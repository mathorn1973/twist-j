# Finite audit run

2026-12-26 · NON-CANONICAL · candidate-C.

This is an informal audit of a written mathematical proof, not a formal
public probe. The mathematical targets and earlier output were known before
these runs. There is no public preregistration or two-architecture claim.
Owner: A. M. Thorn / Codex UNIT-DISTANCE-LOWER-20261226.

Environment: Linux x86_64, CPython 3.12.16.
Both commands exited 0, with empty stderr and status PASS.

From repository root, in ordinary Python mode (assertions enabled):

```sh
python3 notes/C-J-UNIT-DISTANCE-LOWER-N/verify.py
python3 notes/C-J-UNIT-DISTANCE-LOWER-N/review_verify.py
```

Compare each stdout byte for byte with its own expected JSON file. Different
representations produce different certificate schemas; their shared counts
and the complete 341 direction set agree. The second checker reads the CSV
beside its own script; it does not import the first checker.

| File | Bytes | SHA-256 |
|---|---:|---|
| `verify.py` | 8058 | `98b2e8e8a2247e56fe9a1ea05758f128956b8cf4fed8e28538149518b1ad14a0` |
| `EXPECTED.json` | 3730 | `52c8ea5342fdf95d5954e8715a7b49950b1d1cd6f62f849ef4e65f6e50c94afd` |
| `review_verify.py` | 5499 | `27535caca41156d04a2ab410bff78c22d055203d2c4b86cbca0247198268e278` |
| `REVIEW-EXPECTED.json` | 955 | `9a7fda599346ae788e4358563350bb6e99cad5c5ad91499cebe2eac9755982ee` |
| `DIRECTIONS341.csv` | 16678 | `9f9b043877e39d3a055ef76c741c29a3f5fcc0b7db12acfcb800960d913fa23f` |

The original construction covers the first m=0..4 split primes and checks
10*9^m distinct directions, relative norms, reversals and corner translations.
It directly enumerates U_D for D=1,2,5,11 and both small windows W(3,1),W(4,1).
The second program completely enumerates U_D also for D=31,121,341 via a
real-quadratic norm equation and checks all 810 CSV entries as a set.
It also completely enumerates relative norm 341, giving 160 numerators for
the algebraic-denominator example eta=20+5j+4j^3.

Shared outcomes: 810 rational-denominator directions at D=341;
edge lower bound 27614591539605; |W(3,1)|=301, |W(4,1)|=891, and 3140 edges.
No mathematical counterexample fired in these finite checks.
The misleading interpretation of the constant for an entire fixed field was
corrected by the written counterconstruction in PROOF section 7.2.

All large-window edge counts remain bounds, not exhaustive enumerations.
Prime distribution, asymptotics and scope are justified by the text.
Repository CI on a notes-only change does not run these scripts automatically;
its eventual success must not be described as a second scientific run.
