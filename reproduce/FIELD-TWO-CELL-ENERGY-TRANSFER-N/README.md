# Exact two-cell neutral energy-transfer audit

Note for later Canon versions: the primary pins six source files at Canon v95.
On a later main this source check cannot pass, so the bridge now skips that
one check; every mathematical check still runs. On current main run
`python3 reproduce/FIELD-TWO-CELL-ENERGY-TRANSFER-N/verify.py` and compare the
output with EXPECTED.txt. The bridge hash in RUN.md and RUNNER.txt belongs to
the original bridge.

PUBLIC / NON-CANONICAL, L1. Reservation #1307; no Canon status is assigned.
The law, self-contained proof, preregistration and two independent exact
implementations are in `notes/C-FIELD-TWO-CELL-ENERGY-TRANSFER-N/`.
Preregistration was publicly pinned before scientific execution at
`9a6f128172c9efa37f77ca05e1861a9d6f241845`.

The bridge checks literal SHA-256 values for PREREG and both scientific
sources, then executes them in order. They share no scientific helper.
Primary checks its six public base source hashes; challenger reconstructs
from the frozen definitions. Both use only the Python standard library.

The audit checks the local certificates, complete 63-integer law and inverse,
all six substeps, resource exchange/access frames, full energy and actual
pointwise Gauss defects, exactly 6534 frozen states, occupied contacts,
destructive alternatives, source-to-receiver work and the matched disabled
control. Only the two prescribed preparations have a tested/proved exact
period five; universal support comes from PROOF, not from finite sampling.

EXPECTED.txt contains the five prospective ASCII/LF success lines declared
before execution, including the final LF. Agreement is an observed result
only after the unchanged runner confirms it and RUN.md records the receipt.

From the clean committed repository root:

```text
python3 tools/check_reproduce.py --base b8ba1a07ad776cdd8d878fe0a407e07312c0e263
```

The current runner owns environment, timeout, exit/stderr and exact-output
policy. The ordinary PR workflow must actually replay this reproduction on
both x86_64 and aarch64. There is no runtime network, external package or
private/archive import. This constructs one selected neutral exchange;
it establishes neither network propagation nor permanent recording.
