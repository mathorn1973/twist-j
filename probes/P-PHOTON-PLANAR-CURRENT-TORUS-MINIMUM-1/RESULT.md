# Periodic winding can lower the cost of a complete planar current

**Status.** Candidate theorem at L4, under review, for the finite-torus support identity proved in PREREG.md, under the stated cubical conventions. Section 6 of the sealed PREREG.md names layer L5; the statement concerns plaquette support, which is L4 in the Canon layer list, and no lift to L5 or L6 is claimed. Both independent Linux runs passed all eleven frozen fixtures. No registered falsifier fired. Normative registry or Canon status remains a separate fold decision.

On a four-torus with every period at least three, let R be a footprint in the horizontal base layer of area N, and prescribe the complete oriented current 5∂R. Write B for the smaller of |R| and N−|R|, p for the number of boundary edges, and τ for the number of tree components in the complement of the chosen smaller side. The minimum number of occupied ternary faces, over every winding sector, is

    5B + 3p + min(p−2τ, N−2B).

The extremal winding associated to the smaller side costs 5B+4p−2τ. Among the remaining sectors the minimum is N+3B+3p and is realized by a sheet covering the full central base with opposite signs on its two parts, plus three displaced copies of the smaller side with boundary walls. The two constructions have equal cost at N−2B=p−2τ. For equal halves the minimum is 5B+3p regardless of the choice of side. For the empty or full footprint the empty field is the unique zero-cost filling.

The independent cut computation enforces all winding sectors permitted by the fiber capacities and compares the zero-sector bound and the smallest nonzero-sector bound with actual four-dimensional signed chains. The formula for every footprint and every period at least three rests on the written proof. On the 7×5 base a 3×4 rectangle had zero-sector cost 116 and minimum 113. On the 4×7 base a 2×4 rectangle attained 88 through either mechanism. The two-hole fixture in a 12×8 base gave 256, with two distinct tree corrections. The dense equal-area fixture gave 237 even though one side's complement had twelve tree components. The two-run stdout agrees byte for byte. [Exact run record](RUN.md)

At fixed finite volume the exponent of the current-sector weight normalized by the zero-current sector as x→0⁺ is exactly this minimum, with multiplicity equal to the number of minimizers. Higher-support configurations enter at positive fugacity. Finite-fugacity free energy, an infinite-volume phase, and photon mass are outside the proved scope.
