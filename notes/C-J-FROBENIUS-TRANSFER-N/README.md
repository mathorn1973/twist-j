# Relation arithmetic and transfer between precision levels

**NON-CANONICAL / NO AUTHORITY.** Candidate `C-J-FROBENIUS-TRANSFER-N`.
Owner: A. M. Thorn / Codex-Relation-Transfer-20261129.
Claim: <https://github.com/mathorn1973/twist-j/issues/2171>.
PUBLIC comparison basis: `43831646f7fc4b099a17ddb2897046ac69d4339b`,
Public Canon v118. Placement: NOT_APPLICABLE, pure arithmetic.

## Result and current status

The search identifies a precise classical mechanism: a Frobenius lift and
its arithmetic correction turn mixed terms into the next coordinate of a
compatible arithmetic extension. On O=Z[zeta_5], the iterated correction
recovers every finite level of unramified rational-prime precision.

The package supplies self-contained proofs specialized to the declared
carrier, a direct norm/trace identity, prime-five obstructions, and explicit
counterexamples to stronger interpretations. The underlying p-derivation,
Witt-vector and group-extension mathematics is established mathematics.
No mathematical priority or new physical law is claimed.

| Evidence item | Status in this package |
|---|---|
| Integral correction and all-finite-height theorem | candidate-T, written proof |
| Norm/trace and reference-pair identities | candidate-T, written proof |
| Coordinate, ramification and nesting counterexamples | candidate-T, written proof |
| Finite images, fibres and domains listed below | candidate-C; both frozen local audits completed with no violations |
| Two separately authored exact implementations | Each executed once; exit zero, empty stderr, exact agreement at the declared scientific scope |
| Independent external numerical confirmation | None; both implementations belong to the same session |
| Public scientific two-architecture gate | Not attempted or satisfied |
| Physical writer, retained memory, H3 operation, TIL rank lift | Not established |
| Public branch and source pin | Published and read back at c7361cebed567237ea6dd2d09c960b18230fc3b1 |

EXPECTED.txt and BREAK.txt now contain the complete actual stdout. RUN.md
records the public source readback, commands, runtime, hashes and timings;
RESULT.md compares the scientific outcomes. The initial publication block
was resolved by explicit owner authorization. PREPARATION.md preserves the
earlier local-preparation deviation; it is not retroactively erased.

## 1. The exact transfer law

Let j=zeta_5, J=1+j^2, O=Z[j]. For a rational prime l!=5 put

    sigma_l(j)=j^l,
    delta_l(x)=(sigma_l(x)-x^l)/l.

The numerator is coefficientwise divisible by l. The correction is uniquely
fixed by the unique Frobenius lift on this ring. Its laws are

    delta_l(x+y)=delta_l(x)+delta_l(y)-C_l(x,y),
    C_l(x,y)=sum_{i=1}^{l-1} binomial(l,i)/l * x^i*y^(l-i),
    delta_l(xy)=x^l*delta_l(y)+y^l*delta_l(x)+l*delta_l(x)*delta_l(y).

At l=2 the mixed correction is exactly xy. In length-two standard Witt
coordinates over a characteristic-two ring, addition is

    (a0,a1)+(b0,b1)=(a0+b0, a1+b1+a0*b0).

Thus a relation between first coordinates becomes a number in the second
coordinate. This is a precise algebraic realization of the motivating
phrase, with a specified carrier and operation.

The all-height result is stronger than a two-coordinate analogy:

    Psi_(l,n): O/l^n O -> (O/lO)^n,
    x -> (x,delta_l(x),...,delta_l^(n-1)(x)) mod l

is a bijection of sets for every n>=1 and every l!=5. These are Joyal
coordinates, not the standard Witt coordinates after the first two.
The right side does not have componentwise ring operations.

This is a structural distinction. For n>1 the class of 1 in O/l^nO has
additive order l^n. In a componentwise product of n copies of O/lO every
element has additive order dividing l. No relabelling of the coordinates
can remove all these carries while preserving addition.

