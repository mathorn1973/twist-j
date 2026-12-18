#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NON-CANONICAL. Two coupled return phases on the Q=56 family."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import argparse
import runpy

import check as law
from check import (add, sub, mul, neg, times, zero, one, blank, J, I, rho,
                   power_j, roots, require, accounts, collide, q)
from seed import transport
from observer import ell


def v(k):
    return add(one, power_j(2*k))


def u(k):
    return sub(one, power_j(2*k))


def predicted(t, G, alpha, beta, nx, ny, p):
    a, i = divmod(t % 50, 10)
    k = (i+1)//2
    A, B = add(one, G), sub(one, G)
    grid = [blank]*(nx*ny)
    X, Y, Z, H = 0, (ny-1 if p else 1), (1 if p else ny-1), (1 if p else nx-1)*ny

    def row(d, c, e=zero):
        d = mul(alpha, d)
        return d, neg(d), mul(beta, c), mul(beta, e)

    def open_row(w):
        return row(w, mul(A, w), mul(B, w))

    def closed_row(w):
        return row(mul(G, w), times(2, w))

    grid[Z] = row(u(a), mul(A, u(a)))
    grid[H] = row(zero, zero, mul(B, u(a)))
    if i == 0:
        grid[X] = closed_row(v(a))
    elif i == 9:
        grid[X] = open_row(v(a))
    elif a == 0:
        form = open_row if i % 2 else closed_row
        grid[X], grid[Y] = form(v(k)), form(u(k))
    else:
        grid[X] = row(mul(G, v(a)), mul(v(a), v(k)))
        grid[Y] = row(zero, mul(v(a), u(k)))
    return tuple(grid)


def digit(x):
    return ell(x)*pow(sum(x), -1, 5) % 5


def rad(r):
    return add(r[2], r[3])


def replay(G, alpha, beta, nx, ny, p):
    # Only the launch is prescribed. Every later field is computed by H3.
    a0 = times(2, mul(alpha, G))
    R = times(4, beta)
    start = ((a0, neg(a0), R, zero),)+(blank,)*(nx*ny-1)
    y = ny-1 if p else 1
    g = start
    book = accounts(g)
    a, k, b = 0, 0, 1
    require(g == predicted(0, G, alpha, beta, nx, ny, p))
    changes, answers = [], []
    for t in range(1, 51):
        before = add(rad(g[0]), rad(g[y]))
        carry = int(not b and k == 0)
        mid = transport(g, nx, ny, (t-1) % 2 ^ p)
        g, tags = collide(mid)
        require(g == predicted(t, G, alpha, beta, nx, ny, p), G, t)
        require(accounts(g) == book == accounts(mid))
        require((g == start and t % 2 == 0) == (t == 50))
        answers.append((tags[y], sub(g[y][3], mid[y][3])))
        xw, yw = rad(g[0]), rad(g[y])
        A = add(xw, yw)
        a, k, b = (a+carry) % 5, (k+b) % 5, 1-b
        require((before != A) == bool(carry))
        require(sub(xw, yw) == mul(power_j(2*k), A))
        require(sub(times(2, A), R) == mul(power_j(2*a), R))
        require((digit(R)-digit(A)) % 5 == a and sum(A) % 5 == sum(R) % 5 != 0)
        require(ell(yw)*pow(sum(xw), -1, 5) % 5 == k)
        require(10*a+(2*k+b-1) % 10 == t % 50)
        require((g[y] == blank) == (k == 0))
        require((q(A) == 32) == (a == 0))
        if carry:
            require(sub(A, mul(rho, before)) == mul(times(2, beta), u(1)))
            changes.append(t)
    require(changes == [10, 20, 30, 40, 50])
    require(answers[7][0] != 0 and all(r == (0, zero) for r in answers[8:]))
    if G == J and beta == one:
        require(answers[7] == (1, (-1, 0, 1, 0, 0)))
    for i in (8, 18):
        delay = next(d for d in range(1, 51) if answers[(i+d-1) % 50][0])
        require(delay == 51-i)


def observations():
    fields = {}
    for beta, t in product(roots, range(50)):
        g = predicted(t, J, one, beta, 4, 4, 0)
        fields[beta, t] = rad(g[0]), rad(g[1])

    def classes(offsets, parity=False, extra=False):
        groups = defaultdict(set)
        for beta, t in fields:
            key = tuple(fields[beta, (t+i) % 50] for i in offsets)
            if parity:
                key += (t % 2,)
            if extra:
                key += (digit(times(4, beta)),)
            groups[key].add((t, beta))
        return groups

    def size(g):
        return len(g), sum(len(v) > 1 for v in g.values())
    require(size(classes([0], True)) == (300, 200))
    require(size(classes([0], True, True)) == (500, 0))
    edges = set()
    for values in classes([0], True).values():
        if len(values) > 1:
            (t, beta), (s, gamma) = values
            require(t != s)
            edges.add(frozenset((beta, gamma)))
    require(edges == {frozenset((a, b)) for a, b in product(roots, repeat=2)
                      if a != b and sum(a) % 5 == sum(b) % 5})
    require(len(edges) == 20)
    require(size(classes(range(10))) == (480, 20))
    require(size(classes(range(11))) == (500, 0))
    first = {}
    for n in range(1, 12):
        for values in classes(range(n)).values():
            if len(values) == 1:
                first.setdefault(next(iter(values)), n)
    require(len(first) == len(fields) == 500)
    require(all(n == (2 if t < 10 else 11-t % 10) for (t, beta), n in first.items()))
    require(size(classes(range(50))) == (500, 0))
    print("first sufficient lengths:",
          [(n, list(first.values()).count(n)) for n in range(2, 12)])
    two = [d for d in range(1, 26) if size(classes((0, d)))[1] == 0]
    given = [d for d in range(1, 26) if size(classes((0, d), True))[1] == 0]
    require(two == list(range(11, 26, 2)) and given == list(range(10, 26)))
    require(all(fields[one, t] == fields[rho, t+30] for t in range(10, 20)))
    print("initial reference conflicts:", len(edges))
    print("sufficient two-sample gaps up to 25, without/with matching:", two, given)


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--all", action="store_true")
    cli.add_argument("--canon", type=Path)
    opt = cli.parse_args()
    if opt.canon:
        law.baseline = runpy.run_path(str(opt.canon))
    for gain, p, (nx, ny) in product((J, I), range(2), ((2, 4), (4, 4), (6, 6))):
        replay(gain, one, one, nx, ny, p)
    if opt.all:
        for g, x, y, p in product((J, I), roots, roots, range(2)):
            replay(g, x, y, 4, 4, p)
        print("all 400 launch/matching choices on 4 by 4")
    observations()
    print("OK")


if __name__ == "__main__":
    main()
