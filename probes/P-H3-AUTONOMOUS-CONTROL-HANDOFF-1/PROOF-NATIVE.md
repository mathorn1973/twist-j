# Exact motion of the counted phase controller

NON-CANONICAL. Candidate-T analytical derivation, L1 only, no authority.
The source preparation, labelled periodic carrier, matching and mathematical
ready section are the hypotheses in PREREG.md.

## Six cuts and the two material rotors

Write a normal row1 CORR pair as (t,-t) in column order, t=J rho^e.
Both horizontal matchings send it to (rho t,-rho t), because the
midpoint vanishes and reversing the ordering reverses the signed gap.
The other horizontal rows are zero. CLK has one word J per column.
Modulo 2, J=1+rho is nonzero, so its vertical contacts with zero
refuse. The temporary CLK=1 also refuses against zero.

The field O/2O has 16 elements: the order of 2 modulo 5 is four, so
Phi5 remains irreducible. At row1 the parity condition for onsite
radiation is therefore satisfied on a normal post-C cut precisely when
e=0. At this cut the left gap f is zero, while the right gap is J.
The normal right material gap a is a fifth root of unity, so h(a)=1
and h(J)=Theta. This selects B1 on the right, with both pair centers
zero, and gives (Ja,-Ja,1,-1). All row0 radiation gaps vanish and the
two remaining rows have zero material and radiation. At cuts with e
nonzero no active B guard occurs.

When p=0 each normal material row0/1 contact rotates its zero-centered
gap by rho. Both per-column material words at row0 and row1 thus advance
by the same factor. When p=1 every nonzero material end encounters a
zero and refuses by parity. In the busy cut with p=0 the right row0/1
contact has operands whose difference is a unit multiple of 1+J,
nonzero modulo 2. Both rails refuse. The left contact rotates as usual.
The temporary horizontal pair (+J,-1) refuses because J+1 is nonzero
modulo 2. Its right CLK and both material operands survive. Consequently
B2 sees h(Ja)=Theta h(1) and recovers (a,-a,J,-J) on the right.
The left row1 retains zero radiation gap throughout this recovery.

Starting at (e,p)=(1,0), the full cuts are therefore normal (1,0),
normal (2,1), normal (3,0), normal (4,1), busy (0,0), normal (0,1),
then normal (1,0) again. The powers of rho accumulated by the left
rotor at these first six cuts are 0,1,1,2,2,3 and by the right rotor
0,1,1,2,2,2. A complete block adds 3 and 2, respectively. These rules
determine every word of the post-C cut as well: entering the busy cut
the right triple is still (a,J,-J) before B1, and entering the recovery
it is still (Ja,1,-1) before B2, with the first entry denoting the
material half-gap. Launch at the other ready cut uses offset three
and subtracts two powers of rho from each material exponent. Induction
on these six stages covers all elapsed times and all independent input
units. More generally multiplication of both material rails in a fixed
column by any j^k preserves material parity and norms, and commutes with
both multipliers J and J^-1 and with the vertical pair law. Horizontal
edges carry only CORR. Thus full evolution, post-C fields, B tags and
inverse evolution have the stated covariance.

Only the two specified normal cuts are in the complete ready section.
Since rho=j², the first three-tick interval translates the two phase
labels by (4,4) and the next translates them by (2,0). Every six-tick
block adds (1,4) modulo five to restored controller stock. No odd
number of three-tick blocks returns the bit, and no positive number
of six-tick blocks smaller than five restores the data. Thus the
least complete period is 30. The inverse C rotates the same integral
gap by rho^-1; admitted outputs still have even difference and refused
outputs do not. B1 and B2 are mutual inverses on their respective
exact guards, and applying either in reverse restores its two centers.

## Local cause within complete native paths

Starting from (1,k,l) the initial phase is e=4. Starting from
(0,k-1,l+1), the fifth cut has e=0 and material phases
(k-1+6,l+1+4)=(k,l) modulo five. Both cuts have p=1 and identical
complete words except the two row1 CORR stocks. Their horizontal C
gives respectively e=0 and e=1. Hence the first path acquires the
active right B1 while the second retains a normal right site. The
row0 complete receivers in both columns are still (-d,+d,0,0).
On the right their opposite site has material (Jd,-Jd) or (d,-d);
the pairs of radiation words there are (1,-1) or (J,-J rho).
The complete opposite-site accounts have M=0,H=2+2Theta,Q=10 in
both paths, but R=0 or J(1-rho). At the next matching the left rotor
rotates in both runs. The right receiving first material rail remains
-d in the busy path and reaches -rho d in the normal one. This uses
successors of the two supplied trajectories with no replacement of
an operand.

