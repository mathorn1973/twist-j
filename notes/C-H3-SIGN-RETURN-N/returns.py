#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NON-CANONICAL. Exact return profiles, with a separate one-run test."""
from collections import Counter, defaultdict

from check import add, mul, sub, require, roots, zero, K, J, I, one
from observer import histories


def unordered(w):
    return tuple(sorted(w))


def positions(streams):
    for s in streams:
        for i, (_, _, _, k) in enumerate(s):
            w = s[i-1][0], s[i][0]
            future = tuple(s[i+1:] + s[:i+1])
            past = tuple(
                s[(i-2-j) % len(s)] for j in range(len(s)))
            yield w, k, future, past


def freeze(data):
    return {k: frozenset(v) for k, v in data.items()}


def contexts(pos, n, field=0, backward=False):
    table = defaultdict(set)
    for w, k, future, past in pos:
        s = past if backward else future
        table[w].add(tuple(a[field] for a in s[:n]))
    return freeze(table)


def count(data):
    return len(set(data.values()))


def first_hits(pos, pairs):
    phases, changes, both = (defaultdict(set) for _ in range(3))
    events = []
    observed = defaultdict(set)
    for w, k, future, _ in pos:
        pulses = tuple((i, row[2]) for i, row in enumerate(future, 1) if row[2] != zero)
        require(len(pulses) == 8)
        (delay, d), (_, e), (_, f) = pulses[:3]
        phases[w].add(k)
        changes[w].add(d)
        both[w].add((k, d))
        events.append((w, delay, d, e, f))
        observed[k, d].add(w)
    P, D, H = map(freeze, (phases, changes, both))
    require((count(P), count(D), count(H)) == (7, 141, 271))
    require(len({(P[w], D[w]) for w in pairs}) == len(pairs))
    require({len(v) for v in P.values()} == {1, 2})
    require(sum(len(v) for v in P.values()) == 351)
    groups = defaultdict(list)
    for w in pairs:
        groups[D[w]].append(w)
    sizes = Counter(map(len, groups.values()))
    require(sizes == {1: 91, 2: 20, 4: 10, 5: 20})
    require(all(len(set().union(*(P[w] for w in g))) == sum(len(P[w]) for w in g)
                for g in groups.values()))
    require(all({P[w] for w in g} == {frozenset({i}) for i in range(5)}
                for g in groups.values() if len(g) == 5))
    require(len({(P[w], frozenset(min(x, tuple(-i for i in x)) for x in D[w]))
                 for w in pairs}) == 136)
    # A single realization has much less information than the range over all realizations.
    ambiguous = [v for v in observed.values() if len({pairs[w] for w in v}) > 1]
    require(len(observed) == 130 and len(ambiguous) == 80)
    print("phase sets, first-change sets, joint sets:", count(P), count(D), count(H))
    print("multiplicities without phase:", sorted(sizes.items()))
    print("actual phase and first change, ambiguous answers:", len(observed), len(ambiguous))
    return P, D, events


def forget_order(pairs, P, D, right):
    swaps = {unordered(w) for w in pairs if w != w[::-1] and w[::-1] in pairs}
    require(len(swaps) == 30 and len({unordered(w) for w in pairs}) == 241)
    require(sum(x == y for x, y in pairs) == 41)
    require(all(pairs[w] == pairs[w[::-1]] and not (D[w] & D[w[::-1]]) for w in swaps))
    universe = {x for x, _ in pairs}
    split = {x: sum((x in right[w]) != (x in right[w[::-1]]) for w in swaps)
             for x in universe}
    require(split[zero] == 30 and Counter(split.values()) == {30: 1, 1: 40, 0: 50})

    # Orient each doubleton by the availability of a zero successor.
    extra = {w: sub(*w) for w in pairs if w[0] != w[1]
             and w[::-1] in pairs and zero in right[w]}
    pulses = {d for tag, d in pairs.values() if tag}
    require(len(extra) == len(pulses) == 30 and set(extra.values()) == pulses)
    for G in (J, I, one):
        orbit = {mul(mul(G, K), e) for e in roots}
        group = {w: a for w, a in extra.items() if a in orbit}
        require(len(group) == 10)
        if G == one:
            require(all(pairs[w] == (1, a) for w, a in group.items()))
        else:
            require(all(w == (a, zero) and pairs[w] == (0, zero) for w, a in group.items()))
    print("doubletons matched to nonzero signed changes:", len(extra))

    def sq(w):
        value, = {k*k % 5 for k in P[w]}
        return value
    require(len({(unordered(w), sq(w) == 1) for w in pairs}) == len(pairs))
    bags = {unordered(w) for w in pairs}
    for w in bags - {(zero, zero)}:
        require(len({unordered(tuple(mul(x, e) for x in w)) for e in roots}) == 10)
    require(len({(add(*w), zero in w) for w in pairs}) == len(bags))
    summed = defaultdict(set)
    for w, tag in pairs.items():
        summed[add(*w)].add(tag)
    require(sum(len(v) > 1 for v in summed.values()) == 10)
    target = (1, -2, -2, -2, 0)
    require({tag for tag, delta in summed[target]} == {0, 1})
    incidence = defaultdict(set)
    for w in pairs:
        incidence[add(*w)].add(sq(w))
    shapes = Counter(tuple(sorted(g)) for g in incidence.values())
    require(shapes == {(0,): 1, (1,): 80, (4,): 90, (0, 1): 20,
                       (1, 4): 20, (0, 4): 10})
    require(len({(add(*w), sq(w)) for w in pairs}) == len(pairs))
    require(len({(add(*w), bool(pairs[w][0]), zero in right[w]) for w in pairs})
            == len(pairs))
    # Compare the arithmetic projection of largest image with true order loss.
    n = len(pairs)
    winners = []
    for r in range(2, n):
        if pow(r, 5, n) != 1:
            continue
        ev = {w: sum(a*r**i for i, a in enumerate(w)) % n for w in universe}
        for c in range(n+1):
            projected = defaultdict(set)
            for (x, y), answer in pairs.items():
                mark = (ev[x]+c*ev[y]) % n if c < n else ev[y]
                projected[mark].add(answer)
            if len(projected) >= len(bags):
                winners.append((r, c, len(projected), sum(len(v)>1 for v in projected.values())))
    require(winners == [(187, 217, 241, 10)] and 5*217 % n == 1)
    print("unordered, sum only, distinguishable by appending zero:",
          len({unordered(w) for w in pairs}), len(incidence), split[zero])


