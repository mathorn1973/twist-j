# Native internal instruction and retained selector fixtures

Status: **NON-CANONICAL**, exact L1 derivations and prospective finite
checks. No authority is claimed. This document and the executable source
are frozen before scientific execution. The later public verifier verdict
is separate from these derivations. The declared falsifiers and the fixed
512-tick survey limit are those in PREREG.md and PANEL-SCHEMA.md.

## 1. Law, complete carrier, and inverse

Write O=Z[j], with j^4+j^3+j^2+j+1=0, rho=j^2, J=1+rho,
phi=-j^2-j^3 and w=1-rho. Four coefficients always mean the integral
basis (1,j,j^2,j^3). Conjugation is the cyclotomic involution.

Each fixture uses one closed 2 by 4 H3 torus. Its complete state consists
of eight cells, four O-valued rails per cell, and the matching bit p.
The site index is 4*x+y and the rail order is (r0,r2,CLK,CORR). Every
zero rail is retained. The geometry, matching rule, onsite B law, and
bit flip are fixed independently of the loaded values.

The guarded contact is the identity when a-b is not coefficientwise
even. Otherwise, with s=(a+b)/2 and d=(a-b)/2, it sends

    (a,b) = (s+d,s-d)  ->  (s+rho*d,s-rho*d).

This operation is symmetric under interchange of its endpoints. Its
inverse replaces rho by rho^4. The even guard is invariant under both
directions because multiplication by rho is an integral unit. Refused
contacts remain identity contacts. A native tick applies the entire
p-dependent matching, applies onsite B at every cell, and flips p.

Both preparations set all material words r0,r2 to zero. Contacts preserve
these zeros. At a B cut its matter difference d is therefore zero. The
B1 branch requires d nonzero. The B2 branch would require nonzero f with
0=h(J)*h(f), which is impossible in this field. If a parity condition
fails, B is already the identity. Thus every B tag is B0 for all time,
not just during the two-tick prefix. This argument also applies to the
SELECT fixture. It does not replace B with another rule.

For these fixtures the full inverse first flips the matching bit back,
retains the B0 field, and reverses every contact of that matching. The
checker nevertheless invokes the complete existing inverse and verifies
the C and B stages separately. No instruction or used reference is erased
from the inverse input.

## 2. Complete arithmetic accounts

For a word z define h(z)=z*bar(z) and q(z)=Tr(h(z))/2. In coefficients
z=(a0,a1,a2,a3),

    q(z) = (5*sum(ai^2) - (sum ai)^2)/2.

This is a nonnegative integer and vanishes only at z=0. The complete
accounts are the matter sum M, radiation-rail sum R, Hermitian sum H over
all 32 words, and Q=Tr(H)/2. These are arithmetic accounts; no physical
Maxwell energy is inferred.

An admitted contact preserves the pair sum and

    h(s+d)+h(s-d) = 2*h(s)+2*h(d).

Since h(rho)=1, it preserves the pair Hermitian account. Refused contacts
preserve both trivially. B0 leaves all words fixed. Consequently every
native C/B cut preserves M,R,H,Q. The executable additionally checks the
exact Hermitian and q currents at every individual contact and the
resulting continuity equation at every cell.

There is a useful stronger invariant for these B0 fixtures. Modulo
lambda=1-j, evaluation at j=1 gives

    residue(z) = a0+a1+a2+a3 (mod 5).

An admitted contact changes a by (rho-1)*d and b by its negative, both
divisible by lambda. A refused contact changes nothing. Thus every
individual marked slot retains its own residue at every cut. This also
implies that each contact q current is divisible by 5. The verifier
checks residues for all 32 words, including the zero rails.

## 3. The inherited two-write contact

The literal contact table below is inherited from the public two-write
memory work in PR #2180, head
`10bb35d13ac89b78cfdc6b71ba5544242bea411d`. It is not a new local gate
claim. The new claim here is its embedding in the unchanged complete H3
tick, with two successive reads at one port and all companion words
counted. No separately supplied SWAP or reference-moving rule is used.

Let the payload alphabet be D={0,w}; let reference A=2 and reference
B=-J. Define complement by bar(A)=B and bar(B)=A. In this paragraph the
bar on a reference label means label complement, not complex conjugation.
For these two references, complement(b)=w-b.

| Payload input | Reference A=2: output pair | Reference B=-J: output pair |
| --- | --- | --- |
| 0 | (w,J) | (0,-J) |
| w | (w,2) | (0,-2rho) |

