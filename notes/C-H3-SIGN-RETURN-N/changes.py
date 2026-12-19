#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NON-CANONICAL. Which observed change can drive a local clock?"""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import argparse
import runpy

import check as law
from check import even, q, zero, require
from events import histories


def finest(edges, question, backward):
    # A relation is forced by equal output labels for the same instruction.
    # In the injective case, impose that rule on reversed edges as well.
    nodes = {x for x, _, _ in edges}
    parent = {x: x for x in nodes}
    moves = {x: {} for x in nodes}
    work = []

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def put(x, button, y):
        other = moves[x].setdefault(button, y)
        if other != y:
            work.append((y, other))

    for x, a, y in edges:
        put(x, (question(a), False), y)
        if backward:
            put(y, (question(a), True), x)
    while work:
        u, v = work.pop()
        x, y = root(u), root(v)
        if x != y:
            parent[y] = x
            for a, w in moves[y].items():
                put(x, a, w)
    fwd, inv = {}, {}
    for x, a, y in edges:
        i, j, b = root(x), root(y), question(a)
        require(fwd.setdefault((i, b), j) == j)
        if backward:
            require(inv.setdefault((j, b), i) == i)
    return {x: root(x) for x in nodes}


def classes(partition):
    return len(set(partition.values()))


def mask(x, y):
    flags = [int(a != b) for a, b in zip(x, y)]
    require(flags[0] == flags[1])
    return 4*flags[0]+2*flags[2]+flags[3]


def phase(x):
    if q(x[2]) <= 10:
        return "N"
    return "E" if even(x[2]) else "O"


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--canon", type=Path, help="v121 H3 verifier")
    args = cli.parse_args()
    if args.canon:
        law.baseline = runpy.run_path(str(args.canon))
    law.pair = lru_cache(maxsize=None)(law.pair)
    law.collision = lru_cache(maxsize=None)(law.collision)
    runs, data = histories(True)
    edges = set()
    for i, path in enumerate(data.values()):
        s = runs[(i//100)*10+i % 10]
        for t, y in enumerate(path):
            x = path[t-1]
            a = mask(x, y)
            edges.add((x, a, y))
            require(bool(a % 2) == bool(s[t][2]))
            require((y[3] != zero) == (phase(y) == "O"))
            require(((x[3] != zero) ^ bool(a % 2)) == (y[3] != zero))
    patterns = sorted({a for x, a, y in edges})
    require(Counter(a for x, a, y in edges) == {0: 41, 2: 100, 3: 100, 6: 200, 7: 1100})
    require({(phase(x), a, phase(y)) for x, a, y in edges} == {
        ("N", 0, "N"), ("N", 2, "N"), ("N", 7, "O"),
        ("O", 7, "E"), ("E", 7, "O"), ("E", 3, "O"), ("E", 6, "N")})
    print("nodes, distinct directed edges, patterns:", len({x for x, a, y in edges}),
          len(edges), [format(a, "03b") for a in patterns])
    for back in (False, True):
        expected = 2 if back else 3
        for ask in (lambda a: a, lambda a: a % 2):
            labels = finest(edges, ask, back)
            pairs = {(label, phase(x) == "O" if back else phase(x))
                     for x, label in labels.items()}
            require(len(pairs) == classes(labels) == expected)
        # All binary questions, fixing the value at no change to 0.
        ok = []
        for i in range(1 << (len(patterns)-1)):
            yes = tuple(a for j, a in enumerate(patterns[1:]) if (i >> j) & 1)
            k = classes(finest(edges, yes.__contains__, back))
            if k > 1:
                ok.append((yes, k))
        require(ok == [((3, 7), expected)])
        # Arbitrarily many outputs: test each elementary cross-identification.
        for hit in (3, 7):
            for quiet in (0, 2, 6):
                k = classes(finest(edges, lambda a: quiet if a == hit else a, back))
                require(k == (3 if not back and hit == 3 and quiet != 6 else 1))
        print("injective", back, "unique binary cut and labels", ok)
    print("OK")


if __name__ == "__main__":
    main()
