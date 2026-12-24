# Does the integer H3 law carry native U as a factor? Registered bounds, a reduction and exact pieces

**NON-CANONICAL / L1 / analytical candidate with exact finite checks.**
Author: A. M. Thorn <thorn@twistj.com>. SPDX-License-Identifier: Apache-2.0.
Reservation: [#2341](https://github.com/mathorn1973/twist-j/issues/2341).

The basis of this note is Public Canon v119 (now superseded; see STATUS.md), tag `canon-v119`, content commit
`d54944337246a2360d710a6fb238ef98bc3e89c5`, `main` at
`d7805f4ba0d373ebc43cdee7682aea0b8bced2fc`. This note changes no Canon claim,
frontier entry, gate or source. Every result below is restricted to its stated
class. None decides an owner; the question has no owner in the Canon. A
proposed owner text is in
[`notes/canon/H3-NATIVE-U-FACTOR-OWNER-PROPOSAL.md`](../canon/H3-NATIVE-U-FACTOR-OWNER-PROPOSAL.md).
The work was done by one coordinating session with helper sessions; helpers
of one session are not independent reviewers. Independent mathematical
acceptance is pending.

**Revision 2.** A review of the first version found that the factor equation
posed there is satisfied, for every finite horizon and for the full form, by
a preparation that stores the future checkpoints. That is correct and is now
section 9; the open question was restated with a restricted preparation
(now section 12). The review also found three errors, corrected here: the claim
that only a factor of H3 onto `U` can exist (section 2), the characteristic of
`O/lambda^m` for large `m` (5.6), and the unconditional last sentence of the
corollary in section 6.

**Revision 3.** Revision 2 restricted the input to a window but let the
window and the read grow with the horizon. An exact test shows that the
recurrent form is then satisfied by linear bookkeeping (section 9, last
part). The checkpoint is now read from a register of fixed size (section
12).

**Revision 4.** A second review gave a positive construction for the
recurrent form on a register of fixed size, provided the common preparation
may contain a precomputed schedule of contacts. It was rebuilt and checked
here (`audit_register.py`) and is now section 10. What remains open is stated
in section 12: control from a literal tape of clock bits or from a bounded
seed, and the merging steps. Smaller corrections from both reviews: the
counter of section 9 needs more digits for long horizons, the growing-window
witness uses a weaker encoding than one fixed alphabet, the horizon bound of
section 3 has a simpler form when the counter is read from the state, the
word of the sum detector is described exactly, and the 2-adic statement 5.5
now has a checked witness for the reciprocal contact.

**Revision 5.** Two further reviews of revision 4 found errors, corrected
here. The registered factor in the first row of the table of section 1 has
as its source a clock-tagged cover of the walk, not the walk, and it has a
second registered realization. The modulus in 5.4 was right only for depth
at most four. The width of the playback layout in section 9 was stated for
two counter digits only. The sentence of section 12 about depth three left
out the hypotheses of section 10. The reviews also showed that the three
conditions on a literal tape in section 12 are necessary conditions on the
preparation and do not certify that the law reads the tape, and that the
readout class has to be part of the judged condition. Section 12 now says
so and leaves the definitions involved to the owner.

**Revision 6.** The two constructions behind the last two points of
revision 5 are now described and audited here (section 11,
`audit_reader.py`): a reader of exact values that computes the update
itself, for the full form and with exactly equal `Q`; and a tape whose cells
hold only literal clock bits while their positions carry the composed maps.
The former sections 11 and 12 are now 12 and 13.

## Result

1. **No owner, and four weaker relations.** No registered claim, gate or
   frontier entry relates the native update `U` to the integer relative
   contact, the reciprocal contact or the H3 law. Section 1 lists the four
   weaker relations the Canon and merged notes do contain.
2. **The direction.** Where native checkpoints merge, no injective
   intertwiner from `U` into H3 exists, because a complete H3 tick is a
   bijection. On the recurrent sheets the native step is injective and that
   argument gives nothing. `U` factors trivially onto periodic H3 orbits. The
   note concerns a factor of H3 onto `U`.
3. **One fixed torus cannot follow `U` for all time,** for any readout, any
   stride, any waiting rule and any starting counter, even when the output is
   cut down to the trace or the clock bit. This is an instance of
   KERNEL-Z6-SYNCHRONIZATION [T] together with finite-shell periodicity; the
   sharpened form and a horizon bound are in section 3.
4. **On the recurrent sheets `U` is a clock-driven word in a group of order
   100.** The checkpoint-dependent selector occurs only while sheets merge.
   The computation therefore splits into CLOCK, FIBRE and MERGER (section 4).
5. **Residues of H3 move linearly and reversibly.** Modulo `lambda = 1-j` the
   relative contact is the identity and the reciprocal contact scales the two
   half-differences by 2 and 3. Two subclass obstructions follow for readouts
   that are affine in `lambda`-adic digits (sections 5 and 6).
6. **Exact pieces exist in the unchanged law.** One-tick equality, residue
   class and sum detectors; data-uniform negation, double transposition and
   translation of residues (section 7).
7. **No renewable gate was found for the reciprocal contact.** Every
   detector found toggles back on the next tick and consumes 2-adic digits of
   the data. This is a failed search, not an impossibility (section 8). For
   the relative contact alone a pair can be renewed (section 10).
8. **A free preparation satisfies the factor equation by playback.** With
   delay lines built from the relative contact alone, a prepared state can
   store the whole future of its checkpoint, and one fixed readout of depth
   two then reproduces `U` for every finite horizon, merging included, with B
   never firing (section 9). So the factor equation with a free preparation
   is not the question.
9. **A window that may grow does not help.** If the input may be copied
   into a number of slots that grows with the horizon, and the read grows
   with it, the recurrent form is satisfied by linear bookkeeping: the
   schedule sits in the coefficients of the fixed readout (section 9).
10. **A fixed register with a compiled schedule suffices for the recurrent
    form.** With 300 register slots at fixed places, one fixed alphabet,
    stride 10 and one fixed read of three digits, the unchanged law realizes
    the native checkpoints on a whole reachable sheet for every finite
    horizon, if the common preparation may contain the precomputed schedule
    of contacts. The same pair of cells is used again and again, because
    five admitted contacts are the identity (section 10). This is a candidate
    positive result of the permissive recurrent question.
11. **An unrestricted exact readout does the computation itself.** With a
    register of 22 slots, stride 2 and exactly the same `Q` for all inputs,
    the field keeps the input and marks time; one fixed reader of exact
    values recovers both and applies `U`, merging included, for every finite
    horizon (section 11). So the readout class is part of the question.
12. **Conditions on a prepared tape do not certify a tape.** A preparation
    can hold one literal clock bit per cell, with values from a fixed finite
    set, nested in the horizon and local in the bits, while the positions of
    its cells carry the composed maps (section 11).
13. **What remains open** is control: a literal tape of clock bits read by a
    fixed mechanism, or a clock generated from a bounded seed; and the
    merging steps, where the contacts must depend on the input (section 12).
    In each case the readout must stay in a class that cannot do the
    computation itself.

## 0. Objects and conventions

- `O = Z[j]`, `j` a primitive fifth root of unity, `rho = j^2`, `J = 1+rho`,
  `I = J^-1`, `phi = -(j^2+j^3)`, `h(z) = z conj(z)`, `T = h(J) = 2-phi`,
  `q(z) = Tr(h(z))/2`. `lambda = 1-j` is the prime above 5 and `O/lambda = F_5`.
- **Native side.** `Omega = N_0 x F_5^6`, `U(n,psi) = (n+1, g_s(psi))` with
  `s = (z(psi) + 2 theta_n) mod 5`, `z` the coordinate sum (trace) and
  `theta_n = s_2(n) mod 2` (canon/CANON.md 493-518; generators 32975-32990).
  A point of `F_5^6` is a *checkpoint*; `X_z` is the sheet of trace `z`.
  To avoid a clash with the H3 account `Q`, the last two checkpoint
  coordinates are written `(q, r)`.
- **H3 side.** The complete law on an even torus, canon/CANON.md 18578-18613:
  a complete state has four `O` coordinates `(r0, r2, CLK, CORR)` per site and
  a matching bit `p`. One tick `H` applies the relative contact on the
  `p`-matching (the *C stage*), then the reciprocal contact at every site (the
  *B stage*), then flips `p`. At a site `d = (r0-r2)/2`, `f = (CLK-CORR)/2`,
  `mc = (r0+r2)/2`, `fc = (CLK+CORR)/2`. The accounts `Qm, Qr, Qh` and
  `Q = Tr(Qh)/2` are conserved.
- A *word* is the pattern of C admissions and B branches taken in one tick.
- A *factor* is a set `D` of complete H3 states, a fixed stride `tau >= 1` and
  a fixed readout `Pi` from complete H3 states to `Omega` with
  `Pi(H^tau x) = U(Pi x)` on `D` and its images over the stated horizon.
- A *class L* readout is `F_5`-affine in finitely many `lambda`-adic digits,
  of depth `m <= 4`, of finitely many slots of a finite even torus.

## 1. What the Canon and merged notes already contain

The word "contact" names several different objects in the repository. Inside
the H3 subsection "native" means the H3 law itself; its matching bit flips at
every tick and is not the Thue-Morse clock. With that kept apart, the existing
relations between the native side and a contact object are these.

| Relation | Where | Label at the source | What it is not |
|---|---|---|---|
| A clock-tagged cover of a coherent contact walk factors onto a native network | COHERENT-W-LOCAL-NATIVE-NETWORK [T]; a second realization with retained phase is COHERENT-W-PHASE-RETAINED-LOCAL-FACTOR [T] | registered | the source is the cover `U_tilde` on clock, static labels and integer amplitudes, which applies the raw integer operator every third tick; it is not the normalized walk `W`. The target is `U_net` (cellwise `U` plus a chart coupling every third tick), not unchanged `U` |
| Native history feeds a supplied funded contact | FUNDED-CONTACT-INVOLUTION [T], U-CONTACT-SOURCE-NONINTERFERENCE [T] | registered | "These conclusions do not derive a native compilation"; a rational carrier, not `O`-valued H3 |
| The native clock chooses the matching of a relative-contact ring | `probes/P-AUTONOMOUS-CONTACT-RING-1` | NON-CANONICAL, candidate | "It is not derived by an intertwining with all native coordinates"; the schedule differs from the H3 schedule |
| One two-path contact operation acts inside the linear representation of actual `U` | `notes/C-J-TWO-PATH-NATIVE-BOUNDARY-N` | NON-CANONICAL, conditional candidate | the coherent code, source and readout are supplied; the direction is native hosts contact |

The supplied relative and reciprocal contacts are explicitly not native `U`
(canon/CANON.md 14712-14713; registry scopes of the RELATIVE-CONTACT-* and
RECIPROCAL-J-* rows). `canon/DEPENDENCIES.tsv` has no edge between any H3,
RELATIVE-CONTACT or RECIPROCAL-J claim and any native-`U` claim. No
registered claim, gate or frontier entry states a relation between the
dynamics of the H3 law and of native `U`, or owns the question.

Three notions of "one dynamics" are therefore on the table and should not be
confused:

```text
FACTOR        H3 -> U: a readout of H3 states intertwines the tick with U
              (this note; nothing exists)
HOSTING       U hosts a contact operation in its linear representation
              (two-path note; conditional)
SKEW PRODUCT  the native clock supplies the contact schedule
              (autonomous contact ring; a declared choice, a different law)
```

## 2. The direction

For a fixed clock bit the selected step `psi -> g_s(psi)` has image of size
6250 (`theta = 0`) or 9375 (`theta = 1`) out of 15625, and two checkpoints
merged by one step always have different selectors, because each `g_k` is an
involution (`audit_native.py`, part A; KERNEL-Z6-SYNCHRONIZATION [T] states
the multiplicities of the evolution from counter zero). A complete H3 tick is
a bijection with an explicit inverse (canon/CANON.md 18599).

- **No embedding where checkpoints merge.** An injective map cannot
  intertwine a non-injective map with a bijection. So on a domain that
  contains merging checkpoints `U` does not embed in H3.
- **No such obstruction on the recurrent sheets.** There each native step is
  a bijection between sheets (section 4), and injectivity excludes nothing.
- **The reverse direction is trivial.** `U` factors onto periodic H3 orbits:
  the zero field has period two, only its matching bit moves, and
  `(n, psi) -> (zero field, n mod 2)` intertwines `U` with the tick. Such
  factors carry at most invariants of `U` and the counter modulo the period.

The first version of this note said that only a factor of H3 onto `U` can
exist. That was too strong; the three statements above replace it. The note
studies the factor of H3 onto `U` because it is the one that would make the
native update a reading of the field law.

## 3. One fixed torus: no eventual tracking, and a horizon bound

**Lemma 1 (finite orbits).** On a fixed even torus every complete H3
trajectory is periodic: `Q` is conserved, `2q(v) >= sum v_i^2` bounds every
integer coefficient, the `Q` shell is finite and `H` permutes it. This is the
remark at canon/CANON.md 18611.

**Lemma 2 (native trace).** `z(g_s(psi))` depends only on `z(psi)` and the
clock bit, through `T_0 = (0,4,0,4,4)` and `T_1 = (2,1,1,3,1)`. From every
checkpoint and every starting counter the trace enters `{1,4}` within nine
steps, within three from counter zero, and from then on
`z_(n+1) = 4 - 3 theta_n`. These facts are registered:
TM-SHEET-SYNCHRONIZING-GRAPH [T], KERNEL-Z6-SYNCHRONIZATION [T],
U-FINITE-HISTORY-CLOCK-PHASE [T]. `audit_native.py`, part B, rechecks them.

**Lemma 3 (Thue-Morse).** `theta` is not eventually periodic; this follows
from `theta_(2n) = theta_n`, `theta_(2n+1) = 1 - theta_n` and is proved in the
Canon inside KERNEL-Z6-SYNCHRONIZATION. It is also overlap-free: a factor
with period `p` has length at most `2p` (Thue 1912; cited, not proved here).

**Theorem 3.1.** Fix an even torus, a complete state `x`, a native start
`(n_0, psi_0)` with any counter, and any function `Pi` of the complete H3
state with values in `F_5`. Let the reading times be `t_k = k tau` for a
fixed stride, or `t_(k+1) = t_k + w(H^(t_k) x)` for a fixed waiting rule `w`.
Then there is no `k_0` with `Pi(H^(t_k) x) = z(psi_k)` for all `k >= k_0`,
where `psi_k` is the checkpoint of `U^k(n_0, psi_0)`. Consequently no fixed
readout follows the checkpoint, the trace or the clock bit from any point on,
with or without a finite reader memory.

*Proof.* The forward orbit of `x` is finite by Lemma 1 and the reading map
sends it to itself, so the readings are eventually periodic. By Lemma 2 the
trace eventually equals `4 - 3 theta_(n_0+k-1)`, an injective function of the
clock bit, which is not eventually periodic by Lemma 3.

For stride one, counter zero and agreement from the first step this is the
case `Y` = orbit of KERNEL-Z6-SYNCHRONIZATION [T], clause S4. The additions
are the H3 instance, eventual agreement, arbitrary counters, strides, waiting
rules and reduced outputs.

**Theorem 3.2 (horizon bound).** If `x` has period `P` and
`P_tau = P / gcd(P, tau)`, agreement of a fixed readout with the native trace
lasts at most `2 P_tau + 9` consecutive readings (`2 P_tau + 3` from counter
zero). If the counter is read from the state as well, the samples
`k = 0, ..., N` are pairwise different states, so `P_tau >= N + 1`. In either
case a horizon `N` needs at least `(N-9)/2` distinct complete states
on the orbit, and on an `nx` by `ny` torus with account `Q`

```text
N <= 9 + 4 (2 floor(sqrt(2Q)) + 1)^(16 nx ny).
```

*Proof.* After entry the readings spell a Thue-Morse factor with period
`P_tau`; by overlap-freeness its length is at most `2 P_tau`. The count of the
shell is that of Lemma 1. No sharpness is claimed.

Not excluded: readouts that depend on time, finite horizons with resources
growing with the horizon, families of tori, infinite hosts, quotients of the
checkpoint whose native image is eventually periodic, and an H3 field driven
by an external word.

## 4. The reduction: CLOCK, FIBRE, MERGER

On the reachable sheet at a counter `n >= 3` the selector is
`4 - 3 theta_(n-1) + 2 theta_n`, constant on the sheet, with index 4, 1, 1, 3
for the clock-bit pairs 00, 01, 10, 11; on differences of checkpoints the
branches 4 and 3 act as `-I` and branch 1 as `-S`, where `S` swaps the two
coordinate pairs (U-NATIVE-PASSIVE-LINEAR-OBSERVATION-HORIZON [T]). Each
recurrent step maps its sheet of 3125 checkpoints bijectively onto the next
one. `audit_native.py`, parts C and D, rechecks this and adds:

- `g_1, g_3, g_4` generate a group of order 100 = 4 linear parts x 25
  translations;
- the linear parts are `I, -I, S, -S`;
- the translations are exactly the plane of the coordinates `(q, r)`.

So on the recurrent sheets a native checkpoint moves by a word in a group of
order 100, and the word is dictated by the Thue-Morse sequence alone. The
selector depends on the checkpoint only in the first steps, where five sheets
merge into one: the map `E_n` from counter zero is exactly 5-to-1 for
`n >= 3` and exactly 2-to-1 on `X_14` for `n >= 1`
(KERNEL-Z6-SYNCHRONIZATION [T], clauses S1 and S2).

A factor therefore has three separable tasks.

```text
CLOCK    make the word of the H3 stride follow two consecutive clock bits
         for the whole horizon
FIBRE    make the stride act through one fixed readout as g_4, g_1 or g_3
         on a whole sheet, uniformly in the data, and composably step after
         step
MERGER   realize the non-injective first steps, where the word must depend
         on the trace of the checkpoint
```

By section 3, CLOCK has no solution on one torus for all time. For a finite
horizon it asks for a prepared copy of the clock bits or for a counter built
inside the field, both of which are resources.

## 5. Residues of the H3 law

Write `O_m = O/lambda^m`. For `m <= 4` this ring has characteristic 5 and 2
is a unit in it, so `O_m = F_5[l]/(l^m)` with `l` the class of `lambda`, and
every element has `m` digits in `F_5`. All statements are about the unchanged
law. `audit_h3.py` rechecks 5.1, 5.2 and 5.5 on random states, against the
executable kernel of `probes/P-H3-THIRD-CELL-1`.

**5.1 Digit maps.** An admitted C pair fixes the half-sum and multiplies the
half-difference by `rho`. An active B branch fixes both centres and sends
`(d, f)` to `(J d, I f)` (branch 1) or `(I d, J f)` (branch 2). For `m <= 4`
both are `O_m`-linear, hence `F_5`-linear and homogeneous on digit vectors.
Modulo `lambda` one has `rho = 1`, `J = 2`, `I = 3`: the C stage is the
identity on every residue, and an active branch multiplies the residues of
`(d, f)` by `(2, 3)` or `(3, 2)`.

**5.2 Invariants modulo `lambda`.** Define the residues `d_0`, `f_0` as
`3 (r0 - r2)` and `3 (CLK - CORR)` modulo `lambda`, and the centre residues
likewise, so that they exist also when a parity test fails. At each site the
two centre residues, the product `d_0 f_0` and the zero pattern of
`(d_0, f_0)` are constant along every trajectory. Nothing is transported
between sites modulo `lambda`. Transport of digit 0 into digit 1 begins at
depth two: modulo `lambda^2` an admitted C pair `(a, b)` keeps both residues
and changes the second digits to `a_1 - (a_0 - b_0)` and `b_1 + (a_0 - b_0)`.

**5.3 Finite order.** For a fixed word one tick acts on the residues modulo
`lambda^m`, `m <= 4`, of the whole torus by one invertible matrix `M_w`.
Every product `M` of such matrices satisfies `M^4 = I` modulo `lambda` and
`M^20 = I` modulo `lambda^m`, for every torus size. *Proof.* Modulo `lambda`,
in the coordinates `(mc, fc, d, f)` of each site, every `M_w` is diagonal
with entries in `{1,2,3,4}`, so `M^4 = I + N` with `N` divisible by
`lambda`, hence `N^m = 0`; in characteristic 5, `(I + N)^5 = I + N^5 = I`.

**5.4 The control is exact, not residual.** A C pair is admitted exactly
when the difference is in `2O`: a condition on the 2-adic side only. A B
branch fires on an exact equality, `h(f) = T h(d)` or `h(d) = T h(f)`. Its
shadow modulo `lambda` is `f_0^2 + d_0^2 = 0`, that is `f_0 = 2 d_0` or
`f_0 = 3 d_0`: nine of the 25 residue pairs. But no residue class decides a
resonance: for a resonant pair `(d, f)`, a modulus `M = 2^a 5^c` with
`4c >= m` (so that `M` lies in `2^a lambda^m O`; `c = 1` serves every
`m <= 4`) and a nonzero `u` in `O`, the element `h(f + kMu) - T h(d) = k (M tr(f conj u) + k M^2
h(u))` vanishes for at most two integers `k`, and likewise for the condition
of the other branch. So every class modulo
`2^a lambda^m` that contains a resonant pair also contains non-resonant
pairs. Residues can forbid a branch; they cannot force one.

**5.5 Digit consumption.** For `k >= 1` the outputs of an admitted C pair
modulo `2^k` are determined by its inputs modulo `2^(k+1)` and not by its
inputs modulo `2^k`. The same holds for an active B branch among inputs on
which the same branch is active; the witness is a perturbation along the
resonant line, `(d, f) -> (d, f) + 2^(k-1) (d_1, f_1)` with `(d_1, f_1)` the
primitive part of `(d, f)`. A refused or inactive step is the identity and
uses no digit. `audit_h3.py` checks the statement for C on random pairs and,
for B, an explicit pair of sites for each `k` up to 8: with `t = 2^(k-1)`
the sites `(mc, fc, d, f) = (0, 0, 1, J)` and `(t, J t, 1 + t, J (1 + t))`
both fire branch 1, agree modulo `2^k` in all four rails, and differ in
their outputs modulo `2^k`.

**5.6 Depth.** The restriction `m <= 4` is needed. The ring `O/lambda^m` has
characteristic `5^ceil(m/4)`: 5 for `m <= 4`, 25 for `5 <= m <= 8`, 125 from
`m = 9`. At `m = 5` an active B branch is not
`F_5`-linear in digit coordinates, while admitted C pairs still are; from
`m = 6` neither is. Products of tick maps still satisfy `P^20 = I` on
`O/lambda^5`, but not in general on `O/lambda^6`. A readout that is additive
on residues gains nothing at depth 5 over depth 4.

## 6. Two subclass obstructions for class L readouts

Let the checkpoint part of the readout be one affine map of the digit vector
`delta(x)` of depth `m <= 4`, the same at every counter:
`psi(x) = A delta(x) + c`. This is the class L of section 0. The counter may
be read in any way.

**Line lemma.** For either clock bit, the selected step
`psi -> g_s(psi)` restricted to a line of `F_5^6` is affine exactly when the
line lies in one selector level. (A line whose direction has trace zero stays
in one level, where the step is one `g_k`. For a line across levels the
affinity conditions form a linear system over `F_5` with no solution;
`audit_native.py`, part E. An exhaustive check over all 9,765,625 such lines
agrees.)

**Theorem 6.1 (common recurrent word).** Suppose a factor with a class L
readout, and two prepared states `x, x'` with the same counter that are read
as two different checkpoints merged by the next native step. Suppose that for
`k` strides both orbits stay in the set where the factor equation is
required, follow the same full-torus residue matrices, and the product of
these matrices over the `k` strides is the identity. Then the factor equation
fails within `k` strides. In particular, if the common sequence of residue
matrices is periodic with period `p`, the equation fails within `20p`
strides, and within `4p` strides when `m = 1`.

*Proof.* Put `v = delta(x) - delta(x')`; then `A v != 0`. After the merging
step both states are read as one checkpoint, and since the counter is common
and `U` is deterministic they are read alike at every later stride. By 5.1
and 5.3 the digit vectors differ by `M_i v` after `i` strides, with `M_i`
the common product, so `A M_i v = 0` for `1 <= i <= k`. If `M_k = I` this
gives `A v = 0`. For a periodic sequence `M_(20p) = (M_p)^20 = I` by 5.3.

The hypothesis that `A` does not depend on the counter is essential: with a
readout matrix that changes from stride to stride the argument fails.

**Theorem 6.2 (saturated common-word piece).** Let `P` be a set of prepared
states at one counter on which one word acts during the stride and whose
digit vectors fill an affine subspace. Then `psi(P)` lies in one selector
level.

*Proof.* On the subspace the stride acts by one linear map `M`, and
`g_s(psi(x)) = A M delta(x) + c`. Every line in the affine subspace
`psi(P)` lifts to a line of digit vectors, along which the right-hand side is
affine in the parameter. So the selected step is affine on every line of
`psi(P)`, and by the line lemma every such line lies in one selector level.

**Corollary.** If no B branch fires on the prepared set during a stride of
`tau <= K` ticks, the admission word is a function of the state modulo
`2^K`. Suppose in addition that the prepared set is closed under adding `2^K`
times any vector supported on the slots that are read, that these changes
keep B inactive and do not alter the counter, and that the readout is onto
all checkpoints at that counter. Then the class of any state under these
changes contains preimages of all selector levels, which contradicts 6.2. So
under these closure hypotheses on the prepared set a class L factor in the
full form needs B to fire. Without them it does not: the playback
construction of section 9 is a class L factor in the full form in which B
never fires. The first version of this note stated the conclusion without the
hypotheses; that was wrong.

Both theorems concern the merging steps and common words across selector
levels. On the recurrent sheets the selector is constant and neither applies.
They are subclass obstructions and close nothing.

## 7. Exact pieces in the unchanged law

All constructions use the unchanged tick on small even tori with exact
integers. Each is a positive piece at its stated scope.

**Equality detector (one tick).** For an integer `a` and `beta` in `O`,
`h(a+beta) = a^2 + a tr(beta) + h(beta)` with `tr(beta) = beta + conj(beta)`.
Put `d = phi (a_0 + rho)` and `f = a + rho` at one site whose rails are odd
against its zero neighbours, so that every C pair touching it is refused.
Since `T h(phi) = 1`, branch 1 fires exactly when
`h(a+rho) = h(a_0+rho)`, and `tr(rho)` is irrational, so exactly when
`a = a_0`. On an 8 by 2 torus with
`a_0 = 5` and `a` from -20 to 20 the branch fires only at `a = 5`, and every
other admission and branch in the field is the same for all 41 data.

**Residue-class detector (one tick, one resonance).** With
`beta = -(c+2) + j + j^2`, whose trace is `-(2c+5)`, and `d = phi (c + beta)`,
the branch fires exactly on the two integers `c` and `c+5`. On the alphabet
`0..9` this tests the class of the datum modulo 5. One resonance fires on at
most two integers, so a class with `r` alphabet members needs `ceil(r/2)`
detectors. No residue class as a whole can decide a resonance (section 5).

**Sum detector (one tick).** Two integer data `4 a_1` and `-4 a_2` in the CLK
and CORR rails of the two neighbours are combined by two admitted C pairs
into `f = (1-rho)(a_1 + a_2 + beta)` at the control site. The branch fires
exactly when `a_1 + a_2 = s_0`, or with the two-root offset exactly when
`a_1 + a_2 = c mod 5` on sums `0..8`. The admissions of that tick and all
branches away from the control site do not depend on the data; the branch at
the control site is the detection itself and does. The firing also changes an
admission at the control site on the following tick. The class and sum
detectors were checked by helper scripts that are not part of this note.

**Data-uniform residue maps.** On a 2 by 2 torus:

- *Negation.* With zero centres and `f = J d` the site fires branch 1 on two
  consecutive ticks with one common word for all five residues of the datum,
  and its four residues are negated.
- *Double transposition.* The same word exchanges `r0` with `r2` and `CLK`
  with `CORR` modulo `lambda` for general centres.
- *Translation by stock.* With the data in the centres and resonant stock in
  the half-differences, the branch fires for all 25 data residues with one
  common word and translates the four residues by a constant fixed by the
  stock.

These are the three ingredients of `g_1`, `g_3`, `g_4` modulo `lambda`. They
are single-step pieces. They are not a factor, and the translation changes
sign on alternate ticks instead of accumulating.

## 8. What was not found

**A renewable gate.** An isolated detector alternates branch 1, branch 2,
branch 1 with period two: the image of a fired branch satisfies the reverse
resonance, so the next tick undoes it. It re-reads the same datum and no new
datum can enter. A detector fed through C uses at least two 2-adic digits of
the data per test, mixes the data with stock, and after one test the data
slots no longer hold the datum in pure form. To test again, a fresh exact copy
of the datum has to be supplied to a control whose offset makes it resonant
again. The C stage provides no fan-out of a value.

This matches the recurring renewal obstacle of the finite H3 records; the
scope of H3-SECOND-WORD-WRITE [C] says that its finite horizon "supplies no
general renewal period". It is a failed search over a small design space,
not a theorem. It concerns gates built on the reciprocal contact. A pair of
the relative contact alone is renewed after five admitted contacts; section
10 uses this.

## 9. Playback: an unrestricted preparation satisfies the factor equation

A review of the first version of this note found that the factor equation, as
it was posed there, can be satisfied for every finite horizon and for the full
form by a preparation that stores the future. The construction was
reconstructed and checked here independently (`audit_playback.py`).

**A delay line.** Put the same values in the rails `r0` and `r2` of one
column and zero in `CLK` and `CORR`. Then `d = f = 0` at every site and B
never fires. Give the rows of the column two alternating classes modulo `2O`,
so that every vertical pair is refused, and one further row (the igniter)
with the class of its neighbour. The exact values can be chosen row by row so
that the single admitted contact moves one row per tick: after an admitted
contact the row nearer to the read row takes the class of its next neighbour,
and the row behind returns to a refused class. With `L` rows between the
igniter and the read row, the contact that reaches the read row is first
admitted at tick `L + 1`, and at no earlier tick does the read row change.
The read row is row 0 or row 1 according to the parity of that tick.

**A pair.** Take two such columns that agree modulo a high power of 2 and
differ only in the residue modulo `lambda` of the row next to the read row.
Their admission words are equal for the whole horizon (5.5), and the
difference of digit 1 of the two read rows is zero before tick `L + 1`, equals
a fixed nonzero multiple of the residue difference at tick `L + 1`, is linear
in that difference, and afterwards follows a fixed sequence that depends only
on `L` and on the layout. Reading the difference of the two read rows is a
fixed linear read of depth two.

**Playback.** Use one pair for each tick `1 <= t <= N` and each of the six
checkpoint coordinates, on disjoint columns, and six static slots whose
residues hold the initial checkpoint. Let the checkpoint readout be the fixed
sum of the static residues and the pair reads. The contributions form a
lower-triangular system in the residue differences: the pair of tick `t`
contributes nothing before `t` and a free digit at `t`. So the residue
differences can be chosen successively, and the readout plays back any
prescribed sequence `y_0, ..., y_N` in `F_5^6`. A counter is read from the
state in the same way, as `d` further read coordinates that play back the
base-5 digits of the tick, with `5^d > N` (two digits in the audited case
`N = 5`).

**Consequence.** For each checkpoint `psi` let the prescribed sequence be the
checkpoints of `U^k(0, psi)`. Then the prepared set `{x(psi)}`, the unchanged
tick with stride one and the fixed class L readout of depth two satisfy
`Pi(H^k x(psi)) = U^k(0, psi)` for `0 <= k <= N` and all 15625 checkpoints,
merging included. The readout is fixed, does not depend on the data or on the
counter, and B never fires. Everything is in the preparation: the state
`x(psi)` stores the future checkpoints of `psi`. The same procedure plays back
any other sequence, so the construction says nothing about `U`.

`audit_playback.py` checks the delay lines for ticks 1 to 25 and the complete
construction for `N = 5`: complete fields of 82 by 10 sites with 88 read
slots, simulated directly for 20 checkpoints that include a merging pair, and
all 15625 checkpoints through the measured response matrix. In this layout,
with `d` counter digits, the torus is `2 (6 + d) N + 2` columns wide and
about `N + 5` rows high: `16 N + 2` columns for the two digits of the audited
case, and 452 columns at `N = 25`, which needs three digits. The stored
digits sit in high 2-adic digits, so the complete account grows
exponentially with the horizon, roughly like `4^N` for each pair of columns;
no exact growth rate and no optimisation is claimed.

This does not contradict section 6. In Theorem 6.1 the common residue
matrices must have a product that returns to the identity within the horizon;
here the word changes from tick to tick and the product does not return. In
Theorem 6.2 the digit vectors of a common-word piece must fill an affine
subspace; here the whole prepared set is one common-word piece, but its digit
vectors are the graph of the map that sends a checkpoint to its future, which
is not affine. The corollary needs a prepared set closed under changes of
high 2-adic digits; this one is not.

So the factor equation alone, with a free preparation, is not the question.

**A window that grows with the horizon.** Restricting the input to a window
is not enough if the window may grow. On the recurrent sheets
`psi_k = W_k psi_0 + t_k` with `W_k` in `{I, -I, S, -S}` and `t_k` fixed by
the clock. Take, for each coordinate `j` and each tick `t`, a pair whose two
columns differ by the residue `psi_j`, and for each tick one pair that
differs by 1. The prepared state then depends on the input only at
`6 N + 6` window sites, in both matter rails, each holding one coordinate;
the timing is common to all inputs. The window value is a base that depends
on the site plus a multiple of `2^(N+8)` fixed by the coordinate. This is a
weaker encoding than one fixed alphabet, and it changes with the horizon. A fixed readout with matrix coefficients `alpha_t` and vectors
`beta_t`, chosen successively from `W_k` and `t_k`, reproduces
`U^k(3, psi)` on the whole reachable sheet. `audit_playback.py`, part D,
checks this for `N = 4`: all 3125 checkpoints through the response matrix
and 12 complete fields of 74 by 10 sites simulated directly. Here the
schedule of the clock is stored in the coefficients of the readout, and the
input is used once per copy. Nothing is transformed step after step.

So the question needs a checkpoint register of fixed size: the input enters
the register once, and the readout reads the same register at every tick and
for every horizon.

## 10. A register of fixed size with a compiled schedule

A second review gave a construction that meets the stricter demand of a fixed
register for the recurrent form. It was rebuilt here from its description
and checked (`audit_register.py`). It is a candidate positive result of a
permissive question, not an answer to the question of section 12.

**The pair that can be used again.** An admitted contact fixes the centre of
a pair and multiplies its difference by `rho`. Five admitted contacts of the
same pair return both values exactly, because `rho^5 = 1`. In one column
with equal matter rails and zero radiation rails take rows 0 and 1 as the
inner pair. Row 0 holds the input symbol `e(u) = 16 j^(-u)`; row 1 is the
port. The inner pair meets on even ticks, the port meets its other neighbour
on odd ticks, and the neighbour of row 0 on the other side always refuses.
In each block of ten ticks the port is either written so that the next five
inner meetings are admitted, or so that all five are refused. After the
fifth admitted meeting the inner pair has its original two values, so the
port can be written again and nothing that depends on the input has left
the pair.

**The schedule is in the preparation.** The values the port must take, tick
by tick, are prescribed from the program bits `b_1, ..., b_N`. Given the
values of one row before and after each of its meetings with the next row,
the values of the next row follow from the inverse of an admitted contact,
`v = a + 2 (w - a)/D` and `v' = a + v - w` with `D = 1 - rho`, a unit at 2.
Repeating this outwards, row after row, gives the initial values of the
whole column modulo `2^(T+2)`, `T = 10 N`; a difference divisible by that
power keeps every parity test of the horizon unchanged. Multiples of
`2^(T+2)` then set every residue of the column to 1 and the second digit of
the port to a chosen `r`. The column is common to all inputs. Its initial
values encode the whole program.

**The gate.** All residues being 1, an admitted contact leaves the second
digits unchanged as well. The symbol `e(u)` has residue 1, second digit `u`
and the same `q` and `h` for every `u`. At the sampled meeting the third
digit of row 0 gains `r - u`. Subtracting the third digit of an idle column
with the same input gives the gate output `b_k (r - u)` at tick `10 k`.

**Compiling a sheet.** On a reachable sheet `psi_k = W_k psi_0 + t_k`, with
`W_k` and `t_k` fixed by the clock (section 4). For each output coordinate
`i` and input coordinate `j`, three gates with `r = 0` and weights 1, 2, 4
are switched by the binary digits of the entry `(I - W_k)_(ij)`; together
with the static read of `psi_i` they give `(W_k psi)_i`. For each
translation coordinate three pairs of gates with `r = 1` and `r = 0` are
switched by the binary digits of `(t_k)_i`. That is 144 gate columns and six
idle reference columns: a register of 300 slots, row 0 in both matter rails
of 150 columns, at the same places and with the same read weights for every
horizon. A further column carries an impulse `2^T` whose support spreads by
one row per tick; its radius, read from the state, gives the counter.

**What is checked.** `audit_register.py` checks the return after five
contacts; the gate for five programs, both port digits and all five symbols
(110 strobes), with the same admission word for all inputs, B never firing,
conserved accounts and equal initial `Qh` and `Q`; and the compiled sheet for
`(n_0, N) = (3, 3)` and `(8, 3)`: all 3125 checkpoints through measured gate
responses and two complete fields of 152 by 68 sites simulated directly,
with the counter read from the state. The proof for every horizon is the
argument above; the audit covers short horizons.

**What the construction is.** At every sample the dynamics switches stored
copies of the input on or off, and each pair returns to its initial values
after its block (for the last block the return lies beyond the last sample),
so the register is renewed inside the law. But no step uses
the result of the step before. The program holds, for each sample, the bits
of the composed map `W_k`, `t_k`, computed outside the law from the clock up
to the horizon and stored in the initial values of the common columns. No
register slot ever holds a native checkpoint; the checkpoint exists only as
the weighted sum formed by the readout. This is bookkeeping multiplexed in
time: the schedule has moved from the coefficients of the readout (section
9) into the common preparation. The same construction realizes any
prescribed sequence of affine maps of the six coordinates. The complete
account grows exponentially with the horizon.

**Two statements that delimit it.**

- *Depth two with exactly equal Q.* Assume C alone, one word for all inputs
  through the stride, an input alphabet applied coordinate by coordinate, a
  fixed affine read of depth two, and exactly the same initial `Q` on the
  whole sheet. Then the alphabet has constant `q`; since `q(v)` is twice the
  square of the residue of `v` modulo 5, two different symbols share a
  residue. Two inputs that exchange these symbols in the last two coordinates
  then agree modulo `lambda` at every site, their differences stay unchanged
  modulo `lambda^2` under a common word, and a fixed read of depth two keeps
  their initial difference. Every recurrent native step negates that
  difference. So depth two cannot suffice under these assumptions, and the
  read of three digits above is the first possible depth. The statement says
  nothing about an active B, about words that depend on the input, or about
  an account that is only bounded.
- *Merging.* For a common word through the first stride, any depth up to
  four and an input alphabet applied coordinate by coordinate, every output
  coordinate of a class L read is a constant plus a sum of six functions of
  single coordinates. At counter zero the first output coordinate of the
  native step at the inputs `0, e_1, e_2, e_1 + e_2` is `0, 0, 0, 2`, with
  mixed difference 2. So these four inputs cannot all follow one word through
  the first stride. A solution of the full form needs contacts, or B
  branches, that depend on the input.

`audit_register.py`, part D, checks the finite facts used by both
statements.

## 11. A computing reader, and a tape whose addresses carry the schedule

The reviews of revision 4 gave two further constructions. They were rebuilt
here and checked (`audit_reader.py`). Like sections 9 and 10 they answer
permissive versions of the question, and they show what its statement must
not admit.

**A computing reader.** Let the readout be an arbitrary exact function of the
register. Then the field only has to keep the input and to mark time. Take a
torus of 12 columns and `4N + 6` rows with matching bit 0 at the start, equal
matter rails and zero radiation rails in every column, and stride 2. Then B
never fires and the columns do not interact. The alphabet is `e(u) = j^u`.

- Six *static* columns hold `e(psi_i)` in row 0 and zero elsewhere. A unit
  next to zero is always refused, so these slots never change.
- Five *clock* columns, one for each `v` in `F_5`, hold in rows `2i` and
  `2i + 1` the values `A_i = a + 2 i^2` and `B_i = a + 2 (i + I)^2`, with
  `a = e(v)` and `-N-1 <= i <= N+1`. An admitted contact maps a pair `(x, y)`
  to `(c x + s y, s x + c y)` with `c = J/2` and `s = D/2`, `D = 1 - rho`.
  Inserting the two profiles and `J I = 1` shows that on the line every
  tested difference is even and that two ticks add exactly `D I` to every
  row. On the torus the seam lies outside the backward cone of row 0 up to
  tick `2N`, so row 0 holds `a + k D I` at tick `2k`, and `D I` is not zero.
- At the start, row 0 of all five clock columns is overwritten by
  `e(psi_1)`. In the column with `v = psi_1` this changes nothing.
- The twelfth column is zero.

The register is row 0 of the eleven non-empty columns in both matter rails:
22 slots at the same places for every horizon, with twelve copies of the
first coordinate and two of each other. Nothing else in the prepared state
depends on the input. One fixed reader decodes `psi` from the static slots,
selects a clock slot by `psi_1`, obtains `k` from its exact value and returns
`(k, U^k(0, psi))`. It uses neither the horizon nor the index of the stride.
The factor equation then holds for all 15625 checkpoints at counter zero,
merging included, for every finite horizon. The initial `Q` and `Qh` are
exactly the same for all inputs, because the symbols are units with `h = 1`;
`Qm` is not. The values of the common preparation grow like `N^2` and the
account like `N^5`.

`audit_reader.py` checks the identity on the line; the clock and static
columns under the complete tick for `N = 1, 2, 3, 5, 8, 12`; 36 complete
fields simulated directly, with the merging inputs `0, e_1, e_2, e_1 + e_2`
among them; all 15625 inputs for `N = 1, 2, 3` through columns that are
shown not to interact; and the accounts. The statement for every horizon
rests on the identity and the cone argument.

What the construction is. The field computes nothing native: the same field
serves any other rule in place of `U`, because the rule sits in the reader.
It is not a solution in class L. Every register slot depends on one input
coordinate at all times, so a class L read is a sum of functions of single
coordinates, and by the merging statement of section 10 no such sum gives
the first native step. A read of bounded depth also sees `k` only modulo a
power of 5 fixed by the depth, because `D I` is divisible by `lambda`. The
two reviews used different time stamps; the one audited here is the simpler.

**A tape whose addresses carry the schedule.** The three conditions of
section 12 on a prepared tape concern its values, its nesting in the horizon
and its locality in the clock bits. Fix the starting counter 3 and six
affinely independent checkpoints of its sheet. The images of the six fix an
affine map of the sheet, and under all words of the two controls they take 20
tables of images. Number the tables once. Let the tape cell of clock bit `i`
sit in column `i`, in the row whose number is the table after `i + 1` steps
of the clock from counter 3. Write the symbol 1 or 2 for the bit and zero
everywhere else. Then every value lies in a set of three; lengthening the
horizon adds one cell and changes no other; and for another starting counter
the same cells are used and exactly those change whose bits change. All
three conditions hold (`audit_reader.py`, part E, for horizons up to 64 and
starting counters 3 to 59). Yet the rows of the cells spell out the composed
maps `W_k, t_k` of section 4 for the declared counter: the schedule has moved
into the geometry.

No dynamics is given here that would bring those maps from the addresses
into a register, and the demand for a mechanism that does not depend on the
bits excludes such a placement by its meaning. The point is narrower: the
three conditions do not detect it. A definition of the tape has to fix its
geometry before any clock is looked at.

**Agreement on one clock word is not a test of use.** For a finite list of
horizons, the compiled program of section 10 for the longest of them, kept
unchanged for the shorter ones, next to a literal tape in columns that
nothing reads, agrees with the native checkpoints in every listed test at
one starting counter, and would do so with the tape removed. The ban on
stored programs excludes it; a finite test of appearance does not.

Two native facts show what a test of response can use (`audit_reader.py`,
part F). Counters 3 and 8 have the same sheet and the same previous clock
bit but different current bits, and the checkpoint `(1,0,0,0,0,0)` must go
to `(0,0,4,0,0,0)` at counter 3 and to `(1,1,3,4,1,1)` at counter 8; a field
that ignores its tape cannot do both. Counters 3 and 5 have the same sheet
and the same two clock bits, so at horizon 1 a preparation that may differ
only in the cells of changed bits is the same for both, and one reader of
absolute time cannot return both counters from it. A statement over several
starting counters therefore has to say where the absolute counter comes
from, or has to read elapsed time. A statement with one declared counter has
no such conflict.

## 12. What remains, named exactly

Five permissive versions of the question are now decided and do not decide
the question: a whole forward orbit on one torus (no, section 3); a free
preparation (yes, by playback, section 9); a window and a read that grow
with the horizon (yes for the recurrent form, by bookkeeping, section 9); a
fixed register with a compiled schedule of contacts (yes for the recurrent
form, section 10); an unrestricted exact readout (yes for the full form, by
a computing reader, section 11). In each positive case something outside
the field law did the work: the preparation stored the answer, the readout
stored the schedule, the preparation stored the compiled program, or the
readout did the computation. In none of them does a step of the field use
the result of the step before.

The setting that survives:

- A *checkpoint register* is a declared finite set of slots, the same for
  every horizon. At the start each register slot holds the value `e(psi_i)`
  of one checkpoint coordinate under one fixed alphabet `e: F_5 -> O`.
- Everything else in the prepared state is common to all inputs.
- The checkpoint readout is one fixed map of the content of the register,
  the same at every tick and for every horizon, in a class that cannot do
  the computation itself; this note works with class L. The counter is read
  from the state.

The open targets, in the order in which they would be attacked:

```text
TAPE     recurrent form with a literal tape: the common preparation holds
         the clock bits theta_(n_0), ..., theta_(n_0+N-1), one of two fixed
         symbol patterns per bit in declared tape cells, and otherwise a
         mechanism that does not depend on the bits or on the horizon; the
         field law must derive the contacts, and compose the maps, from the
         tape while it runs
SEED     recurrent form with the clock generated from a bounded seed
MERGER   full form at counter zero under the coordinate-wise register
         alphabet: contacts or branches that depend on the input
WIDER    readouts of 2-adic data or branch flags; depth m > 4; infinite
         hosts
```

A readout of exact values is not among the targets: it can decode the input
and a time stamp from the register and apply the update itself (section 11).

Three conditions on a prepared field are necessary for a literal tape.
Every value of the common preparation comes from a finite set fixed
independently of the horizon; for one starting counter the fields for two
horizons agree outside the added tape cells; and a change of the starting
counter changes only the cells whose clock bits change. The compiled
schedule of section 10 fails all three: its largest coefficients have 15, 25
and 35 binary digits for `N = 1, 2, 3`, and lengthening the horizon changes
almost every value of the common columns.

The three conditions are not sufficient. They constrain the preparation, not
what the law does with it. The positions of the tape cells can themselves
carry a schedule computed from the clock while all three hold, and agreement
on one prescribed clock word does not show that the written bits are used
(section 11).
A definition of the tape therefore also has to fix in advance where its
cells lie, how tori of different sizes are compared and what the background
is, and it needs a test of response on different clock words. These
definitions are left to the owner.

Before a formal gate is attached to any of them, three things have to be
fixed in advance: the number of copies of a coordinate in the register, the
depth of the read, and the definition of the resource (an exactly equal
account for all inputs, or only a common bound). Section 10 shows that these
choices matter. Under its hypotheses (the relative contact alone, one word
for all inputs, an alphabet applied coordinate by coordinate, a fixed affine
read and exactly the same initial `Q`) depth two cannot suffice, and the
audited construction reads three digits. The account also has to be named:
in that construction `Q` and `Qh` are the same for all inputs, while `Qm`,
which is linear in the symbols, is not.

The readout class matters as much as the register. A class wide enough to
decode the input and the tick from the exact content of the register would
let the readout do the computation. Class L cannot: it sees finitely many
digits through one affine map. The class therefore belongs in the judged
condition itself, not among the choices that remain after it.

What the earlier sections contribute to these targets: the detectors of
section 7 are what MERGER would be built from; the pair of section 10 shows
that renewal is possible for the relative contact, by returning after five
admitted contacts, which answers the obstacle of section 8 for C but not for
the reciprocal contact; the two theorems of section 6 apply whenever their
hypotheses hold.

Falsifiers of this note: a registered claim that owns the bridge; an error in
a cited registered statement as used here; a counterexample to Theorem 3.1 or
3.2, to a statement of section 5, or to one of the two subclass theorems of
section 6; a detector of section 7 or a construction of section 9, 10 or 11
failing on its stated range. A renewable gate for the reciprocal contact
inside the stated design space would not falsify section 8, it would replace
it.

## 13. Reproduction

```sh
python3 -B notes/C-H3-NATIVE-U-FACTOR-N/audit_native.py
python3 -B notes/C-H3-NATIVE-U-FACTOR-N/audit_h3.py
python3 -B notes/C-H3-NATIVE-U-FACTOR-N/audit_playback.py
python3 -B notes/C-H3-NATIVE-U-FACTOR-N/audit_register.py
python3 -B notes/C-H3-NATIVE-U-FACTOR-N/audit_reader.py
```

All five use the Python standard library and exact integers, print PASS or
FAIL lines and exit with the number of failures. `audit_playback.py` covers
section 9, including the windowed recurrent form. `audit_register.py` covers
section 10 and takes about half a minute. `audit_reader.py` covers section
11. `audit_native.py` covers sections
2 to 4 and the line lemma of section 6. `audit_h3.py` re-implements the H3
tick from the Canon text, compares it with the executable kernel of
`probes/P-H3-THIRD-CELL-1`, and covers 5.1, 5.2, 5.5, the equality detector
and the three residue maps of section 7. The class and sum detectors of
section 7 and the matrix statement 5.3 were checked by helper scripts that
are not part of this note; 5.3 has the proof given above.
