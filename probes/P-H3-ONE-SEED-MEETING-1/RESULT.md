# P-H3-ONE-SEED-MEETING-1 · result

Status: NON-CANONICAL · L1 only · candidate-C and candidate-T as delimited below.
Outcome: PASS. No frozen falsifier fired. No threshold or source changed.

**One occupied cell suffices to select an initially empty site for the
first active meeting, write a temporary pair and later transmit along
the transverse direction.** The two inputs, their relative powers of
two, the graph, rail orientations and initial matching are supplied.

## Evidence and scope

| Claim | Evidence | Proposed ceiling here |
|---|---|---|
| For signed odd u,v in the seed (16u,0,8v,0), a meeting occurs exactly for equal magnitudes on even heights at least six. It first occurs at tick 11 at the matched neighbour. | [Proof §1](PROOF.md#1-first-meeting), complete free periods and exact ratio comparisons | candidate-C with analytic reduction |
| The new words are uD and -vD, D = j²-j. Their sum vanishes at equal inputs with both words nonzero. | Native B2 identity at the certified incident pair | candidate-T for the conditional identity |
| A later pair stays fixed at nine cuts. The origin then emits a word into a transverse neighbour. | [Proof §2](PROOF.md#2-what-the-later-finite-run-establishes), two complete 3131-tick prefixes | candidate-C |
| Distance divisibility confines activity. The matched seed has radius at most five. Two different graph diameters admit identical complete active records. | [Proof §3](PROOF.md#3-confinement-and-an-ambiguity-in-the-complete-record), independent of the prefixes | candidate-T |
| The sum of the two written rails, even with the declared extra information, cannot predict every next reading on general H3 states. | [Proof §4](PROOF.md#4-a-zero-sum-can-lose-information-used-at-the-next-step), two explicit boards | candidate-T |

## What changes where

On the 4 by 12 board only (144,0,72,0) at (0,0) is initially nonzero.
The 12 by 12 board uses (16,0,8,0). Their total scalar costs are 51840
and 640. Each has 139 active B events through tick 3131.

| Tick or cut | Site | Observation |
|---|---|---|
| 1 | (0,1) | Both incoming rails receive words. B remains inactive. |
| 11, 12 | (0,1) | B2 writes an opposite pair, then B1 clears it. |
| 217, 290 | (0,-1), (0,2) | First live B at each of these sites. |
| 917–925 | (0,-1) | A later, different pair holds its values. Both words have q=810 on the small board. |
| 926 | (0,-1) | Both held words are zero again. |
| 3112 | (0,0) | First live B at the seed, writing CORR. |
| 3113, 3122 | (1,0), (-1,0) | First off-column transfers to the two sides. |

The initial bit picks which neighbour is first. No detector word or
destination address was added. The first balance and the subsequent
hold are separate events. The control omissions are interventions in
the rule, recorded apart from the two native paths. The two early
omissions change the timing in opposite directions.

## Reproduction

[The two-file pin](https://github.com/mathorn1973/twist-j/commit/1122e2da23cbd57405ab010927f8043aa86042a0)
precedes all formal runs. [RUN.md](RUN.md) records the first Linux
x86_64 execution. A second clean execution of the same pin on Darwin
arm64 with Python 3.12.15 also exited zero, with empty stderr and the
same [3150 bytes in 29 lines](EXPECTED.txt), SHA-256
`8474efe6f92cf4bc5b27996a5dfc094a0a85871bcc69fbd2ce2fb1fa3e71286f`.
These are two executions of one verifier. The PR workflow separately
checks the submitted head.

From the repository root run

    python3 probes/P-H3-ONE-SEED-MEETING-1/verify.py

The compact path hashes cover each tick's index, new matching bit,
entire post-C and post-B boards in x-major order and ordered list of
active B indices and tags. They identify the exact replay. The code
also checks the actual word, account, event and inverse predicates.

## Scope recommended for a later fold

Keep the positive event statement and the reconstruction limit together.
A single supplied seed produces a time-ordered set of native meetings
and a later transverse transfer. For that family, even the complete
word history augmented with all nonzero transfers and active branches
can leave the supplied graph undetermined. This refers to the fixed
observation in [PREREG.md](PREREG.md), without unused adjacency data.

No claim is made about generating the spatial axes, an intrinsic
selection of the initial messages, permanent storage, a shortest
large-board period or physical interpretation outside L1. No public
claim is promoted by this probe.
