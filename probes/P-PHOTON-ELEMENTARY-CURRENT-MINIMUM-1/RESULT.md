# Exactly 21 faces and one signed minimizer

**Status.** The proof survives the registered scope. The three exact finite premise audits passed on Linux aarch64 and x86_64. This is a candidate theorem for the elementary defect under review.

Fix an oriented elementary square $P$ and require its complete integer current $\partial n=5\partial P$. In the four-dimensional infinite cubical lattice with finite support, and on every periodic four-dimensional rectangle with each period at least three, the minimum number of occupied plaquettes is **21**. The unique minimizing signed field consists of $P$ and one five-face cup in each of the four signed transverse directions. Reversing the prescribed current reverses every sign. No additional charged edges are allowed in the optimisation.

The decisive lower bound is the combination of two counts. Integer projection requires five positive square faces at the same planar footprint. Except for $P$, none can help a boundary edge. Each of the four target edges needs four more helpers when $P$ helps it. Equality identifies every side wall and its opposite square. A winding sheet on a periodic torus costs at least 24 faces. The [complete proof](PREREG.md) also determines the minimum $5q-4$ and all $\binom{2d-4}{q-1}$ minimizers for charge $q$ on the finite-support $d$-dimensional lattice when $1\le q\le2d-3$.

This resolves the minimum left in the $[17,21]$ interval of `MONOPOLE-COST` at v119. Its upper witness was already known. The conclusion concerns one prescribed loop. The weight $2^{-21}$ of the unique minimum does not determine the full current-sector partition function or photon mass.

[RUN.md](RUN.md) records independent clean Linux runs with exit zero, empty stderr and identical 519-byte stdout. The checker verified all 341 cup fields on the dimension fixtures, all 626 possible oriented local stars on each of three tori, periodic winding lower bounds, sign reversals and the incomplete 17-face shell. No scientific falsifier fired. Normative registry or frontier changes belong to a separate fold.