## Accounts, actual contacts and marked additive circulation

Eight unit material words and four radiation words of norm Theta
give M=0, R=2J, H=8+4Theta and Q=28. There are 12 nonzero launch
words. Each C pair preserves sum and norm since h(rho)=1. Each B
keeps both centers fixed and its guard makes the sum h(d)+h(f)
invariant under its reciprocal scalings. An admitted C changes an
endpoint by a multiple of rho-1, divisible by 1-j. Every changing C
in these histories rotates opposite words, giving zero individual
Hermitian and scalar current. Thus per-column H and Q stay fixed
at 4+2Theta and 14, although horizontal transfers change column R.

Each p=0 normal step admits eight material contacts, four changing
and four zero, and each p=1 admits none. Busy recovery omits two
of the four changing contacts. Each tick admits two zero CLK pairs
and refuses both working pairs. In three ticks the first interval
admits all twelve horizontal contacts and changes three; the second
admits eleven and changes two. Thus the two three-tick censuses are
(34,14,11,24,0,0) and (23,25,4,22,1,1); over thirty ticks the sum
is (285,195,75,230,5,5).

Write w=1-rho. For actual source site1 the target gains are wJ rho^e
at e=1,3 during a six-block and zero on recovery. For source site5
they are -wJ rho^e at e=2,4,0. Both sums are -w since
J(rho+rho³)=-1 and J(rho²+rho⁴+1)=1. Any six successive steps
contain one of each controller stage. The two coefficients therefore
become -5w on the full cycle, and their oppositely targeted column
contributions cancel. Every other horizontal or CLK edge has zero
word current. The only active material edges join row0 to row1
with row0 as source. Row0 has no active B or other changing edge
and restores its initial words after thirty ticks, forcing zero
integrated word current on these edges. The horizontal circulation
depends on the supplied directed bonds, with zero H and q current.

Under NO_B the controller phase advances every tick, and both rotors
advance at each p=0 opportunity. This gives exactly the NO_B formula
of the preregistration. The two possible ready conditions require the
specified p and e simultaneously. Their first positive hits are at
3 and 7 from b=0 and b=1, and the complete period is 10. From b=1
the third cut has e=2,p=0 and both data advanced by two powers of j;
the seventh has e=1,p=0 with both advanced by one. In ten steps each
horizontal matching sees all five phases once, with sum zero; the
same row0 endpoint argument cancels the vertical flows. Omitting B
changes the law.

## Limits of the earlier unequal-norm encoding

Modulo 2, the group of fifth roots has order five. J mod 2 is nonzero
and lies outside it: writing rho as primitive root, 1+rho differs
from each of 1,rho,rho²,rho³,rho⁴ by irreducibility of Phi5 (for
rho⁴ use 1+rho+rho²+rho³+rho⁴=0). The quotient of the multiplicative
group by this order-five subgroup has order three. The classes of
J^-1,1,J therefore partition the 15 nonzero residues into three
cosets. Each has exactly two signed representatives in the alphabet,
opposites of one another in O, and zero has one representative.
Consequently 31 equal ordered pairs admit unchanged, and 30 ordered
nonzero antipodal pairs admit and rotate without changing either
endpoint norm. All other 900 ordered pairs refuse. This bounds
column norm transfer whenever all horizontal input words stay in the
specified alphabet, whatever onsite B does to individual words.

The old Q47 column contributes four units to H from material, five
from CLK=2 and 1, and Theta from CORR=-J. Low stock thus has
R=2-rho,H=11-phi,Q=21, while inclusion of w at row0 increases
R,H,Q by w,2+phi,5 and leaves M=0. Only horizontal CORR can supply
the required column gain on that carrier. Outside the alphabet,
C(0,2)=(w,J) has exactly this first-endpoint gain, since h(w)=2+phi.
This establishes local feasibility only. The new Q28 preparation
does not realize that change of old ready states. Its freely supplied
stock, matching and section define a separate L1 question.
