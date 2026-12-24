# Positive finite-energy vacuum strength for the magnetic score on cubic spatial volumes

## Equation, carrier and prediction

Use the original four-dimensional Z₅ link action, normalized counting measure and every periodic plaquette factor w(s)=1+cos(2πs/5). Take a cubic spatial torus of side L≥3 and the temporal circumference T→∞ at this fixed L. For any one of the three spatial plaquette orientations define X_x=tan(πF_p(x)/5) and X_k=L^(−3/2)Σ_x exp(ikx)X_x. All five discrete values are finite and X_0 at zero **flux** is zero; the zero **momentum** observable is also included. Write ν_{L,k} for the unnormalized positive spectral measure of X_k acting on the true vacuum, in transfer ratios r=λ_j/λ₀∈[0,1]. It includes any equal-time contact at r=0. At lag d the response is C_d(k)=∫r^d dν_{L,k}. Finite energies are −log r.

The local one-step response is greater than 1/5000 uniformly in L. Take I=[1/20000,19999/20001] strictly inside (0,1). The mean over the L³ momenta of ν_{L,k}(I) exceeds 1/10000; more than L³/19999 bins have weight above 1/20000 on I. For every weak joint spatial-volume limit, the projection onto spatial momentum of the dynamically weighted measure r²(1−r) dν is equivalent to three-dimensional Haar measure. Its density is real analytic away from the zero-coordinate planes. The restricted spatial projection for I has positive mass and bounded density; equivalence for this *fixed* I is not part of the prediction.

## Physical upper input and time characterization

