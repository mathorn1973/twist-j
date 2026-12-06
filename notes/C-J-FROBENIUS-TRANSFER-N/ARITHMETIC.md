# Arithmetic transfer, relative norm and two-reference reading

NON-CANONICAL / NO AUTHORITY. Candidate `C-J-FROBENIUS-TRANSFER-N`.
Owner: A. M. Thorn / Codex-Relation-Transfer-20261129/cyclotomic.

Every proposition proved in this note has status **candidate-T** within this
candidate. The underlying Frobenius-lift and Witt-vector framework is
classical; no mathematical priority claim is made. The finite cardinalities
below are algebraically predicted consequences, not results of an executed
enumeration. No scientific program was imported or executed in preparing this
note. The publication and execution boundary is recorded in PREPARATION.md.

The public comparison basis is commit
`43831646f7fc4b099a17ddb2897046ac69d4339b`, Public Canon v118.
This note changes no canonical status. Its carrier is pure arithmetic;
physical placement is NOT_APPLICABLE. In particular, none of its algebraic
maps is thereby an H3 contact or a physically supplied apparatus.

## 1. Carrier, involution and arithmetic derivative

Let

\[
\mathcal O=\mathbb Z[j],\qquad
1+j+j^2+j^3+j^4=0,
\]

with the ordered integral basis \((1,j,j^2,j^3)\). Define

\[
\sigma(j)=j^2,\qquad c=\sigma^2,\qquad c(j)=j^{-1},
\qquad J=1+j^2.
\]

The real fixed ring is \(\mathcal O_F=\mathbb Z[t]\), where

\[
t=j+j^{-1}=\varphi-1,\qquad
t^2=1-t,\qquad t(t+1)=1,\qquad J=tj.
\]

Put

\[
T(x)=x+c(x),\qquad h(x)=x c(x),\qquad
B(x,y)=x c(y)+c(x)y.
\]

Thus \(T,h,B\) take values in \(\mathcal O_F\). The symbol \(T\) here is a
relative trace map, not a claim-status label.

For each rational prime \(\ell\ne5\), the automorphism
\(\sigma_\ell(j)=j^\ell\) satisfies

\[
\sigma_\ell(x)\equiv x^\ell\pmod{\ell\mathcal O}.
\]

Indeed, both reduced maps are ring homomorphisms, agree on the image of the
integers by Fermat's congruence, and agree on the generator \(j\). Consequently

\[
\delta_\ell(x)=\frac{\sigma_\ell(x)-x^\ell}{\ell}
\]

belongs to \(\mathcal O\). In the rest of this note, \(\delta=\delta_2\)
unless another prime is explicitly displayed. Direct expansion gives

\[
\delta(x+y)=\delta(x)+\delta(y)-xy,                                      \tag{1}
\]

\[
\delta(xy)=x^2\delta(y)+y^2\delta(x)+2\delta(x)\delta(y).                 \tag{2}
\]

These are the usual identities of a 2-derivation. They are consequences of
the additive and multiplicative laws of the Frobenius lift \(\sigma\), not
additional axioms on this particular ring. This terminology and its precise
relation to Frobenius lifts are classical [BS, Definition 2.1 and Remark 2.2;
K, Definition 2.1.1 and Example 2.2.4].

Because \(\sigma\) commutes with \(c\), and both fix the integer 2,

\[
\delta(c(x))
=\frac{\sigma(c(x))-c(x)^2}{2}
=c\!\left(\frac{\sigma(x)-x^2}{2}\right)
=c(\delta(x)).                                                         \tag{3}
\]

In particular, \(\delta\) preserves \(\mathcal O_F\), so expressions such as
\(\delta(Tx)\) and \(\delta(h(x))\) below are well-typed in the same ring.

For clarity, the identity \(\sigma(x)=x^2\) is generally false in
\(\mathcal O\). For example,

\[
\sigma(1+j)=1+j^2,\qquad (1+j)^2=1+2j+j^2.
\]

They agree after reduction modulo 2. Their integral discrepancy is precisely
what \(\delta\) records. The Galois map is also distinct from multiplication
by \(j^2\), as required by the existing J-BINARY-NORM-DESCENT claim.

