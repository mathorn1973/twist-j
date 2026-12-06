# A true zero-transfer vacuum atom for two magnetic readouts

Claim [#2280](https://github.com/mathorn1973/twist-j/issues/2280). Public Canon v119, activation 25a055708bdc3342d6ccd387dbb29b7a02bdfdea. Proposed status T from the proof below. The formal gates are new arithmetic and finite geometry checks of this proof.

## Equation and carrier

Use the original untwisted Z5 gauge theory with plaquette weight w(s)=1+cos(2πs/5) and normalized Haar on every link. The spatial slice is a periodic three-dimensional rectangular lattice, all three side lengths at least three. Time is infinite after taking the Perron limit at fixed spatial size. In one consistently oriented copy of each spatial plaquette let θ_p=2π(dA)_p/5 and take any complex coefficients c_p. For f(s)=sin(s) or f(s)=tan(s/2), separately, the sensor O=Σ_p c_p f(θ_p) has vacuum measure μ_O under the normalized physical transfer. Thus C_O(n)=∫rⁿ dμ_O(r), n=0,1,… and 0≤r≤1. The weight μ_O({0}) is measured in the equal-time norm and is absent from every strictly positive time lag.

Set ρ=(3−√5)/8 and b=ρ¹³(2/3)⁴/208. The conclusions are

    μ_sin,O({0}) ≥ (b/4096) Σ_p |c_p|²,
    μ_tan,O({0}) ≥ (49b/64) Σ_p |c_p|².

The statements hold separately for all three magnetic orientations and their complex linear combinations for either choice of f. Fourier transformation gives a matrix lower bound at every lattice momentum. In any joint momentum and transfer-ratio weak limit of local vacuum spectra, the portion at r=0 dominates the same constant times Haar momentum measure times the three-dimensional identity. The comparison is in the positive measure order.

## Transfer and signs

On the gauge-invariant functions of the spatial link configurations the physical transfer is T=√W K √W, W=∏_{spatial p}w((dA)_p). K convolves each link by w. Its multiplier on an electric character is the product of 1 for zero link frequencies, 1/2 for ±1, and 0 for ±2. On the full link space these formulas apply before restricting to Gauss-invariant functions, where characters have mod-five divergence zero. The entrywise strictly positive transfer has a unique positive normalized Perron vector ψ, automatically gauge invariant. Write v=ψ/√W and g=Wv, so λv=Kg and ∫Wv²=1. All the Fourier coefficients of v are nonnegative real. Indeed KW preserves the cone of such coefficients because K has nonnegative multipliers and W nonnegative Fourier coefficients. Its normalized powers on the constant function converge to a positive multiple of v since KW is similar to T and the Perron root is simple and dominant. These observations use the finite transfer described in [#1104](https://github.com/mathorn1973/twist-j/pull/1104).

Since W is invertible, Ran T=√W Ran K on the physical space. Thus the squared distance of Ov to Ran K in the W-weighted norm is precisely μ_O({0}). We use witnesses orthogonal even to the unrestricted ternary Fourier subspace. Every witness below is itself gauge invariant, since averaging independently over the four marked links commutes with gauge translation and the plaquette phases are invariant.

## One four-link block

Fix p and its four distinct edge links B. Write W=W_ext W_B with W_B the product of all spatial weights touching B. Their number t is at most 13 since each of four edges has four incident faces and p was counted four times. Write m=(min w)^t, define a₀(x)=∫_B v and a_j(x)=∫_B exp(−ijθ_p)v, with x the exterior links. The factorized positive convolution K_B gives |a₁|=|a₋₁|≤a₀/16 pointwise. More explicitly v(B,x)=∫ K_B(B−y)h_x(y)dy with h_x>0, all normalization absorbed into h_x and ∫h_x=a₀. Jensen with h_x/a₀ and ∫w²=3/2 gives ∫_B v²≤(3/2)⁴a₀². Consequently

    I_p=m∫ W_ext a₀² ≥ ρ¹³(2/3)⁴,

using W_B≤2ᵗ and ∫ Wv²=1. Only the four-edge dependence has entered this estimate.

For the tangent use u_p=exp(2iθ_p)·m a₀/W_B. For the sine use u_p=sin(2θ_p)·m a₀/W_B. In both cases ||u_p||²_W≤I_p since m/W_B≤1 and the phase has modulus at most one. Upon cancellation of W_B every inner product against a ternary Fourier vector vanishes by integration on B. Also ⟨u_p,v f(θ_q)⟩_W=0 for q≠p. At least one of the four marked links is absent from q and v is ternary on it, while u_p tests frequency ±2 on that link.

For ζ=exp(iθ_p) the native identity i tan(θ_p/2)=ζ−ζ²+ζ³−ζ⁴ leaves a₁+a₋₁−a₀ at tested frequency two after the factor i. It is real and at most −7a₀/8 pointwise. Hence |⟨u_p,vO⟩_W|≥(7/8)|c_p| I_p for the tangent.

For the sine the integration of sin(2θ_p)sin(θ_p)v on B gives (a₁+a₋₁)/4 since the frequency-three term is forbidden on B. Its sign need not be controlled at every exterior. Set h=(W/w_p)v, with all Fourier coefficients nonnegative by convolution, and hold an arbitrary exterior Fourier index fixed. On the five internal electric frequencies j∂p write h_j for its coefficient with this exterior. Then g_j=h_j+(h_{j−1}+h_{j+1})/2 gives g₁+g₋₁≥g₀ coefficient by coefficient. In v=Kg/λ the exterior multiplier is common and the two shifted internal multipliers are 1/16. Thus a₁+a₋₁ dominates a₀/16 in Fourier coefficients. W_ext a₀ has nonnegative coefficients as well. Integration against it yields |⟨u_p,vO⟩_W|≥|c_p| I_p/64.

## Orthogonality and bulk limit

Place p and q in conflict if a spatial weight touches both their edge blocks. Including p, there are at most 13·4·4=208 conflicting marked faces, by choosing a face touching B, an edge of that face and a marked face containing this edge. Greedy coloring therefore uses at most 208 colors. When p,q do not conflict, their witnesses are orthogonal in the W norm. After cancelling W_B for p, the remaining weight, the factor a₀ of p, the gauge phase of q and 1/W_{B_q} are independent of the B links. The one remaining factor, the Haar average of v on B_q, is ternary on every B link; the frequency-two test integrates to zero. This argument applies to the two families of witnesses separately. Within a color apply Bessel in (Ran K) orthogonal complement, with the color carrying the largest sum of |c_p|². The one-block norm and inner product bounds give the two constants stated above.

For a normalized Fourier plane wave of the chosen polarization this inequality gives the claimed matrix estimate at each lattice momentum. Equivalently, the finite local matrix spectral measure restricted to r=0 dominates b_f times normalized counting measure on the momentum grid times identity. The family of remainders obtained by subtracting b_f times the grid measure times the point mass at r=0 is positive. Positivity persists under weak limits and normalized grid measure converges to Haar when all spatial lengths diverge. These first two constants apply to the readouts individually. [#2231](https://github.com/mathorn1973/twist-j/pull/2231) found exact contacts for the sine on a thin carrier. The interior energy bounds for the local sine and tangent [#2235](https://github.com/mathorn1973/twist-j/pull/2235) and [#2247](https://github.com/mathorn1973/twist-j/pull/2247) concern transfer ratios strictly between zero and one. A Ward contact in a source Hessian is a distinct object. The present atom constrains the full equal-time magnetic signal and its loss after the first lattice step. It leaves the infrared mass and dispersion open.

## A joint six-channel floor

One can allow arbitrary, independently chosen coefficients in O=Σ_p[a_p sin θ_p+b_p tan(θ_p/2)]. The combination has a uniform bound μ_O({0})≥κ Σ_p(|a_p|²+|b_p|²), so no interference can remove its contact. A conservative explicit κ follows below. For just this section a_p and b_p denote sensor coefficients and a₀ still denotes the local Haar mean of v.

For each marked canonical p choose its translate by one step in the smaller of its two direction indices and reverse the sign of this translated face q. Then the oriented boundaries agree on their only shared link. Set B to the seven links of p∪q, use the same m,W_B,W_ext,a₀,I_p construction as before, and take the real witness

    u_{pq}=sin(2θ_p+θ_q) m a₀/W_B.

Its three private links of p have frequency of modulus two. Any other elementary face contains at most one such link, so all other elementary readouts vanish in its inner product with vO. The witness also annihilates the entire ternary range. Multiplication by sin θ_p leaves cos(θ_p+θ_q) or cos(3θ_p+θ_q). The former is forbidden on the common link, the latter on the private links. Since tan(θ_p/2)=2sin θ_p−2sin(2θ_p) on the five clock values, its only remaining product is −cos θ_q+cos(θ_q−θ_p). The first term, after integration with W_ext a₀ as in the single-plaquette sine estimate, contributes at least I_p/32 in absolute value and has fixed negative sign. The Fourier multiplier at q−p has six nonzero link components and its shared component vanishes. Positive convolution bounds the second term in modulus by I_p/64. Thus |⟨u_{pq},vO⟩_W|≥I_p |b_p|/64 independently of every sine coefficient.

Here I_p≥I₇=ρ²⁸(2/3)⁷ since at most 28 spatial weights touch seven links. The p→q choice translates the family of faces bijectively in each orientation. A given link is in at most eight marked pairs. The same conflict and orthogonality proof now uses at most 28·4·8=896 colors. Consequently μ_O({0})≥c₇ Σ_p|b_p|², c₇=I₇/(896·4096).

Return to the single sine witness and put I₄=ρ¹³(2/3)⁴. Since |tan(θ_p/2)|<4 on the native clocks and v>0 has Haar mean a₀ on the four links, its same-plaquette contribution to this test is at most 4I_p. The triangle inequality, followed by Bessel separately in all 208 colors, gives

    Σ|a_p|² ≤ 8192 [208 μ_O({0})/I₄ +16 Σ|b_p|²].

Hence κ=1/[8192·208/I₄+(1+8192·16)/c₇] works. The dominated positive matrix measure argument now applies to the full six-channel joint vacuum spectrum, including its cross spectra. This lower bound is conservative. It is independent of volume, momentum and the relative phase of the two sensors.

## Prospective arithmetic gates, systematics and action

G01 generates spatial plaquettes directly on 3×3×5 and 5×4×3 tori. It tests that the marked quartet identifies a unique plaquette even across each seam, that each touching set contains 13 faces, that the conflict relation from two successive incidence neighborhoods includes at most 208 faces including its center, and that separately constructed greedy colors have disjoint weight factors in each color.

G02 checks the tangent alias as a polynomial identity in the group algebra of order five, the exact sine block pairing, the conditional Fourier domination of the sine for every basis input h_j, the local positive-kernel ratio 1/16 and the Haar norm bound (3/2)⁴. It uses all four cyclic translations of a nonzero Fourier label for the one-link factor and each basis vector for the five-element source profile.

G03 puts two separated copies of a plaquette phase on an auxiliary normalized five-by-five torus. A nontensor ternary v, nonconstant separable positive W_B, and a nuisance sensor touching both blocks test the weighted Gram projection directly. The auxiliary nuisance in this arithmetic check carries frequencies one in each phase and is evaluated separately, with its own stated behavior; the exact physical support exclusion in G01 uses all four links. Orthogonality under nonconstant weight and squared projection norms for independent physical packet coefficients are tested with exact field arithmetic. The fixture is a check of the algebra of the witnesses; it supplies no physical constants.

G04 measures both native sensors anew on a physical 2×1×1 spatial companion with infinite time. On either transverse two-site spin ring the two oriented spatial bonds give W=w² on the clock difference, the neutral temporal multiplier is 1,1/4,0,0,1/4, and the other spin and axial spectators stay in their Perron states. The neutral Perron before multiplication by √W is v=1+c(ζ+ζ⁻¹), 32c²+17c−4=0, c>0. The odd positive-support range is one-dimensional with basis √W sin θ. The fraction of the whole equal-time response at r=0 is

    1 − |∫Wvf sin θ|² / [(∫Wv² f²)(∫W sin² θ)].

Compute both fractions and enclose each in a unique open interval of width 10⁻¹⁰ strictly between zero and one. Verify that the two-sensor odd contact Gram has rank exactly one. The two-site companion is outside the bulk theorem; its cancellation direction illustrates the importance of specifying the readout. Earlier winding spectroscopy on this geometry [#2269](https://github.com/mathorn1973/twist-j/pull/2269) measured different matrix elements.

G05 builds the seven-link marked pairs for every face of a 3×4×3 torus. It exhausts all nonzero admissible local Fourier labels induced by the two sine factors, checks their forbidden or six-link signatures and rules out every other elementary face as a contributor on the three private links. It verifies the local sign pair using the exact cyclic source profiles and the factor 1/64, and constructs a simultaneous legal coloring with ≤896 colors.

The exact constants, hypotheses and five gates were fixed before execution. During preparation the analytic proof and witness constructions were independently checked. Earlier checks of thin-carrier spectra used distinct readouts, momenta or sectors. L4 fixes the physical finite transfer and carrier. L6 fixes the two readouts, the zero-eigenvalue spectral projection and its equal-time normalization. A failed identity, empty claimed atom, crossing of the fixed open endpoints, nonzero stderr or cross-architecture stdout mismatch fires the respective gate. No sampling data enter.
