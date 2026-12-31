"""Exact audit of phase readings on one finite H3 clock family."""

from itertools import combinations, product


ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)


def add(*xs):
    return tuple(map(sum, zip(*xs)))


def neg(x):
    return tuple(-a for a in x)


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def times(n, x):
    return tuple(n * a for a in x)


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


def root(k):
    """The word j^k."""
    c = [0] * 5
    c[k % 5] = 1
    return reduced(c)


def bar(x):
    return reduced((x[0], 0, x[3], x[2], x[1]))


def norm(x):
    return mul(x, bar(x))


def q(x):
    s = 5 * sum(a * a for a in x) - sum(x) ** 2
    assert s % 2 == 0
    return s // 2


RHO = root(2)
J = add(ONE, RHO)
I = neg(add(root(1), root(2)))


def contact(x, y):
    d = sub(x, y)
    if not even(d):
        return x, y
    s, r = add(x, y), mul(RHO, d)
    return half(add(s, r)), half(sub(s, r))


def ring_step(x, p):
    """One tick of C on a single ring."""
    n, out = len(x), list(x)
    for tail in range(p, n, 2):
        head = (tail + 1) % n
        out[tail], out[head] = contact(x[tail], x[head])
    return tuple(out)


# Elements a + i b of O[i] are pairs of words.
CZERO, CONE, CI = (ZERO, ZERO), (ONE, ZERO), (ZERO, ONE)


def cadd(*xs):
    return add(*[a for a, _ in xs]), add(*[b for _, b in xs])


def cneg(x):
    return neg(x[0]), neg(x[1])


def cmul(x, y):
    return (sub(mul(x[0], y[0]), mul(x[1], y[1])),
            add(mul(x[0], y[1]), mul(x[1], y[0])))


def cpowers(x, n):
    out = [CONE]
    for _ in range(n - 1):
        out.append(cmul(out[-1], x))
    return out


def lift(x):
    return x, ZERO


F = cmul(cneg(CI), lift(root(1)))
FP = cpowers(F, 20)
W = root(2)
THETA = cpowers(cmul(CI, lift(W)), 20)

ROWS = ("0001033101", "0002033202", "0003032203", "0004042204",
        "0010133010", "0012123312", "0013133313", "0014133414")
CYCLES = ("10000100111111111100", "10100101000000000000")
PAIRS = {1: ("P15 P17", "M24 M22", "P00 P15"),
         2: ("M11 M26",),
         3: ("P19 P24", "P06 P11", "M22 M37", "P08 M28", "M13 P13"),
         4: ("P02 P33",),
         5: ("P08 M20",)}


def signed(digits):
    return tuple(times((-1) ** y, root(2 * int(e)))
                 for y, e in enumerate(digits))


def shift(x, s):
    return tuple(x[(y - s) % 10] for y in range(10))


def cuts(x, p, n):
    out = [x]
    for k in range(n - 1):
        out.append(ring_step(out[-1], (p + k) % 2))
    return out


def port(x, mu):
    return lift(add(*[mul(root(mu * y), w) for y, w in enumerate(x)]))


def observable(run, sigma):
    return cadd(*[cmul(FP[-r % 20], port(run[r], sigma)) for r in range(4)])


UNIT = {times(s, root(2 * k)): k for s in (1, -1) for k in range(5)}


def closure():
    family = {}
    for row, digits in enumerate(ROWS):
        sigma = 1 if row < 4 else -1
        start = signed(digits)
        run = cuts(start, 0, 21)
        assert run[4] == shift(start, 4 * sigma) and run[20] == start
        for t, s, k, g in product(range(20), range(10), range(5), (1, -1)):
            unit = times(g, root(2 * k))
            x = tuple(mul(unit, w) for w in shift(run[t], s))
            assert family.setdefault((x, (t + s) % 2), sigma) == sigma
    assert all((ring_step(x, p), 1 - p) in family for x, p in family)
    print("family states", len(family), "both directions",
          sorted(list(family.values()).count(s) for s in (1, -1)), "PASS")
    return family


def rotation(family):
    d = sub(ONE, RHO)
    base = cmul(cadd(lift(root(1)), CI), lift(mul(root(3), norm(d))))
    phase = {cmul(base, z): h for h, z in enumerate(FP)}
    assert len(phase) == 20 and CZERO not in phase
    label = {}
    for (x, p), sigma in family.items():
        label[x, p] = phase[observable(cuts(x, p, 4), sigma)]
    for x, p in family:
        assert label[ring_step(x, p), 1 - p] == (label[x, p] + 1) % 20
    rows = [label[signed(e), 0] for e in ROWS]
    assert rows == [5, 0, 5, 0, 19, 4, 19, 4]
    print("Z = Z* f^h and Z gains f on all states; rows h", rows, "PASS")
    return label


def spectrum():
    for row, digits in enumerate(ROWS):
        sigma = 1 if row < 4 else -1
        run, table = cuts(signed(digits), 0, 4), []
        for eps in (1, -1):
            for m in range(4):
                # 1/lambda = i j^(-eps) (-i)^m.
                back = cmul(CI, lift(root(-eps)))
                for _ in range(m):
                    back = cmul(back, cneg(CI))
                b = cpowers(back, 4)
                u = cadd(*[cmul(b[r], port(run[r], eps * sigma))
                           for r in range(4)])
                table.append(q(u[0]) + q(u[1]))
        assert table == ([30, 45, 30, 375, 130, 20, 130, 0]
                         if row in (0, 3, 4, 5)
                         else [30, 5, 30, 375, 80, 40, 80, 0])
    print("frequencies: four present on the matching port, only -1/j absent "
          "on the other PASS")


