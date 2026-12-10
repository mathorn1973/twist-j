#!/usr/bin/env python3
"""Independent exact PR2352 audit, NON-CANONICAL.

Representation: v_i = 5*c_i - sum(c), i in Z/5, for sum c_i*rho**i.
Thus sum(v)=0, all v_i are congruent modulo 5, and Tr(a)=v_0.
No source imports, floating point, symbolic algebra or external dependencies.
"""

import hashlib
import json

ZERO = (0, 0, 0, 0, 0)
ONE = (4, -1, -1, -1, -1)


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b))


def times(n, a):
    return tuple(n*x for x in a)


def minus(a, b):
    return plus(a, times(-1, b))


def divide(a, n):
    assert all(x % n == 0 for x in a)
    b = tuple(x // n for x in a)
    assert sum(b) == 0 and len({x % 5 for x in b}) == 1
    return b


def root(k):
    return tuple(4 if i == k % 5 else -1 for i in range(5))


def product(a, b):
    c = tuple(sum(a[i]*b[(k-i) % 5] for i in range(5)) for k in range(5))
    return divide(c, 5)


def star(a):
    return tuple(a[-i % 5] for i in range(5))


def norm(a):
    return product(a, star(a))


def stock(a):
    numerator = sum(x*x for x in a)
    assert numerator % 10 == 0
    return numerator // 10


def even(a):
    return all(x % 2 == 0 for x in a)


RHO = root(1)
J = plus(ONE, RHO)
I = times(-1, plus(root(1), root(3)))
THETA = norm(J)
MATERIALS = {"1": ONE, "J2": product(J, J), "J-2": product(I, I)}
READERS = {
    "1": plus(root(2), root(4)),
    "J2": plus(ONE, RHO),
    "J-2": root(3),
}


def pair(a, b, reverse=False):
    if not even(minus(a, b)):
        return a, b, False
    center = divide(plus(a, b), 2)
    gap = divide(minus(a, b), 2)
    turned = product(root(-1 if reverse else 1), gap)
    return plus(center, turned), minus(center, turned), True


def onsite(cell):
    a, b, c, e = cell
    if not even(minus(a, b)) or not even(minus(c, e)):
        return cell, 0
    d, f = divide(minus(a, b), 2), divide(minus(c, e), 2)
    cm, cr = divide(plus(a, b), 2), divide(plus(c, e), 2)
    if d != ZERO and norm(f) == product(THETA, norm(d)):
        d, f, tag = product(J, d), product(I, f), 1
    elif f != ZERO and norm(d) == product(THETA, norm(f)):
        d, f, tag = product(I, d), product(J, f), 2
    else:
        tag = 0
    return (plus(cm, d), minus(cm, d), plus(cr, f), minus(cr, f)), tag


def conserved(field):
    lm = lr = hh = ZERO
    qq = 0
    for cell in field:
        lm = plus(lm, plus(cell[0], cell[1]))
        lr = plus(lr, plus(cell[2], cell[3]))
        for value in cell:
            hh, qq = plus(hh, norm(value)), qq + stock(value)
    assert hh[0] == 2*qq
    return lm, lr, hh, qq


def contacts(p):
    # Native orientation source -> target on the positive periodic coordinate.
    for rail in range(4):
        if rail == 3:
            for y in range(2):
                for t in range(2):
                    x = (p+2*t) % 4
                    yield 2*x+y, 2*((x+1) % 4)+y, rail
        else:
            for x in range(4):
                yield 2*x+p, 2*x+(1-p), rail


def c_stage(field, p, reverse=False):
    out = [list(cell) for cell in field]
    transfers = []
    for a, b, rail in contacts(p):
        x, y = field[a][rail], field[b][rail]
        xx, yy, accepted = pair(x, y, reverse)
        out[a][rail], out[b][rail] = xx, yy
        dq = stock(yy)-stock(y)
        dh = minus(norm(yy), norm(y))
        assert stock(xx)-stock(x) == -dq
        assert minus(norm(xx), norm(x)) == times(-1, dh)
        assert plus(x, y) == plus(xx, yy)
        assert dq % 5 == 0
        transfers.append((a, b, rail, dq, dh, accepted))
    return tuple(tuple(cell) for cell in out), tuple(transfers)


def b_stage(field):
    r = tuple(onsite(cell) for cell in field)
    return tuple(z[0] for z in r), tuple(z[1] for z in r)


def tick(field, p):
    mid, currents = c_stage(field, p)
    after, tags = b_stage(mid)
    assert conserved(field) == conserved(mid) == conserved(after)
    assert all(sum(stock(x) for x in u) == sum(stock(x) for x in v)
               for u, v in zip(mid, after))
    restored_mid, reversed_tags = b_stage(after)
    assert restored_mid == mid
    assert reversed_tags == tuple(0 if t == 0 else 3-t for t in tags)
    restored, _ = c_stage(restored_mid, p, True)
    assert restored == field
    delta = [0]*8
    for a, b, _, dq, _, _ in currents:
        delta[a] -= dq
        delta[b] += dq
    assert delta == [sum(stock(z) for z in new)-sum(stock(z) for z in old)
                     for old, new in zip(field, after)]
    return after, 1-p, mid, tags, currents


def seed(label, k):
    d = MATERIALS[label]
    result = []
    for x in range(4):
        for y in range(2):
            clk = times(-2 if x == 0 else 2 if x == 2 else 0, ONE)
            corr = times(2 if x == 0 else -2 if x == 2 else 0, root(k)) if y == 0 else ZERO
            result.append((d, times(-1, d), clk, corr))
    return tuple(result)


def sign(x):
    return (x > 0) - (x < 0)


def audit_case(label, k, bit):
    initial = field = seed(label, k)
    p = bit
    counts = [0, 0, 0]
    horizontal, vertical = [0]*4, [0]*2
    horizontal_h = [ZERO]*4
    history = [(field, p)]
    for t in range(1, 15):
        new, next_p, mid, tags, currents = tick(field, p)
        history.append((mid, p, new, next_p))
        for tag in tags:
            counts[tag] += 1
        for a, b, rail, dq, dh, accepted in currents:
            if rail == 3:
                horizontal[a//2] += dq
                horizontal_h[a//2] = plus(horizontal_h[a//2], dh)
                if a % 2:
                    assert dq == 0 and dh == ZERO
            else:
                vertical[a % 2] += dq
                assert dq == 0 and dh == ZERO
        field, p = new, next_p
        if (field, p) == (initial, bit):
            break
    else:
        raise AssertionError("No complete return through tick 14")
    reading = product(READERS[label], root(k))[0]
    # One common expression, with material taken from its actual state.
    alpha = minus(product(J, minus(norm(MATERIALS[label]), times(2, ONE))), root(3))
    common_reading = product(alpha, root(k))[0]
    expected_w = ((9-6*reading) if label == "J-2" else (1-2*reading)) * (-1 if bit else 1)
    assert len(set(horizontal)) == 1
    assert horizontal == [expected_w]*4
    assert sign(expected_w) == -(1 if bit == 0 else -1)*sign(reading)
    assert sign(expected_w) == sign((2*bit-1)*common_reading)
    assert vertical == [0, 0]
    assert t == (14 if label == "1" else 12)
    assert conserved(initial)[3] == (80 if label == "1" else 160)
    hh_unit = plus(times(2, ONE), times(-1, plus(root(1), root(4))))
    assert horizontal_h == [times(expected_w//5, hh_unit)]*4
    active = 4 if label == "1" else 2
    assert counts == [8*t-4*active, 2*active, 2*active]
    return {"d": label, "k": k, "p": bit, "T": t,
            "Q": conserved(initial)[3], "H5": conserved(initial)[2],
            "R": reading, "common_R": common_reading,
            "W": horizontal[0], "cuts": horizontal,
            "vertical": vertical, "tags": counts,
            "trajectory_sha256": hashlib.sha256(json.dumps(history, separators=(",", ":")).encode()).hexdigest()}


def verify_trace_identity():
    # General proof is in PHASE-AUDIT.md. This panel guards implementation errors.
    for c0 in range(-2, 3):
        for c1 in range(-2, 3):
            for c2 in range(-2, 3):
                for c3 in range(-2, 3):
                    for c4 in range(-2, 3):
                        cc = (c0, c1, c2, c3, c4)
                        a = tuple(5*c-sum(cc) for c in cc)
                        for k in range(5):
                            assert product(a, root(k))[0] == 5*cc[-k % 5]-sum(cc)


def main():
    assert product(J, I) == ONE
    assert product(RHO, root(4)) == ONE
    verify_trace_identity()
    simple = {"1": READERS["1"],
              "J2": minus(times(3, J), times(4, root(3))),
              "J-2": times(2, root(3))}
    for label, d in MATERIALS.items():
        h = norm(d)
        alpha = minus(product(J, minus(h, times(2, ONE))), root(3))
        assert alpha == simple[label]
        # A second identity restores the minimal material-specific scale.
        h2 = product(h, h)
        quadratic = plus(product(times(3, J), minus(h2, times(6, h))),
                         product(root(3), plus(minus(times(5, h2), times(36, h)), times(16, ONE))))
        assert quadratic == times(15, READERS[label])
    rows = [audit_case(d, k, p) for d in MATERIALS for p in (0, 1) for k in range(5)]
    print(json.dumps({"status": "PASS", "scope": "NON-CANONICAL; one-architecture audit",
                      "representation": "five trace coordinates in rho basis",
                      "cases": rows}, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
