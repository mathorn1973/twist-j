"""Exact finite audits for the charged, dressed spatial Wilson source."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

GROUP = range(5)


def cube():
    sites = list(product(range(2), repeat=3))
    edges = [(x, i) for x in sites for i in range(3)]
    faces = [(x, i, j) for x in sites for i in range(3) for j in range(i + 1, 3)]

    def shift(x, axis):
        return tuple((a + (i == axis)) % 2 for i, a in enumerate(x))

    def incidence(face):
        x, i, j = face
        return {(x, i): 1, (shift(x, i), j): 1, (shift(x, j), i): -1, (x, j): -1}

    def boundary(coeffs):
        ans = [0] * len(edges)
        for face, value in zip(faces, coeffs):
            for edge, orientation in incidence(face).items():
                ans[edges.index(edge)] += value * orientation
        return [a % 5 for a in ans]

    mat = [[incidence(f).get(e, 0) % 5 for f in faces] for e in edges]
    right = [[int(i == j) for j in range(len(edges))] for i in range(len(edges))]
    row = 0
    pivots = []
    for c in range(len(faces)):
        p = next((i for i in range(row, len(edges)) if mat[i][c]), None)
        if p is None:
            continue
        for a in (mat, right):
            a[row], a[p] = a[p], a[row]
        inv = pow(mat[row][c], -1, 5)
        for a in (mat, right):
            a[row] = [x * inv % 5 for x in a[row]]
        for i in range(len(edges)):
            if i != row:
                coeff = mat[i][c]
                for a in (mat, right):
                    a[i] = [(x - coeff * y) % 5 for x, y in zip(a[i], a[row])]
        pivots.append(c)
        row += 1
    assert row == 14

    def flow(e, rotate):
        r = [0] * len(edges)
        for axis, charge in enumerate(e):
            q = min(charge, 5 - charge)
            for j in range(q):
                for along in range(2):
                    x = [0, 0, 0]
                    x[axis] = along
                    x[(axis + 1) % 3] = (rotate + j) % 2
                    x[(axis + 2) % 3] = rotate
                    r[edges.index((tuple(x), axis))] = 1 if charge <= 2 else -1
        return r

    def flux(s):
        return tuple(sum(s[j] for j, (x, i) in enumerate(edges) if i == k and x[k] == 0) % 5
                     for k in range(3))

    two_used = 0
    for number, e in enumerate(product(GROUP, repeat=3)):
        desired = flow(e, 1)
        assert flux(desired) == e
        source = flow(e, 0)
        witness = boundary([(n * n + 3 * n + 2 * number) % 5 for n in range(len(faces))])
        neutral = boundary([int(k == number % len(faces)) for k in range(len(faces))])
        diff = [(m - a - w - n) % 5 for m, a, w, n in zip(desired, source, witness, neutral)]
        assert not any(flux(diff))
        rhs = [sum(a * b for a, b in zip(rr, diff)) % 5 for rr in right]
        assert not any(rhs[row:])
        filling = [0] * len(faces)
        for i, p in enumerate(pivots):
            filling[p] = rhs[i]
        assert boundary(filling) == diff
        two_used += any(v in (2, 3) for v in filling)
    assert two_used > 0
    print(f"G01 2x2x2 boundary rank {row}; charge fibres 125; recovered fillings using order-two labels {two_used}")


def conv(a, b):
    return [sum(a[j] * b[(i - j) % 5] for j in GROUP) for i in GROUP]


def mul(a, b):
    return [[sum(x * y for x, y in zip(r, c)) for c in zip(*b)] for r in a]


def real_mul(a, b):
    x, y = a
    z, t = b
    return (x * z + 5 * y * t, x * t + y * z)


def gates():
    eps = Q(2, 7)
    w = [1, Q(1, 2), 0, 0, Q(1, 2)]
    h = [1, eps / 2, 0, 0, eps / 2]
    born = conv(w, w)
    local = conv(w, h)
    assert local == [1 + eps / 2, (1 + eps) / 2, eps / 4, eps / 4, (1 + eps) / 2]
    # On the five-site ring the prescribed unit difference fixes the entire
    # plaquette chain up to a constant, so every solution uses all five labels.
    paths = [[(s + i) % 5 for i in GROUP] for s in GROUP]

    def coefficient(weights):
        from math import prod
        return sum(prod(weights[a] for a in path) for path in paths)
    assert coefficient(w) == 0 and coefficient(local) == 5 * local[0] * local[1]**2 * local[2]**2
    print(f"G02 five-site coefficient bare 0; dressed {coefficient(local)}")

    # Physically sum all two-site spin configurations on a three-time circle,
    # fixing its single global spin shift. The charge DFT is computed in Q(√5).
    T = 3
    raw = [(8, 0), (3, 1), (3, -1), (3, -1), (3, 1)]
    fourcos = [(4, 0), (-1, 1), (-1, -1), (-1, -1), (-1, 1)]
    physical = []
    for twist in GROUP:
        total = [0, 0]
        for tail in product(GROUP, repeat=2 * T - 1):
            conf = (0,) + tail
            term = (1, 0)
            for t in range(T):
                a, b = conf[2 * t:2 * t + 2]
                v = raw[(a - b) % 5]
                term = real_mul(term, real_mul(v, v))
                for j in (0, 1):
                    old = conf[2 * t + j]
                    new = conf[2 * ((t + 1) % T) + j] + (twist if t == T - 1 else 0)
                    term = real_mul(term, raw[(new - old) % 5])
            total[0] += term[0]
            total[1] += term[1]
        physical.append(total)
    src = list(product((-1, 0, 1), repeat=2))
    traces = []
    for charge in GROUP:
        st = [n for n in src if sum(n) % 5 == charge]
        m = [[born[(a[0] - b[0]) % 5] * Q(1, 2**sum(z != 0 for z in b)) for b in st] for a in st]
        m3 = mul(mul(m, m), m)
        tr = sum(m3[i][i] for i in range(len(st)))
        terms = [real_mul(physical[t], fourcos[(charge * t) % 5]) for t in GROUP]
        assert sum(z[1] for z in terms) == 0
        assert tr == Q(sum(z[0] for z in terms), 5**(2 * T) * 4**(4 * T + 1))
        traces.append(tr)
    print(f"G03 native five-twist spin trace at time 3: {traces[0]}, {traces[1]}, {traces[2]}")

    # α is the unique positive root above 3/2 of the neutral even 2x2 block.
    digits = 10**16
    cut = isqrt(89 * digits**2)
    alpha = [(31 + 3 * Q(c, digits)) / 32 for c in (cut, cut + 1)]
    assert all(Q(3, 2) < a < 2 for a in alpha)
    zero = [(0, 0), (1, -1), (-1, 1)]
    spin1 = [((1, 0), Q(1, 2)), ((0, 1), Q(1, 2))]
    spin2 = [((1, 1), Q(1, 2))]
    pair = conv(local, local)
    norm = conv(pair, conv(h, h))

    def fraction(lower, upper, qs, source, lam):
        # Ratio of squared ground matrix element to the complete equal-time
        # norm for one marked spin. Common α and neutral-vector factors cancel.
        lo = [1, (lower - Q(3, 2)) / 2, (lower - Q(3, 2)) / 2]
        hi = [1, (upper - Q(3, 2)) / 2, (upper - Q(3, 2)) / 2]
        g = sum(v * lo[j] * pair[(m[0] - n[0] - source) % 5]
                for m, v in qs for j, n in enumerate(zero))
        c = sum(hi[i] * hi[j] * norm[(m[0] - n[0]) % 5]
                for i, m in enumerate(zero) for j, n in enumerate(zero))
        return g**2 / (lam * c)
    l, u = alpha
    # The y Wilson sign is inserted at site 0 and the doubled z sign at site 1.
    def weight(l, u):
        return fraction(l, u, spin1, 1, Q(5, 4)) * fraction(l, u, spin2, 0, Q(3, 8))
    lower, upper = weight(l, u), weight(u, l)
    low_r = Q(15, 32) / u**2
    high_r = Q(15, 32) / l**2
    assert Q(13, 100) < low_r < high_r < Q(14, 100)
    assert (eps / (16 * (1 + eps)))**12 < lower < upper < 1
    unit = 10**8
    def bin(a, b):
        v = int(a * unit)
        assert Q(v, unit) < a <= b < Q(v + 1, unit)
        return v
    print(f"G04 mixed-charge vacuum ratio and residue, bins of 1e-8: {bin(low_r, high_r)}, {bin(lower, upper)}")


if __name__ == '__main__':
    cube()
    gates()
