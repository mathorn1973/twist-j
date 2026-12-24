# Run record

NON-CANONICAL / NO AUTHORITY. L1. Reservation #2163.

Frozen commit 69def223f0984db6b2a8d83d32bc13e7785ccbb6 was pushed and read back before executing either program. The earlier authority readback checked Public Canon v118 main ea68c81e46f42bc478adcdd36bd6ddfedbfe23c4, tag target and content ancestry, normative hashes and public release/workflow success. No tracked input was modified.

Frozen SHA-256:
- PREREG.md: f2b6de584acfc2c247b35dd3f8d603afa528577316de4a3d416dcf8b7ef95d93
- verify.py: efa5a769361b078f3561cf506e4a5ae79078c64d0386fa5e1d854f47b0ac46e9
- break.py: 1eb6c5bc18fa0936a956c9c42bb2390d931f475e36a0e83e3c2e33003bd1cc63

Commands from the pinned repository root, PYTHONHASHSEED=0:
- python3 -B notes/C-H3-READABILITY-ATLAS-N/verify.py
- python3 -B notes/C-H3-READABILITY-ATLAS-N/break.py

| Platform | Architecture | Python | Program | Exit | stdout bytes | stderr bytes |
|---|---|---|---|---:|---:|---:|
| Linux | x86_64 | 3.10.12 | verify.py | 0 | 53754 | 0 |
| Linux | x86_64 | 3.10.12 | break.py | 0 | 53754 | 0 |
| Linux | aarch64 | 3.11.2 | verify.py | 0 | 53754 | 0 |
| Linux | aarch64 | 3.11.2 | break.py | 0 | 53754 | 0 |

All four complete stdout outputs have 739 lines and SHA-256
462c8c111823469786d4b7762e5f02798c27ca05c4df9fc1863ef744eb26f10f.
Within each architecture cmp returned success. The aarch64 run checked the same
frozen source hashes and stdout digest in a clean detached checkout. ATLAS.tsv
contains the common stdout including its header. Both runs had empty stderr;
the pinned tracked files stayed unchanged.

These are two local architectural reproductions and different same-session
atlas algorithms. They are not the repository's formal hosted two-architecture
probe procedure, and not independent external confirmation. Status remains
candidate-C for finite computation and candidate-T only for the self-contained
general algebra in RESULT.md.

The final TSV column is empty for NONE and >3 rows; its trailing separator
is intentional. No output whitespace was normalized after execution.
