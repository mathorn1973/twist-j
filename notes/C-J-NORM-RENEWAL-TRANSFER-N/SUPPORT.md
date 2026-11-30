# Prime support, LCM renewal and fixed-input height

**NON-CANONICAL.** Candidate `C-J-NORM-RENEWAL-TRANSFER-N`, owned by
`Codex-Norm-Renewal-20261130` under issue #2175. The derived propositions in
this note have status **candidate-T**. The external theorems are identified
as established literature inputs, not as new TWIST-J results. This note
contains proofs and source analysis only. No scientific program, numerical
search, import or experimental run was used to produce it.

The scope is ordinary positive integers and the actual shortcut Collatz map

\[
 S(n)=\begin{cases}n/2,&n\equiv0\pmod2,\\(3n+1)/2,&n\equiv1\pmod2.\end{cases}
\]

No assertion of convergence, a new positive cycle exclusion, or mathematical
priority is made. No physical layer identification or Canon promotion is
part of this note.

## 1. The norm and its allowed primes

Put

\[
 K=\mathbb Q(\sqrt5),\qquad
 \varphi=\frac{1+\sqrt5}{2},\qquad
 \bar\varphi=\frac{1-\sqrt5}{2},\qquad
 \mathcal O_K=\mathbb Z[\varphi].
\]

Write \(\kappa\) for the nontrivial automorphism of \(K\). For \(n\ge1\),

\[
 \alpha_n=n+\varphi,\qquad
 W(n)=N_{K/\mathbb Q}(\alpha_n)=n^2+n-1.
\]

**Proposition S1 [candidate-T].** The following facts hold.

1. \(W(n)\) is positive, odd and strictly increasing on the positive
   integers, and \(n^2\le W(n)<(n+1)^2\).
2. Every prime divisor other than 5 satisfies \(p\equiv1\) or
   \(4\pmod5\). It splits into two distinct prime ideals in \(K\).
3. \(v_5(W(n))=1\) when \(n\equiv2\pmod5\), and is zero otherwise.

**Proof.** The first assertions follow directly from the polynomial. If
\(p\mid W(n)\), then

\[
 (2n+1)^2\equiv5\pmod p.
\]

For an odd prime \(p\ne5\), this says that 5 is a nonzero square modulo
\(p\). Quadratic reciprocity for the discriminant 5 gives precisely the
two residue classes stated above; equivalently, the minimal polynomial of
\(\varphi\) splits modulo \(p\). Finally, substituting \(n=5m+2\) gives

\[
 W(n)=5(5m^2+5m+1),
\]

whose second factor is 1 modulo 5. The discriminant identity shows that
these are the only values of \(n\) for which 5 divides \(W(n)\). \(\square\)

The word **split prime** below always excludes 5. Such a prime is at least
11. The norm restriction is independent of the Collatz rule.

The affine line \(n+\varphi\) is also essential. General elements of
\(\mathcal O_K\) can grow in an embedding while retaining the same norm
through multiplication by units. The elements considered here have their
coefficient of \(\varphi\) fixed at 1. Their norm already controls their
positive size by the inequalities in S1. Neither unit multiplication nor
norm preservation alone preserves this affine line.

## 2. Exact renewal and a finite LCM certificate

For an actual positive orbit \(n_t=S^t(n_0)\), define

\[
 L_{-1}=1,\qquad
 L_T=\operatorname{lcm}_{0\le t\le T} W(n_t),\qquad
 E_{p,T}=\max_{0\le t\le T}v_p(W(n_t)).
\]

**Proposition S2 [candidate-T].** The exact new contribution at time \(t\)
is the integer

\[
 \Delta_t=\frac{L_t}{L_{t-1}}
 =\frac{W(n_t)}{\gcd(W(n_t),L_{t-1})},
 \qquad
 L_T=\prod_{t=0}^T\Delta_t.
\]

For each prime,

\[
 v_p(\Delta_t)=
 \max\{0,v_p(W(n_t))-E_{p,t-1}\},
\]

with \(E_{p,-1}=0\). A factor in \(\Delta_t\) can therefore be either the
first occurrence of a prime or a higher exponent of a previously seen
prime. Repeated divisibility below the previous maximum contributes
nothing to \(\Delta_t\).

