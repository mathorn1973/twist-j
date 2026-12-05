# P-PHOTON-Z5-TORUS-TWIST-SHAPE-1

Public claim reservation #2205. Public Canon v119 is the comparison basis.

## Equation

Take the periodic cubical four-torus of side lengths L₀,L₁,L₂,L₃≥2 and write n=L₂. Each oriented link has a Z5 label and each ordinarily oriented plaquette has curvature f=dv modulo five. The partition function sums over every link configuration with weight ∏ₚ w(fₚ), where w(f)=1+cos(2πf/5). This differs from the five-vector in PHOTON-WINDOW-COORDINATES by a single factor common to all configurations at each plaquette; it cancels in every partition ratio here. Twist a unit on the entire stack of 01 plaquettes at x₀=x₁=0 over every x₂,x₃. Write R=Z_tw/Z, ΔF=−log R, A=L₀L₁, B=L₂L₃ and ρ=(3−√5)/8. The proposed finite-volume inequality is

    1−(1−ρᴮ)ᴬ ≤ R ≤ (1−ρᴬ)ᴮ.

The probe asks separately whether R→0 on sequences with Bρᴬ→∞ and R→1 on sequences with Aρᴮ→∞, with every side tending to infinity in both cases. This is a fixed-coupling question about one specified, unnormalized global observable.

## Code

The single standard-library Python verifier uses exact integers, fifth-root group arithmetic and the quadratic integer ring Z[θ], θ=(√5−1)/2. It freezes the three checks below. Each must succeed.

1. Compute the closed-background intersection matrix and mixed-character projection for full coordinate 2-tori, and exact shift and gauge identities on native 2×2×2×2 and 2×2×2×5 tori. These different side lengths test both ordinary and length-divisible-by-five seams.
2. Check the neutral cut spectra and nonzero charge deficits for cut sizes 1 through 6. Check a two-cut contraction with a joint spatial weight and a residual gauge action carrying actual phases, using four fixed choices of spatial weights and nine transfer lengths.
3. Check positive block minima and termwise twist relocation on a 2×2×2×2 native field by exact enumeration of a 125-element planar-link orbit in the quadratic ring, including the all-residual term and the sharpened prefactor one. This is a finite code audit of the stated general argument.

## Carrier and data

The theorem uses every periodic link, every spatial two-form background in the dual representation and both spatial and temporal centre sectors selected by the observable. No measured input, external dataset, extrapolation or random seed is part of the proof. Nearby public work studies Monte Carlo ladders on fixed cubes, the minimum support for prescribed currents, and odd transfer modes on reduced carriers. Those objects do not substitute for this complete torus partition function. Exploratory derivations and independently reviewed finite fixtures informed the candidate before this preregistration. The formal execution is confined to the pushed probe pin.

## Systematics

The unit twist must be paired with the dual 23 torus including lengths divisible by five. A constant plaquette background need not be a unit holonomy representative. The neutral trace and the charged trace use the same three spatial magnetic backgrounds and the same gauge multiplicities. Entrywise domination and positive-semidefinite operator order have separate roles. Monotonicity of matrix powers in operator order is not assumed. The lower bound uses the strictly positive primal weights, while the upper bound uses the sparse dual vector. Extremely anisotropic rectangular sequences qualify as van Hove sequences. The total twist cost is distinct from cost per volume.

The result gives no decision for bounded aspect ratios, the isotropic thermodynamic limit, Wilson loops, an apparatus observable or a massless photon. Existing empirical measurements and their equilibration criteria stay outside this probe.

## Failure threshold

Any incorrect inequality, illegal background transport, unsupported projection, wrong native incidence or character test, failed exact fixture, nonzero process exit, nonempty stderr or differing deterministic transcript is a failed gate. The limiting statements fail if either claimed rectangular sequence violates its conclusion or a specified sequence fails to be van Hove. A passed finite fixture alone cannot establish the all-size inequalities.

## Action layer

L6 finite-volume Euclidean measure conditional on the explicit L4 periodic link action frozen above. The rectangular limits concern this same measure. There is no cross-layer promotion, registry change or isotropic PHOTON-MASSLESS-PHASE decision.

