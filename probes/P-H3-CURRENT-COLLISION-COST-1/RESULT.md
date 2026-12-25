# Current and collision on one H3 orbit

**L1 · candidate T · NON-CANONICAL.** [Claim #2401](https://github.com/mathorn1973/twist-j/issues/2401)
and [frozen proof](PREREG.md). The first exact run passed. No frozen
falsifier fired.

The set of scalar head gains of a single C contact is exactly $5\mathbb Z$.
The input $(k+1,k-1)$ realizes $5k$ for every integer k. The least total
stock for nonzero scalar gain is eight. An active B by itself requires ten.

The sharp cost for both events on **one orbit is fourteen**. Below that
stock, one active B forces every word to cost at most three. This bound
propagates in both time directions and excludes nonzero C current
throughout the orbit. At fourteen the same tick can deliver five units
to a head and fire B1 there. All three prices count every rail of the
complete field. The argument allows either matching bit.

The [exact output](EXPECTED.txt) audits 390,625 ordered pairs, including
28,561 admissions, and 1,001 constructive gains. Among 1,300 nonzero
gap pairs with cost sum at most seven, 200 take B1 and 200 take B2.
All 24 field cases, their accounts and inverse checks passed. The
all-time exclusion and the unbounded image follow from the proof.
See the [run record](RUN.md) for the execution scope.

A zero scalar gain can accompany a word change. Neither a direction of
time nor a physical identification of a conserved charge follows.
No layer gate, dictionary or open status changes in this probe.