**Proof.** Apply the maximum rule for each prime exponent in an LCM.
\(\square\)

In particular, \(\Delta_t=1\) does not imply that a state has repeated.
Different norms can divide the same accumulated LCM.

For a proposed positive integer \(B\), define the finite set

\[
 A(B)=\{n\ge1:W(n)\mid B\}.
\]

Its elements are exactly the integers

\[
 n=\frac{r-1}{2}
 \quad\text{where}\quad
 d\mid B,\quad r\ge3\text{ is odd},\quad r^2=4d+5.
\]

Thus \(|A(B)|\le\tau(B)\), where \(\tau\) is the divisor-counting
function. This description is an exact finite audit, not a height
approximation.

**Proposition S3 [candidate-T].** A finite set \(R\subseteq A(B)\) satisfying

\[
 n_0\in R,\qquad S(R)\subseteq R
\]

certifies \(L_T\mid B\) for every \(T\). Conversely, every bounded positive
orbit admits such a certificate for some \(B\).

**Proof.** Forward invariance keeps every iterate in \(R\), so each of its
norms divides \(B\). Conversely, a bounded positive orbit has a finite set
of visited states. Take that set for \(R\), and take the LCM of their norms
for \(B\). \(\square\)

This certificate distinguishes an independently proposed bound from an
assertion that a bound exists. For a proposed \(B(n_0)\), the set, its
arrows and its cycles can all be checked finitely. To certify convergence
to the usual cycle, the part reachable from \(n_0\) must have only the
cycle \(1\mapsto2\mapsto1\). Boundedness alone establishes eventual
periodicity.

If more than \(|A(L_t)|\) subsequent states are visited while the LCM stays
equal to \(L_t\), some state repeats. This gives a finite waiting bound for
**new prime powers or a cycle**. It does not require an S-unit theorem.

## 3. Reduction to an S-unit equation

Let \(P\) be a fixed finite set of \(k\) split rational primes and set

\[
 \mathcal A(P)=
 \{n\ge1:\text{every prime factor of }W(n)\text{ lies in }P\cup\{5\}\}.
\]

The value \(W(1)=1\) is admitted. Let \(\mathcal S\) consist of both real
places of \(K\), all prime ideals over primes in \(P\), and the ramified
prime over 5. It has \(2k+1\) finite places and \(2k+3\) places in total.

For \(n\in\mathcal A(P)\), put

\[
 u_n=\frac{n+\varphi}{\sqrt5},\qquad
 v_n=\kappa(u_n)=-\frac{n+\bar\varphi}{\sqrt5}.
\]

These nonzero numbers satisfy

\[
 u_n+v_n=1.
\]

Both are \(\mathcal S\)-units. Indeed, \(n+\varphi\) is an algebraic
integer with norm supported on \(P\cup\{5\}\); it has no nonzero valuation
outside prime ideals above this set. Division by \(\sqrt5\) only changes
the valuation at the ramified prime already included in \(\mathcal S\).
The same holds for the conjugate.

This checks every hypothesis needed for a two-variable S-unit theorem:
a fixed number field, a finite specified set of places containing all
archimedean places, two nonzero S-units, and nonzero fixed coefficients
equal to 1. The map \(n\mapsto(u_n,v_n)\) is injective.

The two-variable S-unit finiteness and effective height results used below
are established number theory. The application to this norm family is a
derived consequence, not a claim that the external theorems are new.

## 4. A uniform count using the two root orientations

The following external theorem gives a bound depending on the number of
allowed primes, without depending on their magnitudes.

**Established input BS.** Beukers and Schlickewei [BS, Theorem 1.1] prove
that, for the rational closure of a finitely generated multiplicative
subgroup of \((\mathbb C^*)^2\) of rank \(r\), the equation \(x+y=1\)
has at most \(2^{8r+8}\) solutions. Rational closure here means adjoining
pairs whose positive integer powers belong to the original group. The
bound applies in particular to the original subgroup.

**Proposition S4 [candidate-T, using BS].** For every set \(P\) of \(k\)
split primes,

