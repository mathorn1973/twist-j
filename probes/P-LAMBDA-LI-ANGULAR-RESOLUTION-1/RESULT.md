# Resolution required by finite models of the Li spectrum

**Status.** Conditional mathematical theorem at L6, proposed for review. All fixed checks passed and no falsifier fired. No Canon, registry or frontier row changes.

If RH holds, every finite Li prefix has a positive vector model on some permitted angular grid. Under RH its least denominator D_N grows at least as (π²/4−o(1))N²/log N. On an infinite sequence of grid changes the lower coefficient increases to 5π²/4. Also under RH, at one million coefficients a direct finite inequality gives D_N≥610,351,562,500. Grids of smaller permitted order fail even with arbitrarily chosen positive weights. If RH fails, positive models instead terminate at a finite prefix.

The restriction comes from the number of distinct low-angle nodes. Squaring a polynomial that removes the finitely many large-angle zero atoms leaves a strictly positive quadratic form of known rank, determined entirely by the prefix. The low-angle part of a proposed measure must supply at least that many distinct nodes. The Riemann–von Mangoldt zero count determines the cutoff that gives the stated bound. The bound at one million coefficients also uses the published explicit zero-count estimate cited in the preregistration. The models may use the invariant character.

Both Linux runs passed the exact rational controls for node ranks, including a cutoff atom, odd and even prefix lengths, and the explicit finite arithmetic. The theorem concerns the minimum resolution of separate finite models. The single-vector hypothesis in the Canon remains open.

Relation to LAMBDA-COCYCLE-ANGLES: under RH each finite prefix is realized on some admissible grid, with a vector that may change with the prefix. So under RH no finite prefix can refute the hypothesis through the test for a positive model on an admissible grid. This is weaker than one vector for all coefficients and does not change the row. The disclaimer in that row, that no general finite-profile nonfalsifiability or realization theorem is claimed, remains correct as a limit on what the row claims. [Proof](PREREG.md) · [Checks](RUN.md)
