# The transverse and low-energy spectra of the native score defect

## Carrier, equation and scope

Reservation [#2255](https://github.com/mathorn1973/twist-j/issues/2255). Use the complete periodic four-dimensional Z₅ link action, with normalized Haar and `w(j)=1+cos(2πj/5)` on each plaquette, all periods at least three. Set `X_p=tan(πF_p/5)` and `H=dX`, using forward incidence and oriented cells. The field H is the existing primary score defect called `rho` in [#715](https://github.com/mathorn1973/twist-j/pull/715). Its decomposition into the integer primary monopole and the signed residue-two branch was carried forward in [#1127](https://github.com/mathorn1973/twist-j/issues/1127). In the present notation H is the full real defect, as distinguished from the integer `m=d pr(F)/5` and from the character-expansion electric current. The action layer is L4.

The first prediction is a uniform quadratic lower bound on every transverse Euclidean current polarization. Write `a=(3−√5)/8`, the ratio of minimum and maximum plaquette weights, and `c=4a¹¹/30`. For any complex 3-cochain h regarded as an insertion,

```
c ‖∂h‖² ≤ Var⟨h,H⟩ ≤ ‖∂h‖².
```

In centred Fourier coordinates, `s_α=2sin(p_α/2)`. The covariance density of the Hodge dual one-current lies between c and 1 times `|s|² I−s sᵀ` in the positive-matrix order. This holds pointwise on the finite momentum grid and almost everywhere in every infinite-volume weak local limit. The older upper bound follows from the full covariance contact relation; the new lower bound covers all four-dimensional momenta and all three transverse polarizations. At zero momentum the current vanishes configuration by configuration. For any one time-crossing orientation `0ij` define `g=(|δ_i|²+|δ_j|²)^(1/2)`, `δ_i=e^(ik_i)−1`. Integrating the diagonal bound in time frequency gives

```
c (2+g²) ≤ E |Ĥ_0ij(k)|² ≤ 2+g²,
```

with the spatial Fourier packet normalized by the square root of the spatial volume. This is the actual single-slab second moment including its contact.

The second prediction concerns the propagating, time-crossing insertion in the true vacuum, taking infinite time at each fixed spatial torus. Normalize its positive transfer P by the Perron eigenvalue, let ψ be the unit Perron vector and let `v_H` be obtained by acting on ψ with the score-defect insertion divided by the same Perron eigenvalue. For every `0<ε<1` put `Π_ε=1_(1−ε,1](P)`. Then

```
‖Π_ε v_H‖² ≤ ε [ε/√(2−ε) + g/√2]².
```

In particular, for wavevectors approaching zero, at soft cuts with ε bounded by a fixed multiple of |k|, the propagating weight of this defect is at most a constant times |k|³. The true single-slab second moment stays bounded below even at k=0. The statements concern different measures and include an explicit treatment of the single-slab contact. A cutoff in real Euclidean frequency cannot be substituted for a spectral projection of P.

## Exact local form and Euclidean covariance

Take the six signed score values `x_j=tan(πε_jF_j/5)` on the faces of an elementary cube. Its Z₅ holonomies satisfy `∏_j (1+i x_j)/(1−i x_j)=1`. Taking the imaginary part of `∏(1+i x_j)` gives `e₁−e₃+e₅=0`. Thus `H=e₁=e₃−e₅` uses twenty cubic terms and six quintic terms of distinct physical plaquettes. Both orders are needed in this symmetric identity. With `b=tan(π/5)`, the admissible face tuples `000113` and `011111` have `(e₃/b,e₅/b)` equal to `(−√5,0)` and `(50−20√5,45−20√5)`. Each is a realizable cube flux because the six residues close and a single filled cube is contractible. The identity also shows `dH=0` over the reals.

The known contact relation follows by differentiating the same positive partition function with independent continuous plaquette shifts in its primary and character expansions. At zero the two normalized covariance matrices add to `D`, diagonal with `D_pp=(1+E X_p²)/2=1−E n_p²≤1`. This gives the full quadratic-form upper bound `Cov X≤I`. The lower bound is microscopic. At target cell p, leave its two orthogonal links emanating from one corner free, conditional on their exterior. At most eleven weights change, giving a density at least `a¹¹` relative to the uniform pair. The target reads `X(u−v+s)`, whose zero-mean part is orthogonal under uniform Haar to every sum of separate functions of u and v; its uniform squared norm is 4. Every other plaquette uses at most one free link. For a fixed orientation (i,j) two anchors can have a common interaction only at displacements `±e_l` or `±(e_i−e_j)`. Label each coordinate circle in Z/5 by steps 1 or 2 with zero total, possible for every period ≥3. Add all labels, reversing the sign on coordinate j. All forbidden differences change the color, so there are at most five colors per orientation. Conditioning jointly on the exterior of a color makes its two-link blocks independent. Using the color carrying the largest sum of squared coefficients among all thirty gives `Cov X≥c I`. This is the same elementary incidence mechanism as [#2250](https://github.com/mathorn1973/twist-j/issues/2250), now applied to all six space-time orientations. Its Haar second moment is specific to the score.

Summation by parts gives both bounds for H. In cell-centred Fourier coordinates exterior incidence is wedge multiplication by `i s`, up to the conventional global Fourier sign. On dual one-components `d d†` is the claimed transverse matrix, of rank three for s≠0. Finite spectral measures use mass divided by the number of grid points. The continuous bounding matrices and convergence of grid Haar give the same bounds on all compactly supported tests in any weak limit (with the equivalent periodic phase convention at seams). The density then exists by domination. For a spatial 3-cube indicator the squared boundary norm is the exact number of boundary plaquettes; this yields an immediate area law for the full score defect.

## The two reflection parities and the soft band

On the true vacuum, the plaquette with spatial orientation ij is a one-slice multiplication operator B. Write `b=Bψ` for its normalized spatial Fourier vector. The electric crossing score is antisymmetric under reversal of the time step after inversion of its temporal links. The same holds for the full time-crossing H. For any linear combination of crossing scores, let U be its transfer matrix, divided by the vacuum Perron eigenvalue. Transposition reverses the two endpoint configurations and the integrated time links, giving `Uᵀ=−U` even for complex spatial coefficients; the conjugated packet therefore inserts `−U†`. With `v=Uψ`, the physical positive-time autocovariance is `−⟨v,P^(t−1)v⟩` for t≥1. The zero-time quadratic moment is evaluated directly under the actual bond law. This identity includes t=1 and a possible r=0 contact in the reflected pairing.

For the magnetic packet the raw time-zero variance includes the entire spectral measure of b, and the t-th covariance equals `⟨b,P^t b⟩`. The covariance contact upper applied to `N^(−1/2)` times the sum over N time layers gives

```
∫ (1+r)/(1−r) dµ_b(r) ≤ 1.
```

Indeed the Fejér weights 1−t/N in its nonnegative moment sum increase to one; use a fixed N while taking the thermal circumference to infinity, and then increase N. This also excludes an atom at r=1. The magnetic susceptibility estimate is an antecedent of [#2247](https://github.com/mathorn1973/twist-j/pull/2247).

For a unit-norm electric crossing packet e the sign is opposite. The variance of its analogous time sum is nonnegative, whereas all its off-diagonal time terms are negative. Monotone convergence and the equal-time contact upper yield

```
2∫ dσ_e(r)/(1−r) ≤ E |e|² ≤ 1,      σ_e(S)=‖1_S(P)v_e‖².
```

When `g>0`, choose e to be the spatial curl combination of the two electric components divided by g; the contact upper applies to this complete normalized packet. Since the cube identity acts before and after the integration over temporal links, it gives `v_H=(P−I)b−g v_e`, up to the common orientation convention. At g=0 the second term is absent. On `r>1−ε`, `(1−r)³/(1+r)≤ε³/(2−ε)`, giving `‖Π_ε(P−I)b‖²≤ε³/(2−ε)`. The electric inequality likewise gives `‖Π_ε v_e‖²≤ε/2`. The triangle inequality proves the projected result. No analytic continuation or real-axis scattering assumption enters.

## Code, systematics and falsifiers

The result and the three-site ring exploratory spectra were known before registration. The following exact verifier implements new prospective controls.

1. Compress all six-residue tuples under face permutations. Count realizations with exact multiplicities, evaluate cubic and quintic directly from subsets over the real quadratic field, and demonstrate two independent nonlinear profiles.
2. Directly assemble 625 Cartesian Hodge incidence Grams covering all four-dimensional symbol coordinates in `{−2,−1,0,1,2}` on a six-period torus. Separately enumerate the true links of each action face on an anisotropic 4×6×7×3 torus to test nonintersection of every chosen color and orientation.
3. Independently construct exact magnetic multiplication, crossing electric and six-face defect insertions on the `3×1×1` transverse clock factor, where all other primitive action factors cancel in these observables. The principal Perron vector is checked entry by entry in `Z[√5,√145]`; invertible common scales are kept throughout. With spatial coordinates `(0,u,v)` the right Perron is proportional to `576+(−13+5√145)(Σ 4w(spatial differences)−12)`. In the verifier's integral transfer units its eigenvalue is `8000(67+5√145)`. For each measured spatial Fourier sector the identity `M²z=l Mz` on each separate source verifies its projected eigenvalue `l=16000` or `208000`; applying M removes any zero-mode contact. Exact directional gates compare the isolated spectral strengths with the magnetic and electric soft bounds at five rational cuts on either side of the known algebraic root. They test the defect bound at k=0 and the conservative squared triangle estimate at the other momentum, using direct source-vector equality for the full interference. This reduced true vacuum checks junction and contact conventions; the proof controls every nondegenerate spatial torus.

A failed exact comparison fires its corresponding falsifier. A physical counterexample to the finite inequalities, the stated covariance density bounds or the projected soft strength bound falsifies the corresponding theorem. The query requires neither #742 data nor a claim about a massless pole, a unique phase coefficient or absolute continuity in temporal energy. The spectral code uses deterministic standard-library arithmetic.
