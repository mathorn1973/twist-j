"""Independent five-cyclic-coordinate audit of the frozen signed-current experiment."""
from functools import lru_cache
from hashlib import sha256
from itertools import product
from pathlib import Path

SOURCE_DIGEST = "4553945d3bf32574ffd55de917859497e9644394f506aaf01ff9492adb8eeedd"
WIDTH = 8
HEIGHT = 4
PLACES = tuple(product(range(WIDTH), range(HEIGHT)))


def normalize(coeffs):
    """1+z+z^2+z^3+z^4=0. Pick the representative with minimum zero."""
    coeffs = tuple(coeffs)
    low = min(coeffs)
    return tuple(a - low for a in coeffs)


def basis(a):
    return tuple(a[i] - a[4] for i in range(4))


def integer(n):
    return normalize((n, 0, 0, 0, 0))


@lru_cache(None)
def add(a, b):
    return normalize(x + y for x, y in zip(a, b))


@lru_cache(None)
def minus(a, b):
    return normalize(x - y for x, y in zip(a, b))


@lru_cache(None)
def scale(a, n):
    return normalize(x * n for x in a)


@lru_cache(None)
def times(a, b):
    return normalize(sum(a[u] * b[(n-u) % 5] for u in range(5)) for n in range(5))


@lru_cache(None)
def conjugate(a):
    return tuple(a[-n % 5] for n in range(5))


@lru_cache(None)
def herm(a):
    return times(a, conjugate(a))


def even(a):
    return all(n % 2 == 0 for n in a)