def readers(family):
    # All weights are multiplied by the common denominator 1 - w.
    den = lift(sub(ONE, W))
    seven = [None] * 7
    seven[3] = den
    for r in range(3):
        seven[r] = cadd(THETA[(r - 3) % 20], lift(neg(W)))
        seven[r + 4] = cadd(den, cneg(seven[r]))
    for (x, p), sigma in family.items():
        run = cuts(x, p, 7)
        value = cadd(*[cmul(cmul(FP[-t % 20], seven[t]),
                            cadd(port(run[t], 1), port(run[t], -1)))
                       for t in range(7)])
        assert value == cmul(den, observable(run, sigma))
    print("one fixed seven-cut reader gives Z on all states PASS")


def independent(vectors, prime):
    rows = []
    for v in vectors:
        for k, u in rows:
            if v[k]:
                v = [(a - v[k] * b) % prime for a, b in zip(v, u)]
        k = next((k for k, a in enumerate(v) if a), None)
        if k is None:
            return False
        inverse = pow(v[k], -1, prime)
        rows.append((k, [a * inverse % prime for a in v]))
    return True


def lower_bounds():
    prime = 41
    f = next(g for g in range(2, prime) if pow(g, 20, prime) == 1
             and pow(g, 10, prime) != 1 and pow(g, 4, prime) != 1)
    i, j = pow(f, 15, prime), pow(f, 16, prime)
    assert i * i % prime == prime - 1 and -i * j % prime == f
    freq = [-i * j * pow(i, m, prime) % prime for m in range(4)]
    freq += [-i * pow(j, 4, prime) * pow(i, m, prime) % prime
             for m in range(3)]
    assert freq[0] == f and len(set(freq)) == 7
    for size, cap, dim in ((6, 2, 7), (3, 1, 4)):
        target, count = [1] + [0] * (dim - 1), 0
        for times_ in combinations(range(20), size):
            if max(sum(t % 4 == r for t in times_) for r in range(4)) > cap:
                continue
            columns = [[pow(g, t, prime) for g in freq[:dim]] for t in times_]
            assert independent([target] + columns, prime)
            count += 1
        assert count == {6: 19000, 3: 500}[size]
        print("no reader with", size, "cuts,",
              "either direction" if dim == 7 else "direction supplied",
              "sets", count, "PASS")


def bits(family, label):
    sums = {}
    for c, s in product((0, 1), range(0, 20, 2)):
        a = lift(times(3, sub(ONE, root(2 * (c + 1)))))
        value = cmul(FP[s], a)
        assert value[1] == ZERO
        sums[value[0]] = c, s
    assert len(sums) == 20
    for (x, p), sigma in family.items():
        c, s = sums[add(*x)]
        u = (label[x, p] - 5 * (1 - c) - s) % 20
        flip = (p + u + (sigma < 0)) % 2
        for t, y in enumerate(cuts(x, p, 20)):
            d = (UNIT[y[0]] - UNIT[y[5]]) % 5
            assert d and (d in (2, 4)) == bool(
                int(CYCLES[c][(u + t) % 20]) ^ flip)
    words = [tuple(int(CYCLES[c][(u + t) % 20]) ^ e for t in range(12))
             for c, u, e in product((0, 1), range(20), (0, 1))]
    counts = [len({w[:n] for w in words}) for n in (10, 11, 12)]
    assert counts[2] == 80
    print("bit rule on all states; distinct records of 10, 11, 12 bits",
          counts, "PASS")
    x, y = signed("4402022202"), signed("0203320200")
    assert add(*x) == add(*y) and (label[x, 0], label[y, 0]) == (7, 8)
    a, b = (["".join(str(int((UNIT[v[0]] - UNIT[v[5]]) % 5 in (2, 4)))
                     for v in cuts(z, 0, 13)[1:])][0] for z in (x, y))
    assert a[:11] == b[:11] and a != b
    print("eleven equal bits from cut one, h 8 and 9:", a, b, "PASS")


def sensors(family, label):
    seeds = {"P": signed("0002033202"), "M": signed("4402022202")}
    for d, rows in PAIRS.items():
        covered = set()
        for row in rows:
            ends = []
            for code in row.split():
                t, a = int(code[1]), int(code[2])
                assert (t + a) % 2 == 0
                x = shift(cuts(seeds[code[0]], 0, t + 1)[t], a)
                assert (x, 0) in family
                record = [(UNIT[v[0]] - UNIT[v[d]]) % 5
                          for v in cuts(x, 0, 11)]
                ends.append((add(*x), label[x, 0], family[x, 0], record))
            (sa, ha, da, ra), (sb, hb, db, rb) = ends
            assert sa == sb and ha != hb
            assert da == db or (ha - hb) % 2
            covered |= {m for m in range(32)
                        if all((m >> a) & 1 == (m >> b) & 1
                               for a, b in zip(ra, rb))}
        assert len(covered) == 32
    print("eleven pairs defeat every binary function at distances 1 to 5 PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert mul(I, J) == ONE and cmul(FP[19], F) == CONE
    states = closure()
    phases = rotation(states)
    spectrum()
    readers(states)
    lower_bounds()
    bits(states, phases)
    sensors(states, phases)
    print("VERIFY PASS")