## Dual proof of the upper bound


Use the finite-group character identity for each plaquette. Its weights, after one common harmless scaling, are k(0)=2, k(±1)=1 and k(±2)=0. Summing over primal links imposes zero boundary modulo five on the primal Fourier plaquette field. Cubical Hodge duality makes this a closed two-cochain on the dual torus. Every closed dual two-cochain has the form dv+H for a dual link cochain v and a fixed representative H of one of the 5^6 second-cohomology sectors. The preimage multiplicity is the number of closed dual one-cochains and is independent of H. The full inserted stack evaluates the dual 23 cochain on the closed dual 23 coordinate torus, so its character is exactly exp(±2πiH₂₃/5). The orientation sign is immaterial by charge reversal.

Use the 2 direction as transfer time. The three spatial axes are 0,1,3. Fix a representative of the three purely spatial background holonomies H₀₁,H₀₃,H₁₃ independent of time. They enter only the nonnegative spatial half-weight D(U)=sqrt[product of k over spatial plaquettes and that representative]. The three mixed holonomies can be placed at the final temporal layer as twists of the spatial links on one cut per spatial direction. Summing over temporal links gives the projector onto invariance under spatial site-gauge transformations. After cancellation of constant multiplicities the one-step operator in each spatial background is

    T = D K D,     K = ⊗_{spatial links} k(·−·).

The individual convolution K₁ has eigenvalues 2+2cos(2πr/5), maximum 4 and minimum κ=(3−√5)/2>0. K is positive definite, hence T is positive semidefinite even if a spatial weight vanishes. The gauge projector and the three centre actions commute with T. Summing over the three temporal holonomies in the denominator imposes the neutral centre character in all three directions. In the twisted numerator the 23 character selects charge q=+1 or −1 on the spatial 3-centre and zero on the other two. Thus the numerator and denominator are sums over the same three spatial holonomies of traces of Tⁿ restricted to the indicated gauge- and centre-invariant/charged spaces. In particular these traces are real nonnegative. Strict positivity of the original Z₁ follows also directly from w(f)>0 at every f.

## Parallel homologous cuts

For every z in the 3 direction let C_z contain the A spatial 3-links with x₃=z and all x₀,x₁. The shift S_z adds +1 simultaneously to all these links. Every spatial plaquette is unchanged. The difference of any two such cut shifts is a gradient of a site function that is constant across the 01 planes, so on gauge-invariant states all S_z act by the same centre character. The sets of links C_z are disjoint. Let K_C=K₁^{⊗A}. The full bare K factors into one K_C per cut and a remaining positive definite, entrywise nonnegative K_R on the links in directions 0,1.

On one cut, divide the A link labels into free simultaneous-shift orbits and choose a representative r per orbit. In the normalized basis of character q the reduced kernel is

    K_q(r,s) = Σ_{j=0}^4 exp(2πiqj/5) K_C(r,S^j s)

up to an irrelevant sign convention. All K_q are Hermitian positive definite and their eigenvalues lie in [κ^A,4^A]. For the neutral kernel K₀ the entries are nonnegative. On off-diagonals |K_q(r,s)|≤K₀(r,s). At a diagonal, the only nonzero summands have j=0,+1,−1 and weights 2^A,1,1, so that its magnitude is 2^A+2cos(2πq/5), always positive for A≥1. The neutral diagonal is 2^A+2. Thus for q=±1,

    |K_q| ≤ M := K₀−κ^A I     entry by entry,

because the true diagonal deficit 2−2cos(2π/5) exceeds κ^A. The same choice works for q=±2. The matrix M is nonnegative entry by entry and positive semidefinite. In the order of Hermitian quadratic forms,

    0 ≤ M ≤ (1−κ^A/4^A) K₀,

since K₀≤4^A I. It is important to use κ^A in M rather than the whole diagonal deficit: tensor multiplication of the next inequality needs positive semidefinite factors.

## Comparison through the gauge projection and the trace

