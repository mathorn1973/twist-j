"""Exact one-blank apparatus audit. Five integral traces and a filtered graph calculation."""
import hashlib
import json
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "schedule.json"
P = json.loads(DATA.read_bytes())
AXES = [tuple(4 if j == i else -1 for j in range(5)) for i in range(5)]
EMPTY = (0,) * 5


def add(*words):
    return tuple(map(sum, zip(*words)))


def mult(c, v):
    return tuple(c * x for x in v)


def scalar(n):
    return mult(n, AXES[0])


def jet(v):
    # tr_i = 5 a_i - sum a_j. Choose the representative a_4 = 0.
    assert all((x - v[4]) % 5 == 0 for x in v)
    a = [(x - v[4]) // 5 for x in v]
    t = [sum(comb(j, k) * a[j] for j in range(k, 5)) for k in range(5)]
    return tuple(x % 5 for x in t[:4]) + ((t[4] - t[0] // 5) % 5,)


def ledger(state):
    return (
        add(*state),
        tuple(sum(sum(w[j] * w[(j + k) % 5] for j in range(5)) for w in state) for k in range(3)),
        Counter(-w[0] % 5 for w in state),
        {p for p, n in Counter(tuple(x % 2 for x in w) for w in state).items() if n % 2},
    )


def contact(left, right):
    d = tuple(a - b for a, b in zip(left, right))
    assert all(x % 2 == 0 for x in d)
    change = tuple((d[(i - 1) % 5] - d[i]) // 2 for i in range(5))
    return add(left, change), add(right, mult(-1, change))


def replay(g, relabel, corrupt=False):
    m = P["pairs"]
    src = [EMPTY] + [v for _ in range(m) for v in (scalar(6), scalar(2))]
    state = list(src)
    jets = [list(jet(v)) for v in state]
    classes = [-v[0] % 5 for v in state]
    pidx = [0] + [2 * ((23*i+11) % m) + j for i in range(m) for j in (1, 2)]
    if not relabel:
        pidx = list(range(len(src)))
    assert sorted(pidx) == list(range(len(src)))
    visits = Counter()
    touched = 0
    for h, (l, r, original) in enumerate(P["steps"]):
        assert l != r and 0 <= l < len(state) and 0 <= r < len(state) and 1 <= original <= 4
        i, j = pidx[l], pidx[r]
        power = original * g % 5
        if corrupt and h == len(P["steps"]) - 1:
            power = power % 4 + 1
        for _ in range(power):
            state[i], state[j] = contact(state[i], state[j])
            for order in (4, 3, 2, 1):
                delta = 3 * (jets[i][order - 1] - jets[j][order - 1])
                jets[i][order] = (jets[i][order] + delta) % 5
                jets[j][order] = (jets[j][order] - delta) % 5
            assert tuple(jets[i]) == jet(state[i]) and tuple(jets[j]) == jet(state[j])
            assert -state[i][0] % 5 == classes[i] and -state[j][0] % 5 == classes[j]
            if i == 0 or j == 0:
                visits[classes[j if i == 0 else i]] += 1
            touched += 1
    assert ledger(state) == ledger(src)
    assert (visits[1] + 2 * visits[2]) % 5 == 0
    targets = [pidx[t] for t in P["targets"]]
    ok = [state[t] for t in targets] == [scalar(20), scalar(12)]
    if not corrupt:
        assert ok and targets[0] == 0
        assert tuple(jets[targets[0]]) == (0, 0, 0, 0, 1)
        assert tuple(jets[targets[1]]) == (2, 0, 0, 0, 3)
    return touched, visits, ok


def degree_shell():
    counts = Counter()
    for a in product(range(-2, 3), repeat=5):
        if abs(sum(a)) != 2 or sum(x*x for x in a)>4:
            continue
        w = add(*(mult(x, axis) for x, axis in zip(a, AXES)))
        counts[sum(x*x for x in a), all(x % 2 == 0 for x in w)] += 1
    assert counts == {(2, False): 20, (4, True): 10, (4, False): 40}
    assert len({tuple(x % 2 for x in add(AXES[i], AXES[j])) for i, j in combinations(range(5), 2)}) == 10
    return counts


def endpoint(sign, h, a, shift):
    expected = (scalar(20), scalar(12))
    residual = [add(scalar(4), mult(2 * sign, AXES[h]))]
    H = [(-11 if i == 0 else 3) - sign * (i == h) for i in range(5)]
    r = [H[i] - a[i-1] - a[i] for i in range(5)]
    b = []
    for i in range(5):
        z = sum((-1)**j * r[(i-2*j) % 5] for j in range(5))
        assert z % 2 == 0
        b.append(z // 2)
    assert all(b[i] + b[(i-2) % 5] == r[i] for i in range(5))
    for kind, values in [(1, a), (2, b)]:
        left = 30 - sum(map(abs, values))
        if left < 0:
            return None
        for i, t in enumerate(values):
            extra = left if i == (h + kind + shift) % 5 else 0
            v = add(AXES[i], AXES[(i+kind) % 5])
            plus, minus = 2*max(t, 0)+extra, 2*max(-t, 0)+extra
            assert (plus-minus)//2 == t and plus+minus == 2*(abs(t)+extra)
            residual.extend([add(scalar(4), v)]*plus)
            residual.extend([add(scalar(4), mult(-1, v))]*minus)
    return list(expected) + residual


def equality_fixtures():
    src = [EMPTY] + [w for _ in range(61) for w in (scalar(6), scalar(2))]
    origin = ledger(src)
    n = 0
    for sign, h in product((-1, 1), range(5)):
        local = 0
        for u, shift in product(range(-2, 3), (0, 2)):
            end = endpoint(sign, h, (-3+u, 1, 0, 2, -3-u), shift)
            if end is None:
                continue
            assert len(end) == len(src) and ledger(end) == origin
            local += 1
        assert local
        n += local
    # A legal pair rotation moves an opposite pair one cyclic edge, preserving its type.
    for i, j in combinations(range(5), 2):
        v = add(AXES[i], AXES[j])
        x, y = add(scalar(4), v), add(scalar(4), mult(-1, v))
        after = add(AXES[(i+1) % 5], AXES[(j+1) % 5])
        assert contact(x, y) == (add(scalar(4), after), add(scalar(4), mult(-1, after)))
    return n


def main():
    assert P["pairs"] == 74 and len(P["steps"]) == 243
    original, counts, ok = replay(1, False)
    assert ok and original == 524 and counts == {1: 1, 2: 2}
    print("G01 74 pairs, one blank, 149 physical registers, 243 blocks and 524 unit contacts")
    print("G02 conjugate unit counts", *(replay(g, True)[0] for g in range(1, 5)))
    eligible = [(n-j, j) for n in range(1, 4) for j in range(n+1) if (n+j) % 5 == 0]
    assert eligible == [(1, 2)]
    assert not replay(1, False, corrupt=True)[2]
    print("G03 target jets (0,0,0,1) and (0,0,0,3); unique three-visit multiplicities 1+2")
    degree_shell()
    assert 2*(8*60-304) < 3*(2*60-1) and 8*61-304 == 184
    print("G04 61-pair equality shell, 20 minimal words and 10 even exceptions")
    print("G05 constructed equality endpoints", equality_fixtures(), "across all ten signed exceptions")
    print("schedule sha256", hashlib.sha256(DATA.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
