# Norm towers, finite fibres and the cost of recovering an orbit

**NON-CANONICAL / NO AUTHORITY.** Candidate `C-J-RELATION-TOWER-N`.
Owner: A. M. Thorn / Codex-Relation-Tower-20261130.
Claim: <https://github.com/mathorn1973/twist-j/issues/2173>.
PUBLIC comparison basis: `43831646f7fc4b099a17ddb2897046ac69d4339b`.
Placement: NOT_APPLICABLE, pure arithmetic; no physical layer lift.

**Status of all propositions below: candidate-T, written exact proofs.**
The finite audit domains are frozen in PREREG.md, parts A and C. This file
contains no execution result and claims no mathematical priority. The local
quadratic-form comparison in Section 11 is an algebraic consequence of the
same construction, not an additional numerical audit domain.

## 1. Carriers and two different indices

Let `O=Z[j]`, `Phi_5(j)=0`, `J=1+j^2`, and
`phi=-j^2-j^3`. Then `phi^2=phi+1`, `J*phi=j`, and
`t=j+j^-1=phi-1` satisfies `t^2+t-1=0`.
The two integral quadratic presentations in the contract are:

| Level | Base | Generator u | d=N(u) | Residue size q of the base |
|---|---|---|---|---|
| Lower | Z | phi | -1 | 2 |
| Upper | Z[phi] | phi*j | phi^2 | 4 |

In each case `u^2-u+d=0` and `T(u)=1`. For the upper level,
`T_c(phi*j)=phi*t=1` and `N_c(phi*j)=phi^2`; also
`j=(phi-1)*u`, so this is the same integral ring O, not an enlarged ring.
The reductions of both relative polynomials are irreducible quadratics.
For the upper one, writing `a=phi mod2`, its constant term is `a^2` in F4;
`a+a^2=1`, so the polynomial `X^2+X+a^2` has no root in F4.

Write `K_2=Q_2(j)` and `E=Q_2(phi)=Q_2(sqrt(5))`. Their integer rings
are the unramified extensions `W(F16)` and `W(F4)` of Z2. The finite
quotients of the displayed integral rings modulo `2^n` are the same as the
corresponding finite quotients of these completions.

More generally, set

$$A_r=W(\mathbb F_{2^{2^r}}),\qquad r\geq0.$$

Each `A_r/A_(r-1)` is unramified quadratic. Index r changes the carrier;
index n in `A_r/2^n A_r` changes precision on a fixed carrier. Our tower is
`A_2 -> A_1 -> A_0`. Higher r are explicitly larger mathematical carriers
and are not subrings of the fixed four-dimensional field K_2.

## 2. The same correction identity at each quadratic step

Let B/A be an unramified quadratic extension of integer rings of finite
unramified extensions of Q2. Let sigma be absolute Frobenius, let iota be
the relative involution, and define

$$\delta_B(x)=\frac{\sigma(x)-x^2}{2},\quad
T(x)=x+\iota(x),\quad N(x)=x\iota(x).$$

The numerator defining delta is integral, and sigma restricts to the
absolute Frobenius of A. Hence delta_B restricts to delta_A. Since sigma
and iota commute, so do delta_B and iota. The addition identity gives

$$\delta_A(Tx)=\delta_B(x)+\iota(\delta_Bx)-x\iota(x).$$

Consequently

$$\boxed{N(x)=T(\delta_Bx)-\delta_A(Tx).} \tag{1}$$

This proves the identity at every step `A_r/A_(r-1)`. Norms compose in
the tower, so the absolute norm is the composition of these relative
norms. Equation (1) is a difference of operation orders involving a
nonlinear map; it is not a linear-operator commutator.

For the two fixed integral levels it reads, with distinct typed maps,

$$h(x)=T_c(\delta_Kx)-\delta_E(T_cx),\qquad
N_E(y)=T_\kappa(\delta_Ey)-\delta_0(T_\kappa y). \tag{2}$$

