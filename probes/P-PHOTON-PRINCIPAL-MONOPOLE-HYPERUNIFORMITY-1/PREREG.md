# Screening of the integer primary monopole charge

## Equation, carrier and prediction

Reservation [#2250](https://github.com/mathorn1973/twist-j/issues/2250). Take the full periodic four-dimensional Z₅ link measure with independent link Haar before reweighting by `∏_p w(F_p)`, `w(j)=1+cos(2πj/5)` and `F=dA mod 5`. All periods are at least three. Write `b(p)=pr(F_p)∈{−2,−1,0,1,2}` and `m=db/5`. This is the integer primary monopole of [#748](https://github.com/mathorn1973/twist-j/issues/748). It is integer because `dF=0 mod 5`, and `dm=0` over the integers. In a fixed time slice the measured charge is the oriented spatial component `m₁₂₃`. For any set V of spatial elementary cubes write `A(V)=‖∂1_V‖²`, the number of boundary plaquettes after cancellation, and `Q(V)=Σ_{x∈V} m₁₂₃(x)`. There is no assumption on convexity, connectivity, periodic wrapping or aspect ratio. Define

```
ρ=(3−√5)/8,   c=2ρ¹¹/375,   M=1/tan²(π/5).
```

The predictions on each finite physical torus are

```
c A(V) ≤ Var Q(V) ≤ (12M/25) A(V),
c Σ_i |δ_i|² ≤ S_m(k) ≤ (24M/25) Σ_i |δ_i|,   δ_i=exp(ik_i)−1.
```

Here `S_m(k)` is the variance of `Σ exp(−ik·x)m₁₂₃(x)/√(spatial volume)` at one time. The constant `M` in each upper bound can be replaced by `max_i E[b_jk²]` over spatial orientations. A rectangular box also satisfies the sharper coefficient `3M/25`. Empty sets and full spatial layers have zero charge identically. On every local limit with all spatial periods diverging the charge spectrum has an absolutely continuous equal-time spatial density, subject to the same inequalities almost everywhere. In particular it vanishes in the infrared in the stated essential-upper-bound sense. The variance law passes to each fixed finite region. Arbitrary time-first vacuum cluster points are included. These conclusions concern spatial screening of integer magnetic charge. They leave the temporal excitation energies and the four-dimensional phase criterion open.

## Lower bound from native conditional probabilities

Fix a spatial plaquette p of orientation (i,j), freeing the two positive links emanating from its lower corner and conditioning on their exterior. Their conditional density with respect to the uniform pair is at least ρ¹¹. The two links touch at most eleven interaction plaquettes and `ρ=min w/max w`. In an arbitrary complex spatial packet of principal plaquettes, the p term alone can depend on both links. It equals its coefficient times `pr(a−b+s)` for a fixed exterior s. Every other term depends on one link at most. Under the uniform pair, the centered target is orthogonal to the sum of all single-link functions and constants. Its squared norm is `2|u_p|²` since the uniform second moment of pr is 2. Minimizing over constants in the variance shows that the conditional variance is at least `2ρ¹¹|u_p|²`.

For one fixed orientation the pairs at two distinct anchors can share an interaction only at relative shifts `±e_l` or `±(e_i−e_j)`. Label each coordinate cycle by increments in `{1,2}` modulo five with zero total. Choose exactly the least nonnegative residue of `−L mod 5` doubled steps, possible for each L≥3. Add the labels of each coordinate, subtracting coordinate j. All forbidden shifts change this color: the diagonal shift adds two increments between one and two. Thus five colors suffice per orientation. Within each color condition on the common exterior. The action and the inserted packet then split over the selected pairs, so their conditional variances add. The largest of the fifteen color sums across the three spatial orientations yields `Var⟨u,b⟩≥(2ρ¹¹/15)‖u‖²`. Applying discrete summation by parts to `5m=db` gives the asserted lower bounds with the exact factor 25. Charge conjugation centers all the fields.

For the elementary moment bound, shifting the argument of a single plaquette by π changes its physical weight by the factor `tan²(πF/5)`. The unshifted partition function has a nonnegative Fourier expansion, so the modulus of that shifted partition function is at most the unshifted value. The original weights are positive. Therefore `E tan²(πF/5)≤1`. On all five residues `pr(F)²≤M tan²(πF/5)`, proving `E b²≤M`.

## Tangential reflection at mixed transverse momentum

Use any lattice direction as transfer axis. Temporal gauge or exact integration over the crossing links produces, on slice gauge-invariants, the real symmetric operator `T=√W K √W` with the gauge projection understood. The one-link convolution in K has nonnegative Fourier coefficients `1,1/2,1/2,0,0` in the order `0,1,−1,2,−2`. Spatial weights are positive and reflection-invariant. Equivalently insert the orthogonal average over gauge transformations into the transfer. This preserves positivity and the trace on the physical subspace. The finite physical partition is proportional to `Tr T^L` even in the presence of nontrivial holonomies; its normalization cancels below.

Transfer along i tangent to the measured `b_ij`. The plaquette crosses one time step. Let U insert any fixed complex packet of such plaquettes in this step, integrating the same link weights as T. Reflect the step, interchange its two endpoint slices and invert the crossing links. The original measure is invariant and every oriented `b_ij` changes sign. With consistent cell origins the transverse coefficients, including transverse Fourier phases, stay attached to the same labels: `Uᵀ=−U`. Complex conjugation of the packet gives `−U†`. For every discrete displacement `1≤n≤L−1` its autocovariance is therefore

```
C(n)=−Tr[T^(L−n−1) U† T^(n−1) U]/Tr(T^L) ≤ 0.
```

The sign is the negative of a squared Hilbert–Schmidt norm and covers n=1, n=L−1, degenerate eigenvalues and a null transfer sector. `C(0)` is the true equal-cut second moment; it is not this two-insertion formula at zero. Positivity of the zero Fourier power gives `Σ_{n>0}|C(n)|≤C(0)`. At every discrete momentum the power is consequently at most `2C(0)`.

Apply this first along i with Fourier coefficients in j and the normal direction l, then along j with the i coordinate now fixed and the l Fourier packet retained. Let `K_l(n)` be the one-dimensional spatial autocovariance of the same single elementary `b_ij` at equal time and equal tangent coordinates. Fourier diagonality gives the positive-operator inequality

```
Cov_spatial(b_ij) ≤ 4 I_(i,j) ⊗ K_l.
```

The tensor bound is for arbitrary coefficients depending on all three spatial coordinates. No zero tangent momentum is discarded.

## Normal transfer and the area law for arbitrary regions

Upon transfer along l, perpendicular to (i,j), the same plaquette is a real one-slice observable. With a positive transfer and Hermitian insertion, pairs of eigenvalues with `0≤λ_b≤λ_a`, after normalization by their contribution to `K_l(0)`, have the positive profiles

```
K_r(n)=(r^n+r^(L−n))/(1+r^L),   r=λ_b/λ_a∈[0,1].
```

Pair both orders in the trace, retain equal energies as constants, and use `0⁰=1`. Pairs with both eigenvalues zero supply no weight. Thus K_l is a positive mixture of these normalized kernels of total mass `E b_ij²`.

On every line parallel to l the nonzero values of `y=∂_l 1_V` alternate signs around the cycle and have even count. Fix one nonzero entry and visit the other entries in increasing cyclic displacement `d₁<⋯<d_{m−1}`. Its off-diagonal row sum for the forward kernel is `−r^d₁+r^d₂−⋯−r^d_(m−1)≤0`. Reverse the order for the reflected term. Static `r=1` gives zero total and the `r=0` kernel gives exactly the diagonal. Hence `y*K_l y ≤ E b_ij² ‖y‖²`. Use the tensor bound on each family of spatial lines, then Cauchy–Schwarz across the three differently oriented flux components in the boundary. Since `5Q(V)=⟨∂1_V,b⟩`, this costs at most `3·4/25` times `max E b²·A(V)`.

For a rectangular face, summing its nonnegative indicator in either of its tangent directions gives the sharper one-sided bound `C(0)` at each repeated slice because every off-diagonal real autocorrelation is nonpositive. Iterating in the two directions yields `Var(face flux)≤E b²·area`. Opposite aligned rectangular faces have nonnegative covariance by the perpendicular one-slice transfer. The signed difference has variance at most the sum of the two variances. Cancel coincident opposite faces when a period is filled. A final Cauchy inequality over at most three directions proves the stated rectangular refinement.

## Infrared bound and limits

For `k_l≠0` the Fourier sum of the periodic normal profile is

```
[(1−r^L)/(1+r^L)]·(1−r²)/|1−r exp(ik_l)|² ≤ 2/|δ_l|.
```

For r=1 its nonzero-mode power vanishes. For `0≤r<1`, use `|1−r exp(ik)|≥1−r` and `|1−r exp(ik)|≥(1+r)|δ|/2`; the latter squared difference is `(1−r)²(1−|δ|²/4)`. Since `5m̂=Σ_l ±δ_l b̂_ij`, an exactly zero normal momentum kills its entire term, including a possible constant normal mode. Each remaining term has variance at most `8 max E b² |δ_l|`. Cauchy across the three terms proves the upper bound. In particular `S_m(0)=0` exactly on every torus.

Interpret finite-volume spectral sums as measures by assigning each spatial momentum mass `S_m(k)/(spatial volume)`. Both bounding densities are continuous functions of k and the normalized discrete grids converge to Haar. The bounds pass to any common weak limit on all continuous nonnegative tests, including neighborhoods intersecting the coordinate planes. This proves absolute continuity, the infrared bound, and positivity almost everywhere away from the single origin. Area fluctuations and momentum estimates use no mass-gap hypothesis. They do not determine an exact power-law exponent or the value of a stiffness coefficient.

## Formal fixtures, systematics, failure and action layer

The sole action layer is L4, the primary gauge-invariant lattice observable at fixed physical coupling. The earlier saved-state reader [#748](https://github.com/mathorn1973/twist-j/issues/748), conditional defect-coefficient program [#1127](https://github.com/mathorn1973/twist-j/issues/1127) and independent phase production [#742](https://github.com/mathorn1973/twist-j/issues/742) retain their scopes. The separate [sine momentum result](https://github.com/mathorn1973/twist-j/pull/2242) uses a different probe and measure. The present analytic construction, ring explorations and proposed conclusions were known before registration. The following distinct exact fixtures are frozen here before execution.

1. Directly enumerate all primary clock configurations modulo a single constant shift on two reduced periodic gauges `3×3×1×1` and `2×4×1×1`. In these Abelian reductions the link clocks along one unit extent factor from all other action terms. Their differences are actual native plaquettes. Check every noncoincident crossed lag of a nonzero transverse Fourier packet strictly negative, and every Fourier power strictly between zero and twice the zero-lag value. Both true Fourier quadratures are counted at order three. This is a reduced exact algebra control separate from the theorem on full-dimensional hosts.
2. Reconstruct the integer curls of the complete independent `2×3` primary clock factor for five spatial regions and compare enclosed charge with an independently assembled boundary functional on every configuration. Four named nontrivial regions have positive charge variance and the full layer has zero. All exact Boltzmann computations use integer pairs representing `Z[√5]`.
3. For every binary cyclic mask of lengths three through nine and four fixed rational transfer ratios including zero and one, check the exact alternating-boundary quadratic inequality.
4. From actual link coordinates of a fixed nonsymmetric `3×4×5×3` full-dimensional torus reconstruct all oriented principal plaquettes and all integer monopole components. Check exact integrality, nonzero activity in every orientation and `dm=0` on every cell.

A single failed exact fixture fires its gate. Any admitted physical counterexample to the inequalities, their specified limiting statement or the registered strict finite fixtures falsifies the corresponding prediction. The exact proof controls arbitrary periods and shapes. No output of the ongoing phase-measurement lane enters the proof or fixture. The verifier uses deterministic Python standard-library arithmetic.
