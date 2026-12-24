# An exact two-charge obstruction on isotropic four-dimensional Born tori

Public reservation #2229. The action layer is L6 finite-volume Euclidean partition ratios conditional on the explicit L4 periodic link action of Public Canon v119. This probe uses an isotropic four-torus with every circumference at least three. The comparison in #2228 concerns one carrier with a circumference of one. The integer aperture-current probabilities in #2217 and the rectangular transfer bounds in #2209 have different definitions.

## Equation and claim

For every prime p other than 2 or 5, every r≥1, and L=pʳ, take the ordinary periodic L⁴ lattice. A link field A has one freely summed value in Z₅ at each positively oriented link; f=dA is its oriented plaquette curl. Put w(f)=1+cos(2πf/5). Let Z_j be the original partition function after adding j to the 23 plaquettes based at x₂=x₃=0, for j=0,1,2. Define u=Z₁/Z₀ and v=Z₂/Z₀. We claim that no a>0, including an independently chosen a at each volume, gives both u=G₁(a)/G₀(a) and v=G₂(a)/G₀(a), where

    G_j(a) = Σ_{n≡j mod 5} exp(−a n²).

A necessary algebraic equation for this Gaussian is

    P(u,v)=u⁵+v⁵−uv+u²v²−2u³v³=0.

For the specified native Born ratios the value instead reduces to 125/2048 modulo p. This statement concerns exact finite-volume equality, not the size or sign of a real discrepancy in a thermodynamic limit.

## The Gaussian identity

Use the analytic nome X=exp(2πiτ) with Im τ>0 and let A,B,C denote Σ_{n≡j mod 5} X^(n²) for j=0,1,2, respectively. Their positive-real restriction is τ=ia/(2π). Let θ=Σ_n X^(n²), θ₂₅=Σ_n X^(25n²) and θχ=Σ_n χ₅(n) X^(n²), where χ₅ is the even quadratic character modulo five extended by zero at multiples of five. Pairing ±n gives

    A=θ₂₅,  B=(θ−θ₂₅+θχ)/4,  C=(θ−θ₂₅−θχ)/4.

