# Minimum support of a complete planar charge-five current on a four-torus

Owner A. M. Thorn. Public reservation [#2196](https://github.com/mathorn1973/twist-j/issues/2196). Basis Public Canon v119, main and tag at 25a055708bdc3342d6ccd387dbb29b7a02bdfdea. The tested statement is a candidate theorem on the finite cubical carrier.

## 1. Equation and falsifier

Let N=L₁L₂ be the number of plaquettes in a base two-torus in the first two coordinate directions of a rectangular four-torus with every period at least three. In a single transverse layer let R be any union of positively oriented base plaquettes, A its area, and p its number of boundary edges. For the entire prescribed integer source 5∂R, minimize the number of occupied plaquettes over all ternary two-chains n with ∂n=5∂R. Write B=min(A,N−A), take S to be the smaller of R and its complement (R when tied), and let τ be the number of tree components in the edge-adjacency graph of S's complement. The claim is that the minimum equals

    K = 5B + 3p + min(p−2τ, N−2B).

The extremal sector formula includes disconnected sources, sources with holes, winding source components, equal halves, the empty footprint and the full footprint. An admissible counterexample, an incorrect integer incidence or failure of any fixed comparison below falsifies the corresponding scope.

## 2. Code and acceptance

Run the accepted, self-contained Python standard-library verifier from the repository root:

    python3 probes/P-PHOTON-PLANAR-CURRENT-TORUS-MINIMUM-1/verify.py

It builds honest four-dimensional signed fields for two upper bounds, checks all original integer edge incidences, checks ternary coefficients, support and projected winding, and independently certifies both sector minima by integer network flows on the base. The maximum-flow lower bound uses unit variation on adjacent base cells and one unary penalty for each disagreement with each of two given thresholds. The only tuning numbers are an augmenting-path start capacity of one million and capacity 100000 for a forbidden choice. The finite energy of any admissible binary fixture assignment is at most 4N≤384, so the latter capacity suffices. The exact branch and both scientific file hashes must receive public readback before formal execution. Run on two Linux architectures with standard-library Python, exit zero, zero stderr and byte-identical stdout. The final stdout line of a successful run is “integer-cut-lower-and-four-dimensional-upper PASS”.

## 3. Carrier, fixtures and prior exposure

Use unit square, edge and four-torus cells with periodic coordinate indexing. Every site lies at integer coordinates. The complete current is fixed including its sign and zero on every other edge. Unit gauge coupling or a transfer-matrix model is unnecessary for this minimization. The candidate formula, noncompact tree lemma, elementary current, one 10×10 example, and preliminary unrelated linear-programming checks on 3×3 and 4×4 bases were already known before the reservation. A separate [elementary candidate #2194](https://github.com/mathorn1973/twist-j/pull/2194) covers the single plaquette. [#2195](https://github.com/mathorn1973/twist-j/issues/2195) covers the finite-support infinite lattice and supplies the zero-winding tree-component mechanism. The earlier published four-cup witness expressly left its minimality open. [Published construction](https://github.com/mathorn1973/twist-j/blob/canon-v119/notes/canon/PHOTON-BORN-CURRENT-OBSERVABLE-LEMMA.md#L365-L400)

The new formal suite freezes eleven fixtures in verify.py, all distinct from those preliminary LP checks. Coordinates start at zero. The first two periods precede the transverse periods.

| Fixture | Periods | Base footprint |
| --- | --- | --- |
| empty, whole | 5×4×3×4 | no base cell, all base cells, respectively |
| cyclic-band | 5×8×3×4 | columns 4 and 0 |
| seam | 5×5×4×3 | rows and columns each indexed by {4,0,1} |
| crossover | 4×7×3×4 | [0,2)×[0,4) |
| winding-wins | 7×5×3×4 | [0,3)×[0,4) |
| near-full | 8×7×4×3 | [0,7)×[0,6) |
| equal-halves | 6×5×3×4 | x+y even |
| tree-domino | 8×7×3×4 | [0,4)² without (1,1) and (2,1) |
| two-trees | 12×8×4×3 | [0,6)×[0,5) without (1,2) and (4,2) |
| islands | 5×6×3×4 | (0,0), (1,0), (3,2), (3,3), (0,4) |

## 4. Systematics and independent proof

Projection of horizontal faces to the two-torus commutes with the ordinary cubical boundary. Orient the source as 5∂S, using sign reversal if necessary. Then the difference of the summed projected field and 5S is a constant integer c because its boundary is zero. On each of the p prescribed edges, at most two helpful incidences come from horizontal faces. At least three are mixed faces. Each of these touches a single base edge in the original layer. This forces at least 3p mixed faces separately from the horizontal count.

**Nonzero projected winding.** Across fibers the number of occupied horizontal faces is at least B|5+c|+(N−B)|c|≥5B+(N−2B)|c|. Since c is an integer and B≤N/2, in every nonzero sector this yields at least 5B+(N−2B)+3p total. At c=−1 take +S and −Sᶜ simultaneously in the original layer. Disjoint bases give a ternary layer with boundary 2∂S. Add three displaced copies of S, one at each of three distinct signed transverse neighbors, attaching a curtain around each boundary so its net boundary is ∂S in the original layer. The resulting N+3B+3p faces attain the lower bound. Four distinct neighbor layers are available because both transverse periods are at least three.

**Zero projected winding.** In the original layer let D contain the exterior base cells where the horizontal coefficient is −1. At least 5B horizontal faces are needed above S and at least two above each member of D. Let H count edges from D to S, F edges from D to the rest of Sᶜ, and e internal edges of D. At most one helpful horizontal face comes from the S side of a boundary edge. The exterior side can help only on an H edge. Hence ≥4p−H mixed faces are needed on the boundary. On every F edge the adjacent horizontal coefficients differ by at least one, but the prescribed boundary there is zero. There must be ≥F further mixed faces; each can touch only one original-layer edge. Thus the support is at least

    5B+4p+2|D|−H+F = 5B+4p+2(e−|D|+F).

This uses 4|D|=2e+H+F. In a connected component of D with b cells there are at least b−1 internal edges. A negative correction requires a tree with no F edge. Such a component is an entire exterior tree component, and its correction is −2. The lower bound is 5B+4p−2τ. For attainment take one central S and four neighboring copies joined by boundary curtains. In one displaced copy also fill every exterior tree component, move that curtain to the enlarged boundary and put these same trees with negative sign in the original layer. Each tree of b squares has perimeter 2b+2, all formerly adjoining S. Different tree components share no edge. Each adds 2b occupied horizontal faces and saves 2b+2 mixed faces. This attains the stated zero-sector cost including periodic base components.

Minimizing over these two cases proves the formula. When A=N/2, every tree has at least four boundary edges, so p−2τ≥0 for either choice and K=5B+3p independent of that choice. For empty and full footprints K=0, with only the empty field attaining zero. For an embedded rectangle of widths 1≤w<L₁ and 1≤h<L₂ the exterior is connected and contains a full cyclic row. If that exterior is the smaller set, wh≥N/2 implies w,h≥2 and R has a four-cell cycle. Thus τ=0 for the relevant complement and p=2(w+h). Equality classification for a general footprint is not part of this probe.

**Independent finite lower certificates.** Let h(v) be the central horizontal coefficient, b(v)=5·1_S(v), and g(v)=b(v)−h(v). Occupied horizontal faces contribute at least Σ_v(|g−b|+|g+c|), by counting the central horizontal face and all others in the same fiber separately. The original-layer edge source additionally requires ≥Σ_{v∼w}|g(v)−g(w)| mixed faces, because the two horizontal incidences already contribute the oriented difference of h. No mixed plaquette helps a second original-layer edge. Split each absolute difference into binary threshold disagreements. At integer level t the variable is whether g(v)≥t; the admissible range is b−1≤g≤b+1. Relaxing threshold consistency across levels gives a lower bound. Compute the exact binary minima by s–t cuts and sum them. Enumerate all windings for which |b(v)+c| does not exceed the number of transverse sites at every v. The resulting integer bounds must certify both sector optima, with positive witnesses checked from actual plaquette and edge incidence independently. Complete analytic statements cover all sizes; this computation audits specific cases without numerical tolerances.

## 5. Frozen failure threshold

Every support comparison, winding check, complete-source equality, capacity condition and sector-minimum comparison must pass on all eleven registered fixtures. A single failure stops the positive conclusion. No tolerance, post-pin fixture substitution or excluded nonzero sector is allowed. Report falsifiers under the pinned protocol.

## 6. Action layer and physical scope

L5, fixed finite cubical gauge-character representation with its entire integer current prescribed. L6 identification of a photon phase and production decisions remain separate. Define Z_J(x) as the finite sum of x raised to the occupied support over fields with ∂n=5J and use the exact zero-current normalization Z₀(x). For J=∂R, Z_J(x)/Z₀(x)=g₀x^K(1+O(x)) as x tends to zero through positive values, where g₀ is the positive integer number of minimizers. This follows directly by expanding the two finite polynomials and using Z₀(0)=1. No universal prefactor, thermodynamic interchange, free energy at x=1/2, mass gap or normative Canon promotion is claimed.
