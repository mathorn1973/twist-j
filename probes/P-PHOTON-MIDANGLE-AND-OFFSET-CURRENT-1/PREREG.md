# P-PHOTON-MIDANGLE-AND-OFFSET-CURRENT-1

## Equation and observable

The prescribed Born plaquette has five discrete values w(f)=1+cos(2πf/5) and the separately specified bandlimited real source w(f,θ)=1+cos(2πf/5+θ). These are assumptions about the action and its extension. This experiment compares their integrated one-face response with the actual continuum extension of a model that agrees at every discrete native source. Work on any finite periodic four-torus with side lengths at least two, or a finite free box; the posterior cube statement requires its six faces to be present and distinct. The concentration statement uses all four-dimensional periodic cubes.

Write g_a(r)=Σ_h exp(−a(r+5h)²)/Σ_n exp(−an²) for r∈Z5. For real r use precisely the same expression and denominator. Let h_j(a)=Σ_r g_a(r) exp(2πijr/5). The scalar alternative is the positive convolution ℓ_a=5(p_a*g_a), with a single finite a used across plaquettes and center choices independently drawn before averaging the raw weights. At the marked plaquette the real source θ shifts its argument by 5θ/(2π). The other plaquettes are at zero external source. Integrate the original Z5 links and divide every setting by the original zero-source partition function for that model. A positive mixture of those individually exact scalar realizations can be taken after this normalization, or taken on raw measures with their induced normalization.

The first gate asks whether the single additional angle θ=π/5 gives a directly measurable lower bound on the discrepancy uniformly over the entire discrete-exact family. The second concerns the actual joint zero-source measure of the unique three-center member. It asks for the probability that its center field carries a nonzero modulo-five oriented curl on an elementary cube, conditional on the full native links, and for a concentration bound on the total number of these cubes. These are auxiliary currents of this explicitly defined alternative realization. The dual current ∂n/5 of the native theory is a different observable.

## Discrete carrier and continuum response

For completeness, the native five-point Fourier coefficients after dividing w by five are (1,1/2,0,0,1/2). By Poisson summation h_j(a)>0. Discrete inversion forces the unique possible center law

    p_a(r)=[1+cos(2πr/5)/h₁(a)]/5.

