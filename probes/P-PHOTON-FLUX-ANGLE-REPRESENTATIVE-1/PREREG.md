# Five equal torus flux measurements with different continuous curvatures and harmonics

Reservation [#2316](https://github.com/mathorn1973/twist-j/issues/2316). Public Canon v119 at `25a055708bdc3342d6ccd387dbb29b7a02bdfdea` supplies the discrete gauge carrier. A single native action response in [#2305](https://github.com/mathorn1973/twist-j/pull/2305), the distributed covariance bound in [#2212](https://github.com/mathorn1973/twist-j/pull/2212), and the local Born versus Gaussian comparison at an intermediate angle in [#2274](https://github.com/mathorn1973/twist-j/pull/2274) have different targets. Here each experiment uses the same original Born action at zero source. We compare two genuine unit-amplitude lattice representatives of the same nonzero flux, including their slopes at all five native angles, their curvatures, and their first two true Fourier harmonics.

## Source and identifiable information

Take a rectangular four-dimensional periodic cubical lattice with labeled positive edges and plaquettes. Link angles are 2πA/5 for A taking Z₅ values. Use normalized independent link sums and w(u)=1+cos u. For an integer plaquette cochain D put

    R_D(φ) = Z_D(φ)/Z_0 = ⟨∏ₚ w(θₚ+φDₚ)/w(θₚ)⟩,
    θₚ = (2π/5)(dA)ₚ.

Expanding w gives the positive law of ternary plaquettes n with ∂n=0 mod 5, probability proportional to 2^(−|supp n|). Thus R_D(φ)=E exp(iφ⟨D,n⟩), a real even trigonometric polynomial with two-sided coefficients c_k=P(⟨D,n⟩=k). Let F_D=−log R_D wherever R_D is positive. Such neighborhoods always exist at the five native angles. Its curvature at zero, χ_D=F_D″(0), is Var⟨D,n⟩. In this probe it is the second derivative along the stated external source path. For B use the 01 plaquettes at x₀=x₁=0, one per choice of x₂,x₃. Write X=⟨B,n⟩ and M=L₂L₃.

The two measured ratios u=R_B(2π/5), v=R_B(4π/5) determine exactly the five signed residue probabilities (p_{−j}=p_j):

    p_j = [1+2u cos(2πj/5)+2v cos(4πj/5)]/5.

They are sums of true coefficients over all k≡j mod 5. They imply χ_B≥2p₁+8p₂, optimal among arbitrary symmetric integer laws with the same residue data, by supporting each class at its least absolute representative. On the actual standard stack every integer between −M and M occurs. Realize k by putting |k| complete parallel 01 sheets of its sign at different transverse sites and zero elsewhere. Each such finite field is admissible and has positive probability. Consequently the variance inequality is strict when M≥3. The discrete costs −log u and −log v, including their quotient when defined, are separately determined by the given data.

## Unit coboundaries preserve five values and five slopes

For now let all lengths be at least 3. Fix a positive 2-directed link e and let ηₑ equal 1 on it and 0 on all other links. Put B₊=B+dηₑ. Its six extra plaquettes contain axis 2, so none overlaps B. All coefficients of B₊ remain 0 or ±1. At φ_q=2πq/5 shifting the actual discrete link Aₑ by q exactly absorbs the coboundary. Hence R_{B₊}(φ_q)=R_B(φ_q) for all q. The dual integer variable on B₊ is X+5jₑ, where jₑ=(∂n)ₑ/5 is 0 or ±1 by the six incidences around e.

Reflect coordinate 2 across the midpoint of e and leave the other three coordinates fixed. This torus symmetry preserves the oriented B because it fixes axes 0,1 and permutes all transverse sites. It fixes the support of e and reverses its orientation. The original law of n is invariant, so E[jₑ f(X)]=0 for every f. Since jₑ is ternary the whole one-link comparison is exactly

    R_B(φ)−R_{B₊}(φ) = (1−cos 5φ) E[cos(φX) jₑ²].

The five values and all five first derivatives of R or F therefore agree. The curvatures differ by exactly 25P(jₑ≠0). A uniform positive lower bound for this probability on nondegenerate tori appears below. The same comparison holds with the negative coboundary. The representatives are unit-valued geometric sources; no reparametrization of the angle or alteration of the zero-field action is involved.

## A volume-scale difference for an explicit family

On isotropic L⁴ with L≥8 choose 2-directed links at all (8a,8b,8c,8d) with each index between 0 and floor(L/8)−1, giving m=floor(L/8)⁴ links. For every assignment sₑ=±1, set D=B+Σ sₑ dηₑ. The separate coboundaries have disjoint plaquette supports. They are discrete gauge shifts at every φ_q. For the slope comparison use that exp(iφ_q·5Σsₑ jₑ)=1. Each term E[jₑ exp(iφ_q X)] vanishes by its own reflection, which only needs to hold in the original zero-source law. This proves the equality of slopes even for assignments breaking every reflection. Similarly at zero angle,

    χ_D−χ_B = Var(5 Σₑ sₑ jₑ).

Here is a direct uniform positive lower bound for every choice of signs. At each chosen link use the adjoining positive 23 face P with that link as its lower 2-edge. Form a ternary atom n by taking P together with one displaced copy of P and four side faces in each of four directions +0,−0,+1,−1. More precisely one such five-face cup is P plus the boundary of a unit three-cube oriented to cancel P at its base. Its boundary is ∂P. The total atom has 21 distinct faces and boundary 5∂P. The selected link is on ∂P and no other marked link is. Thus this atom gives local pairing +5 or −5 with the signed sum of coboundaries. Its toroidal footprint fits a box of width three. The selected atom blocks share no edge and the closure constraints and product weights factor inside the blocks after fixing their exterior.

For a fixed exterior write p₀ for the probability of a completely empty given block, which can be zero. If it is positive, both signs of the full atom are allowed with individual conditional weight 2^(−21)p₀. Their two contributions to the local conditional variance of 5Σsₑjₑ total at least 50·2^(−21)p₀, regardless of the conditional mean and exterior offset. Conditional independence allows the variances to be added. Unconditionally E p₀ is the empty-block probability. In the primary representation that probability is the original partition with these 21 plaquette weights deleted divided by the full partition. Because 0<w≤2 at the native angles, E p₀≥2^(−21). Therefore

    χ_D−χ_B ≥ 50·2^(−42) floor(L/8)⁴.

The one-block argument also gives P(jₑ≠0)≥2^(1−42) on every rectangular torus whose side lengths are at least 3. For clarity about a partially covered edge, the lower bound uses the conditional variance of the scalar linear statistic and the ± atom pair, so an exterior contribution to jₑ need not vanish.

An area-scale choice keeps both sources in the same fixed-width neighborhood of the original stack. In the construction above retain only the links with x₀=x₁=0, so m=floor(L/8)². Their extra supports extend at most one lattice unit away in the two fixed normal directions. The same proof applies to any subset of the marks. Both sources have support of order L², but for every choice of signs they satisfy

    liminf_{L→∞} (χ_D−χ_B)/L² ≥ 50·2^(−42)/64 > 0.

Thus dividing by the area does not restore a common curvature, even for these sources in a slab of fixed thickness. No convergence of either individual curvature density is required.

The usual native upper bound χ_H≤ΣHₚ² for every real source H is short. Write E exp(s⟨H,n⟩) as a primary sum with imaginary angle shifts −isHₚ. The modulus identity |1+cos(u−ix)|=cosh x+cos u changes only the empty local Fourier coefficient from 1 to cosh x in its positive majorant. The moment generating function is thus at most ∏cosh(sHₚ). Differentiate the equal-normalization even sides at zero. It follows here that χ_B≤L² and χ_D≤L²+6m. In the full four-direction placement the curvature therefore has order L⁴ for every sign assignment. In the one-layer placement the curvature has order L² with the specified separated coefficient. Their native readings coincide with the ordinary stack for each L. This compares specified real source paths. It does not imply representative dependence of the quantized flux itself or establish the phase of the original system.

## A fixed intermediate angle and a measurable free-energy difference

The block comparison can also be made without differentiating. Let φ be fixed with φ∉(π/5)Z, for instance π/10. Every original and shifted positive-axis local weight on the finite angle alphabet is then strictly positive. Let w_min=(3−√5)/4, a=2^(−21), and

    t(φ)=min(2a,w_min^21/2)(1−cos 5φ),   b(φ)=−log(1−t(φ)/2²¹)>0.

For a marked 21-face block denote its complete mod-five link boundary by α. Its partial Fourier sum is K_b(α;φ)=Σ_{∂n_b=α} 2^(−|supp n_b|) exp(iφ⟨D,n_b⟩). This imposes a residue at every link touching the block, including its internal links. When α=0 the empty field and both signs of the atom are admitted. The pairing of D with the atom is ±5: the 01 stack contains none of its 23,02,03,12,13 faces, and no other marked link touches the atom's boundary. Allocate 2a from the empty field's unit weight to the ± atom pair, whose two individual weights are a. The selected sum is the nonnegative real 2a(1+cos 5φ). The triangle inequality on the remaining terms gives

    |K_b(α;φ)| ≤ K_b(α;0) − t(φ) 1_{α=0}.

For nonzero α this is the ordinary triangle inequality. For zero α the loss shown directly is 2a(1−cos 5φ), at least t(φ). All the majorizing coefficients are nonnegative.

To combine the estimates, first fix **all** plaquette coefficients outside the chosen blocks in the original unnormalized Fourier sum. Because the blocks share no links, the exterior specifies one whole boundary residue on each block independently, and the remaining zero-boundary constraints concern only the exterior. Drop the phase of this entire exterior and take the triangle inequality on the single sum over exterior fields. Replace the magnitudes of the block terms simultaneously by the positive bounds above. This constructs an upper bound without assigning probabilities to complex weights. Fourier inversion identifies this new, real sum exactly: in the untwisted primary partition integral each block factor F_b(A)=∏_{p∈b}w(θₚ) has link-character coefficients K_b(α;0). Subtracting a scalar t modifies only its coefficient at the trivial character α=0. Multiplying all the modified factors by the unshifted exterior weights and integrating all links imposes exactly the same exterior constraints and boundary matches as the majorant. Thus

    |R_D(φ)| ≤ ⟨ ∏_b (1−t(φ)/F_b(A)) ⟩_primary
             ≤ (1−t(φ)/2²¹)^m.

The first expression is in the ordinary positive link measure. F_b≥w_min²¹≥t(φ), so all modified factors are pointwise nonnegative, and F_b≤2²¹. The two-block exact coefficient check G05 below exercises the simultaneous scalar subtraction with a nonconstant exterior contraction.

For an independent lower bound on the original ratios let r(φ)=min(1, min_{k,ε=±1} w(2πk/5+εφ)/w(2πk/5))>0. Every individual R_D(φ) is at least r(φ)^(|supp D|) by positive primary integration. Therefore F_B(φ)≤C(φ)L², C(φ)=−log r(φ), whereas b(φ)m≤F_D(φ)≤C(φ)(L²+6m). In the explicit four-direction placement m=floor(L/8)⁴. In particular

    liminf_{L→∞} [F_D(φ)−F_B(φ)]/L⁴ ≥ b(φ)/8⁴ > 0.

An area-order comparison at that same fixed angle is possible with a collar of fixed width. Fix an integer K so that b(φ)K²/64>C(φ). Take only K of the coarse positions in each of the two normal directions and all floor(L/8) positions in each transverse direction. For L≥8K these are unit-valued representatives in a collar whose thickness does not grow with L, with m=K²floor(L/8)². The lower limit of their free-energy difference divided by L² is at least b(φ)K²/64−C(φ)>0. K can be very large. This fixed-angle result uses that chosen collar. The thinner one-layer decoration already has the strictly separated area-normalized curvature above. All of these constructions retain the same five discrete readings and slopes. The difference in free-energy densities need not imply a positive limiting difference between the two partition-function ratios themselves.

## Two native thin-torus comparisons of the true harmonics

Consider the actual labeled four-torus (L₀,L₁,L₂,L₃)=(2,2,1,n) for n=2 or 3. The transverse link e in the one-step direction is a labeled self-loop. All plaquettes involving direction 2 become differences of the spin A₂(x) at neighboring sites of the three-dimensional 2×2×n torus. The two other spatial-link terms in each of these plaquettes cancel. The remaining 01,03,13 plaquettes form the ordinary independent three-dimensional gauge factor, containing B. Thus the spin charge and X are independent. Replacing A₂(e) by A₂(e)+5φ/(2π) as an external offset acts only on its incident factors; variables being summed still take their original five values. Fourier transformation on that spin gives the integer charge ∂nₑ∈{−5,0,5}. Charge conjugation gives its two nonzero signs equal probabilities. Write p for their sum on the selected carrier. Then for the *same* real angle φ,

    R_{B+dηₑ}(φ) = R_B(φ)(1−p+p cos 5φ),
    c′_k=(1−p)c_k+(p/2)(c_{k−5}+c_{k+5}).

For n=2 the ordinary support is [−2,2]. Direct complete native counting gives

    p=133738/46948499,
    c₁=1298528/9933479,   c₂=56585/29800437.

Both true low harmonics are multiplied by 46814761/46948499, strictly between zero and one. For the spin calculation remove the common Z₅ spin and sum 5⁷ profiles. Every adjacent pair is joined by two distinct directed positive cells in period two. At φ=π/5, 4w of the shifted local angle takes the five values (5+√5,5−√5,0,5−√5,5+√5), up to a common reversal; ordinary 4w is (8,3+√5,3−√5,3−√5,3+√5). Squaring the appropriate factor accounts for the parallel return bond. Sum the complete spin action with and without the six-face perturbation and use p=(1−R_{dηₑ}(π/5))/2. The independent gauge count uses Hodge duality in three dimensions: cubical closed Fourier 2-chains mod 5 become flat dual 1-cochains. Every flat 1-cochain is a unique gradient of one pinned vertex field plus three cut holonomies. In each length-two direction a forward difference is d, its return difference h−d, with h the cut holonomy. Keep ternary residues only and count each zero face twice in the common integer scale. The holonomy in the third three-dimensional direction pairs with the full 01 stack, so in [−2,2] each class gives its actual unique integer coefficient. This last count reproduces the ordinary native calibration sector weights. The new result combines it with an independent local primary spin perturbation.

For n=3 the support reaches ±3. Both the empty configuration and complete parallel 01 sheets show c₁,c₂,c₃>0. In the positive spin Fourier ensemble a nonzero jₑ occurs. On the 2×2×3 spin lattice send five units from one vertex to its short-direction neighbor using the two distinct one-edge paths in that direction, two three-edge paths through the two neighbors in the long direction, and a third three-edge path through the other short direction. These five paths share no directed cell, their integer divergences are ±5 at the two endpoints, and all weights are positive. Also p<1 because the empty field is admissible. Consequently

    c′₁=(1−p)c₁,   c′₂=(1−p)c₂+(p/2)c₃,
    c′₂/c′₁ > c₂/c₁.

The ratio of the actual second to first harmonic can therefore differ despite equality of every native value and first derivative on the same lattice with the same underlying link law. The thin examples do not specify the low-harmonic ratio for an isotropic torus.

## Formal protocol

- **Action layer and carrier.** A. M. Thorn. L6, original discrete periodic Z₅ link and equivalent positive Fourier Born ensemble. Any heat-kernel fit or statistical measurement is outside these deterministic gates.
- **Code and inputs.** `verify.py` is Python standard library only. Exploration found the numbers for the thin carrier before the pin. The formal test contains a distinct native link-shift and complete-torus incidence implementation, separate exact quadratic-field spin and flat-cochain gauge integrations, and an integer witness for the second thin ratio. Run only from a clean readback of the immutable public pin.
- **G01.** For three nondegenerate rectangular/cubic tori, test actual native source shifts at all five q, reflection signs, no overlap of the stack and star, and the complete integer boundary and pairing of the 21-face witness. The uniform packing and conditional-variance steps are proven above.
- **G02.** Exhaust all normalized physical three-dimensional spin fields on the first thin torus and independently exhaust its gauge dual with all holonomies. Require the three displayed exact rational results.
- **G03.** Build every true Fourier coefficient of the decorated first thin carrier, verify all five grouped masses and signed first moments, and verify the exact curvature difference 25p and the common suppression of both low harmonics.
- **G04.** On the second thin carrier recompute a mod-five admissible five-path spin field, and the integer boundary and measured flux of one, two and three complete native sheets. These ensure the strict sign in the harmonic-ratio comparison.
- **G05.** After integrating each 21-face cap’s private constraints, exhaust 3⁵ signed sheets on a block with all five boundary residues. At π/5 verify the exact empty/paired deficit in the trivial residue. Couple two complete block boundary tables to a nonconstant exterior Fourier factor, compare simultaneous zero-mode subtractions with a fresh two-angle primary average in the fifth cyclotomic ring, and check the triangle majorant. This exercises the gluing algebra, while the four-dimensional packing is proved above.
- **Failure boundary and systematics.** A false exact equality, geometric collision, wrong source sign in a native readback, nonpositive supporting state or a nonzero gate exit fails the corresponding result. The accepted run requires empty stderr and byte-identical Linux aarch64/x86_64 output. The theorem concerns quantized measurements and their distinct continuous extensions. It gives neither a nonzero thermodynamic separation of normalized partition functions at a fixed angle nor a unique charge stiffness inferred from the five points.
