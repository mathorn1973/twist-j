# Two native fluxes on every finite four-torus exclude a single periodized Gaussian

Public reservation #2236. Action layer L6 concerns finite-volume Euclidean partition ratios for the explicit L4 periodic link action in Public Canon v119. This probe uses Galois conjugacy and an exhaustive rational-point classification. The translation-orbit residue of #2232 applies to isotropic prime-power side lengths. The inequality tested in #2228 concerns an individual thin geometry.

## Carrier, equation and endpoint

Take any integer circumferences L₀,L₁,L₂,L₃≥1. Retain the native positively oriented links and the six oriented plaquettes per site even when an axis has period one or two. Sum independently over all Z₅ links A. Use w(f)=1+cos(2πf/5) and let Z_j be the partition function obtained by adding j to the 23 plaquettes at x₂=x₃=0 for all x₀,x₁. Changing which pair of directions defines the stack is a relabeling of this assertion. The target quantities are u=Z₁/Z₀ and v=Z₂/Z₀. We claim that they cannot both equal G₁(a)/G₀(a), G₂(a)/G₀(a) at any a>0, where G_j(a)=Σ_{n≡j mod5} exp(−an²). Each volume can have its own stiffness. No lower bound uniform in volume, limit law or phase is part of the target.

## The physical conjugacy

Set ζ=exp(2πi/5) and multiply every plaquette weight by two, using W(f)=2+ζ^f+ζ^(−f). This makes each unnormalized Z_j an algebraic integer in the real quadratic subfield of Q(ζ) without changing either ratio. The automorphism ζ↦ζ² sends W(f) to W(2f). Since d(2A)=2dA, multiplying all free link labels by two permutes the underlying fields and sends Z_j to Z_(2j). Changing all link signs gives Z_(−j)=Z_j. Hence the nontrivial automorphism of the real quadratic field fixes Z₀ and exchanges Z₁ and Z₂. The symmetric coordinates s=u+v and t=uv are rational.

All weights are strictly positive. To see the strict upper bounds u,v<1, expand each W into its three Fourier modes 0,1,−1 of positive weights 2,1,1. Summing free links imposes boundary zero modulo five. The real difference Z₀−Z_j is a sum of nonnegative terms with multiplier 1−cos(2πj〈n,stack〉/5). In particular assign +1 to the positively oriented 23 faces at fixed x₀,x₁ and zero elsewhere. Their sum has zero boundary and meets the imposed stack on exactly one face. Its multiplier is strictly positive for j=1,2. This uses the cellular incidence, also valid when parallel edges or face boundaries coincide in a compact direction.

## Necessary identity for the Gaussian

