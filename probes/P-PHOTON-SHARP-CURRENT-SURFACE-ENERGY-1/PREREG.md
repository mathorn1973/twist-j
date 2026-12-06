# P-PHOTON-SHARP-CURRENT-SURFACE-ENERGY-1

## Equation and carrier

Work in the actual ternary Fourier expansion of the conditional four-dimensional Z5 Born action at zero background. An oriented plaquette has n_p in {−1,0,1}, a full field has weight 2^{−F} where F=|supp n|, and the exact gauge constraint is ∂n=0 modulo five. The integer current j=∂n/5 has edge values in {−1,0,1} and ∂j=0 over the integers. The universal bound covers finite support on the cubical Z⁴ lattice, finite free boxes and periodic rectangular four-tori with all side lengths at least two. On a periodic torus count the native oriented positive cells by base and direction; parallel cells between the same pair of sites at length two remain distinct.

Write N=|supp j|, b₂ for the number of current vertices of total degree two, and s for the total number of collinear incoming/outgoing pairs of current half-edges at a common vertex. The proposed bound and its sharp leading coefficient are

    4F ≥ 8N + b₂ + s,          F ≥ 2N.

The observed quantities are the occupied dual faces and the integer rather than reduced charged edges in the native configuration sum. The second part fixes the concrete maximally charged sector on every even four-torus below, obtains its minimum F and constructs at least 2^{V/8} distinct minimum states, where V is the number of vertices. These claims concern support energy and multiplicity. They do not assert typical defect percolation, finite-temperature confinement or a photon pole.

## Incidence proof and exact equality conditions