We use the classical unary theta theorem in its holomorphic modular-form version, including holomorphy at every cusp. For an even primitive character ψ of conductor f and positive t, the theta series Σψ(n) exp(2πitn²τ) has half-integral weight 1/2 at level 4f²t, with the classical theta multiplier and a Dirichlet character at that level. All three series above are consequently forms on Γ₁(100) with the same multiplier: the pairs (f,t) are (1,1),(1,25),(5,1), and the Dirichlet factors on Γ₁(100) are one. In the usual theta convention the extra scalar before (cτ+d)^(1/2) is the Jacobi symbol (c/d) times ε_d^(-1), where ε_d=1 for d≡1 mod4. Its sixth power on Γ₁(100) is one. Equivalently, the sixth tensor power of the theta automorphy factor on this group is (cτ+d)³. The use of Γ₁ here avoids assigning all three forms the same character on the larger Γ₀. [Unary theta theorem, Purkait](https://wrap.warwick.ac.uk/id/eprint/50236/1/WRAP_THESIS_Purkait_2012.pdf)

The homogeneous expression H=A B⁵+A C⁵−A⁴BC+A²B²C²−2B³C³ is therefore a holomorphic modular form of integer weight three on Γ₁(100), including at the cusps. The index in SL₂(ℤ) is 100²(1−1/2²)(1−1/5²)=7200. Translation by one belongs to Γ₁(100), so the cusp at infinity has width one for this expansion. The valence bound gives an upper bound 3·7200/12=1800 on the order there of any nonzero such form. If the index is taken after adjoining −I, this is a conservative bound. Thus zero coefficients in degrees zero through 1800 suffice for a characteristic-zero identity. [Modular-form order bound](https://perso.ens-lyon.fr/francois.brunault/recherche/Sturm-bound-general.pdf)

The accepted exact verifier computes these coefficients twice. The direct calculation convolves the six literal integer residue-square counts for each monomial. The independent integer encoding packs each polynomial at radix 2⁴⁸ and looks at the lowest 1801 digits of the two positive sides. There can be no carries across these digits since six times 85⁶ is below that radix and each original theta series has at most 85 integer summands of degree at most 1800. Every requested coefficient is audited over the integers. This proves H=0 everywhere in the upper half-plane and, by division by A⁶ on the positive-real line, P(G₁/G₀,G₂/G₀)=0 for every a>0.

## Exact reduction on the original four-dimensional action

Use the real cyclotomic integer ring O=ℤ[(1+√5)/2] and scale each plaquette weight by two, writing W(f)=2+ζ^f+ζ^(−f), ζ=exp(2πi/5). Thus W(0)=4, W(±1)=(3+√5)/2 and W(±2)=(3−√5)/2. The common scale on 6L⁴ plaquettes and any overall Haar normalization cancel from the ratios. In what follows write Z_j for the unnormalized sum with W, an algebraic integer.

Because L is prime to five, a constant background t=jL⁻² mod 5 on every 23 face is cohomologous to the physical stack. Explicitly, on the (x₂,x₃) torus the difference g(x,s)=t−j1_{x=s=0} sums to zero. Set H₀=0 and H_(s+1)=H_s−Σ_x g(x,s) mod 5. This is periodic. Set U₂(x,s)=H_s 1_{x=0}. The row g+Δ₃U₂ now has sum zero for each s, so its prefix sums from x=0 give a periodic U₃ with Δ₂U₃=g+Δ₃U₂. Extend these two link components independently of x₀,x₁ with U₀=U₁=0. Their only changed curl is Δ₂U₃−Δ₃U₂=g. Translating every link configuration by this fixed U identifies the two sums bijectively up to reversing which background is called initial. This argument uses no gauge fixing or division by an orbit size.

In the constant representative the full translation p-group (ℤ/Lℤ)⁴ preserves every configuration weight. Each nonfixed orbit has cardinality divisible by p and contributes zero in O/pO. The translation-fixed configurations have one constant value in each of the four positive directions. There are exactly 5⁴ of them, all with f=0. Set V=L⁴. Six face orientations per site then give

    Z_j ≡ 5⁴ [4⁵ W(t)]^V  mod pO,
    Z₀ ≡ 5⁴ 4^(6V)  mod pO.

The second expression is a unit since p divides neither 2 nor 5. We can reduce u and v as elements of the localization inverting Z₀. Furthermore L² modulo five is either 1 or −1. Evenness of W now gives u≡u₀^V and v≡v₀^V with u₀=(3+√5)/8, v₀=(3−√5)/8. In characteristic p the map x↦x^V is an iterated Frobenius endomorphism since V=p^(4r). This step works equally in the split residue ring. The polynomial P has integer coefficients, so P(u,v)≡P(u₀,v₀)^V. With s=u₀+v₀=3/4 and b=u₀v₀=1/16, the expression u₀⁵+v₀⁵ is s⁵−5bs³+5b²s. It follows exactly that

    P(u₀,v₀)=125/2048.

This rational element of the prime field is unchanged by Frobenius and is nonzero for every admitted p. Hence P(u,v) is nonzero already in characteristic zero and cannot equal its Gaussian value. No individual partition function on a large torus has been approximated.

## Code, controls and failure threshold

The accepted standard-library verifier is verify.py. Require the two complete integer modular-form coefficient checks and the rational 125/2048 computation. Independently audit signed native incidence of the uniform/stack lift at charges 0,…,4 and sides 3,7,9,11. Enumerate small genuine translation orbits for the complete one-direction tape of period 3 and 9 with two possible link labels to check the p-group cancellation and fixed-tape counts. As a physical control use the full (L,L,1,1) carrier with 01 twist for L=3,7,9,11,13,27. On that carrier the two compact link spins factor independently and cancel. Fourier-link integration in the remaining two-dimensional gauge theory forces a single common Fourier label on all plaquettes, so the exact ratios are (2^A+2 cos(2πj/5))/(2^A+2), A=L². Test this independent closed formula against the native modular residues for both q and the sextic at each stated size. These controls do not replace the four-dimensional proof. Fail the probe if any exact assertion fails or if the reduction relies on an unsupported characteristic, sign or background equivalence.

The required scientific conclusion is limited to the specified infinite set of individual finite isotropic volumes at the original microscopic weights. Nothing here determines a bulk gap, the limiting distribution or the size of any asymptotic approximation.
