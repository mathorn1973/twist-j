# Two magnetic vacuum spectral measures on the original four-site spatial carrier

## Equation and claim

Take normalized Haar integration of the original Z₅ link variables with all native plaquette factors w(s)=1+cos(2πs/5), on the periodic 4 × 1 × 1 spatial carrier and infinite Euclidean time. Let b_x=sin(2πF_xy(x)/5). For k=π/2 or π use O_k=Σ_x exp(ikx)b_x/2; sum the Hermitian real and imaginary component correlators. Define μ_k to be the spectral measure of the transfer ratio r=λ/λ₀ in O_k acting on the unique vacuum, divided by its full equal-time norm. An atom at r=0 is an equal-time contact. The predicted cells below are open intervals (a,a+1)/scale, from left to right in r.

| k | positive r, scale 10¹² | probabilities (contact first), scale 10¹⁰ | dominant (2 sinh(E/2)/(2 sin(k/2)))², scale 10⁹ |
|---|---|---|---|
| π/2 | 12907615297, 21249525425, 261904368638 | 173124118, 18351985, 116529310, 9691994585 | 1040045960 |
| π | 7266328986, 168629038340 | 221979511, 5008492, 9773011996 | 1024701443 |

There are no further atoms of either measured spectral distribution. The two strongest visible peaks cannot both follow 2 sinh(E/2)=v·2 sin(k/2) for a single v exactly. The signed pairs of Fourier momenta can be degenerate and equal energies of spectator degrees of freedom are permitted.

## Carrier and physical transfer

The length-one y,z directions retain their separate native links. The xy and xt plaquettes have respectively F_xy=u(x+1)−u(x) for u=A_y, and no y,z fields. The yt plaquette is a temporal increment of u up to sign. The same applies to the second spin A_z. Each yz plaquette is constant. Thus the finite-period primary torus factors into the two independent four-site spin rings, a two-dimensional x,t link integral, and constants. In the normalized magnetic correlators the latter spectators cancel at every time period. On the active spin ring let W(u)=∏_x w(u(x+1)−u(x)) and K the product of four one-site w convolutions. The physical transfer W^(1/2) K W^(1/2) is positive semidefinite and has strictly positive matrix entries, so its unique Perron state is invariant under translation R, charge conjugation C and the global shift of u. Vacuum sources O_k preserve the global shift and are odd under C. The nonzero spectrum in this neutral support is similar in its natural positive metric to the restriction of WK to the supported Fourier coordinates. On support each e_x∈{−1,0,1}; global neutrality enforces Σ e_x=0, giving 19 states. The kernel of the physical transfer may still contribute at equal time. The odd Fourier source has zero vacuum expectation.

## Code and exact proof

Write M for the neutral matrix in the convention M_ef=256·W-hat(e−f)K_ff, where K_ff=2^(−number of nonzero components of f). This matrix represents WK on supported Fourier output coordinates (compression to the support). The two original temporal and spatial powers of 2 have been absorbed into the common positive integer scale 256. The 4-dimensional group-ring convolution for each spatial bond has integer modes 2,1,1 at 0,+∂bond,−∂bond.

For a real source O=Σ c_x b_x use the fresh coefficient vectors c=(2,−3,−2,3) and c=(−7,7,−7,7), respectively. The first is a real polarization inside the two-dimensional translation plane at π/2. Under one lattice translation the two coordinate components rotate by 90 degrees. Their real symmetric vacuum spectral Gram at any spectral projector commutes with that rotation and is a scalar matrix. Every nonzero real polarization therefore has the same normalized measure as O_k. At π the different coefficient is only an overall scale. J denotes the compression of 256·W(2iO)K and H that of 256·W(2iO)²K; compute both by group-ring multiplication before compression. In particular H is a separate equal-time insertion and does not lose contact weight.