Here `c(j)=j^-1`, `kappa(phi)=1-phi`, and
`delta_0(n)=(n-n^2)/2`. On a real element y, the upper norm h gives
`y^2`; it must not be substituted for the lower norm N_E.

## 3. Exact information lost by a norm at finite precision

Let B/A now be unramified of degree D, let `|A/2A|=q`, and normalize
valuations by `v(2)=1`. Put `A_n=A/2^nA` and `B_n=B/2^nB`.
For every nonzero x,

$$v(N_{B/A}x)=D\,v(x). \tag{3}$$

Every unit of A is a norm of a unit of B. One direct proof starts with
the surjective finite-field norm and corrects successive digits using

$$N(1+2^kz)\equiv1+2^kT(z)\pmod{2^{k+1}},\qquad k\geq1.$$

The residue trace is surjective. In the quadratic case the exact formula
is `N(1+2^k z)=1+2^k T(z)+2^(2k)N(z)`. Completeness gives the unit
norm, or the same induction stops at any chosen finite precision.

It follows from (3) that the zero fibre in B_n is exactly

$$2^{\lceil n/D\rceil}B_n,$$

and has size

$$\boxed{q^{D(n-\lceil n/D\rceil)}.} \tag{4}$$

A nonzero element of A_n is a norm if and only if its valuation is a
multiple of D. Every such value has the same fibre size

$$\boxed{\frac{q^D-1}{q-1}\,q^{(D-1)(n-1)}.} \tag{5}$$

Indeed, for a target of valuation `Dr<n`, write `x=2^r u`. The unit u
is taken modulo `2^(n-r)`, and its norm is specified modulo `2^(n-Dr)`.
Surjectivity on units makes the fibre cardinality the quotient

$$\frac{(q^D-1)q^{D(n-r-1)}}{(q-1)q^{n-Dr-1}},$$

which is (5). In particular, for D=2 the zero fibre has
`q^(2*floor(n/2))` inputs and every nonzero image has
`(q+1)*q^(n-1)` inputs.

For the fixed tower, the unit-kernel cardinalities are

| Map modulo 2^n | Unit-kernel cardinality |
|---|---|
| K_2 to E | `5*4^(n-1)` |
| E to Q2 | `3*2^(n-1)` |
| K_2 to Q2 | `15*8^(n-1)` |

For units x and y, equality of their norms is equivalent to
`y/x` belonging to this kernel. The kernel is the precise multiplicative
ambiguity of a norm reading, not a metaphor for physical memory.

## 4. Complete fibres of the pair (trace, norm)

Return to a quadratic B/A. Choose u with

$$u^2-u+d=0,\quad T(u)=1,\quad
w=2u-1,\quad \Delta=1-4d.$$

Then `iota(w)=-w` and `w^2=Delta`; Delta is a unit at two. Write
`x=a+b*u`. We have

$$T(x)=2a+b,\qquad N(x)=a^2+ab+db^2,\qquad x-\iota(x)=bw. \tag{6}$$

Every element with the same trace as x in B_n has a unique form
`y=x+c*w`, `c in A_n`. To see this, a trace-zero difference `A+B*u`
satisfies `B=-2A` and equals `-A*w`. Multiplying the two conjugate
factors gives the exact identity

$$N(x+cw)-N(x)=-\Delta\,c(c+b). \tag{7}$$

Thus the complete fibre of (T,N) is governed by

$$\boxed{c(c+b)=0\pmod{2^n}.} \tag{8}$$

Let `r=v(b)`, capped at n for a finite quotient.

If `n>2r`, all solutions of (8) are precisely

$$c=0\pmod{2^{n-r}}\quad\hbox{or}\quad c=-b\pmod{2^{n-r}}. \tag{9}$$

For if `v(c)<r`, the product has valuation `2v(c)<n`. If `v(c)>r`,
its valuation is `v(c)+r`, giving the first class. If `v(c)=r`,
it gives the second class. These two classes are disjoint and each has
`q^r` elements. The fibre size is therefore `2*q^r`. Conjugation exchanges
the two classes, yielding `q^r` conjugate orbits.