Six ternary signed incidences sum to ±5 only as five equal nonzero signs and one zero. Boundary stars in a free box can be padded by zeros. At any current vertex, two perpendicular outgoing half-edges impose opposite signs on the unique common plaquette. It must be zero, since a nonzero face incident to a charged edge always has to supply its current sign. Three outgoing edges are impossible: if there is an opposite collinear pair use the third edge, perpendicular to both; otherwise any of the three shares two distinct conflicting plaquettes. If a common face does not exist at a free boundary, its padded zero still consumes an incidence of that edge. The incoming statement follows by reversal. Thus u_v=out(v)=in(v)≤2, using integer current conservation. Unused vertices have u_v=0, and Σ_v u_v=N. The full microscopic local classification and its own global extension test are a separate [valence probe](https://github.com/mathorn1973/twist-j/issues/2276).

On each **occupied** plaquette p, let k_p count its charged boundary edges, and let t_p count its corners where both incident edges are charged. They all follow the same cyclic orientation wherever they are charged, since they see the sign of this particular nonzero n_p. No condition of full occupation of the four edges is needed. At most 2(4−k_p) corners are lost, hence t_p≥2k_p−4. The incidence count over occupied plaquettes only gives Σ_p k_p=5N. Every corner counted is a perpendicular incoming/outgoing pair at its vertex, and its two concrete half-edges specify the plaquette uniquely. Therefore

    10N−4F ≤ Σ_p t_p ≤ Σ_v (u_v²−s_v) = 2N−b₂−s.

In the last identity u_v²=2u_v−1_{u_v=1}. This proves the bound. More precisely its entire integer slack is the sum over occupied faces of t_p−2k_p+4 and the number of eligible perpendicular incoming/outgoing pairs which do not appear on an occupied face. Hence equality in the sharpened inequality holds exactly when every occupied face contains at least two charged edges, those two are opposite if there are exactly two, and every eligible perpendicular incoming/outgoing pair occurs on an occupied face. In addition b₂=s=0 is necessary and sufficient for leading equality once sharp equality holds.

## Sharp periodic current and minimum configurations

On any torus with all lengths even let σ(x)=(−1)^{x₀+x₁+x₂+x₃}. Fix the actual integer current

    j₀(x)=σ(x),   j₁(x)=−σ(x),   j₂(x)=j₃(x)=0.

It has N=2V, b₂=s=0. The two outgoing half-edges are collinear and point away along opposite rays, while the two incoming half-edges lie on the other axis. The older [FULL-MEASURE §12](../../notes/C-PHOTON-BCHI-DIRECT-BOUND-N/FULL-MEASURE.md) specifies a different current with perpendicular outgoing pairs, fixed 9V/2 occupied faces and at most 3^(L²) configurations on a cube. It does not characterize this sector.

Choose the standard increasing 2-cell orientation, so that contributions to the first coordinate of (i,k) are D_k n_ik and to the second are −D_i n_ik, with D_i f(x)=f(x)−f(x−e_i). Take

    n₀₁=σ,  n₀₂=σ·1_{x₂ odd},  n₁₂=−n₀₂,
    n₀₃=σ,  n₁₃=−σ,            n₂₃=0.

The contributions to component zero are 2σ, σ and 2σ. Those to component one are their negatives. The other two components vanish because the sign alternates on both longitudinal axes and the indicator depends only on x₂. Thus ∂n=5j and F=4V. Every configuration has N≤2V by the preceding degree bound. The coefficient two is achieved on every even torus and cannot be increased.

There is also an exact local description of the full minimum fibre in this fixed j. Let H count occupied 01 plaquettes, M the occupied mixed ones and T the occupied 23 plaquettes. Every occupied 01 contributes four charged incidences, every mixed plaquette two, and 23 none. Thus 10V=4H+2M and F=5V−H+T≥4V, with equality exactly at H=V,T=0. The charged signs force n₀₁=σ, and all occupied mixed faces are n₀k=σ, n₁k=−σ for k=2,3. Each charged edge must now miss precisely one out of its four mixed faces. Accordingly, for every base (x₀,x₁) and each i=0,1 the missing mixed faces form a perfect matching of the transverse 23-vertex torus. For each transverse bond k=2,3 denote its missing indicator by h_ik(x). Neutrality at that bond is exactly

    h₀k(x)+h₀k(x−e₀) = h₁k(x)+h₁k(x−e₁).

This follows by direct substitution in −D₀n₀k−D₁n₁k=0. Conversely two families of these matchings satisfying the displayed identities construct a ternary minimum field with precisely this current. No count of all such matching families is assumed.

To exhibit many solutions partition the transverse vertices into disjoint 2×2 blocks based at even 2 and 3 coordinates. There are L₂L₃/4 blocks. A block has two chosen perfect matchings, matching parallel to the 2- or the 3-axis along its internal edges. For each fixed transverse block choose any subset of the black unit squares, x₀+x₁ even, of the longitudinal torus. These L₀L₁/2 candidate squares are edge-disjoint and can share corners. Put u(x₀,x₁)=1 on a selected square's two forward-oriented 0-edges and v=1 on its two 1-edges. Zero elsewhere. For every longitudinal vertex the number of these selected horizontal edges incident to it equals the number of selected vertical edges, so u(x)+u(x−e₀)=v(x)+v(x−e₁). Use u on plane i=0 and v on i=1 to choose between the horizontal and vertical transverse matchings. A particular transverse bond has either the indicated bits as its two hole indicators, their complements, or both indicators identically zero, so the required equation holds at each bond. The physical hole pattern recovers the bits and the edge-disjoint square choices. The independent count is therefore at least 2^{V/8} in this **one** minimum fibre. The distinct positive cells at period two still give two distinct side matchings inside each chosen block.

For comparison, in the initial explicit ground field the boundaries of the 012 cubes with x₂ even and x₀+x₁ even are disjoint as sets of plaquettes. There are V/4. Adding σ(x) times any of these oriented cube boundaries changes the two 01 caps from nonzero to zero and all four previously empty side faces to ±1. It preserves the current and increases F by exactly two per chosen cube. It gives a second, independent lower bound on the unnormalized sector partition Q_j≥2^{−4V}(1+1/4)^{V/4}. Either this bound or the minimum multiplicity may be used alone; the two constructed subfamilies have not been declared disjoint from each other.

## Variational consequence and limits

For the explicitly introduced support functional E_h=F−hN, its exact minimum on an even torus is V min(0,4−2h). At h<2 only the empty field minimizes. At h>2 all minimizers necessarily have N=2V,F=4V, with at least the displayed exponential number in one known sector. At h=2 both the empty field and the saturated family minimize. This identity concerns the stated zero-temperature optimization in units of one occupied plaquette. The native statistical weight is 2^{-F}; no finite-temperature phase transition is inferred from varying h in this auxiliary functional.

## Code, systematic controls, failure threshold and action layer

The verifier uses native periodic incidence over the integers. It must check every ternary six-incidence star and every four-edge face mask. Directly reconstruct at least one nonextremal current with both charged and neutral edges on its faces, a straight degree-two passage, and fields with zero enhanced slack. Recompute charge, every vertex contribution and every face slack from the full arrays on 2⁴, 4⁴, an unequal even torus and a larger periodic carrier. Exhaust the independent bits on 2⁴, verify individual/combined choices on larger carriers, reconstruct their bits from actual face values, and verify the disjoint two-cost changes and their actual signed boundary. The proof gives the all-volume statement; the fixture audit is deterministic and is not a search over all thermodynamic configurations. Earlier examples and exploratory constructions were known before this separate immutable pin.

Any failed incidence identity, negative slack, collision in the bit encoding, incorrect sign or claimed equality, ineligible finite-volume carrier, nonzero stderr, or architecture discrepancy blocks the corresponding conclusion. No samples, fitted temperature or adjustable threshold enter a gate. The L4 action and its L4-to-L6 Born interpretation are conditional inputs of this finite native current calculation. It proposes no modification to Canon v119 or to the projected physical phase.
