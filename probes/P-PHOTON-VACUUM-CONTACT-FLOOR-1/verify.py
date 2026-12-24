"""Exact geometry, Fourier witnesses, and two physical contact fractions."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


def geometry(lengths):
    def step(x, axis):
        y = list(x)
        y[axis] = (y[axis] + 1) % lengths[axis]
        return tuple(y)

    edges = {}
    incident = {}
    for x in product(*(range(n) for n in lengths)):
        for i, j in combinations(range(3), 2):
            p = (x, i, j)
            edges[p] = {(x, i), (x, j), (step(x, i), j), (step(x, j), i)}
            for e in edges[p]:
                incident.setdefault(e, set()).add(p)
    assert len({frozenset(b) for b in edges.values()}) == len(edges)
    touching = {p: set.union(*(incident[e] for e in b)) for p, b in edges.items()}
    assert all(len(a) == 13 for a in touching.values())
    colors = []
    degree = 0
    for p, a in touching.items():
        conflict = set.union(*(touching[q] for q in a))
        assert p in conflict and len(conflict) <= 208
        degree = max(degree, len(conflict))
        for guarded in colors:
            if a.isdisjoint(guarded):
                guarded.update(a)
                break
        else:
            colors.append(a.copy())
    assert len(colors) <= degree
    return (len(edges), degree, len(colors))


def convolve(a, b):
    return [sum(a[j] * b[(i-j) % 5] for j in range(5)) for i in range(5)]


def normarg(a, b):
    return sum(x*y for x, y in zip(a, b))


one = [1, 0, 0, 0, 0]
step_weight = [1, F(1, 2), 0, 0, F(1, 2)]
sin1 = [0, 1, 0, 0, -1]    # 2i sin
sin2 = [0, 0, 1, -1, 0]    # 2i sin(2 theta)
score = [0, 1, -1, 1, -1]  # i tan


def local_frequencies():
    assert convolve([1, 1, 0, 0, 0], score) == [-1, 1, 0, 0, 0]
    assert normarg(step_weight, step_weight)**4 == F(81, 16)
    for j in range(1, 5):
        assert step_weight[j]**4 == (F(1, 16) if j in (1, 4) else 0)
    pair = [-F(x, 4) for x in convolve(sin1, sin2)]
    assert [pair[i] for i in (0, 1, 4)] == [0, F(1, 4), F(1, 4)]
    for j in range(5):
        h = [int(i == j) for i in range(5)]
        g = convolve(step_weight, h)
        assert g[1] + g[4] >= g[0]
        if j in (0, 1, 4):
            assert convolve(score, h)[2] == (-1 if j == 0 else 1)


def multiply(a, b):
    out = {}
    for (i, j), av in a.items():
        for (k, l), bv in b.items():
            key = ((i+k) % 5, (j+l) % 5)
            out[key] = out.get(key, 0) + av*bv
    return {index: x for index, x in out.items() if x}


def weighted(a, b, w):
    return sum(value * a.get(key, 0) for key, value in multiply(w, b).items())


def embed(vector, axis):
    return {((j, 0) if axis == 0 else (0, j)): x for j, x in enumerate(vector) if x}


def inverse(w):
    rows = [[F(w[(i-j) % 5]) for j in range(5)] + [F(i == 0)] for i in range(5)]
    for j in range(5):
        pivot = next(k for k in range(j, 5) if rows[k][j])
        rows[pivot], rows[j] = rows[j], rows[pivot]
        rows[j] = [x/rows[j][j] for x in rows[j]]
        for i in range(5):
            if i != j:
                rows[i] = [x-rows[i][j]*y for x, y in zip(rows[i], rows[j])]
    ans = [rows[i][-1] for i in range(5)]
    assert convolve(w, ans) == one
    return ans


def colored_test():
    profiles = [[1, F(2, 9), 0, 0, F(2, 9)], [1, F(1, 7), 0, 0, F(1, 7)]]
    total = multiply(embed(profiles[0], 0), embed(profiles[1], 1))
    v = {(0, 0): 1, (1, 0): F(1, 27), (4, 0): F(1, 27),
         (0, 1): F(1, 31), (0, 4): F(1, 31), (1, 1): F(1, 43), (4, 4): F(1, 43)}
    for signal, test in ((sin1, sin2), (score, [0, 0, 1, 0, 0])):
        guards = []
        sources = []
        for axis in range(2):
            a0 = {index: x for index, x in v.items() if index[axis] == 0}
            guards.append(multiply(embed(convolve(test, inverse(profiles[axis])), axis), a0))
            sources.append(multiply(v, embed(signal, axis)))
        assert weighted(guards[0], guards[1], total) == 0
        for i in range(2):
            assert weighted(guards[i], sources[1-i], total) == 0
            assert weighted(guards[i], sources[i], total) != 0
        supplied = {k: 3*sources[0].get(k, 0) - 2*sources[1].get(k, 0)
                    for k in sources[0].keys() | sources[1].keys()}
        visible = sum(weighted(g, supplied, total)**2/weighted(g, g, total) for g in guards)
        assert 0 < visible < weighted(supplied, supplied, total)
    nuisance = multiply(v, {(1, 1): 1, (4, 4): 1})
    assert weighted(guards[0], nuisance, total) != 0


@dataclass(frozen=True)
class Root:
    """a + b sqrt(89), with exact rationals."""
    a: F
    b: F = F(0)

    def __add__(self, other):
        other = cast(other)
        return Root(self.a + other.a, self.b + other.b)

    def __neg__(self):
        return Root(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-cast(other))

    def __mul__(self, other):
        other = cast(other)
        return Root(self.a*other.a + 89*self.b*other.b, self.a*other.b + self.b*other.a)

    def __truediv__(self, other):
        other = cast(other)
        conj = Root(other.a, -other.b)
        num = self * conj
        den = (other * conj).a
        return Root(num.a / den, num.b / den)

    __radd__ = __add__
    __rmul__ = __mul__


def cast(a):
    return a if isinstance(a, Root) else Root(F(a))


def enclosure(x):
    unit = 10**40
    root_floor = isqrt(89*unit*unit)
    y, z = sorted(x.a + x.b*F(root_floor + k, unit) for k in (0, 1))
    scale = 10**10
    n = (scale*y).__floor__()
    assert F(n, scale) < y <= z < F(n+1, scale) and 0 < n < scale-1
    return (n, n+1)


def ring_companion():
    c = Root(F(-17, 64), F(3, 64))
    assert 32*c*c+17*c-4 == cast(0)
    v = [1, c, 0, 0, c]
    w = convolve(step_weight, step_weight)
    g = convolve(w, v)
    k = [1, F(1, 4), 0, 0, F(1, 4)]
    assert all(cast(ki*gi) == cast(vi*g[0]) for ki, gi, vi in zip(k, g, v))
    readouts = [convolve(v, sensor) for sensor in (sin1, score)]
    def dot(a, b):
        return cast(normarg(a, convolve(w, b)))
    def contact(a, b):
        return dot(a, b) - dot(a, sin1)*dot(sin1, b)/dot(sin1, sin1)
    diag = [contact(row, row) for row in readouts]
    off = contact(*readouts)
    assert diag[0]*diag[1] == off*off
    return [enclosure(x/dot(row, row)) for x, row in zip(diag, readouts)]


def seven_link_gate():
    lengths = (3, 4, 3)
    def step(x, i):
        return tuple((n + (i == t)) % lengths[t] for t, n in enumerate(x))

    faces = {}
    for x in product(*(range(l) for l in lengths)):
        for i, j in combinations(range(3), 2):
            faces[(x, i, j)] = {(x, i): 1, (step(x, i), j): 1,
                                (step(x, j), i): -1, (x, j): -1}
    pairs = {}
    guards = []
    for (x, i, j), p in faces.items():
        q = {link: -n for link, n in faces[(step(x, i), i, j)].items()}
        common = set(p) & set(q)
        private = set(p) - set(q)
        assert len(common) == 1 and len(private) == 3
        assert all(q[e] == p[e] for e in common)
        assert all(len(private & other.keys()) <= 1 for other in faces.values() if other is not p)
        block = p.keys() | q.keys()
        pairs[(x, i, j)] = block
        def profile(k):
            return [(k*p.get(link, 0) + q.get(link, 0)) % 5 for link in block]
        def allowed(prof):
            return all(z in (0, 1, 4) for z in prof)
        for k in (1, 2, 3):
            assert not allowed(profile(k))
        assert allowed(profile(0)) and sum(z != 0 for z in profile(0)) == 4
        assert allowed(profile(-1)) and sum(z != 0 for z in profile(-1)) == 6
        affected = {face for face, boundary in faces.items() if not block.isdisjoint(boundary)}
        assert len(affected) <= 28
        for current in guards:
            if current.isdisjoint(affected):
                current.update(affected)
                break
        else:
            guards.append(affected.copy())
    for b in pairs.values():
        assert all(sum(e in other for other in pairs.values()) <= 8 for e in b)
    assert len(guards) <= 896
    local_frequencies()
    assert F(1, 2)*F(1, 2)**4 - F(1, 2)**6 == F(1, 64)
    return len(pairs), len(guards)


if __name__ == '__main__':
    print('G01 (faces, closed conflict size, colors):', geometry((3, 3, 5)), geometry((5, 4, 3)))
    local_frequencies()
    print('G02 alias and Fourier domination: five basis profiles; four-link mass 1/16 and norm squared 81/16')
    colored_test()
    print('G03 two nonproduct weighted witness projections: both certified; joint-test control detected')
    result = ring_companion()
    print('G04 contact fractions in units 1e-10, sine/tangent:', *result, '; contact Gram rank one')
    print('G05 mixed seven-link projection (faces, colors):', seven_link_gate(), '; isolated tangent 1/64')
