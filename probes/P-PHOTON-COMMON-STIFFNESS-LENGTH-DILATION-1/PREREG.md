# A fixed distribution of stiffnesses fails across two finite Born flux tubes

Public reservation #2246. The L6 observables are the exact one- and two-quantum external flux ratios of the original L4 periodic Born action. The hypothesis is one common positive distribution of microscopic stiffness c at different lengths. Its Maxwell area scaling, a=c n/4, is part of that hypothesis. Neither the distribution nor a separate scale factor is refitted from n to 4n.

## Equation and comparison laws

For a>0 define G_j(a)=Σ_{m≡j mod5}exp(−am²) and g_j(a)=G_j(a)/G₀(a). The carrier is (2,2,n,1) with all original Z₅ link variables, w(f)=1+cos(2πf/5), and the native 01 stack at x₀=x₁=0 over every x₂ and x₃. Set R_q(n)=Z_q(n)/Z₀(n), F_q(n)=−log R_q(n).

In the raw comparison law R_q^μ(n)=∫G_q(cn/4)dμ / ∫G₀(cn/4)dμ. A nonzero positive μ on (0,∞) must be finite and satisfy ∫_(0,1)c^(−1/2)dμ<∞. By Poisson summation these are exactly the conditions for the denominator to be finite at one, and hence at every, positive integer length. A raw atom at zero gives a divergent theta sum. The second law averages already normalized ratios, R_q^ν(n)=∫g_q(cn/4)dν for a probability ν on [0,∞). Define g_q(0)=1 by continuity, so here an atom at zero is allowed. All mixing uses the same law at both charges and lengths. The ability to fit two charges after choosing a new distribution separately at each length is a different question, treated for the other flux orientation in #2245.

We claim that any raw common distribution obeys 1<R₂^μ(n)/R₁^μ(4n)<2; the upper constant is sharp over distributions. Every normalized common distribution even satisfies 1≤R₂^ν(n)/R₁^ν(4n)<1.42. The native ratio is strictly between 2.02055 and 2.02056 at n=8 and above two for every n≥8. The normalized-law upper bound already fails at n=5. No extrapolation or statistical confidence is needed for either finite witness.

## A parity split bounds every distribution

Let H_j(a)=Σ_{m≡j mod10}exp(−am²). Poisson summation and the Jacobi triple product give H_j/H₀ as the product over odd positive m of 1−2(1−cos(2πj/10))h^m/(1+h^m)², h=exp(−π²/(100a)). It follows that H₀>H₁>⋯>H₅>0 and that each nonzero H_j/H₀ decreases in a. Splitting each residue class by parity gives

    G₂(a)=H₂(a)+H₃(a),       G₁(4a)=H₂(a),
    G₀(a)=H₀(a)+H₅(a),       G₀(4a)=H₀(a).

Put Y=H₂/H₀, Z=H₅/H₀ and T=H₃/H₂. Then T>Z and T<1. For the raw law use the probability dπ=H₀(cn/4)dμ/∫H₀(cn/4)dμ. Its cross-length ratio is (1+Eπ[YT]/Eπ[Y])/(1+Eπ[Z]). Since Y and Z decrease in the same variable, Covπ(Y,Z)≥0 by integrating (Y(c)−Y(c′))(Z(c)−Z(c′)) over two independent copies. Strict T>Z gives the lower bound one; T<1 and Z>0 give the strict upper bound two. To approach two, let π put weight ε at a tending to zero and the remaining weight at a tending to infinity. In this order of limits (first the stiffness endpoints with ε fixed, then ε↓0), Y and Z tend to one at the lower end and zero at the upper end, while T tends to one at the lower end. The ratio tends to 2/(1+ε), then two. Each such π comes from a finite positive two-atom μ by division by the corresponding H₀ values.