It is nonnegative precisely when h₁(a)≥φ/2 with φ=(1+√5)/2. The normalized Jacobi product expresses h₁ as the product of 1−2(1−cos(2π/5)) t^(2n−1)/(1+t^(2n−1))² over n≥1, t=e^−a. Its factors are positive and strictly decreasing with t, and its value rises from 0 to 1 as a goes from 0 to infinity. Let a* be the unique threshold h₁(a*)=φ/2. At a* the law has probabilities p(0)=1/√5 and p(±1)=(1−1/√5)/2. Above a* all five offsets have positive probability. This is the discrete family identified in [the two-source probe](https://github.com/mathorn1973/twist-j/pull/2267).

For the native integrated response at one plaquette let P₀=1−X, P_{±1}=X/2, P_{±2}=0 be the dual modulo-five probabilities. Deleting the marked face gives a gauge partition N₀ and a one-loop character expectation times N₀, denoted N₁. Positivity of the primary measure bounds |N₁|≤N₀; the nonnegative native dual coefficients give N₁≥0. Thus X=N₁/(N₀+N₁)≤1/2. At every real θ the native marked result is

    M_B(θ)=P₀+X cos θ.

For any of the exact independent-center realizations, write s=π²/(25a), T_r=Σ_k exp[−s(r+5k)²], taking r∈{0,±1,±2}. In its integrated continuous response the Fourier coefficient at integer r+5k is exactly

    C_(r+5k)=P_r exp[−s(r+5k)²]/T_r.

Indeed the Fourier coefficients of the real periodized Gaussian are proportional to exp(−s n²). The phase from a Z5 center and the native link character arising from the remaining plaquette factors depend only on n mod5. Summing each residue class returns exactly P_r because its five discrete readings are unchanged. The resulting coefficients are nonnegative and the absent ±2 classes vanish identically.

At θ=π/5, cos((r+5k)θ)=(−1)^k cos(rθ). Each occupied residue has cos(rθ)>0. Thus the alternative is below the native response, and dropping the nonnegative differences of both ±1 contributions gives

    M_B(π/5)−M_a(π/5)
      ≥ (1−X)[1−θ₄(q)/θ₃(q)]
      ≥ (1/2)[1−θ₄(q*)/θ₃(q*)] > 0.00552,

where q=exp(−π²/a) and q*=exp(−π²/a*). Here θ₃(q)=Σ_k q^(k²) and θ₄(q)=Σ_k (−1)^k q^(k²). The Jacobi product for the ratio is ∏_n[(1−q^(2n−1))/(1+q^(2n−1))]², decreasing in q. In particular the last half-difference is at least 2q*/(1+q*)². The verifier certifies q*>0.0027754. The bound holds for every positive mixture of the exact components and for common subsequential local limits. It compares this specific continuous interpolation with the independently prescribed native one. Arbitrary center measures on a continuous circle, arbitrary nondiagonal actions, and mixtures whose individual components already fail to match the discrete native action are outside this one-setting claim.

## Native conditional measure and defect count

At the minimum-support realization put one center η_p per plaquette. The joint measure is proportional to ∏_p p(η_p)g_{a*}(F_p−η_p) on the full discrete links A and centers. Summing the centers yields the Born marginal of A. Fixing A makes the centers independent, with

    Pr(η_p=r | A) = p(r)g_{a*}(F_p−r) / Σ_s p(s)g_{a*}(F_p−s).

Let j_C=(dη)_C∈Z5 on each elementary three-cube. It is a closed three-cochain because d²η=0, or a conserved dual current. The signed local curvatures around a cube sum to zero modulo five by the Bianchi identity. Conversely every such six-tuple occurs as a local gradient on the elementary cube. Its particular global realizability is not needed for the lower bound. Absorb orientation signs using g and p even. Conditional j then has the cyclic convolution of its six actual local probability vectors. Permutation invariance reduces 5⁵ possibilities to 42 multisets. The frozen arithmetic gate is

    0.095615 < Pr(j_C≠0 | A) < 0.991

for every complete gauge field, with unique minimizing multiset (2,2,2,3,3,3). The verifier encloses exp(−a*) by opposite signs of the exact Fourier equation and certifies strict interval separation for the minimum. For comparison the independent input prior, before multiplying by the action, has Pr(j_C≠0)=1−(1+2φ⁻⁶)/5. The numerical gate uses the posterior under the joint physical weight.

On a periodic four-torus with V sites let D count nonzero j on all 4V cubes. Conditional expectation satisfies E[D|A]>4V·0.095615. Among the 6V conditionally independent centers a change of any one alters at most four indicators, even for side length two when the underlying positively oriented cells are kept distinct. The bounded differences inequality therefore gives, for 0<u<0.095615,

    Pr(D≤4V(0.095615−u)) ≤ exp(−Vu²/3).

The same bound holds after integrating A. This establishes a positive density of the stated latent excitations at the selected finite width. It does not measure cluster connectivity, percolation or any vacuum mass gap.

## Code, carrier, systematics and failure rule

Run the prospective Python standard-library verifier from the repository root. Its integer enclosure arithmetic must (1) bracket exp(−a*) and prove the quoted strict angular bound by rational logarithm and π inequalities, (2) directly sum all 3125 independent curvatures of one free elementary cube at the new angle, comparing its true bandlimited numerator to the half-integer periodically shifted Gaussian, (3) enclose every conditional defect probability on every admissible six-tuple and certify the unique minimizing class and thresholds, and (4) check actual cube–plaquette incidence multiplicities on small periodic carriers, including L=2. The enumeration and analytic bounds are result-exposed and did not guide selection of a physical sample. The continuous source, prior, posterior, angle and interval thresholds are fixed here before the formal runs. No observational data or adjustable cutoff is used. Integer tails must be bounded, and both independent Linux runs must agree byte for byte with empty standard error. Any failed assertion or invalid proof blocks its corresponding conclusion. No rerun may move a threshold.

**Action layer.** This is an L4-to-L6 conditional finite gauge state and its named source/readout. The finite results use only the explicitly given action, threshold representation and conventional continuum interpolation. They do not discharge the physical measure-selection gate or change Canon v119. [Haar-background center-curl claim](https://github.com/mathorn1973/twist-j/issues/2266) concerns an ensemble averaged over imposed backgrounds and a different class of models.
