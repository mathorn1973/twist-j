#!/usr/bin/env python3
"""UNRUN prospective exact audit. Execute only after the public code pin.

Original four-coefficient arithmetic; no scientific imports, files or floats.
Contract: PREREG.md. Preparation/publication status: PREPARATION.md.
"""

from collections import Counter
from itertools import product
from math import comb


ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
JROOT = (0, 1, 0, 0)
UNIT = (1, 0, 1, 0)
FAILURES = 0
EXAMPLES = []


def check(condition, label):
    global FAILURES
    if not condition:
        FAILURES += 1
        if len(EXAMPLES) < 16:
            EXAMPLES.append(label)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def neg(x):
    return tuple(-a for a in x)


def sub(x, y):
    return add(x, neg(y))


def scale(a, x):
    return tuple(a * b for b in x)


def residue(x, m):
    return tuple(a % m for a in x)


def mul(x, y):
    coefficients = [0] * 7
    for i, a in enumerate(x):
        for k, b in enumerate(y):
            coefficients[i + k] += a * b
    for exponent in range(6, 3, -1):
        high = coefficients[exponent]
        for offset in range(4):
            coefficients[exponent - 4 + offset] -= high
        coefficients[exponent] = 0
    return tuple(coefficients[:4])


def power(x, exponent, modulus=None):
    result = ONE
    while exponent:
        if exponent & 1:
            result = mul(result, x)
            if modulus is not None:
                result = residue(result, modulus)
        x = mul(x, x)
        if modulus is not None:
            x = residue(x, modulus)
        exponent //= 2
    return result


SIGMA_BASES = {}


def sigma(x, ell=2):
    a = ell % 5
    if a not in SIGMA_BASES:
        SIGMA_BASES[a] = tuple(power(JROOT, a * i) for i in range(4))
    result = ZERO
    for coefficient, basis in zip(x, SIGMA_BASES[a]):
        result = add(result, scale(coefficient, basis))
    return result


def conjugate(x):
    return sigma(x, 4)


