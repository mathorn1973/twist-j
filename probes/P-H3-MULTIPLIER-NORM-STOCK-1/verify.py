"""Exact audit of H3 sector multipliers, invariant stock and embedding exchange."""

from itertools import product


ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
RHO = (0, 0, 1, 0)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def neg(x):
    return tuple(-a for a in x)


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
        if a:
            for k, b in enumerate(y):
                c[(i + k) % 5] += a * b
    return reduced(c)


def power(x, e):
    """The automorphism j -> j^e applied to a word."""
    c = [0] * 5
    for i, a in enumerate(x):
        c[i * e % 5] += a
    return reduced(c)


def bar(x):
    return power(x, 4)


def norm(x):
    """h(x) = a + b phi with phi = -(j^2 + j^3), returned as (a, b)."""
    v = mul(x, bar(x))
    assert v[1] == 0 and v[2] == v[3]
    return v[0], -v[2]


def tnorm(v):
    """Multiplication by T = 2 - phi on a + b phi."""
    a, b = v
    return 2 * a - b, b - a


def stock(v):
    """(Q, D) of a + b phi."""
    return 2 * v[0] + v[1], v[1]


def invariant(v):
    q, d = stock(v)
    return q * q - 5 * d * d


def q(x):
    return stock(norm(x))[0]


J = add(ONE, RHO)
I = (0, -1, -1, 0)
PHI = (0, 0, -1, -1)
RBAR = bar(RHO)


def contact(x, y, root=RHO):
    if not even(sub(x, y)):
        return x, y
    m, v = half(add(x, y)), mul(root, half(sub(x, y)))
    return add(m, v), sub(m, v)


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


def transport(field, nx, ny, p, root):
    out = {site: list(cell) for site, cell in field.items()}
    gains = []
    for (x, y), cell in field.items():
        for rail, tail in enumerate(cell):
            if (x if rail == 3 else y) % 2 != p:
                continue
            head = ((x + 1) % nx, y) if rail == 3 else (x, (y + 1) % ny)
            old = field[head][rail]
            if tail == old:
                continue
            out[x, y][rail], out[head][rail] = contact(tail, old, root)
            gain = q(out[head][rail]) - q(old)
            if gain:
                gains.append((head, rail, gain))
    return {s: tuple(c) for s, c in out.items()}, gains


def tick(field, nx, ny, p):
    cut, gains = transport(field, nx, ny, p, RHO)
    out, tags = {}, []
    for site, cell in cut.items():
        out[site], tag = collision(cell)
        if tag:
            tags.append((site, tag))
    return out, 1 - p, gains, tags


def inverse(field, nx, ny, p):
    cut = {site: collision(cell)[0] for site, cell in field.items()}
    return transport(cut, nx, ny, 1 - p, RBAR)[0], 1 - p


def account(field):
    a = b = 0
    for cell in field.values():
        for x in cell:
            v = norm(x)
            a, b = a + v[0], b + v[1]
    return a, b


def torus(nx, ny, cells):
    return {s: cells.get(s, (ZERO,) * 4) for s in product(range(nx), range(ny))}


def sectors(field, c, e):
    return {s: (mul(c, x), mul(c, y), mul(e, z), mul(e, w))
            for s, (x, y, z, w) in field.items()}


class Words:
    """A fixed linear congruential sequence, so that no library RNG is used."""

    def __init__(self, seed):
        self.state = seed

    def below(self, n):
        self.state = (self.state * 1103515245 + 12345) % 2**31
        return (self.state >> 16) % n

    def word(self, r):
        return tuple(self.below(2 * r + 1) - r for _ in range(4))


def power_j(k):
    x = ONE
    for _ in range(k):
        x = mul(x, (0, 1, 0, 0))
    return x