def next_words(pos, pairs):
    a, b = contexts(pos, 1), contexts(pos, 2)
    left = contexts(pos, 1, backward=True)
    right = {w: {v for v, in x} for w, x in a.items()}
    require((count(a), count(b)) == (142, 261))
    require(len({(pairs[w], a[w]) for w in pairs}) == 162)
    require(len({(pairs[w][1], b[w]) for w in pairs}) == 271)
    require(len({(left[w], a[w]) for w in pairs}) == 261)
    require(len({(left[w], b[w]) for w in pairs}) == 271)
    # Compare possible two-step extensions with the splice of two independent tests.
    synthetic = {w: {(u, v) for u in right[w] for v in right[w[1], u]} for w in pairs}
    require(all(b[w] <= synthetic[w] for w in pairs))
    require((sum(map(len, b.values())), sum(map(len, synthetic.values())),
             sum(b[w] != synthetic[w] for w in pairs)) == (420, 1720, 190))
    require([count(contexts(pos, n)) for n in (43, 44)] == [261, 271])
    require([count(contexts(pos, n, 2)) for n in (1, 2, 41, 42)] == [72, 132, 262, 271])
    print("actual vs spliced extensions:", sum(map(len, b.values())),
          sum(map(len, synthetic.values())))
    return right


def wait_clocks(events):
    def profiles(n, second):
        table = defaultdict(set)
        for w, delay, d, e, _ in events:
            table[w].add(((delay % n,) if n else (delay,)) + ((d, e) if second else (d,)))
        return freeze(table)
    require(count(profiles(0, False)) == 221)
    sizes = [count(profiles(m, True)) for m in range(1, 6)]
    require(sizes == [191, 191, 231, 211, 271])
    # Five records have exactly translated sets of delays, all well beyond
    # the transient of a small unary counter, with identical eventual signs.
    exact = profiles(0, True)
    bases = [v for v in exact.values() if {u[0] for u in v} == {20, 30}]
    require(len(bases) == 10)
    require(all(frozenset((t-2*i, d, e) for t, d, e in base) in exact.values()
                for base in bases for i in range(5)))
    # In one run, without an oracle for possible futures.
    two = defaultdict(set)
    three = set()
    for w, t, d, e, f in events:
        two[t, d, e].add(w)
        three.add((t, d, e, f))
    require({t for _, t, *_ in events} == set(range(1, 44)))
    require(len(two) == 950 and sum(len(g) > 1 for g in two.values()) == 30)
    require(len(three) == len(events) == 1000)
    require(Counter(len(v) for v in two.values()) == {1: 920, 2: 20, 4: 10})
    print("possible (delay mod m, two changes), m=1..5:", sizes)
    print("actual (delay, two/three changes):", len(two), len(three))


def main():
    streams, pairs = histories()
    pos = list(positions(streams))
    P, D, events = first_hits(pos, pairs)
    require(len({P[streams[0][i-1][0], streams[0][i][0]]
                 for i in range(20, 29, 2)}) == 5)
    require(len({D[streams[0][i-1][0], streams[0][i][0]]
                 for i in range(20, 29, 2)}) == 1)
    right = next_words(pos, pairs)
    forget_order(pairs, P, D, right)
    wait_clocks(events)
    print("OK")


if __name__ == "__main__":
    main()