If `n<=2r`, equation (8) is equivalent to

$$c=0\pmod{2^{\lceil n/2\rceil}}, \tag{10}$$

and its fibre has `q^floor(n/2)` elements. To prove necessity, a c of
smaller valuation also has `v(c+b)=v(c)` and product valuation below n.
Sufficiency follows because both factors have valuation at least
`ceil(n/2)`.

In particular, when `x-iota(x)` is a unit, (T,N) determines its conjugate
orbit exactly at every precision. This fails near the fixed subring.
For example, 0 and 2 modulo 4 have the same trace and norm but are two
different fixed orbits.

### Number of distinct outputs

For each `r=0,...,floor((n-1)/2)`, the number of x having that coefficient
valuation is `(q-1)*q^(2n-r-1)`. Divide by the corresponding fibre
`2*q^r`. The remaining elements have b divisible by `2^ceil(n/2)`;
there are `q^(n+floor(n/2))` such elements and their fibre size is
`q^floor(n/2)`. Consequently the number of distinct (T,N) values is

$$\boxed{
q^n+\frac{(q-1)q^n}{2}
\sum_{r=0}^{\lfloor(n-1)/2\rfloor}q^{n-1-2r}.
} \tag{11}$$

All quantities are integers. This is a fibre count, not an assumption
that the fibres are ordinary conjugate pairs.

The discriminant detects the relevant symmetry depth:

$$\boxed{(Tx)^2-4Nx=(x-\iota x)^2=\Delta b^2.} \tag{12}$$

When `2r<n`, its valuation is exactly `2r` and (9) determines the orbit
modulo `2^(n-r)`. Once `2r>=n`, this discriminant is zero at the available
precision and (10) guarantees only the common reduction modulo
`2^ceil(n/2)`.

## 5. A sharp uniform precision threshold

**Orbit-recovery theorem.** The trace and norm modulo `2^(2n-1)` determine
the conjugate orbit modulo `2^n`, for every n>=1.

Use (8) at precision `M=2n-1`. The valuations of c and c+b have sum at
least `2n-1`, so at least one is at least n. Thus
`y=x mod2^n` or `y=iota(x) mod2^n`.

The threshold is sharp uniformly. Put `x=0`, `y=2^(n-1)*w`. Their traces
are exactly zero and their norms agree modulo `2^(2n-2)`, but y is not
zero modulo `2^n`, so their conjugate orbits differ.

By (1), two adjacent delta readings suffice in the precisions

$$T(x)\pmod{2^{2n}},\qquad T(\delta_Bx)\pmod{2^{2n-1}}. \tag{13}$$

The extra input digit for the first reading is real: delta generally
reduces known precision by one. Thus (13) is not a claim that a derivative
at precision n is determined by an input known only at precision n.

## 6. Shrinking-precision trace histories remain incomplete

From `x mod2^n`, the intrinsic readings

$$T(\delta_B^k x)\pmod{2^{n-k}},\qquad 0\leq k<n,$$

need not determine a conjugate orbit. Compare x=0 with the scalar
`y=2^(n-1)` for n>=2. For a nonzero even integer z,

$$v_2\!\left(\delta_0(z)\right)
=v_2\!\left(z(1-z)/2\right)=v_2(z)-1.$$

It follows successively that `v_2(delta_0^k y)=n-1-k` through k=n-1.
At either quadratic level, the relative trace of a scalar is twice that
scalar. Hence every displayed reading is zero at its prescribed precision,
although the two inputs are different fixed orbits modulo `2^n`.

## 7. Two fixed linear readings retain the orientation

For `x=a+b*u`, put `R0=T(x)` and `R1=T(u*x)`. Then

$$\begin{pmatrix}R0\\R1\end{pmatrix}
=\begin{pmatrix}2&1\\1&1-2d\end{pmatrix}
\begin{pmatrix}a\\b\end{pmatrix}.$$

