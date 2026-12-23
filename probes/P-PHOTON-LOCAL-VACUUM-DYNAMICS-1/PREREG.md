# Local magnetic vacuum dynamics at the native five-centre weights

## Carrier and question

Reservation [#2233](https://github.com/mathorn1973/twist-j/issues/2233). Use the original pure Z₅ link action, normalized product Haar measure, `w(j)=1+cos(2πj/5)` on every plaquette, periodic spatial periods `L_i≥3` in three directions, and infinite Euclidean time. The order of limits is vacuum first at every finite volume and then any weak spatial subsequential limit with `min L_i→∞`. The magnetic observables are the sines of oriented spatial plaquettes. Each sum uses a single positive orientation for each plaquette, with arbitrary complex coefficients.

## Equation

Let `ρ=(3−√5)/8=min(w)/max(w)`. For `O=Σ_p c_p sin(2πF_p/5)` write `m` for the number of distinct spatial links in its support, `s²=(1/2)Σ|c_p|²` and `M=Σ|c_p|`. Use the full equal-time vacuum inner product, including possible contact. For its unnormalized vacuum transfer-ratio measure `μ_O` on `[0,1]`, set `C_d=∫r^d dμ_O`. The proposed lower bound for all nonzero packets is

```
C_2−C_3 ≥ B(m,s²,M) = ρ^(16m)·(s²)²/[2·4^m(256s²+M²)].
```

In finite volume the one-step magnetic Gram has rank three in every individual spatial momentum. In the limit each one-plaquette spectral measure has positive dynamic momentum weight on a fixed closed interval inside `0<r<1`. It has a component whose three coordinate projections are simultaneously non-atomic. The following explicit bounds specify these claims and an analogous result for every prescribed finite list of integer directions.

## Physical transfer and lower bound

Write `W=∏_spatial w(F_p)`, `K=⊗_e k`, with `k(x,y)=w(x−y)` relative to Haar. Integration over the temporal links inserts the spatial Gauss projection. It commutes with W and K, and acts identically on gauge-invariant functions. On this space `T=√W K √W`. The unprojected matrix has strictly positive entries and is positive semidefinite because the nonzero one-link Fourier multipliers are 1, 1/2, 1/2. Its unique positive normalized Perron vector ψ, with eigenvalue α, is gauge-, translation- and conjugation-invariant; it is the physical vacuum. Set `g=√W ψ`, `v=ψ/√W`. Then `g=Wv`, `Kg=αv` and `∫gv=1`. For the reversible stationary transfer `P f=K(gf)/(Kg)` the density of each slice is ψ². The joint density of adjacent slices X,Y is `g(X)K(X,Y)g(Y)/α`. This construction gives the vacuum limit without a characteristic of a selected finite-temperature sector.

Each term of O is a sum of two different oriented closed Fourier characters with four nonzero electric labels ±1. The support rule gives `KO=O/16`. Distinct elementary plaquettes on these periods have distinct signed four-link Fourier supports. This proves the claimed expression for s². The vector `√W O` is in `Ran T=√W Ran K`, and its inner product with `ψ O` is `∫√W ψ |O|²>0`. Conjugation oddness excludes the vacuum. Therefore every nonzero linear combination has strictly positive one-step vacuum norm, and each three-orientation momentum block has rank three. Degeneracies among energies are allowed.

Fix X outside the m packet links B. Changing m links modifies at most 4m factors in W and m in the positive kernel defining v. Consequently the ratio of g for two such assignments is at least `ρ^(5m)` in either order. Integrate `g(Y)K_out(X_out,Y_out)` over the exterior Y and normalize the resulting `h(Y_B)` to mean one. Then `h≥ρ^(5m)` and `0<D=K_Bh≤2^m`. On this fibre the one-step predictor is `F=PO=K_B(hO)/D`. For any complex `|λ|≤M` the function `u=16O−λ` has `K_B u=O−λ`. Self-adjointness gives

```
∫ conj(u) D (F−λ) = ∫ h |O−λ|² ≥ ρ^(5m) s².
```

Here `∫|u|²=256s²+|λ|²`, so Cauchy–Schwarz bounds the Haar integral of `|F−λ|²` below by `ρ^(10m)(s²)²/[4^m(256s²+M²)]`. Conditional on X outside B and the entire adjacent Y, the density of X_B is proportional to `g(X)∏_{e∈B} w(X_e−Y_e)` and is at least `ρ^(6m)` relative to Haar. Choose `λ=F(Y)`. The reversible Dirichlet identity gives `C_2−C_3=½ E|F(X)−F(Y)|²`, proving the bound.

## Interior transfer band and spatial momentum

Let Σ be any weak subsequential limit of the joint spectral matrix of spatial translations and T/α in the three local vacuum magnetic vectors. The three diagonal total masses are at most one, so these subsequences exist on the compact joint spectrum. Every fixed translation packet has a continuous Laurent polynomial multiplier and obeys the same bound in the limit. The limit is common to the packets; translations are fixed before the volume limit. For a fixed spatial orientation j let `dν=r²(1−r) dΣ_jj(k,r)`.

Two translated plaquettes with coefficients +1,−1 use at most eight links regardless of separation. For any nonzero integer h, the multiplier `1−exp(ik·h)` obeys `∫|1−exp(ik·h)|² dν≥δ₁` with `δ₁=ρ^128/(520·4^8)`. On `I₁=[√(δ₁/8),1−δ₁/8]` it retains at least δ₁/2 because the discarded weight is at most δ₁/8 relative to Σ and the squared multiplier is at most four. For every integer direction b≠0 and any countable list of circle phases, choose a sequence of positive `n→∞` on which all the listed phases raised to n tend to 1. Such a sequence follows by simultaneous recurrence on each finite product of circles and diagonal selection. For h=nb the contribution supported on the listed phases tends to zero by dominated convergence. Thus at least δ₁/8 of ν in I₁ remains outside that list, including the list of atoms of the directional projection.

For three independent coordinate axes form `p(k)=∏_i(1−exp(i n_i k_i))`. Its eight distinct coefficients are ±1, hence `s²=4`, `M=8`, `m≤32`. For all positive n_i the common lower bound is `δ₃=ρ^512/(136·4^32)` and `|p|²≤64`. On `I₃=[√(δ₃/128),1−δ₃/128]` the integral remains at least δ₃/2. Choose three independent return sequences for any three countable sets of phases. Their products vanish in the limit on the union of the named coordinate planes. At least δ₃/128 of ν in I₃ lies outside that union. If the chosen sets contain the atoms of the three projected measures, restricting to the complement yields the same positive component with simultaneous non-atomic projections in all three coordinates. No density with respect to Lebesgue measure is assumed or inferred.

For a fixed list of N nonzero integer normals b_i one may use `∏_i(1−exp(i n_i k·b_i))`. Choose positive return exponents for each finite stage successively large enough that `n_i ||b_i|| > Σ_{j<i}n_j||b_j||`. The resulting `2^N` subset sums are pairwise distinct. Here `m≤4·2^N`, `s²=2^(N−1)`, `M=2^N` and the squared supremum is at most `4^N`. With `δ_N=B(4·2^N,2^(N−1),2^N)` and `t_N=δ_N/(2·4^N)`, at least `t_N` of ν remains in `[√t_N,1−t_N]` off any N prescribed countable plane families with these normals.

For one coordinate with J bins, `(7/Q+ηQ^J)²≤δ₁/4` and that period greater than `Q^J`, the same two-tap argument below places at least `δ₁/16` in I₁ off its bins. For the three orthogonal axes there is also a finite-volume bound. Put `δ=δ₃`. For any integer `Q≥2` and angular half-width `η≥0` satisfying `16(7/Q+ηQ^J)²≤δ/4` and `min_i L_i>Q^J`, take up to J angular bin centres on each axis. Dirichlet's pigeonhole argument on `Q^J+1` successive phase vectors gives an integer `1≤n_i≤Q^J` bringing every named centre within chord length `2π/Q<7/Q` of one. In each bin the chord is then at most `7/Q+η Q^J`. On the union of the three bin families the squared product filter is at most `δ/4`. No tap aliases on this torus. Thus at least `δ/256` of ν lies in I₃ outside all named bins simultaneously. For zero half-width a fixed sufficiently large Q therefore allows J to grow logarithmically with the smallest period. This is a conservative finite-volume statement; the permitted angular widths depend on J.

## Code, fixtures and previous work

A new standard-library verifier constructs oriented faces and link incidence on unequal periodic spatial geometries. Its character checks act in the full fifth cyclotomic integer ring on the three faces meeting at a cube corner with a fixed nonconstant local density and genuinely complex source. A separate exact rational finite-state Dirichlet calculation tests the two-time identity with a nontrivial stationary law. Translation filters are checked with shared edges, long separations, and a dependent list of integer normals. The constants, band removal and finite-bin estimates are audited with rational lower bounds. The mathematical proof covers arbitrary periods, cuts, translations, eigenvectors and subsequences.

The full native transfer and Gauss projector have been studied in [#1104](https://github.com/mathorn1973/twist-j/pull/1104). The conditional-variance work [#1233](https://github.com/mathorn1973/twist-j/issues/1233) concerns static dual configurations. The two exact fixed-ring measures [#2230](https://github.com/mathorn1973/twist-j/issues/2230) and the [infrared pole gate #744](https://github.com/mathorn1973/twist-j/issues/744) concern different geometry or limits. Positivity, finite-dimensional spectral measures, the reversibility identity and simultaneous recurrence are standard methods.

This is known-result work. The proposed lower bound, atomic recurrence, multiple-direction consequence and smaller exploratory one- or two-face checks were already available. The corner character coefficients, positive density, rational chain, lattice dimensions and near/far filter registrations below are fresh formal fixtures. No formal run precedes the public pin.

## Failure threshold and action layer

Any failed exact identity, overlapping signed elementary cycles on the prescribed periodic fixtures, invalid rational constant, missing requested character or failure of a fixed filter count fires the verifier. On the theoretical class a counterexample to the lower bound, support, limit order, phase exclusion or stated explicit constants falsifies the corresponding claim. Action layer L4, applied to the original, positive, gauge-invariant finite link transfer and its local vacuum spectral measures. Its thermodynamic conclusion applies to each weak cluster point. Nothing here determines infrared dispersion, a photon mass, a unique limit or an L5–L6 identification.
