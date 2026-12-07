"""Exact certificates for the finite-strip variance contrast (Python 3.10+)."""

from fractions import Fraction
from functools import lru_cache
from itertools import pairwise
from math import comb

LARGE_LENGTH = 128
SCALE = 10**12
ETA = Fraction(1, 100000)


def multiply(left, right):
    product = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right):
                product[i + j] += a * b
    return product


@lru_cache(maxsize=None)
def contrast_polynomial(length):
    """Clear the positive denominator of V/3, then divide by y."""
    neutral = [
        comb(length, n) * sum(comb(n, k) for k in range((3 * n) % 5, n + 1, 5))
        for n in range(length + 1)
    ]
    square = multiply(neutral, neutral)
    first = [n * count for n, count in enumerate(neutral)]
    second = [n * count for n, count in enumerate(first)]
    variance = [
        a - b for a, b in zip(multiply(neutral, second), multiply(first, first))
    ]

    local_denominator = [1, 4, 4]
    gaps = [0] * (length - 1)
    sheet_denominator = [1] + gaps + [4] + gaps + [4]
    local_term = [0] + [
        2 * length * coefficient for coefficient in multiply(square, sheet_denominator)
    ] + [0]
    sheet_term = [0] * length + [
        2 * length**2 * coefficient
        for coefficient in multiply(square, local_denominator)
    ] + [0] * length
    neutral_term = multiply(variance, multiply(local_denominator, sheet_denominator))

    assert len(local_term) == len(sheet_term) == len(neutral_term)
    result = [a + b - c for a, b, c in zip(local_term, sheet_term, neutral_term)]
    assert result[0] == 0
    result = result[1:]
    while result[-1] == 0:
        result.pop()
    return result


def sign_at(coefficients, point):
    value = 0
    denominator_power = 1
    for coefficient in reversed(coefficients):
        value = value * point.numerator + coefficient * denominator_power
        denominator_power *= point.denominator
    return (value > 0) - (value < 0)


def variations(coefficients):
    nonzero = [coefficient for coefficient in coefficients if coefficient]
    return sum(a * b < 0 for a, b in pairwise(nonzero))


def interval_variations(coefficients, left, right):
    """Use y=(left+right*x)/(1+x) and clear the denominators."""
    common_denominator = left.denominator * right.denominator
    endpoints = [int(left * common_denominator), int(right * common_denominator)]
    transformed = [coefficients[-1]]
    factor = 1
    for coefficient in coefficients[-2::-1]:
        transformed = multiply(transformed, endpoints)
        factor *= common_denominator
        degree = len(transformed) - 1
        for k in range(degree + 1):
            transformed[k] += coefficient * factor * comb(degree, k)
    return variations(transformed)


def unit_variations(coefficients):
    """Specialize the same transformation to y=x/(1+x)."""
    row = [1]
    result = [coefficients[-1]]
    for coefficient in coefficients[-2::-1]:
        row = [1] + [a + b for a, b in pairwise(row)] + [1]
        result = [coefficient] + [
            previous + coefficient * binomial
            for previous, binomial in zip(result, row[1:])
        ]
    return variations(result)


def verify_finite():
    half = Fraction(1, 2)
    for length in range(1, LARGE_LENGTH):
        polynomial = contrast_polynomial(length)
        assert polynomial[0] > 0 and sign_at(polynomial, Fraction(1)) == 1, length
        reciprocal = polynomial[::-1]
        upper_bound = unit_variations(reciprocal)
        if length <= 2:
            assert unit_variations(polynomial) == upper_bound == 0, length
        elif length == 3:
            assert upper_bound == 0 and sign_at(polynomial, half) == 1
            assert interval_variations(polynomial, Fraction(0), half) == 0
            assert interval_variations(polynomial, half, Fraction(1)) == 0
        else:
            assert unit_variations(polynomial) == 2, length
            witness = Fraction(1, 4) if length <= 10 else half
            assert sign_at(polynomial, witness) == -1, length
            expected = 2 - length % 2
            if upper_bound > expected:
                cuts = [Fraction(0), Fraction(1, 4), half, Fraction(3, 4), Fraction(1)]
                assert all(sign_at(reciprocal, cut) != 0 for cut in cuts), length
                upper_bound = sum(
                    interval_variations(reciprocal, a, b) for a, b in pairwise(cuts)
                )
            assert upper_bound == expected, length
            assert polynomial[-1] * (-1)**length > 0, length
            if length % 2 == 0:
                assert sign_at(polynomial, Fraction(5, 2)) == -1, length

    bounds = {
        4: (160521, 294233, 2385751, 3585362),
        10: (69208, 494346, 2102007, 10323335),
        11: (63430, 506367, 13294174),
        12: (58540, 516065, 2106986, 12701721),
        80: (9346, 602552, 2137047, 89439261),
    }
    for length, left_ends in bounds.items():
        polynomial = contrast_polynomial(length)
        for i, left in enumerate(left_ends):
            assert sign_at(polynomial, Fraction(left, 10**6)) == (-1)**i
            assert sign_at(polynomial, Fraction(left + 1, 10**6)) == (-1)**(i + 1)


