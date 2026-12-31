# C-J-UNIT-DISTANCE-TOWER-N

Status: NON-CANONICAL. No authority. L1 scalar arithmetic only.
Owner: A. M. Thorn / Claude Code session UNIT-DISTANCE-20261225.
Issue: #2404. Public basis: Canon v122, main
08352d069ede39cdada10b856776d501a6478095.

## Context

In May 2026 a model at OpenAI disproved Erdos's unit distance conjecture.
The human-verified account is [R], arXiv:2605.20695. Its point sets come
from CM fields L(i) over the layers L of an infinite class field tower
with bounded root discriminant. The building blocks are elements pi/c(pi)
of absolute value one above a fixed split prime. This note asks what that
mechanism means for the TWIST-J carrier Z[j], j=exp(2 pi i/5).

## Result

Let U_D be the set of elements u of Q(j) with Du in Z[j] and |u|=1 in the
principal embedding. It is exactly the ten roots of unity times products
beta_p^a gamma_p^b, with |a|,|b|<=v_p(D), over primes p=1 mod 5. Here
beta_p=pi/c(pi) for a prime element pi above p, and
gamma_p=sigma_2(beta_p). Hence

    |U_D| = 10 * prod_(p=1 mod 5) (2 v_p(D) + 1)^2.

The norm-one witness (2+j)/(2+j^4) of C-J-EUCLIDEAN-COLOR-BOUNDARY-N is
beta_11, the elementary building block of [R].

Consequently every finite set of n points in D^(-1)Z[j] has at most
|U_D| n/2 unit distances, and at most 5n inside Z[j] itself. Disc windows
of the Minkowski embedding have at most n^(1+o(1)). On its own fixed
field the carrier stays on Erdos's side. Arbitrary finite subsets of Q(j)
are not covered and remain open.

Conditionally on the external theorems that [R] uses, the counterexample
tower can be taken with L_i(j) in place of L_i(i). Every layer then
contains Z[j], and the root-discriminant constant drops from 510510 to
255255. The gain needs growing degree with a fixed denominator, which a
fixed field cannot supply. The certified exponent of [R, (2.2)] is
reproduced as 6.24e-38. The L_i(j) variant gives 4.97e-36.

## Evidence and reading order

1. PROOF.md: arguments for A1, A2, B1, B2 and the conditional C1.
2. RESULT.md: decisions, the finite audit and one recorded design
   weakness.
3. PREREG.md: scope and output certificate, frozen before either script
   existed.
4. verify.py and break.py: two exact representations, frozen together.
5. EXPECTED.txt and RUN.md: byte-identical output and the run record.
6. REVIEW.md: same-session adversarial review and its dispositions.
7. SOURCES.md: source pins and external dependencies.
8. PROMO-C-J-UNIT-DISTANCE-TOWER-N.md: a later-review proposal only.

Written arguments are candidate-T, and C1 is conditional. Finite audits
are candidate-C on one x86_64 architecture. Both scripts come from the
same session.

From the repository root:

```sh
python3 notes/C-J-UNIT-DISTANCE-TOWER-N/verify.py
python3 notes/C-J-UNIT-DISTANCE-TOWER-N/break.py
```

Both commands print the committed EXPECTED.txt bytes in a few seconds.

No claim is made about a native Omega-to-scalar map, physical distance,
the native update U, energy, force, measurement or particles. No Canon,
registry, frontier, gate or workflow is changed.