Let Q₀ project onto the translationally constant, C-even subspace and Q_k onto the real momentum pair at k (a singleton at π) in the C-odd subspace. Explicit projectors are (1/8)Σ_{j=0}³ c_j R^j(1±C), with c=(1,1,1,1),(2,0,−2,0),(1,−1,1,−1) respectively. The checker verifies idempotence. The spin reflection exchanges the complex momenta and makes the two conjugate blocks isospectral; divide projected power traces by two for the one-momentum polynomial at π/2. Newton identities give, in order,

    P₀(t)=t⁵−655t⁴+48124t³−1005552t²+6642624t−9123840
    P₁(t)=t³−170t²+3040t−13600
    P₂(t)=t²−101t+404.

All matrices on positive support are diagonalizable because K^(1/2) W K^(1/2) is strictly positive there. Integral sign brackets and the degrees isolate all roots; the largest root α of P₀ is the true Perron eigenvalue. For each root x of P define G_P(x,t)=(P(t)−P(x))/(t−x). Its restriction gives the exact spectral projector on the chosen symmetry sector Q as Q G_P(x,M)/P′(x). This holds for P₁ on the real momentum pair too because the two isospectral blocks are diagonalizable. Denote the resulting Perron projector by V and an odd eigenprojector with root β by S_β.

For the spin trace at time length T, the equal-time and separated traces in integer units are proportional, with the same factor −1/4, to tr(H M^(T−1)) and tr(J M^(d−1) J M^(T−d−1)). The overall normalization is tr(M^T); it may be evaluated on the neutral spectator-free ring for the vacuum limit. Dividing by the vacuum equal-time value gives

    μ(β/α) = tr(J S_β J V) / [β tr(H V)],
    μ(0) = 1 − Σ_β μ(β/α),
    C(d)/C(0) = tr(J M^(d−1) J V) / [α^d tr(H V)],     d≥1.

These follow by inserting projectors, and taking T→∞ at fixed d; the term with an excited state on the long return segment then vanishes. The nonzero root list exhausts symmetry-allowed positive contributions; the full primary null space contributes only at d=0. The checker uses rational intervals throughout, with sign-change isolation and 164 bisections. Trace polynomials in α,β are formed from integer matrices of order 19 before interval evaluation. These definitions specify the exact algebraic ratios and residues; the table supplies independently auditable decimal enclosures.

## Systematics and previous explorations

The primary [supported transfer](https://github.com/mathorn1973/twist-j/pull/1104) and the [uniform bound on the width-one open ribbon](https://github.com/mathorn1973/twist-j/pull/2190) have distinct outputs and geometries. The [infrared pole identification gate](https://github.com/mathorn1973/twist-j/issues/744) requires additional limits. Finite transfer spectral analysis and vacuum matrix elements are standard ([Kogut, Rev. Mod. Phys. 51, 659](https://doi.org/10.1103/RevModPhys.51.659)). This probe tests two fully specified observables with fixed microscopic weights.

All listed numerical predictions were known in exploration: a direct 625-primary-state diagonalization, separate compressed Fourier calculation, and auxiliary T=64 or 96 finite-temperature moments with purity remainder control were used. This is post-exploration verification, not a blind prediction of those constants. The adjugate-projector evaluation at zero temperature, the two real source vectors and the direct normalized lag-19/23 tests are different formal fixtures. No run of these formal fixtures precedes the public pin.

## Failure thresholds

The probe fails if a sector rank or characteristic polynomial disagrees, all real roots are not isolated, any positive or contact weight misses its frozen positive cell, the two squared-speed cells fail to be disjoint, or the direct lag-19/23 normalized correlator and spectral reconstruction have disjoint enclosures or combined width at least 10⁻³². All outputs are checked by the pinned standard-library verifier. No tolerance is selected after the run.

## Action layer

L4 for the observable, transfer and two normalized vacuum measures of the fixed finite-spatial-volume substrate. L6 for this carrier-specific numerical test of the stated one-speed dispersion. The measured poles are eigenvalue ratios in Euclidean time. No inference to an isotropic thermodynamic massless phase, a continuum particle identity or an experimental value is licensed. No normative Canon changes.
