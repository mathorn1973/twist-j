#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Exploratory, NON-CANONICAL. Exact single-site preparation and receiver words."""
import argparse
from collections import defaultdict
from itertools import product
from math import isqrt
from pathlib import Path
import runpy

import check as law
from check import (require, zero, one, blank, add, sub, mul, times, neg,
                   q, h, power_j, roots, rho, J, I, K, L, T)


def minimum():
    # Unit-cost shells. The coefficient bound follows from 2 q >= sum a_i^2.
    radius = isqrt(2*3)
    words = [v+(0,) for v in product(range(-radius, radius+1), repeat=4)]
    require(min(q(x) for x in words if x != zero) == 2)
    require({x for x in words if q(x) == 2} == set(roots))
    for gain in (J, I):
        require(q(gain) == 3)
        require({x for x in words if h(x) == h(gain) and q(x) <= 3} ==
                {mul(gain, u) for u in roots})
    return [(times(2, mul(gain, u)), times(-2, mul(gain, u)), times(4, v), zero)
            for gain, u, v in product((J, I), roots, roots)]


def transport(g, nx, ny, p, back=False):
    rows = [list(r) for r in g]
    for i in range(4):
        across = i == 3
        n, m = (nx, ny) if across else (ny, nx)
        for a, b in product(range(p, n, 2), range(m)):
            t = (a+1) % n
            u, v = (a*ny+b, t*ny+b) if across else (b*ny+a, b*ny+t)
            rows[u][i], rows[v][i] = law.pair(g[u][i], g[v][i], back)
    return tuple(map(tuple, rows))


