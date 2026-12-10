# Autonomous control handoff on the prepared H3 carrier

NON-CANONICAL, L1 only. No authority. Claim #2365.

A three-tick native return on 50 complete ready states changes the
control and acts on two independent material phases. With phases
modulo five the return sends (0,k,l) to (1,k+4,l+4) and (1,k,l)
to (0,k+2,l). One active reciprocal B pair changes the right
material schedule. Its horizontal additive transport occurs at
zero endpoint norm current. The prescribed Q28 family is separate
from the unequal-column Q47 preparation in #2364.

* [RESULT.md](RESULT.md) states the candidate-T analytical conclusions,
  candidate-C finite results, exact scope and remaining limits.
* [PREREG.md](PREREG.md) defines the stock, controller cuts, guards,
  comparison law and falsifiers. [PANEL-SCHEMA.md](PANEL-SCHEMA.md)
  fixes the independent-panel packet and current orientations.
* [PROOF-NATIVE.md](PROOF-NATIVE.md) derives the six-tick controller,
  material advances, native causal comparison, currents and alphabet
  obstruction. [PROOF-RELATIONS.md](PROOF-RELATIONS.md) derives the
  five ready cycles, incidence and elapsed paths.
* [SOURCES.md](SOURCES.md) gives the public basis and credits the two
  unchanged H3 kernels. [RUN.md](RUN.md) and
  [EXPECTED.txt](EXPECTED.txt) identify the formal local execution
  and exact expected stdout. Same-head public two-architecture
  evidence is tracked in the required PR checks.

From the repository root, run the pinned dispatcher in the repository's
deterministic environment:

    python3 probes/P-H3-AUTONOMOUS-CONTROL-HANDOFF-1/verify.py

The dispatcher compares full native and NO_B packets from primary.py
and break.py before producing compact output. The relations panel
uses the actual complete states for its incidence matrix, cycles and
elapsed paths. No external switching is inserted between ready cuts.
