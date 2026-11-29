# C-J-FROBENIUS-TRANSFER-N: prospective exact audit

NON-CANONICAL / NO AUTHORITY. Owner: A. M. Thorn / Codex-Relation-Transfer-20261129.
Claim: https://github.com/mathorn1973/twist-j/issues/2171.
PUBLIC basis: `43831646f7fc4b099a17ddb2897046ac69d4339b`, Public Canon v118.
Placement: NOT_APPLICABLE, pure arithmetic. No physical or L1-L6 lift.

## Exposure and pin discipline

All formulas and predicted outcomes below were obtained by written algebra or
literature inspection before the pin. No scientific program has run in this
candidate. This is a prospective audit of exposed deductions, not blind
discovery. Freeze and publicly read back this file first. Then independently
author `verify.py` and `break.py` from this contract. The breaker must not read
the primary implementation before its own committed code is frozen. Commit,
push and read back both accepted implementations before either executes.
Record both pins, file hashes and exact commands in RUN.md. No amendment,
force push, changed threshold or suppressed counterexample is permitted.

The required finite comparisons must use only Python's standard library,
integers and exact ratios. The two implementations must not import each other
or share their ring-arithmetic code. Primary representation: four integer
coefficients modulo Phi_5. Breaker: an independently authored representation
or arithmetic reduction, for example five cyclic coefficients modulo the
all-ones relation. Static parsing before the execution pin is permitted;
importing either scientific program is execution.

## 1. Carrier and equations

Let O=Z[j], Phi_5(j)=1+j+j^2+j^3+j^4=0, c(j)=j^4, sigma_l(j)=j^l
for a rational prime l!=5. Set J=1+j^2, phi=-j^2-j^3,
t=j+j^4=phi-1, T(x)=x+c(x), h(x)=x*c(x),
B(x,y)=x*c(y)+c(x)*y. Equality in O means equality in the ordered
integer basis (1,j,j^2,j^3); quotient equality reduces all four coefficients.

The candidate arithmetic operator is

    delta_l(x)=(sigma_l(x)-x^l)/l.

The numerator must be coefficientwise divisible by l. Freeze the identities

    delta_l(x+y)=delta_l(x)+delta_l(y)-C_l(x,y),
    C_l(x,y)=sum(binomial(l,i)/l*x^i*y^(l-i), i=1..l-1),
    delta_l(x*y)=x^l*delta_l(y)+y^l*delta_l(x)+l*delta_l(x)*delta_l(y).

For l=2, C_2(x,y)=xy. Delta commutes with c. In particular

    delta_2(j)=0, delta_2(J)=1-J, delta_2(phi)=-phi,
    delta_2(n)=(n-n*n)/2 for rational integers n,
    h(x)=T(delta_2(x))-delta_2(T(x)).

For k>=1 the proposed precision law is

    delta_l(x+l^k*a)-delta_l(x) = l^(k-1)*sigma_l(a) mod l^k O.

The proposed all-height theorem, to be proved on paper, is that

    Psi_(l,n): O/l^n O -> (O/l O)^n,
    x -> (x,delta_l(x),...,delta_l^(n-1)(x)) mod l

is a bijection of sets for every l!=5 and n>=1. These are iterated-delta
(Joyal) coordinates, not the usual Witt coordinates beyond the first two.
The right side has transported ring operations, not componentwise addition.
The finite tests below audit only their declared finite domains.

## 2. Frozen finite domains and checks

### A. Exact delta identities

Let D consist of all 81 four-tuples with coefficients in {-1,0,1}.
For each l in (2,3,7,11), check integrality on D and on every intermediate
argument required below. For all 6561 ordered pairs (x,y) in D^2 check the
displayed addition and product laws and the Frobenius congruence. Check
commutation with c for every x in D. Check h=T delta_2-delta_2 T on all D.
Check the three named anchors and delta_2(n) for every integer -16<=n<=16.

For every x in D, a in {+/-1,+/-j,+/-j^2,+/-j^3,1+j}, k in {1,2,3}
and l in (2,3,7,11), check the precision congruence and that its difference
is divisible by l^(k-1) but not l^k. Every chosen a is nonzero modulo l.

### B. Complete finite precision maps

For l=2 and n=1,2,3,4, and for l=3 and n=1,2, enumerate every
coefficient tuple in {0,...,l^n-1}^4 and its Psi_(l,n) value. Verify
cardinality l^(4n), no collisions and exact range cardinality l^(4n).
Use iterated exact delta, not a fitted lookup table. For each n and each
x with coefficients in {0,1} also compare x with x+l^n*a for the nine
a above, verifying equality of all n residue coordinates.

### C. Carry, norm and quotient reading

For all 16 residues a and all 16 residues b in O/2O:
* verify Frobenius order4, conjugation equals Frobenius squared;
* verify h(a)=a^5, h(a) lies in the four-element fixed subfield;
* verify B(a,b)=a*b^4+a^4*b, its alternating property and nondegeneracy;
* with tau(a)=r^16 mod4 for the binary-coefficient lift r, check

      tau(a)+tau(b)=tau(a+b)+2*tau((a*b)^8) mod4.

