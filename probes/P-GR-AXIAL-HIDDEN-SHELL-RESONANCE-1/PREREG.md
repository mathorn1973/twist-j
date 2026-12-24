# Validated odd gravitational resonances of optically hidden Schwarzschild shells

Owner A. M. Thorn. Public Canon v119 is active at tag and main 25a055708bdc3342d6ccd387dbb29b7a02bdfdea. The target is a finite set of actual retarded quadrupole poles of the stated external general-relativistic carrier. [Reservation #2213](https://github.com/mathorn1973/twist-j/issues/2213) · [Real-frequency predecessor #2208](https://github.com/mathorn1973/twist-j/pull/2208) · [QNM-LEAVER-MU](https://github.com/mathorn1973/twist-j/blob/canon-v119/canon/REGISTRY.tsv#L228)

## 1. Equation and falsifier

Set G=c=M=1, with M the exterior ADM mass. The interior Schwarzschild mass m and shell radius R are specified below. Use the isotropic static transparent perfect surface fluid, zero independently excited surface circulation and zero axial shear of #2208. Define f_h=1−2h/r, b=√f_1(R), a=√f_m(R), s=b/a, g=b(a−b)/R. In each vacuum region use the gauge-invariant odd quadrupole master, ℓ=2, with local Schwarzschild time. Its potential is f_h(6/r²−6h/r³). Common frequency z is normalized at infinity for exp(−izt); inner local frequency is z/s. In the continuous optical coordinate X, dX/dr=1/f_1 outside and 1/(s f_m) inside, the master is continuous and its outer-minus-inner derivative jump equals g times its value. This follows directly by substituting the reconstructed metric into the perturbed Israel conditions. The optical threshold and every returning ray agree with exterior Schwarzschild for s≤m, while ab≥1/5 gives the dominant energy condition. These backgrounds are exact static equilibria; causal isolated isotropic barotropes of this type are radially unstable. The linear odd problem decouples from that even radial instability. [Matching, optical comparison and radial limitation](https://github.com/mathorn1973/twist-j/blob/4952206bfb388b4a8e46e8fa841bef131dc938c2/probes/P-GR-AXIAL-HIDDEN-SHELL-RESPONSE-1/PREREG.md)

A resonance is a pole of analytic continuation of the compactly localized retarded Green kernel on the off-cut branch described below. Write N=H_X/H in local Schwarzschild coordinates. For the indicated nonzero horizon-ingoing and infinity-outgoing solutions, the characteristic at R is

    D_m(z)=N_out(R,z)−s N_in,m(R,z/s)−g.

D_1 is the vacuum characteristic. On a domain where the two shell values are nonzero, D_m is their Wronskian divided by their product, up to a sign. A simple zero produces a simple resolvent pole: the product numerator of the Green kernel is nonzero for suitable compact interior source and detector. We test one simple vacuum pole and, for each fixed shell, one simple shell pole in disjoint squares of half-side 1/4000000. Each model's actual determinant must be bounded away from zero throughout the other model's square. A matching pole set or any failed interval or complex boundary condition falsifies the corresponding conclusion.

## 2. Code, authority and acceptance

Run the accepted, self-contained standard-library verifier from the project root:

    python3 probes/P-GR-AXIAL-HIDDEN-SHELL-RESONANCE-1/verify.py

All computations of bounds and all acceptance decisions use integers. Each complex disk has two centre integers and a nonnegative radius, all scaled by 2⁻¹⁹⁰. Multiplication and division include the measured worst-case centre rounding in both coordinates, and integer square roots produce lower and upper Euclidean norm bounds. The integer proof uses no installed scientific packages. A deterministic point iteration locates proposed boxes, and a separate analytic Rouché test certifies their whole boundaries and interiors. Public readback of branch, issue pin and both file SHA-256 digests precedes formal execution. Require two clean Linux runs with exit zero, empty stderr and byte-identical complete stdout, ending “three direct shell Jost roots and cross-exclusions PASS”.

## 3. Carrier, fixtures, and prior exposure

The vacuum box is centred at 0.3736716844−0.0889623157i. The nonzero spin-two Schwarzschild quadrupole frequency near this centre has a long numerical history. Horizon series, the three-term Leaver recurrence, environmental effects on quasinormal modes, and perturbed fluid-shell matching precede this work. The registered contribution is an explicit error-bounded pair of gravitational resonance locations for each shell, with direct cross-exclusion on the correct analytic sheet. [Leaver, equations (5)–(9)](https://blackholes.tecnico.ulisboa.pt/gritting/pdf/black_holes/Leaver_An-Analytic-representation-for-the-quasi-normal-modes-of-Kerr-black-holes.pdf#page=3) · [Bachelot and Motet-Bachelot, meromorphic Schwarzschild scattering](https://www.numdam.org/item/AIHPA_1993__59_1_3_0/) · [Barausse et al., shells and environmental resonances](https://arxiv.org/abs/1404.7149) · [Laeuger et al., matter shell and black-hole ringing](https://arxiv.org/abs/2506.00367) · [Hu et al., axial shell matching](https://arxiv.org/html/2610.03798v1#S4.E7)

Private exploratory Arb calculations used principally R=8/3, m=93/100, with two distinct methods for the vacuum, and an independent physical shell matching calculation. Further preliminary cases included R=13/5,m=99/100 and R=8/3,m=193/200. Their results and preliminary computations on the previous vacuum centre motivated this attack. The first fixed shell below is an openly declared regression. The other two fixed shells are new formal fixtures and span both orderings of R and 3m.

| Fixture | R | m | Optical geometry |
| --- | ---: | ---: | --- |
| Regression | 8/3 | 93/100 | R<3m |
| New inner-peak fixture | 8/3 | 7/8 | R>3m |
| New shell-inside-peak fixture | 27/10 | 19/20 | R<3m |

For each shell start the same deterministic iteration at the vacuum centre. At most eight updates use the midpoints of D and a forward difference with frequency offset 1/100000. Once the rigorous modulus bound at a proposed point is <10⁻⁹, round each coordinate to the nearest 10⁻⁹ by the fixed integer rule and retain it. Failure to reach this threshold terminates the gate. Every proposed box receives the independent proof below. All geometries, widths, cutoffs and iteration limits are frozen together.

## 4. Systematics and analytic proof

**Vacuum continued fraction, including its infinite end.** In y=r/2, Leaver's horizon-ingoing ansatz has prefactor (y−1)^ρ y^{−2ρ} exp[−ρ(y−1)] times Σ aₙ[(y−1)/y]ⁿ, ρ=−2iz. Its coefficients obey αₙaₙ₊₁−bₙaₙ+γₙaₙ₋₁=0 (a₀=1, a₋₁=0) with

    αₙ=(n+1)(n+1+2ρ),   bₙ=2n²+(8ρ+2)n+8ρ²+4ρ+3,   γₙ=(n+2ρ)²−4.

For rₙ=aₙ/aₙ₋₁ the backwards step is γₙ/(bₙ−αₙrₙ₊₁). The regular endpoint requires F(z)=α₀r₁−b₀=0. We enclose the entire infinite end simultaneously. Put A=√(2ρ) with Re A>0, t=n⁻¹ᐟ², T=1/40, Pₙ=1−At, K=8, u=(1+t²)⁻¹ᐟ². The proposed entire tail is |rₙ−Pₙ|≤K/n for n≥1600. With d₂=6ρ, d₄=8ρ²+2ρ+2, c₄=4ρ²−4 and E=−u²/(1+u)+u[(2+2ρ)+(1+2ρ)t²], write

    D=bₙ/n²−(αₙ/n²)Pₙ₊₁ = 1+d₂t²+d₄t⁴+At(1+t²E),
    (γₙ/n²−PₙD)/t³ = A(d₂−E+d₄t²)+t(A²E+c₄−d₄).

Here D is the normalized recurrence denominator. The perturbing input radius is Kt²/(1+t²). Set B=|1+2ρ|, A₂=|A|²/2, a₀=Re A. Since |Pₙ|≤1−a₀t+A₂t², a lower bound for [|D|−|1+(1+2ρ)t²|(|Pₙ|+Kt²)]/t is

    Re[A(1+t²E)]+a₀+(Re d₂−A₂−K−B)t+B a₀t²+[Re d₄−B(A₂+K)]t³.

K times this bound exceeds the absolute normalized residual throughout 0≤t≤T, including the removable endpoint at zero. A separate lower bound makes the whole denominator disk positive in modulus. These conditions imply backwards disk invariance. Also (A₂+K)T<a₀/2 ensures |rₙ|≤1−a₀/(2√n).

End finite truncations at arbitrarily large N with r_N=P_N, and transport backwards. On each compact subset each fixed ratio is a normal family. A diagonal subsequential local-uniform limit yields a minimal solution with |aₙ|≤C exp(−c√n). Two independent such solutions are impossible: their nonzero Casoratian would decay exponentially in √n, whereas its exact ratio γₙ/αₙ=1+O(1/n) with no zero or pole here permits at most polynomial decay. Thus the limit is unique and holomorphic. For the finitely remaining ratios the verifier encloses γ/(b−αr) on actual complex disks. Given input centre c/radius e and d=b−αc, centre c' near γ/d has a valid new radius [sup|γ−c'd|+|c'|sup|α|e]/[inf|d|−sup|α|e]. All finite denominators stay separated from zero on the complex disks used. The frequencies also avoid z=0, horizon Frobenius exceptions, the negative imaginary cut and the algebraically special point −2i.

At any F zero the regular solution is represented by the summable series above along y=y₀+t exp(iπ/4), y₀>1. The series is bounded since |(y−1)/y|<1 there. The prefactor decays exponentially because Im(z exp(iπ/4))>0, whereas the other Jost branch grows. In the common outgoing upper-half-frequency sector the radial contours deform continuously without touching r=0 or r=2 or crossing a Stokes line. Continuing frequency to the requested boxes on the tilted ray identifies this decaying solution with the retarded outgoing branch. The independent physical Wronskian calculation below supplies pole multiplicity. A real-axis reflection difference alone would not establish a change of pole locations.

**Horizon.** In local mass h and frequency ζ factor the ingoing wave as H=exp(−iζX_h)P(v), v=1−2h/r. For c=−4ihζ, the regular solution has p₋₁=0, p₀=1 and

    (n+1)(n+1+c)pₙ₊₁=(2n²+2n+3)pₙ+(4−n²)pₙ₋₁.

This follows from v(1−v)²P''+(1+c−4v+3v²)P'−(3+3v)P=0 and is a different recurrence from the continued fraction. Compute through p₈₀. With B₀=5/2, |c|<2 and n≥80 the two absolute coefficient ratios satisfy Aₙ+Cₙ/B₀≤(2+2/80+3/80²+1/B₀)/(1−1/80²)<B₀. Thus |p_{80+k}|≤max(|p₈₀|,B₀|p₇₉|)B₀^k. Bound the omitted P and P' by the corresponding geometric series and its derivative, checking B₀v<1 throughout. The nonzero denominator in N_in,h=−iζ+v(1−v)²P'/(2hP) is checked on every box.

**Infinity and the retarded branch.** Take r=4+iy, y≥Y=32, U=1/f_1=r/(r−2), dX=iUdy, and write E=N_out−iz. With the principal exterior logarithm X=r+2log(r/2−1), the outgoing Riccati–Volterra equation is

    E(X)=−∫_X^∞ exp[2iz(X'−X)] [V(X')−E(X')²]dX'.

It follows from E_X+2izE=V−E². We use |U|≤S₀=1+2/Y and 2Re(zU)≥κ=2(Re z−2|z|/Y)>0. On the sup-norm ball e=1/50 the integral operator is bounded by S₀(sup|V|+e²)/κ and is Lipschitz with constant 2S₀e/κ. Use sup|V|≤6S₀(1+1/Y)/Y². The checker verifies strict self-mapping and contraction. On any smaller tail the same estimate, inserting e times the actual tail supremum in place of e², gives E=O(y⁻²). Consequently H=exp(izX−∫_X^∞E dX) is normalized to the outgoing wave. For Re z>0, Im z>0 near the first quadrant the real and vertical rays share the decaying sector. Analytically deform one to the other outside a sufficiently large radius, then continue z into the lower boxes on the vertical ray with Re z positive. The coefficients avoid their singularities and the same contraction applies in a connected frequency strip. This fixes the chosen sheet. The initial N_out at r=4+32i belongs to iz+e𝔻.

**Direct Jost transport.** For Y₁=(H,H_X) the exterior system is

    r³(r−2) Y₁' = [[0,r⁴],[6(r−1)(r−2)−z²r⁴,0]]Y₁.

Descend in 56 imaginary half-steps to 4+4i, then 32 imaginary eighth-steps to 4, then eight equal real steps to R. Compute the four ordinary Taylor transfer entries through degree 32 by polynomial coefficient matching. All disks about each step centre with radius δ=3|step| exclude 0 and 2. Within each, d₀=|r_c|−δ and d₂=|r_c−2|−δ give a maximal row sum K₀≤max(1+2/d₂,6/d₀²+6/d₀³+|z|²(1+2/d₂)). The fundamental matrix norm is bounded by exp(δK₀) by Grönwall along radii. Its entrywise Cauchy Taylor tail on the step is at most 3^ceil(δK₀)/(2·3³²). The exact transfer has determinant one because the generator has zero trace. For transfer entries A,B,C,D the logarithmic derivative maps to (C+DN)/(A+BN). Given N∈c+e𝔻, its departure from the transported value at c is ≤e/[inf|A+Bc|(inf|A+Bc|−sup|B|e)]. This avoids inflating an oscillatory contribution by taking absolute values before the symplectic cancellation. All denominators are bounded away from zero over the entire indicated frequency enclosures. Hence the logarithmic determinant is holomorphic throughout each large disk.

**Argument principle.** Use d=1/1000 for the outer Cauchy disk and h=1/100000 for a symmetric difference at each proposed centre c. From |D|≤U in the outer disk, the difference quotient departs from D'(c) by at most Uh²/[d³(1−h²/d²)]. Include integer rounding and both endpoint errors when taking the midpoint slope S₁. Over the square of half-side w=1/4000000 put t=3w/2>√2 w. The quadratic and higher remainder is at most U(t/d)²/(1−t/d). Consequently |D(c)|+t|D'(c)−S₁|+U(t/d)²/(1−t/d) bounds the difference from S₁(z−c) on the *whole* boundary, whose comparison modulus is at least |S₁|w. The same procedure separately tests the holomorphic vacuum Leaver characteristic. Rouché gives exactly one zero counted with multiplicity whenever the frozen threshold passes. The host checks a complete interior domain, not only isolated rectangle vertices.

## 5. Frozen failure threshold

The Leaver infinite trap must hold for all n≥1600 and the audited continuous frequency disk; every intervening finite divisor, every horizon denominator and every direct complex transport denominator must be nonzero. The proposed shell box must be produced within eight attempts. Every Rouché upper error must be less than **one half** the lower reference modulus. Across each complete opposite-model box, require a determinant modulus lower bound **greater than 1/10000**. Every exact geometry must satisfy both strict energy and optical conditions. One failed comparison prevents the corresponding positive conclusion. No threshold, fixture, precision, interval width, contour, comparator or mode index may change after the pin.

## 6. Action layer and limits

L5, a modeled retarded gravitational signal from an explicitly specified external-GR carrier. The observable tested is the actual off-cut pole of a physically normalized radial Green operator. The statement concerns the named finite geometries and boxes. It does not label the continuous mode history between endpoint geometries, infer a native TWIST-J deformation parameter, or supply an observational shadow-to-μ rule. The parent QNM-LEAVER-MU row and the normative Canon retain their declared status.
