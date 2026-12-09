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

**Revision 2.** The first version asked for a factor equation and left the
preparation free. A review showed that a prepared state can then store the
whole future of its checkpoint, and the equation is satisfied without any
computation (companion note, section 9). The contract below therefore
restricts the preparation: input data may enter only through a declared
input window, and everything else is common to all inputs. The statement
that only a factor of H3 onto `U` can exist is also corrected.

**Revision 3.** A window that may grow with the horizon is not enough: the
recurrent form is then satisfied by linear bookkeeping, with the schedule
stored in the coefficients of the fixed readout (companion note, section 9,
last part). The contract now reads the checkpoint from a register of fixed
size.

**Revision 4.** A second review gave a positive construction for the
recurrent form on a register of fixed size, when the common preparation may
contain a precomputed schedule of contacts (companion note, section 10). The
proposal therefore separates what is a candidate positive result from what
is open, and asks, for the recurrent form, that the common preparation hold
only a literal tape of clock bits and a mechanism that does not depend on
them. The wording of negative closure and of the pulled-back native
invariants is corrected.

**Revision 5.** Two further reviews of revision 4 found errors, corrected
here: the source and the uniqueness of the registered factor named in
section 1; the two dependency edges for the native sign laws, which confused
an oriented value with its sign class; and the sentence of section 5 that
let the native step act on the register instead of on the read checkpoint.
They also showed that the judged condition has to exclude a readout that
computes the update itself, and that the three conditions offered for a
literal tape are necessary only. The text now says so; the definitions
involved are added to the decisions of section 6.

**Revision 6.** The two constructions behind those last two points are now
in the companion note with an exact audit (section 11): a reader of exact
values that computes the update itself, and a tape whose cells hold only
literal clock bits while their positions carry the composed maps. The
unrestricted exact readout is therefore listed here as a fifth decided
version of the question.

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
dynamics are related. The registered factors from a contact model onto
native checkpoints are COHERENT-W-LOCAL-NATIVE-NETWORK [T] and its
retained-phase realization COHERENT-W-PHASE-RETAINED-LOCAL-FACTOR [T]. Their
source is a clock-tagged cover of the coherent contact walk (clock, static
labels, and integer amplitudes to which the raw operator is applied every
third tick), and their target is the network `U_net`, not `U`.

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

## 2. What is already decided, and why the preparation must be restricted

Four facts shape the question before any new work.

1. **Embedding is excluded only where checkpoints merge.** The native
   evolution from counter zero is not injective: the map `E_n` is exactly
   5-to-1 for `n >= 3` and exactly 2-to-1 on `X_14` for `n >= 1`
   (KERNEL-Z6-SYNCHRONIZATION [T], clauses S1 and S2). Every complete H3 tick
   is a bijection (canon/CANON.md 18599). So on a domain that contains merging
   checkpoints no injective intertwiner from `U` into H3 exists. On the
   recurrent sheets the native step is injective and this argument gives
   nothing. In the other direction `U` factors trivially onto periodic H3
   orbits (for example onto the zero field, whose only motion is the matching
   bit); such factors carry at most invariants of `U` and the counter modulo
   the period. The proposal concerns a factor of H3 onto `U`.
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
   branches act as `-I`, `-S`, `-S`, `-I` respectively, `S` the swap of the
   two coordinate pairs (U-NATIVE-PASSIVE-LINEAR-OBSERVATION-HORIZON [T]).
   The head-dependent choice of generator is confined to the first steps,
   where sheets merge.
4. **With an unrestricted preparation the factor equation is satisfied by
   playback.** Delay lines built from the relative contact alone let a prepared state
   store an arbitrary sequence of digits, and one fixed readout of depth two
   then reproduces `U^k(0, psi)` for every finite horizon and every
   checkpoint, merging included, with stride one, a counter read from the
   state and B never firing (companion note, section 9, with an exact
   audit). Such a preparation computes nothing: it
   stores the answer. The first version of this proposal asked for a factor
   equation without restricting how the prepared state may depend on the
   input, and was therefore answered positively and without content. The
   contract below restricts the preparation.

The companion note adds audited detail: from every checkpoint and every
starting counter the trace enters `{1,4}` within nine steps (registered in
TM-SHEET-SYNCHRONIZING-GRAPH [T]); `g_1`, `g_3` and `g_4` generate a group of
order 100 whose translations are the plane of the last two coordinates. On
the recurrent sheets a native checkpoint therefore moves by a Thue-Morse
driven word in a group of order 100.