The determinant is Delta, a unit at two, and

$$\boxed{
a=\frac{(1-2d)R0-R1}{\Delta},\qquad
b=\frac{2R1-R0}{\Delta}.
} \tag{14}$$

This gives a bijection `B_n -> A_n^2` at the same precision, for all n.
One A_n-valued reading cannot separate all `q^(2n)` inputs, by cardinality.
The statement is local at two; no global unimodularity is asserted.

Such traces are polarized norm differences:

$$N(x+r)-N(x)-N(r)=T(x\iota(r)).$$

References 1 and iota(u) give the two readings above. When implemented by
raw norm values, they share a baseline N(x); (14) is not a theorem that
two unqualified absolute norm measurements suffice.

## 8. A local cube root inside the golden quadratic layer

The residue of `t=phi-1` generates F4 and obeys `t^2+t+1=0 mod2`.
Let omega be its unique lift in W(F4) satisfying

$$\omega^2+\omega+1=0.$$

The derivative `2*omega+1` is a unit, so the lift exists uniquely at every
precision and in the completion. It is the Teichmuller lift of this
residue. Uniqueness gives

$$\kappa(\omega)=\omega^2,\qquad \delta_E(\omega)=0.$$

Set

$$\beta=1+2\omega.$$

Then

$$\boxed{\beta^2=-3.} \tag{15}$$

Since `(2*phi-1)^2=5`, the quotient
`alpha=beta/(2*phi-1)` is fixed by kappa: both its numerator and
denominator change sign. It is therefore a Z2-unit satisfying
`alpha^2=-3/5` and `alpha=1 mod4`. Equivalently, the existence of alpha
follows from the standard fact that a Z2-unit is a square exactly when it
is 1 modulo 8. Thus `Q_2(sqrt(-3))=Q_2(sqrt(5))` inside a compatible
algebraic closure.

This is not a global identification of the two quadratic number fields.
Omega and beta are not claimed to lie in the global ring Z[phi]. Each
finite residue, however, has an ordinary integral-coordinate description.
To check two delta operations modulo `2^n`, the contract supplies omega
modulo `2^(n+2)`; no arbitrary representative is used to invent a lost digit.

## 9. Six indistinguishable norm histories with different dynamics

Direct substitution gives

$$\delta_E(\beta)=1-\omega,\qquad
\delta_E(1-\omega)=\beta,$$

and by conjugation

$$\delta_E(-\beta)=1-\omega^2,\qquad
\delta_E(1-\omega^2)=-\beta.$$

Also `delta_E(omega-1)=omega-1` and similarly for `omega^2-1`.
Every one of these six elements has norm 3. The two fixed points have
trace -3, and the two cycles alternate traces 0 and 3.

For completeness, they are exactly the elements y satisfying
`N_E(y)=N_E(delta_E y)=3`. With `T=T(y)` and `N=N_E(y)`, expansion yields

$$\boxed{4N_E(\delta_E y)=N-T^3+3NT+N^2.} \tag{16}$$

Here sigma on E is the relative involution, which is essential to this
formula. Setting both norms to 3 gives `T(T^2-9)=0`. Each of the three
traces `0,3,-3` has precisely the two displayed roots of
`X^2-T*X+3`; no other y is possible.

In the basis `(1,omega)`, the six coordinate pairs modulo 4 are

`(1,2), (1,3), (3,2), (2,1), (3,1), (2,3)`.

They are distinct modulo 4 and hence at every greater precision. They
are not six distinct residues modulo 2. Their complete future norm
streams are all the constant sequence 3, although two states are fixed
and four belong to two-cycles. This is exact algebraic observation
blindness, not an assertion about a native physical device.

## 10. The Teichmuller part of the same J

Modulo two, `phi=t+1=t^2`. Consequently

$$\tau(\phi\bmod2)=\omega^2,\qquad
\boxed{\tau(J\bmod2)=j\omega.} \tag{17}$$

