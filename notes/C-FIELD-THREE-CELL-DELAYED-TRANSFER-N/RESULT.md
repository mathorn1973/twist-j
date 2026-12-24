# Delayed work across three cells

PUBLIC / NON-CANONICAL / L1. Status: candidate-T by the conditional proof.
No Canon authority, promotion, merge or release. Candidate dependencies
#1304, #1306 and #1308 remain separately unmerged NON-CANONICAL inputs.

Status today (Public Canon v122): the four-layer chain law is the Canon row
FIELD-CONSERVATIVE-CHAIN-LAW [T] and first work for every N>=2 is the row
FIELD-CHAIN-FIRST-WORK [T], both since v96. This note is the older record.
Its verify.py checks the exact v95 Canon file bytes first and therefore stops
with an AssertionError on any later main. For that reason the reproduction
directory is not stored under reproduce/; it is in PR #1310.

## Result and exact scope

The explicit four-layer map on 95 integer coordinates transfers the two
stored surplus units released by the source reaction through a passive
middle cell to a target. A complete-step boundary retains them in the
middle before the target receives or uses them. The source loses two units;
the receiver subsequently spends exactly those two on R18 -> AM20.

| complete-step boundary | source energy | middle energy | target energy | channels q0,q1 | target state |
| ---: | ---: | ---: | ---: | --- | --- |
| 0 | 23 | 0 | 18 | 0,0 | R, resource 0 |
| 1 | 21 | 2 | 18 | 0,0 | R, resource 0 |
| 2 | 21 | 0 | 20 | 0,0 | R, resource 2 |
| 3 | 21 | 0 | 20 | 0,0 | AM, resource 0 |

The channels are real stored state: q0 holds two after the first A layer,
and q1 holds two after the second A layer. Their empty values at these full
boundaries do not remove them from the complete state or inverse. The middle
stores the resource between steps. Arrival at boundary 2 and use in step 3
have the same target total energy but different full target coordinates.

The charged counterpart totals 253 and has cell energies
(110,87,56) -> (108,89,56) -> (108,87,58) -> (108,87,58).
All static fields and charged spectators remain stored; middle baseline
87=84+3 is counted. The neutral middle has zero matter/field/resource energy,
but still has 31 actual state coordinates and its chosen contacts. Replacing
it by R costs another 18 units and makes it spend the arriving budget itself
at step 2 in the specified control.

## Proved properties and controls

The complete chronological schedule is local G gates in parallel; A contacts
in parallel; B contacts in parallel; local F steps in parallel. Its inverse
is F^-1; B; A; G. Every primitive preserves the full joint energy, all nine
actual charges and every pointwise Gauss defect, including nonzero defects.
Every original channel value is retained by exact swaps. The proof is on the
whole carrier, not only on the prepared trajectories.

The same disjoint-support template has four sequential layers for every
finite open-chain length. Forward and inverse dependency radii are at most
two edges per macrostep on the alternating cell/channel path. That is a
structural locality bound. Executed work witnesses here are only for three
cells; no all-length delivery theorem, optimal latency or physical speed is
claimed. Even its two-cell restriction has a new gate order relative to #1308.

Disabling both contacts of either single channel keeps the prepared target
exactly unchanged for all time, by an invariant-component proof. Finite checks
cover complete states at k=0..3 for both neutral and charged preparations.
An equal-energy offimage field fails arithmetic admission and never funds
the target; its free field still moves. Reversing A/B yields a distinct law.
A serial sweep transfers too early and lacks the required middle boundary.
Wrong copy or destructive sends/receives either create/lose energy or identify
different inputs. Occupied-channel controls preserve every original value.

All fixed finite-energy shells of the complete finite machine are finite,
and the step is bijective: every orbit is periodic. No period of these new
preparations was searched, and no U^5=I or U^10=I is asserted. This result
proves transferred work with a stored delay, not a permanent record.

## Evidence, falsifiers and remaining boundary

The self-contained proof supports universal inverse/conservation/locality
claims and the stated all-time controls. Two independent implementations
passed the first unchanged local runner. Each audits the preregistered
85*6*4*3=6120 indexed full states, 625 image residues, matrix certificates
and the fixed short witness/control paths. This exhausts that finite
inventory only; it does not enumerate the unbounded carrier.

No frozen scientific falsifier fired, and there was no scientific runtime,
stderr, output or integrity failure. Static review before the code pin added
complete cut-state oracles to the primary and clarified the proof's contact
chronology. Neither changed the frozen preregistration. No scientific input
was edited after execution. RUN.md separates local and public gate evidence;
REVIEW.md records the exact implementation independence achieved.

Public gate PASS: both actual x86_64/aarch64 scientific logs in
[run 36836750687](https://github.com/mathorn1973/twist-j/actions/runs/36836750687)
contain the same bridge/output hash receipt, with CPython 3.12.14 and successful
architecture and aggregate jobs. RUN.md binds the exact head and jobs. All
unchanged local policy, Canon, ledger and gate-contract checks passed; the
repository unit suite passed 172 tests with one Windows platform skip.

The local L5 pairing, neutral energy weight, directed path, ordered endpoints,
four-layer schedule, preparation and reader remain declared architecture.
The result is not derived as native-U dynamics or a physical apparatus, and
does not transport charge or discharge any L1--L6 gate. Existing
QDD-INSTRUMENT-APPARATUS, QDD-TERMINAL-EVENT-SEMANTICS and
PHOTON-MASSLESS-PHASE obligations remain intact.

## One next scoped task, not started

Prove or refute a uniform distance-dependent delivery and receiver-work
latency statement for this exact finite open-chain template, with passive
middle preparations and matched cuts. Freeze the full preparation, length
domain, latency claim and any finite audit before execution. Keep the present
law fixed and include all stored resources; do not add persistent recording
to that successor. The current structural template alone is not that theorem.
