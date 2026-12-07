# P-NEUTRON-COTTINGHAM-LEPTON-1

## Question and action

Public reservation [#2283](https://github.com/mathorn1973/twist-j/issues/2283). Can a prescribed finite family of two-photon Lamb kernels determine the isovector electromagnetic nucleon self-energy subtraction moment? Can a sequence of three such kernels recover it with a controlled error and a specified ultraviolet prescription? The carrier is a continuum response function on the L6 measure layer. The target is the linear response at a fixed renormalized QCD+QED matching convention. Canon v119 requires an additional microscopic interior compression map for NEUTRON-DELTA-EM. That map is outside this probe. Differential perturbations of the continuum response do not establish a family of UV-complete QCD theories.

## Primary normalization and remaining physics

Use the Euclidean conventions of Fu et al., equations (1)–(5). Fix the elastic form factors, absorptive parts, the entire second spin-averaged amplitude, the definition of quark masses and counterterm. For the isovector difference proton minus neutron vary the first amplitude by δT₁(ν,x)=x f(x), x=Q², independently of ν. The transverse projector is −δμν+QμQν/Q². The explicit x cancels its kinematic denominator. The variation is crossing even and has zero discontinuity in ν. The tensor and the signs below refer to the same primary convention. [Fu et al., PRL 134, 071903](https://arxiv.org/pdf/2411.03141#page=2)

Put a=4m² for lepton mass m and c=Q₀/√x. With dω probability measure on the unit 3-sphere, d⁴Q=π²x dx dω. Substitution into the two original four-dimensional formulas gives

    δMγ(p−n) = −(3α/2) M[f],       M[f] = ∫₀∞ x f(x) dx,
    δE(nS;p−n) = −8πm α² |φ_n(0)|² F(a),
    F(a) = ∫₀∞ f(x) G(a/x) dx/x,
    G(t) = ∫(1+2c²)/(1+tc²) dω = 2(s+2)/(s+1)²,   s=√(1+t).

Indeed the marginal density of c is 2√(1−c²)/π, yielding ⟨1/(1+tc²)⟩=2/(1+s) by elementary integration. The two expressions concern the leading electromagnetic self-energy and leading two-photon contribution respectively. A physical hydrogen Lamb shift measures a proton observable. The input above is an independently isolated difference of baryon responses with the indicated prefactors stripped off. Changing m for the same input is a kinematic reweighting available to a continuum or lattice calculation.

Gasser, Leutwyler and Rusetsky use a different tensor basis. Their subtraction contribution contains a Q²-weighted integral of their own scalar function and a matched quark-mass counterterm. Numerical equality of the two differently normalized scalar functions is not assumed. The underlying strong/electromagnetic matching and its scale must be fixed separately. [Gasser et al., 2021, equations (6), (9), (13)](https://arxiv.org/pdf/2003.13612) · [Detailed renormalization, sections 14–15](https://arxiv.org/pdf/2008.05806#page=10) · [Fixed-pole alternative](https://doi.org/10.1140/epjc/s10052-015-3580-9)

## Finite identifiability

Allow an independent subtraction in the once-subtracted fixed-x dispersion relation. Choose s₀>0 at an allowed timelike cut threshold and use the principal branch

    E(x)=exp(1−√(1+x/s₀)),
    H(x)=E(x) ∏ⱼ(E(x)−E(xⱼ))^(2hⱼ),      f(x)=H(x)P(E(x)),

with P any real polynomial. At any finite set of nonnegative points, including x=0, take multiplicities above the required finite jets. E is bounded by e on the slit plane and decreases strictly from 1 to 0 on x≥0. The deformation is regular at zero, polynomially bounded on the first sheet and smaller than every inverse power on the positive spacelike axis. All specified jets, ultraviolet power/log asymptotic coefficients, elastic poles and absorptive data survive. Additional timelike information or a no-independent-fixed-pole Reggeon-dominance hypothesis can narrow this class. Actual QCD lattice determinations supply independent information. [Fu et al., 2025](https://doi.org/10.1103/PhysRevLett.134.071903) · [Can et al., 2025](https://doi.org/10.1103/PhysRevD.111.094513)

Let dμ=xH dx and Wₐ(x)=G(a/x)/x²=(1/x)⟨(1+2c²)/(x+ac²)⟩. Each Wₐ is strictly decreasing to zero and integrable against μ. If the finite measurements ∫P(E)Wₐdμ determined ∫P(E)dμ for every polynomial, their joint kernel would lie in the kernel of the mass functional. Finite-dimensional linear algebra then expresses the latter functional in their span. Polynomials determine finite signed measures on the compact E interval, so 1 would equal the same linear combination of Wₐ almost everywhere for μ. Full support and continuity extend this equality to x>0, contradicting the ultraviolet limit. For a single measurement the explicit P=E−∫EWₐdμ/∫Wₐdμ has zero measured response and strictly negative mass by the strict positive covariance of the two decreasing functions. This establishes insufficiency even for noiseless data and arbitrary postprocessing, within the declared class.

## Three-mass recovery

Require ∫₀¹ |f| dx/√x and ∫₁∞ x|f| dx finite. The first also bounds the infrared part of M. Then

    M[f] = lim(a→∞) M̂ₐ[f],
    M̂ₐ[f] = (4a²/7) [F(a)−10F(4a)+16F(16a)].

If ∫x^(3/2)|f| dx is finite, the absolute error is at most (405/448) a^(−1/2) times this integral. The constant is sharp. For f≥0 the estimator is below M. A signed physical p−n amplitude may have either sign. Independent worst-case errors of ε in the three normalized inputs can contribute (108/7)a²ε. Finite heavy-mass extrapolation therefore requires a controlled moment and controlled input errors.

To prove the bound put y=√(x/a), w=1/(1+√(1+y²)), h(y)=4w+w². Algebra gives G(a/x)=2y−3y³+4y⁴−y⁵h(y). The weights on y,y/2,y/4 cancel powers one and three. Their response to power four is 7/16. The normalized kernel multiplying x f dx is therefore

    K(x/a)=1−(4/7)y J(y),
    J(y)=h(y)−(5/16)h(y/2)+(1/64)h(y/4).

The estimates w(y/2)≤2w(y) and 4+w(y/2)≤(9/8)(4+w(y)) give J(y)≥(1−45/64)h(y)>0. Monotonicity yields J(y)≤(11/16)h(y)+h(0)/64≤45h(0)/64, with equality at y=0 and h(0)=9/4. These bounds prove the error, its sign and sharpness. Since yJ(y) is bounded, dominated convergence proves the version without the rate.

## Logarithmic ultraviolet terms

Work in units where x,a,b have units of momentum squared. For a fixed b>0 and known response coefficient C define M_b[f]=∫x[f(x)−C/(x+b)²]dx when this is absolutely integrable and the stated infrared condition holds. The direct limit of the original three measurements is then

    M_b[f]=lim(a→∞){ M̂ₐ[f]−C[log(a/b)+2/3−(30/7)log 2] }.

Write z=x/a. The regulator K(z)=4/(7z²)Σ w_d G(d/z), with d=1,4,16 and w_d=1,−10,16, satisfies K(z)=1+O(√z) at zero and K(z)=O(z⁻²) at infinity. The sharp cutoff contribution with η=b/a is log((1+η)/η)+η/(1+η)−1. The remaining constant is c_K=∫(K(z)−1_{z<1})dz/z, with absolute convergence. With s=√(1+t), a primitive of tG(t) in t is 4s³/3−8s+8log(1+s). Its value at zero is −20/3+8log2. At upper endpoint T the primitive is (4/3)T^(3/2)−6√T+4log T+o(1). In (4/7)Σ(w_d/d²)∫₀^(dR)tG(t)dt−log R, the two powers cancel, Σw_d/d²=7/16 and Σw_d log(d)/d²=−log2. This gives c_K=5/3−(30/7)log2. Adding the sharp cutoff's −1 gives the boxed prescription above. A scale switch b→b' raises the defined moment by C log(b'/b).

A mere f(x)∼C/x² does not ensure that this prescription converges. For any bounded measurable running coefficient ℓ on x≥x₀ with ℓ(x)→0, include in the reference a tail 1_{x≥x₀}ℓ(x)/x². It contributes ∫_{x₀}^a ℓ(x) dx/x + o(1) to M̂ₐ. For the proof, integrate [K(z)−1_{z<1}]ℓ(az)1_{az≥x₀} dz/z and apply dominated convergence. For x₀=be, ℓ(x)=D/[log(x/b)]^p with p>0, the extra term is D[(log(a/b))^(1−p)−1]/(1−p) for p≠1 and D log log(a/b) for p=1. It converges for p>1, diverges for p≤1 when D≠0, and needs the corresponding counterterm in any chosen decomposition. Any nonintegrable remainder, running coefficients at thresholds, or finite conversion terms required by a different QCD+QED prescription must be included in that prescription. The wave-packet calculation here determines no Wilson coefficients. The detailed primary analysis explicitly discusses a double logarithm from the order-g² Wilson coefficient and the associated mass renormalization, and the regularization matching caveat before dropping subleading corrections in its phenomenological estimate. [Gasser et al., equations (74)–(78)](https://arxiv.org/pdf/2008.05806#page=11)

## Prospective computation, prior exposure and falsifiers

The general argument, rational identity for G, stability estimate and constant-tail conversion were explored before registration. The original numeric study uses different moment nodes, point masses and numerical angular quadrature. No new formal gate in this directory has been run. Primary articles and the published mass-splitting context are already known. The present independently implemented verifier uses Python standard-library rational and integer operations. It uses no randomized, fitted or secret data.

1. **Spherical response.** Compute 24 Taylor coefficients from the beta recursion for independent S³ moments and compare with the algebraic kernel generated from s²=1+t. Check transversality, the trace and the temporal contraction on 15 independently generated rational unit four-directions, in the displayed normalizations.
2. **Analytic null jets.** Set s₀=1 and fix E-levels 1, 2/3, 1/5 and 3/7 of orders 2,4,2,2. Test strict multiplicities. Compute the resulting mass in exact rational arithmetic by exponential moments and separately with derivatives of a beta integral.
3. **Finite observation.** For three masses squared parameters a=2,7,19 and four virtualities x=1,5,9,23, construct the complete observation matrix with the mass row. Bound its determinant by exact outward square-root intervals and confirm an entire nonzero signed bin of width 10⁻¹². This finite four-point example tests linear independence separately from the continuum proof.
4. **Three-mass filter.** Verify the powers, sharp constant and noise factor exactly. Check the rationalized kernel against 141 different rational parameters i/19, 2≤i≤143, i≠19, accounting for any symmetry-related points on the parametrized positive half-branch.
5. **Ultraviolet conversion.** Differentiate the independent primitive at 132 rational arguments. Derive both coefficients of the smooth-to-pole-subtraction conversion using rational/log(2) pairs. Verify that the exact 1/log correction contributes a further log(2) on each of nine successive dyadic intervals in log(x/b).

A mismatch in any equality, bound, nonzero jet, determinant interval, or cross-architecture output fires the computational falsifier. A counterexample satisfying the displayed functional hypotheses fires the analytic falsifier. A split-convention change, missing ultraviolet tail, removal of the permitted independent subtraction by an additional physical hypothesis, or use of total atomic levels without the stated isolation changes the inference. No native neutron value, Canon status promotion, measured-tier comparison or universal reconstruction uncertainty is proposed. The verifier, hashes and public pin precede the first formal run.
