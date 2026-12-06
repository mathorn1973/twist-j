"""Exact local Fourier, reversible transfer, geometry, and filter audits."""
from fractions import Fraction
from itertools import combinations, product


# Coefficients of 1,z,z^2,z^3 where 1+z+z^2+z^3+z^4=0.
ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)


def reduced(terms):
    return tuple(terms[i] - terms[4] for i in range(4))


def power(n):
    a = [0] * 5
    a[n % 5] = 1
    return reduced(a)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(n, a):
    return tuple(n * x for x in a)


def sub(a, b):
    return add(a, scale(-1, b))


def multiply(a, b):
    terms = [0] * 5
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            terms[(i + j) % 5] += x * y
    return reduced(terms)


def conj(a):
    out = ZERO
    for i, x in enumerate(a):
        out = add(out, scale(x, power(-i)))
    return out


def dot(a, b):
    out = ZERO
    for x, y in zip(a, b):
        out = add(out, multiply(conj(x), y))
    return out


def inc(x, direction, shape):
    y = list(x)
    y[direction] = (y[direction] + 1) % shape[direction]
    return tuple(y)


def face(x, i, j, shape):
    return (((x, i), 1), ((inc(x, i, shape), j), 1),
            ((inc(x, j, shape), i), -1), ((x, j), -1))


def corner_character_test():
    shape = (5, 6, 7)
    origin = (0, 0, 0)
    faces = [dict(face(origin, i, j, shape)) for i, j in combinations(range(3), 2)]
    edges = sorted(set().union(*faces))
    incidence = [tuple(f.get(e, 0) for f in faces) for e in edges]
    assert len(edges) == 9 and all(sum(v != 0 for v in x) == 4 for x in zip(*incidence))
    points = list(product(range(5), repeat=3))
    index = {x: i for i, x in enumerate(points)}
    native = [add(scale(2, ONE), add(power(i), power(-i))) for i in range(5)]
    steps = [[[index[tuple((x + d * u) % 5 for x, u in zip(a, v))]
               for d in range(5)] for a in points] for v in incidence]

    def convolution(signal):
        for step in steps:
            result = []
            for neighbors in step:
                value = ZERO
                for d, j in enumerate(neighbors):
                    value = add(value, multiply(native[d], signal[j]))
                result.append(value)
            signal = result
        return signal

    coefficients = (add(ONE, power(1)), scale(-2, power(2)), sub(scale(3, ONE), power(1)))
    O = []
    for point in points:
        value = ZERO
        for x, c in zip(point, coefficients):
            value = add(value, multiply(c, sub(power(x), power(-x))))
        O.append(value)
    h = [1 + (2*a*a + 3*b*c + 5*a*b + 7*c) % 23 for a, b, c in points]
    norm = 10 ** len(edges)
    assert convolution([ONE] * 125) == [scale(norm, ONE)] * 125
    KO = convolution(O)
    assert all(scale(16, x) == scale(norm, o) for x, o in zip(KO, O))
    assert dot(O, O) != ZERO and min(h) > 0
    for lam in (add(ONE, power(3)), sub(power(2), scale(3, power(4)))):
        shifted = [sub(o, lam) for o in O]
        u = [sub(scale(16, o), lam) for o in O]
        hs = [scale(w, v) for w, v in zip(h, shifted)]
        assert dot(u, convolution(hs)) == scale(norm, dot(shifted, hs))
    print('native three-face fibre: 125 flux assignments, 9 links, two complex centres')


def stationary_test():
    # This separate reversibility fixture uses an integer Gram and a prescribed
    # positive density multiplier. The physical face law is tested above.
    Q = Fraction
    features = ((3, 1, 2), (1, 4, 2), (2, 1, 5), (1, 3, 3))
    A = [[sum(x*y for x, y in zip(v, u)) for u in features] for v in features]
    g = (2, 3, 5, 7)
    den = [sum(a*b for a, b in zip(row, g)) for row in A]
    mass = sum(a*b for a, b in zip(g, den))
    mu = [Q(a*b, mass) for a, b in zip(g, den)]
    P = [[Q(x*g[j], d) for j, x in enumerate(row)] for row, d in zip(A, den)]
    assert all(sum(row) == 1 for row in P)
    assert all(mu[i]*P[i][j] == mu[j]*P[j][i] for i, j in product(range(4), repeat=2))
    def apply(values):
        return [sum(x*y for x, y in zip(row, values)) for row in P]
    for O in ((-3, 1, 4, 2), (5, -2, 1, 7)):
        F = apply(O)
        second = apply(F)
        third = apply(second)
        delta = sum(a*b*(c-d) for a, b, c, d in zip(mu, O, second, third))
        path = sum(mu[i]*P[i][j]*(F[i]-F[j])**2 for i, j in product(range(4), repeat=2))/2
        assert delta == path and path > 0
    print('independent reversible model: two exact positive spectral Dirichlet differences')


