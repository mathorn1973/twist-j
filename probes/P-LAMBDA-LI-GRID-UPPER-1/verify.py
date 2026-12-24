"""Exact finite audits of positive splitting and cardinal weight correction."""
from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction as F
from math import comb, factorial, prod


def cayley(height):
    return F(2, 1 + 4 * height**2)


def geometry():
    # pi < 4 gives a rational lower bound on the logarithmic coefficient.
    assert F(1, 2) - 2 * F(1038, 10000) > 0
    for count in (3, 6, 13, 24):
        degree = count - 1
        heights = [8 * (count + i) + (1 if i % 2 else 4)
                   for i in range(count)]
        nodes = list(map(cayley, heights))
        for i, x in enumerate(nodes):
            assert 2 * x >= F(4, 1025 * count**2)
            for j, y in enumerate(nodes):
                assert abs(x - y) >= F(abs(i - j), 1600 * count**3)
            assert prod(abs(i - j) for j in range(count) if i != j) == (
                factorial(i) * factorial(degree - i))
            assert comb(degree, i) <= 2**degree
    print("G1 window coefficient, atom reserves, separations and factorial products PASS")


def interpolation():
    for width in range(1, 21):
        for k in range(2 * width + 1):
            x = F(k, 2)
            error = x * width - x*x
            assert error == x * (width - x)
            assert 0 <= error <= F(width**2, 4)
            assert (error == F(width**2, 4)) == (2*x == width)
    print("G2 affine split and sharp quadratic error including endpoints PASS")


def split_and_correct(atoms, brackets, count):
    initial = defaultdict(F)
    selected = []
    for x, weight in atoms:
        left, right = brackets(x)
        if left == right:
            assert x == left
            initial[x] += weight
            selected.append(x)
        else:
            assert left <= x <= right
            t = (x - left) / (right - left)
            initial[left] += weight * (1 - t)
            initial[right] += weight * t
            selected.append(right if 2*t >= 1 else left)
    selected = selected[:count]
    assert len(set(selected)) == count

    def residual(p):
        return (sum(w*p(x) for x, w in atoms)
                - sum(w*p(x) for x, w in initial.items()))

    assert residual(lambda x: 1) == residual(lambda x: x) == 0
    assert residual(lambda x: x*x) < 0
    corrected = initial.copy()
    for i, y in enumerate(selected):
        def cardinal(x):
            return prod((x-z)/(y-z) for z in selected if z != y)
        change = residual(cardinal)
        assert initial[y] >= atoms[i][1]/2
        assert abs(change) < atoms[i][1]/4
        corrected[y] += change
    assert min(corrected.values()) >= 0
    assert all(corrected[y] > 0 for y in selected)
    for k in range(count):
        assert sum(w*x**k for x, w in atoms) == sum(
            w*x**k for x, w in corrected.items())
    return corrected


def finite_grid(nodes):
    def bracket(x):
        i = bisect_left(nodes, x)
        if x == nodes[i]:
            return x, x
        return nodes[i-1], nodes[i]
    return bracket


def angular():
    # D=4 has folded nodes u=0,1,2 exactly.
    nodes = list(map(F, (0, 1, 2)))
    atoms = [(x, F(1)) for x in (F(1, 8), F(1), F(15, 8))]
    weights = split_and_correct(atoms, finite_grid(nodes), 3)
    assert [weights[y] for y in nodes] == [F(49, 64), F(47, 32), F(49, 64)]

    # D=20, h=4,5,6: u=1+s*t, s=cos(2*pi/5)>0, t=-1,0,1.
    # Barycentric weights and exactness through degree two are affine invariant.
    nodes = list(map(F, (-1, 0, 1)))
    atoms = [(F(k, 100), F(1)) for k in (-99, 1, 99)]
    weights = split_and_correct(atoms, finite_grid(nodes), 3)
    assert [20000*weights[y] for y in nodes] == [19503, 20794, 19703]
    print("G3 D=4 and D=20 folded angular controls: exact signed repairs and weights PASS")


def rational_mesh():
    for count in (4, 6, 9):
        scale = 5**(6*count)
        atoms = [(cayley(h), 2*cayley(h)) for h in range(count, 2*count+3)]

        def bracket(x):
            left = F(int(scale*x), scale)
            return (x, x) if left == x else (left, left + F(1, scale))

        weights = split_and_correct(atoms, bracket, count)
        assert sum(w > 0 for w in weights.values()) == 2*len(atoms)
    print("G4 rational Cayley controls: 4, 6 and 9 exact moments with positive reserves PASS")


if __name__ == "__main__":
    geometry()
    interpolation()
    angular()
    rational_mesh()
