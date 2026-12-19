#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NON-CANONICAL. Minimum active rows and the two smallest moving families."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import isqrt
from pathlib import Path
import argparse
import runpy

import check as law
from check import (add, sub, mul, times, neg, h, q, zero, one, blank, roots,
                   J, I, require, power_j, even, half)
from local import first, fourth, oscillator
from observer import ell
from seed import transport


def row(a, b, c, d, mobile):
    other = 2 if mobile < 2 else 0
    u = [zero]*4
    u[mobile], u[mobile ^ 1], u[other], u[other+1] = a, b, c, d
    return tuple(u)


def shapes(cost, slot, g, u, v):
    centre = u if cost == 14 else zero
    a, b = mul(g, u), mul(g, v)
    store = row(add(centre, a), sub(centre, a), v, neg(v), slot)
    ready = row(add(centre, u), sub(centre, u), b, neg(b), slot)
    remote = row(neg(u) if cost == 12 else zero, zero, zero, zero, slot)
    return store, ready, remote


def shell():
    r = isqrt(14)
    small = [x+(0,) for x in product(range(-r, r+1), repeat=4) if q(x+(0,)) <= 7]
    require(Counter(map(q, small)) == {0: 1, 2: 10, 3: 20, 5: 20, 7: 60})
    live = {}
    for d, f in product(small, repeat=2):
        if q(d)+q(f) > 7:
            continue
        x = law.split_row(d, f)
        y, tag = law.collision(x)
        if tag:
            live[x] = y
            oscillator(x, y, tag)
            require(q(d)+q(f) == 5 and all(not even(a) for a in x))
            require(law.collision(y) == (x, 3-tag))
    expected = {word for g, u, v in product((J, I), roots, roots)
                for word in shapes(10, 0, g, u, v)[:2]}
    require(len(live) == 400 and set(live) == expected)
    for basis in live:
        d, f = basis[0], basis[2]
        if q(d) != 3:
            continue
        a, b, c, e = live[basis]
        q1, r1 = fourth(first(a))
        q0, r0 = fourth(first(d))
        require(q0 == r1 == 0 and a == neg(b) and c == neg(e))
        require(q(a) == 2 and h(c) == h(d) and h(a) == h(f))
        require(q1*r0 == (1 if h(c) == h(J) else -1))
        require(law.collision(live[basis])[0] == basis)

    moving, all14 = set(), set()
    for x in live:
        for i, centre in product((0, 2), roots):
            z = list(x)
            z[i], z[i+1] = add(z[i], centre), add(z[i+1], centre)
            src = tuple(z)
            all14.add(src)
            other, tag = law.collision(src)
            require(tag and law.accounts((src,))[-1] == 14)
            if any(w != zero and even(w) for w in src+other):
                moving.add(src)
    launch = {word for s, g, a, b in product(range(4), (J, I), roots, roots)
              for word in shapes(14, s, g, a, b)[:2]}
    require(len(all14) == 8000 and len(moving) == 1600 and moving == launch)
    # For an extra cost-two word on an aligned contact, among all 400
    # minimum active rows only a matched phase with opposite sign moves.
    aligned = set()
    for x, i, y in product(live, range(4), roots):
        if law.pair(x[i], y) != (x[i], y):
            require(x[i] == neg(y))
            aligned.add((x, i, y))
    require(len(aligned) == 800)
    require(aligned == {(shapes(12, s, g, a, b)[1], s, neg(a))
                        for s, g, a, b in product(range(4), (J, I), roots, roots)})
    print("centred active", len(live), "aligned at 12", len(aligned),
          "one-site active at 14", len(all14), "moving", len(moving))


def local_phase(x, slot):
    # Current X alone. The input does not contain the remote site or time.
    def difference(v):
        return sub(v[slot], v[slot ^ 1])
    w = difference(x)
    a, b = fourth(first(w)*3 % 5)
    if b:
        out, tag = law.collision(x)
        require(tag)
        w = difference(out)
    return -ell(w)*pow(first(w), -1, 5) % 5, (a, b)


