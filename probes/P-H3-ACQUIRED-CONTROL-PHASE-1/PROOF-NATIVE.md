# A fixed-time material phase operation selected by an acquired reference

NON-CANONICAL. Candidate-T analytical derivation. No authority. Layer L1.
The finite execution and its prospective falsifiers have separate records.
All cells, both matching orientations, all four rails and all input stock
belong to the complete state defined in PREREG.md.

## Guard arithmetic

Let U_e=1-rho^e, V_e=1+rho^e, and let Theta=h(J)=2-phi.
The quotient O/2O has 16 elements, since 2 has multiplicative order
four modulo 5 and Phi5 is irreducible modulo 2. Thus rho has order
five in that quotient, where U_e=V_e. For e=1,2,3,4 these are four
distinct nonzero residues, all different from 1. In particular w=U_1
and J=V_1 have the same residue modulo 2.

Consider a column with normal material half-gaps -a and +a at rows 0
and 1, respectively, and zero material elsewhere. Here a is a fifth
root of unity. With p=0 the material contact between rows 0 and 1 is
admitted and advances both ordered material rails by rho. The two
opposite unit words have midpoint zero. With p=1 both nonzero material
ends encounter zero and refuse. The row-1 CORR word is normally -J.
A CLK word 2 paired on site with -J gives a nonintegral half-gap.
The same is true of V_e for e=2,3,4. The value J instead gives the
radiation half-gap J. The intact matter half-gap a then has h(a)=1,
so the original resonance h(J)=Theta h(a) selects B1. The row-1
variables change as follows, with the displayed material coordinate
denoting its half-gap:

    (a,J,-J) -> (Ja,1,-1).

At the following matching a material partner of Ja is either zero
or -a. Both contacts refuse, since J and J+1 have nonzero residues
modulo 2 and a is a unit. The CLK partner of the temporary word 1 is
zero or a U_e, each different from 1 modulo 2. The two sentinels
also refuse every working end they encounter. In the horizontal
row 1, both CORR values are in {-1,-J}. Equal pairs stay equal and
unequal pairs refuse because J-1=rho is a unit. Hence the temporary
row-1 triple survives the next C intact. Its exact norms satisfy the
opposite resonance h(Ja)=Theta h(1), so B2 restores (a,J,-J).
At row 0 the only CLK inputs to B are zero or an odd U_e with CORR
zero. These have f=0 or fail radiation parity. Rows 2 and 3 have
zero material; B1 requires nonzero d and B2 cannot have h(d)=0
and nonzero f. No other B event affects this construction.

## Literal radiation paths and material advances

The low column starts with CLK (0,2,0,1). During its first nine ticks,
the post-B values of its three working words are:

| Elapsed ticks | Row 0 | Row 1 | Row 2 |
| --- | --- | --- | --- |
| 0 | 0 | 2 | 0 |
| 1 | w | 1 | 0 |
| 2 | w | J | 0 |
| 3,4 | U_2 | V_2 | 0 |
| 5,6 | U_3 | V_3 | 0 |
| 7,8 | U_4 | V_4 | 0 |
| 9 | 0 | 2 | 0 |

The first C gives (w,J) from (0,2), and B1 then gives the displayed
temporary 1. The following B2 recovers J. On later active contacts
C(U_e,V_e)=(U_(e+1),V_(e+1)) by the midpoint 1 and gap -rho^e.
An intervening contact (V_e,0) refuses for e=2,3,4. At tick 9 the
fifth power of rho gives back (0,2). The oppositely matched radiation
return occupies the next nine ticks with end rows 0 and 2 interchanged.
These reflected radiation words follow from the same symmetric C
equations and row-1 resonances. The material rotor remains at rows
0 and 1 throughout; its location is never reflected. B1 occurs at ticks
1,10 modulo 18, B2 at ticks 2,11 modulo 18. Of the nine p=0 material
rotation opportunities, only the recovery at tick 11 is lost. This
gives eight material rotations in 18 ticks.

The high column starts with CLK (w,2,0,1). Its post-B working words are:

| Elapsed ticks | Row 0 | Row 1 | Row 2 |
| --- | --- | --- | --- |
| 0,1 | w | 2 | 0 |
| 2 | w | 1 | w |
| 3 | w | J | w |
| 4,5 | w | V_2 | U_2 |
| 6,7 | w | V_3 | U_3 |
| 8,9 | w | V_4 | U_4 |
| 10 | w | 2 | 0 |

The initial (w,2) contact refuses. C(2,0)=(J,w) at tick 2 generates
the next B1. The recovery uses the p=0 opportunity at tick 3.
Later C(V_e,U_e)=(V_(e+1),U_(e+1)); the intervening (w,V_e)
refuse for e=2,3,4. Of the five p=0 material opportunities, four
give rotations. Each table uses only unchanged native contacts, and
its next block begins with the radiation stock and matching stated
for that next block. Neither the source state nor the row-3 stock
is replaced.

For elapsed n>=0, the count of p=0 opportunities is floor((n+1)/2).
The loss count is floor((n+7)/18) for the low column and
floor((n+7)/10) for the high column. If e is their difference,
the normal material gap is a=rho^e d in each case. Its only
exception at row 1 is Ja just after the direct B1; row 0 remains
at -a at those cuts as well. In particular, all five unit phases
of the initial material are admitted. Multiplying both material
rails of just one column by j^t preserves every vertical C parity
test and commutes with its rotation and its inverse. Each onsite
matter difference gains the same unit factor with unchanged norm,
leaving both B tests unchanged and transforming the material output
by exactly j^t. Radiation and its horizontal matching are unaltered.
Thus separate column phase changes commute with the entire evolution
on the declared family. All 25 choices of data at each control value
nevertheless receive their own native run.

## Causal comparison before taking a return section

Compare b=0 and b=1 at the same independent data pair (j^k,j^l).
At the first post-C cut the only differing words in the entire
fields are the two CLK references, with respective ordered values
(J,2) and (2,J). Both row-0 CLK values are w and both rotors have
advanced by rho. The actual row-1 B sees a common CORR=-J and
material a=rho d in either history. It selects B1 on the newly
acquired J and B0 on 2. Which column is selected interchanges
when b interchanges. The inputs needed for this comparison occur
in native histories without a substituted reference.

At the end of tick 2 the row-0 receiving cell in either column is
(-rho d,+rho d,w,0) for both b choices. In the low column the
complete row-1 site is (+rho d,-rho d,J,-J), after its recovery.
In the high column it is (+J rho d,-J rho d,1,-1), after its
later B1. Each row-1 site has matter and radiation sums both zero,
H=2+2Theta and Q=10. At tick 3 the same material edge between
rows 0 and 1 admits for the low column and refuses for the high
column. The new row-0 first rail is respectively -rho^2 d and
-rho d. The same guard outcome applies on its other material rail.
The later difference already exists in local native motion at equal
elapsed time, before the final phase reading.

## First full ready return and actual permutation

The complete column radiation sum, including CORR, is 3+r-J.
Every onsite B conserves the local radiation sum, all CLK contact
pairs stay inside their column, and every horizontal CORR pair fixes
both words in these histories. Hence these two marked sums fix b.
The complete matter sum is zero in each column. At p=0 the low
reference and both working ends return to their specified initial
radiation only at multiples of 18, by its table. The high column
does so only at multiples of 10. Simultaneous ready membership thus
requires a multiple of 90. At 90 both columns meet every stock and
position condition and have normal fifth-root material phases, proving
first positive ready return exactly 90 for every complete input.

The low material phase accumulates 5*8=40 powers of rho, the high
phase 9*4=36. Since rho=j^2, these act by 1 and j^2, respectively.
The fixed elapsed operation is therefore

    (b,k,l) -> (b,k+2b,l+2(1-b)) modulo 5 on phases.

Each output is in the same full set of 50 states, with literal stock
and bit equality at every seam. Applying this same proved rule five
times restores the input; all first four positive applications change
one nonzero unit phase. A return must be ready, hence the least complete
period is 450. The projected actions on the data torus add (0,2) and
(2,0); they commute and generate the 25 translations. The actual
autonomous ready map keeps b, so its order is five and its state
graph has ten five-cycles. A free alternation of the projected
operations in one closed trajectory is not established.

