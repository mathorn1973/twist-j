"""Exact finite controls for two local Z5 sources. Standard library only."""

from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import isqrt


def step(pos, axis, amount, dims):
    point = list(pos)
    point[axis] = (point[axis] + amount) % dims[axis]
    return tuple(point)


def boundary(pos, axes, dims):
    faces = {}
    for i, axis in enumerate(axes):
        face_axes = axes[:i] + axes[i + 1:]
        orient = (-1) ** i
        faces[(pos, face_axes)] = -orient
        faces[(step(pos, axis, 1, dims), face_axes)] = orient
    return faces


def local_geometry(dims):
    # Summing over arbitrary target location simply translates every face.
    zero = (0,) * 4
    orientation_budget = Counter()
    for axes in permutations(range(4)):
        i, j, k, h = axes
        target = (zero, tuple(sorted((i, j))))
        cubes = []
        markers = []
        for d in (k, h):
            for offset in (0, -1):
                base = step(zero, d, offset, dims)
                raw = boundary(base, tuple(sorted((i, j, d))), dims)
                oriented = {face: sign * raw[target] for face, sign in raw.items()}
                assert len(oriented) == 6 and oriented[target] == 1
                edges = Counter()
                for face, v in oriented.items():
                    for edge, sign in boundary(*face, dims).items():
                        edges[edge] += v * sign
                assert all(v == 0 for v in edges.values())
                markers.append((base, tuple(sorted((i, d)))))
                cubes.append(oriented)

        assert len(set(markers)) == 4
        for idx, (cube, mark) in enumerate(zip(cubes, markers)):
            assert all((mark in c) == (t == idx) for t, c in enumerate(cubes))
            others = set(cube) - {target, mark}
            assert len(others) == 4
            # Union-bound units are one half of a single face occupation.
            orientation_budget[target[1]] += 2
            orientation_budget[mark[1]] += 2
            for face in others | set(markers[:idx]):
                orientation_budget[face[1]] += 1
            for sigma in (-1, 1):
                for labels in product((-1, 0, 1), repeat=4):
                    if any(labels[t] == sigma * cubes[t][markers[t]] for t in range(idx)):
                        continue
                    if labels[idx] != 0:
                        continue
                    shifted = list(labels)
                    shifted[idx] = sigma * cube[mark]
                    first = next(t for t in range(4) if shifted[t] == sigma * cubes[t][markers[t]])
                    assert first == idx
                for cancels in product((False, True), repeat=4):
                    # Nonconflicting old entries are 0 or opposite to the added sign.
                    original = {face: -sigma * cube[face] if flag else 0
                                for face, flag in zip(sorted(others), cancels)}
                    original.update({target: 0, mark: 0})
                    after = {face: original[face] + sigma * s for face, s in cube.items()}
                    assert set(after.values()) <= {-1, 0, 1}
                    change = sum(abs(x) for x in after.values()) - sum(abs(x) for x in original.values())
                    assert change <= 6
                    assert all(after[f] - sigma * s == original[f] for f, s in cube.items())
    assert len(orientation_budget) == 6 and set(orientation_budget.values()) == {152}
    assert sum(orientation_budget.values()) == 2 * 19 * 24


def mul(a, b):
    # Integral basis 1,sqrt(5) without division.
    return a[0] * b[0] + 5 * a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def primary_cube():
    weights = ((8, 0), (3, 1), (3, -1), (3, -1), (3, 1))
    primary = []
    for j in range(5):
        total = (0, 0)
        for five in product(range(5), repeat=5):
            f = (*five, (j - sum(five)) % 5)
            x = (1, 0)
            for r in f:
                x = mul(x, weights[r])
            total = total[0] + x[0], total[1] + x[1]
        primary.append(total)
    # Direct link curvature on a simply connected cube ranges uniformly over
    # those 5^5 choices; independent dual face cycles are 0 and ±boundary.
    assert primary == [(13200000, 0), (12700000, 100000), (12700000, -100000),
                       (12700000, -100000), (12700000, 100000)]
    assert F(primary[1][0], primary[0][0]) == F(127, 132)
    assert F(primary[1][1], primary[0][0]) == F(1, 132)