def multipliers():
    residues = list(product((0, 1), repeat=4))
    zero_products = sum(even(mul(x, y)) for x in residues for y in residues
                        if x != ZERO and y != ZERO)
    assert zero_products == 0
    p = (2, 1, 0, 0)
    s, t = mul(p, power(p, 2)), mul(p, power(p, 3))
    assert invariant(norm(p)) == 4 * 11 and norm(s) == norm(t)
    units = [u for k in range(5) for u in (power_j(k), neg(power_j(k)))]
    assert all(t != mul(u, s) for u in units)
    good = [(PHI, PHI), (J, J), (J, mul(RHO, J)), (ONE, neg(ONE)),
            ((3, 0, 0, 0), (0, 3, 0, 0)), (s, t), (t, neg(s)), (p, bar(p))]
    source, histories, ticks, active = Words(20261228), 0, 0, [0, 0]
    for nx, ny in ((2, 2), (2, 4), (4, 2)):
        for bit in (0, 1):
            for number, (c, e) in enumerate(good * 2):
                assert not even(c) and not even(e) and norm(c) == norm(e)
                cells = {}
                for site in product(range(nx), range(ny)):
                    m, f = source.word(1), source.word(1)
                    d = source.word(1)
                    if d == ZERO:
                        d = ONE
                    g = mul(J, d) if number % 2 else mul(I, d)
                    cells[site] = (add(m, d), sub(m, d), add(f, g), sub(f, g))
                # Start after C, then undo that C, so that B is active at once.
                field = transport(cells, nx, ny, bit, RBAR)[0]
                scaled, phase = sectors(field, c, e), bit
                assert stock_factor(field, scaled, c)
                for _ in range(6):
                    field, after, _, tags = tick(field, nx, ny, phase)
                    scaled, other, _, tags2 = tick(scaled, nx, ny, phase)
                    assert after == other and tags == tags2
                    assert scaled == sectors(field, c, e)
                    phase = after
                    ticks += 1
                    for _, tag in tags:
                        active[tag - 1] += 1
                histories += 1
    assert active[0] and active[1]
    print("multipliers: residue field PASS, pairs", len(good), "histories",
          histories, "ticks", ticks, "active B1/B2", *active, "PASS")
    failures = 0
    lone = torus(2, 2, {(0, 0): (ONE, ZERO, ZERO, ZERO)})
    ray = torus(2, 2, {(0, 0): (ZERO, ZERO, ONE, ZERO)})
    cell = torus(2, 2, {(0, 0): (ONE, neg(ONE), J, neg(J))})
    two = (2, 0, 0, 0)
    for field, c, e in ((lone, two, ONE), (lone, mul(two, J), J), (ray, ONE, two),
                        (cell, ONE, PHI), (cell, PHI, ONE), (cell, ONE, J),
                        (cell, ZERO, ONE), (cell, ONE, ZERO)):
        assert even(c) or even(e) or norm(c) != norm(e)
        direct = tick(sectors(field, c, e), 2, 2, 0)[0]
        assert direct != sectors(tick(field, 2, 2, 0)[0], c, e)
        failures += 1
    print("excluded multipliers with an explicit failure", failures, "PASS")


def stock_factor(field, scaled, c):
    n = norm(c)
    factor = n[0] * n[0] + n[0] * n[1] - n[1] * n[1]
    return invariant(account(scaled)) == factor * invariant(account(field))


def low_words():
    """All words of cost at most three; sum z_i^2 <= 2q makes the box complete."""
    words = [x for x in product(range(-2, 3), repeat=4) if q(x) <= 3]
    cost = {x: q(x) for x in words}
    assert sorted(cost.values()) == [0] + [2] * 10 + [3] * 20
    for x in words:
        for y in words:
            for root in (RHO, RBAR):
                out = contact(x, y, root)
                assert sorted(map(q, out)) == sorted((cost[x], cost[y]))
                if even(sub(x, y)):
                    assert add(x, y) == ZERO or x == y
    pairs = [(x, y) for x in words for y in words if even(sub(x, y))]
    cells = active = 0
    for x, y in pairs:
        for z, w in pairs:
            cells += 1
            out, tag = collision((x, y, z, w))
            if tag:
                active += 1
                assert add(x, y) == ZERO == add(z, w)
                assert sorted(map(q, out)) == [2, 2, 3, 3]
    print("cost at most three: words", len(words), "ordered pairs", len(words)**2,
          "admitted cells", cells, "active", active, "PASS")