The old positive characteristic expansion of Z(B)=Σ_A∏_p(1+cos(θ_p+B_p)) introduces real Fourier labels n_p∈{−1,0,1} subject to the mod-five local constraint. The physical score of log w is −X and the second derivative of an individual log factor is −(1+X²)/2. Charge conjugation makes both linear expectations zero. Equating the Hessians gives Cov_phys(X)+Cov_dual(n)=D diagonal, D_pp=(1+E X_p²)/2. The diagonal yields E X_p²+2 E n_p²=1 and therefore 0≤Cov_phys(X)≤I as quadratic forms over all spacetime plaquettes. This input, including a bounded spacetime covariance spectral density, is due to the [defect screening criterion](https://github.com/mathorn1973/twist-j/blob/25a055708bdc3342d6ccd387dbb29b7a02bdfdea/notes/canon/PHOTON-DEFECT-SCREENING-CRITERION.md); the [dual crosscheck](https://github.com/mathorn1973/twist-j/tree/25a055708bdc3342d6ccd387dbb29b7a02bdfdea/probes/P-PHOTON-Z5-DUAL-WARD-CROSSCHECK-1) has separate numerical contact and off-contact tests.

The [spectral tightness analysis #1105](https://github.com/mathorn1973/twist-j/issues/1105) previously derived the magnetic coth-weighted spectral upper bound and O(ε) low-energy mass. Here is a direct normalization check on each finite spatial momentum, including any k=k_L. Apply the spacetime inequality to X_k with a constant normalized test on N consecutive time layers. Take T→∞ first. The finite transfer is positive semidefinite with strictly positive coordinate kernel on the gauge quotient, so the resulting measure is that of its unique Perron vacuum. Reality and inversion pair k with −k. The bound becomes

    ∫ [1+2Σ_{d=1}^{N−1}(1−d/N)r^d] dν_{L,k}(r) ≤ 1.

Monotone convergence in N gives ∫(1+r)/(1−r) dν_{L,k}≤1, assigning 1 at r=0 and +∞ at r=1. Hence total mass is at most one, and mass at E≤ε is at most tanh(ε/2). At lag d≥1 an elementary corollary is

    C_d(k) ≤ [(√(1+d²)−1)/d]^d [√(1+d²)−d] ≤ 1/(2e d).

The first expression maximizes r^d(1−r)/(1+r). The second follows from tanh(E/2)≤E/2. For any fixed limiting gap measure satisfying this bound, d C_d→0 by dominated convergence. These upper estimates alone allow a signal that is entirely contact.

## Lower witness inside the fixed Born model

Write the gauge-invariant transfer as T_phys=√W K √W, W>0 the spatial product, and K the product of one-link w convolutions on Haar. A gauge projector acts trivially here. In the electric basis K vanishes outside the ternary link currents and has weight 2^(−number of occupied links) on the support. Let Ψ be the normalized positive Perron vector, λ its eigenvalue, v=Ψ/√W, g=√W Ψ. Thus Kg=λv and ⟨g,v⟩=1.

Let B comprise the four links of one oriented spatial plaquette p. Let P_B average separately over these four variables. It commutes with the gauge action and K. The positive kernel and sup w=2, with Haar mean 1, give v≤16 P_B v pointwise. Set h=⟨g,P_B v⟩≥1/16. In a single time slab, P_B K deletes exactly the four outgoing temporal plaquette factors on these edges. A temporal site-gauge average commutes with P_B and the undeleted transfer. In a finite trace replace one K by P_B K, then take the long-time limit; the partition ratio tends to h. The expectation of any function f on its initial slice in this one-slab-deleted geometry is ⟨g f,P_Bv⟩/h in that limit. Every remaining physical factor is the original w. The argument does not posit a positive conditional probability after an arbitrary dual exterior is fixed.

The test b=sin θ_p P_B v lies in Ran K. Its two unit plaquette Fourier shifts have disjoint support; compared with P_B v the kinetic multiplier is exactly divided by 16. Inverses below are taken on positive support. Thus

    ||K^(−1/2)b||²=8 ||K^(−1/2)P_B v||²=8h/λ.

Use Cauchy with b in the expression C₁(p,p)=||K^(1/2)(X_p g)||²/λ. Since X_p sin θ_p=1−cos θ_p, it gives the model-specific inequality

    C₁(p,p) ≥ (h/8) [E_deleted(1−cos θ_p)]².

It applies to the actual tangent score, whose second Fourier harmonics themselves lie outside the bare one-link temporal support.

## Deleted microscopic block

Condition the deleted finite four-dimensional measure on all links other than B. Each measured spatial link is on six original plaquettes. Remove the target factor w_p temporarily. The four deleted outgoing temporal plaquettes remove one more factor per link. The remaining sixteen factors each touch exactly one link of B, four per link. Spatial and temporal lengths at least three suffice by native oriented incidence, including periodic wrap. Consequently the four link labels are independent before reinserting w_p. Their one-link masses are products of four weights w(s+a_i); orientations are absorbed into the signs of the variables. Let φ_j=E exp(2πijs/5) for one such profile. Absolute values are unchanged under orientation reversal. For every profile,

    |φ₁| < 886/1000,     |φ₂| < 817/1000.

Indeed the 70 multisets of offsets produce exactly the bounds audited by verify.py, using |Σ u_s ζ^(js)|²=Σ_s,t u_s u_t cos(2πj(s−t)/5) in Q(√5). With the target reinserted, the four independent moments give Φ_j as their oriented product. Directly from (1−cosθ)w(θ)=sin²θ,

    E_deleted[1−cosθ_p | outside B]
      = (1−Re Φ₂)/(2(1+Re Φ₁))
      ≥ (1−(817/1000)^4)/(2(1+(886/1000)^4)) > 4/25.

The uniform bound survives unconditional expectation and T→∞. Together with h≥1/16 this proves C₁(p,p)>1/5000. There is slack in the displayed rational constants.

## Spatial volume and spectral type

With V=L³ define the joint measure ν_L=V⁻¹ Σ_k δ_k⊗ν_{L,k}. Its first r-moment is C₁(p,p). Write a=1/20000, b=19999/20001. The contribution from r<a is at most a by the mass bound. For r>b it is at most (1−b)/(1+b)=a by the weighted estimate. Thus ∫_I r dν_L>2a, also ν_L(I)>2a. A bin has at most unit mass. More than 2aV bins must therefore carry positive weight in I, and more than aV/(1−a)=V/19999 bins must have mass greater than a. These statements are per spatial plaquette orientation.

Every weak subsequential joint limit of ν_L has spatial marginal at most normalized 3D Haar measure, by testing the finite Fourier-grid bound on nonnegative continuous functions. Portmanteau for the closed band passes the positive lower bound; strict slack is available from the exact profile estimate. In particular σ=proj_k[r²(1−r)ν] is nonzero and is also bounded above by Haar. Its upper bound assigns zero mass to all coordinate planes k_i=0. This absolute continuity alone would permit open holes.

For the additional spectral-type corollary we use the bounded-insertion analytic construction in [the spatial-transfer proof #2242](https://github.com/mathorn1973/twist-j/blob/c73cf594beefde311c5131b2fecaebeb8b0080dd/probes/P-PHOTON-VACUUM-MOMENTUM-DENSITY-1/PREREG.md). Its transfer argument applies directly to the **present score**, without substituting a sine spectral measure. Briefly, approximate each fixed-L vacuum by sufficiently long temporal tori before taking the spatial subsequence. Rotate the chosen spatial axis into the transfer direction. The two local insertion types (intralayer or crossing) both have entrywise |B_xy|≤||X||∞ T_xy, by the primary positive conditional integral. Diagonalizing the rotated transfer jointly with tangential translations gives forward kernels t^(n−1) and reversed kernels t^(L−n−1), 0≤t≤1. Their signed measures have bounded total variation by Cauchy and tr(T^(L−2) BB*)≤||X||∞² tr(T^L), and likewise for B*B. For fixed n the reverse term differs uniformly by O(n/L) from an n-independent term, supported at zero longitudinal momentum in the limit. Abel summation gives measure-valued analytic kernels away from zero in each rotated axis. On a closed box in that complement the tensor Legendre expansion has exponential decay in its largest index by the uniform one-axis holomorphic bounds; hence the density is jointly real analytic. Apply this to C₂−C₃, whose r-weight is exactly r²(1−r). Scaling a bounded insertion only changes finite norm constants. Therefore σ has an analytic nonnegative density on the connected U=(T\{0})³. Its total mass is positive and the missing planes carry no mass, so its analytic density is not identically zero; a nonzero real-analytic function vanishes on a Haar-null set. Thus σ and Haar are mutually absolutely continuous. This says nothing about absolute continuity in energy. An arbitrarily soft mode with vanishing score residue remains possible.

## Code, independent fixtures and systematics

The local witness, characteristic profile bounds, earlier one-link floor, existing susceptibility argument and expected analytical conclusions are pre-pin exploration. In the formal checker the 70 squared modulus bounds are evaluated in the real quadratic field. Three fresh wrapped, anisotropic full four-dimensional primary environments are constructed by the pinned link rule, deleting exactly the native outgoing temporal faces. At each frozen target the checker scans all incident plaquettes, verifies four one-link incidences per measured link, enumerates all 625 joint link values and checks the conditional inequality.

An independent frozen microscopic control is the native periodic 2 × 1 × 1 spatial carrier at infinite time. This control audits the observable and positive-range formulas; the cubic-volume theorem starts at L=3. The length-one transverse links give two decoupled spin rings and the remaining gauge factor, as in [the four-site study #2231](https://github.com/mathorn1973/twist-j/pull/2231). On two sites only a relative clock angle remains in the neutral vacuum. Its spatial weight is w² and its kinetic support at electric e=0,±1 has weights 1,1/4,1/4. The two spatial XY scores are opposite, giving X_π=√2 X. The scaled transfer M=16 W K has even roots (31±3√89)/2 and odd root 5. In the 5-mode group ring set f=2+z+z⁻¹ and a=z−z⁻¹. The grouped 4W, 4W(2iX), 4W(2iX)² are f², 2fa and 4a² respectively; multiply the incoming electric columns by 4,1,1. If V₀ and S are the even Perron and odd projectors, β=5 and α the largest root, then the equal-time norm is −tr(HV₀)/(2α) and the propagating strength is −tr(JSJV₀)/(2αβ). The checker verifies both positive strength and positive contact, the weighted bound, three separate true-vacuum time lags and three finite triangular time filters exactly in Q(√89). These gate fixtures have not been executed before this pin.

## Failure thresholds and action layer

Fail if either rational modulus ceiling is exceeded, a chosen periodic microscopic star fails its full incidence or conditional bound, any specified compact-source projector, lag or positive-contact check fails, or the band and bin arithmetic disagrees. Proof premises and strict scope are frozen; no new numerical output is fitted. The fixed finite and limiting statements are L4 claims about the specified original observable; the relation to photon identification is a delimitation at L6. [The sine packet probe #2235](https://github.com/mathorn1973/twist-j/pull/2235) and #2242 supply separate sine results. The fixed positive energy window is not a scaling law for a massless pole.
