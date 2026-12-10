# Acquiring a reference, using it, and returning the apparatus

Status NON-CANONICAL. Candidate-T analytical derivation, L1 only. Authority none.
The registered finite checks have their own execution and status records.

## One half of the transfer

Use the order (source, reference, recipient, sentinel) at rows (0,1,2,3)
for an initial side zero. Each displayed tuple describes one complete CLK
column. Both material words and CORR stay zero everywhere. At every B
event the material difference is zero. B1 requires a nonzero material
half-difference, and B2 would require a nonzero radiation half-difference
f with h(J)h(f)=0. This is impossible in the cyclotomic field. A failed
parity test also gives B0. Thus the literal native scatter fixes every cell.

Put u_e=1-rho^e and v_e=1+rho^e. In O/(2), a field of order 16,
rho has order five. Indeed Phi5 is irreducible modulo 2 since 2 has
multiplicative order four modulo 5. The four values u_e for 1<=e<=4
are distinct, nonzero, and none equals 1 modulo 2. In that quotient
v_e=u_e. These observations decide each refused contact below.

| Cut | Initial r=0 | Initial r=w |
| --- | --- | --- |
| 0 | (0,2,0,1) | (w,2,0,1) |
| 1 | (w,J,0,1) | (w,2,0,1) |
| 2 | (w,J,0,1) | (w,J,w,1) |
| 3,4 | (u_2,v_2,0,1) | (u_2,v_2,w,1) |
| 5,6 | (u_3,v_3,0,1) | (u_3,v_3,w,1) |
| 7,8 | (u_4,v_4,0,1) | (u_4,v_4,w,1) |
| 9 | (0,2,0,1) | (0,2,w,1) |

On the first matching, C(0,2)=(w,J) by its midpoint 1 and gap -1.
The difference w-2 has the nonzero class of w modulo 2, so C(w,2)
refuses. Both other edges see (0,1) and refuse. On the second matching,
C(J,0) refuses, whereas C(2,0)=(J,w). Both (1,w) edges refuse.
The target was blank in both branches.

For the rest of the table, C(u_e,v_e)=(u_(e+1),v_(e+1)) since its
midpoint and gap are 1 and -rho^e. Each intervening contact (v_e,r)
for e=2,3,4 refuses. Its left entry has a nonzero class distinct from
u_1=w modulo 2. The sentinel also refuses all possible working ends
0,w,u_e. The last rotation gives u_5=0, v_5=2. Thus the input is at
the originally blank end, the source is blank, and both reference and
sentinel have their literal ready values. The marked column with r=0
is exactly the oscillator with sentinel 1 already derived in #2358.
The local contact C(0,2) was already used in #2180. The comparison
between both admitted payload preparations and their common ready
return is the claim here. Immutable references are in SOURCES.md.

The reflection y -> 2-y modulo 4 fixes the reference and the sentinel,
interchanges source and recipient, and interchanges the vertical
matchings. Reversing the endpoint order of a guarded pair only reverses
its two outputs, by the midpoint formula. Thus the table also holds
with rows 0 and 2 exchanged and with opposite initial p. In the actual
zero CORR block the change of p also leaves that block identically zero.
This symmetry proves the second half of an uninterrupted trajectory.
It does not insert a reflection into the dynamics.

## Which word selects the next action

At fixed s and common reference stock (2,2), the two launches differ by
the locations of the sole w in the source pair. At cut 1 the source pair
is (w,w), the recipient pair is (0,0), and the fixed guard pair is (1,1).
All other rails and the matching bit agree. The complete support of the
difference between these two histories is exactly the two references,
which are (J,2) and (2,J). Exchanging just those two words gives the
other actual complete cut. The comparison requires no modified trajectory.

One tick later the reference pair is (J,J), and the difference support is
exactly the two recipients, (0,w) and (w,0). At each marked column the
newly formed J inhibits the next contact with zero, while a retained 2
admits it and transfers w. The two histories agree at the target, at the
source, and at every other rail of the same column at the input to this
decision. The recipient gains q=0 or q=5. A changed write occurs only
on the admitted branch. Each of the two branches is realized on each
marked column over the pair of launches. In each actual preparation the
two columns realize complementary branches simultaneously.

