# H3-NATIVE-U-FACTOR owner proposal (NON-CANONICAL)

```text
STATUS:            PROPOSAL / NOT OWNER-ADOPTED
AUTHORITY:         NOT CANON
SCOPE:             proposed Canon patch for a later sealed public fold;
                   one new open obligation at L1 with its gate, program
                   row and dependency edges
FORMAL RUN:        NONE
CANON CHANGE:      NONE
REGISTRY CHANGE:   NONE
DEPENDENCY CHANGE: NONE
GATE CHANGE:       NONE
PUBLIC BASE:       Public Canon v119
PUBLIC CANON TAG:  canon-v119
CONTENT COMMIT:    d54944337246a2360d710a6fb238ef98bc3e89c5
CANON SHA-256:     3e88ebe52bafbcb521285dbe8ce907ee3324975c1563791575d7aa5d89b77b3d
CANON BYTES:       1668531
PUBLIC MAIN BASE:  aec3b579fe6ec3c77d44a555bc2f773017ded43f
COMPANION NOTE:    notes/C-H3-NATIVE-U-FACTOR-N/README.md
```

Author: A. M. Thorn <thorn@twistj.com>. SPDX-License-Identifier: Apache-2.0.

This file proposes text. It adopts nothing. Every identifier, class and
wording below is a suggestion for the owner; section 6 lists the decisions
that only the owner can take. Until a sealed public fold applies a patch,
the Canon has no owner for this question and no status moves.

## 1. Why an owner is proposed

Public Canon v119 has two families of exact integer dynamics at L1 that are
not joined by any map carrying the dynamics.

- The autonomous native update `U` on `Omega = N_0 x F_5^6`
  (DEF-AUTONOMOUS-STATE, ODOMETER-INTERNALIZED [D]).
- The complete integer H3 law on an even torus, stated inside
  H3-FUNDED-LONGWAVE-SECTOR [T] (canon/CANON.md 18578-18613): relative
  contact on alternating matchings, reciprocal contact at every site, flip
  of the matching bit.

The Canon is explicit that neither supplied contact is an implementation of
native `U` (canon/CANON.md 14712-14713 for the relative contact; the
registry scope of RECIPROCAL-J-FUNDED-INTEGRAL-CONTACT says its primitive is
"supplied, not derived from native U"). Inside the H3 subsection the word
"native" means the H3 law itself, and `U` is not mentioned. No registered
claim, gate or frontier entry owns or names the question whether the two
dynamics are related. The only registered factor onto native checkpoints is
COHERENT-W-LOCAL-NATIVE-NETWORK [T], whose source is the coherent contact
walk and whose target is the network `U_net`, not `U`.

For bridges between constructions that share only the ring and the account,
the Canon states its standard once, for two H3 constructions
(canon/CANON.md 18716): "A proved intertwiner, output equality or controlled
error estimate on one common declared domain is needed for such a bridge."
The proposal applies the same standard to H3 and `U`.

A merged NON-CANONICAL note, `notes/C-J-TWO-PATH-NATIVE-BOUNDARY-N`, treats
the opposite direction: one two-path contact operation realized inside the
linear representation of actual `U`, on one sheet and a fixed counter window,
conditional on a supplied coherent code, source and readout. It contains no
map from integer contact or H3 states to native checkpoints.

## 2. The direction is forced and the single-torus case is already decided

Three registered facts shape the question before any new work.

1. **Only H3 onto U is possible.** The native evolution is not injective:
   the map `E_n` from counter zero is exactly 5-to-1 for `n >= 3` and exactly
   2-to-1 on `X_14` for `n >= 1` (KERNEL-Z6-SYNCHRONIZATION [T], clauses S1
   and S2); one selected step has an image of 6250 or 9375 of the 15625
   checkpoints. Every complete H3 tick is a bijection (canon/CANON.md 18599).
   So `U` does not embed in H3; only a factor of H3 onto `U` can exist.
2. **No single torus carries a whole forward orbit.** On a fixed finite
   torus a fixed `Q` shell is finite and every complete H3 trajectory is
   periodic (canon/CANON.md 18611). KERNEL-Z6-SYNCHRONIZATION S4 states that
   no finite set `Y`, self-map `H` and map `pi` reproduce an origin-zero
   checkpoint sequence for all `n`. Taking `Y` to be the shell, `H` a fixed
   power of the tick and `pi` any fixed readout gives: no fixed readout of
   any kind follows an origin-zero native checkpoint sequence for all time
   on one torus. The combination is a two-line corollary of two registered
   statements; the Canon does not state it.
3. **On the recurrent sheets the selector no longer depends on the
   checkpoint.** At every counter `n >= 3` the reachable sheet has trace
   `4 - 3 theta_(n-1)`, the selector is constant on it, and its index is
   4, 1, 1, 3 for the clock-bit pairs 00, 01, 10, 11; on differences the
   three branches act as `-I`, `-S`, `-S`, `-I` respectively, `S` the swap
   of the two coordinate pairs (U-NATIVE-PASSIVE-LINEAR-OBSERVATION-HORIZON
   [T]). The head-dependent choice of generator is confined to the first
   steps, where sheets merge.

