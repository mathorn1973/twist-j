# Positive mixtures of stiffnesses and an exact crossover at four time slices

Public reservation #2244. The predecessor P-PHOTON-POSITIVE-STIFFNESS-MIXTURE-TUBE-1 (#2240, disposition #2243) stopped with zero stdout on both formal Linux runners. Its ordered determinant formula had the opposite overall sign. This new pin defines Res(P,K) both as the determinant of multiplication by K modulo monic P and by the descending-coefficient Sylvester matrix with the shifted rows of P first. For example Res(v−3,v³+1)=28 and at u=2 both exact determinants are +221341588225306836811096522752. The L6 target comprises two finite-volume external flux partition ratios, conditional on the explicit original L4 periodic Born link action. A charge-independent positive measure over the stiffness parameter is an additional comparison hypothesis.

## Questions and carrier

Write G_j(a)=Σ_{m≡j mod5}exp(−am²) for 0<a<∞. An allowed mixture is a nonzero positive measure μ with 0<∫G₀dμ<∞, using the same μ at both charges. Its pair is u=∫G₁dμ/∫G₀dμ, v=∫G₂dμ/∫G₀dμ. We claim the exact class is

    0 < v < u < 1  and  P(u,v) ≤ 0,
    P(u,v) = u⁵+v⁵−uv+u²v²−2u³v³.

Equality is a single stiffness; every interior pair is realizable by two distinct finite positive stiffnesses. These stiffnesses and their common weights may depend on the sampled geometry.

On each native four-dimensional torus (2,2,n,1), n≥1, sum all periodic Z₅ link fields with plaquette weights w(f)=1+cos(2πf/5). Add q modulo five to the 23 plaquettes at x₂=x₃=0, for every x₀,x₁. For its physical R_q=Z_q/Z₀ the prediction is that (R₁,R₂) excludes every such mixture at n=1,2,3 and has an exact two-component positive mixture at every n≥4. This is a fixed transverse section with a compact direction; the previous single-Gaussian exclusion for finite tori in #2238 has another quantifier. The time direction of the transfer below is axis 2.

## The Gaussian boundary

