# Expansion budget for a long-wavelength Floquet instability

## Physical model and scope

[Reservation #2292](https://github.com/mathorn1973/twist-j/issues/2292), Public Canon v119 at 25a055708bdc3342d6ccd387dbb29b7a02bdfdea. This is an external L6 comparison for DE-CONFORMAL-WEIGHT. Consider a single canonical real scalar of unit kinetic coefficient, an autonomous smooth potential, and an open regular well of periodic orbits of positive energy density E, with two simple turning points. Its homogeneous oscillator is studied in two specified experiments. First, at each fixed E, the microscopic field perturbation in flat spacetime has real physical wave number k and Hill equation δφ''+[V''(φ(t))+k²]δφ=0. Second, the background changes according to leading-order adiabatic, cycle-averaged, homogeneous Friedmann continuity, with N=log a as time coordinate. The identities below are exact in the averaged system and in the separately frozen Floquet experiment. Their use for an expanding microscopic universe would require scale separation, gravity, redshifting modes and a matter coupling.

A known result relates long-wave instability to the orbit-period derivative. We derive the sign and its coefficient in our conventions, then ask for the optimal accumulated cost of keeping a prescribed pressure within a corridor over N e-folds. [Johnson and Kamionkowski, 2008](https://arxiv.org/abs/0805.1748). The inverse-period construction uses the classical Abel formula. [Asorey et al., 2007](https://arxiv.org/abs/0707.4465). V119 supplies a specific candidate density slope Δ=1/5, equivalent under the averaged continuity law to w=−14/15. We test this as an input; it is not a derivation of a TWIST-J dictionary.

## Measured Floquet slope

Write I(E)=∮ φdot dφ=∫₀ᵀ φdot² dt and T=I'(E). Cycle-averaged pressure is p=I/T−E. At k=0 choose fundamental solutions y₁=φdot and y₂=∂E φ at fixed t, with the same transversal field value at t=0. Their Wronskian is one by differentiating the initial kinetic energy. The monodromy in this column basis is M₀=((1,−T'),(0,1)), from differentiating periodicity. For λ=k², variation of constants gives

    M'(0)=M₀ K,    K=((∫y₁y₂,∫y₂²),(−∫y₁²,−∫y₁y₂)),
    tr M(λ)=2+λ I T' + O(λ²),    det M(λ)=1.

A prime on M refers to λ and on T to E. The nonnegative growth rate μ=T⁻¹ log spectral_radius M satisfies lim_{k→0} μ²/k² = max(S,0) where S=I T'/T²=−dp/dE. At T'=0 the transfer is the identity at zero wave number. The determinant identity forces the k⁴ term of its trace to be −det K=−[(∫y₁²)(∫y₂²)−(∫y₁y₂)²]<0 by linear independence. This gives a stable small nonzero band even in the degenerate case. For S<0 the leading trace is already below two. These are statements about the actual oscillator's field perturbation.

## Sharp corridor bound including attainability

Assume 0<b=−p/E<1 throughout the observed energy interval. From dE/dN=−3E(1−b) we get db/dN=3(1−b)(b−S). For any two times N₀<N₁ set n=N₁−N₀ and logit b=log(b/(1−b)). Integration gives the exact signed history identity

    ∫ S/b dN = n−[logit b(N₁)−logit b(N₀)]/3.

For a closed trimming range 0<b₋≤b≤b₊<1 define ncrit=[logit b₊−logit b₋]/3. The least possible normalized instability cost ∫ lim(μ²/k²)/b dN is exactly max(0,n−ncrit) over all these smooth wells and histories. In particular a stable trajectory cannot stay in this range longer than ncrit. For the target b=14/15 and tolerance 1/100, ncrit=log(6509/4709)/3, approximately 0.10790342 e-folds.

The lower bound follows immediately by dropping the negative part of S and by monotonicity of logit. To attain zero up to and including ncrit when b₋<b₊, take V=V₀+m²φ²/2 with V₀>0: p=−V₀, S=0 and logit b advances at speed three. Start at b₋ and stop at n. The nonzero cost minimum at n>ncrit follows by construction. Put c=ncrit/n in (0,1), choose b(E)=K E^(−c) for some K>0 and follow the interval b₋→b₊. Then I=C(E^c−K)^(1/c) with C>0 gives p=−bE, positive period T=I', S=(1−c)b>0 and logit b grows at speed 3c. Its cost is n−ncrit. For the collapsed range b₋=b₊=b₀ the choice I=C E^(1/(1−b₀)) on a compact positive-energy interval gives S=b₀, cost n. The endpoints can be chosen to give any specified duration.

All these interval prescriptions come from regular smooth microscopic wells. To see this, let E* be the lower standardized energy of the chosen interval. Continue its analytic period a short distance below E*, smoothly cut its nonnegative derivative to zero, and match T(E*) by integration. Choose the transition short enough that the constant period T₀ below the transition is positive and that its transition integral is less than I(E*). Select the minimum energy E_min below the transition so that ∫ from E_min to E* of T is exactly I(E*); the remaining free interval has constant positive period. Its minimum tends, as the transition narrows, to E*−I(E*)/T(E*)=b(E*)E*>0. The upper period can likewise be continued positively with nonnegative derivative. The inverse turning-point width is

    W(U)=1/(π√2) ∫_{E_min}^U T(E)/√(U−E) dE.

Integration by parts shows it has positive derivative wherever U>E_min since T(E_min)>0 and T'≥0. Taking symmetric turning points ±W/2 gives a smooth well, exactly quadratic near its minimum. The forward period √2∫ W'(U)/√(E−U)dU recovers T since the two Abel kernels convolve to π. This constructs equality in the class of smooth potentials without a cusp at the minimum.

## A single crossing and the constant target

On an open interval with Δ=1/5 throughout, S=14/15 and μ/|k| tends to √(14/15). A single crossing of the same background value need not give this response. In V(φ)=tanh²φ, E=1−s² with 0<s<1, the exact orbit is sinh φ=√(1−s²) sin(√2 s t)/s. Its period is T=√2π/s, and integration from the minimum gives I=2√2π(1−s). Consequently b=(1−s)/(1+s), S=1/s−1. At s=1/29 the same b gives S=28, while the offset harmonic crossing gives S=0. These comparisons are in the frozen physical linear perturbation; they make no claim about a gravitationally dressed cosmological Floquet exponent.

## Registered calculations and failure conditions

The sole verifier is verify.py, 4118 bytes, SHA-256 a0052464ba5f890b16c0d24bff5f618089ebf798c07bfd4051fe13d4ae0cba73. The analytic derivation and target values above are disclosed pre-pin exploration; the two direct Linux integrations and the listed exact tests are prospective.

1. Directly integrate both independent microscopic Hill solutions and their first k² variations over a full period for the four specified tanh-squared orbits and a harmonic control. Compare trace, determinant and tested signed slope. Average kinetic energy on the actual orbit separately. The short numerical fixtures use the tolerances and steps stated in the verifier. The theorem itself uses the exact monodromy identity.
2. Check the quartic sign against the exact harmonic trace, the odds factor against rational arithmetic, and the closed optimal action on sixteen nontrivial rational fixtures plus constant-target cases.
3. Independently compose the forward and inverse width integrals on nineteen period monomials with exact beta coefficients.

An incorrect monodromy convention, mismatch of the pressure or Wronskian normalization, counterexample in the stated smooth class, violation of the integrated bound, failure of smooth attainability or failed registered comparison falsifies the respective gate. No observational dataset, phase selection or fit is involved. Compare stdout byte for byte on two independent clean Linux checkouts after public pin readback.
