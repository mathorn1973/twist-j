"""Independent finite root count using residue states and Bernstein subdivision."""

from functools import lru_cache
from itertools import pairwise
from math import lcm


def variations(seq):
    return sum(a * b < 0 for a, b in pairwise(x for x in seq if x))


@lru_cache(maxsize=1)
def pascal(n):
    rows = [[1]]
    for _ in range(n):
        rows.append([1] + [a + b for a, b in pairwise(rows[-1])] + [1])
    return rows


def bernstein(p, rows):
    n = len(p) - 1
    # Return one integer multiple of the standard Bernstein coefficients.
    weights = rows[n]
    scale = lcm(*weights)
    return [(scale // weights[j]) *
            sum(p[k] * rows[n - k][j - k] for k in range(j + 1))
            for j in range(n + 1)]


def bisect_bernstein(coefs):
    n = len(coefs) - 1
    left, right = [], []
    for k in range(n + 1):
        left.append(coefs[0] << (n - k))
        right.append(coefs[-1] << (n - k))
        coefs = [a + b for a, b in pairwise(coefs)]
    assert left[-1], "Dyadic split root needs to be counted explicitly"
    return left, right[::-1]


def upper_bound(coefs, depth):
    naive = variations(coefs)
    if naive <= 1 or not depth:
        return naive
    left, right = bisect_bernstein(coefs)
    return upper_bound(left, depth - 1) + upper_bound(right, depth - 1)


def polynomial(c, L):
    # Build square and variance numerator by collecting unordered pairs.
    c2 = [0] * (2 * L + 1)
    var = c2.copy()
    for i, ci in enumerate(c):
        c2[2 * i] += ci * ci
        for j in range(i + 1, len(c)):
            weight = ci * c[j]
            c2[i + j] += 2 * weight
            var[i + j] += weight * (j - i)**2
    p = [0] * (4 * L + 3)
    for k, power in enumerate((1, 4, 4)):
        for i, weighted in enumerate(c2):
            p[1 + k * L + i] += 2 * L * weighted * power
            p[L + k + i] += 2 * L * L * weighted * power
        for j, other_power in enumerate((1, 4, 4)):
            for i, weighted in enumerate(var):
                p[k * L + j + i] -= weighted * power * other_power
    assert p[0] == 0
    p = p[1:]
    while p[-1] == 0:
        p.pop()
    return p


def eval_sign(p, a, b):
    # Homogeneous integer evaluation at a/b.
    pp, aa, bb = 0, 1, b**(len(p)-1)
    for c in p:
        pp += c * aa * bb
        aa *= a
        bb //= b
    return (pp > 0) - (pp < 0)


if __name__ == "__main__":
    rows = pascal(508)
    residues = [[int(r == 0)] for r in range(5)]
    for L in range(1, 128):
        # Each new site contributes sign zero, +1, or -1 modulo 5.
        next_residues = [[0] * (L + 1) for _ in range(5)]
        for residue, cs in enumerate(residues):
            for sites, c in enumerate(cs):
                next_residues[residue][sites] += c
                next_residues[(residue + 1) % 5][sites + 1] += c
                next_residues[(residue - 1) % 5][sites + 1] += c
        residues = next_residues
        p = polynomial(residues[0], L)
        assert p[0] > 0 and sum(p) > 0
        expected_low = 0 if L <= 3 else 2
        expected_high = 0 if L <= 3 else 2 - L % 2
        low, high = bernstein(p, rows), bernstein(p[::-1], rows)
        max_low = upper_bound(low, 3) if variations(low) > expected_low else variations(low)
        max_high = upper_bound(high, 3) if variations(high) > expected_high else variations(high)
        assert max_low == expected_low and max_high == expected_high, (L, max_low, max_high)
        if L >= 4:
            assert eval_sign(p, 1, 4 if L <= 10 else 2) == -1
            assert p[-1] * (-1)**L > 0
            if L % 2 == 0:
                assert eval_sign(p, 5, 2) == -1
    print("Independent cyclic recurrence + pair variance + Bernstein subdivision passed all L=1,...,127")