\[
 \boxed{|\mathcal A(P)|\le 2^{9k+24}.}
\]

**Proof.** Write \((p)=\mathfrak p\bar{\mathfrak p}\) for each \(p\in P\).
The element \(\alpha_n=n+\varphi\) cannot be divisible by both prime ideals.
Otherwise it would lie in \(p\mathcal O_K\), contradicting its coefficient
1 in the integral basis \(1,\varphi\). Consequently, for each \(p\), its
nonzero valuation, if any, occurs in at most one of the two prime ideals.

Choose one of the two ideals for every \(p\in P\). There are \(2^k\)
choices. For a choice \(\varepsilon\), let \(\mathcal S_\varepsilon\)
contain the chosen \(k\) ideals, the prime over 5, and both real places.
Every \(u_n\) belongs to the group of \(\mathcal S_\varepsilon\)-units
for at least one such choice. Primes absent from \(W(n)\) can be assigned
either orientation; this only overcounts.

The S-unit rank formula gives

\[
 \operatorname{rank}\mathcal O_{K,\mathcal S_\varepsilon}^{*}
 =|\mathcal S_\varepsilon|-1=k+2.
\]

Consider the graph subgroup

\[
 \Gamma_\varepsilon=
 \{(u,\kappa(u)):u\in\mathcal O_{K,\mathcal S_\varepsilon}^{*}\}
 \subset(\mathbb C^*)^2.
\]

Its rank is \(k+2\), since the graph map is an injective group homomorphism.
The set \(\mathcal S_\varepsilon\) need not be invariant under conjugation:
the second coordinate is permitted to belong to the conjugate group.
The BS theorem concerns a subgroup of pairs and has no requirement that
the two coordinates use the same chosen finite places.

For this orientation the equation has at most

\[
 2^{8(k+2)+8}=2^{8k+24}
\]

solutions. Taking the union of the \(2^k\) orientation classes and using
the injection from \(n\) proves the claimed bound. \(\square\)

Using all \(2k\) split prime ideals at once would instead give rank
\(2k+2\) and the weaker bound \(2^{16k+24}\). Doubling that rank once
again by ignoring the conjugation relation is unnecessary. The orientation
argument uses the fixed coefficient of \(\varphi\), not an independence
assumption about the two conjugates.

## 5. A bound on the LCM without an assumed prime count

Let \(n_1,\ldots,n_N\) be any \(N\ge1\) distinct positive integers, and
put \(L=\operatorname{lcm}(W(n_1),\ldots,W(n_N))\). No dynamical rule is
needed in this section.

Define the integer

\[
 q(N)=\min\{q\in\mathbb Z_{\ge0}:N\le2^{9q+24}\}.
\]

This definition uses integer comparisons only.

**Proposition S5 [candidate-T, using BS].** One has

\[
 \boxed{L\ge\frac{(q(N)+10)!}{10!}.}
\]

Also \(L\ge\max_i W(n_i)\), independently of this bound.

**Proof.** Let \(k\) be the number of split primes dividing \(L\).
Proposition S4 gives \(N\le2^{9k+24}\), so \(k\ge q(N)\). List those
primes in increasing order. Because they are distinct integers at least
11, their \(j\)-th member is at least \(j+10\). Their product divides
\(L\), yielding

\[
 L\ge\prod_{j=1}^{q(N)}(j+10)=\frac{(q(N)+10)!}{10!}.
\]

The empty product is 1. \(\square\)

This bound is extremely loose. It nevertheless has an unconditional
asymptotic consequence. Along any sequence of finite sets with
\(N\longrightarrow\infty\),

\[
 \log L\ge
 \left(\frac1{9\log2}+o(1)\right)\log N\log\log N.
\]

To see this, use \(q(N)=(\log N)/(9\log2)+O(1)\) and the elementary
integral lower bound
\(\log(q!)\ge\int_1^q\log x\,dx=q\log q-q+1\).
In particular, for every fixed positive real \(a\), eventually \(L>N^a\).
This statement concerns arbitrary distinct positive integers. It is not a
Collatz-specific growth estimate and does not contradict the much larger
elementary upper bounds available along a Collatz orbit.

