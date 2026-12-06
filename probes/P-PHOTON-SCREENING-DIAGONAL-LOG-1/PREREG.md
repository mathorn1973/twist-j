# What either strict screening polarity would force in the original free-box state

Preregistration, 2026-12-06. Reservation [#2264](https://github.com/mathorn1973/twist-j/issues/2264) on Public Canon v119. Let the two primary and character measures, score X, scalar d, matrix densities and screening trace R be those of §§1–7 of [the original free-box construction](https://github.com/mathorn1973/twist-j/blob/25a055708bdc3342d6ccd387dbb29b7a02bdfdea/notes/canon/PHOTON-DEFECT-SCREENING-CRITERION.md). No reflection property of these free-box limits is assumed here.

## Quantitative real-space consequence of either strict branch

Suppose that for one sign σ, margin γ>0 and radius k₀>0 one has σ(R(k)−3d)≥γ for almost every 0<|k|<k₀. For every plaquette orientation e there are positive constants c,N₀ such that for all N≥N₀,

```
Σ_{|z|≤N} |Cov(X_e(0),X_e(z))| ≥ c log N,
Σ_{1≤|z|≤N} |z|⁴ |Cov(X_e(0),X_e(z))|² ≥ c′ log N,
limsup_{|z|→∞} |z|⁴ |Cov(X_e(0),X_e(z))| > 0.
```

The constants can depend on the margin. The same statements hold for the character n and normalized score G, by the off-contact identity and constant rescaling. They give neither a fixed sign nor a specific lattice ray for the large-separation correlations.

Write A_i=I−2P_i, where P_i projects onto the three plaquette orientations containing direction i. The six-by-six A_i are diagonal; Σ_i A_i=0. Write D_i(k)=tr(A_i S_X(k)). The identity R−3d=tr[(I−2P(k))S_X(k)] holds almost everywhere. On a sufficiently narrow cone about axis 1, |R−3d−D₁|≤12d||P−P₁||≤γ/2. The difference only involves the full bounded matrix and a uniform geometric projector bound. In the anchored Fourier convention the projection at axis 1 is diagonal and unaffected by phases. Every diagonal score power transforms by a plain signed coordinate permutation; orientation signs and anchor shifts cancel inside the power. Thus the full hypercubic group average of D₁ is identically zero almost everywhere, since each direction occurs equally often and Σ_i A_i=0.

Choose a smooth nonnegative mass-one bump φ on a fixed annular Euclidean ball around (1,0,0,0) strictly inside the geometric cone. At all sufficiently large j its support scaled by 2^−j stays in the lattice cone, below k₀ and within the Fourier cube. Let ψ=φ−(hypercubic average of φ). All integrals here use Lebesgue measure in this chart, with φ normalized in that convention. For ψ_j(k)=2^(4j)ψ(2^j k),

```
σ ∫D₁(k) ψ_j(k) dk ≥ γ/2.
```

This integral uses a positive-measure region and is unchanged by removing the common exceptional null set. The identity of the angular group average removes the second term for each j. With Ψ(ξ)=∫ψ(u)exp(iξ·u)du one has Ψ(0)=0, |Ψ(ξ)|≤C|ξ| for |ξ|≤1 and |Ψ(ξ)|≤C_m |ξ|^−m for |ξ|≥1. Therefore sup_z Σ_{j∈Z}|Ψ(2^−j z)|≤C. Set b_z=Σ_e (A₁)_ee C_X(ee;z), so |b_z|≤6d by CONTACT. Each smooth test has an absolutely convergent Fourier series and thus

```
(J−j₀+1)γ/2 ≤ Σ_z |b_z| Σ_{j=j₀}^J |Ψ(2^−j z)|.
```

For |z|>2^(2J), the right tail is at most C_m 2^(mJ)2^(2J(4−m))=C_m 2^((8−m)J). Choose m>8. Thus Σ_{|z|≤2^(2J)} |b_z|≥cJ for all large J. Ball sums are monotone and J=floor((log₂ N)/2) proves the logarithmic claim at all sufficiently large N. All six absolute ball sums agree by the full hypercubic symmetry. Their sum dominates the absolute b_z sum. The weighted square assertion follows by Cauchy–Schwarz and Σ_{1≤|z|≤N}|z|^(−4)=O(log N) in four dimensions. The limsup follows because o(|z|^−4) would give o(log N) for the first sum.

## Optimal order under the covariance assumptions

Set d=2/3, choose 0<|t|<d, and take S_X=(d/2)I+t(P−I/2), S_n=dI−S_X. These matrix symbols are positive, hypercubic equivariant, have the stationary reality convention, and have eigenvalues (d±t)/2. The mean of each diagonal entry of P is 1/2 by transitivity and rank three. Thus the onsite relation d=(1+E X_e²)/2 also holds. The screening trace R−3d=−3t is constant on the punctured torus. Near zero, each diagonal entry P_ee=(s_i²+s_j²)/Σs_l² is a smooth degree-zero symbol in the sense |∂^aP_ee(k)|≤C_a|k|^(−|a|); it is smooth elsewhere. A smooth radial dyadic partition of unity bounds the Fourier coefficient of its scale-2^−j piece by C_m 2^(−4j)(1+2^−j |z|)^−m, by m integrations by parts in the largest component of z. Summation at m>4 gives O((1+|z|)^−4). The ball sum in the example is O(log N), and the lower bound above makes its order logarithmic. These are covariance symbols. No construction of a finite-alphabet Gibbs state or an optimality theorem for the microscopic Born measure is asserted.

## Boundary dependence and a zero-source test on the actual free states

Fix any hypercubic periodic paired cluster state from [periodic direction order, #2262](https://github.com/mathorn1973/twist-j/pull/2262). Write F for the free-box state and P for the periodic state, with possibly different d_F and d_P. On an axis-1 cone on which |s₁|≥max_i|s_i|, periodic order gives D₁^P≤0 exactly almost everywhere: it is Σ_{e not containing 1} S^P_ee−Σ_{e containing 1} S^P_ee and each normal orientation is paired to a tangent one with larger power by a coordinate swap. The order passes by positive tests inside that open chamber. If the free state has the strictly positive GAP, then D₁^F≥γ/2 on the smaller cone above. Therefore D₁^F−D₁^P≥γ/2 there. This difference again has zero hypercubic average; the complete dyadic proof applies verbatim to its signed coefficients. For EVERY orientation the difference of the two real-space covariance rows has absolute ball sums growing at least c log N, and the two further weighted and limsup bounds also hold. The argument compares each state's R−3d and never assumes d_F=d_P.

On the primary carrier, encode at each site its four outgoing Z5 links. For a fixed finite set of sites and surrounding cylinder event, every free translated cell and all plaquettes touching this set are in the original source box for large L (margin L/2, up to finite dependence and bounded symmetry shifts). Each translated finite conditional Gibbs identity is consequently exactly the infinite nearest-neighbour action's finite-set specification there. Its kernel depends on a fixed finite environment, hence passes to the weak averaged limit. The periodic local limit satisfies the same specification; a fixed observation can be placed strictly away from any chosen seam for large L. Both limits are translation invariant and charge-conjugation invariant. The positive native weights form a bounded, finite-range interaction on a full finite-alphabet shift. The Gibbs variational principle therefore makes every such state a maximizer of zero-source pressure; see [Georgii–Häggström–Maes, §2.6](https://www.mathematik.uni-muenchen.de/~georgii/papers/ghm.pdf#page=10).

For each displacement z, add h times the translation sum of the physical gauge-invariant cylinder f_z=X_e(0)X_e(z); use the same dimensionless source convention in each volume. One can replace f_z by its signed-coordinate group average (both signs on the scores cancel), since the two states are already H-invariant. Define p_z(h) as the infinite-volume log partition function per site. It exists for this finite-range bounded interaction. The zero-source equilibrium state μ gives p_z(h)≥p_z(0)+h μ(f_z) by evaluation of the variational principle in μ, for either sign of h. Its expectation is therefore in [p'_{z,−}(0),p'_{z,+}(0)]. Since both states have zero one-point score expectations, the width J_e(z)=p'_{z,+}(0)−p'_{z,−}(0) obeys

```
J_e(z) ≥ |C_F(ee;z)−C_P(ee;z)|.
```

The tangent inequality also has a direct elementary proof. For a cube Λ, a primary Gibbs conditional relative to the free Gibbs law on Λ has pointwise density between exp(−c|∂Λ|) and exp(c|∂Λ|), because only a bounded number of bounded finite-range terms per boundary site change, including their partition-function normalization. Averaging exterior data gives the same bound for the Λ marginal of either state. For the source sum over all translates of f_z fully inside Λ, log E_free exp(h Σ f_z) is therefore at least −c|∂Λ| + h times the number of retained translates times μ(f_z), by Jensen. For each fixed z the fraction of retained translates tends to one. Free pressures exist by tiling large cubes with smaller cubes: omitted bounded terms at interfaces incur an error O(1/side length) per site for this fixed interaction. Dividing the preceding inequality by |Λ| and taking the thermodynamic limit proves the asserted tangent bound without a boundary-selection assumption.

Consequently a strictly positive original free GAP would require Σ_{|z|≤N}J_e(z)≥c log N, and limsup |z|⁴J_e(z)>0. There must be infinitely many distinct displacement shells with a genuine corner of the zero-source pressure along a gauge-invariant same-orientation pair perturbation. The hypercubic group is finite, so averaging the local potentials still leaves infinitely many inequivalent ones. Even o(log N) growth of the finite-range kink sums in this particular family is sufficient to exclude the positive alternative. The derivative is for the specified pair-source direction, not the ordinary thermal derivative, and the bound is a necessary condition for that alternative. The vanishing or sufficiently slow accumulation of those widths at the physical coupling is currently unproved.

## Explicit coefficient from a compact box spline

Use lattice cubes ||z||∞≤N, fix 0<γ≤3, and set ε=γ/512, T=12/ε and K=7+2 ceil(log₂T). Form an independent product of four one-dimensional sums of twelve uniform variables on [−ε/12,ε/12]. Its law h is an H-invariant bounded, compactly supported density. The packet φ is the equal mixture of h translated to ±e₁. Its support is two boxes, with |u₁|≥1−ε, |u_perp|≤√3 ε. At all sufficiently small scales, the lattice sine-coordinate cone satisfies |s_perp|/|s₁|≤4ε using |s_i|≤|k_i| and |s₁|≥(2/π)|k₁|. In either anchoring convention ||P−P₁||≤4|s_perp|/|s₁|≤16ε. This gives an error in D₁ of at most 192ε≤γ/2. The exact transform of ψ is

```
Ψ(ξ)=[cos(ξ₁)−(1/4)Σ_i cos(ξ_i)] ∏_i sinc(ε ξ_i/12)^12.
```

For q=||ξ||∞≤1 it is bounded in modulus by q²; the cosines all lie between 1−q²/2 and 1. For 1<q<T its modulus is ≤2, and for q≥T its modulus is ≤2(T/q)^12 by the factor belonging to a maximum coordinate. Hence at all z the sum over all integer j of |Ψ(2^−j z)| is ≤K by two geometric tails and at most 1+ceil(log₂T) middle terms. Its Fourier transform is absolutely summable on every rescaled integer lattice by the twelfth-power bound, so Fourier inversion and the stated pairing hold. The supremum-norm integer sphere of radius r≥1 has exactly 64r³+16r points. With |b_z|≤6, the total tail for j₀≤j≤J and ||z||∞>N=2^(2J) is at most 121 T^12 2^(−4J). For a difference of states, double this tail constant. The entire proof therefore gives the dimensionless number

```
liminf_{N→∞} (1/log₂N) Σ_{||z||∞≤N} |C_X(ee;z)| ≥ γ/(24K).
```

The same constant applies to the free-minus-periodic diagonal covariance row, hence to the sum of its local pair-pressure kink widths, under the strictly positive free GAP hypothesis. The infrared radius at which the assumed margin first applies affects the onset scale j₀ and cancels from the asymptotic coefficient. Since Σ_{1≤||z||∞≤N}||z||∞^(−4)=64 ln N+O(1), one also obtains

```
limsup_{||z||∞→∞} ||z||∞⁴ |C_X(ee;z)| ≥ γ/(1536 K ln 2).
```

Compact smooth bumps in the first proof can therefore be replaced by explicit finite convolutions, with no unknown constants in either liminf or limsup.

## Prospective verifier, layers and failure criteria

The original gap hypothesis is an input. The target is its conditional consequence on the original paired bulk measures, including translation averaging and all hypercubic signed permutations. [The periodic claim](https://github.com/mathorn1973/twist-j/pull/2262) only enters the positive-sign boundary comparison. We inherit no free-box reflection inequality from it. L4 specifies the local native microscopic score and source. L6 specifies the chosen paired states, correlations, and zero-source thermodynamic pressure in each named perturbation. A spectral margin that tends to zero with the infrared radius falls outside the assumption.

The derivation, optimality symbol, spline constant and prior exploratory checks are disclosed. The accepted `verify.py` uses new finite fixtures. Every comparison below is exact. Finite runs check algebra and normalization; the dyadic and variational proofs provide the infinite-volume and quantifier steps.

1. At all 255 nonzero momenta of the four-period 4D lattice, construct the complex positive-cell exterior derivative over Gaussian integers and check the projector identity, exact signed trace of both candidate sharpness spectra, and the four axial contrasts. Check the mean of the four discrete diagonal projector families by hypercubic symmetry with each of the six orientations represented.
2. On the genuine four-dimensional period-eleven character group build a separable finite convolution packet using five independent three-point steps per coordinate and two sided axis translations. Compare its full transform against the product formula at every residue in a finite field containing the required eleventh roots. Apply three successive dyadic scale choices to a fixed integer angular observable and independently compare physical-space pairing with spectral pairing, including the Haar normalization and the hypercubic zero-mean subtraction. These are finite arithmetic identities, not measurements of the physical gap.
3. Audit the exact geometric tail used for 12 uniform convolutions, the four-dimensional lattice shell count, and the explicit coefficient inequalities for dyadic rational scales in the frozen source. Their universality follows from the preceding inequalities.
4. Independently enumerate the 3125 gauge-quotient fields of a single free elementary cube with the original physical plaquette action. For the same-orientation pair of opposite faces verify the dimensionless first derivative of the pressure source per cube at zero equals 1/33, the result from its two oriented nonempty ternary cube boundaries. Check that the second cumulant is strictly positive. This finite-volume source has equal left and right derivatives. This finite equality places no restriction on a thermodynamic corner.

A false exact equality or incorrect sign fires that fixture. Any eligible free-state counterexample to the stated implication, the constant under its specified normalization, or the conditional pair-source consequence falsifies the corresponding theorem. Equality of the periodic and free states, differentiability of those pressures at zero, and a physical gap have no registered affirmative verdict here. No previous production dataset enters any test. The proposed result has no Canon-fold or registry effect.
