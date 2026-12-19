#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NON-CANONICAL. Finest autonomous readings of the Q=56 receiver."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import argparse
import runpy

import check as law
from check import (J, I, K, one, zero, roots, add, sub, mul, neg, times,
                   half, h, q, even, require, power_j)
from seed import trace
from observer import ell


def finest(cycles, holds=()):
    """Return actual equalities forced by joint observation and advancement.

    A position (j,t) is an occurrence, not a symbol. Each element of
    holds is an extra pair of positions that must have equal labels.
    """
    positions = [(j, t) for j, s in enumerate(cycles) for t in range(len(s))]
    parent = {a: a for a in positions}
    first, queue = {}, list(holds)
    for j, t in positions:
        a = (j, t)
        b = first.setdefault(cycles[j][t], a)
        if a != b:
            queue.append((a, b))

    def rep(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def nxt(a):
        j, t = a
        return j, (t+1) % len(cycles[j])

    while queue:
        a, b = queue.pop()
        x, y = rep(a), rep(b)
        if x != y:
            parent[y] = x
            # Propagate the actual pair causing the union.
            queue.append((nxt(a), nxt(b)))
    labels = {a: rep(a) for a in positions}
    # Certify both descent from the observation and autonomous advance.
    decode, advance = {}, {}
    for a, label in labels.items():
        j, t = a
        require(decode.setdefault(cycles[j][t], label) == label)
        require(advance.setdefault(label, labels[nxt(a)]) == labels[nxt(a)])
    require(len(set(advance.values())) == len(advance))
    return len(first), len(advance), labels


def agree(labels, model):
    """Require equality of partitions in both directions."""
    left, right = {}, {}
    for (j, t), x in labels.items():
        y = model(j, t)
        require(left.setdefault(x, y) == y and right.setdefault(y, x) == x, j, t, x, y)


def windows(paths, n, ignore_order=False):
    def at(s, i):
        block = tuple(s[(i-k) % len(s)] for k in reversed(range(n)))
        return tuple(sorted(block)) if ignore_order else block
    return [[at(s, i) for i in range(len(s))] for s in paths]


def sign_word(w):
    # Only for words in the specified three orbits. Check uniqueness too.
    out = [(-1 if e else 1)*(-1)**m
           for e, g in ((-1, I), (0, one), (1, J))
           for m, u in enumerate(roots) if mul(u, mul(g, K)) == w]
    require(len(out) == 1, w)
    return out[0]


def center(w, c):
    return half(add(w, c))


def z(w, c):
    # Read just these two post-B words. Integer pairs represent complex values.
    d = ell(center(w, c))
    require(d != 0)
    chi = 1 if d in (1, 2) else -1
    require(chi == sign_word(center(w, c)))
    return (0, chi) if c == zero else (chi, 0)


def turn(u):
    return -u[1], u[0]


def signs(u):
    return u[0]+u[1], u[0]-u[1]


def response(tag, delta):
    e = sign_word(delta)
    return (e, 0) if tag == 1 else (0, e)


def histories(exhaustive):
    # t=1 is slot 0. The observations carry no position or launch labels.
    samples, local = {}, {}
    for G, a, b in product((J, I), roots, roots):
        if not exhaustive and a != one:
            continue
        src = times(2, mul(G, a)), times(-2, mul(G, a)), times(4, b), zero
        for bit in (0, 1) if exhaustive else (0,):
            cuts = []
            events = trace(src, p=bit, cuts=cuts)
            rows = []
            for (_, cell, _), (w, tag, d, _) in zip(cuts, events):
                require(w == cell[2] and bool(tag) == (q(w) > 10))
                rows.append((w, cell[3], tag, d))
            require(all(bool(row[2]) == (i < 8) for i, row in enumerate(rows)))
            require(samples.setdefault((G, b), rows) == rows)
            raw = [cell for _, cell, _ in cuts]
            require(local.setdefault((G, a, b), raw) == raw)
    require(list(samples) == list(product((J, I), roots)))
    return list(samples.values()), local


def active(samples, local):
    live = [[r for r in s if r[2]] for s in samples]
    modes = [(G, u) for G in (J, I) for u in roots]
    states, tags = [], []
    shared = defaultdict(set)
    for j, ((G, beta), path) in enumerate(zip(modes, live)):
        orbit = [z(w, c) for w, c, _, _ in path]
        answers = [response(tag, d) for _, _, tag, d in path]
        states.append(orbit)
        tags.append(answers)
        for n, (w, c, tag, d) in enumerate(path):
            a, b = orbit[n], orbit[(n+1) % len(path)]
            require(b == turn(a) and z(neg(w), neg(c)) == neg(a))
            require(orbit[(n+2) % len(path)] == neg(a))
            require(z(mul(w, law.j), mul(c, law.j)) == a)
            x, y = signs(a)
            u, v = signs(b)
            require((u, v) == (y, -x) and x*y == (-1)**n)
            require((x*u-y*v)//2 == x*y)
            require(a[0]*b[1]-a[1]*b[0] == 1)
            require(c == (zero if n % 2 else d))
            require(answers[n] == (neg(turn(a)) if G == J else (-a[0], a[1])))
            future = turn(answers[n])
            require(answers[(n+1) % 8] == (future if G == J else neg(future)))
            shared[tag, d].add(G)
        require(orbit[0] == ((-1)**j, 0))
        for n in range(8):
            # At a wrap the next active centre starts a new train.
            u = center(*path[n][:2])
            v = center(*path[(n+2) % 8][:2])
            require(sub(v, mul(law.rho, u)) == times(1+int(n >= 6), mul(beta, K)))
    require(len([k for k, v in shared.items() if len(v) == 2]) == 20)

    def view(fn):
        return [[fn(*r) for r in s] for s in live]

    def rad(w, c, tag, d):
        return w, c

    def unsigned(w, c, tag, d):
        return min((w, c), (neg(w), neg(c)))

    selectors = [
        ("CLK", lambda w, c, tag, d: w, ((50, 2), (120, 8), (160, 160))),
        ("radiation", rad, ((60, 4), (120, 8), (160, 160))),
        ("unsigned radiation", unsigned, ((30, 2), (60, 4), (80, 80))),
        ("centre", lambda w, c, tag, d: center(w, c), ((20, 1), (60, 4), (80, 80))),
        ("increment", lambda w, c, tag, d: d, ((30, 1), (110, 4), (160, 160))),
        ("answer", lambda w, c, tag, d: (tag, d), ((60, 2), (120, 8), (160, 160))),
    ]
    for name, fn, expected in selectors:
        path = view(fn)
        out = []
        for n in (1, 2, 3):
            raw, size, labels = finest(windows(path, n))
            out.append((raw, size))
            if n == 1 and name == "radiation":
                agree(labels, lambda j, t: states[j][t])
            if n == 1 and name in ("CLK", "unsigned radiation"):
                agree(labels, lambda j, t: t % 2)
            if n == 1 and name == "answer":
                agree(labels, lambda j, t: live[j][t][2])
            if n == 2 and name in ("CLK", "radiation", "answer"):
                agree(labels, lambda j, t: (modes[j][0], states[j][t]))
            if n == 2 and name == "unsigned radiation":
                agree(labels, lambda j, t: (modes[j][0], t % 2))
        require(tuple(out) == expected, name, out)
        print("events", name, out)

    for fn in (lambda w, c, tag, d: (w, tag),
               lambda w, c, tag, d: (w, c, tag)):
        raw, size, labels = finest(view(fn))
        require((raw, size) == (80, 8))
        agree(labels, lambda j, t: (modes[j][0], states[j][t]))
    for i in (0, 10):
        src = view(lambda w, c, tag, d: (tag, d))[i:i+10]
        raw, size, labels = finest(src)
        require((raw, size) == (40, 4))
        agree(labels, lambda j, t: tags[i+j][t])

    if len(local) == 200:
        frames = [seq[:8] for seq in local.values()]
        desc = list(local)
        for j, (G, a, b) in enumerate(desc):
            for t, (m, m2, w, c) in enumerate(frames[j]):
                u = center(w, c)
                require(m2 == neg(m))
                if c == zero:
                    require(h(m) == mul(h(G), h(u)))
                    m = mul(I if G == J else J, m)
                else:
                    require(half(sub(w, c)) == mul(G, u))
                require(mul(m, b) == mul(a, u))
        raw, size, labels = finest(frames)
        require((raw, size) == (800, 80))

        def predicted(j, t):
            g, a, b = desc[j]
            return g, mul(a, law.bar(b)), z(*frames[j][t][2:])
        agree(labels, predicted)
        raw, size, labels = finest([[(h(m), w, c) for m, _, w, c in s] for s in frames])
        require((raw, size) == (80, 8))
        agree(labels, lambda j, t: (desc[j][0], z(*frames[j][t][2:])))
        require(finest(list(local.values()))[1] == 1)
        print("400 launch/matching choices, full local words 800 -> 80")

    # Collapse the samples between hits onto the last event, including wrap.
    # Thus the clock must keep its value throughout the gap.
    radiation = view(rad)
    holds = [((0, 7), (j, 7)) for j in range(1, len(radiation))]
    for s in samples:
        require(all(r[:2] == (zero, zero) for r in s[8:10]))
        for n, r in enumerate(s):
            require(bool(r[1] != zero) == bool(n < 8 and n % 2 == 0))
    raw, size, labels = finest(radiation, holds)
    require((raw, size) == (60, 2))
    agree(labels, lambda j, t: t % 2)
    print("readable through the silence, advancing only at B:", size)


def ticks(samples):
    paths = [[r[0] for r in s] for s in samples]
    unordered = windows(paths, 2, True)
    require(finest(unordered)[:2] == (241, 1))
    pairs = windows(paths, 2)
    observations = defaultdict(set)
    for j, path in enumerate(pairs):
        for t, (x, y) in enumerate(path, 1):
            is_odd = not even(y) if q(y) > 10 else x != y
            require(is_odd == bool(t % 2))
            observations[x, y].add((t % 2, samples[j][t-1][2:]))
    require(len(observations) == 271 and all(len(v) == 1 for v in observations.values()))
    labels = {k: next(iter(v)) for k, v in observations.items()}
    require(len(set(labels.values())) == 82)
    require(len({(tuple(sorted(k)), p) for k, (p, _) in labels.items()}) == 251)
    loss = Counter()
    for key, (p, a) in labels.items():
        flip = key[::-1]
        if key < flip and flip in labels:
            r, b = labels[flip]
            require(a == b)
            loss[p != r, a[0]] += 1
    require(loss == {(False, 0): 20, (True, 1): 10})
    print("unordered 241 -> 1, unordered plus parity 251, answer plus parity 82")

    def formula(j, t, n):
        t = (t+1) % 50
        if n == 1:
            return 0
        if n == 2:
            return t % 2
        if n < 13:
            return j % 2, (t+10*(j % 10//2)) % 50
        if n < 44:
            return j % 10, t
        return j, t

    last = None
    for n in range(1, 45):
        raw, size, labels = finest(windows(paths, n))
        agree(labels, lambda j, t: formula(j, t, n))
        if size != last:
            print("ticks", n, "raw", raw, "autonomous", size)
            last = size
    # The 12-cut and 43-cut witnesses from the proof.
    for j, s in enumerate(paths):
        alt = j//10*10+(j+4) % 10
        require(s[8:20] == paths[alt][38:50])
        require(s[7:50] == paths[(j+10) % 20][7:50])


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--all", action="store_true", help="both bits and all material phases")
    cli.add_argument("--canon", type=Path, help="pinned H3 verifier")
    args = cli.parse_args()
    if args.canon:
        law.baseline = runpy.run_path(str(args.canon))
    samples, local = histories(args.all)
    active(samples, local)
    ticks(samples)
    print("OK")


if __name__ == "__main__":
    main()
