# An exact binary-digit transfer into ramified contact records

**NON-CANONICAL / NO AUTHORITY.** Candidate
C-J-DYNAMIC-RESOURCE-CLOSURE-N, owner
A. M. Thorn / Codex-Dynamic-Resource-20261130, issue #2177.
PUBLIC comparison basis: 43831646f7fc4b099a17ddb2897046ac69d4339b.

**Status: candidate-T, written algebra only.** No new scientific program
or finite enumeration was executed. This construction uses the supplied
L1 relative-contact law. The preparation, marked basis and mathematical
readers are explicit premises. It is not a realization by the distinct
native U law, a physical reader or an autonomous Collatz iteration.

The four-slot scalar construction in [CONTACT.md](CONTACT.md), Section 6,
uses two contacts to expose the quotient and remainder of division by two.
Here is its full four-coordinate analogue and the exact ramified precision
needed to recover the complete binary residue.

## 1. Fixed carrier, section and contact

Let

\[
 O=\mathbb Z[j],\quad 1+j+j^2+j^3+j^4=0,\quad
 \rho=j^2,\quad \pi=1-j,\quad \delta=1-\rho.
\]

Use the fixed coefficient basis \((1,j,j^2,j^3)\). Its binary section is

\[
 \mathcal R=\left\{\sum_{i=0}^3 a_i j^i:a_i\in\{0,1\}\right\}.
 \tag{T1}
\]

For every \(x\in O\), exactly one \(r(x)\in\mathcal R\) satisfies
\(x-r(x)\in2O\). Define

\[
 u(x)=\frac{x-r(x)}2\in O,\qquad x=2u(x)+r(x).
 \tag{T2}
\]

This is coefficientwise Euclidean division, including negative integer
coefficients. The sixteen-element quotient \(O/2O\) is the binary residue
carrier. Section (T1) is a marked choice, not an unmarked consequence of
symmetry.

The contact is the existing total map

\[
 C(a,b)=
 \begin{cases}
 ((a+b+\rho(a-b))/2,(a+b-\rho(a-b))/2),&a-b\in2O,\\
 (a,b),&a-b\notin2O.
 \end{cases}
 \tag{T3}
\]