## 2. Relative norm as a trace-transfer identity

**Proposition 2.1 (candidate-T).** For every \(x\in\mathcal O\),

\[
\boxed{h(x)=T(\delta(x))-\delta(T(x)).}                                  \tag{4}
\]

**Proof.** Apply (1) to \(x\) and \(c(x)\), then use (3):

\[
\begin{aligned}
\delta(T(x))
&=\delta(x+c(x))\\
&=\delta(x)+\delta(c(x))-x c(x)\\
&=T(\delta(x))-h(x).
\end{aligned}
\]

Rearrangement gives (4). No division by a quantity of unknown integrality is
used. \(\square\)

This formula specifies an exact relationship between the arithmetic
derivative and the already-used Hermitian norm. It does not identify either
operation with a dynamical update. It also does not claim that a trace alone
determines a norm: the extra term \(T(\delta(x))\) is explicitly retained.

**Proposition 2.2 (candidate-T).** For every \(x\in\mathcal O\),

\[
\boxed{\delta(h(x))=B(x^2,\delta(x))+2h(\delta(x)).}                      \tag{5}
\]

**Proof.** Apply (2) to \(x\) and \(c(x)\), and apply (3):

\[
\begin{aligned}
\delta(xc(x))
&=x^2c(\delta(x))+c(x)^2\delta(x)
  +2\delta(x)c(\delta(x))\\
&=B(x^2,\delta(x))+2h(\delta(x)).
\end{aligned}
\]

This proves the claim. \(\square\)

Both formulas hold for all integral inputs. A finite audit of them does not
replace these proofs or extend them to a physical interpretation.

## 3. Two-reference reading over the real fixed ring

Every \(x\in\mathcal O\) can be written uniquely as

\[
x=a+bj,\qquad a,b\in\mathcal O_F.
\]

To see existence, use \(j^2=tj-1\) to reduce every integral polynomial in
\(j\) to this form. For uniqueness, \(j\notin F=\mathbb Q(t)\) and
\([\mathbb Q(j):F]=2\), so \(1,j\) are linearly independent over \(F\).
Since \(t\) is a unit, \(1,J= tj\) are another integral
\(\mathcal O_F\)-basis of \(\mathcal O\).

Define the reference reading

\[
R(x)=(B(x,1),B(x,J))\in\mathcal O_F^2.
\]

The values are

\[
B(x,1)=2a+tb,\qquad B(x,J)=t^2a+2tb.
\]

Consequently, in the relative bases just declared,

\[
R\binom ab=A\binom ab,
\qquad
A=\begin{pmatrix}2&t\\t^2&2t\end{pmatrix}.                               \tag{6}
\]

Since \(t^3=2t-1\),

\[
\det A=4t-t^3=1+2t=:s,\qquad s^2=5.                                    \tag{7}
\]

The sign notation \(s=\sqrt5\) is fixed by \(s=1+2t\); no numerical
embedding is required. Its other real conjugate is \(-s\), so

\[
N_{F/\mathbb Q}(s)=-5.
\]

### 3.1 Integral matrix and index

Use domain basis \((1,j,j^2,j^3)\), and use ordered output coordinates
\((r_{10},r_{11},r_{20},r_{21})\) for

\[
R(x)=(r_{10}+r_{11}t,\ r_{20}+r_{21}t).
\]

Writing \(x=A_0+A_1j+A_2j^2+A_3j^3\), the identities
\(j^2=tj-1\) and \(j^3=-t-tj\) give

\[
a=A_0-A_2-A_3t,\qquad b=A_1+(A_2-A_3)t.
\]

Substitution into (6) yields the integral matrix

\[
M=
\begin{pmatrix}
2&0&-1&-1\\
0&1&-1&-1\\
1&0&1&-1\\
-1&2&-1&0
\end{pmatrix},\qquad \det M=5.                                         \tag{8}
\]

One way to obtain the determinant without an enumeration is to use (7): the
determinant of the relative map viewed over \(\mathbb Z\) is
\(N_{F/\mathbb Q}(s)=-5\), and the displayed change from the domain
power basis to \((a_0,a_1,b_0,b_1)\) has determinant \(-1\).