## 6. What finite support says about an actual orbit

**Proposition S6 [candidate-T, using BS for the support implication].** For
one positive shortcut Collatz orbit, the following are equivalent:

1. its states are bounded;
2. it is eventually periodic;
3. its accumulated LCMs \(L_T\) are bounded;
4. only finitely many rational primes occur among all its norms \(W(n_t)\).

**Proof.** A bounded orbit visits a finite set, so determinism gives a
repeated state and eventual periodicity. Eventual periodicity gives a
finite set of visited states, hence bounded LCM and finite prime support.
If \(L_T\le B\), then \(n_t^2\le W(n_t)\le B\), proving boundedness.
Finally, finite prime support puts every state in one finite set
\(\mathcal A(P)\) by S4, again proving boundedness. \(\square\)

The equivalence between boundedness and eventual periodicity uses only a
deterministic map on positive integers. It does not identify the eventual
cycle.

**Corollary S6a [candidate-T].** If a positive Collatz orbit is unbounded,
then all its states are distinct and \(n_t\longrightarrow+\infty\).
Moreover,

\[
 P^+(W(n_t))\longrightarrow+\infty,
\]

where \(P^+(m)\) is the greatest prime divisor, with \(P^+(1)=1\).

**Proof.** A repeated state would make the orbit eventually periodic and
bounded. A sequence of distinct positive integers visits each finite
initial interval only finitely often, so it tends to infinity. For a fixed
real bound \(Y\), take the finite set of all allowed split primes at most
\(Y\). The integers whose norms have no larger prime lie in its finite
set \(\mathcal A(P)\). Eventually the orbit has left this set. \(\square\)

The last argument also proves that \(P^+(W(n))\to\infty\) as positive
\(n\to\infty\), without a trajectory. Thus the prime-renewal conclusion
is not special to Collatz.

For a nonperiodic orbit, S5 applies to its first \(T+1\) states with
\(N=T+1\). Also, after fixing any set of \(k\) allowed split primes,
more than \(2^{9k+24}\) visited states supported on that set force a repeat.
This is a waiting bound for **a new prime or a cycle**, as distinct from
the new-prime-power bound in section 2.

An ever larger greatest prime factor does not mean that each late step
contains a prime never seen at an earlier step. The set of earlier primes
changes with time. None of these statements supplies a per-step novelty
claim.

## 7. An effective size bound when the prime set is specified

This section supplies an explicit literature-dependent bound. It has not
been evaluated numerically and is not proposed as a practical trajectory
bound.

**Established input GY.** Gyory and Yu [GY, Theorem 1] give a height bound
for \(ax+by=1\), with nonzero fixed coefficients in a number field of
degree \(d\), and \(x,y\) S-units. Their hypotheses include all infinite
places in \(\mathcal S\), \(s=|\mathcal S|\ge2\), and
\(H\ge\max\{h(a),h(b),1,\pi/d\}\). Let
\(\ell(z)=\max\{1,\log z\}\), and let \(P_*\) be the largest norm of
a finite prime in \(\mathcal S\). Their bound is

\[
 \max\{h(x),h(y)\}
 < C(d,s)P_*R_{\mathcal S}
 \left(1+\frac{\ell(R_{\mathcal S})}{\ell(P_*)}\right)H,
\]

where \(h\) is the absolute logarithmic height, \(R_{\mathcal S}\) is
the S-regulator, and

\[
 C(d,s)=s^{2s+7/2}\,2^{7s+27}\log(2s)\,
 d^{2(s+1)}\bigl(\ell(2d)\bigr)^3.
\]

For our conjugate pair, take \(a=b=1\), \(d=2\), \(H=2\), and the
conjugation-invariant set \(\mathcal S\) from section 3. Then
\(s=2k+3\) and \(P_* =\max(\{5\}\cup P)\). All coefficients and
places have now been specified.

