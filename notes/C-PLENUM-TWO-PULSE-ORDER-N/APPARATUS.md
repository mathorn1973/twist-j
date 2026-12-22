# Two prepared reversible write and read apparatuses

NON-CANONICAL incubation, L1. Analytical results below are candidate-T for
the stipulated wiring. The eight finite ring histories are candidate-C.
The two constructions use the public integral contact on an added apparatus.
The single-line contact field has a different update law.

## Contact

Write `O=Z[rho]`, `rho=j^2`, `rho^5=1`, `J=1+rho`. An integral basis is
`1,rho,rho^2,rho^3`. If `r-c` belongs to `2O`, put `d=(r-c)/2`
and take

    C(r,c) = (r+(rho-1)d, c-(rho-1)d).

Otherwise both slots retain their inputs. For an accepted pair, the sum is
fixed and the difference is multiplied by rho. Its inverse uses rho^4 on
the same parity domain. Since rho times its conjugate is one, the contact
preserves the sum of the two Hermitian accounts by the sum/difference
identity. Refused pairs are fixed. Whole-slot swaps preserve both sums.

## B. One contact with two distinct write words

Set `w=1-rho`. Direct substitution gives the complete table, with stationary
output first. Different coefficient vectors modulo two certify refusals.

| Receiver | Write 2 | Write −J | Idle 1 |
|---|---|---|---|
| 0 | (w, J) | (0, −J) | (0, 1) |
| w | (w, 2) | (0, −2rho) | (w, 1) |

At every other site the static rho refuses all possible moving words. In
the stated basis its residue is rho, whereas the allowed moving residues
are 0, 1 and 1+rho. The two swap layers shift right-going and left-going
words one site in their respective directions. Induction therefore gives
all arrivals, escapes and archived words for every finite input sequence.
With only idle words following the last write on the line, its stored value
persists at every later tick. A common later word 2 leaves the stationary
slot at w and gives the reader J from 0 or 2 from w.

**Single-contact obstruction.** Consider a fixed receiver slot, two distinct
stored words and two strong drives entering the other slot as u and −u.
The drives have equal parity. If the stored words have different parities,
at least one of them refuses both drives, although one drive must change
that word. If their parities agree, any one drive either fixes both or acts
on both by the injective map
`r -> ((1+rho)r+(1-rho)c)/2` in the fraction field. Neither case maps both
stored words to the required common receiver word. This establishes the
obstruction for one C with its original marked receiver slot.

## C. Two contacts with equal and opposite amplitudes

Put `u=3+rho`, `t=1+rho`, `r0=u-2t=1-rho`,
`r1=r0+(1-rho)t=2-rho-rho^2`, and `D=r1-r0=1-rho^2`.
At the fixed station a fresh reference u meets the incoming pulse first.

| Pulse | Output to writer | Spent reference |
|---|---|---|
| +u | u | u |
| 0 | 0 | u |
| −u | −rho u | rho u |

Indeed u has nonzero parity and the negative pair has half-difference
−u. The two effective write words are `c+=u=r0+2t` and
`c−=−rho u=r1−2t`. For the second identity use
`(1+rho)u=(3+rho)t`. The residues of r0 and r1 are 1+rho and rho+rho^2,
respectively. They are distinct and both nonzero. The receiver table follows.

| Receiver | +u after first contact | −u after first contact | 0 |
|---|---|---|---|
| r0 | (r1, u−D) | (r0, c−) | (r0, 0) |
| r1 | (r1, u) | (r0, c−+D) | (r1, 0) |

Slots carry the same three input amplitudes for either initial word. The
time-independent two-contact rule contains no branch on the intended bit.
In the integral basis the fixed readout `2[r]_0−3` labels r0 and r1 by
−1 and +1. A later contact using the same positive pulse makes an active
destructive read: the spent pulse is 2+rho+rho^2 from r0, or 3+rho from r1.
These words depart right. Both input and reference streams advance right,
implemented by separate pairs of opposite-moving slots. A pulse and its
reference therefore visit this station once on the line. With zero input
thereafter the first contact refuses, and the receiver also refuses zero.
The last write persists for all time in that continuation. In a separate
continuation the common read can arrive at any later tick.

The constant reference rail and the stationary wiring at the origin are
supplied resources. The construction gives a three-amplitude input law.

**Two unbounded tails.** Fix a finite word of contacts and coordinate
permutations with initial coordinates affine over O in an integer H.
On each residue class modulo `2^k`, where k is the contact count, all
parity decisions are fixed. To see this, take two inputs congruent modulo
`2^k`. After i contacts their coordinates still agree modulo
`2^(k-i)`: the parity choices coincide at the next contact and the
division by two loses at most one power. The chosen affine maps on the
class compose to an affine final coordinate over the fraction field.
If it is a fixed constant for all sufficiently positive H, its slope on
each class is zero. Each such class also contains arbitrarily negative H,
so a different fixed constant on that tail is impossible. The conclusion
concerns an exact stored coordinate under a fixed finite word and affine
preparation. It does not decide unbounded-time mechanisms or a nonlinear
external readout.

## Accounts, inverse and finite checks

In B the quiescent background is (rho,1,1) at every site. In C take the
fixed background with r0 at the station, zero other static slots, zero on
the input moving pair and u on the reference moving pair. Every full tick
fixes these backgrounds. Finite deviations define the excess sum S, the
complete excess Hermitian account H and its half trace Q relative to that
background. Each full tick preserves all three by the local identities and
finite propagation. Two order preparations with a common start exchange
exactly the same two words, so all three launch accounts agree. To reverse,
undo the swaps in reverse order and then the contacts in reverse order
using rho^4. All affected pulse and reference slots remain in the field.

The exact 32-site ring check in `apparatus.py` uses the prescribed positions
and 13 ticks. The writer contacts occur at ticks 3 and 6. The common read
at tick 11 is observed in the outgoing slot already shifted to +1. In each
apparatus and for either start, plus then minus then read gives bits
1,0,1; minus then plus then read gives 0,1,1. The complete output includes
the spent words and, in C, the spent references. All 104 forward ticks and
104 inverse ticks preserve all three accounts; every reconstructed full
state equals its archived predecessor. The ring observation ends before
a return. Infinite-line retention follows from the idle and propagation
arguments above.