class Interval:
    """Closed rational intervals with outward rounding after each operation."""

    def __init__(self, lo, hi=None):
        self.lo = Fraction(lo)
        self.hi = Fraction(lo if hi is None else hi)

    @staticmethod
    def rounded(lo, hi):
        return Interval(Fraction((lo * SCALE) // 1, SCALE),
                        Fraction(-((-hi * SCALE) // 1), SCALE))

    @staticmethod
    def wrap(value):
        return value if isinstance(value, Interval) else Interval(value)

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __add__(self, other):
        other = Interval.wrap(other)
        return Interval.rounded(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-Interval.wrap(other))

    def __rsub__(self, other):
        return Interval.wrap(other) + (-self)

    def __mul__(self, other):
        other = Interval.wrap(other)
        products = (self.lo * other.lo, self.lo * other.hi,
                    self.hi * other.lo, self.hi * other.hi)
        return Interval.rounded(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = Interval.wrap(other)
        assert not other.lo <= 0 <= other.hi
        return self * Interval.rounded(1 / other.hi, 1 / other.lo)

    def __rtruediv__(self, other):
        return Interval.wrap(other) / self

    def __pow__(self, power):
        assert power >= 0
        if power == 0:
            return Interval(1)
        low, high = self.lo**power, self.hi**power
        if power % 2:
            return Interval.rounded(low, high)
        minimum = 0 if self.lo <= 0 <= self.hi else min(low, high)
        return Interval.rounded(minimum, max(low, high))


@lru_cache(maxsize=None)
def exp_minus_point(t):
    assert 0 <= t <= 12
    term = total = Fraction(1)
    for k in range(1, 37):
        term = term * t / k
        total += term
    tail = term * t / 37 * Fraction(38, 26)
    return Interval.rounded(1 / (total + tail), 1 / total)


def exp_minus(t):
    return Interval(exp_minus_point(t.hi).lo, exp_minus_point(t.lo).hi)


GOLDEN = Interval(Fraction(618033988749, SCALE), Fraction(618033988750, SCALE))


def reduced_curvature(z, tau):
    """Enclose the transverse curvature divided by z and its z derivative."""
    y = z * tau
    total, first, second, third = Interval(1), Interval(0), Interval(0), Interval(0)
    for d in (GOLDEN, -1 - GOLDEN):
        a = 2 - d
        numerator, denominator = 1 + d * y, 1 + 2 * y
        x = a * z * tau / denominator
        assert 0 <= x.lo <= x.hi < 1
        partial = 1 + x / 2 + x**2 / 3
        log_series = Interval(partial.lo, (partial + x**3 / (4 * (1 - x))).hi)
        weight = 2 * exp_minus(a * z / denominator * log_series)
        p = -a / (numerator * denominator)
        q = tau * (4 / denominator**2 - d**2 / numerator**2)
        r = 2 * tau**2 * (d**3 / numerator**3 - 8 / denominator**3)
        total += weight
        first += weight * p
        second += weight * (p**2 + q)
        third += weight * (p**3 + 3 * p * q + r)

    log1 = first / total
    log2 = second / total - log1**2
    log3 = third / total - 3 * log1 * second / total + 2 * log1**3
    return log1 + z * log2, 2 * log2 + z * log3


def verify_lower_window():
    for j in range(1200):
        lo, hi = Fraction(j, 400), Fraction(j + 1, 400)
        for k in range(4):
            q, dq = reduced_curvature(
                Interval(lo, hi), Interval(Fraction(k, 512), Fraction(k + 1, 512))
            )
            if hi <= Fraction(13, 20):
                passed = q.hi < -ETA
            elif lo >= Fraction(9, 10):
                passed = q.lo > ETA
            else:
                passed = dq.lo > ETA
            assert passed, (j, k, q.lo, q.hi, dq.lo)


def verify_constants():
    g = GOLDEN
    assert (1 + 2 * g.lo)**2 < 5 < (1 + 2 * g.hi)**2
    assert reduced_curvature(Interval(Fraction(755461, 10**6)), Interval(0))[0].hi < 0
    assert reduced_curvature(Interval(Fraction(755462, 10**6)), Interval(0))[0].lo > 0
    k = (g - 2) / 5
    assert (exp_minus((1 - k) * Fraction(1245304, 10**6) / g) - k**2).lo > 0
    assert (exp_minus((1 - k) * Fraction(1245305, 10**6) / g) - k**2).hi < 0

    length = LARGE_LENGTH
    assert 18 * length**3 * Fraction(1, 32)**length < ETA
    assert 256 * Fraction(3, 8)**length < 1
    lower_error = 4 * Fraction(3, 5)**(length - 2) + 16 * Fraction(4, 5)**(length - 2)
    assert lower_error < Fraction(1, 10000)
    derivative_error = length * (
        lower_error + 8 * Fraction(3, 5)**(length - 3) + 96 * Fraction(4, 5)**(length - 3)
    )
    assert derivative_error < Fraction(1, 10000)
    assert 4 * Fraction(3, 4)**length < Fraction(1, 2)
    assert Fraction(5, 4)**length / 9 > 3

    assert 3 * Fraction(39, 40)**length < Fraction(2, 9)
    assert 26 * Fraction(9, 10)**length < Fraction(2, 9)
    m = Fraction(5, 6)**length
    assert 80 * m < Fraction(1, 2) and 4 * m < Fraction(1, 10) and 2688 * m < 1
    assert Fraction(24, 25)**length / 8 + 64 * m < Fraction(1, 100)
    assert Fraction(24, 25)**length * (Fraction(length, 8) + 1) + 300 * length * m < 1
    assert (Fraction(4, 3) + Fraction(2, length) + 1) / (
        Fraction(7, 128) - Fraction(1, 100)
    ) < Fraction(length, 2)
    assert 1500 * length**2 * Fraction(5, 6)**(length - 3) < 1


if __name__ == "__main__":
    verify_finite()
    print("PASS: exact root counts on y>0 for L=1,...,127 and rational brackets.")
    verify_constants()
    print("PASS: rational asymptotic brackets and uniform numerical inequalities.")
    verify_lower_window()
    print("PASS: all 4800 rational interval boxes for the lower crossover.")