Write X=exp(2πiτ) with Im τ>0 and A,B,C for Σ_{n≡j mod5}X^(n²) at j=0,1,2. At τ=ia/(2π) these are G₀,G₁,G₂. Write θ=Σ_n X^(n²), θ₂₅=Σ_n X^(25n²) and θχ=Σ_n χ₅(n)X^(n²), with χ₅ the even primitive quadratic character of conductor five. Pairing ±n gives A=θ₂₅, 4B=θ−θ₂₅+θχ and 4C=θ−θ₂₅−θχ. The holomorphic unary theta theorem gives all three weight 1/2 and the same theta multiplier on Γ₁(100). The character on Γ₁ is trivial and their levels divide 100, since the elementary levels 4f²t for (f,t)=(1,1),(1,25),(5,1) do. In the multiplier (c/d)ε_d^(−1) one has d≡1 mod4. Its sixth power equals one and the sixth power of the full automorphy factor is (cτ+d)³. The theta forms are holomorphic at the cusps. [Unary theta modularity](https://wrap.warwick.ac.uk/id/eprint/50236/1/WRAP_THESIS_Purkait_2012.pdf)

Thus H=A B⁵+A C⁵−A⁴BC+A²B²C²−2B³C³ is a holomorphic weight-three form on this group. Its index in SL₂(Z) is 100²(1−1/4)(1−1/25)=7200. The width at infinity is one, so the order bound for nonzero forms is at most 1800. The accepted verifier checks every integer coefficient through degree 1800, using literal residue-square exponents and carry-free base 2⁴⁸ arithmetic. Every coefficient of either positive side is at most 6·85⁶, strictly smaller than the radix. This suffices for H=0. On positive-real a one can divide by A⁶. Every Gaussian pair satisfies P=u⁵+v⁵−uv+u²v²−2u³v³=0. [Modular-form order bound](https://perso.ens-lyon.fr/francois.brunault/recherche/Sturm-bound-general.pdf)

## Classification over the rationals

Newton's identity writes P=F(s,t)=s⁵−5ts³+5t²s−t+t²−2t³. For rational s put d=s²+s−1, which cannot vanish because its roots have discriminant five. Set x=(t−1)/d and b=1−5x+5x²−2x³. Direct polynomial expansion gives

    F(s,1+xd) = d²(−2x³s²+bs−b−1).

Consequently y=b−4x³s is rational and y²=b²−8x³(b+1) whenever F=0. This implication also holds at x=0, where the equation becomes linear. With X=2x−1 and V=4y the identity is V²=5X⁶+10X⁴+5X²−4. Therefore

    U=5X²,  W=5V,  W²=U³+10U²+25U−100.

The point is affine. The substitutions U=4h−3 and W=8k+4h+4 identify this curve over the rationals with k²+(h+1)k=h³−h−2, the minimal model 50.a3 (Cremona 50a1).

Its complete Mordell–Weil group is cyclic of order three. The two affine points are (h,k)=(2,1),(2,−4) and hence (U,W)=(5,20),(5,−20). The following independent argument establishes this table entry without assuming the Birch–Swinnerton-Dyer conjecture. [Curve 50.a3, Mordell–Weil group and minimal equation](https://www.lmfdb.org/EllipticCurve/Q/50/a/3)

On the stated minimal model b₂=1, b₄=−1, b₆=−7, c₄=25, c₆=1475 and Δ=−1250. Minimality at every prime follows from v_p(Δ)<12. At 2 the reduction is multiplicative with a₂=−1 by direct count, hence nonsplit, conductor exponent one and local root number +1. At 5 the valuations of c₄,c₆,Δ are 2,2,4. The tame table gives type IV, conductor exponent two and local root number (−3/5)=−1. All other finite primes are good. Including the real place of root number −1 gives conductor N=50 and positive global sign. A direct count at three gives a₃=1. [Local root number table](https://arxiv.org/abs/1610.07440)

Modularity and the functional equation at the centre give L(E,1)/2=Σ_{n≥1} a_n z^n/n, z=exp(−2π/√50). This is the Mellin integral of the weight-two newform split at 1/√N; the two parts agree by the positive sign. Euler factors and the Hasse bound imply |a_n|≤d(n)√n≤2n. We have 0<z<1/2, since 2π/√50>3/4 and the first three Taylor terms at 3/4 already exceed two. Using a₁=1, a₂=−1, a₃=1 yields

    L(E,1)/2 ≥ z−z²/2−2z⁴/(1−z) > z/4 > 0.

The analytic-rank-zero theorem of Gross–Zagier and Kolyvagin for modular elliptic curves over Q gives algebraic rank zero. For completeness, the good reductions at 3 and 7 have 3 and 6 rational points, respectively. Injectivity of prime-to-residue-characteristic torsion under good reduction restricts every prime other than three via the first order, and restricts the 3-primary subgroup via the second. The explicit two points and infinity hence exhaust the group. [Central-value formula](https://doc.sagemath.org/html/en/reference/arithmetic_curves/sage/schemes/elliptic_curves/lseries_ell.html) and [analytic rank-zero theorem](https://math.mit.edu/~setia/7370sp20.pdf)

It follows that X=±1 and x=0 or 1. Substitution before taking the discriminant recovers exactly (s,t)=(2,1),(0,0),(−1/2,−1/4). All three satisfy F=0. None can arise in 0<u,v<1: the first requires u=v=1, the second has uv=0 and the third has negative product. This closes the exact finite-volume comparison on the stated complete class.

## Verifier, controls and failure threshold

The accepted standard-library verify.py will recompute all 1,801 theta coefficients, all affine polynomial identities (including their degenerate fibres), the verified rank argument's local data and rational tail inequality, and all rational endpoint branches. To control the physics rather than only the elliptic algebra, enumerate all 5⁸ physical link configurations on (2,1,1,1). Compare exact quadratic-field flux partitions at all five charges in the 01 and 23 orientations, including the integer Galois-symmetric sextic witness and strict inequalities. Independently audit signed closure and the intersection number of the unit 23 sheet on compact and noncompact-direction finite carriers (1,1,1,1), (2,1,2,1), (2,3,2,2) and (3,3,3,3). Require every exact test to pass. The small-volume enumerations audit the definitions; the all-volume assertion follows from the proof. A failed algebraic, rank or physical identification falsifies this route.

Both Linux architectures must replay identical bytes from the public pin. Save actual outputs even on failure. The exact point classification forbids equality at each finite volume. It provides no positive separation uniform in the volume and is compatible with a Gaussian approximation in a limit.