Its admission, refusal, inverse and conserved accounts are those of
RELATIVE-CONTACT-INTEGRAL-LAW. See the
[current contact proof](https://github.com/mathorn1973/twist-j/blob/43831646f7fc4b099a17ddb2897046ac69d4339b/notes/C-J-INTEGRAL-RELATIVE-CONTACT-N/PROOF.md).
The existing arithmetic gives

\[
 \delta=\pi(1+j),\qquad (1+j)^{-1}=-j-j^3,\qquad
 (5)=(\pi^4),\qquad O/(\pi)=\mathbb F_5.
 \tag{T4}
\]

Thus \(\delta\) is an associate of \(\pi\), not a unit of O.
Division by it is an exact partial operation on \(\delta O\).
The binary and ramified residue structures remain different.

## 2. One fixed layer exposes all four binary coefficients

Prepare thirty-two marked slots, one pair \((x,r)\) for each
\(r\in\mathcal R\). Apply C once to each of the sixteen disjoint pairs,
in a fixed order or in one parallel layer. Denote the output pair by
\((X_r,Y_r)\).

**Theorem T1 [candidate-T].** Exactly one pair is admitted, namely
\(r=r(x)\), and the complete output is

\[
 (X_r,Y_r)=
 \begin{cases}
 (x-\delta u(x),r+\delta u(x)),&r=r(x),\\
 (x,r),&r\ne r(x).
 \end{cases}
 \tag{T5}
\]

Both \(u(x)\) and \(r(x)\) are fixed linear readings over
\(\mathbb Q(j)\) of this actual complete output. The reader need not be
told which contact was admitted.

**Proof.** The references represent exactly the sixteen cosets of \(2O\),
so exactly one difference is divisible by two. Substitution of
\(x-r=2u\) in (T3) gives (T5). When \(u=0\), that admitted contact
fixes its pair but remains uniquely admitted.

Every pair sum is preserved. Put

\[
 B_r=X_r+Y_r=x+r,\qquad B_0=x.
\]

The actual reference r is therefore \(B_r-B_0\), read from the counted
output itself. Define

\[
 V=\sum_{r\in\mathcal R}\bigl(Y_r-(B_r-B_0)\bigr).
\]

Only the admitted pair contributes. Thus

\[
 \boxed{u(x)=V/\delta,\qquad r(x)=B_0-2V/\delta.}
 \tag{T6}
\]

These are fixed linear expressions in the output. On the preparation
family, \(V\in\delta O\) and both quotients in (T6) lie in O.
This proves the exact reading domain and result. \(\square\)

The reader admits a purely integer implementation on that domain because

\[
 \delta^{-1}=(2-j+j^2-2j^3)/5.
 \tag{T7}
\]

Multiplying the numerator by \(1-j^2\) gives five. Hence the reader uses
integer ring multiplication and exact division by five. This does not
make either reader another allowed contact gate or a feedback circuit.

## 3. Full preparation accounts

Write \(h(z)=z\bar z\) and
\(q(z)=\operatorname{Tr}_{\mathbb Q(j)/\mathbb Q}h(z)/2\).
The initial complete accounts are

\[
 \boxed{\Sigma=16x-8j^4,\qquad H=16h(x)+20,\qquad
 Q=16q(x)+40.}
 \tag{T8}
\]

They are preserved by the contact layer; the inverse contacts restore
all coordinates.

Indeed, each basis coefficient occurs in eight references, so
\(\sum_r r=8(1+j+j^2+j^3)=-8j^4\).
The diagonal terms of \(\sum_r r\bar r\) contribute \(4\cdot8=32\).
Each ordered off-diagonal coefficient pair occurs four times, and

\[
 \sum_{i\ne k,\ 0\le i,k\le3}j^{i-k}
 =(1+j+j^2+j^3)\overline{(1+j+j^2+j^3)}-4=1-4=-3.
\]

The reference Hermitian account is therefore \(32+4(-3)=20\);
its positive half-trace is forty. These are written finite sums, not
a reported numerical enumeration or an account minimum.

The construction prepares sixteen copies of the input and all sixteen
fixed references. It does not copy an unknown input, generate its own
bank, or restore occupied auxiliaries for a second scalar step.
Neither thirty-two slots nor sixteen contacts is asserted minimal.

## 4. Exact separation of the binary section

**Lemma T2 [candidate-T].** Reduction modulo \(\pi^3\) is injective
on \(\mathcal R\), while reduction modulo \(\pi^2\) is not.

**Proof.** A difference of two section representatives is

\[
 P(j)=a_0+a_1j+a_2j^2+a_3j^3,\qquad a_i\in\{-1,0,1\}.
\]

Putting \(j=1-\pi\) gives exactly

\[
 P(j)=c_0-c_1\pi+c_2\pi^2-a_3\pi^3,
\]
\[
 c_0=a_0+a_1+a_2+a_3,\quad
 c_1=a_1+2a_2+3a_3,\quad c_2=a_2+3a_3.
 \tag{T9}
\]

If \(c_0\ne0\), then \(1\le|c_0|\le4\), so it is a unit at \(\pi\)
and \(v_\pi(P(j))=0\).
If \(c_0=0\), there are equally many positive and negative coefficients,
at most two of each. Consequently \(|c_1|\le4\): a one-versus-one
index difference is at most three, while the largest two-versus-two
difference is \((3+2)-(1+0)=4\). A nonzero \(c_1\) is therefore a unit
at \(\pi\), giving valuation one. If also \(c_1=0\), a nonzero
\(c_2\), whose absolute value is at most four, gives valuation two.

Finally \(c_2=0\) forces \(a_2=-3a_3\). Both coefficients are in
\(\{-1,0,1\}\), so \(a_2=a_3=0\). Then \(c_1=0\) forces \(a_1=0\),
and \(c_0=0\) forces \(a_0=0\). Every nonzero difference thus has
valuation at most two, proving injectivity modulo \(\pi^3\).

It fails one layer lower: the distinct representatives

\[
 a=1+j^3,\qquad b=j+j^2
\]

have

\[
 d=a-b=(1-j)(1-j^2)=\pi^2(1+j),
 \tag{T10}
\]

of exact valuation two. \(\square\)

## 5. Sharp precision of the complete output

**Theorem T3 [candidate-T].** On the preparation family of Section 2,
the complete output modulo \(\pi^4\), equivalently modulo the rational
ideal \((5)\), determines the exact binary representative
\(r(x)\in\mathcal R\). The complete output modulo \(\pi^3\) does not.
Four is therefore the least uniform ramified precision for this exact
reading problem.

**Sufficiency.** The output modulo \(\pi^4\) gives V modulo \(\pi^4\).
Division by \(\delta=\pi(1+j)\) on its known ideal domain is well defined
into \(O/(\pi^3)\): changing a lift by \(\pi^4O\) changes the quotient
by \(\pi^3O\). Equation (T6) therefore determines \(u(x)\) and \(r(x)\)
modulo \(\pi^3\). Lemma T2 identifies the unique representative.
This recovers the binary residue, not the unbounded input x.

**Necessity.** With a,b,d from (T10), take

\[
 x=a,\qquad x'=6a-5b.
 \tag{T11}
\]

Their binary representatives are a and b, since \(x'\equiv b\pmod{2O}\).
Their input difference is \(x'-x=5d\), of exact \(\pi\)-valuation six.
For x=a the admitted pair has quotient zero, so the layer fixes that
entire preparation. For x', the b-pair has quotient
\((x'-b)/2=3d\), and its second coordinate changes by

\[
 3\delta d=3\pi^3(1+j)^2,
 \tag{T12}
\]

of exact valuation three. Comparing the two complete outputs, every
pair other than b has first-coordinate difference \(5d\) and
second-coordinate difference zero. At b the first-coordinate difference
is \(5d-3\delta d\), of valuation three, and the second-coordinate
difference is \(3\delta d\).

The complete outputs therefore agree modulo \(\pi^3\), but their
binary representatives differ. The same witness defeats every smaller
precision. \(\square\)

## 6. The transfer and its continuation boundary

A fixed preparation followed by actual guarded contacts produces a record
whose fixed ideal-quotient reader recovers \((u(x),r(x))\). The binary
branch distinctions become readable in the ramified layers at five.

| Preparation family | Binary output | Least sufficient complete output precision |
| --- | --- | --- |
| Four scalar slots \((n,0,n,1)\) in CONTACT, Section 6 | \(n\bmod2\in\{0,1\}\) | \(\pi^2\) |
| Thirty-two slots \((x,r)_{r\in\mathcal R}\) here | \(x\bmod2O\), in the marked sixteen-element section | \(\pi^4\) |

Both statements have explicit witnesses against the next lower precision.
They do not identify a binary digit with a fifth-base digit, change the
number field, or identify precision with a TIL construction order.

This is not a closed reduced update at five. In (T11), the complete
**inputs** already agree modulo \(\pi^4\), while their outputs differ
there. The actual contact still tests the full binary residue. Its finite
ramified output record cannot replace the full input for future evolution.
The existing all-modulus quotient obstruction remains intact.

The sixteen contacts are disjoint and each has fifth power equal to the
identity. Their complete layer also has fifth power equal to the identity.
Repeating it does not iterate division by two or the scalar Collatz map.

No information is created in the complete state: \(x=B_0\) remains
exactly readable and the full evolution is invertible. The result moves
an existing distinction into a particular observable relation. It is a
preparation-to-record construction with exact accounts and sharp reading
precision, not an automatically renewing arithmetic processor.

A continuing processor must still construct an admitted next preparation,
retain or restore every reference and remainder, and pay for its complete
future resource. No such feedback law or fixed-input height bound is
asserted here. The finite reversible obstruction in
[REALIZATION.md](REALIZATION.md) continues to apply.

**Falsifiers:** an input violating (T5)-(T8); two distinct binary
representatives equal modulo \(\pi^3\); a failure of the displayed
lower-precision witness; or a recovery error from the complete output
modulo \(\pi^4\) under its exact ideal-quotient domain.
Changing the section, preparation, contact or reader changes the contract.