The decisive lemma is

    delta_l(x+l^k*a)-delta_l(x)
       = l^(k-1)*sigma_l(a) mod l^k O.

If a is nonzero modulo l, the difference has exactly one fewer factor l.
Repeatedly applying this lemma exposes the first previously hidden
precision digit; equality of finite cardinalities completes the proof.
THEOREM.md gives all steps, including representative independence.

This exposes precision already present in the input. It does not create
information from a discarded residue. The pair 0 and 2 has the same residue
modulo two but different delta_2 residues. Computing the next coordinate
therefore requires the next precision level of the original input.

## 2. The norm is an exact discrepancy between operation orders

With c(j)=j^4, T(x)=x+c(x), h(x)=x*c(x), and
B(x,y)=x*c(y)+c(x)*y, write delta=delta_2. Then

    h(x)=T(delta(x))-delta(T(x)),
    delta(h(x))=B(x^2,delta(x))+2*h(delta(x)).

These hold for all integral x. The first is the addition identity applied
to x and c(x); the second is the product identity for the same pair.
Delta is nonlinear. This difference of operation order is not thereby a
linear operator commutator or a physical definition of space.

There is a more concrete two-level version. In k=O/2O=F16 let tau(a) be
the unique multiplicative Teichmuller lift modulo four. It is r^16 mod4
for any lift r of a. Then

    tau(a)+tau(b)=tau(a+b)+2*tau((a*b)^8) mod4.

For b=c(a)=a^4, the next literal digit is h(a)^2 in F4:

    tau(a)+tau(a^4)=tau(a+a^4)+2*tau(h(a)^2) mod4.

The trace occupies the first digit and the norm is recoverable from the
second. This statement concerns the sixteen Teichmuller-prepared inputs,
not arbitrary elements modulo four. Its fibres are exactly the conjugate
orbits: four singletons and six pairs, hence ten outputs. The standard Witt
second coordinate is ab; the literal second digit is its square root (ab)^8.
ARITHMETIC.md proves both the formula and the coordinate conversion.

## 3. Why two and five occur together

The cyclotomic carrier has rank four. Its Galois symmetry sigma_2 has
order four and complex conjugation is its square. The residue field at two
is F16, with real fixed field F4. These are existing canonical inputs.

For l!=5 the exponent orbit of multiplication by l modulo five gives

| l modulo 5 | O/lO |
|---|---|
| 1 | F_l x F_l x F_l x F_l |
| 4 | F_(l^2) x F_(l^2) |
| 2 or 3 | F_(l^4) |

The same residue carrier is repeated at each arithmetic precision level.
The finite order of sigma does not bound the number of those levels.

Five is a genuine exception for this construction. Every ring endomorphism
of O sends j to some j^a, 1<=a<=4. Frobenius modulo five would send j to
one. The difference j^a-1 has norm five and cannot lie in 5O, where norms
are divisible by 5^4. Thus no Frobenius lift modulo 5O exists on O.
This does not exclude the existing ramified lambda=1-j carry constructions.

The larger ring A=Z[u]/(u^5-1) admits psi_5(u)=u^5=1. This operation fails
to descend through the cyclotomic projection since psi_5(Phi_5(u))=5.
Moreover psi_5 is not invertible, and its iterated-delta coordinates fail
to separate all inputs modulo25. THEOREM.md gives the explicit witness.
The larger ring is an algebraic comparison, not an authorized physical lift.

## 4. A relation can be read using two fixed references

Let t=j+j^-1, t^2=1-t, and x=a+bj with a,b in Z[t]. The pair

    R(x)=(B(x,1),B(x,J))

has matrix [[2,t],[t^2,2t]] and determinant s=1+2t, s^2=5.
Its integer matrix has determinant five. It is injective on O with image
of additive index five, and bijective after reduction modulo every rational
prime except five. Modulo five its rank is three.