Thus \(R\) is injective on the integral carrier and its image has additive
index 5 in \(\mathcal O_F^2\). It is not surjective onto all integral pairs.
In fact its image is exactly

\[
\{(r_1,r_2)\in\mathcal O_F^2:r_2\equiv2r_1\pmod{s\mathcal O_F}\}.       \tag{9}
\]

Necessity follows from
\(2r_1-r_2=(4-t^2)a=(s/t)a\). Conversely, if that congruence holds, set

\[
a=\frac{t(2r_1-r_2)}s\in\mathcal O_F,
\qquad b=t^{-1}(r_1-2a)\in\mathcal O_F.
\]

These values solve (6). The quotient
\(\mathcal O_F/s\mathcal O_F\simeq\mathbb F_5\), under \(t\mapsto2\),
also proves the index directly.

This is an integral trace-pairing phenomenon. The references form a basis;
the exceptional prime in (7) is the relative discriminant prime. It is not a
new prime-selection mechanism.

### 3.2 Exact quotient predictions

For every rational prime \(\ell\ne5\), the determinant in (8) is a unit
modulo \(\ell\), hence

\[
R:\mathcal O/\ell\mathcal O
\longrightarrow(\mathcal O_F/\ell\mathcal O_F)^2
\]

is bijective. This explicitly includes \(\ell=2\). Relative to
\(\mathbb F_4\), (6) then becomes

\[
\begin{pmatrix}0&t\\t^2&0\end{pmatrix},
\]

whose off-diagonal entries are units. Therefore the complete mod-two
enumeration is predicted to have 16 inputs and 16 output pairs.

Modulo 5, the integral cokernel has order 5, so the Smith invariant factors
of (8) are \(1,1,1,5\). The induced map on four-dimensional
\(\mathbb F_5\)-spaces has rank 3, image size \(5^3=125\), and kernel
size 5. Each of its 125 image points therefore has a fibre of size 5.
The input set has \(5^4=625\) elements. These are proved predictions,
not an executed finite census.

An explicit nonzero mod-five kernel witness is

\[
d=j-j^{-1}=2j-t,\qquad x=sd=1+2j+3j^2-j^3.
\]

Its exact readings are

\[
B(d,1)=0,\qquad
B(d,J)=-t d^2=t(4-t^2)=s,
\]

and consequently

\[
\boxed{R(1+2j+3j^2-j^3)=(0,5).}                                        \tag{10}
\]

The coefficient vector \((1,2,3,-1)\) is not zero modulo 5, but both
readings vanish there.

## 4. The binary residue norm and its distinct roles

Write \(k=\mathcal O/2\mathcal O\simeq\mathbb F_{16}\), and let
\(\alpha\) be the image of \(j\). The fixed field of \(c(a)=a^4\) is
\(k_0=\mathbb F_4\). These field identifications and the Frobenius descent
are existing J-BINARY-NORM-DESCENT results, not new results of this candidate.

On the residue field,

\[
h(a)=a^5\in k_0,\qquad
B(a,b)=a b^4+a^4b\in k_0.                                               \tag{11}
\]

The map \(B\) is \(k_0\)-bilinear and alternating. To check
nondegeneracy, for \(a\ne0\) write \(b=az\). Then

\[
B(a,az)=h(a)(z+z^4).
\]

The relative trace \(z\mapsto z+z^4\) has kernel \(k_0\), and hence is
onto \(k_0\). Since \(h(a)\ne0\), some \(z\) makes this pairing nonzero.

The norm has exactly four image values. Its zero fibre is \(\{0\}\), and
each nonzero fibre has size 5: on the cyclic group \(k^\times\) of order
15, the map \(a\mapsto a^5\) has kernel of size 5 and image
\(k_0^\times\) of size 3. Thus the predicted sorted norm fibre sizes are

\[
(1,5,5,5).                                                              \tag{12}
\]

The two-reference map in Section 3 recovers all 16 residues, while this
single norm does not. Neither statement licenses identification of this
\(k_0\)-valued Hermitian pairing with the \(k\)-valued Witt correction
\(ab\). Their formulas and codomains are different.

