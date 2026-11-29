# Positive size, finite words and the five-adic boundary

NON-CANONICAL / NO AUTHORITY. Candidate C-J-RELATION-TOWER-N.
Status: candidate-T, exact derivations. The finite audit is specified in
PREREG.md E and is reported separately in RESULT.md.

## 1. Conventions

Throughout this file the actual, unmodified shortcut Collatz map is

\[
S(n)=\frac{3^{b}n+b}{2},\qquad b=n\bmod2\in\{0,1\}.
\]

Positive integers stay positive. The valuations v_2 and v_5 below are ordinary
prime exponents of nonzero integers. They do not measure ordinary real size.

## 2. Arbitrarily long growth at a constant five-adic reading

For any integers N,r>=1 set

\[
x_0=2^N5^r-1.
\]

Then the first N steps are odd steps and

\[
\boxed{x_t=2^{N-t}3^t5^r-1\quad(0\le t\le N).}
\]

Indeed x_t is odd for t<N and substitution into (3x_t+1)/2 gives the
displayed x_(t+1). The endpoint is even. At every displayed time,

\[
v_2(x_t+1)=N-t,\qquad v_5(x_t+1)=r,
\qquad x_t\equiv-1\pmod{5^r}.
\]

Every step in this prefix strictly increases:

\[
x_{t+1}-x_t=2^{N-t-1}3^t5^r>0\quad(t<N).
\]

Thus a fixed five-adic reading of arbitrary depth is compatible with
arbitrarily long strict growth of an actual positive trajectory. No omitted
corrections or negative comparison orbit are used in this statement.

### Sharp entry cost

A positive integer has N initial odd Collatz steps exactly when

\[
x_0\equiv-1\pmod{2^N}.
\]

To see necessity, on an odd step S(n)+1=3(n+1)/2, so the two-adic valuation
of n+1 drops by one until the first even state. Sufficiency follows by the
same identity. Consequently, N initial odd steps together with
x_0=-1 modulo 5^r require

\[
2^N5^r\mid x_0+1.
\]

For a positive input this implies

\[
\boxed{x_0+1\ge2^N5^r.}
\]

The family above attains equality, including the exact valuation r at five.
This is a sharp relation between a prescribed finite parity prefix, a
prescribed local reading and the ordinary size of the least positive input.
It is not a bound on the eventual maximum or length of a Collatz orbit.

## 3. Every finite parity word has one input class

Let w=(b_0,...,b_(N-1)) be an arbitrary binary word. Put

\[
B=\sum_{t=0}^{N-1}b_t,\qquad
C_w=\sum_{t=0}^{N-1}b_t2^t3^{\sum_{u=t+1}^{N-1}b_u}.
\]

Composing the indicated affine branches gives

\[
\boxed{2^N x_N=3^B x_0+C_w.}
\]

The unique admissible input class is

\[
\boxed{a_w=-3^{-B}C_w\pmod{2^N},\quad0\le a_w<2^N.}
\]

This congruence is sufficient for every intermediate branch to be the
actual Collatz branch. Modulo two the affine numerator is an odd multiple
of x_0+b_0, so its divisibility by 2^N first forces parity b_0. Perform that
integer step, divide the remaining numerator by two and apply the same
argument to the suffix. Induction proves the entire word. Necessity follows
from the affine identity, and uniqueness follows because 3^B is a unit
modulo 2^N. Hence all positive inputs in this class realize the word.

This elementary finite coding is consistent with the classical two-adic
Collatz parity conjugacy. We do not claim it as a new result. See Bernstein
and Lagarias, *The 3x+1 Conjugacy Map*, introduction, especially equations
(1.5)-(1.6):

https://doi.org/10.4153/CJM-1996-060-x

## 4. An explicit joint representative at two and five

Choose any residue a modulo 5^r, represented between 0 and 5^r-1. Let

\[
k=(a-a_w)2^{-N}\pmod{5^r},\quad0\le k<5^r,
\]

and define

\[
R=a_w+2^N k.
\]

Then R is the unique representative in [0,2^N5^r) satisfying

\[
R\equiv a_w\pmod{2^N},\qquad R\equiv a\pmod{5^r}.
\]

Every integer with both readings is R plus a multiple of 2^N5^r. The least
positive representative is R when R>0 and 2^N5^r when R=0. This proves
minimality directly, without a search over smaller integers.

The construction shows that arbitrary finite two-adic parity information
and arbitrary finite five-adic input information are compatible. It does
not assert that the entire future five-adic reading is freely prescribed:
future residues follow the selected Collatz branches.

## 5. What these statements rule out

The constant-reading growth family refutes any inference that a fixed
five-adic residue alone forces descent within a universal number of steps
independent of the initial input size. Its exact entry cost also explains
why it does not refute every possible size-sensitive bound.

Likewise the unbounded omitted-correction delays in DEADLINES.md concern
agreement of two parity observations. Only one of those two trajectories is
the original positive Collatz orbit. They do not establish convergence or
divergence of that orbit. A bridge to an infinite ordinary-size constraint
would need another stated inequality, not just the local valuation laws.