def exact_divide(x, divisor, label):
    check(all(a % divisor == 0 for a in x), label)
    return tuple(a // divisor for a in x)


def delta(x, ell=2):
    return exact_divide(sub(sigma(x, ell), power(x, ell)), ell,
                        "delta integrality")


def trace(x):
    return add(x, conjugate(x))


def norm(x):
    return mul(x, conjugate(x))


def polar(x, y):
    return add(mul(x, conjugate(y)), mul(conjugate(x), y))


def read_pair(x):
    return polar(x, ONE), polar(x, UNIT)


def digits(x, ell, length):
    result = []
    for i in range(length):
        result.append(residue(x, ell))
        if i + 1 < length:
            x = delta(x, ell)
    return tuple(result)


def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    total = 0
    for column, coefficient in enumerate(matrix[0]):
        minor = [row[:column] + row[column + 1:] for row in matrix[1:]]
        total += (-1) ** column * coefficient * determinant(minor)
    return total


def real_coordinates(x):
    check(x[1] == 0 and x[2] == x[3], "real subfield coordinates")
    return x[0] - x[2], -x[2]


def audit_a(domain, shifts):
    for ell in (2, 3, 7, 11):
        values = {x: delta(x, ell) for x in domain}
        powers = {x: [power(x, i) for i in range(ell + 1)] for x in domain}
        for x in domain:
            check(residue(sigma(x, ell), ell) == residue(powers[x][ell], ell),
                  "Frobenius congruence")
            check(delta(conjugate(x), ell) == conjugate(values[x]),
                  "delta conjugation")
        for x, y in product(domain, repeat=2):
            correction = ZERO
            for i in range(1, ell):
                coefficient = comb(ell, i)
                check(coefficient % ell == 0, "binomial integrality")
                correction = add(correction, scale(coefficient // ell,
                    mul(powers[x][i], powers[y][ell - i])))
            check(delta(add(x, y), ell) == sub(add(values[x], values[y]), correction),
                  "delta addition")
            target = add(add(mul(powers[x][ell], values[y]),
                             mul(powers[y][ell], values[x])),
                         scale(ell, mul(values[x], values[y])))
            check(delta(mul(x, y), ell) == target, "delta product")
        precision_count = 0
        for x, a, k in product(domain, shifts, (1, 2, 3)):
            modulus = ell ** k
            difference = sub(delta(add(x, scale(modulus, a)), ell), values[x])
            target = scale(ell ** (k - 1), sigma(a, ell))
            check(residue(sub(difference, target), modulus) == ZERO,
                  "precision leading term")
            check(residue(difference, ell ** (k - 1)) == ZERO and
                  residue(difference, modulus) != ZERO, "precision exact valuation")
            precision_count += 1
        print("A prime=%d inputs=%d pairs=%d precision=%d" %
              (ell, len(domain), len(domain) ** 2, precision_count))
    for x in domain:
        check(norm(x) == sub(trace(delta(x)), delta(trace(x))), "norm trace defect")
    phi = neg(add(power(JROOT, 2), power(JROOT, 3)))
    check(delta(JROOT) == ZERO, "delta j")
    check(delta(UNIT) == sub(ONE, UNIT), "delta J")
    check(delta(phi) == neg(phi), "delta phi")
    for integer in range(-16, 17):
        check(delta(scale(integer, ONE)) == scale((integer - integer * integer) // 2, ONE),
              "delta integer")
    print("A norm_trace=81 anchors=3 integers=33 delta_j=%s delta_J=%s delta_phi=%s" %
          (delta(JROOT), delta(UNIT), delta(phi)))


def audit_b(shifts):
    for ell, length in ((2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2)):
        modulus = ell ** length
        images = set()
        count = 0
        for x in product(range(modulus), repeat=4):
            images.add(digits(x, ell, length))
            count += 1
        expected = ell ** (4 * length)
        check(count == expected and len(images) == expected, "Psi complete bijection")
        representative_count = 0
        for x, a in product(product(range(2), repeat=4), shifts):
            check(digits(x, ell, length) == digits(add(x, scale(modulus, a)), ell, length),
                  "Psi representative independence")
            representative_count += 1
        print("B prime=%d length=%d inputs=%d images=%d representative_checks=%d" %
              (ell, length, count, len(images), representative_count))


def audit_c(domain):
    field = list(product(range(2), repeat=4))
    fixed = {x for x in field if residue(conjugate(x), 2) == x}
    check(len(fixed) == 4, "fixed subfield size")
    for a in field:
        check(residue(sigma(sigma(sigma(sigma(a)))), 2) == a, "Frobenius fourth power")
        check(residue(conjugate(a), 2) == power(a, 4, 2), "conjugation Frobenius square")
        check(residue(norm(a), 2) == power(a, 5, 2), "relative norm exponent")
        check(residue(norm(a), 2) in fixed, "relative norm fixed")
        check(residue(polar(a, a), 2) == ZERO, "alternating polar form")
        if a != ZERO:
            check(any(residue(polar(a, b), 2) != ZERO for b in field),
                  "polar nondegeneracy")
    check(residue(sigma(sigma(JROOT)), 2) != JROOT, "Frobenius exact order4")
    tau = {a: power(a, 16, 4) for a in field}
    differing_carry = None
    for a, b in product(field, repeat=2):
        ab = residue(mul(a, b), 2)
        correction = power(ab, 8, 2)
        lhs = residue(add(tau[a], tau[b]), 4)
        rhs = residue(add(tau[residue(add(a, b), 2)], scale(2, tau[correction])), 4)
        check(lhs == rhs, "Teichmuller addition")
        check(residue(polar(a, b), 2) == residue(add(mul(a, power(b, 4, 2)),
                                                       mul(power(a, 4, 2), b)), 2),
              "polar residue formula")
        if correction != ab and differing_carry is None:
            differing_carry = (a, b, ab, correction)
    check(differing_carry is not None, "Witt versus Teichmuller carry witness")
    print("C Teichmuller_pairs=256 convention_witness=%s" % (differing_carry,))
    sums = Counter()
    for a in field:
        b = residue(conjugate(a), 2)
        check(power(residue(mul(a, b), 2), 8, 2) ==
              power(residue(norm(a), 2), 2, 2), "conjugate carry norm square")
        sums[residue(add(tau[a], tau[b]), 4)] += 1
    fibres = sorted(sums.values())
    check(len(sums) == 10 and fibres == [1] * 4 + [2] * 6,
          "conjugate Teichmuller fibres")
    print("C conjugate_sums=%d fibres=%s" % (len(sums), fibres))
    t = add(JROOT, conjugate(JROOT))
    t_squared = mul(t, t)
    for x in domain:
        a = add(scale(x[0] - x[2], ONE), scale(-x[3], t))
        b = add(scale(x[1], ONE), scale(x[2] - x[3], t))
        check(x == add(a, mul(b, JROOT)), "relative integral basis")
        check(read_pair(x) == (add(scale(2, a), mul(t, b)),
                               add(mul(t_squared, a), scale(2, mul(t, b)))),
              "relative two-reference matrix")
    s = add(ONE, scale(2, t))
    check(sub(scale(4, t), power(t, 3)) == s, "relative determinant")
    check(mul(s, s) == scale(5, ONE), "determinant square")
    basis = (ONE, JROOT, power(JROOT, 2), power(JROOT, 3))
    columns = [real_coordinates(read_pair(x)[0]) + real_coordinates(read_pair(x)[1])
               for x in basis]
    matrix = [[columns[column][row] for column in range(4)] for row in range(4)]
    det = determinant(matrix)
    check(abs(det) == 5, "integral index5")
    print("C integral_matrix=%s integral_determinant=%d" % (matrix, det))
    for modulus, expected in ((2, 16), (5, 125)):
        counts = Counter(tuple(residue(y, modulus) for y in read_pair(x))
                         for x in product(range(modulus), repeat=4))
        check(len(counts) == expected, "reference image count")
        check(set(counts.values()) == ({1} if modulus == 2 else {5}),
              "reference fibre count")
        print("C modulus=%d inputs=%d images=%d fibre_sizes=%s" %
              (modulus, modulus ** 4, len(counts), sorted(set(counts.values()))))
    norm_counts = Counter(residue(norm(a), 2) for a in field)
    check(sorted(norm_counts.values()) == [1, 5, 5, 5], "norm residue fibres")
    kernel_witness = (1, 2, 3, -1)
    check(read_pair(kernel_witness) == (ZERO, scale(5, ONE)), "mod5 kernel witness")
    check(residue(kernel_witness, 5) != ZERO, "mod5 kernel nonzero")
    print("C norm_fibres=%s kernel_witness=%s reading=%s" %
          (sorted(norm_counts.values()), kernel_witness, read_pair(kernel_witness)))


def audit_d():
    cocycles = []
    for value in (0, 1):
        c = lambda x, y: value * x * y
        valid = all((c(x, y) + c(x ^ y, z) - c(y, z) - c(x, y ^ z)) % 2 == 0
                    for x, y, z in product(range(2), repeat=3))
        if valid:
            cocycles.append(value)
        def compose(first, second):
            a, x = first
            b, y = second
            return ((a + b + c(x, y)) % 2, x ^ y)
        elements = list(product(range(2), repeat=2))
        for a, b, d in product(elements, repeat=3):
            check(compose(compose(a, b), d) == compose(a, compose(b, d)),
                  "extension associativity")
        orders = []
        for element in elements:
            current = (0, 0)
            order = 0
            for k in range(1, 5):
                current = compose(current, element)
                if current == (0, 0):
                    order = k
                    break
            orders.append(order)
        check(sorted(orders) == ([1, 2, 2, 2] if value == 0 else [1, 2, 4, 4]),
              "extension element orders")
        print("D cocycle=%d element_orders=%s" % (value, sorted(orders)))
    coboundaries = {((value + value) % 2) for value in (0, 1)}
    check(cocycles == [0, 1] and coboundaries == {0}, "cocycle classification")
    integer_checks = 0
    for x, y, a, b in product(range(-8, 9), range(-8, 9), range(-2, 3), range(-2, 3)):
        lhs = (a + b + 2 * x * y - (x + y) ** 2, x + y)
        rhs = (a - x * x + b - y * y, x + y)
        check(lhs == rhs, "integer extension splitting")
        integer_checks += 1
    for b, d in product(range(2), repeat=2):
        check(((b + d) ** 2 - b * b - d * d) % 2 == 0,
              "intrinsic char2 square polarization")
        check((((b + d) ** 2 - b * b - d * d) // 2) % 2 == b * d,
              "integer lift divide reduce")
    vectors = 0
    for length in range(9):
        for bits in product(range(2), repeat=length):
            s = sum(bits)
            quadratic = sum(bits[i] * bits[k] for i in range(length)
                            for k in range(i + 1, length))
            check(((s - s * s) // 2) % 2 == quadratic % 2, "Boolean carry attribution")
            vectors += 1
    small = (ZERO, ONE, JROOT, UNIT)
    for x, y, u, v in product(small, repeat=4):
        first, second = polar(x, y), polar(u, v)
        check(polar(first, second) == scale(2, mul(first, second)), "nested polar collapse")
    for x, y, z in product(small, repeat=3):
        difference = norm(add(add(x, y), z))
        for a, b in ((x, y), (x, z), (y, z)):
            difference = sub(difference, norm(add(a, b)))
        for a in (x, y, z):
            difference = add(difference, norm(a))
        check(difference == ZERO, "third cross effect")
    left = polar(polar(JROOT, JROOT), ONE)
    right = polar(JROOT, polar(JROOT, ONE))
    t = trace(JROOT)
    check(left == scale(4, ONE) and right == mul(t, t) and left != right,
          "polar nonassociativity witness")
    check(delta(ZERO) == ZERO and delta(scale(2, ONE)) == neg(ONE),
          "delta fails residue descent")
    check(delta(delta(scale(2, ONE))) == neg(ONE) and ((2 >> 2) & 1) == 0,
          "iterated delta is not ordinary bit")
    check(delta(JROOT) == ZERO, "stationary delta witness")
    for a in range(1, 5):
        check(residue(sub(power(JROOT, a), ONE), 5) != ZERO,
              "no Frobenius lift at5 generator witness")
    ordinary = (1 + 1) // 3
    witt = (-((1 + 1) ** 3 - 1 - 1) // 3) % 3
    check(ordinary == 0 and witt == 1, "ordinary versus Witt ternary carry")
    first = delta(delta(scale(2, ONE), 3), 2)
    second = delta(delta(scale(2, ONE), 2), 3)
    check(first == scale(-3, ONE) and second == ZERO, "delta prime noncommutation")
    print("D split_integer_checks=%d binary_vectors=%d nested=256 third_effect=64" %
          (integer_checks, vectors))
    print("D B_nonassociative=%s versus %s" % (left, right))
    print("D no_residue_delta=%s versus %s iterated_delta2_of2=%s ordinary_bit2=%d" %
          (delta(ZERO), delta(scale(2, ONE)), delta(delta(scale(2, ONE))),
           ((2 >> 2) & 1)))
    print("D stationary_delta_j=%s cocycles=%s coboundaries=%s intrinsic_char2=0 lifted_divided_cross_at11=1" %
          (delta(JROOT), cocycles, sorted(coboundaries)))
    print("D prime5_obstructions=4 ternary_carry=(0,1) delta23=%s delta32=%s" %
          (first, second))


def main():
    domain = list(product((-1, 0, 1), repeat=4))
    basis = [tuple(int(i == k) for i in range(4)) for k in range(4)]
    shifts = tuple(basis + [neg(x) for x in basis] + [add(ONE, JROOT)])
    print("C-J-FROBENIUS-TRANSFER-N primary exact audit")
    audit_a(domain, shifts)
    audit_b(shifts)
    audit_c(domain)
    audit_d()
    for example in EXAMPLES:
        print("FAIL " + example)
    print("failures=%d" % FAILURES)
    print("PASS" if FAILURES == 0 else "SCIENTIFIC-COMPARISON-FAILED")
    return 0 if FAILURES == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
