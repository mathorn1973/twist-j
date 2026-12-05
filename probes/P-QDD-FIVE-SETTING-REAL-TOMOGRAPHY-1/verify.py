"""Audit the candidate tomography identities using independent 4D rational algebra."""

from fractions import Fraction as F
from itertools import combinations


N = 4
I = tuple(tuple(F(i == j) for j in range(N)) for i in range(N))
H = tuple(tuple(F(5 * (i == j) - 1) for j in range(N)) for i in range(N))
FRAME = ((1, 1, 1, 1),) + tuple(tuple(-int(i == j) for j in range(N)) for i in range(N))


def scaled(factor, matrix):
    return tuple(tuple(factor * x for x in row) for row in matrix)


def add(*matrices):
    return tuple(tuple(sum(row) for row in zip(*same_rows)) for same_rows in zip(*matrices))


def mul(a, b):
    return tuple(tuple(sum(x * y for x, y in zip(row, col)) for col in zip(*b)) for row in a)


def dual_outer(v, w):
    covector = tuple(sum(w[i] * H[i][j] for i in range(N)) for j in range(N))
    return tuple(tuple(x * y for y in covector) for x in v)


def rank(rows):
    echelon = [list(row) for row in rows]
    n = 0
    for j in range(len(echelon[0])):
        pivot = next((i for i in range(n, len(echelon)) if echelon[i][j]), None)
        if pivot is None:
            continue
        echelon[n], echelon[pivot] = echelon[pivot], echelon[n]
        r = echelon[n]
        for s in echelon[n + 1:]:
            factor = s[j] / r[j]
            for k in range(j, len(s)):
                s[k] -= factor * r[k]
        n += 1
        if n == len(echelon):
            break
    return n


def tr(a):
    return sum(a[i][i] for i in range(N))


def check_relative_phases():
    phases = [(F(1 - j * j, 1 + j * j), F(2 * j, 1 + j * j)) for j in range(4)]
    assert all(x * x + y * y == 1 for x, y in phases)
    for (x, y), (v, w) in combinations(phases, 2):
        assert y * v - x * w != 0


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    check_relative_phases()
    low = [scaled(F(1, 4), dual_outer(v, v)) for v in FRAME]
    high = [add(I, scaled(-1, p)) for p in low]
    planes = {}
    dark = {}
    for a, b in combinations(range(5), 2):
        va, vb = FRAME[a], FRAME[b]
        plane = scaled(F(1, 15), add(
            scaled(4, dual_outer(va, va)), scaled(4, dual_outer(vb, vb)),
            dual_outer(va, vb), dual_outer(vb, va),
        ))
        d = add(I, scaled(-1, plane))
        assert mul(d, d) == d and tr(d) == 2
        planes[a, b] = planes[b, a] = plane
        dark[a, b] = d
        for first, second in [(a, b), (b, a)]:
            projects = (high[first], high[second])
            k, adjoint = I, I
            for n in range(1, 9):
                q = projects[(n - 1) % 2]
                k, adjoint = mul(q, k), mul(adjoint, q)
                effect = mul(adjoint, k)
                target = add(d, scaled(F(1, 16 ** (n - 1)), add(high[first], scaled(-1, d))))
                assert effect == target
            two = mul(projects[0], mul(projects[1], projects[0]))
            assert add(scaled(16, two), scaled(-1, projects[0])) == scaled(15, d)
        symcross = scaled(F(1, 8), add(dual_outer(va, vb), dual_outer(vb, va)))
        # tr(rho symcross) = Re <u_a, rho u_b> in coordinates normalized by H.
        assert scaled(F(15, 16), plane) == add(low[a], low[b], scaled(F(1, 2), symcross))
    for a in range(5):
        row_sum = add(*(planes[a, b] for b in range(5) if b != a))
        assert scaled(F(15, 16), row_sum) == add(scaled(F(5, 2), low[a]), scaled(F(5, 4), I))
    assert add(*dark.values()) == scaled(5, I)
    raw = [tuple(x for row in d for x in row) for d in dark.values()]
    assert rank(raw) == 10
    identity_vector = tuple(x for row in I for x in row)
    for skip in range(10):
        assert rank(raw[:skip] + raw[skip + 1:] + [identity_vector]) == 10
    cycle_measurements = []
    for first in range(5):
        second = (first + 1) % 5
        observed = mul(high[first], mul(low[second], high[first]))
        symcross = scaled(F(1, 8), add(dual_outer(FRAME[first], FRAME[second]),
                                        dual_outer(FRAME[second], FRAME[first])))
        expected = add(low[second], scaled(F(1, 2), symcross), scaled(F(1, 16), low[first]))
        assert observed == expected
        cycle_measurements.extend((low[first], observed))
    flat_cycle = [tuple(x for row in effect for x in row) for effect in cycle_measurements]
    assert rank(flat_cycle) == 10
    print("Five cyclic two-read histograms: exact reconstruction on the real sector")
    print("Common phase control: all six relative sines nonzero")
    print("Dark-plane effects: exact, all ten pairs in both orders")
    print("All-H effect: exact for each prefix 1..8")
    print("Complete real reconstruction identities: exact")
    print("Ten real effects span dimension 10; every nine plus trace span dimension 10")


if __name__ == "__main__":
    main()