The second equality uses `J*phi=j` and multiplicativity of Teichmuller
lifts. The factors j and omega have coprime orders 5 and 3, so j*omega
has exact order 15, already modulo two. We have the exact local identity

$$\boxed{J=(j\omega)(\phi\omega)^{-1},\qquad \phi\omega=1\pmod2.} \tag{18}$$

The order-15 factor is the Teichmuller part; the other factor is a
principal unit lying in E. J itself is not thereby a global root of unity.
At the lowest residue level the two relative norm kernels have orders
5 and 3; their finite-precision enlargements were counted in Section 3.

## 11. The two-correction quadratic form in this tower

This section is a symbolic consequence of (15), outside any additional
finite computation domain. Suppose a two-correction calculation produces

$$Q=3^s m^2+z^2,$$

where m,z are odd integers and s>=0. Write `s=2r+theta` and
`u=3^r*m`. Then

$$Q=z^2+3^\theta u^2.$$

| theta | Global quadratic norm | Type at two | Type at five |
|---|---|---|---|
| 0 | `N_(Q(i)/Q)(z+i*u)` | ramified | split |
| 1 | `N_(Q(sqrt(-3))/Q)(z+u*sqrt(-3))` | unramified quadratic | inert |

The elementary congruences `z^2=u^2=1 mod8` give
`v_2(Q)=1+theta`. The odd case is also a literal lower-tower norm:

$$\boxed{Q=N_{E/\mathbb Q_2}(z+u\beta).} \tag{19}$$

Indeed, beta has conjugate -beta. In the basis `(1,omega)`, its argument
has coordinates `(z+u,2u)`, whose minimum valuation is exactly one.
The unramified quadratic norm doubles this valuation, giving exactly two.
For theta=0, `z+i*u` has exactly one factor `1+i` in the ramified Gaussian
extension, giving norm valuation one.

At five, -1 is a square and -3=2 is a nonsquare in F5. For odd s,
remove `5^a` from both m and z, where `a=min(v_5(m),v_5(z))`. If the
remaining sum vanished modulo five, either both remaining arguments would
vanish or -3^s would be a square. Both are impossible. Hence

$$v_5(Q)=2\min\{v_5(m),v_5(z)\}\qquad(s\text{ odd}). \tag{20}$$

For even s, cancellation of two nonzero contributions is possible but
not automatic. The local identification in (19) holds at two only;
`Q_5(sqrt(5))` is ramified whereas `Q_5(sqrt(-3))` is unramified.

Likewise, the identity `3=J^-1` in F5 means the reduction
`rho:O -> O/(1-j)=F5`, for which `rho(J)=2`. It is not that identity in
`O/5O=F5[epsilon]/(epsilon^4)`, with `epsilon=j-1`: there
`J=2+2epsilon+epsilon^2` and `3J-1=epsilon+3epsilon^2` is nonzero.
The residue-field rewrite alone discards the ramified layers and the
nontrivial fifth roots of unity.

## Sources and scope

The algebraic manipulations and finite-fibre counts are proved above.
Standard prerequisites were checked against primary expositions:

* J. S. Milne, [Algebraic Number Theory](https://www.jmilne.org/math/CourseNotes/ANT.pdf),
  Example 3.44 and Proposition 7.50: quadratic splitting and unramified
  extensions versus residue fields.
* Kiran Kedlaya, [Notes on Class Field Theory, Section 4.2](https://kskedlaya.org/cft/sec_localcomp.html),
  Proposition 4.2.5: surjectivity of unramified unit norms.
* Keith Conrad, [Hensel's Lemma](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf),
  Theorem 4.5: the square criterion for units of Z2.
* Mircea Mustata, [Zeta Functions in Algebraic Geometry](https://websites.umich.edu/mmustata/zeta_book.pdf),
  Appendix B.2, Proposition B.8 and Corollary B.10: Teichmuller lifts and
  compatible precision coordinates.

No logical type-order theorem, positive Collatz convergence claim,
physical memory, additional carrier selection rule, or independent external
confirmation follows from these norm identities.
