# Frobenius corrections and finite arithmetic precision

NON-CANONICAL / NO AUTHORITY. Candidate C-J-FROBENIUS-TRANSFER-N.
Owner: A. M. Thorn / Codex-Relation-Transfer-20261129.
Claim: https://github.com/mathorn1973/twist-j/issues/2171.

Every mathematical result asserted here has **candidate-T** status in this
package. These are written proofs and specializations of classical algebra,
not executed finite audits, a novelty claim, or Canon promotion. Read
PREREG.md and PREPARATION.md for the frozen scope and publication boundary.
Placement is NOT_APPLICABLE: no physical or L1-L6 interpretation is proved.

## 1. Carrier, symmetries and the unique correction

Put O=Z[j], where Phi_5(j)=1+j+j^2+j^3+j^4=0, and K=Q(j).
The ordered integral basis is (1,j,j^2,j^3); O is torsion-free over Z.
Let c(j)=j^4. For each rational prime l different from 5, define
sigma_l(j)=j^l. Its exponent is taken modulo 5. The maps sigma_l are
commuting automorphisms, and c=sigma_2^2, sigma_2^4=id.

**Proposition 1 (candidate-T).** The map sigma_l is the unique unital ring
endomorphism of O lifting the l-power Frobenius on O/lO. Consequently

    delta_l(x) = (sigma_l(x)-x^l)/l

is a well-defined, uniquely determined map O -> O.

**Proof.** For an integral polynomial f, reduction in characteristic l gives
f(j)^l=f(j^l). Thus sigma_l(x)-x^l is in lO, meaning that each coefficient
in the declared integral basis is divisible by l. Torsion-freeness makes
the quotient unique. A unital endomorphism fixes Z and sends j to a root
of Phi_5 in K, hence to one of j,j^2,j^3,j^4. These four images give exactly
the four automorphisms. If two distinct images agreed modulo lO, then
j^a-j^b would belong to lO. Its absolute norm is 5: j^b is a unit and
the conjugates of j^(a-b)-1 have product Phi_5(1)=5. The norm of an element
of lO is divisible by l^4. For l different from 5 this is impossible.
The already constructed sigma_l is therefore the only lift. QED.