One can eliminate an unevaluated S-regulator by the following elementary
field facts and [GY, Remark 3, equation (7)]. The ring
\(\mathbb Z[\varphi]\) is norm Euclidean: rounding both coefficients of
an element of \(K\) gives an error \(a+b\varphi\), with
\(|a|,|b|\le1/2\), whose absolute norm is at most
\(a^2+|ab|+b^2\le3/4<1\). Hence its class number is 1. Since
\(\varphi\) is a unit greater than 1, its ordinary regulator satisfies
\(R\le\log\varphi\). The regulator inequality in GY therefore yields

\[
 R_{\mathcal S}\le R_0,
 \qquad
 R_0=(\log\varphi)(\log5)\prod_{p\in P}(\log p)^2.
\]

The empty product is 1. Define

\[
 B(P)=2C(2,2k+3)P_*R_0
 \left(1+\frac{\ell(R_0)}{\ell(P_*)}\right).
\]

The function of the regulator on the right is increasing for positive
regulators, so replacing \(R_{\mathcal S}\) by \(R_0\) preserves the
upper bound.

**Proposition S7 [candidate-T, using GY].** Every \(n\in\mathcal A(P)\)
satisfies

\[
 \boxed{n<\sqrt5\,\exp(B(P)).}
\]

**Proof.** GY gives \(h(u_n)<B(P)\). Multiplication of heights gives

\[
 h(n+\varphi)\le h(u_n)+h(\sqrt5)
 < B(P)+\tfrac12\log5.
\]

Since \(n+\varphi\) is an algebraic integer of norm \(W(n)>0\), the
definition of height gives
\(h(n+\varphi)\ge\tfrac12\log W(n)\). Therefore
\(W(n)<5\exp(2B(P))\). Use \(n^2\le W(n)\). \(\square\)

Thus a specified finite prime enclosure gives both a finite state count
and an effective height ceiling. It also gives a finite exponent ceiling
for every allowed prime and hence a bound on all LCMs of those norms.
No extra hypothesis bounding old prime exponents is needed.

The missing premise in a general Collatz application is a finite enclosure
\(P(n_0)\) proved from the dynamics. The S-unit theorem does not provide
that enclosure. The additive term in a Collatz step can introduce new
prime ideals, so multiplication by a norm-one unit would not supply the
required argument either.

## 8. The exact input budget for a repeated parity word

Fix a nonempty parity word of length \(\ell\) containing \(s\) odd
steps. Its affine expression, on inputs that actually follow the word, is

\[
 F(n)=\frac{cn+A}{d},\qquad c=3^s,\quad d=2^\ell,\quad A\in\mathbb Z_{\ge0}.
\]

Write \(h=c-d\) and \(H(n)=hn+A\). The integer \(h\) is odd and
nonzero. Direct substitution gives

\[
 H(F(n))=\frac cd H(n).
\]

**Proposition S8 [candidate-T].** If an actual positive orbit repeats this
word \(r\) times and \(H(n_0)\ne0\), then

\[
 \boxed{\ell r\le v_2(H(n_0)).}
\]

In particular, for a growth word \(c>d\), the hypothesis
\(H(n_0)\ne0\) always holds, and

\[
 n_0\ge\frac{d^r-A}{c-d}.
\]

**Proof.** The block-end states are integers, and iteration gives

\[
 d^rH(n_{r\ell})=c^rH(n_0).
\]

Because \(c\) is odd, \(d^r\mid H(n_0)\). This proves the valuation
bound. For a growth word, \(H(n_0)>0\), so divisibility also implies
\(H(n_0)\ge d^r\), proving the size bound. \(\square\)

Integrality of the displayed affine formula is only a necessary condition
in this proof. It is not being substituted for verification of the actual
parities. The excluded case \(H(n_0)=0\) is a fixed point of the block
map and must not be assigned a finite valuation bound.

For the word \(110\), one has \(c=9\), \(d=8\), \(A=5\), and hence

\[
 r\le\left\lfloor\frac{v_2(n_0+5)}3\right\rfloor,
 \qquad n_0\ge8^r-5.
\]

The input-size cost is attained by actual parity prefixes. For integers
\(R\ge1\) and odd \(m\ge1\), take \(n_0=8^Rm-5\). For each
\(0\le j<R\), the block starts at

\[
 n_{3j}=9^j8^{R-j}m-5=8z-5
\]

