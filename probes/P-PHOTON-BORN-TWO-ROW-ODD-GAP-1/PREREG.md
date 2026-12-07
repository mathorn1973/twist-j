# Fixed Born transfer on two open spatial rows

[Public reservation #2191](https://github.com/mathorn1973/twist-j/issues/2191). Public Canon v119 is active at tag/main base `25a055708bdc3342d6ccd387dbb29b7a02bdfdea`. This is a prospective public audit of a known mathematical result. The algebra, estimates and preliminary finite examples had development exposure before this reservation. The new exact verifier, including the 2×3 gauge rectangle, 24 path lengths and the two four-time finite cylinders, is pinned before any formal execution. These examples test parts of the argument; the all-length inference is the proof below.

## 1. Six-field preregistration

1. **Equation.** On the positive Gauss support of the spatial rectangle with two by m square plaquettes for every m≥1, prove the operator norm bound ||T_m restricted to odd||/λ₁(T_m) ≤ γ=(9+√33)/16. Odd refers to the linear charge conjugation that reverses each gauge link. The resulting relative spectral energy in single temporal-lattice steps is at least log(1/γ).
2. **Code.** The accepted Python standard-library verifier is `verify.py`, SHA-256 `feb0aa1dfcf5e7f035ebb7cfbf27f5f27d7d6f87b65d23e7e830cae55ee77a08`. G1 tests private boundary links and every face label for the 2×1 and 2×3 incidence rectangles. G2 checks the three-mask matrix's positive Perron eigenpair in Q(√33), its leaf norm and 24 path lengths. G3 compares the exact cyclic transfer trace against all occupancy masks of the 2×1×4 and 2×2×4 cylinders, the individual deletion bounds, the sum of activities for each projection with its exact temporal span and iid-site boundary, and adjacent projections of different components. G4 pairs complete row observables for all compatible sign assignments whenever the two selected time slices of the 2×1×4 cylinder share no component.
3. **Carrier and data.** The spatial Z/5 link field lives on the entire finite connected open rectangular cellulation, including every shared rung and separately counted end link. Action weights, gauge quotient, positive support, normalization, physical transfer, dual transfer and time seam are frozen below. Euclidean time is periodic with T≥3 before sending T to infinity at fixed m and fixed separation t. There is no experimental calibration.
4. **Systematics.** Preserve the positive-spectrum intertwiner and its action on conjugation. Distinguish the sign of a true spacetime component from its projected nonempty-column set; different projected components may touch. Sum over masks before transferring to the auxiliary iid law. Keep x-end edges and time-wrap bonds in the physical action. Work throughout with exact integers, rationals and Q(√33). The verifier uses one process, fixed finite domains, a 256 MiB internal memory cap and no data-dependent change to the threshold.
5. **Failure threshold.** A wrong local link factor, incorrect support/sector transport, failed sign involution or component-deletion identity, a violation of the exact summed-projection or spectral bound, or a mismatch in one of the finite tests rejects the corresponding clause. The checker must return exit zero, empty stderr and byte-identical stdout on different Linux architectures. There is no new fitted cutoff or retry against modified fixtures after this pin.
6. **Action layer.** L4 Euclidean transfer support with its charge-conjugation involution. This is a temporal mass bound for the complete odd sector in a restricted spatial geometry. No Canon registry or normative status change is part of the probe.

## 2. Native transfer and exact dual variables on the two-row rectangle

The connected open rectangular grid has V=3(m+1) vertices, E=5m+2 links and F=2m bounded faces. Orient horizontal and vertical links consistently, and all face circulations counterclockwise. The oriented circulation map g from link fields over Z/5 to (Z/5)^F is onto, because each face has a private exterior link on its upper or lower side. All gauge gradients lie in its kernel. The dimensions E−F=3m+2=V−1 agree, giving kernel equality. Functions of face fluxes g thus realize all Gauss-invariant states with the uniform measure. The exact character of face labels s induces link frequency Bᵀs on each link, where B is the face-link incidence matrix. On shared links these are differences of adjacent labels, and on exterior links they are single labels, up to orientation.

Set h(g)=1+cos(2πg/5)>0 and temporal-link increment law h/5. Its (unnormalized probability) Fourier coefficients are b(0)=1, b(±1)=1/2, b(±2)=0. The temporal kinetic eigenvalue on s is d(s)=∏_links b((Bᵀs)_link). In particular, each face has one unavoidable transverse exterior factor b(s); the two open ends carry extra factors b(s), both counted when m=1. The transfer in configuration coordinates is T=MKM with M(g)=∏_faces√h(g_f), K the convolution by independent-link increments pushed through B. K≥0 spectrally and M is invertible. With A=K^(1/2)M, the transfer T=A* A and dual transfer AA* have identical positive spectra in each charge-conjugation sector. Indeed both A and A* commute with the linear involution Jf(g)=f(−g); the isometry at eigenvalue λ>0 is A/√λ, with inverse A*/√λ. On the Fourier support d(s)>0 the dual matrix is

    B_m(s,r)=√d(s) · [∏_faces b(s_f−r_f)] · √d(r).

Its entries are nonnegative, and the zero row connects every positive-support row with positive weight. Therefore its square has strictly positive entries, its Perron vector v is positive and even, and on this support its nonzero modes are precisely the physical modes. In this finite-support statement no signed or complex Fourier coefficient is treated as an occurrence probability.

## 3. Delete a true three-dimensional connected component

Take T≥3 and the finite spacetime graph G=([1,m]×Z/T)×{1,2}. Spatial x-ends are open and temporal bonds include the seam. Put H=[1,m]×Z/T for the base graph. In tr(B_m^T), d(s) contributes once at each time and the inter-row link factors exactly once at each temporal bond. The physical occupancy mask is formed by s≠0. The exterior transverse factor gives one factor 1/2 per occupied site. All occupied nearest-neighbor sites must have the same sign. Every edge between occupied and vacant endpoints gives 1/2, as does each open x-end edge at an occupied site. After summing the independent ± signs the weight of an occupancy mask factors over its occupied components, and a single specified connected component C has activity

    z(C)=2·(1/2)^|C| (1/2)^|∂C|,

where ∂C counts the spacetime cut edges and any additional open x-end edges; transverse open boundaries have already supplied the on-site factor. For the event that the specified C appears as an entire component, delete it with its sign already summed. This is injective on the set of occupied masks with that C, and divides each weight by exactly z(C), because all its neighbors outside C were vacant. The image is a subset of the unrestricted mask space, so P(C exact component)≤z(C).

Two distinct occupied components cannot contain sites of the same column because the two sites of that column share a rung. Their projections CAN touch across neighboring columns when their occupied layer sets are disjoint. We do not model the collection of projected components as an independent or hard-core planar gas. We apply a union bound to one exact three-dimensional C at a time, keeping a bound valid in the presence of all other components.

## 4. A long path in the projected component

Project a connected C to its connected nonempty column set D⊂H of size n. Each v in D carries one mask A_v∈{1,2,3}, interpreted as top only, bottom only, or both. Its on-site power and its single rung-cut power multiply to exactly 1/4 in every case. Each internal neighbor pair (v,w) in D then contributes (1/2)^|A_v△A_w|, with bitwise symmetric difference. A base edge from D to its complement contributes (1/2)^|A_v|≤1/2. Additional open x-end edges only reduce the activity and may be dropped in upper bounds. Thus, after dropping the three-dimensional connectivity constraint to overcount, the sum of activities of all connected C projecting onto a specified D is bounded by

    2·(1/2)^|∂_H D| · 4^(−n) · Σ_(A_v≠0) ∏_{vw∈E(D)} 2^(−|A_v△A_w|).

Here ∂_H D is the set of internal base edges cutting between D and its complement. In particular |∂_H D|≥|N_H(D)|, where N_H(D) consists of distinct internal base vertices outside D touching it.

Fix a base root o at time zero. Suppose D contains o and a point at time t with 1≤t≤T/2. Choose any simple path in D from o to that time and denote its edge length by ℓ. Then ℓ≥t. Extend the path to a spanning tree of D. Dropping every other internal bond increases the product. Give 1/4 to the root and to every arriving tree edge its target-mask cost 1/4. The resulting symmetric edge matrix and its two operative norms are

    P = (1/4) [[1,1/4,1/2],
               [1/4,1,1/2],
               [1/2,1/2,1]],
    ||P||∞=1/2,       ρ(P)=||P||₂=(9+√33)/32.

The antisymmetric leaf mode has eigenvalue 3/16. In the subspace constant on the two one-site masks the unscaled matrix is [[5/4,1/2],[1,1]], giving the displayed largest eigenvalue. Eliminating all pendant subtrees from the leaf inward leaves at most (1/2) for each of the n−1−ℓ edges away from the distinguished path, uniformly in the attaching mask. On the path itself the entire mask sum including the root factor is (1/4)1ᵀP^ℓ1≤(3/4)ρ(P)^ℓ. Consequently, with γ=2ρ(P)<1,

    Σ_{C:proj C=D} z(C)
       ≤ 3 γ^ℓ 2^(−n−|∂_H D|)
       ≤ 3 γ^t P_iid,1/2(cluster of o = D).

The last equality entering the bound is the finite-graph iid component formula 2^(−n−|N_H(D)|). A root with a closed site gives the additional empty-cluster event and does not affect the inequality. Distinct nonempty D at a fixed root are disjoint alternatives under the auxiliary iid law. Their total probability is at most one regardless of the critical probability of the base graph. Summing the deletion bound over roots yields

    P_physical(an occupied component joins rows 0 and t) ≤ 3m γ^t.

This holds on the finite periodic time cylinder already for T≥3 and 1≤t≤T/2. There is no need to identify the cylinder with the plane, to import a correlation length from percolation or to estimate the exponential rate by simulation.

## 5. All odd temporal energies

Conditional on an occupancy mask with no component from row zero to row t, simultaneously invert the signs of its components meeting row zero. Their signs are independent and unbiased. For any odd bounded row function f and any bounded row function g, this involution negates f(s₀) and preserves g(s_t). The conditional correlation therefore vanishes. The physical trace correlation has absolute value at most 3m ‖f‖∞ ‖g‖∞ γ^t. This estimate holds at every admitted finite t,T, and the trivial bound covers t=0.

For fixed m,t pass first to T→∞. The primitive nonnegative symmetric transfer and the positive normalized Perron vector v give the stationary correlation ⟨v,F(B_m/λ₁)^t Gv⟩ for the corresponding real diagonal observables. For any odd real eigenvector u of positive eigenvalue λ take f=g=u/v pointwise. It is well-defined and bounded for each finite m on the positive kinetic support. Its limiting correlation equals ‖u‖²(λ/λ₁)^t. Taking the t-th root then sending t→∞ gives λ/λ₁≤γ. The m-dependent norm and prefactor disappear before taking any supremum over m. Positivity, the sector isometry in section 2 and the spectral definition of the single-step Hamiltonian complete the stated uniform result. The estimate does not require the existence of an infinite-strip Hilbert space or convergence of particular finite-m eigenvectors.

## Relation to previous work

The [one-row result #2190](https://github.com/mathorn1973/twist-j/pull/2190) uses two exterior links per face and a one-site activity of 1/4. The present geometry supplies only one transverse exterior link per face and hence a one-site activity of 1/2. It also introduces a rung between the layers. Its projected column masks, their internal-edge matrix and the distinguished long path provide the additional estimates needed at the fixed weights. The [finite cubic transfer construction](https://github.com/mathorn1973/twist-j/pull/1104) is a separate finite-volume input. A uniform odd spectral bound for this two-row carrier does not settle the registered three-dimensional cubic PHOTON-MASSLESS-PHASE obligation. No infinite-strip spectral construction, optimality, physical SI mass or even-sector result is assumed.