The correction is the classical l-derivation associated with a Frobenius
lift. This terminology and its cyclotomic examples are explicit in
[Kedlaya, Sections 2.1-2.2](https://kskedlaya.org/prismatic/sec_delta-rings.html),
especially Lemma 2.1.3 and Example 2.2.4. We specialize that theory to O;
we do not claim to introduce the construction.

## 2. The mixed-term identities and the fixed anchors

Define the integral polynomial

    C_l(X,Y) = sum_{i=1}^{l-1} (binomial(l,i)/l) X^i Y^(l-i).

The coefficients are integers because l is prime. C_2(X,Y)=XY.

**Proposition 2 (candidate-T).** For every x,y in O,

    delta_l(x+y) = delta_l(x)+delta_l(y)-C_l(x,y),
    delta_l(xy)  = x^l delta_l(y)+y^l delta_l(x)
                  +l delta_l(x)delta_l(y).

Also delta_l(0)=delta_l(1)=0 and delta_l commutes with c.

**Proof.** Subtract (x+y)^l from sigma_l(x)+sigma_l(y), divide by l,
and expand the binomial. For multiplication expand
(x^l+l delta_l(x))(y^l+l delta_l(y)), subtract x^l y^l and divide by l.
The zero and unit identities follow from the definition. Since c and
sigma_l commute and c preserves powers and rational integers, applying c
to the defining numerator proves commutation with delta_l. QED.

For delta=delta_2, the addition defect is exactly

    delta(x+y)-delta(x)-delta(y) = -xy.

In particular, set J=1+j^2 and phi=-j^2-j^3. Direct use of Phi_5 gives
phi^2=phi+1 and sigma_2(phi)=1-phi. It follows that

    delta(j)=0,
    delta(J)=(1+j^4-(1+2j^2+j^4))/2=-j^2=1-J,
    delta(phi)=((1-phi)-(phi+1))/2=-phi,
    delta(n)=(n-n^2)/2  for every rational integer n.

These identities are derived on the carrier; they do not specify a native
apparatus for computing sigma, a square, or an exact division.
The commuting sigma_l do not imply commuting delta_l. Already on integers,
delta_2(delta_3(2))=delta_2(-2)=-3, whereas
delta_3(delta_2(2))=delta_3(-1)=0.

For T(x)=x+c(x) and h(x)=x c(x), the same addition identity gives

    h(x) = T(delta(x))-delta(T(x)).

Indeed, delta(x+c(x))=delta(x)+c(delta(x))-x c(x). Thus the Hermitian
norm is the precise failure of delta to commute with this trace. Its
polarization remains B(x,y)=h(x+y)-h(x)-h(y)=x c(y)+c(x)y.

## 3. Exact transfer of one precision level

For a nonzero z in O, let v_l(z) be the largest k for which z belongs to
l^k O. This is coefficientwise divisibility, or the minimum of the four
integer l-adic valuations. We do not assume it is a multiplicative
valuation when l splits. Put v_l(0)=infinity.

**Proposition 3 (candidate-T).** For x,a in O and k>=1,

    delta_l(x+l^k a)-delta_l(x)
       = l^(k-1) sigma_l(a) mod l^k O.

If a is not in lO, the difference has v_l exactly k-1.

**Proof.** The exact difference is

    l^(k-1) sigma_l(a)
      - sum_{i=1}^{l} binomial(l,i) l^(ki-1) x^(l-i) a^i.

For 1<=i<l the binomial coefficient is divisible by l, so its term is
divisible by l^k. The final term has exponent kl-1>=k, including l=2,
k=1. The congruence follows. An automorphism preserves lO and its
complement; thus sigma_l(a) is nonzero modulo l when a is. The first
term has exact divisibility k-1 and all other terms have at least k. QED.

**Theorem 4 (candidate-T, all finite heights).** For every l!=5 and n>=1,

    Psi_(l,n): O/l^n O -> (O/lO)^n,
    x -> (x,delta_l(x),...,delta_l^(n-1)(x)) mod l

is a bijection of sets. No componentwise ring law on the target is asserted.

**Proof.** Repeated application of Proposition 3 shows that changing x
by an element of l^n O changes delta_l^i(x) by an element of l^(n-i) O
for i<n. Hence all displayed residues are independent of the representative.
Suppose x,y differ modulo l^n O. If v_l(x-y)=0, their first residues
differ. Otherwise write x-y=l^k a with 1<=k<n and a not in lO.
Proposition 3 lowers the exact divisibility of the difference by one
after each application of delta_l, until delta_l^k(x) and delta_l^k(y)
differ modulo l. Thus Psi_(l,n) is injective. The source has l^(4n)
elements because O is free of rank four over Z. The target has the same
cardinality, so injectivity gives surjectivity. QED.

The theorem concerns arithmetic precision of an existing number, not
creation of information. For example, 0 and 2 agree modulo 2 but delta(0)=0
and delta(2)=-1 disagree modulo 2. Delta does not descend to O/2O; it needs
an additional precision level. Iteration need not reveal anything new for
a specified input: delta(j)=0 and all subsequent iterates vanish.

## 4. Witt and Joyal coordinates: the classical interpretation

For a commutative ring R and a prime l, the first two standard Witt
polynomials are w_0(X)=X_0 and w_1(X)=X_0^l+l X_1. Requiring their
values to add gives the integral coordinate law

    (X_0,X_1)+(Y_0,Y_1)
      = (X_0+Y_0, X_1+Y_1-C_l(X_0,Y_0)).

Multiplication gives the second coordinate
X_0^l Y_1+Y_0^l X_1+l X_1Y_1. The general ghost polynomials are

    w_m(X)=sum_{i=0}^{m} l^i X_i^(l^(m-i)).

The classical Witt integrality theorem provides compatible ring operations
at every finite length. See [Borger, The basic geometry of Witt vectors, I,
Introduction](https://maths-people.anu.edu.au/~borger/papers/05/bgwvI.pdf).
Borger numbers a vector with indices 0,...,n as W_n; here length n means
indices 0,...,n-1, the usual W_n convention.

The iterates used in Psi are **Joyal coordinates**, not standard Witt
coordinates after the first two. The triangular integral coordinate change
and its definition by iterated corrections are given in
[Kedlaya, Definition 3.1.1 and Lemma 3.1.3](https://kskedlaya.org/prismatic/sec_Witt.html).
The classical delta-ring construction makes x -> (delta_l^i(x) mod l)_i
a ring map into Witt vectors expressed in these coordinates. Combining
this fact with Theorem 4 identifies O/l^n O with W_n(O/lO), with those
transported operations. The elementary set-bijection proof above does not
depend on adopting this classical interpretation.

For n>1 no change of coordinates makes addition componentwise on
(O/lO)^n: its componentwise additive group has exponent l, whereas the
additive class of 1 in O/l^nO has order l^n. The carried extension law
therefore contains structure that is not captured by a bare list of
independent residue coordinates. This follows from the declared integral
basis and does not add a new finite audit.

Over F_2, the first correction is X_0Y_0 and W_2(F_2) has additive group
C_4. Over F_16, the second *standard Witt coordinate* of [a]+[b] is ab,
but the second literal Teichmuller digit is its inverse-Frobenius image,
(ab)^8. These coordinate conventions must not be
identified. At an odd prime even ordinary integer digits differ from Witt
coordinates: for l=3 and x=y=1, ordinary carry is zero but -C_3(1,1)=1
modulo 3. Iterated-delta digits also differ from ordinary binary digits:
delta^2(2)=-1 has residue one, whereas the third binary digit of 2 is zero.

## 5. Prime classes and the exceptional prime

**Proposition 5 (candidate-T).** For l!=5 set f=ord_5(l). Then

    O/lO = product of 4/f copies of F_(l^f).

**Proof.** In characteristic l, X^5-1 has five distinct roots, because
its derivative is 5X^4. Frobenius permutes the four primitive roots by
exponent multiplication by l modulo 5. Each orbit has length f and gives
one irreducible factor of Phi_5 of degree f. The Chinese remainder theorem
gives the stated product. QED.

Thus l congruent to 1,4, or 2/3 modulo 5 gives respectively four degree-one
fields, two degree-two fields, or one degree-four field. In particular
O/2O=F_16; sigma_2 becomes Frobenius and c its square. Theorem 4 repeats
this residue carrier at every finite precision level. Its length is not
the order four of sigma_2, a TIL order, or an additional physical dimension.

**Proposition 6 (candidate-T).** O has no unital Frobenius lift modulo 5O.

**Proof.** Any unital endomorphism sends j to some j^a, 1<=a<=4, as in
Proposition 1. Frobenius modulo 5 sends j to j^5=1. A lift would require
j^a-1 in 5O. Its norm is 5, whereas an element of 5O has norm divisible
by 5^4. This is impossible. QED.

This excludes the same global Frobenius-lift construction at 5, not
ramified precision towers or carries defined using another uniformizer.

## 6. The projection boundary in the rank-five group ring

Let A=Z[u]/(u^5-1). For every prime l, including 5, the assignment
psi_l(u)=u^l defines a unital endomorphism. These endomorphisms commute
and lift Frobenius modulo l. Thus the same correction construction is
available on A for all primes. This is a classical group-ring example.

The quotient A/(Phi_5(u)) is O, but psi_5 fails to descend to it:
psi_5(Phi_5(u))=Phi_5(1)=5, whose image in O is nonzero. In contrast,
psi_l descends for l!=5. This is an explicit obstruction to passing an
operation through a projection, not a new physical degree of freedom.

For completeness, evaluation embeds A into Z x O with image

    {(a,b): a mod 5 = b mod (1-j)}.

Indeed, the evaluations of any polynomial agree under these reductions.
The map is injective: the monic minimal polynomials of 1 and j are
relatively prime over Q, so a polynomial vanishing at both is divisible
over Z by their product (u-1)Phi_5(u)=u^5-1.
Conversely, represent
b by an integral polynomial g of degree at most three. Compatibility
implies a-g(1)=5k for an integer k; g+k Phi_5 has evaluations (a,b).
Here O/(1-j)=F_5 follows by setting j=1 in Phi_5. Thus the rank-five
ring retains an augmentation component and its integral compatibility;
discarding that component explains the displayed failure of descent.

The all-height bijection in Theorem 4 does not extend to l=5 on A by this
argument: psi_5 is not an automorphism. In fact let z=5(u-1). Its coefficient
vector shows z is nonzero modulo 25A, but psi_5(u-1)=0 and

    delta_5(z) = -5^4 (u-1)^5 = 0 mod 5A.

Thus z and 0 have the same first two iterated-delta residues, despite being
different modulo 25A. This is a written boundary counterexample, not a new
finite test or an amendment of the frozen audit domains.

## 7. Scope of the result

The proofs establish arithmetic identities and an arbitrary finite
precision theorem. They establish no native H3 computation of delta,
material write/retain/read cycle, noncommutative dynamics, TIL promotion,
new Shannon information, unbounded resources, occurrence law, or spacetime.
The fixed addition defect is classical; its cyclotomic specialization is
the present correspondence, not a claim of mathematical priority.
No finite enumeration or numeric confirmation is reported in this file.