## 5. Teichmuller carry modulo four

Let \(R_2=\mathcal O/4\mathcal O\). For \(a\in k\), choose an arbitrary
lift \(r\in R_2\), and define

\[
\tau(a)=r^{16}\in R_2.                                                  \tag{13}
\]

This is the Teichmuller lift modulo four. Here is an elementary verification
of the facts used below.

* It is independent of the lift, since
  \((r+2u)^{16}\equiv r^{16}\pmod4\).
* It reduces to \(a\), since \(a^{16}=a\).
* It satisfies \(\tau(a)^{16}=\tau(a)\). Indeed, \(r^{16}-r\) is even,
  so applying the preceding binomial congruence to \(r^{16}=r+2u\)
  proves the assertion.
* This root above \(a\) is unique. Replacing a root \(z\) by \(z+2u\)
  changes \(z^{16}-z\) by \(-2u\) modulo four; another root therefore has
  \(u=0\) modulo two.
* Multiplication is preserved: \(\tau(a)\tau(b)=\tau(ab)\). This follows
  either directly from (13), or from root uniqueness.

Every element of \(R_2\) has a unique expression

\[
\tau(a_0)+2\tau(a_1),\qquad a_0,a_1\in k.                              \tag{14}
\]

The first digit is its residue; after subtracting that digit, the remaining
even element determines the second digit. Multiplication by 2 identifies
\(k\) additively with \(2R_2\), so the second digit is unique.

**Proposition 5.1 (candidate-T).** For all \(a,b\in k\),

\[
\boxed{\tau(a)+\tau(b)
=\tau(a+b)+2\tau((ab)^8)\quad\text{in }R_2.}                            \tag{15}
\]

**Proof.** The inverse of the squaring automorphism on \(k\) is
\(a\mapsto a^8\). Set \(A=\tau(a^8)\), \(D=\tau(b^8)\). Then
\(A^2=\tau(a)\) and \(D^2=\tau(b)\). The element \(A+D\) and
\(\tau((a+b)^8)\) have the same residue, so their squares agree modulo
four. Hence

\[
\tau(a+b)=(A+D)^2
=\tau(a)+\tau(b)+2\tau((ab)^8).
\]

Subtract the last term and use \(-2=2\) in \(R_2\). This gives (15).
\(\square\)

Formula (15) uses literal Teichmuller digits as in (14). The second
**standard Witt coordinate** of \((a,0)+(b,0)\) is instead \(ab\) in
characteristic two. The standard conversion is

\[
(x_0,x_1)\longmapsto\tau(x_0)+2\tau(x_1^{1/2}),
\]

so the two formulas agree. This coordinate distinction is explicitly
present in the standard Witt construction [R, Section 1 and Theorem 2.13].
It cannot be suppressed over \(\mathbb F_{16}\). For example, for
\(a=1,b=\alpha\), the Witt correction is \(\alpha\), whereas the literal
second digit is \(\alpha^8=\alpha^3\ne\alpha\), because \(\alpha\) has
order five.

## 6. Conjugate Teichmuller trace retains norm as its carry

Take \(b=c(a)=a^4\) in (15), and put

\[
s_a=a+a^4\in k_0,\qquad n_a=a^5=h(a)\in k_0.
\]

Since \(n_a^8=n_a^2\) in \(\mathbb F_4\), (15) becomes

\[
\boxed{\tau(a)+\tau(c(a))
=\tau(s_a)+2\tau(n_a^2)\quad\text{in }R_2.}                             \tag{16}
\]

Thus the next literal Teichmuller digit of this particular lifted trace is
the square of the residue norm. Squaring is a bijection on \(k_0\), so
both the residue trace and the residue norm can be recovered from this
two-digit value. This claim is restricted to the 16 Teichmuller-prepared
inputs \(\tau(a)\); it is not a general reconstruction statement for
arbitrary elements of \(\mathcal O/4\mathcal O\).

**Proposition 6.1 (candidate-T, predicted cardinalities).** The map

