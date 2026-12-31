"""Exact audit of a return time and an autonomous contact of H3."""

from itertools import product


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
T = norm(J)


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


def collision(cell):
    x, y, c, w = cell
    if not even(sub(x, y)) or not even(sub(c, w)):
        return cell, 0
    d, f = half(sub(x, y)), half(sub(c, w))
    m, s = half(add(x, y)), half(add(c, w))
    if d != ZERO and norm(f) == mul(T, norm(d)):
        tag, d, f = 1, mul(J, d), mul(I, f)
    elif f != ZERO and norm(d) == mul(T, norm(f)):
        tag, d, f = 2, mul(I, d), mul(J, f)
    else:
        return cell, 0
    return (add(m, d), sub(m, d), add(s, f), sub(s, f)), tag


def transport(field, p):
    """C on field[x][y] = (r0, r2, CLK, CORR)."""
    nx, ny = len(field), len(field[0])
    rails = [[ring_step([field[x][y][r] for y in range(ny)], p)
              for r in range(3)] for x in range(nx)]
    corr = [ring_step([field[x][y][3] for x in range(nx)], p)
            for y in range(ny)]
    return [[(rails[x][0][y], rails[x][1][y], rails[x][2][y], corr[y][x])
             for y in range(ny)] for x in range(nx)]


def tick(field, p):
    cut = transport(field, p)
    out, tags = [], []
    for x, column in enumerate(cut):
        line = []
        for y, cell in enumerate(column):
            new, tag = collision(cell)
            line.append(new)
            if tag:
                tags.append(((x, y), tag, cell, new))
        out.append(line)
    return out, 1 - p, tags


def return_time(level):
    return (8 * 4**level - 5) // 3


def column(amplitude, z):
    words, a = [], amplitude
    for _ in range(10):
        words += [a, ZERO]
        a = mul(a, z)
    assert a == amplitude
    return tuple(words)


DIGITS = [int(c) for c in "0104410221"] * 2


def clock_words(digits):
    return [times((-1) ** y, root(2 * e)) for y, e in enumerate(digits)]


def preparation(level, z, copy, mirrored=False, amplitude=None):
    c = clock_words(DIGITS)
    if mirrored:
        c = [bar(w) for w in c]
    a = times(3 * 2**level, ONE) if amplitude is None else amplitude
    main = column(a, z)
    field = [[(main[y], sub(c[y], ONE), ZERO, ZERO) for y in range(20)],
             [(times(copy, c[y]), ZERO, ZERO, ZERO) for y in range(20)]]
    field[0][1] = field[0][1][:2] + (add(ONE, J), neg(RHO))
    return field


def total(field):
    return sum(q(w) for line in field for cell in line for w in cell)


def row_account(field, y):
    cells = [line[y] for line in field]
    return (add(*[w for c in cells for w in c[:2]]),
            add(*[w for c in cells for w in c[2:]]),
            add(*[norm(w) for c in cells for w in c]))


def first_change(field, p, limit):
    for time in range(1, limit + 1):
        field, p, tags = tick(field, p)
        if field[0][1][3] != neg(RHO):
            return time, field, p, tags
        assert not tags
    raise AssertionError("no change")


def free_column():
    residues = [u for u in product((0, 1), repeat=4) if any(u)]
    for level in range(4):
        t, cases = return_time(level), 0
        chosen = residues + [(3, -7, 2, 5)] if level < 3 else residues[::5]
        for u, z, p in product(chosen, (RHO, neg(RHO)), (0, 1)):
            start = column(times(2**level, u), z)
            x = start
            for time in range(1, 2 * t + 1):
                x = ring_step(x, (p + time - 1) % 2)
                assert (x == start) == (time % t == 0)
                assert (x[1] == ZERO) == (time % t == 0)
            cases += 1
        print("free column L", level, "D", t, "period", 2 * t,
              "cases", cases, "PASS")


def clock():
    for digits, zero in ((DIGITS, 10), ([-e % 5 for e in DIGITS], 11)):
        start = tuple(clock_words(digits))
        x, hits = start, []
        for time in range(20):
            if x[1] == neg(ONE):
                hits.append(time)
            x = ring_step(x, time % 2)
        assert x == start and hits == [zero]
        print("clock", "".join(map(str, digits[:10])),
              "period 20, word -1 at row 1 only at cut", zero, "PASS")


def filter_values():
    one, two = ONE, mul(T, T)
    allowed = []
    for k in range(5):
        d = neg(add(ONE, root(2 * k)))
        hits = [name for name, v in (("1", one), ("T^2", two))
                if all(a % 3 == 0 for a in sub(norm(d), v))]
        allowed.append((k, hits))
    assert allowed == [(0, ["1"])] + [(k, []) for k in range(1, 5)]
    print("residues modulo 3: only w=1 with h(d)=1 PASS")


def contacts():
    before = (ZERO, times(-2, ONE), add(ONE, J), neg(RHO))
    after = (RHO, neg(add(ONE, J)), times(2, ONE), ZERO)
    assert collision(before) == (after, 1)
    assert [q(w) for w in before] == [0, 8, 8, 2]
    assert [q(w) for w in after] == [2, 8, 8, 0]
    for level in range(3):
        t = return_time(level)
        late = (19 if level % 2 else 11) * t
        for z in (RHO, neg(RHO)):
            for copy, mirrored in ((1, False), (-1, False), (-1, True)):
                field = preparation(level, z, copy, mirrored)
                assert total(field) == 180 * 4**level + 100
                time, _, p, tags = first_change(field, 0, 20 * t)
                assert time == (late if mirrored else 10 * t)
                assert tags == [((0, 1), 1, before, after)]
                assert p == time % 2
            a, b = (preparation(level, z, -1, m) for m in (False, True))
            for x, y in product(range(2), range(20)):
                assert list(map(norm, a[x][y])) == list(map(norm, b[x][y]))
            for y in range(20):
                assert row_account(a, y) == row_account(b, y)
        print("contact L", level, "Q", 180 * 4**level + 100, "first change",
              10 * t, "mirrored", late, "PASS")


def controls():
    for z in (RHO, neg(RHO)):
        wrong_bit = first_change(preparation(1, z, 1), 1, 90)[0]
        weak = preparation(1, z, 1, amplitude=times(2, ONE))
        no_three = first_change(weak, 0, 90)[0]
        assert (wrong_bit, no_three) == (9, 1)
    print("controls at L 1: bit one gives 9, amplitude 2 gives 1 PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert mul(I, J) == ONE and mul(RHO, bar(RHO)) == ONE
    free_column()
    clock()
    filter_values()
    contacts()
    controls()
    print("VERIFY PASS")