For input (0,2), the center is 1 and the gap is -1, so the receiver
becomes 1-rho=w. Input (w,-J) has center -rho and gap 1, so the receiver
becomes zero and the companion becomes -2rho. The other two cases have
an odd difference and are refused. Thus A writes w and B writes zero
on both payload inputs. Denote these readings by s(A)=w and s(B)=0.

The q values are q(0)=0, q(w)=5, q(2)=8, q(J)=q(-J)=3 and
q(-2rho)=8. The nontrivial SET transfers 5 units of q from reference to
payload; the nontrivial RESET transfers 5 units back. The two unchanged
cases transfer zero. The complete contact is bijective. Its projection
to the receiver is not bijective because the companion retains the
discarded payload information.

## 4. Eight complete WRITE preparations

For r in {0,w} and independently loaded b1,b2 in {A,B}, put only the
following CLK values into the field, with p=0:

| y | Column x=0 | Column x=1 |
| --- | --- | --- |
| 0 | r | complement(b1) |
| 1 | b1 | complement(b2) |
| 2 | b2 | complement(b2) |
| 3 | b2 | w-r |

This explicitly gives all eight launches. The same 32-word carrier and
same law are used for each. The commands are actual integer words in the
field, not arguments supplied to a command-dependent tick. The second
column is an occupied part of the apparatus and participates in the
dynamics. There is no uncounted bank, reset operation, hidden scheduler,
or post-start instruction injection.

The two payload words r,w-r contribute total sum w and H=h(w)=2+phi.
Each instruction/complement pair contributes sum w and

    h(2)+h(-J) = 4+(2-phi) = 6-phi.

There are three such pairs, one for b1 and two for b2. Therefore every
launch, including all programme variants and both initial payloads, has

    (M,R,H,Q) = (0,4w,20-2phi,38).

In four coefficients, R=(4,0,-4,0) and H=(20,0,2,2). Separate column
sums and Hermitian accounts are also conserved, because only vertical
CLK contacts are nonzero. An equal complete account does not imply an
equal account in each column. The initial column-0 q totals are

| Programme | Column-0 Q, where r=rbit*w |
| --- | --- |
| AA | 24+5*rbit |
| AB | 14+5*rbit |
| BA | 19+5*rbit |
| BB | 9+5*rbit |

The column-1 total is 38 minus the listed value. These companions and
their unequal allocations remain part of the literal full state.

## 5. Two actual successive instructions at one port

At p=0, the first column contacts are (0,1) and (2,3). The first writes
b1 into the payload at y=0. The second sees (b2,b2), and therefore leaves
the second reference at y=3 intact. The first complete tick has payload
s(b1), still a member of D.

At p=1 the column contacts are (1,2) and (3,0). By endpoint symmetry the
second of these applies the inherited write to receiver s(b1) and intact
reference b2. The same literal port (x=0,y=0,CLK) now contains s(b2).
The simultaneous (1,2) contact is included, not suppressed; it processes
the spent first reference with the duplicate second reference.

Thus all four two-letter programmes execute on both input bits in two
unchanged native ticks. The prepared-boundary statement is exact: the
first cut presents payload in D and the second literal reference ready
at the next native matching. It is not a claim that the first cut is a
fresh copy of the complete initial loader, or that instructions can be
called indefinitely without preparation.

The second column also has a direct interpretation. Its payload is at
y=3, initially w-r. Its first write uses complement(b2) from y=2, and
its second write uses complement(b1) from y=0. The first (y=0,y=1)
contact leaves complement(b1) intact: its two words are either equal or
have different parities. The mirror payload is consequently

    at t=1: w-s(b2),       at t=2: w-s(b1).

The mirror's remaining second-tick contact is either equal or parity
refused, so it leaves its companions as specified in the next table.

## 6. Complete two-tick terminal fields

Put U=w-rho*J and V=w+rho*J. All non-CLK words are zero and p=0 in
every entry below. These eight full fields, not just the two payload
readings, are prospective exact targets in primary.py.

| r | b1b2 | Column 0 at t=2 | Column 1 at t=2 |
| --- | --- | --- | --- |
| 0 | AA | (w,J,2,2) | (-J,-J,-2rho,0) |
| 0 | AB | (0,rho*J,-rho*J,-2rho) | (-2rho,2,2,0) |
| 0 | BA | (w,-J,2,J) | (J,-J,-2rho,w) |
| 0 | BB | (0,-J,-J,-J) | (2,2,2,w) |
| w | AA | (w,2,2,2) | (-J,-J,-J,0) |
| w | AB | (0,2,-J,-2rho) | (-2rho,2,J,0) |
| w | BA | (w,U,V,J) | (J,-J,-J,w) |
| w | BB | (0,-2rho,-J,-J) | (2,2,J,w) |

