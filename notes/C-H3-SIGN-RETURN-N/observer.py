#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NON-CANONICAL. Information available at and around the H3 receiver."""
import argparse
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import runpy

import check as law
from check import (require, add, sub, mul, neg, half, even, q, h, zero, one,
                   power_j, J, I, T)
from seed import trace, minimum


def signs():
    states = list(product((-1, 1), repeat=2))

    def read(u, v):
        x, y = u
        a, b = v
        return (a*x+b*y)//2, (a*x-b*y)//2

    def z(u):
        x, y = u
        return complex((x+y)//2, (x-y)//2)

    for u, v in product(states, repeat=2):
        c, s = read(u, v)
        p = u[0]*u[1]
        require(z(v)*z(u) == complex(p*c, s))
        require(z(v)*z(u).conjugate() == complex(c, p*s))
        require(read(v, u) == (c, s) == read(neg(u), neg(v)))
        require(read(u[::-1], v[::-1]) == (c, -s))
        require(read(u, neg(v)) == (-c, -s))
        omega = p*s
        require(s*omega == (p-v[0]*v[1])//2)
        orbit = {(a, b) for a, b in ((u, v), (neg(u), neg(v)),
                                      (u[::-1], v[::-1]), (neg(u[::-1]), neg(v[::-1])))}
        if s == 0:
            require((v, u) in orbit)
        elif p == 1:
            require(((1, 1), (-1, 1)) in orbit)
        else:
            require(((-1, 1), (1, 1)) in orbit)
        if p == -1:
            require((c, s) == (z(u).imag*z(v).imag, z(u).imag*z(v).real))
        for w in states:
            a, b = read(v, w)
            require(read(u, w) == (c*a+s*b, c*b+s*a))
            if s and b:
                require((omega == v[0]*v[1]*b) == (b == -s) == (w == neg(u)))
    for domain, size in [(states, 4), ([s for s in states if sum(s) == 0], 2)]:
        require(len({tuple(read(u, v)[1] for v in states) for u in domain}) == size)


def real_coords(x):
    # x = m - d*(j + j^-1) = (m+d) + d*j^2 + d*j^3.
    a, b, c, e, f = x
    require(b == f == 0 and c == e)
    return a-c, c


def feedback():
    for m, d in product(range(-50, 51), repeat=2):
        x = m+d, 0, d, d, 0
        u, v = real_coords(mul(T, x))
        require((u, v) == (m+d, d+(m+d)))
        require(u*v-m*d == d*d+u*u)
        require((u*v > m*d) == bool(m or d))
        require(real_coords(mul(h(I), x)) == (2*m-d, d-m))


def ell(w):
    return -sum(i*a for i, a in enumerate(w)) % 5


def phase(x, y):
    # k read on the two CLK rails. Division here is only modulo five.
    require(sum(x) % 5 and not sum(y) % 5)
    k = ell(y)*pow(sum(x), -1, 5) % 5
    require(mul(add(x, y), power_j(2*k)) == sub(x, y))
    return k


def local_mode(w, eta):
    if q(w) <= 10:
        return False
    if even(w):
        return eta
    if q(w) == 15:
        return not eta
    require(q(w) in (20, 25))
    return q(w) == 20


def update(bit, w):
    if q(w) <= 10:
        return False
    if not even(w) and q(w) == 20:
        return True
    return bit


def verify_answer(w, bit, tag, delta):
    if q(w) <= 10:
        require(tag == 0 and delta == zero)
        return
    g = I if bit else J
    if even(w):
        require(tag == (2 if bit else 1))
        require(delta == mul(sub(g, one), half(w)))
    else:
        require(tag == (1 if bit else 2))
        require(mul(add(one, g), delta) == mul(sub(one, g), w))


def mark(w):
    if w == zero:
        return 0
    if even(w):
        return 1 + ell(w) % 2
    return 1 + int(q(w) == 15)


def single_rail_memory(pairs):
    by_current = defaultdict(dict)
    for (x, y), response in pairs.items():
        by_current[y][x] = response
    edges = {tuple(sorted((x, z))) for line in by_current.values()
             for x, z in product(line, repeat=2) if line[x] != line[z]}
    triangle = (zero, (-4, -2, -2, -2, 0), (-2, -2, -4, -2, 0))
    require(all(tuple(sorted((x, y))) in edges
                for x, y in product(triangle, repeat=2) if x != y))
    require(len(edges) == 60 and all(mark(x) != mark(y) for x, y in edges))
    require({mark(w) for w in by_current} == {0, 1, 2})
    print("previous-word conflict edges, minimum marks:", len(edges), 3)


def two_signs(records):
    # The positive generator here is a branch label, not a time order
    # imposed on arbitrary samples. Work inside a single active B.
    by_square, by_h, by_delta = (defaultdict(set) for _ in range(3))
    for tag, delta, f, g in records:
        r = mul(law.bar(law.rho), delta)
        require((f, g) == ((mul(J, r), r) if tag == 1 else (neg(r), neg(mul(J, r)))))
        require(mul(f, g) == mul(J, mul(r, r)))
        signed = mul(g, law.bar(f))
        require(signed == mul(law.bar(J) if tag == 1 else J, h(delta)))
        require(add(signed, law.reduce5(law.bar(signed))) == mul(T, h(delta)))
        require(h(delta) == (h(g) if tag == 1 else h(f)))
        require(h(delta) != (h(f) if tag == 1 else h(g)))
        require((tag, neg(delta), neg(f), neg(g)) in records)
        require((3-tag, neg(delta), g, f) in records)
        by_square[mul(delta, delta)].add((tag, delta))
        by_h[h(delta)].add((tag, delta))
        by_delta[delta].add(tag)
    expected = {mul(x, mul(G, law.K)) for x in law.roots for G in (I, one, J)}
    require(set(by_delta) == expected and all(v == {1, 2} for v in by_delta.values()))
    require(len(by_square) == 15 and all(len(s) == 4 for s in by_square.values()))
    require(len(by_h) == 3 and all(len(s) == 20 for s in by_h.values()))
    require({d for d in by_delta if q(d) == q(mul(J, d))} ==
            {mul(x, law.K) for x in law.roots})
    print("nonzero changes, squares, Hermitian values, signed branches:",
          len(by_delta), len(by_square), len(by_h), len(records))


def histories(exhaustive=False):
    words = defaultdict(set)
    side = defaultdict(set)
    scalar = defaultdict(set)
    pairs = {}
    modes, active = set(), set()
    projections = [defaultdict(set) for _ in range(5)]
    ledger = {}
    n = 0
    for idx, src in enumerate(minimum()):
        if not exhaustive and (idx//10) % 10:
            continue
        for p in ((0, 1) if exhaustive else (0,)):
            cuts = []
            seq = trace(src, p=p, cuts=cuts)
            require(len(seq) == len(cuts) == 50)
            key = idx//100, idx % 10
            bit = False
            sample = []
            for t, ((_, tag, delta, _), (X, Y, matching)) in enumerate(zip(seq, cuts), 1):
                y, x, a = Y[2], X[2], Y[0]
                w = (seq[t-2][0], y)
                require(y == seq[t-1][0])
                k = phase(x, y)
                require(k == ((t+1)//2) % 5)
                require((2*k + matching - 1 - t) % 5 == 0)
                eta = real_coords(h(a))[1] < 0
                bit = update(bit, y)
                require(bit == local_mode(y, eta) == (bool(tag) and idx >= 100))
                verify_answer(y, bit, tag, delta)
                if t in (19, 29, 39, 49):
                    pre_x, _ = law.collision(X)
                    require(tag == 0 and y == zero and w[0] != zero)
                    require(sub(pre_x[2], cuts[t-2][0][2]) == w[0])
                if idx < 100 and t in (2, 8):
                    require(tag == 1 and sub(*w) == delta)
                response = tag, delta
                words[y].add(response)
                side[y, eta].add(response)
                scalar[y, q(a)].add(response)
                modes.add((y, bit))
                require(pairs.setdefault(w, response) == response)
                signature = y, x, eta, matching
                projections[0][signature].add(w)
                for i in range(4):
                    projections[i+1][signature[:i]+signature[i+1:]].add(w)
                sample.append((y, tag, delta, k))
                if tag:
                    pre, inverse_tag = law.collision(Y)
                    f = half(sub(pre[2], pre[3]))
                    g = half(sub(Y[2], Y[3]))
                    require(inverse_tag == 3-tag and sub(f, g) == delta)
                    active.add((tag, delta, f, g))
                    m, d = real_coords(h(half(sub(Y[0], Y[1]))))
                    u, v = real_coords(h(half(sub(y, Y[3]))))
                    require((1 if d > v else 2) == tag and d != v)
                    require((m*d > u*v) == (tag == 1))
            require(not bit and ledger.setdefault(key, tuple(sample)) == tuple(sample))
            n += 1
    def stats(g):
        return len(g), sum(len(s) > 1 for s in g.values())
    results = [stats(g) for g in (words, side, scalar)]
    require(results == [(91, 30), (121, 0), (111, 10)] and len(modes) == 121)
    require(sum(map(len, words.values())) == 121 and len(ledger) == 20)
    loss = [stats(g) for g in projections]
    require(loss == [(410, 0), (190, 140), (162, 81), (370, 40), (330, 80)], loss)
    require(len(pairs) == 271)
    print("seed/bit runs:", n, "current, +bit, +scalar:", results)
    print("full signature, omit Y, X, eta, matching:", loss)
    single_rail_memory(pairs)
    two_signs(active)
    return tuple(ledger[k] for k in sorted(ledger)), pairs


def timeseries(streams, pairs):
    def summary(sequences, n):
        pool = {tuple(row[(t+i) % len(row)] for i in range(n))
                for row in sequences for t in range(len(row))}
        return len(pool), sum(w[::-1] in pool for w in pool)
    rows = [tuple(v[0] for v in r) for r in streams]
    forward = [summary(rows, n) for n in range(1, 6)]
    require(forward == [(91, 91), (271, 101), (390, 80), (420, 40), (450, 0)])
    require(summary(rows, 43)[0] == 990 and summary(rows, 44)[0] == 1000)
    controls = []
    for fn, limit in [(lambda a: min(a[0], neg(a[0])), 5),
                      (lambda a: h(a[0]), 43), (lambda a: q(a[0]), 47),
                      (lambda a: a[1:3], 43)]:
        r = {tuple(fn(v) for v in seq) for seq in streams}
        require(summary(r, limit-1)[1] and not summary(r, limit)[1])
        controls.append(limit)
    tags = {tuple(v[1] for v in r) for r in streams}
    require(summary(tags, 50) == (100, 100))
    require(all(pairs[w] == pairs[w[::-1]] for w in pairs if w[::-1] in pairs))
    print("length 1..5: windows and reversible observations:", forward)
    print("thresholds without sign, with h, with q, with response:", controls)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--canon", type=Path, help="v121 h3-referenced-record/verify.py")
    args = parser.parse_args()
    if args.canon:
        law.baseline = runpy.run_path(str(args.canon))
    signs()
    feedback()
    streams, pairs = histories(args.all)
    timeseries(streams, pairs)
    print("OK")


if __name__ == "__main__":
    main()