The companion note adds audited detail: from every checkpoint and every
starting counter the trace enters `{1,4}` within nine steps; `g_1`, `g_3`
and `g_4` generate a group of order 100 whose translations are the plane of
the last two coordinates. On the recurrent sheets a native checkpoint
therefore moves by a Thue-Morse driven word in a group of order 100.

Consequently the question separates into three parts with different
character:

```text
CLOCK    carry the Thue-Morse control theta inside H3 over the horizon
FIBRE    realize three affine bijections of a sheet through one fixed
         readout, uniformly in the data and composably over the horizon
MERGER   realize the non-injective first steps (5-to-1, 2-to-1)
```

An owner that asks for a whole forward orbit on one torus would already be
closed negatively by item 2. A meaningful owner must freeze a finite horizon
with a host family and declared resources.

## 3. Proposed registry row

```text
claim_id       H3-NATIVE-U-FACTOR
status         O
canon_section  2. Time, space, and the decoder
evidence       inline
```

Scope (one registry cell):

> at L1 decide whether the unchanged integer H3 law of
> H3-FUNDED-LONGWAVE-SECTOR carries the unchanged autonomous update U of
> DEF-AUTONOMOUS-STATE as a clock-tagged factor on a host family frozen in
> advance: for every horizon N one even torus, one prepared set D_N of
> complete H3 states including the matching bit, one fixed stride tau and one
> fixed readout Pi_N to Omega in a readout class fixed before any search,
> with Pi_N(H^(tau k) x)=U^k(Pi_N x) for every x in D_N and 0<=k<=N, with
> Pi_N(D_N) equal to one complete declared set of native states (a whole
> reachable sheet at a declared counter n_0>=3, or all checkpoints at counter
> zero including the merging first steps), and with torus size, complete
> account, stock and every prepared copy of clock bits declared as resource
> functions of N; no external word, program, slot permutation,
> re-preparation or time-dependent control acts within the horizon; a
> supplied clock tape is a counted preparation, not a derivation of the
> native clock; the whole-forward-orbit case on one torus is excluded by
> KERNEL-Z6-SYNCHRONIZATION with finite-shell periodicity and does not decide
> this owner; common ring, residue field, account names or symbols supply no
> factor

Falsifier (one registry cell):

> positive closure requires one explicit host family, preparation, stride and
> readout in the frozen class with an exact proof or complete certificate of
> the factor equation on every prepared state for every horizon, and the
> declared resource functions; negative closure requires a proof over the
> complete independently frozen class that at some horizon no admissible
> preparation and readout exist; a missing interface, failed search, subclass
> no-go, a witness at finitely many horizons, or a readout or image selected
> after matching is STOP, not closure

## 4. Proposed ledger rows

```text
GATES.tsv
  gate_id             GATE-L1-H3-NATIVE-U-FACTOR
  owner_item_id       H3-NATIVE-U-FACTOR
  from_layer          L1
  to_layer            L1
  gate_kind           OPEN_DECISION
  decision_condition  the falsifier cell above, verbatim

NORMATIVE.tsv
  H3-NATIVE-U-FACTOR  OBLIGATION  H3-NATIVE-U-FACTOR  O  L1
  GATE-L1-H3-NATIVE-U-FACTOR  canon/CANON.md::H3-NATIVE-U-FACTOR

FRONTIER_PROGRAMS.tsv
  H3-NATIVE-U-FACTOR  DECODER_CORE  FOLLOWUP  STOP  FORMAL
```

The gate kind follows POLICY.md section 4: a decision that stays inside one
concrete layer may use `OPEN_DECISION` with equal endpoints and an open
owner at that layer. The only existing gate of this kind is
`GATE-L1-QUADRATIC-MEMORY-NATIVE`. `canon/FRONTIER.md` and
`canon/STATUS_COUNTS.tsv` are generated and would follow from the fold.

Proposed dependency edges:

| relation | depends_on | basis |
|---|---|---|
| REQUIRES | DEF-AUTONOMOUS-STATE | the target is the declared autonomous update U on Omega with its internal Thue-Morse counter |
| REQUIRES | H3-FUNDED-LONGWAVE-SECTOR | the complete H3 law, its accounts and the finite-shell periodicity are stated in its subsection |
| REQUIRES | COMPLETE-STATE-OBSERVATION-CONTRACT | a factor is a descended transition: equal readout states must have equal readout successors |
| BOUNDED_BY | KERNEL-Z6-SYNCHRONIZATION | sheet table, merging multiplicities, and no finite realization of an origin-zero checkpoint sequence; with finite-shell periodicity this excludes whole forward orbits on one torus and leaves finite horizons open |
| BOUNDED_BY | U-NATIVE-PASSIVE-LINEAR-OBSERVATION-HORIZON | on a reachable sheet the selector depends on two clock bits only and acts on differences as -I or -S; this leaves the construction of the factor open |
| BOUNDED_BY | U-COUNTER-SEPARABLE-QUOTIENT | the U-invariant quotient and the sign-alternating coordinate must pull back to invariants of the stride on the prepared set; a necessary condition only |
| BOUNDED_BY | U-NATIVE-INVARIANT-AND-NOWRITE | on X_14 images the registered invariant alternates under the stride; a necessary condition only |

