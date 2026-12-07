"""Outward rational enclosures on a fixed integer scale; no floating point."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt

SCALE = 10**22


class Interval:
    def __init__(self, low, high=None):
        self.low = low
        self.high = low if high is None else high

    def __add__(self, other):
        return Interval(self.low + other.low, self.high + other.high)

    def __sub__(self, other):
        return Interval(self.low - other.high, self.high - other.low)

    def __mul__(self, other):
        values = [a * b for a in (self.low, self.high) for b in (other.low, other.high)]
        return Interval(min(values) // SCALE, -(-max(values) // SCALE))

    def __truediv__(self, other):
        assert other.low > 0
        return self * Interval(SCALE**2 // other.high, -(-SCALE**2 // other.low))

    def __pow__(self, k):
        assert k >= 0
        result, power = ONE, self
        while k:
            if k & 1:
                result = result * power
            power = power * power
            k //= 2
        return result


def integer(n):
    return Interval(n * SCALE)


ZERO, ONE, TWO = integer(0), integer(1), integer(2)
root = isqrt(5 * SCALE**2)
ROOT5 = Interval(root, root + 1)
PHI = (ONE + ROOT5) / TWO
COS = (ONE, (PHI - ONE) / TWO, (ZERO - PHI) / TWO, (ZERO - PHI) / TWO, (PHI - ONE) / TWO)
P0 = ONE / ROOT5
P1 = (ONE - P0) / TWO
PRIOR = (P0, P1, ZERO, ZERO, P1)


def total(values):
    return sum(values, ZERO)


def weights(t, half=False):
    assert t.high <= SCALE // 5
    # The two omitted tails total less than 4*5^-110, below one rounding unit.
    assert 4 * SCALE < 5**110
    unit = ONE
    if half:
        # |m+1/2|^2=m(m+1)+1/4.
        unit = Interval(isqrt(isqrt(t.low * SCALE**3)),
                        isqrt(isqrt(t.high * SCALE**3)) + 1)
    return [unit * (total(t**(n * (n + int(half))) for n in range(-10, 11)
                          if n % 5 == j) + Interval(0, 1)) for j in range(5)]


def harmonic(t):
    g = weights(t)
    return total(x * y for x, y in zip(g, COS)) / total(g)


def neg_log_lower(x):
    assert 0 < x < 1
    y = (1 - x) / (1 + x)
    return 2 * sum(y**(2*k + 1) / (2*k + 1) for k in range(90))


def width_gate():
    t = Interval(1870229893283 * SCALE // 10**13, 1870229893284 * SCALE // 10**13)
    assert harmonic(Interval(t.low)).low > (PHI / TWO).high
    assert harmonic(Interval(t.high)).high < (PHI / TWO).low
    q = Q(27754, 10**7)
    # Classical Machin identity, with directed alternating truncations.
    def atan_partial(x, n):
        return sum((-1)**k * x**(2*k+1) / (2*k+1) for k in range(n))
    upper_pi = 16 * atan_partial(Q(1, 5), 9) - 4 * atan_partial(Q(1, 239), 4)
    lo_a = neg_log_lower(Q(t.high, SCALE))
    log_width = 8 * neg_log_lower(Q(1, 2)) + neg_log_lower(256 * q)
    assert lo_a * log_width > upper_pi**2
    # This proves exp(-pi^2/a*)>q. The first theta-product factor suffices.
    assert 2*q/(1+q)**2 > Q(552, 100000)
    return t


def convolve(a, b):
    return [total(a[i] * b[(j-i) % 5] for i in range(5)) for j in range(5)]


def cube_response(t):
    g = weights(t)
    g_half = weights(t, half=True)
    alt = [integer(5) * k / total(g) for k in convolve(PRIOR, g_half)]
    native = [ONE + cos for cos in COS]
    # cos((2j+1)pi/5)=-cos(2pi(j-2)/5).
    native_half = [ONE - COS[(r - 2) % 5] for r in range(5)]
    denominator = numerator = other = ZERO
    for free in product(range(5), repeat=5):
        r = (-sum(free)) % 5
        weight = ONE
        for f in free:
            weight = weight * native[f]
        denominator = denominator + weight * native[r]
        numerator = numerator + weight * native_half[r]
        other = other + weight * alt[r]
    observed = numerator / denominator
    analyt = ONE - (ONE - PHI / TWO) / integer(33)
    assert max(observed.low, analyt.low) <= min(observed.high, analyt.high)
    diff = (numerator - other) / denominator
    assert diff.low > 552 * SCALE // 100000 and diff.high < SCALE // 10


def posterior_gate(t):
    g = weights(t)
    prob = []
    for f in range(5):
        v = [PRIOR[i] * g[(f-i) % 5] for i in range(5)]
        prob.append([x / total(v) for x in v])
    classes = {}
    for free in product(range(5), repeat=5):
        values = tuple(sorted(free + ((-sum(free) % 5),)))
        if values in classes:
            continue
        law = [ONE, ZERO, ZERO, ZERO, ZERO]
        for f in values:
            law = convolve(law, prob[f])
        classes[values] = ONE - law[0]
    assert len(classes) == 42
    minimum = (2, 2, 2, 3, 3, 3)
    low = classes[minimum]
    assert low.high < min(x.low for k, x in classes.items() if k != minimum)
    assert all(x.low > 95615*SCALE//10**6 and x.high < 991*SCALE//1000 for x in classes.values())
    # Universal gates above are deliberately less precise than this local fixture.
    assert 95615633579*SCALE//10**12 < low.low < low.high < 95615633586*SCALE//10**12


def incidence(dims):
    touched = Counter()
    for point in product(*(range(side) for side in dims)):
        for axes in combinations(range(4), 3):
            faces = set()
            for axis in axes:
                face_axes = tuple(i for i in axes if i != axis)
                high = list(point)
                high[axis] = (high[axis] + 1) % dims[axis]
                faces.update(((point, face_axes), (tuple(high), face_axes)))
            assert len(faces) == 6
            touched.update(faces)
    assert set(touched.values()) == {4}
    volume = 1
    for n in dims:
        volume *= n
    assert len(touched) == 6 * volume
    assert Q(2 * (4*volume)**2, len(touched) * 4**2) == Q(volume, 3)


if __name__ == '__main__':
    t = width_gate()
    print('Threshold bracket and theta-product bound: native minus alternative at 36 degrees exceeds 0.00552.')
    cube_response(t)
    print('Free gauge cube: all 3125 independent curvatures confirm the signed half-grid response.')
    posterior_gate(t)
    print('Posterior cube curl: 3125 settings, 42 classes, unique minimizing sorted class 222333.')
    print('Every conditional nonzero probability is strictly between 0.095615 and 0.991.')
    for dims in ((2,2,2,2), (2,3,4,5)):
        incidence(dims)
    print('Periodic cell incidence gives the bounded-difference exponent V*u^2/3.')
