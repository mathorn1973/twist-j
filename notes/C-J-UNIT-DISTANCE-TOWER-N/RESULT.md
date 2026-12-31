# Result

Status: NON-CANONICAL. No authority. Candidate-T / candidate-C only.
Candidate: C-J-UNIT-DISTANCE-TOWER-N. Action layer: L1 scalar arithmetic.

## Mathematical decisions

| Statement | Disposition | Evidence status |
| --- | --- | --- |
| A1: one embedding of unit length means relative norm one and unit length in every embedding | holds | candidate-T, PROOF 1 |
| A2: U_D = mu_10 times beta_p^a gamma_p^b, with abs(a), abs(b) at most v_p(D), p=1 mod 5 | holds; abs(U_D) = 10 prod (2 v_p(D)+1)^2 | candidate-T, PROOF 2; candidate-C, F3 |
| The norm-one witness of #1433 | equals beta_11 for P=(2+j) | candidate-T, PROOF 2.4; candidate-C, F1 |
| B1: unit-distance degree on D^(-1)O | at most abs(U_D); nu at most 5n on O | candidate-T, PROOF 3 |
| B2: disc windows W(R,D), integer R>=4 | nu at most C_eps n^(1+eps): Erdos side | candidate-T, PROOF 4 |
| Arbitrary finite subsets of Q(j) | open, not claimed | none |
| C1: the tower of [R] with L_i(j) in place of L_i(i) | goes through; every layer contains O; constant 255255 | candidate-T, conditional on the external theorems named in PROOF 5 |
| Exponent displayed in [R, (2.2)] | reproduced: E_disp = 6.24e-38 | candidate-C, F6 |
| Same exponent for the L_i(j) variant | E_disp = E_lemma = 4.97e-36 | candidate-C, F6 |

## Finite audit

Both pinned scripts exited zero, with empty stderr and identical 7003-byte
stdout. The failures list is empty: every frozen prediction held.

* F1: N(2+j)=11; (2+j)/(2+j^4) has norm one, is not integral, and
  11 times it is 12+10j+3j^2+6j^3.
* F2: for all ten primes p=1 mod 5 below 200, a generator of norm p was
  found in the box. Its four conjugates generate distinct primes,
  beta_p has norm one, p beta_p is integral and beta_p is not.
* F3: complete enumeration of U_D for D=1..40, 55 and 121 gave 10, or 90
  for D in {11,22,31,33,55}, or 250 for D=121. Each value matches the
  formula, and each set equals the structural set built from F2.
* F4: the windows gave the following exact values.

| (R,D) | points | unit pairs | max degree | abs(U_D) | all-pairs check |
| --- | --- | --- | --- | --- | --- |
| (4,1) | 891 | 3140 | 10 | 10 | 3140, agrees |
| (8,1) | 14491 | 61290 | 10 | 10 | not run by design |
| (1/2,11) | 3271 | 0 | 0 | 90 | 0, agrees |
| (1,11) | 51771 | 356280 | 90 | 90 | not run by design |

  The lower bounds (2 floor(RD/4)+1)^4 of 81 and 625 hold for (4,1) and
  (8,1). The degree bound of B1 is attained in (4,1), (8,1) and (1,11),
  for instance at 0.

* F5: 32 positive products of the q* for T={3,5,7,11,13,17}; they have
  rank 5 modulo squares and are spanned by 5, 13, 17, 21 and 33, all
  1 mod 4. All five Euler criteria at 101 equal 1, so 101 splits
  completely in L_T, as [R] states. 101 is prime and is 1 mod 5 and
  1 mod 4.
* F6: k = 762316628416213961 for r=510510 and k = 95289578552026745 for
  r=255255, both certified. The certified three-digit values are
  E_disp = E_lemma = 6.24e-38 and 4.97e-36 respectively.

## A weakness of the frozen design, recorded

The all-pairs cross-check on (1/2,11) is nearly vacuous. Every point of
that window has absolute value at most 1/2 in the principal embedding, so
two points can be at distance 1 only as antipodes on the circle of radius
1/2, that is y=-x with 2x in U_11. Then x=u/2 for some u in U_11, and
such an x is not in 11^(-1)O: u has valuation zero at the inert prime 2,
so 11u/2 is not integral. The check therefore confirms the expected zero
but does not exercise B1 at D=11. B1 at D=11 is exercised only through F3
completeness and through the x+u count on (1,11). The only nontrivial
all-pairs comparison is (4,1), with D=1. No threshold was changed, and
the weakness is not repaired after the pin.

## Remaining scope

The finite audit does not replace the proofs, and no bound is promoted
from a bounded scan. C1 inherits every external dependency of [R]: the
Golod-Shafarevich theorem, Koch's Theorems 11.5 and 11.8, the class-number
bound h_K <= abs(Disc K), and the correctness of [R]'s Lemmas 2.1 and 2.2.
None of them was re-proved here. Both scripts and the proof referee come
from the same session; there is no blind independent confirmation. One
x86_64 architecture was used.

No native Omega-to-O map, U coupling, physical distance, energy,
measurement or particle is supplied. The note closes no registered owner
and changes no Canon, registry, frontier or gate.
