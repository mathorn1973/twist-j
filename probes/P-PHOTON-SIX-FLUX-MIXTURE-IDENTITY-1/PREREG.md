# Five native flux backgrounds test a fluctuating scalar stiffness on one four-torus

Reservation #2249. The L6 observables are ratios of exact finite-volume Euclidean partition functions of the L4 periodic link action in Public Canon v119. Every side has the same length L. This comparison uses several simultaneous native Z₅ twists on the same carrier. Earlier comparisons used two single-direction twists on one volume (#2232, #2238, #2245) or one distribution across different volumes (#2248).

## Equation, carrier, and physical alternatives

Use all native Z₅ links on the periodic cubic cell complex (ℤ/Lℤ)⁴, including each separate positively oriented edge and face when L=2. Write F=dA and w(k)=1+cos(2πk/5). For each 2-form ij in the order (01,02,03,12,13,23), add q_ij to its plaquettes at x_i=x_j=0, for every complementary position. Every joint source is a closed two-cochain modulo five. Let M(q)=Z(q)/Z(0) for this unmodified Born action with the indicated external sources. Fix the following distinct probes, plus the same zero reference.

| Label | q |
| --- | --- |
| M50 | (1,1,1,1,1,0) |
| M05 | (2,2,2,2,2,0) |
| M11 | (0,1,−2,0,0,0) |
| M22 | (0,1,−2,1,−2,0) |
| M33 | (1,1,−2,−2,−2,−1) |

Define D=M50+M05−M11+M22−2M33. We claim D≠0 for every L=pʳ, where r≥1 and p is any prime other than five. For odd p, D=125/2048 in the appropriate residue ring. For p=2, its integer dual numerator is 2 modulo 4. In either case |D|≥4^(−6L⁴).

The competing law has a single fluctuating scalar stiffness c, shared by the six flux components of an isotropic diagonal periodized Maxwell action at this one volume. For j modulo five put G_j(c)=Σ_{m≡j mod5}exp(−cm²), u=G₁/G₀ and v=G₂/G₀. At fixed stiffness its joint normalized response factors as uᵃvᵇ for a components of absolute type 1, b components of absolute type 2. Hence M_ab=∫uᵃvᵇdν with one normalized measure for all five experiments. This covers any probability on normalized components and mixing unnormalized products with a nonnegative measure μ satisfying 0<∫G₀(c)⁶dμ<∞. In the latter case dν=G₀⁶dμ/∫G₀⁶dμ. A common charge-independent oscillator normalization can be absorbed in μ. The normalized c=0 limit (u,v)=(1,1) and the infinite-stiffness limit (0,0) can be included as atoms. The raw Gaussian at c=0 diverges. No matching of distributions at different L is imposed.