For each a the pair satisfies P=0. In more detail, with X=exp(2πiτ) and Im τ>0, the three square-exponent series A,B,C for residues 0,1,2 are linear combinations of θ(τ), θ(25τ) and the unary theta of the even quadratic character modulo five. They are holomorphic weight-1/2 forms on Γ₁(100) with the same theta multiplier. Its sixth power gives the integer-weight-three automorphy factor on this group. Hence H(A,B,C)=A(B⁵+C⁵)−A⁴BC+A²B²C²−2B³C³ is a holomorphic weight-three form. The degree bound at infinity is 3·7200/12=1800 from the index in SL₂(Z) and cusp width one. The verifier checks all coefficients through degree 1800 exactly by positive integer packing. Restrict τ=ia/(2π) and divide by A⁶. [Complete theta derivation and conditions](https://github.com/mathorn1973/twist-j/blob/5b78f9e1a0271db07a162f05ca3745032b9d57b5/probes/P-PHOTON-ISOTROPIC-TORUS-GAUSSIAN-OBSTRUCTION-1/PREREG.md)

Poisson summation and the Jacobi triple product express G_j/G₀ as the product over odd positive m of

    1−2(1−cos(2πj/5)) h^m/(1+h^m)²,  h=exp(−π²/(25a)).

The products converge and each factor is positive. As a increases, the j=1 ratio strictly decreases. Also 0<G₂/G₀<G₁/G₀<1. The endpoints of G₁/G₀ are 1 as a decreases to zero by Poisson summation, and 0 as a increases to infinity by the shortest terms of the original sums. Thus its inverse defines v=f(u) everywhere on (0,1), with continuous endpoint limits f(0)=0,f(1)=1. [Jacobi product](https://dlmf.nist.gov/20.5)

For a fixed 0<u<1, P as a monic quintic in v has discriminant

    −u⁵(u⁵−1)²(3456u¹⁰−837u⁵+256) < 0.

The final quadratic in u⁵ has negative discriminant and positive leading coefficient. A square-free real quintic with negative discriminant has precisely three real roots. The signs at −∞,0,u,1 are, in order, negative, positive, negative, positive. Here P(u,u)=−u²(1−u)²(2u²+2u+1), P(u,1)=(1−u)²(u³+2u²+u+1). The root in (0,u) is therefore unique and simple; it is f(u). In particular P<0 above that root up to u and P>0 below it.

Let K=P_uu P_v²−2P_uv P_u P_v+P_vv P_u², so f″=−K/P_v³. Its resultant with P in v equals

    +248832 u¹⁰(u⁵−1)¹⁰ (4u²+2u−1)
         ·(16u⁴−24u³+16u²−4u+1)·(16u⁴+16u³+16u²+6u+1).

The first quartic equals Σ_{i=0}⁴(2u−1)^i, positive for all real u. The final quartic is positive on (0,1). The only possible zero is the simple zero u*=(√5−1)/4. At that value, direct evaluation in Q(√5) shows that the negative root v=−u*−1/2 is shared by P and K. All five roots of P are simple there and continue as local analytic branches; the monic resultant is the product of K evaluated on them. A second shared root would make its zero at least double. Hence K is nonzero everywhere on the physical branch. Near zero put v=u⁴z. The normalized equation is 1−z+u⁵z²−2u¹⁰z³+u¹⁵z⁵=0, with a simple solution z=1 at u=0. Its analytic continuation is positive with v<u and therefore coincides with f. In particular f″(u)=12u²+O(u⁷)>0 near zero and hence on the entire interval.

## Convex hull and converse construction

Normalize dν=G₀dμ/∫G₀dμ. Jensen's inequality for strictly convex f gives v≥f(u), and v<u by positivity. Equality means the first Gaussian ratio is almost surely constant, and hence a is constant. Conversely fix f(u)<v<u. For s going from zero to one consider the mean of f(su) and f(1−s+su) with weights 1−u and u respectively. Their argument mean is exactly u, and the continuous mean of the function values has endpoint values u and f(u). At some 0<s<1 it equals v. Invert the two first ratios to get distinct finite positive stiffnesses. For unnormalized G_j divide each desired convex weight by its own G₀. This proves necessity and sufficiency for every measure with the stated integrability.

## Native physical transfer

Because x₃ has circumference one, f_{i3}=A₃(x+e_i)−A₃(x) for i=0,1,2. The remaining gauge factor cancels from each 23 twist ratio. The resulting 2×2×n spin field is an exact factor of the original link action. In its four-spin time slice a positive spatial weight multiplies the eight directed two-dimensional bond factors, retaining both bonds in each periodic length-two direction. Expanding those eight weights gives an integer Fourier kernel K₀(g) by summing j∈{−1,0,1}⁸ with divergence g mod five and weights 2^(number of zero bonds). A temporal spin bond has Fourier coefficients proportional to (2,1,0,0,1); the supported four-spin momenta consist of precisely 81 states p∈{−1,0,1}⁴. Split them by h=Σ_i p_i mod 5 and form

    T_h(p,s)=K₀(p−s) · 2^(number of zero coordinates of s),
    S_h(n)=Tr T_hⁿ.

These common bulk normalization factors cancel. Multiplication by the strictly positive spatial function is positive definite in Fourier representation and remains so on each supported subspace. The positive diagonal temporal weights give a similarity to a positive definite Hermitian matrix. The kernel is also strictly entrywise positive on these blocks. The physical shift of every spin on one temporal seam is a simultaneous Z₅ rotation, giving character exp(±2πiqh/5). Conjugation gives S₁=S₄ and S₂=S₃; the sign convention is immaterial. Writing (A,B,C)=(S₀,S₁,S₂) and θ=(√5−1)/2, the unnormalized physical triple is proportional to

    (a,b,c)=(A+2B+2C, A+θB−(1+θ)C, A−(1+θ)B+θC).

Then R₁=b/a and R₂=c/a. Strict positivity of both is immediate from the primary weighted sum, and both are less than one by a positively weighted nontrivial Fourier sector. Moreover R₁>R₂ iff B>C. Direct polynomial expansion gives H(a,b,c)=125H(A,B,C). The verifier checks this identity over Q(√5). Thus the sign deciding the physical pair can be computed with ordinary integer transfer traces. The separate physical unit-twist sheet corresponds to an actual boundary spin rotation even at n=1, where temporal bonds return to their own spin.

## Uniform bound over all remaining n

Let λ_i denote the largest eigenvalue in sector i, and r_i=λ_i/λ₀. All eigenvalues are positive. Exact power sums at 16,32 bound r_i using

    S_i(32)² / [S_i(16)² S₀(32)] ≤ r_i³² ≤ S_i(32) S₀(16)² / S₀(32)².

Integer comparison certifies .816895<r₁<.816896 and .447121<r₂<.447122. From e_i=S_i(8)²/S_i(16)−1<1/1000 for all three sectors, λ_i⁸≥S_i(16)/S_i(8) implies the sum of the subleading eigenvalue ratios to the eighth power is at most e_i. The norm inequality for nonnegative sequences gives, for n≥8,

    1 ≤ S_i(n)/λ_iⁿ ≤ 1+e_i^(n/8).

For n≥16 set E=1+10⁻⁶; write x=B/A and y=C/A. All trace factors lie between one and E, yielding x≤.816896ⁿ E<1/8, x/y≥(.816895/.447122)ⁿ/E>1, and

    y/x⁴ ≥ (.447121/.816896⁴)ⁿ / E⁴ > 1.01.

In the last inequality the four powers of S₁ are in the denominator, whereas the S₀ and S₂ corrections in the numerator are ≥1. The displayed numerical comparisons are exact rational tests at n=16 with monotonic bounds afterwards. For 0<x≤1/8 and k=101/100, P(x,kx⁴)/x⁵=1−k+x⁵k²−2x¹⁰k³+x¹⁵k⁵<0, verified already by dropping the negative term and bounding x by 1/8. Hence y>1.01x⁴>f(x), and y<x puts the pair in the required region. For n=1,…,16 the verifier directly computes signed H and requires B>C. The predicted positive signs are n=1,2,3, followed by strictly negative signs at every n=4,…,16. This covers all integer lengths.

## Code, controls and thresholds

The accepted verify.py must use exact integer or quadratic-ring arithmetic. It checks the theta coefficients, two resultant identities by independently organized exact determinants on more points than the polynomial degree bounds, the unique shared negative exceptional point, Fourier covariance of H, all finite trace signs and the strict rational tail inequalities. A separate direct n=2 check sums every original spin configuration on eight sites modulo its free common Z₅ shift and compares both physical ratios to the transfer. Any failed equality, incorrect sign, unsupported occupation, missing sector, failed strict bound or mismatched native control falsifies the corresponding conclusion. Both Linux architectures must replay identical output.

The measured two-charge equivalence can be attained without providing the entire microscopic distribution or any higher-dimensional phase prediction. The exact length crossover applies only to the 23 stack and the stated transverse section.