This is the literal Teichmuller-digit convention. The first STANDARD Witt
coordinate correction is ab; the literal second Teichmuller digit is
(ab)^8. Retain a witness where they differ. For b=c(a), check that this
digit is h(a)^2 and that tau(a)+tau(c(a)) has ten distinct values, with
four singleton and six double fibres. These counts concern only these16
residue preparations, not general quadratic reconstruction.

For R(x)=(B(x,1),B(x,J)) check the O_F=Z[t] matrix

    [[2,t],[t^2,2t]], determinant 1+2t, (1+2t)^2=5.

Construct its integral four-by-four matrix on the declared domain/range
bases and verify absolute determinant5. Exhaust all16 inputs modulo2:
R is bijective onto its16 possible values, while h has four values with
sorted fibre sizes(1,5,5,5). Exhaust all625 inputs modulo5: R has125
values, every fibre size5. Preserve the nonzero kernel witness
x=1+2j+3j^2-j^3, with exact reading(0,5).

### D. Frozen opposition controls

1. Exhaust all normalized C2xC2->F2 functions and normalized C2->F2
   one-cochains. Exactly two normalized two-cocycles exist; only zero is
   a coboundary. The nonzero carry c(b,d)=bd gives C4, the zero one C2xC2.
   Check every triple for associativity and the complete element orders.
2. For x,y in -8..8 and auxiliary a,b in -2..2 verify that the integer
   extension (a,x)*(b,y)=(a+b+2xy,x+y) is straightened by
   (a,x)->(a-x^2,x). Intrinsic square polarization on F2 is zero, while
   lifting integers, dividing the cross term by2 and then reducing is bd.
3. For all binary vectors of length0 through8, verify
   delta_2(sum bits) mod2 = sum_(i<j) bits_i*bits_j mod2.
   This is an attribution to the existing carry-quadratic result, not a
   new claim of uniqueness of2,5,J or a physical apparatus.
4. For all x,y,u,v in {0,1,j,J}, verify
   B(B(x,y),B(u,v))=2*B(x,y)*B(u,v). Preserve the nonassociativity
   witness B(B(j,j),1)=4 != B(j,B(j,1))=t^2. Check the vanishing third
   additive cross-effect of h on all triples from this four-element set.
5. Preserve failure of delta_2 to descend modulo2: delta_2(0)=0,
   delta_2(2)=-1. Preserve that delta_2^2(2)=-1 has residue1 although
   the ordinary third binary digit of2 is0. Preserve delta_2(j)=0.
6. For a=1,2,3,4 check j^a-1 is not in5O. Together with the paper
   classification of ring endomorphisms this excludes a Frobenius lift
   modulo5O. Do not infer a ban on existing lambda-adic carries.
7. Preserve the difference between ordinary and Witt carries at l=3,
   x=y=1: ordinary floor((1+1)/3)=0, while -C_3(1,1) mod3=1.
8. Preserve noncommutation delta_2(delta_3(2))=-3 versus
   delta_3(delta_2(2))=0. Commuting Frobenius lifts do not make the
   associated delta operators commute.

## 3. Evidence and failure rules

The code reads no external scientific data and writes only deterministic
ASCII stdout. Output contains the complete finite domain counts, unique
image counts/fibre distributions and all named counterexamples above,
with a final PASS only if every frozen comparison holds. It need not print
every tuple; this contract and the complete exact enumeration code define
the exhaustions. No numerical tolerance, random sampling or float is used.

Any exact failed identity or wrong count is a scientific counterexample to
that clause and must be reported. A coding defect, incomplete run, timeout,
source/hash mismatch or nonempty stderr is STOP pending diagnosis, not a
mathematical counterexample. Scientific content is not silently repaired
after the pin. The frozen suite must finish even if a counterexample is
found; record and count violations rather than changing its domain.

Run the two committed programs from the repository root, separately, with
the deterministic C locale, UTC, zero Python hash seed, bytecode disabled,
and a600-second ceiling each. Commands:

    python3 notes/C-J-FROBENIUS-TRANSFER-N/verify.py
    python3 notes/C-J-FROBENIUS-TRANSFER-N/break.py

Save their complete stdout as EXPECTED.txt and BREAK.txt and all run metadata
in RUN.md. Exact outputs may differ in layout between implementations;
compare all scientific results explicitly. One local x86_64 lane does not
satisfy a two-architecture public gate. Repository checks on a notes PR are
not scientific reproduction unless they actually execute these programs.

## 4. Scope and delivery

The framework is classical p-derivation/Witt theory, not a novelty claim.
The present result is an original self-contained specialization and audit.
Existing #2080 and all cited canonical carries keep their ownership. No
H3 update law, apparatus, write/retain/read cycle, TIL type promotion,
information creation, causal direction, spacetime, prime-distribution,
Riemann-hypothesis, physical law or Canon promotion follows here.

The proof may separately discuss the rank-five group ring
Z[u]/(u^5-1), whose exponent Frobenius at5 fails to descend to O because
Phi_5(1)=5. This is an analytical boundary, not a new physical carrier.
Deliver original proofs, primary-source correspondence, opposition,
these finite audits, hashes and PROMO-C-J-FROBENIUS-TRANSFER-N.md.
