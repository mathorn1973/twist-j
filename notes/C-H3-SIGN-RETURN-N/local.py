#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NON-CANONICAL. Universal local readings of H3, at the C and B cuts."""
from itertools import product
import argparse
from pathlib import Path
import runpy

import check as law
from check import (one, zero, J, I, K, times, mul, sub, add, neg,
                   require, pair, collision, roots, blank)


def first(w):
    return sum(w) % 5


def residues(row):
    a, b, c, d = map(first, row)
    return tuple(3*u % 5 for u in (a+b, c+d, a-b, c-d))


def fourth(d):
    # No clock at d=0. The coefficient pair stands for q + i r.
    require(d in (1, 2, 3, 4))
    return {1: (1, 0), 2: (0, 1), 4: (-1, 0), 3: (0, -1)}[d]


def oscillator(before, after, branch):
    m, a, d, f = residues(before)
    n, b, u, v = residues(after)
    require((m, a) == (n, b))
    require((u, v) == (d*(1, 2, 3)[branch] % 5, f*(1, 3, 2)[branch] % 5))
    require(d*f % 5 == u*v % 5)
    if branch:
        require((d*d+f*f) % 5 == 0)
    if d == 0:
        require(u == 0)
        return
    q0, r0 = fourth(d)
    q1, r1 = fourth(u)
    x, y = q0+r0, q0-r0
    X, Y = q1+r1, q1-r1
    S = q0*r1+q1*r0
    omega = q0*r1-q1*r0
    require((X*x-Y*y)//2 == S and S == x*y*omega)
    require(omega == (0, 1, -1)[branch] and (x*y-X*Y)//2 == S*omega)
    require(d*d % 5 == (x*y) % 5)
    if r0:
        require(S == r0*q1)


def move(s, branch):
    m, a, d, f = s
    return m, a, d*(1, 2, 3)[branch] % 5, f*(1, 3, 2)[branch] % 5


def lift(m, a, d, f):
    return tuple(times(i, one) for i in (m+d, m-d, a+f, a-f))


def active_lift(s, branch):
    m, a, d, f = s
    x = times(d or 5, one)
    y = mul(J if branch == 1 else I, x)
    if first(y) != f:
        y = neg(y)
    u, v = times(m, one), times(a, one)
    return add(u, x), sub(u, x), add(v, y), sub(v, y)


def key(s, colors):
    m, a, d, f = s
    if (d*d+f*f) % 5 or colors == 3:
        return s
    if colors == 2:
        return min(s, move(move(s, 1), 1))
    return min(s, move(s, 1), move(s, 2), move(move(s, 1), 1))


def all_states():
    states = list(product(range(5), repeat=4))
    arrows = []
    for s in states:
        row = lift(*s)
        idle = (*row[:2], add(row[2], times(5, one)), row[3])
        require(residues(row) == residues(idle) == s)
        require(collision(idle) == (idle, 0))
        arrows.append((s, 0, s))
        m, a, d, f = s
        if (d*d+f*f) % 5 == 0:
            for branch in (1, 2):
                w = active_lift(s, branch)
                out, tag = collision(w)
                require(tag == branch and residues(w) == s)
                oscillator(w, out, tag)
                require(residues(out) == move(s, tag))
                arrows.append((s, branch, move(s, tag)))
    require(len(arrows) == 625+2*225)
    for colors, size in [(3, 625), (2, 525), (1, 475)]:
        nxt = {}
        for s, t, u in arrows:
            op = t if colors == 3 else bool(t) if colors == 2 else 0
            v = key(u, colors)
            require(nxt.setdefault((key(s, colors), op), v) == v)
        require(len({key(s, colors) for s in states}) == size)
        require(len({key(s, colors) for s in states if s[0] == 0}) == size//5)
        # Lower-bound identifications over the two possible active lifts.
        for s in states:
            if (s[2]**2+s[3]**2) % 5 == 0:
                if colors < 3:
                    require(key(move(s, 1), colors) == key(move(s, 2), colors))
                if colors == 1:
                    require(key(s, colors) == key(move(s, 1), colors))
        print("B inputs", colors, "universal classes", size, "zero material centre", size//5)

    for x, a in product((zero, *roots, J, I, K), repeat=2):
        y = add(x, times(2, a))
        u, v = pair(x, y)
        require(u == add(x, mul(K, a)) and first(x) == first(u))
        require(pair(u, v, True) == (x, y))


def witness():
    # A single legal step from two occupied sites. Each site attains the
    # lower bound separately when the other one is removed.
    x = law.split_row(J, one)
    y = law.split_row(I, one)
    for bit in (0, 1):
        g = (x, y, blank, blank)
        state, tags, mid = law.tick((g, bit))
        require(mid == g and law.accounts(g)[-1] == 20)
        require(state[0] == (law.split_row(one, J), law.split_row(one, I), blank, blank))
        require(tags == (2, 1, 0, 0) and law.tick(state)[0] == (g, bit))
        for site in (0, 1):
            oscillator(mid[site], state[0][site], tags[site])
        for row in (x, y):
            single = ((row, blank, blank, blank), bit)
            result = law.tick(single)[0]
            require(law.accounts(single[0])[-1] == 10 and law.tick(result)[0] == single)
    # A fixed background can convert the sign of a balanced cut into a
    # later difference of hit decisions.
    for sign, bit in product((1, -1), range(2)):
        s = law.prepare(times(sign, one), 1, bit)
        middle, first_tags, _ = law.tick(s)
        require(first_tags[0] == 1 and fourth(residues(middle[0][0])[2]) == (0, sign))
        out, next_tags, mid = law.tick(middle)
        require(next_tags[1] == (2 if sign == 1 else 0))
        require(mid[1][0] == (law.L if sign == 1 else zero))
        require(law.back(out) == middle)
    print("two real cuts, equal material output and opposite stored signs: OK")


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--canon", type=Path, help="pinned v121 H3 verifier")
    args = cli.parse_args()
    if args.canon:
        law.baseline = runpy.run_path(str(args.canon))
    all_states()
    witness()
    print("OK")


if __name__ == "__main__":
    main()
