# Analytical countercheck of reference-selected native circulation

NON-CANONICAL prospective L1 review. Read `native_lane_a/FOLLOWUP-COUPLING.md`
as the mathematical target and independently followed the literal H3
pair and guard equations. No verifier or trajectory simulation was run.
The outcome is a pre-pin analytical check, separate from finite replay.

## Signed block and guards

Write `D=1-rho`, `r=rho^k`. At a ready cut the positive horizontal
coordinate order is `(2r,0,-2r,0)`. With starting bit zero, the first
transport gives `(Jr,Dr,-Jr,-Dr)`. With starting bit one, it gives
`(Jr,-Dr,-Jr,Dr)`, using the actual seam orientation `3->0`. In both
cases all four row-zero values have nonzero residue modulo `2O`.
Indeed `D=J` there and `J,r` are units. All CLK words are even, so
the first B radiation parity test refuses on row zero. Row one has
`h(f)` in `{0,1}`, and none of the allowed material gaps permits a B
resonance there.

The next transport uses the opposite matching and produces
`(2rho*r,0,-2rho*r,0)` in either case. For starting bit zero, the
receiver gain at the first contacts is `h(D)`, and at the second it is
`h(2)-h(J)=h(D)`. For starting bit one, those head gains are instead
`h(J)-h(2)=-h(D)` and `0-h(D)=-h(D)`. The head is always the second
site of the positively oriented ordered pair. Consequently every
bond accumulates `(-1)^p(2+phi)` Hermitian and `5(-1)^p` scalar in
the two live C steps of a block. All vertical transfers are zero.

On the second post-C cut, `e=k+1 mod 5`. The two nonzero row-zero
radiation gaps are `-(1+rho^e)` and `+(1+rho^e)`, with Hermitian
norms `4,Theta,Theta^-1,Theta^-1,Theta` for `e=0,1,2,3,4`.
There is no equality between 4 and a power of `Theta`: relative to
`Q(sqrt(5))`, the rational norm of 4 is 16 and that of `Theta` is 1.
The powers of `Theta` are distinct because `0<Theta<1` in the principal
place. For material gap `d` with `h(d)=Theta^s`, B1 requires the exponent
`s+1` in the phase table and B2 requires `s-1`. Thus `s=0` gives B1 for
`e=1,4` and B2 for `e=2,3`; `s=2` gives B2 for `e=1,4`; `s=-2`
gives B1 for `e=2,3`. Both peaks make the same choice. Nonpeak gaps
are zero and remain inactive.

Let `m=J` or `I` be the material multiplier of an active B. Both
`J-1=rho` and `I-1=-I*rho` are units, so the two material words at
each affected peak change by nonzero residues modulo 2. At those peaks
the changes to CLK and CORR are opposite and have factor
`(m^-1-1)f`. The reduction of `rho` modulo `2O` has exact order five.
For example `Phi_5` is irreducible modulo 2 since 2 has order four
modulo 5. Thus `f=±(1+rho^e)` with `e!=0` is nonzero modulo 2, and
the factor `(m^-1-1)f` is nonzero there. In the next C, six vertical
contacts refuse on the affected material and CLK rails, two horizontal
CORR contacts refuse at those peaks, and each other contact fixes both
endpoints. Exactly eight of the sixteen contacts therefore refuse.
The next B inverts the first B and restores the ready pattern at the
new phase; this extra tick flips the ready matching bit. At the same
next matching, the counterfactual field just before the first active B
would admit the affected contacts. Thus the active B changes the
actual moving CORR word and its next contact decision.

## Complete return and all windings

At an intermediate first full tick, the four nonzero row-zero CORR
words exclude readiness. At an active second full tick, the changed
material gaps at the two peaks exclude readiness. The inverse B gives
the next ready cut after three ticks. An inactive second full tick is
already the next ready cut. Each ready block advances the exact phase
by one. A complete return to the supplied preparation can therefore
occur only after at least five blocks. After five blocks both the ring
phase and matching bit return, since the total wait count is even.
These are least periods, with no equality quotient on phase or bit.

The current for an arbitrary starting phase uses the ready-bit
offset along the canonical `k=0,p=0` cycle. For p=0, the resulting
signed scalar values per bond are:

| Material gap | Complete period | W at k=0 | W at k=1 | W at k=2 | W at k=3 | W at k=4 |
|---|---:|---:|---:|---:|---:|---:|
| `1` | 14 | 5 | -5 | 5 | -5 | 5 |
| `J^2` | 12 | -5 | 5 | 5 | 5 | -5 |
| `I^2` | 12 | 15 | 15 | -15 | 15 | 15 |

Starting at p=1 negates every entry. The Hermitian value of an entry
is `W*(2+phi)/5`. For `A` active phases, the exact B tag totals in a
complete orbit are `(8(10+A)-4A,2A,2A)` for B0/B1/B2. The exact
numbers of admitted and refused C contacts are `160+8A` and `8A`.
There are twenty changed C pairs, namely the two live row-zero contacts
on each of the ten live transport steps. The extra ticks change words
only in B. These counts are prospective deductions, not newly executed
measurements.

## Accounts, diagnostic controls and interpretation

The complete Hermitian total is `24+16h(d)`, with the two sector sums
zero. This gives `(Qh,Q)=(40,80)`, `(104-48phi,160)`, and
`(56+48phi,160)` at `d=1,J^2,I^2` respectively. The two strongest
counterposed preparations at `d=J^2,p=0,k=0,1` agree in both complete
quadratic accounts, both linear sums, every initial slot norm and
trace density, each slot's parity class modulo `2O`, and each slot's
residue modulo `1-j`. For the two changed CORR slots, multiplication
by `rho` preserves h, membership in `2O`, and the residue modulo
`1-j`. Exact words retain the relative phase and distinguish the
preparations.

Dropping B is a diagnostic alternate law. The native C and matching
bit give least period ten and winding `25(-1)^p` for every ready seed,
regardless of its starting phase. Comparing the same `d=J^2,p=0,k=0`
preparation across the two laws shows that the B-selected waiting
changes the sign from `+25` to `-5`. This is a counterfactual law
comparison. Comparing k=0 to k=1 at that fixed d and p instead keeps
the law intact and changes the relative phase of CORR against CLK,
changing the winding from `-5` to `+5`.

**Control-scope correction.** Dropping C gives least complete period
two and zero spatial current for every ready seed. The ring field is
fixed only at initial phases where B is inactive, including k=0 for
all three d. If the starting ready phase k belongs to that d's active
set, B alone changes the field on tick one and inverts on tick two.
The bit flips at the first tick in both cases. A finite verifier for
all phases must keep this distinction.

All conclusions concern a ring-valued and scalar arithmetic account
on the stated supplied torus. Neither the radiation rail names nor
the relative phase test specify electromagnetic variables, a physical
intervention, a constitutive law, calibrated energy or a native choice
of topology.