def periodic_geometry():
    for shape in ((3, 4, 5), (7, 5, 3)):
        characters = set()
        for x in product(*(range(d) for d in shape)):
            for i, j in combinations(range(3), 2):
                data = face(x, i, j, shape)
                for s in (-1, 1):
                    key = frozenset((e, s*v) for e, v in data)
                    assert len(key) == 4 and key not in characters
                    characters.add(key)
        assert len(characters) == 6 * shape[0] * shape[1] * shape[2]
    normal_sets = [((3, 0, 0), (0, 7, 0), (0, 0, 11)),
                   ((131, 0, 0), (0, 257, 0), (0, 0, 503)),
                   ((2, 2, 0), (7, 0, 7), (0, 31, -31), (131, 131, 0))]
    for shifts in normal_sets:
        n = len(shifts)
        taps = {}
        for bits in product(range(2), repeat=n):
            x = tuple(sum(b*h[i] for b, h in zip(bits, shifts)) for i in range(3))
            assert x not in taps
            taps[x] = (-1)**sum(bits)
        assert len(taps) == 2**n and sum(taps.values()) == 0
        for phase in ((1, 3, 4), (0, 2, 3), (2, 0, 4)):
            lhs = ZERO
            rhs = ONE
            for x, c in taps.items():
                lhs = add(lhs, scale(c, power(sum(a*b for a, b in zip(x, phase)))))
            for shift in shifts:
                rhs = multiply(rhs, sub(ONE, power(sum(a*b for a, b in zip(shift, phase)))))
            assert lhs == rhs
    print('periodic signed faces: 360 and 630 distinct; product filters: 8, 8, 16 taps')


def bounds_and_bins():
    Q = Fraction
    # rho > 1/16 follows from sqrt(5) < 5/2.
    assert Q(5, 2)**2 > 5 and (3-Q(5, 2))/8 == Q(1, 16)
    r = Q(1,16)
    def B(m, s2, absolute):
        return r**(16*m)*s2*s2/(2*4**m*(256*s2+absolute*absolute))
    assert B(4,Q(1,2),1) == r**64/264192
    assert B(8,Q(1),2) == r**128/(520*4**8)
    d = r**512/(136*4**32)
    assert B(32,Q(4),8) == d
    t = d/128
    assert 1-t > 0 and (1-t)**2 > t and d-64*t == d/2
    count = 2
    mesh = 2**1080
    eta = Q(1,mesh**(count+1))
    assert 16*(Q(7,mesh)+eta*mesh**count)**2 <= d/4
    assert (d/2-d/4)/64 == d/256
    d1 = B(8,Q(1),2)
    assert (Q(7,mesh)+eta*mesh**count)**2 <= d1/4 and (d1/2-d1/4)/4 == d1/16
    # A finite geometry tests the exact pigeonhole return with its actual DFT
    # bin integers. The huge formal mesh above only audits the universal bound.
    for L, K, centres in ((137,4,(17,53,71)), (233,5,(13,27,83))):
        used = {}
        for k in range(K**len(centres)+1):
            point = [(k*x)%L for x in centres]
            cell = tuple(z*K//L for z in point)
            if cell in used:
                n = k-used[cell]
                break
            used[cell] = k
        else:
            raise AssertionError('missing return')
        assert 1 <= n <= K**len(centres) < L
        assert all(min((n*x)%L,(-n*x)%L)*K < L for x in centres)
    print('exact packet constants, common interior band and two finite Fourier-bin returns')


if __name__ == '__main__':
    corner_character_test()
    stationary_test()
    periodic_geometry()
    bounds_and_bins()