For normalized measures the cross-length ratio is an average of g₂(a)/g₁(4a) with weights proportional to g₁(4a)dν. For each positive a this local ratio is (1+T)/(1+Z)>1 and has the continuous value one at zero. We certify the stronger upper bound 71/50. For a≤1/20, h<1/6 by π²>9 and exp(9/5)>6 (its finite positive Taylor sum suffices). The Poisson Fourier tail Σ_(k≥1)h^(k²)≤h/(1−h³) gives Z≥(1−2h/(1−h³))/(1+2h/(1−h³)); already 2/(1+Z)<71/50. For a≥1/5 the squared absolute values in residue 3 mod 10 start at nine and increase in steps of at least forty. Thus T≤exp(−5a)/(1−exp(−40a))≤exp(−1)/(1−exp(−8))<21/50. The convergent middle regime has x=exp(−a) in [4/5,24/25]. Exact rational interval comparison on this entire box proves (1+H₃/H₂)/(1+H₅/H₀)<71/50. On each small interval every retained monomial x^(m²), |m|<20, is bounded at its endpoints, and the total omitted positive tail is ≤2x⁴⁰⁰/(1−x⁴⁰). Thus the local bound holds also under arbitrary continuous measures. [Jacobi product](https://dlmf.nist.gov/20.5)

## The native 01 transfer

Because the fourth circumference is one, f_{i3}=A₃(x+e_i)−A₃(x). This spin factor is independent of every 01 twist and cancels. In the remaining 3D gauge action Fourier expansion of 2w has coefficients τ(0)=2, τ(±1)=1 and τ(±2)=0. Summing native links imposes boundary zero on the plaquette currents mod five. On the dual 3-torus such a field is a closed one-cochain. Its three coordinate periods and a gradient of dual site spins parameterize it, with a single redundant common spin shift. This follows by subtracting one seam cochain per period and integrating the residual closed form along paths. In particular the 01 stack phase is exp(±2πiq times the dual period in axis 2 divided by five).

Fix the two transverse periods h₀,h₁∈Z₅. In a transverse 2×2 dual layer retain the four-spin configuration v relative to its first site and its eight directed bond weight d(v), including the wrap shifts h₀,h₁. Only d(v)>0 matters. For consecutive relative layers v,w, the global spin increment b∈Z₅ carries four temporal bonds. Sector q has matrix entries

    M_q(v,w)=d(w) Σ_(b∈Z₅) ζ^(qb) ∏_(p=1..4) τ(w_p+b−v_p).

Closing the transfer over n layers sums precisely the 3D current weights with the flux character, since the increments sum to the third period. An overall normalization cancels. Trace the direct sum over all 25 transverse periods. With S_q(n)=Tr M_qⁿ, the physical ratio equals S_q(n)/S₀(n). Each supported sector is similar to a positive definite Hermitian matrix: the single-bond convolution has Fourier eigenvalues 2+2cos(2πj/5)>0, tensoring four copies and restricting to the global character preserves positive definiteness, and d>0 can be split symmetrically. All traces and spectral maxima are positive. The charged second trace is the Galois conjugate of the first. Keeping every transverse holonomy prevents a choice of one winding sector from determining the result.

The verifier uses the four basis coefficients of Z[ζ₅] and exact integers. Independently, at n=2 it builds the original integer plaquette boundary matrix on the eight physical 3D cells, solves it mod five and enumerates its 3¹⁰ possible free ternary coordinates. After rejecting any pivot outside {0,±1}, the full physical 01 stack character agrees at both charges with the transfer. No external trace fixture is required.

## Native finite discrepancies and both tensions

The verifier bounds D_n=R₂(n)/R₁(4n) by exact ordered comparisons in Q(√5), without floating-point exponentiation. In particular 2.02055<D₈<2.02056, while 1.5222<D₅<1.5223. For the (8,32) pair the mismatch of F₁(32)−F₂(8) from any common law exceeds log(2.02055/2)>0.01022. Hence at least one of the two predicted individual costs misses by more than 0.00511. For normalized mixtures the (5,20) pair has log discrepancy greater than log(1.5222/1.42)>0.0693. These strict lower bounds can be checked with log(1+x)≥x−x²/2.

Let λ_i be the largest eigenvalue of M_i, and r_i=λ_i/λ₀. Positive moments give

    S_i(32)²/[S_i(16)²S₀(32)] ≤ r_i³² ≤ S_i(32)S₀(16)²/S₀(32)².

Exact power comparisons give .905002<r₁<.905003 and .732625<r₂<.732626. All three e_i=S_i(16)²/S_i(32)−1 are below 1/1000. Since λ_i¹⁶≥S_i(32)/S_i(16), the sum of the ratios of the subleading eigenvalues to λ_i, each raised to 16, is at most e_i. For n≥16, ℓᵖ monotonicity gives 1≤S_i(n)/λ_iⁿ≤1+e_i^(n/16)<1.001. Consequently D_n≥(.732625/.905003⁴)ⁿ/1.001²>2 for every n≥16. Direct traces cover each 8≤n<16. The exact asymptotic gap per unit in the native difference is 4σ₁−σ₂=log(r₂/r₁⁴)>0, with σ_i=−log r_i. The joint asymptotic error therefore persists even if a different law is selected for each pair (n,4n), provided the law is the same within the pair. The mismatch per unit in at least one individual cost has liminf at least (4σ₁−σ₂)/2.

Separately, for one raw or normalized law fixed across all n, let c* be the essential infimum of its stiffness. It gives lim F_q(n)/n=q²c*/4, q=1,2. For c*>0 the leading shortest Gaussian term is exp(−q²cn/4) times a positive uniformly bounded factor, and G₀ is uniformly bounded above and at least one. After integration an upper bound comes from c≥c*, and the positive measure of every interval [c*,c*+ε] gives the matching lower exponential bound. If c*=0, the cost is nonnegative. Every sufficiently low positive band away from zero with nonzero mass supplies an arbitrarily small upper exponential rate, unless a normalized atom at zero alone already supplies that result. The raw denominator is bounded by its value at n=1, and its limit is the total mass by dominated convergence. Thus zero essential infimum gives both tensions zero. If the two tensions are positive the model predicts σ₂/σ₁=4, whereas the native positive radii give σ₂<4σ₁.

## Controls and thresholds

The accepted standard-library verify.py independently calculates the compact middle interval enclosure, both exact native charge traces over complete holonomies and a signed primal current check, all finite witnesses, spectral moment and tail inequalities and the rational lower log margins. Any failed equality, margin, missed holonomy, unproved integrability condition or mismatch with the physical stack falsifies the corresponding conclusion. Both Linux replays must match exactly from one public pin. Lengths refer only to this 01 tube; all side lengths in its sequence, including the single compact direction, are explicit.