For a compact derivation, let t1=b1+r-s(b1) be the spent first
reference and let t2=b2+s(b1)-s(b2) be the spent second reference. Then
column 0 is

    (s(b2), C_left(t1,b2), C_right(t1,b2), t2).

All middle contacts are equal or refused except the cases
C(J,-J)=(rho*J,-rho*J) and C(-2rho,2)=(U,V). The mirror column follows
from the complementary writes described above. The table counts every
reference, duplicate, memory word, and used programme word.

The predicted counts over the two ticks, including all zero contacts,
are shown here. Each row additionally has 16 B0 events and no B1/B2.

| r | Programme | Admitted C | Refused C | Changed C |
| --- | --- | --- | --- | --- |
| 0 | AA | 28 | 4 | 2 |
| 0 | AB | 30 | 2 | 4 |
| 0 | BA | 28 | 4 | 3 |
| 0 | BB | 28 | 4 | 0 |
| w | AA | 28 | 4 | 0 |
| w | AB | 28 | 4 | 3 |
| w | BA | 30 | 2 | 4 |
| w | BB | 28 | 4 | 2 |

These are complete native events, not a count restricted to effective
instructions. An admitted equal pair is counted as admitted but unchanged.

## 7. Exact recovery and loader limitation

The complete terminal field recovers every input without access to an
external record of its launch key:

1. The main payload is w or 0 and gives b2=A or B.
2. The mirror payload is 0 or w and gives b1=A or B.
3. If S is the sum of column-0 CLK words, the original payload is
   r=S-b1-2*b2, by the separate column sum invariant.

The two scalar payload readings q(0)=0 and q(w)=5 distinguish these
two words mathematically. No physical reader is constructed or charged
by relabelling that mathematical calculation as native dynamics.

All eight terminal full states are distinct, both by the recovery rule
and by bijectivity of two complete H3 ticks. Comparison with the literal
initial roster gives exactly two immediate loader seams:

    (r=w,AA) -> itself,       (r=0,BB) -> itself.

These two have static fields and a flipping p, so their least complete
period is two. The other six do not return to this initial loader after
the two-write prefix.

There is an all-time prohibition on changing the programme within this
particular loader. The marked reference slots y=1 and y=3 of column 0
retain their residues. Reference A has residue 2 and B has residue 3.
Any later visit to one of the eight literal preparations must therefore
have the same b1 and b2 as the original input. The separate column-0
sum then forces the same r. Hence every later ready-roster visit, if one
occurs, is a return to the original complete launch.

This is stronger than observing six missing seams at two ticks, and
weaker than nonreturn. It proves no reprogramming among these eight
literal launch states for all time. It does not exclude a later return
to the same launch, nor another programme encoding or active-B apparatus.
The fixed 512-tick survey records first complete returns, first payload
departures from D, all ready visits, and complete trace digests. A missing
return within that horizon remains a bounded observation. No new period
is guessed from the survey or built into the source after inspection.

## 8. Payload relations and full paths

Chronological programme notation means that the left letter is executed
first. On D, both AA and BA have final map SET, and both AB and BB have
final map RESET. AB and BA differ on both inputs. These are relations
of the projected two-element payload maps, including idempotence of each
write. They do not identify the complete prepared states or terminal
states. The first output is retained by the mirror, and the old payload
is recoverable from the conserved column account.

For the finite graph of the eight actual two-tick prefixes, vertices are
literal full states including p and edges are literal directed ticks.
All eight intermediate states have p=1 and are distinct by injectivity.
No p=1 intermediate is an initial or terminal p=0 state. The terminal
table gives precisely the two initial/terminal identifications above.
There are therefore six disjoint paths with three vertices and two
disjoint directed two-edge cycles: V=22, E=16 and 8 components. Its
incidence rank is 22-8=14 and its integral first homology is Z^2. No
two-cells have been attached, so H2 is zero. PROOF-RELATIONS.md and the
separate relations implementation check this graph independently.

The two cycles arise from the static fields with alternating matching
bit. They are not surfaces, a native noncommutative group presentation,
or a spatial topology. No full-state face follows from the receiver's
last-write relation. Any group image of an idempotent payload operation
is the identity; this projected write semigroup alone cannot provide
nontrivial group generators.

## 9. Complementary SELECT fixture

This is a separate prepared carrier, not an implicit composition with
the WRITE apparatus. It uses the same fixed 2 by 4 H3 law, but only
CORR is occupied. A bit c and two phases k,l in Z/5 are encoded directly
in the eight words. Let d(z)=2*rho^(2z). A two-row block is

