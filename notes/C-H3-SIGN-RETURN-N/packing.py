#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# NON-CANONICAL · L1 · exploratory check with prior result exposure.
"""Finite quotient tests for the ordered CLK histories in seed.py."""
from itertools import product
from math import isqrt

from check import I, J, one, zero, neg, times, require, mul, add
from seed import trace, ambiguity


def primes(limit):
    return [p for p in range(11, limit+1, 10)
            if all(p % k for k in range(2, isqrt(p)+1))]


def split(rows, n):
    """Linear directions over a split field or a local Z/(11^2)."""
    def ev(w, r):
        return sum(a*pow(r, i, n) for i, a in enumerate(w)) % n
    for r in range(2, n):
        if sum(pow(r, i, n) for i in range(5)) % n:
            continue
        x = [ev(a, r) for a, _ in rows]
        y = [ev(b, r) for _, b in rows]
        for k in range(n):
            yield (r, 1, k), [(a+k*b) % n for a, b in zip(x, y)]
        for k in range(0, n, 11 if n == 121 else n):
            yield (r, k, 1), [(k*a+b) % n for a, b in zip(x, y)]


def inert(rows, n):
    """O/2, O/3 or the length-two ring O/4."""
    for rev in (False, True):
        for s in product(range(n) if not rev else range(0, n, 2 if n == 4 else n),
                         repeat=4):
            vals = []
            for a, b in rows:
                x, y = (b, a) if rev else (a, b)
                vals.append(tuple(t % n for t in add(x, mul(s+(0,), y))[:4]))
            yield (rev, s), vals


def degree_two(rows):
    """Two residue fields above 19. Use i^2=-1 and one root per conjugate pair."""
    def plus(a, b):
        return (a[0]+b[0]) % 19, (a[1]+b[1]) % 19

    def prod(a, b):
        return (a[0]*b[0]-a[1]*b[1]) % 19, (a[0]*b[1]+a[1]*b[0]) % 19

    def ev(w, r):
        z = (0, 0)
        for c in reversed(w):
            z = plus(prod(z, r), (c, 0))
        return z

    for r in product(range(19), range(1, 10)):
        if ev([1]*5, r) != (0, 0):
            continue
        pts = [(ev(x, r), ev(y, r)) for x, y in rows]
        yield (r, None), [b for a, b in pts]
        for k in product(range(19), repeat=2):
            yield (r, k), [plus(a, prod(k, b)) for a, b in pts]


def paired(left, right):
    right = list(right)
    for key, a in left:
        for tag, b in right:
            yield (key, tag), list(zip(a, b))


def main():
    records = [trace((times(2, g), times(-2, g), times(4, one), zero)) for g in (J, I)]
    _, cases = ambiguity(records)
    rows = list(cases)
    labels = [next(iter(a)) for a in cases.values()]
    require(all(len(a) == 1 for a in cases.values()))
    require(all(sum(x) % 5 == sum(y) % 5 == 0 for x, y in rows))
    require(len(set(labels)) == 61 and len(rows) == 271)

    def enough(values):
        lookup = {}
        for value, label in zip(values, labels):
            if lookup.setdefault(value, label) != label:
                return False
        return True

    # The full reduction modulo 2 and even its unprojected pair lose the sign.
    require(not enough([tuple(a % 2 for a in x+y) for x, y in rows]))
    counts = {}
    winners = {341: [], 451: []}

    def test(n, directions):
        count = 0
        for key, vals in directions:
            count += 1
            if n <= 341 and enough(vals):
                require(n == 341, n, key)
                winners[341].append((key, len(set(vals))))
            if len(set(vals)) == len(rows):
                require(n == 451, n, key)
                winners[451].append((key, len(set(vals))))
        counts[n] = counts.get(n, 0) + count

    for p in primes(451):
        if p >= 61:
            test(p, split(rows, p))
    test(81, inert(rows, 3))
    test(121, split(rows, 121))
    test(11*11, paired(split(rows, 11), split(rows, 11)))
    test(176, paired(split(rows, 11), inert(rows, 2)))
    test(256, inert(rows, 4))
    test(341, paired(split(rows, 11), split(rows, 31)))
    test(361, degree_two(rows))
    test(451, paired(split(rows, 11), split(rows, 41)))
    require(counts[81] == 82 and counts[176] == 48*17)
    require(counts[121] == 4*(121+11)+48**2)
    require(counts[256] == 272 and counts[361] == 724)
    require(len(winners[341]) == 2 and len(winners[451]) == 1)
    print("answer kernels", winners[341])
    print("lossless kernels", winners[451])

    def value(x, n, r):
        return sum(t*pow(r, i, n) for i, t in enumerate(x)) % n

    for n, r, k, size in [(341, 202, 321, 221), (341, 4, 98, 251), (451, 59, 61, 271)]:
        require(sum(r**i for i in range(5)) % n == 0)
        vals = [(value(x,n,r) + k*value(y,n,r)) % n for x, y in rows]
        require(enough(vals) and len(set(vals)) == size)
        print("index, root, slope, occupied", n, r, k, size)
    print("OK")


if __name__ == "__main__":
    main()
