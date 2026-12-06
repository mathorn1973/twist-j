# P-PHOTON-PLANAR-MAGNETOMETRY-1

## Question

How precisely can the original finite 4D Born ensemble place a direct planar magnetic reading in one prescribed window, down to a single algebraic reading? What does a boundary do to the five Fourier peaks of the exact joint readout?

## Scope and action layer

L4/L6, the source-free periodic 4D Z5 link model with weight w(q)=1+cos(2πq/5), standard normalized link sum, and all four periods ≥3. Mark N≥1 distinct elementary plaquettes in any one coordinate ij plane, assigning each its own orientation. A sign replaces the local field q by −q. Set U=(H1−H4,H2−H3) with H_j the five oriented occupancies. The two measured scalars are the signed sums of sin(2πq/5) and tan(πq/5). Each equals a(U1+βU2) for its own a>0, β respectively (√5−1)/2 and 2+√5. Either scalar read at infinite precision identifies U. Quantitative constants are absolute, independent of the region and ambient dimensions. The statements concern finite lattice readings and subsequential probability laws. They give no unique limiting law or isotropic pole.

## Fixed inputs and priority

Canon v119, commit 25a055708bdc3342d6ccd387dbb29b7a02bdfdea. The elementary tangent coefficient is already explicit in P-PHOTON-Z5-DUAL-WARD-CROSSCHECK-1. The planar odd-observable upper covariance proof is shared with the distinct native magnetic-charge proposal #2250. Earlier #2212 and #2217 concern an integer dual aperture current. Here the two counts come from the original link-variable readout and their five alias frequencies are retained. The candidate theorem, exploratory general covariance and small-window arguments, and independent internal reviews are already known. The finite fixtures below are fresh, deterministic proof audits. The scope excludes real tilted-source large deviations and auxiliary time-sewing measurements.

## Candidate statements

1. On the frequency torus T² for U, put H={(2πk/5,4πk/5) modulo 2π : k=0,...,4}. There is κ>0 such that |E exp(it·U)|≤exp(−κN dist(t,H)²). Each coordinate has variance ≤4N, and the same bound times the single-plaquette second moment applies to every real odd local readout. For either measured scalar Y and every h≥0,
   
       c min(1, N⁻¹+h/√N) ≤ sup_x P(Y in [x,x+h]) ≤ C min(1,N⁻¹+h/√N).

2. Along any sequence with N→∞, the five finite measures μ_{s,N}(D)=P(U/√N∈D, U1+2U2=s mod 5) are tight. On every subsequence on which all five converge, their limits have bounded densities f_s which extend to entire functions on C². The resolved local probability obeys
   
       sup_{m∈Z²} | N P(U=m) − 5 f_{(m1+2m2) mod 5}(m/√N) | → 0.
   
   This includes zero limiting subprobabilities. If the signed plaquette chain S has ∂S=0 modulo five, only residue zero occurs. If the number of edges carrying a nonzero coefficient of ∂S modulo five tends to infinity, all limiting densities are f/5, with f the density of the total weak limit. Neither hypothesis concerns the mere geometric boundary after signs are forgotten.

## Proof

Write ρ=min(w)/max(w)>0. From each marked cell take the two outgoing links of its original unsigned anchor. A different plaquette uses at most one member of a pair. With fixed orientation ij, two different pairs share a physical plaquette only if their anchors differ by ±e_ν or ±(e_i−e_j). Five colors suffice. On each coordinate circle of length l≥3 choose cyclic increments 1 or 2 modulo five with sum zero, possible because [l,2l] contains a multiple of five. Sum the four circle colors after negating coordinate j. Axial steps change the color and a diagonal e_i−e_j step changes it by 2,3 or 4. Keep a color with ≥N/5 members and condition on all links outside these pairs. The conditional law factors between pairs. Every cell of each two-link table π(a,b) has probability ≥ρ¹¹/25, since at most eleven genuine plaquettes vary.

Set u_0=1,u_1=exp(it1),u_2=exp(it2),u_3=exp(−it2),u_4=exp(−it1). The phase on one such table is z_ab=u_{±(a−b+s)}A(a)B(b), with A,B unit phases from the other marked cells and fixed s. In a rectangle let D be the argument of z_11 z_22/(z_12 z_21). If z is the phase of m=Σπz_ab, choosing any unit z at m=0, then

    1−cos D ≤ 2 Σ_corners |z_ab−z|² ≤ 4(1−|m|)/min π.

The first inequality follows by telescoping the four unit factors. Rectangles of neighboring indices include all D_j=arg(u_{j−1}u_{j+1}/u_j²). All of these vanish precisely when the successive ratios are constant, giving exactly the five points H. Their linearized real differences have full rank on the antisymmetric two-variable chart: a periodic sequence with second differences zero and first entry zero vanishes. Near the five zeros, max(1−cos D_j) therefore dominates a fixed positive multiple of dist(t,H)². Compactness covers the rest. The sign and shift merely reorder the differences. Taking conditional products proves statement 1's characteristic estimate.

