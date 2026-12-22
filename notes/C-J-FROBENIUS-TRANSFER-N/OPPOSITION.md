# Opposition: transfer, coordinates, and physical memory

NON-CANONICAL / NO AUTHORITY. Candidate C-J-FROBENIUS-TRANSFER-N.
Claim: <https://github.com/mathorn1973/twist-j/issues/2171>.

**Historical preparation record:** the UNRUN statements below describe this
note at the prepared source pin c7361cebed567237ea6dd2d09c960b18230fc3b1.
After authorized publication and source readback the frozen programs were
executed. Current runtime evidence is in RUN.md and RESULT.md. No mathematical
opposition statement or frozen program was changed to obtain those results.

Status: **candidate-T for the written deductions below; UNRUN for all finite
audits.** No finite candidate-C, runtime receipt, scientific PASS, public
publication, or external independent confirmation is asserted here.

## 1. Independence and the publication stop

The breaker read the frozen scientific PREREG.md and PREPARATION.md in its
dedicated Git worktree. It did not read verify.py or share the primary ring
arithmetic. Its representation uses five coefficients with cyclic
convolution, followed by subtraction of the final coefficient from all five
positions. This implements Z[C5] modulo the all-ones relation. The primary
contract instead specifies four polynomial coefficients modulo Phi_5.

The breaker has only been authored and statically parsed. Neither it nor
the primary program has been imported or executed as part of this work.
The automatic-approval rejection of the initial public push remains a
publication boundary. The original public-first authoring order was not
completed. No alternate write route or local execution substitutes for
published readback. The frozen finite scientific conditions are unchanged.

Both authors belong to the same assistant session. Code separation is not
external independent review, and one host is not a two-architecture gate.

## 2. A mixed term can be removed without changing the underlying group

For integers define

    (a,x) * (b,y) = (a+b+2xy, x+y).

The coordinate change F(a,x)=(a-x^2,x) satisfies

    F((a,x)*(b,y)) = F(a,x)+F(b,y),

because 2xy-(x+y)^2=-x^2-y^2. The visible cross-term is therefore not an
intrinsic obstruction to splitting this extension.

More generally, if q:G->A is an admissible function with q(0)=0 on an
abelian group, c(x,y)=q(x+y)-q(x)-q(y) is a coboundary. The extension with
addition c is straightened by (a,x)->(a-q(x),x). In particular this applies
to q(x)=x*bar(x) and its Hermitian polarization.

A nonzero relation reading can remain useful even when its extension
class is zero. Measurement usefulness and a nontrivial cohomology class
are different claims.

## 3. The binary carry uses a different coefficient problem

The normalized carry c(b,d)=bd on C2 with values in F2 is not a normalized
coboundary. For every h:C2->F2 with h(0)=0,

    h(1)+h(1)-h(0)=0,

whereas c(1,1)=1. Its extension is C4. The zero cocycle gives C2 x C2.

Intrinsic square polarization in F2 vanishes. The carry is recovered by
first forming an integer lift, dividing the integer cross-term by two,
and only then reducing. These operations cannot be interchanged.

Equivalently, choose s(0)=0 and s(1)=1 in Z/4. Then

    s(b)+s(d)-s(b XOR d)=2bd.

Identifying the kernel {0,2} with F2 gives the carry. This is the connecting
obstruction for the specified extension 0->F2->Z/4->F2->0, not merely the
same coboundary with its coefficient group left unchanged.

The extension comparison is classical. A primary mathematical exposition
is Terence Tao, "Central extensions of Lie groups, and cocycle averaging"
(2011), especially the change-of-section formula and integer carry example:

<https://terrytao.wordpress.com/2011/06/07/central-extensions-of-lie-groups-and-cocycle-averaging/>

## 4. Iterating B does not by itself raise a logical or informational order

Let B(x,y)=x*bar(y)+bar(x)*y in O=Z[j]. Its value lies in the real fixed
subring. Consequently

    B(B(x,y),B(u,v))=2*B(x,y)*B(u,v).

After the first relation reading, this nesting is ordinary multiplication
of real-subring values with a factor two. It is not an independent proof
of a new TIL construction rank or a strictly finer observable partition.

B is also nonassociative. With t=j+j^4,

    B(B(j,j),1)=4,
    B(j,B(j,1))=t^2.

These are unequal. Thus B itself cannot be used as an associative group
law without a separately declared enlarged structure.

The third additive cross-effect of h(x)=x*bar(x) is identically zero by
expansion. A fixed quadratic reading does not generate an unbounded
hierarchy of nonzero mixed finite differences merely by adding arguments.
The finite D4 audit retains these negative controls.

## 5. A positive exact bridge: the norm is a trace/repair defect

For sigma(j)=j^2 and delta(x)=(sigma(x)-x^2)/2, sigma commutes with
conjugation. Thus delta(bar(x))=bar(delta(x)). The addition law gives

    delta(x+bar(x))=delta(x)+bar(delta(x))-x*bar(x).

For T(x)=x+bar(x) this proves the integral identity

    h(x)=T(delta(x))-delta(T(x)).

This relation is exact in O's fixed subring. It connects the norm reading
to a difference of operation order, but it does not provide a native H3
write, retained material register, or subsequent contact.