Use the normalized orbit basis separately for every C_z. Physical gauge-invariant neutral states belong to the joint character (0,…,0); the centre-q ones all belong to (q,…,q). The two joint spaces have the same orbit labels. The diagonal D is identical there since each S_z preserves spatial plaquettes. In these coordinates the unprojected charged transfer A_q satisfies

    |A_q| ≤ U := D (M^{⊗L₃} ⊗ K_R) D                 entry by entry.

Write A₀ for the neutral transfer in the same coordinates. Positivity on each tensor factor gives the operator inequality

    0 ≤ U ≤ (1−κ^A/4^A)^{L₃} A₀.

The remaining gauge and neutral 0,1 centre projections form an average over a finite group of spatial-link translations. In the charged orbit basis each acts by the same permutation as in the neutral orbit basis, decorated with a unit phase. Thus their combined projectors satisfy |P_q|≤P₀ entry by entry. On the common neutral quotient U commutes with P₀. Indeed each residual group element is a link translation, the reduced neutral convolutions commute with translations, the identity subtracted in M commutes with them, and D is invariant under gauge and centre shifts. The same commuting statements apply to A₀,P₀ and A_q,P_q. This residual group average may have a kernel; averaging over the full finite group causes equal multiplicities in both sectors.

For any positive integer n, entrywise positivity gives |A_qⁿ|≤Uⁿ entry by entry and hence tr(P_q A_qⁿ)≤tr(P₀ Uⁿ). Restricting the operator inequality to the range of P₀ gives ordered nonnegative eigenvalues, so their nth-power sums satisfy

    tr(P_q A_qⁿ) ≤ (1−κ^A/4^A)^{nL₃} tr(P₀ A₀ⁿ).

There is no claim that taking nth powers preserves operator order. Only the eigenvalue order and hence the trace inequality are used here. Summing the inequality over all fixed spatial magnetic backgrounds establishes the upper bound, including configurations from all spatial holonomy sectors.



## Primal proof of the lower bound

Partition all 01 plaquettes into A translated copies of the twist stack, indexed by their 01 coordinates x. The factor at copy x, under a common shift d in Z5, is

    Fₓ(d)=∏_{x₂,x₃} w(f₀₁(x,x₂,x₃)+d).

Define mₓ=min_d Fₓ(d) and Gₓ(d)=Fₓ(d)−mₓ. All quantities are nonnegative and mₓ≥ρᴮ Fₓ(d) for every d, by the minimum and maximum of w. Fully expand the product over x choosing either mₓ or Gₓ. The other plaquette orientations are untouched.

Every expanded term containing at least one mₓ has the same summed value in the twisted and untwisted partition functions. To see this, move the unit twist to that copy x by a periodic primal link change. Pick an oriented path on the xy dual graph from the marked source copy to x. It induces a planar link cochain whose curl is the difference of the two unit plaquettes, extended identically over the 23 coordinates. The link change is a bijection. Every other orientation of curvature is unchanged. For each translated stack the min factor is invariant under shared shifts and the residual factor follows exactly the shifted Fₓ. On the chosen copy the min ignores the inserted unit. This proves equality term by term, including intersections of several min factors.

Only the term containing residual factors on all A copies may differ. Its original untwisted integral is ≤(1−ρᴮ)ᴬ Z, since pointwise Gₓ≤(1−ρᴮ)Fₓ. Its twisted integral is nonnegative. Subtracting these two terms gives 1−R≤(1−ρᴮ)ᴬ, as claimed.

## Rectangular limits

Because 1−y≤exp(−y), one obtains R≤exp(−Bρᴬ) and 1−R≤exp(−Aρᴮ). For example put λ=−logρ, L₀=L₁=m and L₂=L₃=ceil(exp[(λ/2+ε)m²]) for any fixed ε>0. Here R tends to zero and ΔF diverges. Exchanging the length pairs yields R tending to one and ΔF tending to zero. Every side diverges in both sequences; the fraction of cells in a fixed-thickness boundary of the corresponding open rectangles tends to zero. Hence the unnormalized twist observable has no common limit across these unrestricted rectangular van Hove sequences. Direct comparison of the B shifted factors also gives R≥ρᴮ, and consequently 0≤ΔF/(AB)≤(−logρ)/A. This distinguishes the global observable from its bulk density.