The question that remains is whether the H3 law can compute the native
transitions when it is given only the initial checkpoint and a preparation
common to all inputs. It separates into three parts:

```text
CLOCK    carry the Thue-Morse control theta inside H3 over the horizon,
         read from the state and common to all inputs
FIBRE    act on the input through one fixed readout as three affine
         bijections of a sheet, chosen by the clock, step after step
MERGER   realize the non-injective first steps, where the word must depend
         on the trace of the input checkpoint
```

An owner that asks for a whole forward orbit on one torus is closed
negatively by item 2. An owner that leaves the preparation free is closed
positively by item 4. An owner that restricts the input to a window but
lets the window and the read grow with the horizon is closed positively, in
its recurrent form, by linear bookkeeping (companion note, section 9). An
owner that fixes the register but lets the common preparation hold a
compiled schedule of contacts is closed positively, in its recurrent form,
by a stored program (companion note, section 10): stored copies of the input
are switched on and off at every sample and the register is renewed inside
the law, but the program holds the composed maps, computed outside the law,
and no step uses the result of the step before. An owner that fixes the
register and the common preparation but lets the readout be any exact
function of the register is closed positively, in its full form with
merging and with exactly equal `Q`, by a reader that decodes the input and
the elapsed time and applies the update itself (companion note, section 11):
the field keeps the input and marks time, and computes nothing native.

What remains are three targets: the recurrent form with a literal tape of
clock bits, the recurrent form with a clock generated from a bounded seed,
and the full form with merging. The proposed owner names all three and
fixes, for each, a finite horizon, a host family with declared resources,
one checkpoint register of fixed size, and what the common preparation may
contain.

## 3. Proposed registry row

```text
claim_id       H3-NATIVE-U-FACTOR
status         O
canon_section  2. Time, space, and the decoder
evidence       inline
```

Scope (one registry cell):

> at L1 decide whether the unchanged integer H3 law of
> H3-FUNDED-LONGWAVE-SECTOR computes the unchanged autonomous update U of
> DEF-AUTONOMOUS-STATE as a clock-tagged factor from the initial checkpoint
> alone, on a host family frozen in advance: one checkpoint register, a
> declared finite set of slots that is the same for every horizon, with a
> declared number of copies of each coordinate and one fixed alphabet
> e:F_5->O; for every horizon N one even torus and one common prepared state
> c_N of all slots and the matching bit, so that the prepared state x_N(psi)
> is c_N with every register slot of coordinate i set to e(psi_i) and nothing
> else depends on psi; one fixed stride tau, the same for every horizon, and
> one fixed readout to Omega in a readout class and depth fixed before any
> search, whose checkpoint part is one fixed map of the register content, the
> same for every horizon and every counter, and whose counter part is read
> from the H3 state; with Pi_N(H^(tau k) x_N(psi))=U^k(n_0,psi) for 0<=k<=N
> and every psi in one complete declared set; in three separately reported
> forms: (tape) a whole reachable sheet at a declared counter n_0>=3, where
> c_N holds the clock bits theta_(n_0),...,theta_(n_0+N-1) as one fixed
> symbol per bit in declared tape slots and is otherwise a mechanism that
> depends neither on the bits nor on the horizon; (seed) the same sheet with
> the clock generated from a seed whose size does not grow with the horizon;
> (merging) all checkpoints at counter zero including the merging first
> steps; torus size and the resource, either an account exactly equal for
> all inputs or a common bound, are functions of N declared in advance; no
> external word, program, slot permutation, re-preparation or time-dependent
> control acts within the horizon; a preparation that depends on psi outside
> the register, a checkpoint read that grows with the horizon, a common
> preparation that holds a schedule of contacts computed from the clock, or
> a readout class that can recover the input and the elapsed time from exact
> register values and apply the update itself, is not admitted, because
> playback, linear bookkeeping, a stored program and a computing reader then
> satisfy the factor equation without the law deriving anything; the
> whole-forward-orbit case on one torus is excluded by
> KERNEL-Z6-SYNCHRONIZATION with finite-shell periodicity; none of these
> decided cases decides this owner; common ring, residue field, account names
> or symbols supply no factor

Falsifier (one registry cell):