Consequently the mod-two reading separates all sixteen inputs even though
the single norm has four outputs with fibres (1,5,5,5). The mod-five
reading has 125 outputs with five inputs per output. The exact witness

    R(1+2j+3j^2-j^3)=(0,5)

exhibits the mod-five loss. These counts are proved algebraically and were
also obtained by both frozen exhaustive local audits; see RESULT.md.

The connection to marked-reference measurements is the exact expansion
h(x+r)-h(x)-h(r)=B(x,r). This is an algebraic comparison, not a proof of
the separately supplied binary-rhythm reconstruction theorem.

## 5. What the opposition rules out

OPPOSITION.md proves and the frozen programs are prepared to audit:

- The integer mixed term 2xy can be removed from the corresponding
  additive extension by (a,x)->(a-x^2,x). A visible mixed term need not
  define a nontrivial extension class.
- Binary carry on C2 with values in F2 is nontrivial and gives C4.
  The coefficient group and allowed change of section matter.
- Intrinsic squaring in characteristic two has zero polarization.
  Carry is obtained by an integral lift, division and then reduction.
- Nesting B after its first real-valued output gives ordinary products
  with a factor two; the third additive cross-effect of h vanishes.
  This does not prove an unbounded hierarchy of logical types.
- Ordinary digits, Witt coordinates, Joyal coordinates and literal
  Teichmuller digits cannot be silently interchanged.
- Delta may stop at once on an input: delta_2(j)=0. More arithmetic
  precision does not force every input to have a nontrivial future orbit.
- Although the Frobenius lifts commute, their delta operations need not:
  delta_2(delta_3(2))=-3 while delta_3(delta_2(2))=0.
- Joint information is already expressible in information theory.
  Mathematical availability, reader access and persistent material
  memory remain different assertions.

## 6. Completed finite audit and review boundary

The immutable scientific contract is PREREG.md. The main domains are
81 integral inputs and all 6561 ordered pairs at each of l=2,3,7,11;
all coefficient classes modulo 2,4,8,16 and modulo3,9 for the precision
maps; all 256 pairs in F16; and every declared opposition control.
No tolerance, sampling, floating-point arithmetic or fitted lookup occurs.

verify.py uses four polynomial coefficients modulo Phi_5. break.py was
independently authored from the frozen contract using five cyclic
coefficients and the all-ones quotient. Its own source commit preceded
its author's first view of verify.py. Subsequent source review is recorded
in REVIEW.md. After explicit authorization and public byte-for-byte source
readback, both programs ran once on Debian GNU/Linux 13, x86_64, CPython
3.12.14. Both exited zero with empty stderr and no scientific violations.
The frozen program bytes, equations, domains and failure thresholds did not
change after publication. Their historical UNRUN source headers are retained
as part of the frozen bytes; RUN.md records the later actual execution.

All six complete precision maps were bijective on their declared domains,
covering 76,546 inputs. The Teichmuller counts, both reference readings,
norm fibres, exact witnesses and all opposition controls agreed. The two
output streams have intentionally different layouts and check counts.
Their detailed scientific comparison is in RESULT.md.

This remains a notes candidate for a draft PR. Repository CI checks on
x86_64 and aarch64 do not select or execute these notes programs. No Canon
promotion, merge, release, external independent confirmation or public
two-architecture scientific status is included in this delivery.

## Reading order

1. THEOREM.md: all-height law and its exact hypotheses.
2. ARITHMETIC.md: norm, two references, digit conversion and five.
3. OPPOSITION.md: counterexamples and physical/information boundaries.
4. PREREG.md and PREPARATION.md: frozen tests and publication stop.
5. REVIEW.md and PROMO-C-J-FROBENIUS-TRANSFER-N.md: review and handoff state.

Primary literature is linked in the proof files. Existing claim ownership
is recorded in ARITHMETIC.md Section8. A proposed physical continuation must
first name the native state, the allowed operations, the retained resource,
and the distinguishing future observation. No such continuation is executed
or passed off as a result of this arithmetic package.