def half(a):
    assert even(a)
    return tuple(n // 2 for n in a)


ZERO = integer(0)
ONE = integer(1)
RHO = (0, 0, 1, 0, 0)
J = add(ONE, RHO)
D = minus(ONE, RHO)
J2 = times(J, J)
V = minus(ONE, J2)
B = scale(times(add(ONE, J2), D), -1)
# (1+rho)(-rho-rho^3)=1, from the sum of the five roots.
JINV = scale(add(RHO, times(RHO, times(RHO, RHO))), -1)
PHASES = tuple(tuple(int(n == (2*k) % 5) for n in range(5)) for k in range(5))
MAT_SITES = ((0,1), (3,2), (5,2))
RAD_SITES = ((1,0), (2,2), (3,3), (5,3), (6,2))


def prepare(s, k, control):
    grid = {p: [ZERO] * 4 for p in PLACES}
    grid[0, 0][1] = ZERO if control == "unbiased" else B
    rotate = -1 if control == "rotate" else 1
    grid[0, 0][1] = scale(grid[0, 0][1], rotate)
    signs = (-1, 0, 1)
    for t, seat in enumerate(MAT_SITES):
        label = signs[(signs.index(s) + t) % 3]
        grid[seat][:2] = [scale(V, 2 * label * rotate)] * 2
    for t, seat in enumerate(RAD_SITES):
        if t or control != "no_signal":
            grid[seat][3] = scale(times(J, PHASES[(k + t) % 5]), -4)
    return {p: tuple(cell) for p, cell in grid.items()}


@lru_cache(None)
def pair(a, b, backwards):
    diff = minus(a, b)
    if not even(diff):
        return a, b
    multiplier = conjugate(RHO) if backwards else RHO
    gain = times(half(diff), minus(multiplier, ONE))
    return add(a, gain), minus(b, gain)


def matching(grid, parity, backwards=False):
    output = {p: list(grid[p]) for p in PLACES}
    for p in PLACES:
        x, y = p
        for rail in range(4):
            if rail == 3:
                if x % 2 != parity:
                    continue
                neighbour = ((x+1) % WIDTH, y)
            else:
                if y % 2 != parity:
                    continue
                neighbour = (x, (y+1) % HEIGHT)
            left, right = pair(grid[p][rail], grid[neighbour][rail], backwards)
            output[p][rail] = left
            output[neighbour][rail] = right
    return {p: tuple(cell) for p, cell in output.items()}


@lru_cache(None)
def scatter(cell):
    a, b, c, e = cell
    md, rd = minus(a, b), minus(c, e)
    if not (even(md) and even(rd)):
        return cell, 0
    d, f = half(md), half(rd)
    if d != ZERO and herm(f) == herm(times(J, d)):
        z, y, tag = times(J, d), times(JINV, f), 1
    elif f != ZERO and herm(d) == herm(times(J, f)):
        z, y, tag = times(JINV, d), times(J, f), 2
    else:
        return cell, 0
    # Move only the changes of half-gaps, retaining each pair's entire center.
    mchange, rchange = minus(z, d), minus(y, f)
    return (add(a, mchange), minus(b, mchange),
            add(c, rchange), minus(e, rchange)), tag


def collide(grid):
    pairs = {p: scatter(grid[p]) for p in PLACES}
    return {p: entry[0] for p, entry in pairs.items()}, tuple(pairs[p][1] for p in PLACES)


def ledger(grid):
    m = u = h = ZERO
    for a, b, c, e in grid.values():
        m = add(m, add(a, b))
        u = add(u, add(c, e))
        for x in (a, b, c, e):
            h = add(h, herm(x))
    trace = 5*h[0] - sum(h)
    assert trace % 2 == 0
    return basis(m), basis(u), basis(h), trace // 2


def run(grid):
    cuts = [grid]
    tags = []
    account = ledger(grid)
    for bit in (0, 1):
        transport = matching(cuts[-1], bit)
        collision, which = collide(transport)
        assert ledger(transport) == ledger(collision) == account
        cuts.extend((transport, collision))
        tags.append(which)
    state = cuts[-1]
    for bit in (1, 0):
        pre, _ = collide(state)
        assert pre == cuts[2*bit+1]
        state = matching(pre, bit, backwards=True)
        assert state == cuts[2*bit]
    return account, tags, cuts


def signed_current(x):
    coeff = basis(x)
    return coeff[3] - coeff[1]


def raw_prediction(s, phase):
    factor = {1: add(J, ONE), 0: scale(J, 2), -1: times(J, add(J, ONE))}
    return scale(times(factor[s], times(D, phase)), -1)


def residue(x):
    return tuple(n % 2 for n in basis(x))


def main():
    path = Path("reproduce/h3-referenced-record/verify.py")
    assert sha256(path.read_bytes()).hexdigest() == SOURCE_DIGEST
    assert times(J, JINV) == ONE
    codes = {}
    untouched = {}
    onward = set()
    ledgers = {}
    for s, k in product((-1,0,1), range(5)):
        for name in ("base", "no_signal", "unbiased", "rotate"):
            account, tags, cuts = run(prepare(s, k, name))
            ledgers.setdefault(name, set()).add(account)
            raw = cuts[2][0, 0][3]
            if name == "base":
                original_tags, original_cuts = tags, cuts
                change = minus(cuts[1][0, 0][0], cuts[0][0, 0][0])
                assert change == scale(times(D, V), s)
                assert signed_current(change) == -s
                assert raw == raw_prediction(s, PHASES[k])
                assert tags[0][PLACES.index((0,0))] == {1:1, 0:0, -1:2}[s]
                codes[s, k] = raw
                expected = scale(times(times(J, times(D,D)), PHASES[k]), -1) if s == 0 else ZERO
                actual = cuts[3][7, 0][3]
                assert actual == expected
                onward.add(actual)
                print("ROW", s, k, "current", -s, "raw_CORR", basis(raw), "shell", basis(herm(raw)))
            elif name == "no_signal":
                assert raw == ZERO
            elif name == "unbiased":
                untouched[s, k] = raw
            else:
                assert tags == original_tags
                assert all(a[p][2:] == b[p][2:]
                           for a,b in zip(cuts, original_cuts) for p in PLACES)
    assert len(set(codes.values())) == 15 and len(onward) == 6
    assert all(untouched[-1,k] == untouched[1,k] for k in range(5))
    assert len(ledgers["base"]) == 1
    for name in ledgers:
        print("ACCOUNTS", name, sorted(ledgers[name]))
    # A refused partner w always returns w. Within its residue class the
    # accepted-neighbour map has nonzero slope (1-rho)/2, hence is injective.
    # The representative w itself may already be an accepted output.
    populations = {}
    for u in product(range(2), repeat=4):
        w = normalize((*u,0))
        n = sum(residue(code) == u for code in codes.values())
        words = {pair(w, code, False)[0] for code in codes.values()}
        assert len(words) <= n+1
        populations[u] = n
        print("RESIDUE", u, "matched", n, "representative_output_count", len(words))
        if w == ZERO:
            assert n == 5 and len(words) == 6
    assert max(populations.values()) == 5
    assert sorted(populations.values()) == [0]*5 + [1]*10 + [5]
    print("PASS 15 funded preparations 45 controls 240 conserved poststage cuts 60 full reversals")


if __name__ == "__main__":
    main()
