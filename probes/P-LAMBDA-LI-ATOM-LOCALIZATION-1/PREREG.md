# Positive occupation near each fixed Li angle

## Observable and action layer

At L6, a finite positive model on a grid of denominator D has a nonnegative spectral weight at each folded point u=1−cos(2πh/D), 0≤h≤D/2. Its n-th observable is the squared norm of the geometric sum associated with the compact J spectrum. A point of weight zero is unoccupied. The admissible denominators are D=4·5^A for integers A≥0. Fits at different prefix lengths N may use independent weights and denominators. The registered observable LAMBDA-COCYCLE-ANGLES asks for one vector for all n. The present probe asks what every exact positive fit to a finite prefix must reveal about the location of one true atom. [Registry](https://github.com/mathorn1973/twist-j/blob/canon-v119/canon/REGISTRY.tsv) · [Reservation](https://github.com/mathorn1973/twist-j/issues/2325)

Assume RH and order the distinct positive zero heights increasingly as γ_j, j≥1, with multiplicities m_j. Set θ_j=2 atan(1/(2γ_j)), x_j=θ_j/(2π), u_j=1−cos θ_j=2/(1+4γ_j²), a_j=2m_j u_j. The unnormalized finite measure μ=Σ a_j δ_(u_j) has total M=λ_1>0. Pairing the conjugate zeros in Li's formula gives λ_n=Σ 2m_j(1−cos(nθ_j)). For n≥1 define

    H_n(u) = [1−T_n(1−u)]/u,       H_n(0)=n².

Here T_n is the Chebyshev polynomial. H_n is the squared geometric sum, including the invariant eigenvalue at u=0. Its degree is n−1 with leading coefficient (−1)^(n+1) 2^(n−1). Thus λ_n=∫H_n dμ, and exact positive prefix fits are precisely positive grid measures ν having the same moments as μ to degree N−1. The normalized versions divide both measures by M. [Li's criterion](https://doi.org/10.1006/jnth.1997.2137) · [Zero-sum convention](https://doi.org/10.1006/jnth.1999.2392)

## Strict localizing inequality

Fix j. Take K=floor((N−3)/2) with K+1≥j and K≥0. Let I={1,…,K+1} minus j and define

    P(u)=∏_(i∈I) (u−u_i)/(u_j−u_i)
    B=u_j sqrt(M/a_j) ∏_(i∈I) u_i/|u_j−u_i|.

For every positive representing measure ν, finite grid or otherwise,

    ∫ [B²−(u−u_j)²] P(u)² dν > 0.

Indeed ∫P² dμ≥a_j, and ∫(u−u_j)²P² dμ receives contributions only from u_i with i>K+1. Every such u is positive and smaller than every eliminated u_i and u_j. Its squared integrand is bounded above by u_j² times the squared product in B; the total residual mass is strictly smaller than M. Both polynomials have degree at most 2K+2≤N−1. The bound is strict even for K=0. The numerator is also strictly positive because infinitely many distinct atoms survive. Positivity forces positive ν-mass where P is nonzero and |u−u_j|<B. For an atomic grid this is a point of **strictly positive spectral weight**. With r²=∫(u−u_j)²P²dμ/∫P²dμ the P²-weighted ν-mass within |u−u_j|<2r is at least 3a_j/4. This last bound concerns the tilted measure.

## Recovery of the actual spectral weight

Write E=∏_(i∈I)u_i/|u_j−u_i| and let d_j be the distance from u_j to all other true atoms and their accumulation point 0. It is strictly positive for fixed j. For 0<r<d_j use the open interval I_r=(u_j−r,u_j+r). The same degree budget recovers both tilted moments, with a_j≤∫P²dν≤a_j+M E² and ∫(u−u_j)²P²dν≤M u_j² E². On I_r every factor of P has modulus between 1−r/d_j and 1+r/d_j. The unweighted spectral mass is consequently bounded by

    (a_j−M u_j² E²/r²)/(1+r/d_j)^(2K) ≤ ν(I_r)
        ≤ (a_j+M E²)/(1−r/d_j)^(2K).

A negative lower endpoint gives only the trivial lower bound. At r=N E for all sufficiently large N this recovers a_j with absolute error O_j(N⁻²), uniformly over the positive fits, since Kr decays faster than any inverse power of N. At r=(E²/K)^(1/3) the mass error is O_j(K^(2/3) E^(2/3)). These are the total weights in the interval; the number of participating grid points may depend on the fit. If it contains just one occupied node, its own weight obeys the same bounds.

## Rate and arithmetic consequences

The counted zero estimate Nζ(T)=O(T log(2T)) gives γ_i≥c i/log(2i) after adjustment of a constant, since counted zeros majorize distinct ones. Therefore u_i≤C(log(2i)/i)². For fixed j all sufficiently late |u_j−u_i| are at least u_j/2. Applying the factorial estimate to the product gives

    log B ≤ −2K log K + 2K log log(2K) + O_j(K)
          ≤ −N log N + N log log N + O_j(N).

The asymptotic inequalities refer to large N. The local inverse u↦acos(1−u)/(2π) has bounded derivative near the fixed interior point u_j. Every exact positive prefix model therefore has a positive-weight folded grid point y_N=h_N/D_N with

    |y_N−x_j| < exp[−N log N + N log log N + C_j N]

for a constant C_j and all sufficiently large N. Both constants and onset may depend on j. A finite set of fixed targets can consequently be localized at distinct nodes for sufficiently long prefixes. This is a necessary condition on actual weights, regardless of how many other unused grid nodes are available. [Published zero-count bound, Theorem 1.1](https://arxiv.org/abs/2107.06506)

Under RH each finite prefix can be fitted: after normalizing by M, the moment vector through degree N−1 is in the relative interior of the moment body on [0,2]. A proper supporting hyperplane would integrate a nonzero nonnegative polynomial to zero against an infinite-support positive measure. Approximate the vertices of a small surrounding simplex in the moment body by convex combinations of nodes on the dense nested grid. The perturbed simplex still contains the target. When N=1 only the total mass is fixed. Each node is an available compact-J eigenvalue, so the positive weights are squared amplitudes. [Finite profile](https://github.com/mathorn1973/twist-j/issues/363) · [Finite conductor](https://github.com/mathorn1973/twist-j/issues/2313) · [Separate rank-count lower bound](https://github.com/mathorn1973/twist-j/issues/2317)

For any choice of admissible fitting D_N and all fixed j, the following alternatives apply.

* If x_j is irrational, consecutively chosen approximants change infinitely often. At every change their separation is at least 1/max(D_N,D_(N+1)), since these denominators are nested by divisibility even if chosen out of size order. Their separation is at most the sum of the two localization errors. Since (N+1)log(N+1)/(N log N) tends to one, limsup log D_N/(N log N)≥1.
* If x_j=p/b is rational in lowest terms and lies outside every admissible grid, then its distance to every approximant is at least 1/(bD_N). Thus liminf log D_N/(N log N)≥1.
* If x_j is already an admissible rational, along any subsequence with log D_N≤(1−ε)N log N for a fixed ε>0 and sufficiently large N, an occupied approximant must equal x_j. This follows from the same distinct-rational separation. The argument offers no unconditional arithmetic classification of any actual zero.

In particular a subthreshold limsup for the minimal denominators under RH would force every actual angle onto the admissible hierarchy. With the registered grid equivalence this implies existence of the compact-J vector, as a conditional implication. If RH fails, some Li coefficient is negative by Li's criterion and all prefixes from that index onward lack a positive representation. Equalities or finite numerical approximations to particular zero angles do not decide their arithmetic type.

## Code, systematics, and failure threshold

The strict sign, occupation and asymptotic claims rest on the proof. The polynomial idea, its asymptotic rate and the nested-denominator improvement were disclosed during exploratory work before the pin. No zero table is a gate input. New exact controls use Python standard-library rational arithmetic.

1. G01 constructs the geometric-square Chebyshev basis through n=17, including the invariant limit, and compares independent imaginary-unit group calculations at rational Cayley points. Two disjoint positive rational quadratures are also tested for coincidence through the prescribed degree and separation at the following degree.
2. G02 uses the infinite synthetic law u_i=2^(−i), a_i=4^(−i), whose monomial moments are 1/(2^(d+2)−1). Test j=1,2,4 at K=5,7,10. Compare polynomial moments with explicitly summed tails bracketed by the monotone product bound. Require a strictly positive localizer, strictly positive residual and the degree budget.
3. G03 checks the product prefactor against a second factorial formula on u_i=1/i², for j=1,3,6 at K=8,13,21,34.
4. G04 tests the nested spacing on increasing, decreasing and equal pairs of grids with exponents 0 through 5, exact rational obstructions with denominators 3,7,11, representable rationals and a nonnested countercontrol. An independent nearest-integer-square calculation for sqrt(2)/10 audits changes of the chosen approximant.

5. G05 removes the dominant occupied atom entirely from a positive finite dyadic source and substitutes a nearby rational node using signed Lagrange interpolation to preserve all N moments. For K=4,5,7 require the modified weights to be positive on their new support, verify all identities directly, and enclose the recovered unweighted target mass between the two explicit inequalities at radius N E.

Every assertion must pass, both designated Linux architectures must exit zero with identical stdout and empty stderr, and any failed sign, degree, exact identity or arithmetic bound fires the corresponding gate. The fixtures establish identities on known carriers and do not identify any synthetic location with a Riemann zero. Formal execution begins only after public readback of the immutable preregistration and verifier.
