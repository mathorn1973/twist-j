#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NON-CANONICAL. Third relative digit, pair reading and active B direction."""
from itertools import product
from pathlib import Path
import argparse
import runpy

import check as law
from check import (zero, one, j, rho, J, I, T, roots, require, power_j,
                   add, sub, mul, times, neg, half, h, split_row, collision)
from local import first, fourth

pi = sub(one, j)


def power(x, n):
    r = one
    for _ in range(n):
        r = mul(r, x)
    return r


def digits(x):
    return tuple(sum(c*w for c, w in zip(row, x)) % 5
                 for row in ((1, 1, 1, 1, 1), (0, -1, -2, -3, -4),
                             (0, 0, 1, 3, 6), (0, 0, 0, -1, -4)))


def normalized(x):
    require(x != zero)
    k = 0
    while first(x) == 0:
        # a_i=b_i-b_(i-1) up to a common change in all five slots.
        common = sum(x)//5
        b, coeff = 0, []
        for a in x:
            b += a-common
            coeff.append(b)
        require(coeff[-1] == 0 and mul(pi, tuple(coeff)) == x)
        x = tuple(coeff)
        k += 1
    return k, x


def mean(w):
    return -digits(w)[1]*pow(first(w), -1, 5) % 5


def V(w):
    a, b, c, _ = digits(w)
    return (2*a*c-a*b-b*b)*pow(a*a, -1, 5) % 5


def all_pairs(w):
    value = sum((r-s)**2*a*b for r, a in enumerate(w)
                for s, b in enumerate(w) if r < s)
    return value*pow(sum(w)**2, -1, 5) % 5


def third(w):
    m = mean(w)
    return sum((r-m)**3*x for r, x in enumerate(w))*pow(sum(w), -1, 5) % 5


def compare(after, branch):
    # The bit that B was active is an input condition here.
    d = half(sub(*after[:2]))
    f = half(sub(*after[2:]))
    r, a = normalized(d)
    s, b = normalized(f)
    require(r == s)
    nu = (V(a)-V(b)) % 5
    require(nu == (1 if branch == 1 else 4))
    previous, opposite = collision(after)
    require(opposite == 3-branch)
    u = normalized(half(sub(*previous[:2])))[1]
    q0, r0 = fourth(first(u))
    q1, r1 = fourth(first(a))
    require((q0*r1-q1*r0) % 5 == nu)
    require((q0*r1+q1*r0) % 5 == first(u)**2*nu % 5)


def units():
    words = []
    for k, n in product(range(5), range(20)):
        w = mul(power_j(k), power(J, n))
        words.append(w)
        require((first(w), mean(w), V(w)) ==
                (pow(2, n, 5), (n+k) % 5, n % 5))
        require(all_pairs(w) == V(w))
        require(digits(h(w))[:3] == (first(w)**2 % 5, 0, V(w)*first(w)**2 % 5))
        require(V(law.bar(w)) == V(w))
        require(V(tuple(a+3 for a in w)) == V(w))
    require(len({digits(w)[:3] for w in words}) == 100)
    require(digits(T)[:3] == (4, 0, 4) and digits(h(I))[:3] == (4, 0, 1))
    require(digits(power(J, 10))[:3] == digits(neg(one))[:3])
    for x, y in product(words, repeat=2):
        require(V(mul(x, y)) == (V(x)+V(y)) % 5)
        require(mean(mul(x, y)) == (mean(x)+mean(y)) % 5)
    for k in (1, 2, 3):
        def orbit(w):
            return min(digits(mul(u, w))[:k] for u in roots)
        seq = [orbit(power(J, n)) for n in range(20)]
        d = len(set(seq))
        require(d == (2, 2, 10)[k-1] and all(seq[n] == seq[n % d] for n in range(20)))
        choices = [a for a in range(1, d+1) if d % a == 0 and 2 % a]
        print("digits, phase orbits, admissible label counts", k, d, choices)
        require(choices == ([5, 10] if k == 3 else []))
    return words


def controls(words):
    # The 500 units modulo pi^4 test the extra digit.
    full = [add(w, times(i, power(pi, 3))) for w in words for i in range(5)]
    require(len({digits(w) for w in full}) == 500)

    def other(w):
        return (V(w)+third(w)**2) % 5
    for w in full:
        require(other(mul(J, w)) == (other(w)+1) % 5)
        require(other(mul(I, w)) == (other(w)-1) % 5)
        require(other(mul(j, w)) == other(neg(w)) == other(law.bar(w)) == other(w))
    w = add(times(2, one), j)
    require(V(w) == V(power(J, 3)) == 3 and third(w) == 1)
    require(other(w) != other(power(J, 3)))
    # J^2 = -rho*(-T); powers of -T approach 1 in the pi layers.
    require(mul(J, J) == mul(rho, T))
    for n in range(5):
        require(normalized(sub(power(neg(T), 5**n), one))[0] == 2+4*n)
    print("fourth digit control and five relative depths: OK")


def transitions(words):
    # For every normalized material input use both active branches and
    # all ten relative phases. Scale the whole row by the same pi power.
    count = 0
    for u, phase, branch in product(words, roots, (1, 2)):
        v = mul(phase, mul(J if branch == 1 else I, u))
        x = split_row(u, v)
        for depth in range(4):
            out, tag = collision(x)
            require(tag == branch)
            compare(out, tag)
            x = tuple(mul(pi, a) for a in x)
            count += 1
    print("active transitions including common pi powers", count)

    # Two equal-cost active alternatives. Match all local words through pi^2.
    a, b = split_row(J, one), split_row(I, neg(rho))
    start = (a, b, law.blank, law.blank)
    for p in range(2):
        after, tags, mid = law.tick((start, p))
        require(mid == start and tags == (2, 1, 0, 0))
        require(law.tick(after)[0] == (start, p))
        x, y = after[0][:2]
        require(x[:2] == y[:2] and [law.q(w) for w in x] == [law.q(w) for w in y])
        require(all(digits(u)[:2] == digits(v)[:2] for u, v in zip(x, y)))
        require(digits(x[2])[2] != digits(y[2])[2])
        require(V(x[2]) == 1 and V(y[2]) == 4)
        for s in range(6):
            require(normalized(sub(x[2], y[2]))[0] == s+2)
            compare(x, 2)
            compare(y, 1)
            x, y = tuple(mul(pi, w) for w in x), tuple(mul(pi, w) for w in y)
    for n in range(1, 11):
        # Even guards still pass. Matching any prescribed finite prefix
        # with a nonresonant lift cannot certify that the step was active.
        idle = split_row(one, times(1+5**n, J))
        require(collision(idle) == (idle, 0))
        require(normalized(sub(idle[2], J))[0] == 4*n)
    print("same two digits, opposite pasts, fixed-prefix idle lifts: OK")


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--canon", type=Path)
    args = cli.parse_args()
    if args.canon:
        law.baseline = runpy.run_path(str(args.canon))
    words = units()
    controls(words)
    transitions(words)
    print("OK")


if __name__ == "__main__":
    main()