def trace(src, nx=4, ny=4, p=0, cuts=None):
    start = (src,) + (blank,)*(nx*ny-1)
    g = start
    ledger = law.accounts(g)
    require(ledger[-1] == 56)
    y = 1 if p == 0 else ny-1
    records, support = [], set()
    for t in range(1, 51):
        bit = p ^ ((t-1) % 2)
        mid = transport(g, nx, ny, bit)
        out, hits = law.collide(mid)
        require(ledger == law.accounts(mid) == law.accounts(out))
        require(law.collide(out)[0] == mid and transport(mid, nx, ny, bit, True) == g)
        for grid in (mid, out):
            for idx, row in enumerate(grid):
                if row != blank:
                    a, b = divmod(idx, ny)
                    support.add((a if a <= nx//2 else a-nx, b if b <= ny//2 else b-ny))
        if cuts is not None:
            cuts.append((out[0], out[y], bit ^ p))
        records.append((out[y][2], hits[y], sub(out[y][3], mid[y][3]), mid[y][2]))
        g = out
        if g == start and t % 2 == 0:
            break
    require(g == start and t == (34 if ny == 2 else 50))
    if nx >= 4 and ny >= 4:
        sign = (-1)**p
        require(support == {(0, 0), (0, 1), (0, -1), (-sign, 0)}, support)
    return tuple(records)


def rotate_records(seq, phase):
    return tuple((mul(phase, w), b, mul(phase, delta), mul(phase, pre))
                 for w, b, delta, pre in seq)


def turn(pair, u):
    return tuple(mul(u, x) for x in pair)


def ambiguity(rows, pre=False):
    sessions = [rotate_records(seq, v) for seq in rows for v in roots]
    sets = []
    for length in (1, 2, 3):
        seen = defaultdict(set)
        for seq in sessions:
            for pos, (_, hit, delta, _) in enumerate(seq):
                history = tuple(seq[pos-offset][3 if pre else 0]
                                for offset in reversed(range(length)))
                seen[history].add((hit, delta))
        sets.append((len(seen), sum(len(s) > 1 for s in seen.values())))
        if length == 2:
            pairs = seen
    return sets, pairs


def project(words, p):
    # A full list of one-coordinate O-linear readings of a given prime size,
    # modulo a nonzero output scalar. Include the direction (0,1).
    def ev(w, r):
        return sum(a*pow(r, i, p) for i, a in enumerate(w)) % p
    require(all(p % n for n in range(2, isqrt(p)+1)))
    answer = {}
    for r in range(2, p):
        if pow(r, 5, p) != 1:
            continue
        points = {(ev(x, r), ev(y, r)) for x, y in words}
        sizes = [len({(a+c*b) % p for a, b in points}) for c in range(p)]
        sizes.append(len({b for a, b in points}))
        answer[r] = max(sizes)
    return answer


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--all", action="store_true",
                     help="also replay each minimizing seed on 4 by 4 for both bits")
    cli.add_argument("--canon", type=Path, help="v121 h3-referenced-record/verify.py")
    args = cli.parse_args()
    if args.canon:
        law.baseline = runpy.run_path(str(args.canon))
    seeds = minimum()
    require(len(set(seeds)) == 200)
    records, compact = [], []
    for gain in (J, I):
        seed = times(2, gain), times(-2, gain), times(4, one), zero
        seq = trace(seed, 6, 6)
        for nx, ny, p in ((4,4,0), (4,4,1), (2,4,0), (2,6,1), (8,8,0)):
            require(trace(seed, nx, ny, p) == seq)
        records.append(seq)
        compact.append(trace(seed, 2, 2))
        require([i+1 for i, x in enumerate(seq) if x[1]] == list(range(1, 9)))
        for k in range(1, 5):
            u = sub(one, power_j(2*k))
            a, b = mul(add(one, gain), u), times(2, u)
            tag = 2 if gain == J else 1
            require(seq[2*k-2] == (a, tag, sub(b, a), b))
            require(seq[2*k-1] == (b, 3-tag, sub(a, b), a))
            if k == 2:
                require(u == L)
        require(all((q(w) > 10) == bool(hit) for w, hit, _, _ in seq))
        tail = [zero, zero]
        for factor in (J, neg(mul(power_j(3), I)), neg(mul(power_j(4), I)),
                       mul(power_j(3), J)):
            for k in range(1, 6):
                tail.extend([mul(factor, sub(one, power_j(2*k)))] * 2)
        require(tail == [row[0] for row in seq[8:]])
        for _, hit, delta, _ in seq:
            require(bool(hit) == bool(delta != zero))
    if args.all:
        for i, s in enumerate(seeds):
            expected = rotate_records(records[i//100], roots[i % 10])
            for p in (0, 1):
                require(trace(s, 4, 4, p) == expected, i, p)
        print("direct seed/bit trials:", 2*len(seeds))
    stats, pairs = ambiguity(records)
    print("post-B: (histories, ambiguous)", stats)
    print("pre-B: ", ambiguity(records, True)[0])
    print("height two:", ambiguity(compact)[0])
    require(not any(len(v) != 1 for v in pairs.values()))
    outputs = {next(iter(v)) for v in pairs.values()}
    print("answers, changes:", len(outputs), len({d for _, d in outputs}))
    require((len(outputs), len({d for _, d in outputs})) == (61, 31))
    # Explicit first-order alias: J at tick one vs I at tick three.
    x, y = records[0][0], records[1][2]
    require(x[0] == y[0] and x[1] != y[1] and x[2] == neg(y[2]) != zero)
    pools = [set(ambiguity([seq])[1]) for seq in records]
    require(pools[0] | pools[1] == set(pairs))
    print("separate, common, union:", *(len(a) for a in pools),
          len(pools[0] & pools[1]), len(pairs))
    reps = {min(turn(z, v) for v in roots): next(iter(answer))[0] != 0
            for z, answer in pairs.items()}
    require(reps[(zero, zero)] is False)
    require(all(len({turn(z, v) for v in roots}) == 10
                for z in reps if z != (zero, zero)))
    print("orbits: active, inactive nonzero, zero:", sum(reps.values()),
          len(reps)-1-sum(reps.values()), 1)
    # A phase is a dimension of the complete future, not just a window.
    streams = [tuple((b, delta) for w, b, delta, _ in rotate_records(seq, v))
               for seq in records for v in roots]
    shifted = {s[t:]+s[:t] for s in streams for t in range(len(s))}
    require(len(shifted) == 1000)
    print("different infinite answer sequences:", len(shifted))
    p = len(pairs)
    print("largest linear images:", project(pairs, p))
    require(max(project(pairs, p).values()) < p)
    require(stats == [(91, 30), (271, 0), (390, 0)])
    require(ambiguity(records, True)[0][1] == (271, 10))
    require(ambiguity(compact)[0][1][0] == 270)
    print("OK")


if __name__ == "__main__":
    main()
