"""Audit the theta identity and the native lattice reduction using exact arithmetic."""

from fractions import Fraction
from itertools import product
from math import isqrt, prod
import os
import resource
import sys


DEGREE = 1800


def memory_guard():
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        rss *= 1024
    if rss > 256 * 1024**2:
        os._exit(137)


def literal_coefficient_test():
    terms = (
        (1, (0, 1, 1, 1, 1, 1)), (1, (0, 2, 2, 2, 2, 2)),
        (-1, (0, 0, 0, 0, 1, 2)), (1, (0, 0, 1, 1, 2, 2)),
        (-2, (1, 1, 1, 2, 2, 2)),
    )
    total = [0] * (DEGREE + 1)
    radius = isqrt(DEGREE)
    for sign, residues in terms:
        coefficients = [1] + [0] * DEGREE
        for residue in residues:
            new = [0] * (DEGREE + 1)
            for n in range(-radius, radius + 1):
                if n % 5 == residue:
                    offset = n*n
                    for j in range(DEGREE + 1 - offset):
                        new[j + offset] += coefficients[j]
            coefficients = new
        for j, value in enumerate(coefficients):
            total[j] += sign * value
        memory_guard()
    assert not any(total)


def packed_coefficient_test():
    radix = 2**48
    modulus = radix ** (DEGREE + 1)
    radius = isqrt(DEGREE)
    assert 6 * (2*radius + 1)**6 < radix
    theta = [0, 0, 0]
    for n in range(-radius, radius + 1):
        residue = n % 5
        if residue < 3:
            theta[residue] += radix ** (n*n)
    a, b, c = theta
    left = a * (pow(b, 5, modulus) + pow(c, 5, modulus)) + (a*b*c)**2
    right = pow(a, 4, modulus)*b*c + 2*(b*c)**3
    assert (left - right) % modulus == 0
    memory_guard()


def constant_pair():
    s, t = Fraction(3, 4), Fraction(1, 16)
    powers = [2, s]
    for _ in range(2, 6):
        powers.append(s*powers[-1] - t*powers[-2])
    return powers[5] - t + t*t - 2*t**3


def check_lift(size, charge):
    twist = charge * pow(size*size, -1, 5) % 5
    pattern = [[(twist - charge * (x == y == 0)) % 5
                for x in range(size)] for y in range(size)]
    row = [0]
    for values in pattern:
        row.append((row[-1] - sum(values)) % 5)
    assert row[-1] == 0
    u2 = [[row[y] * (x == 0) for x in range(size)] for y in range(size)]
    u3 = []
    for y, values in enumerate(pattern):
        prefix = [0]
        for x, value in enumerate(values):
            prefix.append((prefix[-1]+value+u2[(y+1)%size][x]-u2[y][x]) % 5)
        assert prefix[-1] == 0
        u3.append(prefix[:-1])

    def link(site, axis):
        return 0 if axis < 2 else (u2 if axis == 2 else u3)[site[3]][site[2]]

    for site in product(range(size), repeat=4):
        forward = []
        for axis in range(4):
            dst = list(site)
            dst[axis] = (dst[axis] + 1) % size
            forward.append(dst)
        for mu in range(4):
            for nu in range(mu+1, 4):
                curl = (link(site, mu) + link(forward[mu], nu)
                        - link(forward[nu], mu) - link(site, nu))
                target = pattern[site[3]][site[2]] if (mu, nu) == (2, 3) else 0
                assert curl % 5 == target
    memory_guard()


def translation_tape(size):
    unseen = set(product(range(2), repeat=size))
    total, fixed, fixed_count = 0, 0, 0
    while unseen:
        start = next(iter(unseen))
        orbit = {start[i:] + start[:i] for i in range(size)}
        weights = {prod(1+v[k]+v[k-1] for k in range(size)) for v in orbit}
        assert len(weights) == 1
        weight = weights.pop()
        total += len(orbit) * weight
        if len(orbit) == 1:
            fixed_count += 1
            fixed += weight
        else:
            assert len(orbit) % 3 == 0
        unseen.difference_update(orbit)
    assert fixed_count == 2 and (total-fixed) % 3 == 0


def thin_control(p, size):
    # The residue ring uses theta = (sqrt(5)-1)/2, theta squared = 1-theta.
    def add(*terms):
        return tuple(sum(term[k] for term in terms) % p for k in (0, 1))

    def scale(n, z):
        return (n*z[0] % p, n*z[1] % p)

    def mul(z, w):
        a, b = z
        c, d = w
        return ((a*c+b*d) % p, (a*d+b*c-b*d) % p)

    def power(base, exponent):
        result = (1, 0)
        while exponent:
            if exponent % 2:
                result = mul(result, base)
            base = mul(base, base)
            exponent //= 2
        return result

    area = size*size
    tile = pow(2, area, p)
    inverse = pow(tile+2, -1, p)
    exact = (scale(inverse, (tile, 1)), scale(inverse, (tile-1, -1)))
    inv4 = pow(4, -1, p)
    fixed = (power(scale(inv4, (2, 1)), area),
             power(scale(inv4, (1, -1)), area))
    assert exact == fixed
    u, v = exact
    uv = mul(u, v)
    sextic = add(power(u, 5), power(v, 5), scale(-1, uv),
                 power(uv, 2), scale(-2, power(uv, 3)))
    assert sextic == (125 * pow(2048, -1, p) % p, 0)
    assert sextic != (0, 0)


def main():
    literal_coefficient_test()
    packed_coefficient_test()
    print("Gamma_1(100), weight 3, index 7200: two integer coefficient tests vanish through degree 1800.")
    assert constant_pair() == Fraction(125, 2048)
    print("The fixed-configuration pair gives the exact nonzero rational sextic 125/2048.")
    for size in (3, 7, 9, 11):
        for charge in range(5):
            check_lift(size, charge)
    print("Native signed incidence: five fluxes and six face orientations pass on sides 3,7,9,11.")
    for size in (3, 9):
        translation_tape(size)
    print("Full two-label tapes of lengths 3 and 9 have two fixed configurations and exact orbit cancellation.")
    for p, size in ((3, 3), (7, 7), (3, 9), (11, 11), (13, 13), (3, 27)):
        thin_control(p, size)
    print("Two physical compact-carrier ratios and their sextic match the residues on sides 3,7,9,11,13,27.")


if __name__ == "__main__":
    main()