\[
a\longmapsto \tau(a)+\tau(a^4),\qquad a\in k,
\]

has ten distinct values. Exactly four fibres are singletons and six fibres
have size two.

**Proof.** By uniqueness of the digits in (14), equality of two outputs in
(16) is equivalent to equality of \(s_a\) and \(n_a^2\), hence to equality
of \(s_a\) and \(n_a\). These are the coefficients of the polynomial

\[
X^2+s_aX+n_a=(X-a)(X-a^4)\in k_0[X].
\]

If another \(a'\) has the same trace and norm, it is a root of the same
quadratic, and therefore \(a'\in\{a,a^4\}\). Conversely, conjugate
elements clearly give the same output. The fibres are exactly the orbits
of \(a\mapsto a^4\).

There are four fixed points, namely \(k_0\), each giving a singleton. The
other twelve elements form six pairs. This proves all stated counts.
For a fixed point \(a\in k_0\), formula (16) specifically becomes
\(2\tau(a)\), so the four fixed-point outputs are distinct. \(\square\)

The quantities (4) and (16) are compatible descriptions of a relationship
between trace, norm and arithmetic carry. Formula (4) is an integral
identity for all \(x\in\mathcal O\); (16) concerns a specific Teichmuller
section modulo four. They are not interchangeable input contracts.

## 7. Noncommutation and ramification guards

### 7.1 The arithmetic derivatives need not commute

For integer \(n\), every \(\sigma_\ell\) fixes \(n\), hence

\[
\delta_\ell(n)=\frac{n-n^\ell}{\ell}.
\]

In particular,

\[
\delta_3(2)=-2,\quad \delta_2(-2)=-3,
\qquad
\delta_2(2)=-1,\quad \delta_3(-1)=0.
\]

Therefore

\[
\boxed{\delta_2(\delta_3(2))=-3\ne0=\delta_3(\delta_2(2)).}              \tag{17}
\]

Commutation of the Galois/Frobenius maps does not imply commutation of
their associated arithmetic derivatives.

### 7.2 The exceptional prime five is not a ban on five-adic carries

Every unital endomorphism of \(\mathcal O\) sends \(j\) to a root of
\(\Phi_5\) in \(\mathcal O\), hence to \(j^a\) for
\(a\in\{1,2,3,4\}\). A Frobenius lift modulo \(5\mathcal O\) would
require \(j^a\equiv j^5=1\pmod{5\mathcal O}\). None of the four possible
differences \(j^a-1\) lies in \(5\mathcal O\), as is already evident from
their nonzero coefficient vectors modulo five in the power basis.

Equivalently, with \(\lambda=1-j\), the differences have
\(\lambda\)-valuation one, whereas \(5\mathcal O=(\lambda)^4\). Thus
there is no Frobenius lift modulo \(5\mathcal O\), and no 5-derivation
on \(\mathcal O\) satisfying both standard addition and product laws.

This does not forbid the correction polynomial
\(((x+y)^5-x^5-y^5)/5\), ordinary base-five carries, or the existing
\(\lambda\)-adic multiplication carries. It is specifically an
obstruction to a ring Frobenius lift on this arithmetic carrier. In
particular, reduction modulo \(\lambda\) must not be substituted for the
stronger required reduction modulo \(5\mathcal O\).

## 8. Existing claim ownership and scope separation

The following current canonical claims were read at the public basis stated
above. Their existing results are inputs or comparisons, not new claims
earned by this candidate.

| Existing claim | Owned scope relevant here | Boundary for this candidate |
|---|---|---|
| `J-BINARY-NORM-DESCENT [T]` | \(\mathcal O/2=\mathbb F_{16}\), real residue field \(\mathbb F_4\), Galois/Frobenius descent, norm-trace form, its nondegenerate polarization and five-point singular locus; multiplication motor differs from Frobenius. | Sections 4 and the field premise of Section 5 reuse this structure. They do not earn a second field-integrity, pentad or Frobenius theorem. |
| `CARRY-PENTAD [T]` | Fixed four-coordinate second-weight-bit form, Arf-one pentad, orthogonal symmetry and the typed integral \(A_4\)/cyclotomic bridge. | No new Arf, \(S_5\), prime-selection or frame-selection assertion. |
| `CARRY-QUADRATIC-SYMMETRY [T]` | Prime-free invariant pure quadratic Boolean form \(e_2\), its weight law and the specified first-arity statement. | An arithmetic-derivative comparison with \(e_2\) is attribution and a seam, not a new uniqueness result. |
| `J-MARKED-CARRY-MIRROR [T]` | Specified \(\lambda\)-adic carry mirror, signed relations and its supplied second-device reading. | The operator \(\delta_\ell\) is not the old marked carry or its native implementation. |
| `J-FIXED-INPUT-CARRY-PRECISION [T]` | The next \(\lambda\)-carry coefficient distinguishes \(J\) and \(J^{-1}\) under a fixed carry-only contract. | The present mod-\(2^n\) arithmetic precision must not be substituted for that mod-\(\lambda^n\) contract. |

The original RESULT and PREREG of
`P-J-QUADRATIC-CARRY-NORM-SEAM-2` were also read. They contain a
candidate-T proof that two registered rational quadratic channels coalesce
only modulo two and reconstruct the relative norm in characteristic zero.
This note does not promote that result or claim its channel reconstruction
as new. Its exact current canonical identifier was not established by the
limited matching performed for this note.

The existing notes `C-J-LAMBDA-CARRY-N` and probe
`P-J-LAMBDA-CARRY-ARITHMETIC-1` concern multiplication by \(J\) on
\(\mathcal O/(\lambda^N)\), exact bounded carries and a reversible
compiler under supplied controls. Their all-length construction and finite
audits are distinct from the present \(\delta_\ell\) equations. None of
those supplied-control hypotheses is silently imported as a realization
of the maps in this note.

No result here establishes a native writer, retention interval, read circuit,
reusable apparatus, TIL type promotion, new Shannon information, causal time
direction or physical law. Iterating an arithmetic map and physically
preserving and using its value are different assertions.

## 9. Primary-source correspondence

The written proofs above specialize standard arithmetic structures to the
declared carrier and references. The following primary or author-written
sources fix the relevant external mathematics; they are not a substitute for
the explicit scope of this candidate.

* **[BS] Bhargav Bhatt and Peter Scholze, _Prisms and prismatic cohomology_.**
  Section 2, Definition 2.1 and Remarks 2.2--2.4 give p-derivations,
  Frobenius lifts and length-two Witt vectors. Remark 1.2 attributes the
  earlier framework to Joyal and Buium.
  Author text: <https://www.math.uni-bonn.de/people/scholze/prisms.pdf>.
  Published article: <https://annals.math.princeton.edu/2022/196-3/p05>.
* **[K] Kiran S. Kedlaya, _Notes on prismatic cohomology_, Section 2.**
  Definition 2.1.1 and Lemma 2.1.3 describe the Frobenius-lift equivalence;
  Example 2.2.4 supplies the prime-to-p cyclotomic example. Subsection 2.3
  describes truncated Witt vectors. The hypotheses do not include the
  ramified prime in the cyclotomic conductor.
  <https://kskedlaya.org/prismatic/sec_delta-rings.html>.
* **[R] Joseph Rabinoff, _The Theory of Witt Vectors_, arXiv:1409.7445.**
  Theorem 1.2 and Example 1.3 give strict p-rings and Teichmuller
  representatives. Section 1 derives the first addition correction and the
  higher Witt polynomials. Theorem 2.13 gives the conversion between Witt
  coordinates and literal Teichmuller digits. Section 5 identifies the
  Frobenius lift in the unramified setting.
  <https://arxiv.org/pdf/1409.7445>.
* **[M] J. S. Milne, _Algebraic Number Theory_, version 3.08.**
  Proposition 6.2 gives the integral and ramification structure of
  prime-power cyclotomic fields; Example 8.18 gives the cyclotomic Frobenius
  action and its residue degree.
  <https://www.jmilne.org/math/CourseNotes/ANT.pdf>.

All source correspondence is mathematical. No source is cited as proving
TWIST-J dynamics or the physical realization of an arithmetic operation.
