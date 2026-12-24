#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""L1, NON-CANONICAL. H3 sign and return. Python 3.10+, standard library."""
from functools import lru_cache
from itertools import permutations, product
from math import gcd, isqrt
from pathlib import Path
import argparse
import runpy


def require(ok, *data):
    if not ok:
        raise ArithmeticError(data)


# Five cyclic slots. Subtract the last slot to use a unique representative.
def reduce5(v):
    return tuple(a - v[4] for a in v)


def power_j(i):
    return reduce5([int(k == i % 5) for k in range(5)])


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def times(n, x):
    return tuple(n * a for a in x)


def neg(x):
    return times(-1, x)


def even(x):
    return all(a % 2 == 0 for a in x)


def half(x):
    require(even(x), x)
    return tuple(a // 2 for a in x)


@lru_cache(maxsize=16384)
def mul(x, y):
    return reduce5([sum(x[k] * y[(i-k) % 5] for k in range(5)) for i in range(5)])


def bar(x):
    return x[:1] + x[:0:-1]


def h(x):
    return mul(x, bar(x))


def q(x):
    return (5 * sum(a*a for a in x) - sum(x)**2) // 2


zero = (0,) * 5
one, j, rho = (power_j(k) for k in range(3))
J, K = add(one, rho), sub(one, rho)
I, L, T = neg(add(j, rho)), mul(J, K), h(J)
roots = tuple(times(s, power_j(k)) for k in range(5) for s in (1, -1))
blank = (zero,) * 4
baseline = None


def pair(x, y, backward=False):
    d = sub(x, y)
    if not even(d):
        result = x, y
    else:
        shift = mul(sub(bar(rho) if backward else rho, one), half(d))
        result = add(x, shift), sub(y, shift)
    if baseline:
        ref = baseline['transport_pair'](x[:4], y[:4], backward)
        require(tuple(w[:4] for w in result) == ref)
    return result


def local(row):
    a, b, c, e = row
    D, F = sub(a, b), sub(c, e)
    tag = 0
    if even(D) and even(F):
        d, f = half(D), half(F)
        if d != zero and h(f) == mul(T, h(d)):
            tag = 1
        elif f != zero and h(d) == mul(T, h(f)):
            tag = 2
        if tag:
            x, y = (J, I) if tag == 1 else (I, J)
            u, v = sub(mul(x, d), d), sub(mul(y, f), f)
            row = add(a, u), sub(b, u), add(c, v), sub(e, v)
    return row, tag


def collision(row):
    result, tag = local(row)
    if baseline:
        ref = baseline['collision'](tuple(w[:4] for w in row))
        require((tuple(w[:4] for w in result), tag) == ref)
    return result, tag


# Full 2 by 2 torus, sites ordered (0,0),(0,1),(1,0),(1,1).
def transport(g, p, backward=False):
    out = [list(a) for a in g]
    for rail in range(4):
        for base in ((0, 1) if rail == 3 else (0, 2)):
            jump = 2 if rail == 3 else 1
            u, v = base + p*jump, base + (1-p)*jump
            out[u][rail], out[v][rail] = pair(g[u][rail], g[v][rail], backward)
    return tuple(map(tuple, out))


def collide(g):
    return tuple(zip(*(collision(row) for row in g)))


def sum_words(words):
    z = zero
    for w in words:
        z = add(z, w)
    return z


def accounts(g):
    return (sum_words(w for row in g for w in row[:2]),
            sum_words(w for row in g for w in row[2:]),
            sum_words(h(w) for row in g for w in row),
            sum(q(w) for row in g for w in row))


def tick(state):
    g, p = state
    mid = transport(g, p)
    out, hits = collide(mid)
    return (out, 1-p), hits, mid


def back(state):
    g, p = state
    mid, _ = collide(g)
    return transport(mid, 1-p, True), 1-p


def signed(state):
    g, p = state
    row = tuple(map(neg, g[1][:2])) + g[1][2:]
    return (g[0], row, g[2], g[3]), p


def shifted_sign(state):
    return back(signed(tick(state)[0]))


def comm(state):
    return signed(shifted_sign(state))


def orbit(state, limit=80):
    ledger = accounts(state[0])
    states, tags, mids = [], [], []
    while len(states) < limit:
        states.append(state)
        state, hits, mid = tick(state)
        tags.append(hits)
        mids.append(mid)
        require(back(state) == states[-1], "inverse")
        require(ledger == accounts(mid) == accounts(state[0]), "accounts")
        if state == states[0]:
            return states, tags, mids
    raise ArithmeticError("return beyond check bound")


def split_row(d, f):
    return d, neg(d), f, neg(f)


# k sets the relative reference phase. For k=0 the initial C is not idle:
# invert it to start from the same declared pre-B interface in every case.
def prepare(x, k=1, p=0, sign=1):
    if k is None:
        src = x, neg(x), add(one, J), sub(one, J)
        dst = K, neg(K), zero, neg(K)
    else:
        src = split_row(x, J)
        dst = split_row(K, times(sign, mul(power_j(k), K)))
    return transport((src, dst, blank, blank), p, True), p


def material_phase(g, phase):
    return tuple((mul(phase, a), mul(phase, b), c, d) for a, b, c, d in g)


def check_order():
    alphabet = (zero,) + roots + (K, J, I, L, times(2, one))
    cases = 0
    for a, b in product(alphabet, repeat=2):
        x, y = pair(a, b)
        u, v = pair(x, neg(y), True)
        u, v = u, neg(v)
        if even(sub(a, b)):
            require(add(u, v) == mul(bar(rho), add(a, b)))
            require(sub(u, v) == mul(rho, sub(a, b)))
            require((u, v) == (a, b) if a == b == zero else (u, v) != (a, b))
        else:
            require((u, v) == (a, b))
        cases += 1
    print("edge identities:", cases)


def check_cost():
    # 2q >= sum a_i^2 bounds all words at each indicated cost.
    def ball(cost):
        r = isqrt(2*cost)
        for a in product(range(-r, r+1), repeat=4):
            y = a + (0,)
            if q(y) <= cost:
                yield y
    small = list(ball(5))
    require({x for x in small if q(x) == 2} == set(roots))
    require({x for x in small if q(x) == 5} ==
            {mul(u, v) for u in roots for v in (K, L)})
    require(not any(q(x) == 4 for x in small))
    # y is the source half-difference after its active B.
    candidates = []
    for y in ball(15):
        if y == zero:
            continue
        w = mul(mul(I, K), y)
        for g in (J, I):
            x = mul(I if g == J else J, y)
            for r in (J, I):
                required = mul(r, mul(J, w))
                lower = 2*(q(y) + q(w) + max(q(x), q(required)))
                if lower <= 30:
                    candidates.append((x, y, w, g, r, lower))
    require(len(candidates) == 20)
    for x, y, w, g, r, lower in candidates:
        require(mul(I, y) in roots and w == mul(K, mul(I, y)) and r == I)
        require((g == J and q(x) == 2 and lower == 26) or
                (g == I and q(x) == 7 and lower == 30))
    # Enumerate the radiation sites after C2 and run just these edges backwards.
    # Order: CLK_X, CORR_X, horizontal partners of CORR_X and CORR_Y.
    def distributions(cost, k):
        if not k:
            yield ()
        else:
            for v in small:
                if q(v) <= cost:
                    for rest in distributions(cost - q(v), k-1):
                        yield (v,) + rest
    retained = set()
    for f in (mul(K, u) for u in roots):
        for z in ball(2):
            for a, b, c, d in distributions(4 - 2*q(z), 4):
                pre_a, pre_clk = pair(a, add(z, f), True)
                pre_b, pre_c = pair(b, c, True)
                pre_corr, pre_d = pair(sub(z, f), d, True)
                if not even(sub(pre_a, pre_b)):
                    continue
                fx = half(sub(pre_a, pre_b))
                if h(fx) not in (one, h(mul(J, J))):
                    continue
                cost = 16 + 10 + 2*q(z) + sum(q(v) for v in (a, b, c, d))
                require(fx in roots and pre_c == pre_d == zero)
                if cost == 29:
                    require((pre_a, pre_b, pre_clk, pre_corr) ==
                            (times(2, fx), zero, zero, neg(mul(K, fx))))
                else:
                    require(cost == 30 and (pre_a, pre_b, pre_clk, pre_corr)
                            == (fx, neg(fx), f, neg(f)))
                retained.add((cost, fx, f))
    require(sorted(cost for cost, _, _ in retained) == [29]*10 + [30]*100)
    print("cost bound: 20 algebraic cases; 10 moving and 100 static radiation choices")


def inspect(k, p, sign):
    # Base index 0 is immediately before the first tick.
    n = 17 if k in (0, 2) else 9
    x0 = prepare(one, k, p, sign)
    states, hits, mids = orbit(x0)
    require(transport(x0[0], p) == x0[0] or k == 0)
    require(len(states) == 2*n and states[n][0] == x0[0])
    require(all(s[0] != x0[0] for s in states[1:n]))
    require(hits[0][:2] == (1, 0) and hits[1][1] == 2)
    require(mids[1][1][0] == L)
    require(states[2][0][1][2] == times(sign, mul(power_j(k), L)))
    require(accounts(x0[0])[:2] == (zero, zero) and accounts(x0[0])[-1] == 30)
    minus, mhits, mmids = orbit(prepare(neg(one), k, p, sign))
    require(len(minus) == 2*n and mhits[1][1] == 0 and mmids[1][1][0] == zero)
    require(accounts(minus[0][0]) == accounts(x0[0]))
    # Identify only a common material phase and allow the redundant bit to drop.
    shifts = [i for i in range(n) if minus[i][0] == material_phase(x0[0], neg(rho))]
    require(shifts == [7 if k == 0 else 3], shifts)
    lag, = shifts
    require(all(minus[(t+lag) % n][0] == material_phase(states[t][0], neg(rho))
                for t in range(n)))
    require(len({min(material_phase(st[0], a) for a in roots) for st in states[:n]}) == n)
    active = [t for t, (g, _) in enumerate(states[:n]) if even(sub(g[0][0], g[1][0]))]
    require(len(active) == 5, active)
    if k == 1:
        require(any(material_phase(states[5][0], phase) == signed(states[3])[0]
                    for phase in roots))
    order = []
    for t, state in enumerate(states[:n]):
        g = state[0]
        if t not in active:
            require(comm(state) == state)
            continue
        a, b = g[0][0], g[1][0]
        require(half(add(a, b)) == one)
        d = half(sub(a, b))
        r = next(i for i in range(5) if power_j(2*i) == d)
        require(g[0][2] == one and g[1][2] == times(sign, mul(power_j(k), K)))
        order.append(r)
        # All off-column data are zero. Compare complete fields up to bit.
        for value, expected in [(signed(state), -r),
                                (shifted_sign(state), -2-r),
                                (comm(state), r+2)]:
            target = states[active[(expected - 1) % 5]][0]
            require(any(material_phase(target, v) == value[0] for v in roots),
                    k, t, r, expected)
    require(order == [1, 2, 3, 4, 0], order)
    for x in roots[2:]:
        other, tags, _ = orbit(prepare(x, k, p, sign))
        require(tags[1][1] == 0 and accounts(other[0][0]) == accounts(x0[0]))
    if p == 0 and sign == 1:
        print("k", k, "word/full", n, 2*n, "lag", lag, "gcd", gcd(n, lag),
              "admitted cuts", active)


def arithmetic():
    # Natural integral matrix for the additional comparison of two clocks.
    def det(x):
        cols = [mul(x, power_j(i))[:4] for i in range(4)]
        out = 0
        for perm in permutations(range(4)):
            inv = sum(i > k for pos, i in enumerate(perm) for k in perm[pos+1:])
            t = (-1)**inv
            for i, k in enumerate(perm):
                t *= cols[i][k]
            out += t
        return out

    def index(x):
        return abs(det(sub(mul(mul(x, x), x), one)))

    p = index(L)
    require(p > 1 and all(p % d for d in range(2, isqrt(p)+1)))
    candidates = [t for t in range(p) if sum(t**i for i in range(5)) % p == 0
                  and pow(1-t**4, 3, p) == 1]
    root, = candidates
    images = [sum(a * root**i for i, a in enumerate(w)) % p for w in (J, K, L)]
    orders = [next(i for i in range(1, p) if pow(x, i, p) == 1) for x in images]
    require(orders == [p-1, p-1, 3])
    require(index(neg(L)) != p)
    require(all(index(sub(one, power_j(i))) == p for i in range(1, 5)))
    print("conditional index, j, images J K L, orders, reversed:", p, root,
          images, orders, index(neg(L)))


def main():
    global baseline
    parser = argparse.ArgumentParser()
    parser.add_argument("--canon", type=Path,
                        help="optional v121 reproduce/h3-referenced-record/verify.py")
    opts = parser.parse_args()
    if opts.canon:
        baseline = runpy.run_path(str(opts.canon))
    check_order()
    check_cost()
    for k, p, sign in product(range(5), range(2), (1, -1)):
        inspect(k, p, sign)
    for x, p in product(roots, range(2)):
        states, tags, mids = orbit(prepare(x, None, p))
        require(accounts(states[0][0])[-1] == 29)
        require(tags[0][:2] == (1, 0) and tags[1][1] == (2 if x == one else 0))
        if x in (one, neg(one)):
            require(mids[1][1][0] == (L if x == one else zero))
        require(len(states) == (14 if x == one else 6))
    print("moving reference: full periods 14/6")
    arithmetic()
    print("OK including v121 pair/collision comparison" if baseline else "OK")


if __name__ == "__main__":
    main()
