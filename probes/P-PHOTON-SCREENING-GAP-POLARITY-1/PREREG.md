# Direction order of the primary score and the sign of the periodic screening diagnostic

## Equation, carrier and status

Reservation [#2261](https://github.com/mathorn1973/twist-j/issues/2261), Public Canon v119. Use the native untwisted periodic `L⁴` action, L≥3, including all physical sectors, `w(j)=1+cos(2πj/5)` and `X=tan(πF/5)`. Use normalized Fourier packets `|Λ|^(−1/2)Σ_p exp(−ik·p) X_p` within each orientation. Their matrix of covariances is `S_X(k)`. Character expansion pairs it with `S_n(k)` from the ternary surface measure. The contact identity is `S_n+S_X=d_L I₆`, `1/2≤d_L≤1`, by isotropic symmetry. On any simultaneous weak, periodically lifted local limit the same identities hold as inequalities between measures, with matrix densities bounded by `dI`, `d=lim d_L` along that subsequence.

Use `s_a=2sin(k_a/2)` and `λ=Σ s_a²`. In midpoint conventions the rank-three exact two-form projector at k≠0 is `P=(s∧)(s∧)†/λ`, and `Q=I−P`. Rephasing the entries gives the equivalent periodic positive-cell convention of [#715](https://github.com/mathorn1973/twist-j/pull/715). In either convention

```
R(k)=[25 tr S_j(k)+tr S_ρ(k)]/λ
    =3d+tr[(Q−P)S_X(k)].
```

Here j is the character current, ρ=dX is the primary score defect, and the finite formula uses d_L. Prediction one is an orientation order in every discrete four-momentum. Tangent partial Fourier power is nondecreasing with the size of that frequency; normal power is nonincreasing. Consequently the entire diagonal contribution to `R−3d` is nonpositive in the finite tori and almost everywhere in every periodic cluster state. On every nonzero coordinate axis the inequality on finite tori is strict: `R_L(k)<3d_L` or equivalently `Δ_L(k)=d_L−R_L(k)/3>0` in the [axis-residue vocabulary](https://github.com/mathorn1973/twist-j/issues/1108).

Prediction two is the following essential statement in every periodic cluster state:

```
ess liminf_(k→0,k≠0) R(k) ≤ 3d.
```

It excludes the positive strict alternative `ess liminf R>3d` of the §7 screening diagnostic on this carrier. A negative strict gap remains an open candidate. Strict positivity at each finite axis does not give a positive minimum over the infinite-volume joint limit set, and no continuum pole or phase identification follows here.

## Periodic transfer at arbitrary mixed transverse momentum

Rotate any lattice direction into transfer time. Normalize Haar on the full links and sum the crossing time links. On the gauge-invariant slice space the transfer is `T=D K D`, with `D=√W` diagonal strictly positive and K the product of the one-link kinetic convolutions, restricted by the gauge projection. Its one-link Fourier eigenvalues are `1,1/2,1/2,0,0` in charge order `0,1,−1,2,−2`. Thus T is real symmetric positive semidefinite. Exact finite periodic expectations use `Tr T^L` and include nontrivial gauge holonomies.

Take one fixed oriented score cell, Fourier summed on all three transverse coordinates with arbitrary fixed momenta. If the transfer direction is normal to the plaquette, the packet B is diagonal in a slice and `Bᵀ=B`. Its autocovariance uses `Tr(T^(L−n) B† T^n B)/Tr T^L`. If the transfer direction is tangent, U inserts the packet inside a single time step before the crossing-link integral. Reversing that step and inverting its crossing links sends each real oriented cell to its negative without changing the transverse anchors, so `Uᵀ=−U`. For `1≤n≤L−1` the autocovariance is `−Tr(T^(L−n−1) U† T^(n−1) U)/Tr T^L`. The raw zero-lag contact of a crossing packet is its separately measured physical variance. A common phase from using plaquette midpoints drops out of the power. Transposition here acts on a complex transverse packet without conjugating its coefficients. In a real eigenbasis of T, both parities ensure squared matrix elements are unchanged when their two indices are exchanged. This justifies pairing the two ordered eigenvalues at every fixed transverse frequency, including a nonzero complex character.

In the normal case each pair with ratio `0≤r<1` therefore contributes a nonnegative multiple of the periodic image `r^n+r^(L−n)`. Its discrete Fourier power is proportional to `(1−r^L)(1−r²)/(1−2r cos θ+r²)`, nondecreasing in cos θ. The equal-energy r=1 term is located at θ=0 and has the same order. At r=0 only the zero-lag term survives. In the tangent case the off-contact term is a negative multiple of `r^(n−1)+r^(L−n−1)`. Its two Fourier sums are the same. Up to positive coefficients and a frequency-independent contact, the Fourier power equals minus

```
[(1+r^L) cos θ−r−r^(L−1)] / [1−2r cos θ+r²].
```

Its derivative before multiplication by minus one is `(1−r²)(1−r^L)/(1−2r cos θ+r²)²`. Thus the tangent power is nonincreasing in cos θ. When r=1, a constant negative off-contact sequence becomes a negative addition at θ=0 and a frequency-independent term. When r=0 the negative nearest-slice pair gives the same order, including period three. Pairs with both eigenvalues zero produce no nonconstant trace for L≥3. The claims compare only allowed Fourier characters of that fixed finite torus.

## Coordinate order, exact axis sign, and the infrared cone

Put `D_i(k)=Σ_{j≠i} S_{ij,ij}(k)`, using the unoriented index pair in the power. If `s_a²≥s_b²` and j is neither a nor b, moving the larger momentum from tangent a to normal b can only lower `S_{aj,aj}` by the two preceding monotonicities. Permutation symmetry exchanges that latter value with `S_{bj,bj}(k)`. Axis sign flips introduce only sign and anchoring phase in a diagonal power. Hence `D_a≥D_b` whenever `s_a²≥s_b²`. Since `P_ij,ij=(s_i²+s_j²)/λ`, the elementary rearrangement inequality

```
Σ_i s_i² D_i ≥ (Σ_i s_i²)(Σ_i D_i)/4
```

is precisely `tr[(Q−P)diag S_X]≤0`. Off-diagonal, orientation-mixed covariances remain in R for general nonaxial k. A sign for their sum has not been assumed.

On a coordinate axis, P itself is diagonal and all three powers of each type are equal. For its normal-to-plaquette power B(k) and tangent power A(k) we have `A(k)≥A(0)=B(0)≥B(k)`. To see the strict finite result, take the physical tangent step insertion U at zero transverse momentum. Write `V=L³` for the spatial volume and j for the remaining edge direction in the plaquette. In the temporal-gauge Fourier representation `U=D K'_j D`. On divergence-free modulo-five electric configurations e in the ternary range,

```
K'_j(e) = ±i 2^(−|supp e|) (Σ_x e_j(x))/√V.
```

This follows from `wX=sin(2πF/5)` and its two one-link Fourier coefficients. All other electric configurations have eigenvalue zero for K and K′. The oriented spatial j-loop winding once gives a nonzero eigenvalue of K′. A compact center-neutral witness is also available: direct one j-link and four edge-disjoint three-link detours around its four incident spatial plaquettes from one endpoint to the other. Their divergence is ±5 at the endpoints and zero elsewhere, `Σ e_j=5`, and all thirteen entries are ternary. Thus U is nonzero. Its kernel contains ker T, since the zeros of K′ include the zeros of K and D is invertible. As U is skew, its range is contained in Ran T as well. In particular `a₁=Tr(T^(L−2) U†U)/Tr T^L>0`. All noncoincident crossing autocovariances are nonpositive and the first and last equal `−a₁`. For any allowed axial θ≠0,

```
Δ_L(θ)=A(θ)−B(θ) ≥ 2(1−cos θ) a₁ > 0.
```

No volume-independent lower bound on this expression is claimed.

For the limiting assertion, the diagonal inequality can be multiplied by λ to remove division at the origin. The multiplied coefficients are bounded continuous trigonometric functions on the Fourier torus. Test against any nonnegative continuous function. Translation invariance and convergence of the local correlations give simultaneous weak convergence of the finite spectral measures; the uniform contact bound passes to the limits. Thus the diagonal inequality holds for almost every momentum. Alternatively the coordinate order persists on each open comparison chamber by testing there. Along the first-axis cone `0<|s_perp|<η|s_1|`, the exact projector P approaches the diagonal `P₁`, onto the three orientations containing 1. For example `‖P−P₁‖≤4η` at small η by the unit-vector exterior-multiplication representation, also after the harmless periodic rephasing. Since `‖S_X‖≤d` and each diagonal is ≤d, this gives an `O(dη)` upper bound on the entire remaining trace above the already nonpositive diagonal contribution. Each punctured radius has a subset of strictly positive four-dimensional Haar measure in this cone. Removing the common null set of matrix inequalities cannot remove that subset. Shrinking η then proves the claimed essential lower-limit inequality without assigning a pointwise value of any limiting density on an axis. For finite-axis sequences every cluster value of `Δ_L` is nonnegative; strict finite signs still allow zero as a cluster value.

## Boundary of the comparison with free boxes

The definitions of R and its strict alternatives are those of [§§5–7 of the source note](https://github.com/mathorn1973/twist-j/blob/25a055708bdc3342d6ccd387dbb29b7a02bdfdea/notes/canon/PHOTON-DEFECT-SCREENING-CRITERION.md). Its §3 construction takes centred free boxes, averages translations over a half-size interior cube, and averages all signed coordinate permutations. A displaced longitudinal cut of a free box has two unequal boundary vectors and cannot be rewritten as the periodic squared trace used above. Translation invariance and hypercubic invariance alone do not imply the cut inequality. The historical distinction between reflection-symmetric finite regions and all translated planes is discussed by [Fröhlich, Israel, Lieb and Simon, Theorem 3.5 and §4.7](https://www.math.caltech.edu/SimonPapers/93.pdf).

The same limiting conclusion applies to a stationary, hypercubic paired state that separately has the requisite parity-resolved directional measure order, in particular if it is identified with a periodic cluster state. Neither identification nor the order is assumed for every averaged free-box state of §3. Their unconditional determination is outside this result. The finite comparator in the verifier explicitly shows why averaging off-center cuts by itself cannot supply reflection positivity, even with identical free endpoint vectors and a strictly positive transfer.

## Code, disclosure, systematics, failure and action layer

The periodic eigenvalue-pair argument, strictness witness and proposed limits are disclosed pre-pin exploration. The registered prospective tests are independent of #742 production. L4 covers the physical lattice score and finite action. The L6 scope is the essential limiting diagnostic on the explicitly specified periodic paired states. [#1108](https://github.com/mathorn1973/twist-j/issues/1108) supplied the signed residue identity and a countermodel to extraction of positivity from generic covariance data. [#2254](https://github.com/mathorn1973/twist-j/pull/2254) invoked rotated transfer for a distinct integer observable and equal-time bounds. The new tests use the native sine-over-weight score at mixed Fourier momenta.

1. Directly sum all 390625 periodic configurations of the active compact clock factor of `3×3×1×1` modulo one constant shift; translations and conjugations are exact summation accelerators with multiplicities. The two coordinate orientations couple to the same real bonds of the original action. Test swap equality, strict axial signs and both inequalities including the genuinely mixed character (1,1). The reduced model supplies an exact independent illustration of the orientation-swap algebra.
2. Use a positive semidefinite discrete transfer with degenerate and null eigenvalues and complex transverse packet coefficients. Directly evaluate both transpose parities on actual four- and six-period discrete Fourier grids. Test strict ordering for the chosen fixtures. The offset of a crossing zero-lag contact is irrelevant to the ordering.
3. Construct the thirteen real ternary links on a three-period spatial torus and verify their endpoints, exact modulo-five gauge condition, and all three orientation sums.
4. Evaluate the diagonal trace on four preselected Hodge-symbol patterns. Exhibit a positive real two-state transfer with equal endpoint vectors whose weighted off-center-cut form has determinant −11. This comparison is a finite algebraic obstruction to an unsupported passage between boundary carriers.

Any failed exact comparison fires its respective test. A counterexample within the registered periodic carrier to coordinate order, finite axis strictness, or the essential limiting bound falsifies that theorem. No measurement cutoff, numerical fit or temporal pole enters these assertions.
