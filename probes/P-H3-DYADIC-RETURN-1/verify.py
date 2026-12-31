"""Exact audit of the dyadic return times of single H3 rings."""

from itertools import product
from math import gcd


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


class Words:
    """A fixed linear congruential sequence, so that no library RNG is used."""

    def __init__(self, seed):
        self.state = seed

    def below(self, n):
        self.state = (self.state * 1103515245 + 12345) % 2**31
        return (self.state >> 16) % n

    def word(self, r):
        return tuple(self.below(2 * r + 1) - r for _ in range(4))


def times(n, x):
    return tuple(n * a for a in x)


def ring_step(x, p):
    """One tick of C on a single ring."""
    n, out = len(x), list(x)
    for tail in range(p, n, 2):
        head = (tail + 1) % n
        out[tail], out[head] = contact(x[tail], x[head])
    return out, 1 - p


def return_time(k):
    return (8 * 4**k - 5) // 3


def test(z, k, p):
    """(passes everywhere, some value outside 2O, some edge passed by mirror)."""
    n, m = len(z), len(z) // 2
    s = [add(z[2 * i + p], z[(2 * i + p + 1) % n]) for i in range(m)]
    for _ in range(k):
        s = [add(s[i], s[(i + 1) % m]) for i in range(m)]
    passes, odd, mirror = True, False, False
    for i in range(m):
        if not even(s[i]):
            odd = True
            continue
        e = 2 * i + p + k
        if all(z[(e - r) % n] == z[(e + 1 + r) % n] for r in range(k + 1)):
            mirror = True
        else:
            passes = False
    return passes, odd, mirror


def ring_returns(x, p, limit):
    """First return of all words, and first return including the bit."""
    y, bit, first = list(x), p, None
    for time in range(1, limit + 1):
        y, bit = ring_step(y, bit)
        if y == x:
            first = first or time
            if bit == p:
                return first, time
    return first, None


def units():
    x = ONE
    for a in range(1, 6):
        x = mul(x, RHO)
        assert even(add(ONE, x)) == (a == 5)
    print("units 1+rho^a, a=1..4: PASS; rho^5=1", x == ONE)


def rings():
    source, rows = Words(20261229), []
    for k in range(4):
        wanted = {"nonzero": 24, "mirror": 24, "all even": 12, "both bits": 12}
        done, failed = dict.fromkeys(wanted, 0), 0
        for _ in range(200000):
            if all(done[c] >= wanted[c] for c in wanted):
                break
            n = 2 * (1 + source.below(5))
            z = [source.word(1) if source.below(2) else ZERO for _ in range(n)]
            if source.below(2):
                # Impose a mirror patch.
                a = source.below(n)
                for r in range(source.below(n // 2 + 1)):
                    z[(a + 1 + r) % n] = z[(a - r) % n]
            shift, p = source.word(2), source.below(2)
            passes, odd, mirror = test(z, k, p)
            if not passes:
                failed += 1
                continue
            other = test(z, k, 1 - p)
            if not odd:
                kind = "all even"
            elif other[0] and other[1]:
                kind = "both bits"
            else:
                kind = "mirror" if mirror else "nonzero"
            if done[kind] >= wanted[kind]:
                continue
            x = [add(shift, times(2**k, w)) for w in z]
            if kind == "all even":
                y, bit = x, p
                for _ in range(return_time(k)):
                    y, bit = ring_step(y, bit)
                assert y == x and bit == 1 - p
            else:
                first, full = ring_returns(x, p, 2 * return_time(k))
                assert first == return_time(k)
                if kind == "both bits":
                    assert full == 2 * return_time(k)
            done[kind] += 1
        rows.append((k, done, failed))
    for k, done, failed in rows:
        assert k > 2 or all(done.values())
        print("rings K", k, "t_K", return_time(k), "followed",
              " ".join(c + " " + str(done[c]) for c in done),
              "failing fields skipped", failed, "PASS")


def follow(field, nx, ny, p, limit):
    """Complete H3 orbit; returns first return of the words and full period."""
    state, bit, first, v = field, p, None, account(field)
    for time in range(1, limit + 1):
        before = state, bit
        state, bit, _, tags = tick(state, nx, ny, bit)
        assert not tags and account(state) == v
        assert inverse(state, nx, ny, bit) == before
        if state == field:
            first = first or time
            if bit == p:
                return first, time
    raise AssertionError("no return")


def family():
    words = (neg(ONE), ZERO, PHI, ZERO, sub(ONE, PHI), ZERO)
    for k in range(5):
        x = [times(2**k, w) for w in words]
        total = ZERO
        for w in x:
            total = add(total, w)
        field = torus(2, 6, {(0, y): (w, ZERO, ZERO, ZERO)
                             for y, w in enumerate(x)})
        stocks = stock(account(field))
        assert total == ZERO and stocks == (8 * 4**k, 0)
        for p in (0, 1):
            assert test(words, k, p) == (True, True, False)
        first, full = follow(field, 2, 6, 0, 2 * return_time(k))
        assert first == return_time(k) and 3 * full == 2 * stocks[0] - 10
        print("family K", k, "Q", stocks[0], "first return", first,
              "period", full, "PASS")


def joint():
    lone = [ONE] + [ZERO] * 7
    fast, slow = [times(2, w) for w in lone], [times(8, w) for w in lone]
    matter = torus(2, 8, {(0, y): (fast[y], slow[y], ZERO, ZERO)
                          for y in range(8)})
    cells = {(x, y): [ZERO] * 4 for x in range(8) for y in range(4)}
    for y in range(4):
        cells[3, y][2] = (fast[:4])[y]
    for x in range(8):
        cells[x, 1][3] = slow[x]
    light = torus(8, 4, {s: tuple(c) for s, c in cells.items()})
    a, b = return_time(1), return_time(3)
    common = a * b // gcd(a, b)
    for name, field, nx, ny in (("matter", matter, 2, 8), ("radiation", light, 8, 4)):
        first, full = follow(field, nx, ny, 0, 2 * common)
        assert (first, full) == (common, 2 * common)
        print("joint", name, "K=1,3 first return", first, "period", full, "PASS")


def lone_words():
    cases = 0
    for k in (0, 1, 3):
        for n in range(2 * k + 2, 2 * k + 7, 2):
            for w in (ONE, J, PHI, (3, -2, 0, 1)):
                for place in (0, 1):
                    z = [ZERO] * n
                    z[place] = w
                    x = [times(2**k, v) for v in z]
                    assert test(z, k, 0)[:2] == test(z, k, 1)[:2] == (True, True)
                    t = return_time(k)
                    assert ring_returns(x, 0, 2 * t) == (t, 2 * t)
                    cases += 1
    print("lone words K=0,1,3 cases", cases, "PASS")
    cases = 0
    for n in (6, 8, 10):
        for w in (ONE, J, PHI, (3, -2, 0, 1)):
            for p in (0, 1):
                z = [w] + [ZERO] * (n - 1)
                x = [times(4, v) for v in z]
                assert not test(z, 2, p)[0]
                assert ring_returns(x, p, 400) == (169, 338)
                cases += 1
    print("lone words 4w cases", cases, "t_2 =", return_time(2),
          "first return 169 period 338 PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert mul(I, J) == ONE and mul(RHO, RBAR) == ONE and norm(J) == (2, -1)
    units()
    rings()
    family()
    joint()
    lone_words()
    print("VERIFY PASS")
