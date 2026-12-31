"""Exact audit of two outcome-selected questions put to one H3 word."""

from functools import lru_cache
from itertools import permutations, product


ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
RHO = (0, 0, 1, 0)
J = (1, 0, 1, 0)
I = (0, -1, -1, 0)
EMPTY = (ZERO,) * 4


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def times(n, x):
    return tuple(n * a for a in x)


def neg(x):
    return times(-1, x)


def sub(x, y):
    return add(x, neg(y))


def even(x):
    return all(a % 2 == 0 for a in x)


def half(x):
    assert even(x)
    return tuple(a // 2 for a in x)


def reduced(c):
    # j^5 = 1 and j^4 = -(1 + j + j^2 + j^3).
    return tuple(a - c[4] for a in c[:4])


def mul(x, y):
    c = [0] * 5
    for i, a in enumerate(x):
        for k, b in enumerate(y):
            c[(i + k) % 5] += a * b
    return reduced(c)


def bar(x):
    return reduced((x[0], 0, x[3], x[2], x[1]))


@lru_cache(None)
def norm(x):
    """h(x) = a + b phi with phi = -(j^2 + j^3), returned as (a, b)."""
    v = mul(x, bar(x))
    assert v[1] == 0 and v[2] == v[3]
    return v[0], -v[2]


def tnorm(v):
    """Multiplication by h(J) = 2 - phi on a + b phi."""
    return 2 * v[0] - v[1], v[1] - v[0]


def q(x):
    a, b = norm(x)
    return 2 * a + b


def form(x, r):
    """The integer linear form Pi(x, r) = (q(x + r) - q(x - r)) / 2."""
    v = q(add(x, r)) - q(sub(x, r))
    assert v % 2 == 0
    return v // 2


@lru_cache(None)
def contact(x, y, root=RHO):
    if not even(sub(x, y)):
        return x, y
    m, v = half(add(x, y)), mul(root, half(sub(x, y)))
    return add(m, v), sub(m, v)


@lru_cache(None)
def collision(cell):
    x, y, c, w = cell
    if not even(sub(x, y)) or not even(sub(c, w)):
        return cell, 0
    d, f = half(sub(x, y)), half(sub(c, w))
    if d != ZERO and norm(f) == tnorm(norm(d)):
        tag, a, b = 1, mul(J, d), mul(I, f)
    elif f != ZERO and norm(d) == tnorm(norm(f)):
        tag, a, b = 2, mul(I, d), mul(J, f)
    else:
        return cell, 0
    m, s = half(add(x, y)), half(add(c, w))
    return (add(m, a), sub(m, a), add(s, b), sub(s, b)), tag


def transport(field, nx, ny, p, root=RHO):
    """C on a sparse field. Absent sites are zero cells and take part."""
    out = {s: list(c) for s, c in field.items()}
    moved = set()
    for (x, y), cell in field.items():
        for rail, word in enumerate(cell):
            if word == ZERO:
                continue
            place, size = (x, nx) if rail == 3 else (y, ny)
            tail = place % 2 == p
            other = (place + (1 if tail else -1)) % size
            site = (other, y) if rail == 3 else (x, other)
            old = field.get(site, EMPTY)[rail]
            pair = contact(word, old, root) if tail else contact(old, word, root)
            mine, theirs = pair if tail else (pair[1], pair[0])
            if mine != word:
                moved.update((((x, y), rail), (site, rail)))
                out[x, y][rail] = mine
                out.setdefault(site, list(EMPTY))[rail] = theirs
    return {s: tuple(c) for s, c in out.items() if tuple(c) != EMPTY}, moved


def collide(field):
    out, tags = {}, {}
    for site, cell in field.items():
        new, tag = collision(cell)
        if tag:
            tags[site] = tag
        if new != EMPTY:
            out[site] = new
    return out, tags


def tick(field, nx, ny, p):
    cut, moved = transport(field, nx, ny, p)
    out, tags = collide(cut)
    return out, 1 - p, moved, tags


def inverse(field, nx, ny, p):
    cut, _ = collide(field)
    return transport(cut, nx, ny, 1 - p, bar(RHO))[0], 1 - p


def account(field):
    m = r = ZERO
    a = b = 0
    for cell in field.values():
        m = add(m, add(cell[0], cell[1]))
        r = add(r, add(cell[2], cell[3]))
        for x in cell:
            v = norm(x)
            a, b = a + v[0], b + v[1]
    return m, r, (a, b), 2 * a + b


def put(field, site, rail, word):
    """A copy of the field with one word replaced."""
    cell = list(field.get(site, EMPTY))
    cell[rail] = word
    out = dict(field)
    out[site] = tuple(cell)
    if out[site] == EMPTY:
        del out[site]
    return out


NX, NY = 4, 8
S, P, D, M = (0, 1), (0, 2), (0, 3), (0, 4)
REFERENCE = {1: (-2, 0, 0, 0), -1: (0, 0, -2, 0)}
SAMPLES = {(1, 1): (-2, 2, -2, 0), (1, -1): (0, 2, 2, 4),
           (-1, 1): (-2, -2, -4, -4), (-1, -1): (2, 4, 2, 0)}
RECORD = {1: (-1, 0, -2, -1), -1: (-2, -1, 1, 1)}
SWITCH = {1: (-1, 1, 0, 1), -1: (3, 1, 0, 1)}
WRITE = {1: 3, -1: 8}
PERIOD = {1: 26, -1: 60}
SOURCE = (-1, -1, 3, 2)


def prepare(t, sample, reserve):
    field = {
        (0, 0): (ZERO, ZERO, (0, -1, -1, 1), ZERO),
        S: ((-3, -1, -1, 0), times(t, SOURCE), (-2, -2, -2, -1), (2, 2, 2, 1)),
        P: ((-1, 1, 0, 0), (-1, 3, 0, 2), (1, 0, 2, 3), (0, 0, -1, -1)),
        D: ((-1, 1, 2, 1), sample, (0, -1, -2, 0), (-2, -1, 0, 0)),
        M: ((3, 0, 0, 1), (1, 0, -2, -1), (1, 0, 2, 3), (0, -1, 0, -1)),
        (0, 5): (ZERO, ZERO, ONE, ZERO),
        (0, 6): (ZERO, ZERO, (0, -1, -2, 0), ZERO),
        (3, 1): (ZERO, ZERO, ZERO, (0, -1, -1, -1)),
        (1, 3): (ZERO, ZERO, ZERO, (0, -1, -1, 0)),
        (3, 3): (ZERO, ZERO, ZERO, (0, -1, -1, 0)),
        (2, 6): (ZERO, times(-t, SOURCE), ZERO, ZERO),
    }
    for y, word in zip((0, 2, 4), reserve):
        field[2, y] = (ZERO, word, ZERO, ZERO)
    for y in (1, 3, 5, 7):
        field[2, y] = (ZERO, ONE, ZERO, ZERO)
    return field


def step(field, bit):
    return tick(field, NX, NY, bit)


def preparations(every=True):
    for t in (1, -1):
        for signs, sample in SAMPLES.items():
            rest = [b for b in SAMPLES.values() if b != sample]
            for reserve in permutations(rest) if every else [tuple(rest)]:
                yield t, signs, sample, prepare(t, sample, reserve)


def forms():
    """All words at which both references make B act on the half-gap K."""
    k, both, first = sub(ONE, RHO), {}, 0
    for u in product(range(-4, 5), repeat=4):
        b = add(times(2, u), REFERENCE[1])
        tags = [collision((r, b, k, neg(k)))[1] for r in REFERENCE.values()]
        first += tags[0] != 0
        if all(tags):
            both[b] = tuple(tags)
    assert first == 20 and len(both) == 6
    level = {b: tags for b, tags in both.items() if q(b) == 28}
    assert set(level) == set(SAMPLES.values())
    for signs, b in SAMPLES.items():
        assert level[b] == tuple(2 if z == 1 else 1 for z in signs)
        values = tuple(form(b, r) for r in REFERENCE.values())
        assert values == tuple(16 if z == 1 else -4 for z in signs)
    print("words with an active branch for both references", len(both),
          "with q = 28", len(level), "PASS")


def orbits():
    balances, count = set(), 0
    for t, signs, sample, start in preparations():
        field, bit, write = start, 0, WRITE[t]
        result = signs[0] if t == 1 else signs[1]
        balances.add(account(start))
        count += 1
        for time in range(1, PERIOD[t] + 1):
            old = field, bit
            cut, _ = transport(field, NX, NY, bit)
            field, bit, _, tags = step(field, bit)
            assert inverse(field, NX, NY, bit) == old
            if time == 1:
                assert tags == {S: 2 if t == 1 else 1}
                assert field[S][2] == RECORD[t]
            if time < write:
                assert old[0][D] == start[D]
            if time == write:
                assert cut[D] == (REFERENCE[t],) + start[D][1:]
                assert tags == {D: 2 if result == 1 else 1}
            shown = write <= time <= write + 8
            assert q(field[D][3]) == ((13 if result == 1 else 3) if shown else 8)
            if time < PERIOD[t]:
                assert q(field[S][0]) == (33 if t == 1 else 22)
            assert (field == start) == (time == PERIOD[t])
        assert bit == 0 and q(start[S][0]) == 15
    assert len(balances) == 1 and next(iter(balances))[3] == 374
    print("complete orbits", count, "Q 374 periods 26 and 60 PASS")


def run(field, bit, time, last):
    """First collision at D up to the given time, with the word brought to it."""
    while time < last:
        cut, _ = transport(field, NX, NY, bit)
        field, bit, _, tags = step(field, bit)
        time += 1
        if D in tags:
            return time, cut[D][0], cut[D][1], tags[D]
    return None


def interventions():
    swaps = still = cuts = late = 0
    for t, signs, sample, start in preparations(False):
        donor = step(prepare(-t, sample, [b for b in SAMPLES.values()
                                          if b != sample]), 0)[0]
        states = [(start, 0)]
        for _ in range(8):
            states.append(step(*states[-1])[:2])
        expected = {z: (WRITE[z], REFERENCE[z], sample,
                        2 if signs[z == -1] == 1 else 1) for z in (1, -1)}
        for rail in range(4):
            field = put(states[1][0], S, rail, donor[S][rail])
            seen = run(field, 1, 1, 9)
            assert seen == expected[-t if rail == 2 else t]
            swaps += rail == 2
            still += rail != 2
        for time in (1,) if t == 1 else (1, 2):
            field, bit = states[time]
            word = field[S][2]
            field = put(put(field, S, 2, field.get((2, 7), EMPTY)[2]),
                        (2, 7), 2, word)
            assert account(field) == account(start)
            state, b, _, tags = step(field, bit)
            for _ in range(9):
                assert not tags
                state, b, _, tags = step(state, b)
            assert not tags and (state, b) == (field, bit)
            cuts += 1
        read = WRITE[t] - 1
        place = P if t == 1 else M
        field, bit = states[read]
        assert field[place][0] == SWITCH[t]
        seen = run(put(field, place, 0, SWITCH[-t]), bit, read, read + 1)
        assert seen == (WRITE[t],) + expected[-t][1:]
        late += 1
    print("exchange of the record c", swaps, "of a, b or w", still,
          "record moved away", cuts, "reference exchanged at a fixed tick",
          late, "PASS")


def other_bit():
    count = 0
    for t, _, _, start in preparations():
        if t == 1:
            one, bit, _, tags = step(start, 1)
            assert set(tags) == {S}
            two, bit, _, tags = step(one, bit)
            assert set(tags) == {S} and (two, bit) == (start, 1)
            count += 1
    print("initial bit 1 with t = +: period 2, no second measurement", count,
          "PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert mul(I, J) == ONE and norm(J) == (2, -1)
    forms()
    orbits()
    interventions()
    other_bit()
    print("VERIFY PASS")