def reduction():
    count, best = 0, {8: None, 10: None, 14: None}
    for total in range(1, 401):
        for d in range(-total, total + 1):
            if (total - d) % 2 or total * total <= 5 * d * d:
                continue
            count += 1
            a, m = (total, d), total * total - 5 * d * d
            while 5 * abs(a[1]) > a[0]:
                s = -1 if a[1] > 0 else 1
                b = ((3 * a[0] + 5 * s * a[1]) // 2, (3 * a[1] + s * a[0]) // 2)
                assert 0 < b[0] < a[0] and b[0] * b[0] - 5 * b[1] * b[1] == m
                a = b
            assert 5 * m >= 4 * a[0] * a[0]
            for bound in best:
                if a[0] >= bound and (best[bound] is None or m < best[bound]):
                    best[bound] = m
    assert best == {8: 64, 10: 80, 14: 176}
    v = (7, -3)
    p2 = norm(PHI)
    assert p2 == (1, 1)
    w = (v[0] * p2[0] + v[1] * p2[1], v[0] * p2[1] + v[1] * p2[0] + v[1] * p2[1])
    big, d = stock(v)
    assert stock(w) == ((3 * big + 5 * d) // 2, (3 * d + big) // 2)
    print("accounts reduced", count, "least M at reduced Q>=8,10,14:",
          best[8], best[10], best[14])


def witnesses():
    tested = 0
    two = (2, 0, 0, 0)
    for nx, ny in ((2, 2), (2, 4), (4, 2), (4, 6)):
        for p in (0, 1):
            t, h = (0, p), (0, (p + 1) % ny)
            for cells, qd, m in (
                ({t: (two, ZERO, ZERO, ZERO)}, (8, 0), 64),
                ({h: (ONE, neg(ONE), J, neg(J))}, (10, -2), 80),
                ({t: (sub(ONE, RBAR), ZERO, ZERO, ZERO),
                  h: (add(ONE, RBAR), ZERO, J, neg(J))}, (14, -2), 176),
            ):
                field = torus(nx, ny, cells)
                v = account(field)
                assert stock(v) == qd and invariant(v) == m
                out, bit, gains, tags = tick(field, nx, ny, p)
                assert bool(gains) == (m != 80) and bool(tags) == (m != 64)
                assert account(out) == v and inverse(out, nx, ny, bit) == (field, p)
                tested += 1
    print("witnesses", tested, "M = 64, 80, 176 PASS")


def orbit(field, nx, ny):
    start, state, phase, v = field, field, 0, account(field)
    gains, tags = [], []
    for time in range(1, 201):
        before = state, phase
        state, phase, g, b = tick(state, nx, ny, phase)
        assert account(state) == v and inverse(state, nx, ny, phase) == before
        gains += [(time, x[2]) for x in g]
        tags += [(time, site, tag) for site, tag in b]
        if (state, phase) == (start, 0):
            return time, gains, tags
    raise AssertionError("no return")


def sums(field):
    m = r = ZERO
    for x, y, z, w in field.values():
        m, r = add(m, add(x, y)), add(r, add(z, w))
    return m, r


def exchange():
    lone = torus(2, 2, {(0, 0): ((2, 0, 0, 0), ZERO, ZERO, ZERO)})
    out = tick(lone, 2, 2, 0)[0]
    image = lambda f, e: {s: tuple(power(x, e) for x in c) for s, c in f.items()}
    for e in (2, 3, 4):
        assert image(lone, e) == lone and image(out, e) != out
    j4 = power_j(4)
    a, b = add(ONE, j4), sub(ONE, j4)
    current = torus(2, 4, {(0, y): (x, ZERO, ZERO, ZERO)
                           for y, x in enumerate((a, b, neg(a), neg(b)))})
    local = torus(2, 4, {
        (0, 0): ((2, 0, 0, 0), ZERO, ZERO, ZERO),
        (0, 1): (ZERO, (-1, -1, 0, 0), J, neg(J)),
        (0, 2): (neg(J), ZERO, ZERO, ZERO)})
    for name, field in (("current", current), ("collision", local)):
        other = image(field, 2)
        first, second = orbit(field, 2, 4), orbit(other, 2, 4)
        qd, qd2 = stock(account(field)), stock(account(other))
        assert qd2 == (qd[0], -qd[1])
        if name == "current":
            assert sums(field) == sums(other) == (ZERO, ZERO)
            assert not first[1] and second[1] and not first[2] and not second[2]
            assert {time for time, _ in second[1]} == set(range(1, second[0] + 1))
        else:
            assert not first[2] and second[2]
        for label, run, z in (("input", first, qd), ("image", second, qd2)):
            print("exchange", name, label, "(Q,D)", z, "period", run[0],
                  "gains", len(run[1]), "active B", run[2])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert mul(I, J) == ONE and mul(RHO, RBAR) == ONE and norm(J) == (2, -1)
    multipliers()
    low_words()
    reduction()
    witnesses()
    exchange()
    print("VERIFY PASS")