| Selector s | First row (x=0,x=1) | Second row (x=0,x=1) |
| --- | --- | --- |
| 1 | (d,-d) | (d+1,-d+1) |
| 0 | (d,-d+1) | (d+1,-d) |

Rows 0,1 use z=k,s=c; rows 2,3 use z=l,s=1-c. The four words of
each block have sum 2 and Hermitian total

    2*h(d)+h(d+1)+h(-d+1) = 4*h(d)+2 = 18.

Thus all 50 literal launches have complete accounts (0,4,36,72).

In an active block both row differences are even. Their respective
centers are 0 and 1, and each gap is d. A native contact rotates d to
rho*d. In an inactive block the two row differences are 2d-1 and 2d+1,
neither coefficientwise even, so both contacts are refused. Since nx=2,
the p=1 matching reverses the endpoints of the same horizontal pairs;
endpoint symmetry gives the same physical pair action, with no doubled
contact or changed schedule.

Two ticks therefore send the literal prepared field to

    (c,k,l) -> (c,k+c,l+1-c),

with p restored to zero. Every even cut has the literal prepared-field
formula, not just the same phase reading. At least one nonzero gap
rotates every tick. A full return requires both 5 dividing the tick
count and an even tick count, giving least period 10. Each tick has
14 admitted, 2 refused and 2 changed contacts, plus eight B0 events.
The ten-tick totals are (140,20,20,80,0,0).

The controller is counted, but it does not change in this apparatus.
An active block has conserved row sums (0,2), while an inactive block
has row sums (1,1). These literal row sums retain c at every C/B cut.
This provides a native fixed loaded selector with reusable phase action,
not a freely rewritable command bit or a device that alternates arbitrary
instructions. It does not complete the missing connection between the
finite WRITE prefix and regenerative programme selection.

## 10. Exact negative and comparison controls

Changing only the last word of (2,2,2,1) to -j preserves the scalar
account Q=26, because both 1 and -j have q=2. It changes the linear sum
from 7 to 6-j. Consequently it cannot be a closed native operation that
restores every other word. Equality of scalar norms alone is insufficient.

A counted opposite pair does support exact phase contacts:

    C^e(2,-2) = (2*rho^e,-2*rho^e).

Its sum is zero and Q=16 at every contact. For delta in Z/5,
e=3*delta modulo 5 gives rho^e=j^delta. The checker verifies every
admitted contact and its inverse. This certificate contains no native
mechanism selecting e from a stored q value, and it is not a constructed
ten-state archive reader.

For the raw always-admitted linear contacts L=C01 and R=C12 on K^3,
K=Q(j), use the sum-zero basis (1,-1,0),(0,1,-1). With beta=(1-rho)/2,
direct restriction gives

    L = ((rho,beta),(0,1)),      R = ((1,0),(beta,rho)).

Both determinants are rho. For T=rho^(-1)*L*R, det(T)=1 and

    tr(T) = 2+beta^2/rho
          = (6+rho+rho^(-1))/4
          = (6-phi)/4.

The canonical numerator is (6,0,1,1) and denominator 4, so this trace
does not lie in O. In particular its two eigenvalues cannot both be
roots of unity, since their sum would then be an algebraic integer.
The rational certificate is independently derived in the primary code
using Fraction and direct three-component contact images; it does not
import a precomputed matrix answer. The finite invariant library
obstruction, including its invariant-subspace hypotheses, is proved in
PROOF-LIMITS.md. It concerns both overlapping raw linear contacts being
available on an invariant library. It does not rule out nonlinear parity
guards, the finite funded WRITE prefix, or other counted apparatuses.

## 11. Scope of the proposed advance

The finite G-INTERNAL-INSTRUCTION target is concrete: two literal
preloaded instructions act successively on the same live payload under
unchanged H3, with complete equal initial accounts and exact reversibility.
The continuation is real over those two contacts, and programme and
output remnants are retained explicitly.

The broader G-LOADER-CONTINUATION target remains open: this loader cannot
change programme at any later return, and the separate SELECT controller
is fixed by its row sums. G-FULL-PATH-RELATION is not supplied by the
payload's noninvertible last-write algebra. G-NATIVE-ARCHIVE-READOUT is
not supplied by an external q calculation or a supplied contact exponent.

All statements remain at L1. No passage to L2 manifold, L3 boundary,
L4 support, L5 stream, or L6 measure is asserted. In particular there is
no native U factor, 2I action, Poincare-space selection, Maxwell oscillator,
or physical energy-transport claim. The fixtures expose a finite native
instruction connection and exact remaining obstructions without filling
them by a renamed observation cut or by erased apparatus.