The marked column sum is 3+r throughout, because only its vertical
CLK words can change, and every contact preserves the pair sum.
It distinguishes the two values of r at all cuts, including both
ready orientations. Therefore across repeated ready returns on one
trajectory the same column always reacquires its own logical bit.
There is one autonomous return operation, G=F^9. Its square is the
identity on the four admitted ready states. Independent instruction
choice and autonomous rewriting of that bit remain outside this result.

## First ready cut and least complete period

There are exactly four admitted labelled preparations. Cut 1 has one
reference J, cuts 2 through 8 have two references v_e with 1<=e<=4,
and no v_e equals 2. Hence no proper positive cut before 9 is ready.
At 9 the full state is E(b,1-s), including the other column and p.
The next half returns to E(b,s) at 18 with no earlier new ready hit.
This proves by composition that all further nine-tick uses start from
the same literal ready section, and that each launch has least period
18. Each bit value forms one full cycle, since the two ready orientations
are on the same trajectory and different bit values have different
ordered column sums. The two directions have equal duration. The
separate relations audit works with actual elapsed directed paths.

## Accounts, residence classes, and contact counts

The four fixed ready reference and sentinel words have H=10 and sum 6.
Exactly one source word w has h(w)=2-rho-rho^(-1)=2+phi, q(w)=5.
Consequently all four launch accounts are (0,7-rho,12+phi,25), including
all 32 words. The pair identity h(s+d)+h(s-d)=2h(s)+2h(d) and
h(rho)=1 prove conservation of H for each admitted C. Pair sums are
preserved as well. Every refused C and every B0 fixes its input. Thus
conservation holds throughout both ordered cut stages of each tick,
including Q=Tr(H)/2. A local inverse rotates the gap by rho^(-1),
which preserves integrality and the admitted parity. A refused pair
remains refused. Undoing B first and then the prior matching gives the
complete inverse; the computation also compares local endpoint inverses.

Modulo lambda=1-j, each coefficient word reduces to its coefficient sum
modulo 5. An admitted endpoint changes by plus or minus (rho-1)d,
divisible by lambda, and a refused endpoint is unchanged. Individual
marked slots thus retain their residue at every cut. The residues of
2,+J,-J are 2,2,3, respectively. A slot can acquire +J from 2 under
this invariant. The distinct-residue fixed programme obstruction in
#2360 concerned 2 and -J.

Each tick has 12 all-zero contacts outside CLK. In either half the
four CLK contacts per tick have the following counts across both columns.

| Tick in half | Admitted CLK | Refused CLK | Changed CLK |
| --- | ---: | ---: | ---: |
| 1 and 2, each | 1 | 3 | 1 |
| 3, 5, 7 and 9, each | 2 | 2 | 2 |
| 4, 6 and 8, each | 0 | 4 | 0 |

All nine ticks therefore yield 118 admitted, 26 refused, 10 changing
contacts, and 72 B0. No guard is removed to obtain these counts.

## Directed current and the clean-copy control

For a fixed column orient each CLK bond y to y+1. Its integrated current
equals the sum of the target's local h gain under C. The sentinel edges
always refuse. Over a forward nine ticks, site 0 loses h(r), site 2
gains h(r), and site 1 ends at its original h(2). Local conservation
therefore gives +h(r) on each of bonds 01 and 12; applying half-trace
gives +q(r). The reverse nine negate those currents. For r=0 the net is
zero even though its working bonds change during the cycle. Every bond
has zero integrated current over the full period. These exact currents
measure the defined quadratic account.

A hypothetical comparison can keep the original source words while
also setting the opposite blank pair to their values. This adds exactly
w to R, 2+phi to H and 5 to Q. It cannot be an endpoint of this closed
native evolution with every other word restored. More generally, suppose
one word r is to be retained and copied onto a blank target using common
remaining input and output rail sums S and T. Then S+r=T+2r. The same
S,T cannot satisfy the equation for two distinct r. In the present
complementary-column preparation the explicit complete-copy change
above is independent of which column contains w. The single-word
common-remainder argument makes no assertion for a remainder depending
on r or a different balanced target encoding. No altered copy state is
evolved in the executable control.

These derivations concern this supplied finite L1 carrier and its marked
arithmetic reading. They establish neither an autonomous reader of the ready
section nor a B1/B2 relay on the previously studied active-material launch.