> positive closure of a form requires one explicit register, alphabet, host
> family, common preparation, stride and readout in the frozen class with an
> exact proof or complete certificate of the factor equation for every
> admitted input and every horizon, and the declared resource functions;
> negative closure of a form requires a proof over the complete
> independently frozen class that every admissible family fails at some
> horizon, for which one horizon at which all families fail is a sufficient
> certificate; a missing interface, failed search, subclass no-go, a witness
> at finitely many horizons, a preparation that depends on the input outside
> the register, a checkpoint read that grows with the horizon, a compiled
> schedule in the common preparation, a readout that computes the update
> itself, or a readout, register or image selected after matching is STOP,
> not closure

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
| BOUNDED_BY | U-COUNTER-SEPARABLE-QUOTIENT | the registered class Q=[kappa] is invariant under every selected step and pulls back to an invariant of the stride on the prepared set; the oriented kappa changes by the registered common sign, which depends on the transition; a necessary condition only |
| BOUNDED_BY | U-NATIVE-INVARIANT-AND-NOWRITE | on X_14 images the registered class R={V,-V} is invariant under the stride, while the oriented V changes sign at every step; a necessary condition only |

Registered results that must not be cited as bounds, because their alphabet
is a supplied program of contacts and whole-slot permutations and each
disclaims native-U realization: the RELATIVE-CONTACT-* rows and the
RECIPROCAL-J-* rows. Their pair formulas are the two stages of the H3 tick,
but the residue-histogram arguments of the supplied-word rows do not survive
the reciprocal stage (canon/CANON.md 15158-15160).

## 5. Proposed Canon subsection

```text
### H3-NATIVE-U-FACTOR [O]

At L1, find or exclude a computation of the unchanged autonomous update U
of DEF-AUTONOMOUS-STATE by the unchanged integer H3 law of
H3-FUNDED-LONGWAVE-SECTOR, as a clock-tagged factor from the initial
checkpoint alone. The complete contract must specify:

1. The checkpoint register. One declared finite set of slots, the same for
   every horizon, with a declared number of copies of each coordinate, and
   one fixed alphabet e:F_5->O. At the start every register slot of
   coordinate i holds e(psi_i).
2. The host family. For every horizon N>=1 one even torus and one common
   prepared state c_N of all remaining slots and the matching bit, the same
   for every input. Nothing outside the register depends on psi. Torus size
   and the resource are functions of N declared before any search; the
   resource is either an account exactly equal for all inputs or a common
   bound, and the contract says which.
3. The law. The unchanged tick H and one fixed stride tau>=1, the same for
   every horizon. No external word, program, slot permutation,
   re-preparation or time-dependent control acts within the horizon.
4. The readout. Its checkpoint part is one fixed map of the content of the
   register, in a class and depth frozen independently of successful
   matching, the same for every horizon and every counter. The class must
   not be able to recover the input and the elapsed time from exact register
   values and apply U itself. Its counter part is read from the H3 state,
   not from the index of the stride.
5. The factor equation Pi_N(H^(tau k) x_N(psi))=U^k(n_0,psi) for 0<=k<=N
   and every psi of one complete declared set, in three separately reported
   forms:
   (tape)    a whole reachable sheet X_(q_(n_0)) at a declared counter
             n_0>=3; c_N holds the clock bits theta_(n_0),...,
             theta_(n_0+N-1), one fixed symbol per bit in declared tape
             slots, and is otherwise a mechanism that depends neither on the
             bits nor on the horizon;
   (seed)    the same sheet; the clock is generated from a seed whose size
             does not grow with the horizon;
   (merging) all of F_5^6 at counter zero, including the merging steps.

The gate is OPEN_DECISION from L1 to L1. Positive closure of a form requires
one explicit family satisfying every item for every N, with an exact proof
or complete certificate and the declared resource functions. Negative
closure of a form requires a proof, covering the complete independently
frozen class, that every admissible family fails at some horizon; one
horizon at which all families fail is a sufficient certificate. An absent
interface, failed search, subclass obstruction, a witness at finitely many
horizons, a preparation that depends on the input outside the register, a
checkpoint read that grows with the horizon, a schedule of contacts computed
from the clock and stored in the common preparation, a readout that computes
the update itself, or a readout, register or image selected after matching
leaves this owner at STOP. No physical
apparatus, occurrence law or cross-layer obligation closes here.

Five versions of the question are already decided and decide nothing here.
By KERNEL-Z6-SYNCHRONIZATION S4 and the finite-shell periodicity of the
complete H3 law, no fixed readout follows an origin-zero checkpoint sequence
for all n on one torus; hence no single prepared state serves every
horizon. With a preparation that may depend freely on the input, delay
lines of the relative contact store the future checkpoints. With an input
window and a read that grow with the horizon, the recurrent form is linear
bookkeeping. With a fixed register and a compiled schedule of contacts in
the common preparation, the recurrent form is realized by a stored program,
because five admitted contacts of one pair are the identity. With a readout
that may be any exact function of the register, the full form is realized by
a reader that recovers the input and the elapsed time and applies U itself.
Hence items 1, 2, 4 and the tape form of item 5.

By U-NATIVE-PASSIVE-LINEAR-OBSERVATION-HORIZON, in the tape and seed forms
the stride must act on the read checkpoint as one of three affine bijections
of the sheet, chosen by two consecutive clock bits and not by the checkpoint.
The factor equation constrains the read checkpoint only. It does not require
that the content of the register is transformed or that a stride works on
what the stride before left in the state.
The checkpoint-dependent selector occurs only in the merging form, where a
common word through the first stride is excluded for coordinate-wise
alphabets and readouts of class L.

By U-COUNTER-SEPARABLE-QUOTIENT and U-NATIVE-INVARIANT-AND-NOWRITE the
registered sign classes of the native update pull back to invariants of the
stride on the prepared set, on the domain and for the counters where the
registered laws hold. The signed observables themselves are not invariant:
they change sign as registered.

No native source or preparer of the prepared states, detector, occurrence
law, unit calibration or identification of H3 accounts with accounts of U
is supplied. The supplied-program contact rows are a different alphabet and
close nothing here.
```

