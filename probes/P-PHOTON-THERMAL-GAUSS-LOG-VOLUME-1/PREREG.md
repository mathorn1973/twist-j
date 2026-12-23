# When a thermal transfer state concentrates on the physical Gauss sector

Reservation [#2294](https://github.com/mathorn1973/twist-j/issues/2294). Public Canon v119 at activation 25a055708bdc3342d6ccd387dbb29b7a02bdfdea. The original conditional native Z5 gauge action is used, with no changes to its coupling. The following question compares an explicitly named auxiliary thermal ensemble with the gauge-projected physical one. Prior exploratory calculations examined a single-link profile and a thin two-site system. The new tests include a true 2³ spatial torus, independently integrated on the gauge group and summed on the electric bond cycle space.

## Carrier and question

Take three periodic spatial lengths L_i≥2, with every positive oriented cell retained including both parallel links on a two-site cycle. Let V=L₁L₂L₃. The full Hilbert space consists of functions of spatial Z5 links with normalized Haar inner product. Put w(s)=1+cos(2πs/5), W the product of spatial w factors and T=√W K √W, where K convolves independently by w on every spatial link. Its single-link Fourier multipliers are 1,1/2,0,0,1/2. T is positive semidefinite and commutes with local spatial gauge transformations. Let Π_ρ project to the character with charge ρ_x at each vertex. Only total charge zero occurs. Define

    Z_ρ(N)=Tr(Π_ρ T^N),    Z_full(N)=Tr(T^N),    N≥1,
    p₀=Z₀/Z_full,    ω_full=T^N/Z_full,
    ω_phys=Π₀T^N/Z₀,    D=# of vertices with ρ_x≠0 in ω_full.

The original gauge-integrated thermal partition function is Z₀, not Z_full. The latter explicitly omits the Gauss projection. Its charge measurement and its comparison to the physical state are the scope of the probe. Spatial harmonic electric center labels within Π₀ are different quantum numbers.

For nonzero character k∈{1,2}, let r_k be the maximal modulus of its conditional single temporal-link expectation over all six incident plaquette offsets. The exact audit below gives r₂<r₁<0.975. Write c=−log(r₁)/3. On every stated volume,

    (1+4 exp(−cN))^(−V) ≤ p₀ ≤ (1+2·4^(−N))^(−V/3),
    E_full D/V ≤ log(1+4 exp(1−cN)),
    ‖ω_full−ω_phys‖₁ = 2(1−p₀).

Thus local charges vanish in every fixed finite set along every sequence N→∞. For growing V, the full state tends to the physical state in trace norm when V exp(−c N)→0, in particular for N/log V→∞. Conversely p₀→0 and their trace distance tends to its maximum two when V·4^(−N)→∞, in particular when N/log V→0. Both statements can coexist with N→∞. Their crossover order is logarithmic in V. The two constants in front of log V provided by these bounds differ; no sharp critical coefficient or limiting profile is inferred. Ordinary vacuum excitations within the physical sector and confinement are separate questions.

## The upper bound on static charge partition ratios

The physical Euclidean boundary construction inserts a spatial gauge transformation at a temporal seam and averages over it with the charge character. Equivalently, insert the character projector at each of the N times before composing. It is the same projector because Π_ρ²=Π_ρ and [T,Π_ρ]=0. Haar integration at each time then supplies all ordinary temporal links with factors w of the space-time plaquette curls, and the extra integrand is a product of straight Polyakov lines ζ^(Σ_x,t ρ_x A_t(x,t)). Reversal of sign conventions conjugates all ρ, leaving the trace ratios unchanged by charge conjugation. The normalized expectation in the original full link integral is exactly R_ρ=Z_ρ/Z₀. Every R_ρ is real and nonnegative by the positive transfer; some sectors can be empty. This construction does not use a thermal distribution on separately preselected external currents.

Take a spatial independent set I. Condition the positive primary gauge integral on all links except the N temporal copies at its vertices. No two of the remaining links occur on the same plaquette: temporal links in different layers do not meet on such a plaquette, and those in one layer can meet only at neighboring spatial sites. The retained weights factor into single-link conditional distributions proportional to ∏_{h=1}⁶ w(t+s_h), using evenness to absorb orientation. Thus

    R_ρ ≤ ∏_{x∈I,ρ_x≠0} r_|ρ_x|^N,
    r_k=max_s |Σ_t ζ^(kt)∏_h w(t+s_h)| / Σ_t ∏_h w(t+s_h).

Summands are strictly positive for every t; all five phases appear and 0≤r_k<1 even without any arithmetic maximization. For the sharper common constant the squared absolute-value numerator is Σ_{a,b} f_a f_b cos(2πk(a−b)/5) with f_a=∏w(a+s_h). All operations belong to Q(√5). Over 210 multisets for each k, the exact maxima are

    r₁²=(1485257643+122776871√5)/1854283202,
    r₂²=(936845675+340280025√5)/1854283202.

Both are attained at offsets (0,0,0,2,2,2). Properly color every cycle with at most three colors, then add the three coordinate colors modulo 3. Adjacent sites differ. At least one class contains at least D/3 of the nonzero charges, giving R_ρ≤exp(−cND). This also works on every length-two cycle. A bipartite graph can use two classes. Summing over patterns and overestimating their number by the unconstrained binomial multiplicities gives Z_full/Z₀≤(1+4 exp(−cN))^V. For s≥0 the same estimate with fugacity and the lower denominator Z_full≥Z₀ bounds E_full exp(sD) by (1+4 exp(s−cN))^V. Jensen at s=1 proves the local bound. Translation invariance of the unconditioned thermal state and a finite union bound give the claim for any fixed set of sites.

## Matching dipoles give the other inequality

For a spatial ternary chain f with ∂f=ρ mod5, its time extrusion f×S¹ is a set S of N|supp f| distinct temporal plaquettes with signs. In the closed native Fourier sum for Z₀ restrict to zero on all cells of S. The resulting restricted partition weighs at least 2^{−|S|} Z₀ because its positive primary integral simply replaces those physical plaquette factors w≤2 by 1. Now add the signed extrusion on those empty sites. The map is injective into the positively weighted configurations for the external Polyakov charges ρ (up to a simultaneous orientation reversal). Each new occupied plaquette contributes exactly 1/2. Therefore R_ρ≥4^(−N|supp f|). This holds at N=1 as well: temporal plaquettes of that single layer are still included, and the extrusion supplies the correct time-link boundary. In the electric basis K has strictly positive support exactly on ternary link labels; hence Z_ρ is nonzero precisely when some such f exists. Indeed a valid f is a positive diagonal state in √K W √K, whose nonzero spectrum in each commuting gauge sector agrees with that of T.

Pair successive sites along one spatial axis in every row, using just one native link for each pair. This gives M=V floor(L₁/2)/L₁≥V/3 disjoint-endpoint links. Set the coefficient on each independently to 0,+1 or −1 and all other coefficients to zero. The map from assignments f to ρ is injective, since reading an endpoint gives the coefficient including its sign. Summing the preceding lower partition bounds over exactly this set (no assumption about statistical independence) gives

    Z_full/Z₀ ≥ Σ_f 4^(−N |supp f|) = (1+2·4^(−N))^M.

This proves the upper bound on p₀. Since T commutes with Π₀, the full state is the orthogonal mixture of weight p₀ times ω_phys and weight 1−p₀ in the complementary sector. The trace norm difference is exactly 2(1−p₀). At fixed N and V→∞, even the intensive difference in log thermal traces has a strictly positive lower bound (1/3)log(1+2·4^(−N)). This is a statement about leaving out Gauss projection; it does not diagnose an excitation of the already projected gauge theory.

## Physical controls, systematics and decision

G01 exhausts and exactly compares all six-offset conditional Fourier profiles in the ordered field Q(√5), including both maximizing examples. G02 independently evaluates the true probabilities of the unprojected thermal state at N=1 on a spatial 2³ torus. In the primary representation Tr(U_g T)=K(dg)∫W, so its normalized group transform is the average over site values g, with one site fixed, of ∏_e [w((dg)_e)/2] times the desired character. Each pair of opposite-link positions on the two-site axes yields the square of the same weight. In the electric representation each individual link has Gibbs Fourier weights (2,1,0,0,1)/4 at this single-time trace; this follows directly by Fourier inversion of the preceding ratio and does not assume W alone is uniform. Pairing the opposite links produces unnormalized bond weights (6,4,1,1,4)/16. The verifier enumerates 5⁷ primary configurations and separately assigns 5⁵ chord flows, solves the eight site constraints on a spanning tree, and compares the complete probabilities of the neutral sector, an adjacent unit pair and an adjacent double pair. It checks one-site neutrality by an independent six-factor convolution.

G03 independently integrates the finite primary axial spacetime fields of a two-site cycle at N=3, retaining both native spatial links. Fixing temporal links on a time tree and one axial reference link leaves 5⁷ configurations. All integrands are evaluated in the real cyclotomic field. The spatial 2×1×1 companion factorizes into the axial link pair and two gauge-neutral spin spectators: the one-site transverse directions have self-links invariant under the spatial gauge group and their spatial weights involve only their own differences. They therefore cancel from normalized sector probabilities. The independent trace calculation sums the nine ternary pairs with weights 2^(−3|f|), requiring source ratios 8/33 and 1/66. This calibrated compact carrier is separate from the all-lengths-at-least-two general theorem. G04 builds the coloring and matching on four rectangles, including odd cycles and parallel links, and verifies the signed matching fugacity in 729 different charge sectors. A failed sign, projection normalization, nonpositive required sector, charge collision, missed profile, failed native comparison or byte disagreement rejects the relevant gate. L4 fixes the conditional native transfer and both Hilbert spaces. L6 fixes the named thermal density matrices, Gauss measurement, two orders of limits and trace distance. There is no sampling or phenomenological calibration in the decision.
