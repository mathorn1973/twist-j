"""Exact audit of scalar C gain, active B and their joint stock threshold."""

from itertools import product


ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
RHO = (0, 0, 1, 0)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def even(x):
    return all(a % 2 == 0 for a in x)


def half(x):
    assert even(x)
    return tuple(a // 2 for a in x)


def mul(x, y):
    # j^5 = 1, then j^4 = -(1+j+j^2+j^3).
    c = [0] * 5
    for i, a in enumerate(x):
        for k, b in enumerate(y):
            c[(i + k) % 5] += a * b
    return tuple(a - c[4] for a in c[:4])


def bar(x):
    a, b, c, d = x
    return a - b, -b, d - b, c - b


def norm(x):
    return mul(x, bar(x))


def trace(x):
    return 5 * x[0] - sum(x)


def q(x):
    twice = 5 * sum(a * a for a in x) - sum(x) ** 2
    assert twice == trace(norm(x)) and twice % 2 == 0
    return twice // 2


J = add(ONE, RHO)
I = (0, -1, -1, 0)
T = norm(J)


def contact(x, y, root=RHO):
    if not even(sub(x, y)):
        return x, y
    m, u = half(add(x, y)), half(sub(x, y))
    v = mul(root, u)
    return add(m, v), sub(m, v)


def collision(cell):
    x, y, c, w = cell
    if not even(sub(x, y)) or not even(sub(c, w)):
        return cell, 0
    d, f = half(sub(x, y)), half(sub(c, w))
    if d != ZERO and norm(f) == mul(T, norm(d)):
        tag, a, b = 1, mul(J, d), mul(I, f)
    elif f != ZERO and norm(d) == mul(T, norm(f)):
        tag, a, b = 2, mul(I, d), mul(J, f)
    else:
        return cell, 0
    m, s = half(add(x, y)), half(add(c, w))
    return (add(m, a), sub(m, a), add(s, b), sub(s, b)), tag


def contacts():
    count = accepted = refused = 0
    least = None
    words = list(product(range(-2, 3), repeat=4))
    costs = {x: q(x) for x in words}
    for x in words:
        assert (trace(x) % 5 == 0) == (sum(x) % 5 == 0)
        for y in words:
            count += 1
            r, s = contact(x, y)
            if not even(sub(x, y)):
                assert (r, s) == (x, y)
                refused += 1
                continue
            accepted += 1
            assert contact(r, s, bar(RHO)) == (x, y)
            assert add(r, s) == add(x, y)
            assert add(norm(r), norm(s)) == add(norm(x), norm(y))
            m, u = half(add(x, y)), half(sub(x, y))
            z = mul(mul(m, sub(ONE, bar(RHO))), bar(u))
            gain = q(s) - costs[y]
            assert gain == trace(z) and gain % 5 == 0
            if gain:
                price = costs[x] + costs[y]
                assert price >= 8
                least = price if least is None else min(least, price)
    assert least == 8 and accepted + refused == count == 625**2
    print("C box", count, "admitted", accepted, "refused", refused, "minimum", least)
    for k in range(-500, 501):
        x, y = (k + 1, 0, 0, 0), (k - 1, 0, 0, 0)
        assert q(contact(x, y)[1]) - q(y) == 5 * k
    # A changed word without scalar gain.
    a, b = contact(ONE, sub(ZERO, ONE))
    assert a != ONE and q(a) == q(b) == 2
    print("C image k=-500..500 and zero-gain rotation PASS")


def gaps():
    small = {x: q(x) for x in product(range(-3, 4), repeat=4) if 0 < q(x) <= 7}
    active = [0, 0, 0]
    for d, f in product(small, repeat=2):
        price = small[d] + small[f]
        if price > 7:
            continue
        cell = (d, sub(ZERO, d), f, sub(ZERO, f))
        other, tag = collision(cell)
        active[tag] += 1
        if tag:
            assert price == 5 and sorted(map(q, other)) == [2, 2, 3, 3]
            assert collision(other) == (cell, 3 - tag)
            assert sum(map(q, other)) == 2 * price
    assert active[1] and active[2]
    print("B gaps", len(small), "pairs at sum <=7", sum(active),
          "inactive/B1/B2", *active, "minimum", 10)


def accounts(field):
    matter = radiation = total = ZERO
    stock = 0
    for cell in field.values():
        matter = add(matter, add(*cell[:2]))
        radiation = add(radiation, add(*cell[2:]))
        for x in cell:
            total = add(total, norm(x))
            stock += q(x)
    return matter, radiation, total, stock


def transport(field, nx, ny, p, root):
    out = {site: list(cell) for site, cell in field.items()}
    gains = []
    for (x, y), cell in field.items():
        for rail, tail in enumerate(cell):
            if (x if rail == 3 else y) % 2 != p:
                continue
            head = ((x + 1) % nx, y) if rail == 3 else (x, (y + 1) % ny)
            old = field[head][rail]
            out[x, y][rail], out[head][rail] = contact(tail, old, root)
            amount = q(out[head][rail]) - q(old)
            if amount:
                gains.append((head, rail, amount))
    return {s: tuple(c) for s, c in out.items()}, gains


def tick(field, nx, ny, p):
    cut, gains = transport(field, nx, ny, p, RHO)
    result = {}
    events = []
    for site, cell in cut.items():
        out, tag = collision(cell)
        result[site] = out
        if tag:
            events.append((site, tag))
        assert collision(out) == (cell, 3 - tag if tag else 0)
    assert accounts(field) == accounts(cut) == accounts(result)
    inverse_b = {site: collision(cell)[0] for site, cell in result.items()}
    new_phase = p ^ 1
    assert transport(inverse_b, nx, ny, new_phase ^ 1, bar(RHO))[0] == field
    return result, new_phase, cut, gains, events


def fields():
    tested = 0
    two = add(ONE, ONE)
    neg_j = sub(ZERO, J)
    for nx, ny in ((2, 2), (2, 4), (4, 2), (4, 6)):
        blank = {site: (ZERO,) * 4 for site in product(range(nx), range(ny))}
        for p in (0, 1):
            t, h = (0, p), (0, (p + 1) % ny)
            current = blank | {t: (two, ZERO, ZERO, ZERO)}
            active = blank | {h: (ONE, sub(ZERO, ONE), J, neg_j)}
            joint = blank | {
                t: (sub(ONE, bar(RHO)), ZERO, ZERO, ZERO),
                h: (add(ONE, bar(RHO)), ZERO, J, neg_j),
            }
            for price, f in ((8, current), (10, active), (14, joint)):
                assert accounts(f)[3] == price
                after, bit, cut, gains, events = tick(f, nx, ny, p)
                assert gains == ([] if price == 10 else [(h, 0, 5)])
                assert events == ([] if price == 8 else [(h, 1)])
                if price == 10:
                    assert tick(after, nx, ny, bit)[:2] == (f, p)
                if price == 14:
                    assert cut == blank | {h: (two, ZERO, J, neg_j)}
                    assert after[h] == (add(ONE, J), sub(ONE, J), ONE, sub(ZERO, ONE))
                tested += 1
    print("H3 fields", tested, "four sizes, two phases, full accounts and inverse PASS")
    print("Witness stock: scalar C 8, active B 10, both in one tick 14")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert mul(I, J) == ONE and mul(RHO, bar(RHO)) == ONE
    contacts()
    gaps()
    fields()