## 6. Decisions left to the owner

1. **Whether to open the owner at all**, and under which identifier. The
   working identifier here is `H3-NATIVE-U-FACTOR`. The compiled-schedule
   construction for the recurrent form is a candidate positive result of a
   permissive question and would be recorded separately, after independent
   review.
2. **The three forms.** Tape, seed and merging can be one owner with three
   separately reported clauses or three owners. The tape form is the first
   target; the seed form is stronger; the merging form needs contacts that
   depend on the input.
3. **The register.** Which slots form it, which alphabet `e`, and how many
   copies of a coordinate it holds. The audited construction uses 300 slots;
   whether one copy per coordinate can suffice is open. The number must not
   grow with the horizon.
4. **The tape and the mechanism.** What a literal tape is: which cells, one
   of two fixed symbol patterns per clock bit, and in which sense the rest of
   the common preparation is a mechanism that depends neither on the bits nor
   on the horizon. One checkable definition: every value of the common
   preparation comes from a finite set fixed independently of the horizon;
   for one starting counter the fields for two horizons agree outside the
   added tape cells; and a change of the starting counter changes only the
   cells whose clock bits change. The compiled schedule fails all three.
   These three conditions are necessary, not sufficient: they constrain the
   preparation, the positions of the tape cells can themselves carry a
   schedule while all three hold, and agreement on one prescribed clock word
   does not show that the written bits are used (companion note, section 11,
   with an explicit example and two native facts that a test of response can
   use). The definition also has to
   fix where the tape cells lie, how tori of different sizes are compared
   and what the background is, and it needs a test of response on different
   clock words; with more than one starting counter it must also say where
   the absolute counter comes from.
5. **The readout class and depth.** The companion note works with readouts
   whose checkpoint part is `F_5`-affine in finitely many `lambda`-adic
   digits of depth at most four. With `Q` exactly equal for all inputs, a
   coordinate-wise alphabet and a fixed affine read, depth two cannot
   suffice for the recurrent form under a common word of the relative
   contact alone; the audited construction uses depth three. A class wide
   enough to decode the input and the tick from the exact content of the
   register lets the readout do the computation (companion note, section 11,
   with an audit for the full form); the class must exclude that, and it has
   to be named in the judged condition, not chosen after it.
6. **The resource.** Whether the account must be exactly equal for all
   inputs or only commonly bounded, which account is meant, and how it may
   grow with the horizon. The audited construction has exactly equal `Q` and
   `Qh`, growing exponentially; its `Qm` depends on the input.
7. **Scope.** One stride for all horizons; finite even tori. The Canon
   defines the H3 law on tori only, and a schedule driven by the native
   clock from outside defines a skew product, which is a different target.
8. **Composition.** The factor equation constrains the read checkpoint only.
   If the field is meant to compose native steps, so that a stride works on
   what the stride before left in the state, that needs its own checkable
   condition. The audited construction with a compiled schedule satisfies
   the equation without it.

## 7. What this proposal does not do

It does not claim that a factor in the restricted sense exists or that none
exists. It does not
identify H3 accounts, residues or symbols with native ones. It selects no
physical reading, source, detector or occurrence law. It changes no Canon
file. The companion note records exact subclass obstructions and exact
positive pieces; each is a restricted result and none decides the proposed
owner.
