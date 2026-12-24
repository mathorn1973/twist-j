# Audit plan for C-U-V-DIVIDER-N

**NON-CANONICAL · L1 · no authority · [claim #2372](https://github.com/mathorn1973/twist-j/issues/2372)**

Owner A. M. Thorn / codex-u-v-divider-20261213. Public Canon v120,
`a760a5a1e9c886d65e831937baeff71cc4c5264f`. This is a result-exposed
analytical note. The circuit, an earlier smaller audit, the 31/61
example and an independent report of the larger domain were known
before this plan. It freezes the new repository audit only. No blind
test, new public probe, reopening of an old probe or status change.

## Fixed questions and exact tests

1. Use the five public generators with F_t selected by z+2t, where z
   is the full six-coordinate sum. Write x=(a,b,c,d,q,r), v=b+d,
   L=a-c-2(b-d), all in F5. Inside z=+/-1, v=+/-1, L=0, a=1+v,
   determine the greatest subset stable under both t. Expect 100
   candidates and 20 survivors with b=(1+v)/2, c=v-1, d=b-1.
   Require the survivors to equal the two-input reachability closure
   of (0,0,3,4,4,0). Count both exits and stays from the other 80.
2. Start each auxiliary slot at z=0, L nonzero. Before the shared
   step subtract 1 from both auxiliary q values and add old a to
   the first one. Apply F_t once per cell. Subtract the new x from
   each auxiliary cell. Require closure and multipliers -v*w and w
   on the two contrasts, w=2t-1, for every allowed x, each t and
   every auxiliary input. Require both whole-slot maps to be onto
   their codes with an exact inverse at fixed x,t. Check all nonzero
   contrast pairs by direct product of the proven per-slot maps.
   Distinguish nonzero transport from the calibrated binary reading.
3. Use the true popcount parity from n=0 and both auxiliary cells
   (1,0,0,0,4,0). Check every boundary through 61. The first source
   must recur at 31 and 61 with memory 1 then 0. Removing only the
   scalar addition must preserve the source and hold the memory.
   Opposite auxiliary bits must reverse the contrast ratio, without
   presuming that this intervention still restores the trace sheets.

## Reproduction contract

Use the named public step and generator definitions from
`probes/P-U-NATIVE-MEMORY-EVENT-1/verify.py`, SHA-256
`61b84f7d6f9c02f74c2227b29ae43bd90c1253a8056ca2e0a1c4f37266797528`.
Code version 1 is the accompanying `audit.py`, pinned before execution.
Python 3.12, standard library, no external input, sampling or floating
point. All maps and checks are over integers modulo five. A single
exception to an asserted identity, count or domain refutes the
corresponding assertion. A pin or execution failure stops the audit.
Shared code gives reproduction only. The scalar link, order of
operations and timing resources remain explicit assumptions.