## 6. Coordinate conventions are part of the scientific statement

For F16, Frobenius a->a^2 has inverse a->a^8. In the first two standard
Witt coordinates the addition correction is ab. In literal Teichmuller
digits, with [a] denoting a multiplicative lift,

    [a]+[b]=[a+b]+2[(ab)^8] mod 4.

The square-root conversion is invisible over F2 and essential over F16.
For conjugate b=a^4 the correction digit is h(a)^2, since h(a)=a^5 lies
in F4. The frozen C audit keeps a witness where ab differs from (ab)^8.

Iterated-delta (Joyal) coordinates are another specified convention. The
frozen example delta_2^2(2)=-1 distinguishes them from ordinary binary
digits. For l=3, ordinary digit carry at 1+1 is zero while the first
standard Witt correction is one. No coordinate convention is silently
substituted for another.

Primary references for the framework and coordinate distinctions:

- Kiran Kedlaya, "delta-rings":
  <https://kskedlaya.org/prismatic/sec_delta-rings.html>
- Kiran Kedlaya, "Witt vectors":
  <https://kskedlaya.org/prismatic/sec_Witt.html>
- James Borger, "The basic geometry of Witt vectors, I":
  <https://maths-people.anu.edu.au/~borger/papers/05/bgwvI.pdf>

These sources establish an existing framework. They are not evidence of
new finite outcomes from this unexecuted code.

## 7. Several meanings of order must remain distinct

Witt length, l-adic precision, Galois order, field degree, polynomial
cross-effect order, and TIL construction rank are different notions.
The fourfold Galois symmetry does not bound the number of precision digits,
and extending precision does not by itself create a higher logical type.

For every l!=5, the precision argument in the frozen claim is a paper
induction: a difference of exact l-adic order k>=1 becomes one of order
k-1 after delta_l, because its leading term is sigma_l(a). The automorphism
preserves nonzeroness modulo l. This proves injectivity of the iterated
residue map, and equal finite cardinalities prove surjectivity.

The interpretation requires the more precise original input. Delta_l does
not descend to a function of the first residue alone. The frozen pair
0,2 for l=2 makes that limitation explicit. Deterministic processing of an
already identical supplied record cannot restore a discarded difference.

Commuting Frobenius lifts do not imply commuting delta operations. The
frozen integer witness is

    delta_2(delta_3(2))=-3, delta_3(delta_2(2))=0.

## 8. The obstruction at five is scoped

Every unital endomorphism of Z[j] sends j to one of j,j^2,j^3,j^4, since
these are exactly the roots of Phi_5 in its fraction field. A Frobenius
lift modulo 5 would instead require j^a congruent to j^5=1 modulo 5O.
For a=1,2,3,4 the coefficient vectors j^a-1 are not divisible by five.
This excludes that Frobenius-lift construction on the specified ring.

It does not exclude ramified constructions, lambda-adic carries, or a
different carrier with additional data. No alternate physical layer is
introduced by this obstruction.

## 9. Relation information and physical memory

Useful information available only jointly is already described in
information theory. For independent uniform bits X,Y and Z=X XOR Y,
I(Z;X)=I(Z;Y)=0 while I(Z;(X,Y))=1. Z adds no joint entropy to the fully
known pair. This is a distinction between access to information and
creation of information, not a gap in the existence of joint measures.

For an exact reversible storage illustration, the map

    (x,y,m)->(x,y,m XOR (x*y))

records a relation when m initially equals zero and retains the other
data. It does not prove that H3 implements this map. A native experiment
must establish the allowed write, retention, read, and subsequent effect
while retaining its full declared state and accounts.

Sources for these established information-theoretic contexts:

- Paul L. Williams and Randall D. Beer, "Nonnegative Decomposition of
  Multivariate Information": <https://arxiv.org/pdf/1004.2515>
- Cosma R. Shalizi and James P. Crutchfield, "Computational Mechanics:
  Pattern and Prediction, Structure and Simplicity":
  <https://bactra.org/research/cmppss.pdf>

A nonzero extension class is not by itself a write/read dynamics. Physical
memory also does not require every useful relation to define a nontrivial
extension class. These two claims must be assessed separately.

## 10. Static coverage and future failure reporting

The authored breaker includes all frozen A/B/C/D ranges, every named
counterexample, the complete precision-map images, and the prescribed
fibre counts. It uses exact integer cyclic convolution; no floating point,
external inputs, random choices, or fitted lookup tables are used.

The integral reading matrix declares domain basis (1,j,j^2,j^3) and range
basis first(1,t), second(1,t). Its determinant is evaluated by all 24 signed
permutations, separately from the two-by-two fixed-subring determinant.

Failed comparisons are counted, with at most three displayed examples per
clause. Subsequent frozen domains continue. An undefined exact division
does not produce a rounded substitute: it records the integrality failure
and an unevaluable case. Evaluation defects are STOP, not mathematical
counterexamples. Only a complete execution with zero violations and zero
unevaluable cases can print PASS.

All statements about coverage in this section concern source inspection.
**No runtime outcome is asserted. The scientific execution remains blocked
until the required authorized publication and readback have occurred.**