For each finite c>0 the theta identity is P(u,v)=u⁵+v⁵−uv+u²v²−2u³v³=0. One full proof with the exact modulus-five theta conventions and original sources is [the frozen theta proof](https://github.com/mathorn1973/twist-j/blob/5b78f9e1a0271db07a162f05ca3745032b9d57b5/probes/P-PHOTON-ISOTROPIC-TORUS-GAUSSIAN-OBSTRUCTION-1/PREREG.md). Specifically take the nome exp(2πiτ) with Im τ>0, τ=ic/(2π). A=G₀, B=G₁, C=G₂ are combinations of the untwisted unary theta, its argument 25τ, and the unary theta of the even quadratic character mod 5. They have the same weight-1/2 multiplier on Γ₁(100). The homogeneous sextic AB⁵+AC⁵−A⁴BC+A²B²C²−2B³C³ is holomorphic on this group with integer weight three. Its width at infinity is one and its SL₂(ℤ) index is 7200. The order bound is at most 1800. The verifier checks the integer coefficients through degree 1800 via carry-free packed arithmetic. Division by A⁶ on the positive-real nome gives the displayed identity, extending to the two endpoints by continuity. Integrating gives D=0 for every proposed mixture. This equality even holds for a single finite signed mixing law of total mass one.

## Odd prime powers on the physical lattice

For p odd and p≠5, replace the stack background by constants t_ij=q_ij L⁻² modulo five. Both have the same six periods. An explicit link primitive for each difference is constructed by integrating on its (i,j) coordinate torus: g(x,y)=t−q1_{x=y=0} sums to zero there. Define H₀=0, H_{y+1}=H_y−Σ_xg(x,y). Set U_i(x,y)=H_y1_{x=0} and U_j(x,y) equal to the x-prefix sum of g+Δ_jU_i starting at zero. Both are periodic; Δ_iU_j−Δ_jU_i=g. Extend independently of the remaining coordinates with the other link components zero. The sum of the six such primitives changes precisely the six requested backgrounds. Shared physical links add linearly. A shift in the full link sum is a bijection.

The constant source is invariant under every torus translation. Reduce the unnormalized sums in ℤ[ζ₅,1/2] modulo p. Each nonfixed translation orbit has cardinality divisible by p and contributes zero. The remaining fields assign one constant to every link in a given direction, giving 5⁴ configurations with F=0. The zero sum becomes 5⁴2^(6V), V=L⁴, which is invertible modulo p. Since L²=±1 mod5 and w is even, each of the five native M_ab reduces to (αᵃβᵇ)^V where α=(3+√5)/8 and β=(3−√5)/8. Frobenius in this ring, including when its residue splits, gives D≡P(α,β)^V. With α+β=3/4 and αβ=1/16, the powers α⁵+β⁵=(α+β)⁵−5αβ(α+β)³+5(αβ)²(α+β). Thus P(α,β)=125/2048, unchanged by Frobenius and nonzero mod p.

## Dyadic proof with the original ternary currents

The exact finite Fourier expansion of w has coefficients proportional to (2,1,0,0,1). Summing physical links enforces ∂n=0 mod5 on n_p∈{−1,0,1}. Each admissible configuration has integer weight 2^z where z counts zero faces. In a source q it gains the phase ζ₅^(Σq_ij h_ij), with h_ij the sum of n_ij over the two complementary coordinates in the stack. For the zero source their total is T>0 and the normalized denominator is T. Translation preserves the phase because the translated closed source is cohomologous to its original representative.

For L=2ʳ reduce the weighted numerator TD in ℤ[ζ₅] modulo four. An orbit of cardinality at least four then vanishes. For orbits of size one or two the translation stabilizer repeats any zero over at least L⁴/2≥8 different faces of a given orientation. Thus only full-sign fields need be kept. Constant fields have six signs. Every nonconstant period-two field has exactly one index-two stabilizer, specified by one of the fifteen nonzero d∈F₂⁴ via t=d·x. Its six ordered pairs n_f(0),n_f(1) are signs. Each link divergence is an even integer between −6 and 6, so congruence to zero mod5 requires ordinary zero. In any stack the quotient contains H=2 sites when some complementary coordinate k has d_k=1 and H=1 otherwise. Its flux is L² times the mean of the H signs in F₅. Since L²≡±1 mod5 this global sign can be dropped after pairing n and −n.

For an independent calculation let k_ij=(n_ij(1)−n_ij(0))/2 and form the skew matrix K with these upper triangular entries. The closure condition is Kd=0 over ℤ with d entries zero or one. A flipped face k_ij≠0 must have an active complementary direction: otherwise d is supported inside {i,j}, and the two corresponding rows of Kd force k_ij=0. Consequently each flipped face has zero mean flux. Each unflipped face gives an independent sign contributing χ(q)=ζ₅^q+ζ₅^(−q). Summing over the unflipped signs multiplies these factors across their axes, and there are 2^(6−support(k)) possibilities. Enumerating k∈{−1,0,1}⁶ with k≠0 and d≠0 satisfying Kd=0 gives the table. The trivial case is included exactly once.

| Weight of d (0 marks constant fields) | Number of fields | TD contribution |
| ---: | ---: | ---: |
| 0 | 64 | 0 |
| 1 | 1792 | 500 |
| 2 | 1344 | 250 |
| 3 | 544 | 0 |
| 4 | 88 | 0 |

A separate literal sum of all 2¹² two-site signs for each d followed by subtraction of the extra constant fields gives the root-of-unity coefficient vector (600,−150,−150,−150,−150). Its value is 750, in agreement with the table. Thus TD≡750≡2 modulo four. No inversion of the even integer T has been made.

## Real separation and resources

The cyclotomic substitution ζ₅→ζ₅² sends each Z(q) to Z(2q) by the full link-variable bijection A→2A. The first two listed sources are interchanged up to overall sign. For the next two, e₀→e₀, e₁→e₁, e₂→e₃, e₃→−e₂ carries q to 2q in the exterior square. For the last one, the cycle e₀→e₁→e₂→e₃→e₀ does so. These signed coordinate permutations are isometries of this periodic lattice, including the translated representatives of the same stack. All real partition weights and their combination yield a rational D, and TD is a rational algebraic integer, hence an integer. It is nonzero in the specified volumes. Discarding all closure constraints gives T≤(2+1+1)^(6V)=4^(6V). Therefore |D|≥4^(−6V). At least one of the five physical ratios differs from any predicted common-mixture ratio by at least 4^(−6V)/6.

Six components are minimal for a universal nontrivial linear identity involving moments of the isotropic scalar-mixture class after collecting equivalent monomials. Along the physical branch as u→0 one has v/u⁴→1 by the leading Gaussian terms. Set t=u⁵ and v=u⁴z(t). Dividing P by u⁵ gives z=1+t z²−2t²z³+t³z⁵. Its derivative in z at (t,z)=(0,1) after moving z to the left is 1, hence it has the unique analytic solution with z(0)=1. Over F₁₀₁, the Taylor coefficient matrix for all 21 monomials uᵃvᵇ with a+b≤5 through order 20 has rank 21. For the 28 monomials of degree ≤6, coefficients through order 29 have rank 27. Nonzero minor modulo 101 implies the same lower rank in characteristic zero and over the reals. Together with P this proves the exact ranks. The argument does not bound the number of sources necessary for a different inequality test.

## Code, controls, systematics and falsifier

The accepted verifier is the accompanying verify.py using Python's standard library. Freeze the packed theta check, the two independent dyadic enumerations and exact counts above, closure and field symmetries, the Taylor ranks, an exact rational odd-prime residue, and native simultaneous 4D curls from the six explicit periodic primitives at sides 3, 7 and 9. Fail if any of these disagrees, or if any orbit multiplicity, charge label, mean parity or mixture weighting is incompatible with the definitions. The charge-zero reference and five listed measurements are fixed. The upper error budget is purely exact algebraic finite-volume arithmetic. The theorem leaves open L divisible by several primes or a power of five, unrestricted correlated tensor stiffnesses, added topological couplings, any quantitative uniform separation as L→∞, and the massless phase of the original action.
