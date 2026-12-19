#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NON-CANONICAL. Exact arithmetic codes for the active four-state reading."""
from itertools import product

from check import (require, one, zero, j, rho, J, I, K, L, roots,
                   power_j, mul, add, sub, times, neg, h)
from events import histories, turn, z
from observer import ell
from packing import split, inert, paired


def ev(x, r, n):
    return sum(a * pow(r, i, n) for i, a in enumerate(x)) % n


def sigma(x, k=2):
    t = zero
    for i, a in enumerate(x):
        t = add(t, times(a, power_j(k*i)))
    return t


def norm(x):
    t = one
    for i in range(1, 5):
        t = mul(t, sigma(x, i))
    require(t[1:] == zero[1:] and t[0] >= 0)
    return t[0]


def cube(x):
    return mul(mul(x, x), x)


def dual(a):
    # Recover a/K through degree one in pi.  K = 2*pi - pi^2.
    require(sum(a) % 5 == 0)
    v0 = 3*ell(a) % 5
    quadratic = sum((i*(i-1)//2)*k for i, k in enumerate(a))
    return v0, 3*(quadratic+v0) % 5


def short_codes(rows):
    # The domain here is (K O)^2. Test length-one quotients first.
    for a, b in [(1, i) for i in range(5)] + [(0, 1)]:
        yield (a, b), [(a*ell(x)+b*ell(y)) % 5 for x, y in rows]


def dual_codes(rows):
    # Every cyclic length-two quotient, up to multiplication by a unit.
    values = [(dual(x), dual(y)) for x, y in rows]
    for rev in (False, True):
        for a, b in product(range(1 if rev else 5), range(5)):
            codes = []
            for x, y in values:
                if rev:
                    x, y = y, x
                codes.append(((x[0]+a*y[0]) % 5, (x[1]+a*y[1]+b*y[0]) % 5))
            yield (rev, a, b), codes


def decode(labels, values):
    lookup = {}
    for label, v in zip(labels, values, strict=True):
        if lookup.setdefault(v, label) != label:
            return None
    return lookup


def sweep(cases, options, count):
    total, passed = 0, {}
    for key, values in options:
        total += 1
        result = decode(cases.values(), values)
        if result is not None:
            passed[key] = result
    require(total == count, total, count)
    return passed


def phase_codes(live):
    require(len(live) == 60 and len(set(live.values())) == 4)
    require(not sweep(live, short_codes(live), 6))
    require(not sweep(live, dual_codes(live), 30))
    digits = decode(live.values(), [(ell(w), ell(c)) for w, c in live])
    require(digits is not None and len(digits) == 12)
    # K is invertible in the following fields. Normalizing both columns
    # by K would merely permute the output, so use the original words.
    require(not sweep(live, split(live, 11), 48))
    require(not sweep(live, inert(live, 2), 17))
    require(not sweep(live, split(live, 31), 128))
    winners = sweep(live, split(live, 41), 168)
    require(set(winners) == {(10, 1, 2), (16, 1, 18), (37, 1, 21)})
    require(all(set(m) == set(range(1, 41)) for m in winners.values()))
    print("divisible domain 25, occupied", len(digits))
    print("full domain 41, root and coefficients", list(winners))
    return winners


def gain_test(winners, runs):
    forward, backward, negative, induced = [], [], [], []
    for (r, a, b), lookup in winners.items():
        def code(w, c):
            return (a*ev(w, r, 41)+b*ev(c, r, 41)) % 41

        def ratio(G):
            old = code(add(one, G), sub(one, G))
            require(old != 0)
            return code(times(2, one), zero)*pow(old, -1, 41) % 41

        both = ratio(J), ratio(I)
        for d in range(1, 5):
            factor = (1-pow(r, d, 41)) % 41
            for g, value in enumerate(both):
                entry = r, ("J", "I")[g], d
                if value == factor:
                    forward.append(entry)
                if value*factor % 41 == 1:
                    backward.append(entry)
                if (value+factor) % 41 == 0:
                    negative.append(entry)
            if all(lookup[factor*x % 41] == turn(y) for x, y in lookup.items()):
                induced.append((r, d))
        # All 160 actual event edges, including the 20 wraps.
        step, = [d for base, d in induced if base == r]
        fact = (1-pow(r, step, 41)) % 41
        for i, s in enumerate(runs):
            path = [code(w, c) for w, c, t, _ in s if t]
            for n, v in enumerate(path):
                new = path[(n+1) % len(path)]
                require(lookup[new] == lookup[v*fact % 41] == turn(lookup[v]))
                if n % 2 == 0:
                    require(new == v*both[i//10] % 41)
        print("j, ratios J and I, phase advance", r, both, fact)
        if r == 10:
            require(both == (5, 8) and both[1] == both[0]*ev(rho, r, 41) % 41)
            require(pow(fact, 4, 41) == r)
            require(pow(fact, 2, 41) == -pow(r, -2, 41) % 41)
            require(pow(fact, 3, 41) == 2)
            require(len({pow(fact, i, 41) for i in range(40)}) == 20)
            require(code(*runs[0][1][:2]) == 7 and code(*runs[0][2][:2]) == 2)
            require(7*fact % 41 != 2 and lookup[7*fact % 41] == lookup[2])
    require(forward == [(10, "J", 4)])
    require(backward == [(16, "I", 3), (37, "J", 1)])
    require(negative == [(37, "I", 1)])
    require(induced == [(10, 4), (16, 2), (37, 4)])
    print("unshifted forward, reverse, negated difference", forward, backward, negative)


def compare_pairs(runs, live):
    windows = {}
    for s in runs:
        for i, (y, c, tag, d) in enumerate(s):
            key = s[i-1][0], y
            val = z(y, c) if tag else None
            require(windows.setdefault(key, val) == val)
    diag = {x for x, y in windows if x == y}
    require(len(windows) == 271 and len(diag) == 41)
    require(diag == {zero} | {mul(mul(g, K), u)
                              for g in (I, one, J, mul(J, J)) for u in roots})
    for r in (10, 16, 18, 37):
        require({ev(w, r, 41) for w in diag} == set(range(41)))
        require(len({pow(ev(J, r, 41), i, 41)*pow(r, b, 41)*s % 41
                     for i, b, s in product(range(4), range(5), (1, -1))}) == 40)

    # Recover the CRT directions afresh. packing.py covers the lower indices.
    all_codes = paired(split(windows, 11), split(windows, 41))
    lossless = [key for key, values in all_codes if len(set(values)) == len(windows)]
    require(lossless == [((4, 1, 6), (18, 1, 20))])
    (a, _, b), (u, _, v) = lossless[0]
    r, = [i for i in range(451) if i % 11 == a and i % 41 == u]
    scale, = [i for i in range(451) if i % 11 == b and i % 41 == v]
    require(scale == r+2 and r == 59)

    def code(row):
        x, y = row
        return (ev(x, r, 451)+scale*ev(y, r, 451)) % 451

    ordered = {code(w): value for w, value in windows.items()}
    local = decode(live.values(), map(code, live))
    require(len(ordered) == 271 and local is not None and len(local) == 50)
    shared = set(ordered) & set(local)
    require(len(shared) == 30 and sum(ordered[a] is None for a in shared) == 20)
    require(all(ordered[a] != local[a] for a in shared))
    overlap = set(windows) & set(live)
    require(overlap == {(times(2, mul(u, K)), zero) for u in roots})
    for s in runs:
        require(s[7][2] and not s[8][2])
        require(s[7][:2] == (s[7][0], s[8][0]) and s[7][:2] in overlap)
    require({code(k) for k in overlap} <= shared)
    require(all(windows[k] is None and live[k] != (0, 0) for k in overlap))
    require(len({code(k) for k in overlap}) == 10)
    require(code((runs[16][4][0], runs[16][5][0])) == code(runs[5][0][:2]) == 2)
    require((runs[16][4][0][:4], runs[16][5][0][:4]) == ((2, 3, 2, 3), (2, 2, 2, 4)))
    require(tuple(w[:4] for w in runs[5][0][:2]) == ((-1, 0, -3, -1), (-1, -2, -1, -1)))
    require((ordered[2], local[2]) == ((0, 1), (-1, 0)))
    print("unencoded overlaps", len(overlap), "distinct pairs", len(set(windows) | set(live)))
    print("same map, time and site alphabets, overlap", len(ordered), len(local), len(shared))
    print("sample code and incompatible active readings",
          min((a, ordered[a], local[a]) for a in shared if ordered[a]))
    return r


def identities(r):
    # The selected forward residual and the two readings of a cubic.
    a = sub(mul(L, sub(times(3, one), J)), times(2, one))
    b = sub(one, cube(L))
    require(mul(J, a) == add(mul(L, L), power_j(-2)))
    require(mul(a, b) == mul(J, sub(times(10, one), j)))
    require(sigma(K) == L == mul(J, K))
    require((norm(a), norm(b), norm(add(one, cube(L)))) == (41, 271, 31))
    for p in (norm(a), norm(b)):
        require(ev(sub(times(10, one), j), 10, p) == 0)
        require(sum(10**i for i in range(5)) % p == 0)
    require(ev(a, 10, norm(a)) == ev(b, 10, norm(b)) == 0)
    require(sum(10**i for i in range(5)) == norm(a)*norm(b))
    require(all(pow(d, 2, norm(b)) != norm(b)-1 for d in range(norm(b))))

    d = sub(cube(K), times(2, one))
    require(norm(d) == 451 and ev(d, r, 451) == 0)
    require(ev(K, r, 451) == 128 and ev(K, r, 451)**3 % 451 == 2)
    require([(n, t) for n in (1, 2, 3) for t in range(1, 5)
             if pow(1-r**t, n, 451) == 2] == [(3, 2)])

    def coeff(g):
        return add(add(one, g), mul(add(times(2, one), j), sub(one, g)))

    require(coeff(J) == h(K))
    require(mul(sub(I, times(2, one)), coeff(I)) == d)
    require(norm(sub(I, times(2, one))) == 11 and norm(coeff(I)) == 41)
    require(ev(coeff(I), r, 451) == 41)
    require(sigma(coeff(I)) == mul(power_j(-1), a))
    require(sigma(d) == sub(cube(L), times(2, one)))
    require([t for t in range(1, 5) if pow(10, t, 41) == r % 41] == [2])
    require(ev(sigma(d), 174, 451) == 0 and 174**2 % 451 == r)
    print("indices of forward residual, single return, double, reversed:",
          norm(a), norm(b), norm(d), norm(add(one, cube(L))))


def main():
    runs, _ = histories(False)
    live = {(w, c): z(w, c) for s in runs for w, c, tag, _ in s if tag}
    winners = phase_codes(live)
    gain_test(winners, runs)
    identities(compare_pairs(runs, live))
    print("OK")


if __name__ == "__main__":
    main()