def run(cost, slot, gain, alpha, beta, n, bit):
    a, b, remote = shapes(cost, slot, gain, alpha, beta)
    # Start at the stored state. The next matching after its B meets Y.
    nx = n if slot == 3 else 2
    ny = 2 if slot == 3 else n
    y = (1 if bit else n-1)*(ny if slot == 3 else 1)
    start = [blank]*(nx*ny)
    start[0], start[y] = a, remote
    start = tuple(start)
    ledger = law.accounts(start)
    require(ledger[-1] == cost)
    k_values = [0, 0]+[k for k in range(1, 5) for _ in range(1 if n == 2 else 2)]
    m = -ell(alpha)*pow(first(alpha), -1, 5) % 5
    signature, phase, sites = [], [], []
    grid = start
    for t, k in enumerate(k_values):
        if t == 0:
            x, w = a, remote
        elif t == 1:
            x, w = b, remote
        else:
            delta = mul(power_j(2*k), alpha)
            z = alpha if cost == 14 else zero
            x = row(add(z, delta), sub(z, alpha), b[2 if slot < 2 else 0],
                    b[3 if slot < 2 else 1], slot)
            w = row(sub(z, delta), zero, zero, zero, slot)
        require(grid[0] == x and grid[y] == w)
        require(all(u == blank for i, u in enumerate(grid) if i not in (0, y)))
        digit, signs = local_phase(grid[0], slot)
        require(digit == (m+k) % 5 and bool(signs[1]) == (t == 0))
        sites.append(x)
        phase.append(digit)
        signature.append(signs)
        if t > 0:
            require(grid != start)
        p = bit ^ (t % 2)
        mid = transport(grid, nx, ny, p)
        out, tags = law.collide(mid)
        require(transport(mid, nx, ny, p, True) == grid and law.collide(out)[0] == mid)
        require(law.accounts(mid) == ledger == law.accounts(out))
        require(not any(tags[1:]) and bool(tags[0]) == (t in (0, len(k_values)-1)))
        oscillator(grid[0], out[0], tags[0])
        grid = out
    require(grid == start)
    require(signature[1:] == signature[:0:-1])
    require(len(set(signature[1:])) == 1)
    for i in range(len(phase)):
        require((phase[i]-phase[i-1]) % 5 in (0, 1))
        require((phase[i]-phase[i-2]) % 5 in (1, 2))
    return tuple(phase), tuple(sites)


def first_sufficient(cases):
    # Fix geometry and moving rail. No time, gain, phases or matching input.
    for (cost, slot, n), seqs in cases.items():
        require(len(seqs) == 200)
        positions = [(s, i) for s in seqs for i in range(len(s))]
        first_at = {}
        for length in (1, 2, 3):
            groups = defaultdict(list)
            for s, i in positions:
                groups[tuple(s[(i+t) % len(s)] for t in range(length))].append((s, i))
            for group in groups.values():
                if len(group) == 1:
                    first_at.setdefault(group[0], length)
        require(len(first_at) == len(positions))
        # Distinct positions have distinct three-cut records. By periodicity
        # all of their infinite futures are different as well.
        for (s, i), t in first_at.items():
            expected = (1 if i < 2 or (cost == 12 and n == 2)
                        else 3 if cost == 14 and n > 2 and i % 2 == 0 else 2)
            require(t == expected)
            if cost == 14 and i >= 2:
                total = lambda x: add(x[slot], x[slot ^ 1])
                start = total(s[i])
                require(all(total(s[(i+j) % len(s)]) == start for j in range(t-1)))
                finish = total(s[(i+t-1) % len(s)])
                require(finish != start)
                require(sub(finish, mul(law.rho, start)) == mul(law.K, half(total(s[0]))))
        if slot == 0:
            print("Q, axis, first sufficient lengths", cost, n, dict(Counter(first_at.values())))


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--all", action="store_true", help="all independent signed phases")
    cli.add_argument("--canon", type=Path, help="v121 H3 verifier")
    args = cli.parse_args()
    if args.canon:
        law.baseline = runpy.run_path(str(args.canon))
    # The local rules are pure, including their optional baseline comparisons.
    law.pair = lru_cache(maxsize=None)(law.pair)
    law.collision = lru_cache(maxsize=None)(law.collision)
    shell()
    phases = roots if args.all else (one,)
    cases = defaultdict(set)
    paths = set()
    count = 0
    for case in product((12, 14), range(4), (J, I), phases, phases, (2, 4), range(2)):
        path, sites = run(*case)
        paths.add(path)
        cases[case[0], case[1], case[5]].add(sites)
        count += 1
    if args.all:
        first_sufficient(cases)
    for n in (2, 3):
        words = {tuple(s[i-j] for j in range(n)) for s in paths for i in range(len(s))}
        common = {w for w in words if w[::-1] in words}
        require(bool(common) == (n == 2) and all(len(set(w)) == 1 for w in common))
    print("direct cycles including both axis sizes and both matchings", count)
    print("forward and reversed local digit windows separate at three cuts")
    print("OK")


if __name__ == "__main__":
    main()