for a positive integer \(z\), and its three actual steps are

\[
 8z-5\longmapsto12z-7\longmapsto18z-10\longmapsto9z-5.
\]

They have parities \(110\) and remain positive. Also
\(v_2(n_0+5)=3R\). This is a symbolic family, not a sampled computation.

A lower bound on prime renewal during repeated growth words would
therefore be a cost of a finite input-precision budget. It would not show
that one fixed input can repeat a growth word indefinitely. Variable words
change \(c,d,A\), so S8 does not produce a bound on all future blocks.

## 9. Fixed-input limits and finite audit targets

For a fixed initial state, an upper bound on \(L_T\) independent of \(T\)
would already prove boundedness by S6. Its mere existence cannot be
assumed as an intermediate lemma in a proof of boundedness.

There is an unconditional elementary upper bound with time dependence.
Since

\[
 n_t+1\le(3/2)^t(n_0+1),
\]

one has

\[
 L_T\le\prod_{t=0}^T W(n_t)
 <(n_0+1)^{2(T+1)}(3/2)^{T(T+1)}.
\]

This permits the factorial lower bound in S5; it supplies no contradiction
for a nonperiodic orbit. Replacing the actual integer size by a single
prime-adic valuation would not remove this gap.

The following are concrete finite audit targets for a separately frozen
contract. None has been executed here.

| Input proposed in advance | Exact finite object to check | What a passing certificate establishes |
| --- | --- | --- |
| A positive integer \(B\) and \(n_0\) | Divisors of \(B\), the square criterion for \(A(B)\), and a forward-invariant subset containing \(n_0\) | A bound on every future LCM and an explicit eventual cycle |
| A finite prime set \(P\) and \(n_0\) | The complete S-unit solution set \(\mathcal A(P)\), using a certified bound and exhaustive solution method, followed by its Collatz arrows | A prime-support enclosure only if forward invariance is actually proved |
| A parity word, a positive input, and a claimed repetition length | The actual word validity and the integer divisibility \(2^{\ell r}\mid H(n_0)\) | The exact finite input-precision budget for that repeated word |
| A finite list of actual positive states | Its norm factorizations and the identities for \(\Delta_t\) in S2 | A separation of new primes, new exponents and repeated contributions |

The useful open target is a dynamically proved finite prime enclosure or
a finite LCM closure certificate whose construction is justified from the
input. Such a result would convert local renewal information into global
positive-size control. The norm identities, S-unit bounds and repeated-word
precision bound above do not supply that missing dynamical statement.

## Primary sources and dependency boundary

**[BS]** F. Beukers and H. P. Schlickewei, *The equation x+y=1 in finitely
generated groups*, Acta Arithmetica **78** (1996), 189-199,
[DOI 10.4064/aa-78-2-189-199](https://doi.org/10.4064/aa-78-2-189-199).
Theorem 1.1, page 189, is the rank-dependent bound used in S4.
[Publisher record](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/78/2/109078/the-equation-x-y-1-in-finitely-generated-groups).
[Primary paper PDF](https://matwbn.icm.edu.pl/ksiazki/aa/aa78/aa7826.pdf).
[Author-hosted copy, with Theorem 1.1](https://webspace.science.uu.nl/~beuke106/s-units.pdf).

**[GY]** K. Gyory and K. Yu, *Bounds for the solutions of S-unit equations
and decomposable form equations*, Acta Arithmetica **123** (2006), 9-41,
[DOI 10.4064/aa123-1-2](https://doi.org/10.4064/aa123-1-2).
Section 2 defines the S-unit rank, regulator and height conventions;
Theorem 1, page 11, provides the effective bound; Remark 3, equation (7),
page 12, supplies the S-regulator comparison.
[Primary paper PDF](https://www.impan.pl/shop/publication/transaction/download/product/83173).

S1-S3 and S8 are elementary derivations. S4, S5 and the finite-support
direction of S6 use BS and the S-unit rank formula. S7 uses the explicit
GY height theorem in addition to elementary field and height facts.
The consequences are candidate-T applications at the scope stated here;
they are not numerical confirmations, original versions of the cited
theorems, or established Collatz convergence results.
