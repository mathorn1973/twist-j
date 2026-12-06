# PROMO-C-PLENUM-TWO-PULSE-ORDER-N

NON-CANONICAL / L1. No authority. Reservation [#2179](https://github.com/mathorn1973/twist-j/issues/2179).
The one-line search found a local response requiring both prepared packets.
A separately wired two-contact station gives an exact last-write memory for equal and
opposite input words and a common active read. Their carriers and transport
laws differ.

## The single contact line [candidate-C]

We evolved both assignments of the same two packet words on the unchanged
integer line for 144 paired preparations. All 288 histories have excess
`S=(-8,-2,-4,-6)`, `H=(86,0,52,52)`, `Q=120` at launch and at the endpoint.
Throughout the last 1024 boundaries (relative 7169 through 8192), eleven pairs
show opposite marks at the same fixed cell, site 0. All 22 complete fields
rewind exactly. Here the packet labels are the previously published words
`-2J` and `-2jJ`; they are not algebraic negatives of each other.

Zero of the eleven pairs pass the frozen test requiring the far component's first
encounter with the near-plus-receiver field to occur at the receiver after the
near encounter in *both* arms. In 21 arms the first such edge was outside the
receiver window and did not act; in one arm there was no encounter within the
horizon. Refusal on a joint edge need not reproduce the two isolated evolutions.
This is why removing a packet can still change the result.

### Removing one packet

For phase `n0=9`, consider a receiver prepared at site 0 in `m_minus`.
The values below hold at every one of the 1024 reading boundaries.

| Word at −9 | Word at −25 | Receiver |
|---|---|---|
| −2jJ | −2J | m_plus |
| −2J | −2jJ | m_minus |
| −2jJ | background | m_minus |
| background | −2J | m_minus |
| background | background | m_minus |

Both packets are necessary for this positive mark within these controls.
The difference from near-only first reaches site 0 at relative tick 848.
In the two-packet arm the word first departs from m_plus after the reading
window at **absolute boundary 17721**. The reversed assignment first departs
from m_minus at absolute 26777.

In a second preparation (`n0=10`, near −3, far −41, negative near), removing
either packet also removes m_plus at all 1024 cuts. Here the far-only control
differs from its own final m_minus at 29 cuts. Across all 22 arms, removing
the far packet changes the receiver at some time in 13, and in the reading
window in two. Positions are prepared at launch. These results test dependence
on the two inputs without establishing two successive writes at the receiver.

### Which marks last?

Nineteen of the 22 actual receiver words depart from the held value at a
later finite boundary. One arm in each pair changes, at minimum. Two individual
negative-near arms do retain m_plus for all future time by a finite separation
certificate and induction: `(n0,near,far)=(5,-3,-15)` and `(14,-9,-15)`.
The last arm, `(11,-3,-41)` with negative near, retains m_plus through
absolute 65536; our certificate does not decide its later behaviour. These
are statements about retaining the specified word continuously after the
original window, not about all possible later preparations or settling times.

At absolute cut 16384 the two successful fields have three components with
respectively three, three and one normalized shapes. The origin component is
fixed under **each** matching. With the two seed words of length 8192, the
minimum same-tick separation bounds for neighbouring supports are 11 and 76
in the first history, 17 and 86 in the second. Using independently maximized
within-block excursions loses the motion shared by the first two components;
that weaker estimate alone certifies neither arm.

For the induction, store each block's displacement and all intermediate
extrema relative to the even anchor. For adjacent components follow the same
seed in both tables. The edge weight is the right displacement minus the left
displacement. Shortest path distances from the initial pair bound the anchor
difference at each reachable shape pair if there is no reachable negative
cycle. At each tick of each outgoing edge add the right minimum and subtract
the left maximum at that tick. A lower bound of two leaves one background
site between the supports. No matched edge can see both components, so their
joint evolution agrees with their isolated updates at that tick. Induct over
ticks and successive blocks. Even anchors preserve both background and
matching. The actual clock is included because its letters satisfy
`p(2k-1)=1, p(2k)=1-p(k)`. The finite table calculations remain a
computational premise of each permanent-mark result.

## Two contacts and opposite drive words [candidate-T]

The station receives `+u,0,-u`, with `u=3+rho`, and one prepared reference
word `u` per time slot. The first contact meets input and reference; the
second meets the first output and a single stationary receiver word. With
`r0=1-rho` and `r1=2-rho-rho^2`, a positive pulse sends either initial
state to r1, a negative pulse sends either to r0, and zero holds either state.
The two moves and the outgoing slots keep the whole update reversible and
conserve the sum, the Hermitian account and its half trace. The fixed
reference stream, extra slots and shift wiring are part of the construction.

| Write order | Receiver under subsequent zeros | Outgoing word of the same later +u probe |
|---|---|---|
| +u then −u | r0 | 2+rho+rho^2 |
| −u then +u | r1 | 3+rho |

The read leaves either receiver at r1. The independent-time retention proof
uses a unidirectional infinite line. The finite checks use a ring before
recirculation. One fixed contact between the marked receiver and literal
opposite inputs cannot realize both writes; the proof and a single-contact
example with different input letters are in [APPARATUS.md](APPARATUS.md).

For affine integer drive preparations and fixed finite words of contacts and
permutations, the full output is affine on each of finitely many dyadic
residue classes. A single stored coordinate cannot therefore equal two
different constants on the two entire unbounded amplitude tails. The
three-level station realizes its specified alphabet. The construction and
obstruction do not identify physical field strength, coercivity or the native U.

## Pins and replay

Public basis `43831646f7fc4b099a17ddb2897046ac69d4339b`, Public Canon v118.
Original preregistration commit `783785fb5415a15e1eb67b83396a5c077c00c5b4`.
Supplementary preregistration commit `d2c0e721cdbac2b9546b60394a41cb6dfd76cefe`.
The latter was frozen after the eleven passive cases and the failed ordered
gate were exposed and before the deletion and future checks. The symbolic
apparatus tables were exposed before numerical execution. The second
apparatus implementation was written from the preregistration without the
primary code. Its SHA-256 was recorded before execution and comparison:
`16d38b63b5d6ff1ce88ce226afd0db56ad4780eff22f5fd6ff5b31f5e847bf6c`.
It is a blind cross-check within the same session.

Run with Python 3.12 from this directory, using a temporary output directory.
The primary ring test checks 8 runs, 104 forward and 104 inverse full ticks.
The breaker checks both starting states for all three-letter words of
length six (1458 trials per apparatus) and three finite ring lengths.
`source_replay.py` uses the published contact and clock from the frozen
repository, checks every passive comparison and replays the actual subsequent
changes. All local runs are incubation checks.

```sh
set -eu
export PYTHONDONTWRITEBYTECODE=1
out=$(mktemp -d)
python3 line_search.py "$out/LINE-RESULT.tsv" "$out/LINE-ORDER.tsv" > "$out/LINE-OUTPUT.txt"
python3 deletion.py "$out/LINE-RESULT.tsv" "$out/DELETION.tsv" > "$out/DELETION-OUTPUT.txt"
python3 separation.py > "$out/SEPARATION-OUTPUT.tsv"
python3 separation.py --coarse-only > "$out/SEPARATION-COARSE.tsv"
python3 apparatus.py > "$out/APPARATUS-OUTPUT.txt"
python3 break.py > "$out/BREAK.txt"
python3 source_replay.py > "$out/SOURCE-OUTPUT.txt"
for file in "$out"/*; do cmp "$file" "$(basename "$file")"; done
```

The source [one-line record](../../reproduce/plenum-full-chain-record/PROOF.md)
compares WRITE/FAR. The earlier H3
[second-write construction](https://github.com/mathorn1973/twist-j/pull/2138) and
[material read](https://github.com/mathorn1973/twist-j/issues/2139) use their own
banks and preparation boundaries. No change to these results or the Canon is proposed.