Registered results that must not be cited as bounds, because their alphabet
is a supplied program of contacts and whole-slot permutations and each
disclaims native-U realization: the RELATIVE-CONTACT-* rows and the
RECIPROCAL-J-* rows. Their pair formulas are the two stages of the H3 tick,
but the residue-histogram arguments of the supplied-word rows do not survive
the reciprocal stage (canon/CANON.md 15158-15160).

## 5. Proposed Canon subsection

```text
### H3-NATIVE-U-FACTOR [O]

At L1, find or exclude a clock-tagged factor of the unchanged integer H3
law of H3-FUNDED-LONGWAVE-SECTOR onto the unchanged autonomous update U of
DEF-AUTONOMOUS-STATE. The native evolution from counter zero is not
injective (KERNEL-Z6-SYNCHRONIZATION), whereas a complete H3 tick is a
bijection, so only this direction can exist. The complete contract must
specify:

1. The host family. For every horizon N>=1 one even torus and one set D_N
   of complete H3 states including the matching bit. Torus size, complete
   account Q, stock and every prepared copy of clock bits are resource
   functions of N declared before any search.
2. The law. The unchanged tick H and one fixed stride tau>=1. No external
   word, program, slot permutation, re-preparation or time-dependent control
   acts within the horizon.
3. The readout. One fixed map Pi_N from complete H3 states to Omega in a
   class frozen independently of successful matching. The class states which
   coordinates and which residues or exact values are read and how the
   counter is read. The checkpoint part does not depend on the counter. A
   readout chosen per data value or after inspection of trajectories is not
   admitted.
4. The factor equation Pi_N(H^(tau k) x)=U^k(Pi_N x) for every x in D_N and
   0<=k<=N, with Pi_N(D_N) one complete declared set: either a whole
   reachable sheet {n_0} x X_(q_(n_0)) at a declared counter n_0>=3
   (recurrent form), or {0} x F_5^6 (full form, including the merging
   steps).
5. Counted resources. A prepared tape of clock bits is a preparation whose
   cost belongs to item 1; it is not a derivation of the native clock.
   Extra clock, program or archive coordinates count as resources.

The gate is OPEN_DECISION from L1 to L1. Positive closure requires one
explicit family satisfying every item for every N, with an exact proof or
complete certificate and the declared resource functions. Negative closure
requires a proof covering the complete independently frozen class at some
horizon. An absent interface, failed search, subclass obstruction, a witness
at finitely many horizons, or a readout or image selected after matching
leaves this owner at STOP. No physical apparatus, occurrence law or
cross-layer obligation closes here.

By KERNEL-Z6-SYNCHRONIZATION S4 and the finite-shell periodicity of the
complete H3 law, no fixed readout follows an origin-zero checkpoint sequence
for all n on one torus. Hence no single prepared state serves every horizon.

By U-NATIVE-PASSIVE-LINEAR-OBSERVATION-HORIZON, in the recurrent form the
stride must act through the readout as one of three affine bijections of
the sheet, chosen by two consecutive clock bits and not by the checkpoint.
The checkpoint-dependent selector occurs only in the full form.

By U-COUNTER-SEPARABLE-QUOTIENT and U-NATIVE-INVARIANT-AND-NOWRITE the
registered native invariants pull back to invariants of the stride on D_N.

No native source or preparer of D_N, detector, occurrence law, unit
calibration or identification of H3 accounts with accounts of U is
supplied. The supplied-program contact rows are a different alphabet and
close nothing here.
```

## 6. Decisions left to the owner

1. **Whether to open the owner at all**, and under which identifier.
2. **Which form to require.** The recurrent form isolates CLOCK and FIBRE
   and avoids the checkpoint-dependent selector. The full form adds MERGER.
   They can be one owner with two clauses or two owners.
3. **The readout class.** The companion note works with readouts whose
   checkpoint part is `F_5`-affine in finitely many `lambda`-adic digits of
   depth at most four of finitely many slots and does not depend on the
   counter. One of its two subclass obstructions fails for a checkpoint
   readout that changes with the counter, so the class must say whether that
   is admitted. A wider class admits exact values, 2-adic data or branch
   flags and must say so in advance.
4. **How the counter is read.** Either from a declared clock register of the
   host, or only as the tag of the horizon step. The second is weaker.
5. **Whether a supplied clock tape is admitted** as a counted preparation,
   or whether the host must generate the clock bits from a bounded seed.
6. **Whether the stride may depend on N**, and whether an infinite even
   lattice is in scope. The Canon defines the H3 law on tori only; an
   infinite host would need its own definition first.

## 7. What this proposal does not do

It does not claim that a factor exists or that none exists. It does not
identify H3 accounts, residues or symbols with native ones. It selects no
physical reading, source, detector or occurrence law. It changes no Canon
file. The companion note records exact subclass obstructions and exact
positive pieces; each is a restricted result and none decides the proposed
owner.
