# P-PHOTON-LOCAL-QUADRATIC-SOURCE-1

## Equation and observations

Consider the conditional Born reading of Public Canon v119 on a periodic four-dimensional cubical lattice of lengths at least two. Write F=dA in Z5 for the curvature of links and w(f)=1+cos(2πf/5). Sum the product of the plaquette weights over links with normalized Haar measure. For a fixed plaquette p measure the two native ratios M_j=Z(jδ_p)/Z(0), j=1,2. The reference is the unshifted theory. Adding this local external 2-cochain preserves gauge invariance. Its coboundary on an incident 3-cell is nonzero. These measurements differ from the winding ratios of a globally closed twist. A finite free box is included for the fixed-plaquette bound whenever it contains a whole elementary cube at p.

Competitors use the same links, the same inserted source and the joint plaquette weight

    G_Q(f) = Σ_{k∈Z^P} exp(−(f+5k)^T Q (f+5k)),  Q=Q^T>0,

where P is the total number of plaquettes. Matrix entries may connect any pair of plaquettes. Allow any nonzero positive measure over such matrices, independent of the applied charge, with positive finite reference normalization. Each finite volume may choose its own measure. Mixtures of normalized ratios are included. In a mixture of raw partition functions the induced normalized measure is proportional to Z_Q(0) times the input measure.

The frozen claim is a volume-uniform, positive difference in the maximum norm of these two directly measured ratios. A single ratio can be fitted on every fixed carrier. A separate constructive result gives an exact realization of the native action at all five discrete arguments by a single scalar periodized Gaussian and three independent local center choices. No continuum source extension or latent-current density is tested here.

## Carrier and local weights

Let ζ=exp(2πi/5). Write M_j=Σ_r p_r ζ^(jr). In the Born dual expansion, n_p belongs to {−1,0,1}, each nonzero costs 1/2 and the link sum projects onto ∂n=0 mod 5. Hence Y=p_2+p_3=0. Sign symmetry gives p_1=p_4=X/2. For every native volume 0<X≤1/2. Indeed, delete p and let N₀ be the closed dual sum and N₁ the analogous sum with boundary +∂p. The sum for the opposite sign is equal. The total is N₀+N₁ and X=N₁/(N₀+N₁). N₁≤N₀ follows by inserting the unit plaquette character into the positive primary partition function with p removed, then taking its absolute value.

For the uniform lower bound delete the other five distinct faces of any one 3-cube incident to p from the system already missing p. These zero modes retain at least 2⁻⁵ N₀, since deleting their five primal factors w≤2 replaces each by its zeroth coefficient 1. Add the five-face complement of p in the oriented cube to every retained closed dual field. This injection costs exactly 2⁻⁵ and produces the prescribed boundary. Hence N₁≥2⁻¹⁰ N₀ and X≥1/1025.

There is a much larger lower bound on isotropic tori. The four oriented cubes C_i incident to p are distinct. Orient each boundary ε_i to be +1 at p and choose a private side face m_i of C_i lying in none of the other three. For instance, choosing one fixed longitudinal direction of p, its side face in the plane with the chosen transverse direction at the lower transverse address of its cube works. This construction remains valid at period two, where opposite parallel caps can coincide but their side faces remain distinct native cells.

For i=1,…,4 and σ=±1 consider n_p=n_{m_i}=0, prohibit n_e=σε_i(e) at each of the other four faces of C_i, and prohibit n_{m_j}=σε_j(m_j) for each j<i. Add σε_i. The image is an admissible ternary cycle. Its weight is at least 2⁻⁶ times the input weight. Its value at p gives σ and its first marker bearing the prescribed sign gives i. Thus all eight images are disjoint and each map is injective. On the isotropic torus every face has the same occupation X and a prescribed nonzero sign has mass X/2. The union bound puts the mass of each domain at ≥1−[4+(i−1)/2]X. Summing yields 32X≥4−19X, or X≥4/51.

On a rectangular torus average both readings over p chosen uniformly among the plaquettes of all six orientations. Average the above eight injections as inequalities, with uniformly relabeled and reflected coordinate directions, uniformly translated target, and with the same fixed marker convention on the abstract ordered axes. In each individual comparison the four markers are private. Under this choice each of the displayed single-face terms has uniform orientation and location: coordinate labels are assigned by uniform permutation and a uniform translation removes any offset. This counting uses no symmetry interchanging unequal physical lengths. It proves the identical 4/51 bound for the averaged X, while every individual orientation still has the 1/1025 bound.

## Lattice Gaussian inequality and observable gap

Poisson summation gives the Fourier coefficient of the centered action at m∈Z^P proportional to exp(−π²m^T Q⁻¹m/25), with character ζ^{m·f}. The native link sum selects the full-rank lattice K={m:∂m=0 mod5}. A signed elementary cube boundary supplies v∈K with v_p=1. The five local residue classes are K₀+r v where K₀={m∈K:m_p=0 mod5}, containing 5Z^P. An invertible linear change realizes the exponent as −π times squared Euclidean length. Thus the probabilities p_r of every competitor component are normalized Gaussian masses of translates L+r x; in particular p_{−r}=p_r.