## Complete accounts, census, and current

Eight unit material words contribute 8 to H. The two CLK references
2 and two sentinels 1 contribute 10, and the sole w contributes
h(w)=2+phi. The two CORR words -J add 2Theta=4-2phi. Thus the
complete stock has 15 nonzero entries and

    (M,R,H,Q)=(0,5-3rho,24-phi,47).

C preserves the pair sum and pair Hermitian norm since h(rho)=1.
For B1, h(f)=Theta h(d) makes h(Jd)+h(J^-1 f) equal h(d)+h(f);
the pair centers on each sector are unchanged. B2 is the reciprocal
calculation. This proves conservation at both cuts. C changes an
admitted endpoint by plus or minus (rho-1) times its integral gap,
preserving each endpoint modulo 1-j. Individual B outputs need not
share that marked residue. The original C inverse uses rho^-1 on
admitted gaps, and B1 and B2 undo each other on these exact guards.

The 90-tick low and high columns have 50 and 45 changing CLK contacts
respectively, from the two tables; all other CLK contacts refuse.
Each material rail has 45 admitted unchanged zero pairs per column
at the p=0 matching; the low column has 40 changing pairs, the
high column 36. All other material contacts refuse. This gives
332 admitted material contacts, 152 changing. Of 360 CORR contacts,
270 occur on zero rows. The unequal row-1 CORR values appear when
exactly one column is immediately recovering: low at ticks 2,11
modulo 18, high at ticks 3 modulo 10. In 90 ticks the 10 low and
nine high recoveries coincide only at 83, leaving 17 mismatched
pairings. CORR therefore admits 343 and changes zero. Overall:

    (C admitted,C refused,C changed,B0,B1,B2)=(770,670,247,682,19,19).

Material transport rotates opposite units or leaves the edge fixed,
so the target and source norms are individually unchanged. CORR
transport always fixes its entire pair. For CLK the only changing
bonds are 01 and 12; sentinel bonds always refuse. Rows 0 and 2
have no active onsite B, and each restores its CLK word at tick 90.
By local endpoint balance each working bond has zero total directed
Hermitian current. Taking the half-trace gives the scalar statement
on all bonds. During a contact an individual CLK transfer may be
nonzero. All 32 oriented slots, including the opposite width-two
bonds, are retained in the audit.

Under the comparison law NO_B, CORR remains fixed and each column's
material rotor is freely rotated on all 45 p=0 opportunities. Its
phase restores because rho^45=1. The pure CLK words follow the
unperturbed acquired transfer of #2362 and return every 18 ticks
including p, hence at tick 90. Endpoint balance on its two working
edges gives zero net current as above. This altered comparison has
the same initial stock in every case. The native histories retain B.

## Separate boundary on isolated reciprocal scalings

Suppose isolated neutral matter pairs have h(d_i)=alpha c_i with
c_i positive rational, alpha nonzero, and d_i is replaced by J^e_i d_i
for integral e_i while all remaining H is restored. Conservation of
the sum of pair norms, after cancellation of the common factor 2alpha,
requires sum_i c_i Theta^e_i = sum_i c_i. In the real subfield
Theta=2-phi is a positive unit different from 1. Its nontrivial
conjugate is its inverse. Applying that embedding and adding the
equalities gives sum_i c_i (Theta^e_i+Theta^(-e_i)-2)=0. Each term
is nonnegative, with equality only if e_i=0. This forces every
exponent to vanish. For initial gaps (J,1), the exponents (-1,+1)
exchange the unequal norms (Theta,1) and preserve their sum. Their
norm ratio is irrational, outside the rational common-norm hypothesis.
This bound excludes neither the adjacent material phase rotations
above nor apparatus with changed stock.

#2358 supplies the underlying refusal clock; #2362 supplies its pure
CLK acquired-record transfer. The active material comparison, paid B
feedback, and two independent data phases here require their own
complete paths. The supplied geometry, initial preparation and
mathematical ready reading remain assumptions. No physical energy
law, generated spatial structure, mixed-control native program or
higher-layer interpretation is inferred.
