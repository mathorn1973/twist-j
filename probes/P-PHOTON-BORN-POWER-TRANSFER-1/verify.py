"""Exact controls for pointwise powers of the five-state plaquette weight."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product


@dataclass(frozen=True)
class Quad:
    """a + b sqrt(5)."""
    a: Fraction
    b: Fraction = Fraction(0)

    def __add__(self, other):
        other = as_quad(other)
        return Quad(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return Quad(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-as_quad(other))

    def __mul__(self, other):
        other = as_quad(other)
        return Quad(self.a*other.a + 5*self.b*other.b,
                    self.a*other.b + self.b*other.a)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = as_quad(other)
        norm = other.a**2 - 5*other.b**2
        return self * Quad(Fraction(other.a, norm), Fraction(-other.b, norm))

    def __pow__(self, n):
        if n < 0:
            return (ONE / self) ** (-n)
        value = ONE
        for _ in range(n):
            value = value * self
        return value

    def sign(self):
        if self.b == 0:
            return (self.a > 0) - (self.a < 0)
        if self.b < 0:
            return -(-self).sign()
        return 1 if self.a >= 0 or 5*self.b**2 > self.a**2 else -1


def as_quad(x):
    return x if isinstance(x, Quad) else Quad(Fraction(x))


ONE = as_quad(1)
ZERO = as_quad(0)
PHI = Quad(Fraction(1, 2), Fraction(1, 2))
COS = (ONE, (PHI-1)/2, -PHI/2, -PHI/2, (PHI-1)/2)
HALF_ANGLE = (ONE, PHI/2, (PHI-1)/2, (PHI-1)/2, PHI/2)
RADII = tuple(min(i, 5-i) for i in range(5))


def kinetic(power):
    raw = [c ** power for c in HALF_ANGLE]
    largest = raw[0] if power >= 0 else raw[2]
    h = [c/largest for c in raw]
    k = [sum(h[j]*COS[q*j % 5] for j in range(5))/5 for q in range(5)]
    return h, k


def coefficients():
    for power in (-3, -2, 0, 1, 2, 3, 6):
        h, k = kinetic(power)
        assert all((2*c*c-ONE) == v for c, v in zip(HALF_ANGLE, COS))
        assert k[0].sign() == 1 and k[1] == k[4] and k[2] == k[3]
        assert k[1].sign() == (power > 0) - (power < 0)
        s = power * (power-2)
        assert k[2].sign() == (s > 0) - (s < 0)
        for x in range(5):
            assert sum(k[j]*COS[x*j % 5] for j in range(5)) == h[x]
    print('G01 native five-angle transforms and inertia signs passed at seven couplings')


def shifted(x, mu, step, size):
    y = list(x)
    y[mu] = (x[mu] + step) % size[mu]
    return tuple(y)


def square(x, i, j, size):
    return {(x, i): 1, (shifted(x, i, 1, size), j): 1,
            (shifted(x, j, 1, size), i): -1, (x, j): -1}


def geometry():
    checked = 0
    for size in ((4, 3, 3, 3), (6, 4, 3, 5), (8, 3, 5, 4)):
        incidence = defaultdict(set)
        for x in product(*(range(n) for n in size)):
            for i, j in combinations(range(4), 2):
                for edge in square(x, i, j, size):
                    incidence[edge].add((x, i, j))
        for i, j in combinations(range(1, 4), 2):
            for site in ((0, 0, 0), tuple(v-1 for v in size[1:])):
                x = (1,) + site
                flow = Counter(square(x, i, j, size))
                flow.subtract(square(shifted(x, i, 1, size), i, j, size))
                assert sorted(map(abs, flow.values())) == [1]*6 + [2]
                div = Counter()
                for (v, d), f in flow.items():
                    div[v] -= f
                    div[shifted(v, d, 1, size)] += f
                assert not any(div.values())
                assert all(sum(f for (v, d), f in flow.items() if d == m and v[m] == k) == 0
                           for m in range(1, 4) for k in range(size[m]))
                assert sorted(RADII[(2*f) % 5] for f in flow.values()) == [1] + [2]*6
                left = {(shifted(v, 0, -1, size), d) for v, d in flow}
                right_inc = set.union(*(incidence[e] for e in flow))
                left_inc = set.union(*(incidence[e] for e in left))
                center = right_inc & left_inc
                assert len(center) == 7 and all(v[0] == i0 == 0 for v, i0, _ in center)
                collar = right_inc - center
                assert len(collar) <= 35 and len([1 for _, i0, _ in collar if i0 == 0]) == 7
                mirrored = set()
                for v, i0, j0 in collar:
                    t = (1-v[0]-(i0 == 0)) % size[0]
                    mirrored.add(((t,)+v[1:], i0, j0))
                assert mirrored == left_inc-center and not collar & mirrored
                checked += 1
    print('G02 neutral Gauss witness, seven crossing factors and reflected local collar:', checked)


FLOW = list(product(range(5), repeat=2))


def microscopic_table():
    """Two plaquette fluxes u,v; c is the shared link with opposite orientations."""
    counts = defaultdict(Counter)
    for a in product(range(5), repeat=7):
        c, l1, l2, l3, r1, r2, r3 = a
        flux = ((c+l1+l2+l3) % 5, (-c+r1+r2+r3) % 5)
        counts[flux][(sum(RADII[j] == 1 for j in a),
                      sum(RADII[j] == 2 for j in a))] += 1
    assert all(sum(v.values()) == 5**5 for v in counts.values()) and len(counts) == 25
    return counts


def difference(y, x):
    return ((y[0]-x[0]) % 5, (y[1]-x[1]) % 5)


def local_form():
    counts = microscopic_table()
    checks = 0
    for power in (1, -2):
        h, k = kinetic(power)
        kernel = {d: sum(n*h[0]**(7-a-b)*h[1]**a*h[2]**b for (a, b), n in hist.items())/5**5
                  for d, hist in counts.items()}
        exterior = (2, 3)
        outer = {x: h[x[0]]*h[x[1]]*kernel[difference(x, exterior)] for x in FLOW}
        assert len(set(outer.values())) > 2 and all(v.sign() == 1 for v in outer.values())
        partition = sum(outer[x]*kernel[difference(y, x)]*outer[y] for x in FLOW for y in FLOW)/625
        assert partition.sign() == 1
        for a, b in ((1, 4), (2, 3), (1, 0), (1, 1)):
            # Conditional mean of the reciprocal of the seven exterior factors
            # under the gauge-orbit sum divides by their true marginalized kernel.
            F = {x: COS[(a*x[0]+b*x[1]) % 5]/outer[x] for x in FLOW}
            integral = sum((outer[x]*F[x])*kernel[difference(y, x)]*(outer[y]*F[y])
                           for x in FLOW for y in FLOW)/625
            target = k[a]**3 * k[b]**3 * k[(a-b) % 5]/2
            assert integral/partition == target/partition
            if (power, a, b) in ((1, 1, 4), (-2, 2, 3)):
                assert (integral/partition).sign() == -1
            checks += 1
    print('G03 native seven-link sums, reflected nonzero exterior and signed local forms:', checks)


def valuation(n, prime):
    assert n > 0
    v = 0
    while n % prime == 0:
        v += 1
        n //= prime
    return v


def spectral_orders():
    # Fourier convolution by 4W has weights (1,2,1) on either face coordinate.
    # The positive lift in the second kinetic channel has k0=1,k1=1/2,k2=t.
    eye = [[int(i == j) for j in range(25)] for i in range(25)]
    terms = sorted(sum(x == 2 for x in [RADII[a]]*3+[RADII[b]]*3+[RADII[(a-b) % 5]])
                   for a, b in FLOW)
    for prime in (65537, 2147483647):
        sparse = [[] for _ in FLOW]
        for col, (a, b) in enumerate(FLOW):
            r = [RADII[a]]*3 + [RADII[b]]*3 + [RADII[(a-b) % 5]]
            kinetic_diagonal = 2**(7-r.count(1)) * prime**r.count(2)
            for dx, dy in product((-1, 0, 1), repeat=2):
                row = 5*((a+dx) % 5)+(b+dy) % 5
                sparse[row].append((col, (2-abs(dx))*(2-abs(dy))*kinetic_diagonal))
        # Newton identities use every trace and all off-diagonal couplings.
        power, traces, elementary, orders = eye, [0], [1], [0]
        for degree in range(1, 26):
            power = [[sum(m*power[j][k] for j, m in row) for k in range(25)] for row in sparse]
            traces.append(sum(power[u][u] for u in range(25)))
            numerator = sum((-1)**(i-1)*elementary[degree-i]*traces[i] for i in range(1,degree+1))
            e, remainder = divmod(numerator,degree)
            assert remainder == 0 and e > 0
            elementary.append(e)
            orders.append(valuation(e, prime))
        assert [b-a for a, b in zip(orders, orders[1:])] == terms
    print('G04 noncommuting 25-state transfer, both valuation audits; opening exponents:',
          ' '.join(f'{m}^{n}' for m, n in sorted(Counter(terms).items())))



def negative_fraction():
    switches = list(product((-1, 1), repeat=5))
    for negative in ((1, 4), (2, 3)):
        s = [-1 if j in negative else 1 for j in range(5)]
        maximum = max(abs(sum(u[a]*v[b]*s[(a-b) % 5] for a,b in FLOW))
                      for u in switches for v in switches)
        assert maximum == 13
        # Place both tiles at z=0 and realize each required baseline edge with
        # the boundary of its own vertical square. The outside vertical links
        # then supply Gauss conservation even for unrelated private offsets.
        size = (4, 7, 3, 3)
        cycles = []
        edges = []
        for anchor in ((1,0,0,0), (1,3,0,0)):
            left = square(anchor,1,2,size)
            right = square(shifted(anchor,1,1,size),1,2,size)
            cycles.append((left, right))
            edges.append(sorted(set(left) | set(right)))
        assert set(edges[0]).isdisjoint(edges[1])
        for seed in (1, 4, 7):
            current = Counter()
            for t, tile in enumerate(edges):
                for i,(anchor, direction) in enumerate(tile):
                    offset = (seed*(i+3)*(i+1)+t*(2*i+3)) % 5
                    for e, value in square(anchor,direction,3,size).items():
                        current[e] += offset*value
            div = Counter()
            for (v,direction), value in current.items():
                div[v] -= value
                div[shifted(v,direction,1,size)] += value
            assert not any(div.values())
            def sign_for(tile, a, b):
                left, right = cycles[tile]
                out = 1
                for e in edges[tile]:
                    out *= s[(current[e]+a*left.get(e,0)+b*right.get(e,0)) % 5]
                return out
            tile_values = [[sign_for(t,a,b) for a,b in FLOW] for t in (0,1)]
            imbalance = sum(x*y for x in tile_values[0] for y in tile_values[1])
            assert abs(imbalance) <= 13**2
    print('G05 exhaustive tile signs and six two-tile cosets; uniform local bias <= 13/25')


if __name__ == '__main__':
    coefficients()
    geometry()
    local_form()
    spectral_orders()
    negative_fraction()