Use the lattice Gaussian inequality of Oded Regev and Noah Stephens-Davidowitz, *An Inequality for Gaussians on Lattices*, SIAM J. Discrete Math. 31 (2017), [DOI](https://doi.org/10.1137/15M1052226). Its required special case has a short direct proof. Write ρ(U)=Σ_{u∈U}e^{−π|u|²} and h(U)=Σ_{u∈U}e^{−π|u|²/2}. Changing a pair of lattice points to its sum and difference gives

    ρ(L+x)² = Σ_{c∈L/2L} h(2L+c+2x) h(2L+c).

Sum and difference always have the same coset c, and the map from pairs is bijective under this condition. The same identity backwards gives Σ_c h(2L+c+2x)²=ρ(L+2x)ρ(L) and Σ_c h(2L+c)²=ρ(L)². Cauchy–Schwarz proves ρ(L+x)⁴≤ρ(L)³ρ(L+2x). Consequently p_1⁴≤p_0³ p_2. Hölder gives (∫p_1)⁴≤(∫p_2)(∫p_0)³ for any of the normalized mixing laws. This also permits averaging the orientation and position of p. Setting X=p_1+p_4 and Y=p_2+p_3 yields

    8Y(1−X−Y)³ ≥ X⁴.

In particular every comparator satisfies 8Y−4m³X+3m⁴≥0 by the tangent bound for x⁴ at m. The native values X≥m and Y=0 violate this linear test by at least m⁴. Thus the maximum error in X,Y is at least m⁴/(8+4m³). Inverting the finite Fourier transform on even pairs gives, for discrepancies in either X or Y, the upper bound (4/5)(|cos72°|+|cos144°|) max_j|ΔM_j|=(2/√5)max_j|ΔM_j|. At least one of the two actual ratios therefore differs by at least

    E(m)=(√5/2) m⁴/(8+4m³).

Use m=1/1025 for a fixed arbitrary orientation, and m=4/51 for an isotropic torus or the two orientation-averaged rectangular readings. In the latter case E(m)>0.00000528. The same uniform inequality holds at common subsequential limits of the local ratios; convergence or uniqueness of all Gibbs states is unnecessary. This establishes a microscopic observable difference under the specified action layer. It gives no lower bound for a long-wavelength mass or an infinite-volume global flux cost.

For either j alone the native ratio is in (0,1), by strict positivity of w at the five arguments and positive dual mass at ±1. With scalar Q=aI, as a→0 the discrete action approaches a constant after rescaling by Poisson summation, hence M_j→1. As a→∞, the nonzero coboundary of jδ_p makes it impossible to cancel the source by any link field; the finite link sum in the numerator tends to zero, while the denominator contains a flat field. Continuity covers every intermediate value. Orientation averaging preserves these endpoint limits. This proves minimality for this family of one-face increments.

## Exact discrete realization with random centers

Let g_a(r)=Σ_{h∈Z}exp[−a(r+5h)²] divided by Σ_{n∈Z} exp(−an²), and h_j(a)=Σ_r g_a(r)ζ^{jr}. Positivity of all h_j follows by one-dimensional Poisson summation. The desired normalized native weights w/5 have Fourier vector (1,1/2,0,0,1/2). Thus an independent single-face center η for the scalar g_a has a unique candidate law

    P_a(η=r) = [1+cos(2πr/5)/h₁(a)]/5.

It is nonnegative precisely for h₁(a)≥φ/2 with φ=(1+√5)/2. The first harmonic increases strictly from 0 to 1 as a runs from 0 to ∞. The endpoints follow from Poisson and the bare sum. For strict monotonicity put t=e^−a. The Jacobi triple product gives h₁ as the product over n≥1 of

    1−2(1−cos(2π/5)) t^(2n−1)/(1+t^(2n−1))².

All factors are positive and decrease strictly on 0<t<1, and the product is nonzero in the interior. This establishes a unique finite threshold a*. At that value P(0)=1/√5 and P(±1)=(1−1/√5)/2, while P(±2)=0. Fourier multiplication gives p*g_{a*}=w/5 exactly. Above the threshold all five offsets have positive weight. Independently drawing a center for each plaquette, summing raw weights and then normalizing yields the complete native link model for every discrete external source on every finite volume. A one- or two-point law cannot cancel a nonzero second Gaussian harmonic: no two fifth roots of unity are antipodal. This is a minimum for the single-face positive center representation at a fixed scalar width. Exact gauge centers dλ can be absorbed into the link summation and do not evade the centered exclusion. Arbitrary continuous backgrounds or real gauges are outside the discrete realization claim.

## Code, data and systematics

The accepted verifier is standard-library Python with deterministic rational arithmetic. It must check oriented boundaries, private markers and the lower constants on small actual periodic lattices, including side two and unequal sides. It independently sums all 5⁵ primary curvatures of a free elementary cube with a signed closure and compares to its ternary expansion. It bounds a six-dimensional, fully coupled positive quadratic control by exact dyadic truncation and a Gaussian tail. It checks the DFT, normalized three-point center probabilities, interval bracketing for exp(−a*) and the measurement gap. No Monte Carlo output or observational dataset enters any decision. The development results and earlier geometric probes were visible before pinning. The script audits finite identities; the written proof carries the uniform quantifiers.

## Failure threshold, action layer and decision

Any failed exact assertion, inconsistent direct cube ratio, nonprivate marker, false sign reconstruction, bracket failing to enclose the threshold, inadmissible mixture normalization, failure of the lattice proof, or failure of either architecture's byte replay blocks the indicated conclusion. No threshold may be changed after the pin. Compare with the unintegrated Wilson/Villain boundary and the finite closed-flux probes #2228 and #2260. These have different sources or comparator classes. The conditional L4 action, and the named finite L4-to-L6 Born readout with its explicitly prescribed measure, are assumptions. This probe supplies neither a canonical choice of this lift nor a decision of PHOTON-MASSLESS-PHASE.