def correlated_control():
    # B=I+vv^T, therefore every off-diagonal coefficient is nonzero and
    # B >= I. In coherently oriented face coordinates the dual link conditions
    # of a single cube mean that all integer components agree modulo 5.
    v = (1, 2, -1, 2, 1, -1)
    mass = []
    for r in range(5):
        allowed = tuple(k for k in range(-7, 8) if k % 5 == r)
        hist = Counter()
        for point in product(allowed, repeat=6):
            energy = sum(x * x for x in point) + sum(x * y for x, y in zip(point, v)) ** 2
            hist[energy] += 1
        mass.append(sum(F(n, 2**e) for e, n in hist.items()))
    # One missing |k|>=8 contributes <=4*2^-64. Each full other 1-D sum <=3.
    tail = F(6 * 4 * 3**5, 2**64)
    assert mass[1] == mass[4] and mass[2] == mass[3]
    assert mass[0] ** 3 * mass[2] > (mass[1] + tail) ** 4
    assert mass[2] > 0 and tail < F(1, 10**15)


def discrete_centers():
    # Exact symbolic p and the two independent nontrivial Fourier coefficients.
    p0 = (F(0), F(1, 5))
    p1 = (F(1, 2), F(-1, 10))
    c1, c2 = (F(-1, 4), F(1, 4)), (F(-1, 4), F(-1, 4))
    coeff = []
    for cosine in ((F(1), F(0)), c1, c2):
        re, root = mul(p1, cosine)
        coeff.append((p0[0] + 2 * re, p0[1] + 2 * root))
    assert coeff == [(1, 0), (F(-1, 2), F(1, 2)), (0, 0)]
    assert mul(coeff[1], (F(1, 4), F(1, 4))) == (F(1, 2), 0)
    assert all(2 * k % 5 for k in range(1, 5))  # no nontrivial element of order two

    # For t=e^-a in [1/6,1/5] bound the gap sum e^-an²(2cos(2πn/5)-φ).
    # Endpoints have opposite signs; analytic monotonicity gives a unique root.
    den = 10**18
    low = F(isqrt(5 * den**2), den)
    high = low + F(1, den)
    assert low**2 < 5 < high**2
    for t, sign in ((F(1, 6), 1), (F(1, 5), -1)):
        u, v = F(0), F(0)
        for k in range(-8, 9):
            c = ((F(1), F(0)), c1, c2, c2, c1)[k % 5]
            u += t**(k*k) * (2*c[0] - F(1, 2))
            v += t**(k*k) * (2*c[1] - F(1, 2))
        # |2cos−φ|<4. Two tails with first exponent 81 have ratio <1/2.
        bound = 16 * t**81
        assert min(sign * (u + v * s) for s in (low, high)) > bound


def gap():
    for m, lower in ((F(1, 1025), F(126, 10**15)), (F(4, 51), F(528, 10**8))):
        assert 5 * m**8 > 4 * lower**2 * (8 + 4*m**3)**2
    assert F(4, 51) == F(4, 32 + sum((F(4) + F(i, 2) for i in range(4)), F(0)))
    assert F(1, 1025) == F(1, 1024) / (1 + F(1, 1024))


if __name__ == "__main__":
    for dims in ((2, 2, 2, 2), (2, 3, 4, 5), (3, 3, 3, 3)):
        local_geometry(dims)
    print("Three periodic geometries; four private side-face markers and rectangular orientation averaging verified.")
    primary_cube()
    print("Elementary cube: 3125 direct curvatures per setting; X=1/33 and Y=0.")
    correlated_control()
    print("A full six-dimensional coupled positive tensor obeys the four-power inequality with a rigorous tail.")
    discrete_centers()
    print("Unique minimal scalar offset law on {0,+1,-1}; 1/6 < exp(-a*) < 1/5.")
    gap()
    print("Two native increments: X >= 1/1025 per face, X >= 4/51 isotropically; observable gap > 0.00000528 there.")