For the other side rotate transfer first into axis i. The pure finite link convolution has nonnegative Fourier coefficients on every link; positive spatial factors and the commuting gauge average yield a positive semidefinite transfer T. Inserting a real odd f on one crossing ij face gives K(k_j) after a normalized j-direction Fourier sum over the line. Time reversal of the oriented face, including reversal of the integrated temporal link, gives K(−k_j)=−K(k_j)*. Thus for 1≤d≤L_i−1 the nonzero-separation covariance C_i(d,k_j) is the negative of a squared Hilbert-Schmidt norm of T^((d−1)/2) K(k_j) T^((L_i−d−1)/2), divided by Tr T^L_i. The true equal-time C_i(0,k_j) is kept separately. Translation invariance and nonnegative variance give Σ_d C_i(d,k_j)≥0. Hence S(k_i,k_j)≤2 C_i(0,k_j) for every k_i. Reverse the roles, now on the fixed i line defining C_i(0,k_j), to bound it by 2 E f². The normalized 2D covariance on the marked plane is bounded by 4 E f² times the identity. Arbitrary signs and holes are allowed by Parseval. The result gives tightness of U/√N, including either coordinate individually.

Fourier inversion on T² gives the joint-atom upper C/N. The irrational ratios prove the same upper for either exact scalar. For h>0 set s=5at/(2π). The characteristic estimate on the physical real line implies an upper exp(−cN[||s||²+||βs||²]), where ||·|| denotes distance to the nearest integer. Write s=n+y, |y|≤1/2. Then y²+||βs||²≥c_β(y²+||βn||²). The two β have monic irreducible integer quadratics, so the nonzero integer (nβ−m)(nβ'−m), with m nearest nβ, proves ||nβ||≥c/|n| for each n≠0. The orbit points βn mod 1 for |n|≤K are mutually separated by at least c/(2K). Summing the Gaussian over the resulting annuli and integrating y shows

    ∫_{−T}^T |E exp(itY)|dt ≤ C N^(−1/2) (1+T/√N),  T>0.

A positive squared sinc kernel centered on any interval of length h, scaled to majorize its indicator, has Fourier transform bounded by Ch with support |t|≤2/h. This gives the upper for finite h. For the lower, a box of side C√N in the integer U-plane has probability at least one half by the variance upper. It has at most C'N lattice cells, yielding an atom ≥c/N. A real interval of length C√N similarly carries at least half the scalar mass. Covering it with intervals of length h yields the h/√N term through saturation. This proves both inequalities uniformly.

For statement 2, choose any subsequence supporting all five weak limits. In a scaled neighborhood of H_k the characteristic function Φ(H_k+t/√N) converges pointwise to Σ_s exp(2πiks/5) μ̂_s(t), using Fourier transforms with the positive sign in the exponent. The Gaussian upper is integrable on the rescaled Voronoi cells, uniformly for all k and N. The inverse five-term DFT gives individual Gaussian Fourier bounds for every μ̂_s, hence entire densities. In the exact inversion for m∈Z² put t=√N(θ−H_k) in each of the five cells, where θ is the torus frequency. Dominated L¹ convergence, uniform against unit phases exp(−it·m/√N), and the five-term DFT give the asserted factor five. No division by a small sector weight is used.

Modulo five, U1+2U2=Σ_p S_p F_p=⟨∂S,A⟩ exactly. For growing nonzero mod-five boundary choose ≥|supp(∂S mod5)|/19 links sharing no plaquette, since each link belongs to six plaquettes each containing three other links. At H_k, k≠0, each chosen link contributes a nontrivial character. Given its exterior, each of its five values has probability at least ρ⁶/5. Its character expectation therefore has modulus at most 1−ρ⁶. At H_k+t/√N with fixed t, the extra unit phase varies between link states by O(|t|/√N) from at most six marked faces. Independence after conditioning gives suppression to zero for all four nontrivial peaks. The inverse finite DFT therefore gives f_s=f/5 for each s. At exactly closed mod-five boundary the displayed pairing instead forces s=0.

## Exact gates and falsifiers

The accepted standard-library verifier audits three independent finite points of the proof.

* G01 builds actual four-dimensional link and plaquette incidences on a periodic 3×5×4×6 carrier. It tests the five-color nonintersection for each of the six orientations. A separated three-pair conditional is then built from a deterministic nonflat exterior on its 01 plane. Direct integration of all 5^6 free-link choices is compared to independently multiplied two-link Laurent histograms in the ordered pair U, with integer weights in Z[√5]. It checks both the closed signed carrier and a fixed patch with deleted and reversed cells against the mod-five external boundary, along every free assignment. All free atom weights must be positive.
* G02 builds the full antisymmetric cyclic second-difference map at torsion denominator 55, checks its kernel against the physical harmonics, verifies the exact integer Gram rank, and audits five-sector Fourier inversion on fresh integer cell weights. Any extra zero, rank loss, or incorrect alias is a failure.
* G03 checks the quadratic-norm identity for both independent native readouts on a signed rectangle of integer count pairs. It tests finite-difference resolution and unit-interval orbit separation. A zero scalar collision between distinct pairs, invalid lower norm bound, or arithmetic mismatch fires the falsifier.

A discrepancy in any case falsifies the corresponding finite voucher. The finite cases audit the analytic argument at their stated scopes. They do not sample the infinite-volume laws, establish Gaussianity, or promote the parent photon phase frontier.
