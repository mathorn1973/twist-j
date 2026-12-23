#!/usr/bin/env python3
"""Independent, UNRUN exact audit of frozen PREREG.md.

NON-CANONICAL / NO AUTHORITY. This program uses five cyclic coefficients,
then quotients by the all-ones relation. It does not import or read the
primary implementation, source files, or any external scientific data.

Publication and readback gates in PREPARATION.md must precede execution.
Author: A. M. Thorn / Codex-Relation-Transfer-20261129/breaker.
"""

from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from math import comb
import sys


class UndefinedDelta(Exception):
    """A frozen integrality condition failed; no rounded value is used."""


class Audit:
    def __init__(self):
        self.checked = Counter()
        self.failed = Counter()
        self.examples = {}
        self.errors = Counter()
        self.error_examples = {}
        self.integrality = Counter()

    def check(self, name, condition, witness=None):
        self.checked[name] += 1
        if condition:
            return
        self.failed[name] += 1
        examples = self.examples.setdefault(name, [])
        if len(examples) < 3:
            examples.append(witness)

    def error(self, name, exc, arguments):
        self.errors[name] += 1
        examples = self.error_examples.setdefault(name, [])
        if len(examples) < 3:
            bounded_arguments = tuple(
                ("dictionary_entries", len(argument)) if isinstance(argument, dict) else argument
                for argument in arguments)
            examples.append((type(exc).__name__, str(exc), bounded_arguments))

    def call(self, name, function, *arguments):
        try:
            return function(*arguments)
        except UndefinedDelta as exc:
            # The failed integrality check has already been recorded. The
            # current case cannot be evaluated, but subsequent cases run.
            self.error(name + ".undefined", exc, arguments)
        except Exception as exc:
            # A program defect is STOP, never a mathematical counterexample.
            self.error(name + ".exception", exc, arguments)
        return None


AUDIT = Audit()


def emit(*parts):
    text = " ".join(str(part) for part in parts)
    print(text.encode("ascii", "backslashreplace").decode("ascii"))


def normalise(coefficients):
    """Z[C5]/(1+j+j^2+j^3+j^4), using cyclic length-five vectors."""
    values = tuple(coefficients)
    if len(values) != 5:
        raise ValueError("five cyclic coefficients required")
    offset = values[4]
    return tuple(value - offset for value in values)


def from_four(coefficients):
    values = tuple(coefficients)
    if len(values) != 4:
        raise ValueError("four external coefficients required")
    return values + (0,)


ZERO = (0, 0, 0, 0, 0)
ONE = (1, 0, 0, 0, 0)
ROOT = (0, 1, 0, 0, 0)


def integer(value):
    return (value, 0, 0, 0, 0)


def add(left, right):
    return normalise(left[i] + right[i] for i in range(5))


def negate(value):
    return tuple(-coefficient for coefficient in value)


def subtract(left, right):
    return add(left, negate(right))


def scale(value, multiplier):
    return tuple(multiplier * coefficient for coefficient in value)


def multiply(left, right):
    cyclic = [0] * 5
    for i in range(5):
        for k in range(5):
            cyclic[(i + k) % 5] += left[i] * right[k]
    return normalise(cyclic)


def residue(value, modulus):
    return normalise(coefficient % modulus for coefficient in value)


def power(value, exponent, modulus=None):
    if exponent < 0:
        raise ValueError("nonnegative exponent required")
    answer = ONE
    factor = value if modulus is None else residue(value, modulus)
    while exponent:
        if exponent & 1:
            answer = multiply(answer, factor)
            if modulus is not None:
                answer = residue(answer, modulus)
        exponent //= 2
        if exponent:
            factor = multiply(factor, factor)
            if modulus is not None:
                factor = residue(factor, modulus)
    return answer if modulus is None else residue(answer, modulus)


def automorphism(value, exponent):
    cyclic = [0] * 5
    for i, coefficient in enumerate(value):
        cyclic[(exponent * i) % 5] += coefficient
    return normalise(cyclic)


def conjugate(value):
    return automorphism(value, 4)


def trace(value):
    return add(value, conjugate(value))


def norm(value):
    return multiply(value, conjugate(value))


def relation(left, right):
    return add(multiply(left, conjugate(right)),
               multiply(conjugate(left), right))


def divisible(value, divisor):
    return all(coefficient % divisor == 0 for coefficient in value)


@lru_cache(maxsize=None)
def delta(prime, value):
    numerator = subtract(automorphism(value, prime), power(value, prime))
    is_integral = divisible(numerator, prime)
    AUDIT.integrality[prime] += 1
    AUDIT.check("integrality.l" + str(prime), is_integral,
                (value[:4], numerator[:4]))
    if not is_integral:
        raise UndefinedDelta("delta numerator is not divisible by " + str(prime))
    return normalise(coefficient // prime for coefficient in numerator)


def mixed(prime, left, right, left_powers=None, right_powers=None):
    answer = ZERO
    for i in range(1, prime):
        binomial = comb(prime, i)
        if binomial % prime:
            raise ArithmeticError("nonintegral frozen binomial coefficient")
        lp = power(left, i) if left_powers is None else left_powers[i]
        rp = power(right, prime - i) if right_powers is None else right_powers[prime - i]
        answer = add(answer, scale(multiply(lp, rp), binomial // prime))
    return answer


J = add(ONE, power(ROOT, 2))
PHI = negate(add(power(ROOT, 2), power(ROOT, 3)))
T = add(ROOT, power(ROOT, 4))
BASE = tuple(power(ROOT, i) for i in range(4))
SHIFTS = tuple(value for basis in BASE for value in (basis, negate(basis))) + (add(ONE, ROOT),)
SMALL = tuple(from_four(v) for v in product((-1, 0, 1), repeat=4))
BINARY = tuple(from_four(v) for v in product((0, 1), repeat=4))
FOUR = (ZERO, ONE, ROOT, J)


def check_frobenius(prime, value, label):
    difference = subtract(automorphism(value, prime), power(value, prime))
    AUDIT.check(label, divisible(difference, prime), (prime, value[:4]))


def a_single(prime, value):
    got = delta(prime, value)
    AUDIT.check("A.conjugation.l" + str(prime),
                delta(prime, conjugate(value)) == conjugate(got), value[:4])


def a_pair(prime, left, right, powers):
    sum_value = add(left, right)
    product_value = multiply(left, right)
    dl = delta(prime, left)
    dr = delta(prime, right)
    sum_expected = subtract(add(dl, dr),
                            mixed(prime, left, right, powers[left], powers[right]))
    product_expected = add(
        add(multiply(powers[left][prime], dr),
            multiply(powers[right][prime], dl)),
        scale(multiply(dl, dr), prime))
    AUDIT.check("A.addition.l" + str(prime),
                delta(prime, sum_value) == sum_expected, (left[:4], right[:4]))
    AUDIT.check("A.product.l" + str(prime),
                delta(prime, product_value) == product_expected, (left[:4], right[:4]))
    for argument in (left, right, sum_value, product_value):
        check_frobenius(prime, argument, "A.frobenius.l" + str(prime))


def a_precision(prime, value, shift, height):
    upper = prime ** height
    lower = prime ** (height - 1)
    difference = subtract(delta(prime, add(value, scale(shift, upper))),
                          delta(prime, value))
    predicted = scale(automorphism(shift, prime), lower)
    witness = (prime, height, value[:4], shift[:4], difference[:4])
    AUDIT.check("A.precision_congruence.l" + str(prime),
                divisible(subtract(difference, predicted), upper), witness)
    AUDIT.check("A.precision_exact_valuation.l" + str(prime),
                divisible(difference, lower) and not divisible(difference, upper), witness)


def a_norm(value):
    got = subtract(trace(delta(2, value)), delta(2, trace(value)))
    AUDIT.check("A.norm_trace", got == norm(value), value[:4])


def a_anchor(value, expected, label):
    got = delta(2, value)
    AUDIT.check("A.anchor." + label, got == expected, (value[:4], got[:4]))
    emit("A_ANCHOR", label, "input", value[:4], "delta2", got[:4])


def a_integer(value):
    AUDIT.check("A.integer", delta(2, integer(value)) == integer((value - value * value) // 2), value)


def run_a():
    for prime in (2, 3, 7, 11):
        delta.cache_clear()
        powers = {}
        for value in SMALL:
            table = [ONE]
            for unused in range(prime):
                table.append(multiply(table[-1], value))
            powers[value] = table
            AUDIT.call("A.single", a_single, prime, value)
        for left in SMALL:
            for right in SMALL:
                AUDIT.call("A.pair", a_pair, prime, left, right, powers)
        for shift in SHIFTS:
            AUDIT.check("A.shift_nonzero.l" + str(prime), residue(shift, prime) != ZERO, shift[:4])
        for value in SMALL:
            for shift in SHIFTS:
                for height in (1, 2, 3):
                    AUDIT.call("A.precision", a_precision, prime, value, shift, height)
        emit("A_DOMAIN", "l", prime, "single_inputs", len(SMALL),
             "ordered_pairs", len(SMALL) ** 2, "precision_cases", len(SMALL) * len(SHIFTS) * 3)
    for value in SMALL:
        AUDIT.call("A.norm", a_norm, value)
    for value, expected, label in ((ROOT, ZERO, "j"),
                                   (J, subtract(ONE, J), "J"),
                                   (PHI, negate(PHI), "phi")):
        AUDIT.call("A.anchor", a_anchor, value, expected, label)
    for value in range(-16, 17):
        AUDIT.call("A.integer", a_integer, value)
    emit("A_EXTRA_DOMAIN", "norm_inputs", len(SMALL), "anchors", 3, "integers", 33)


def psi(prime, length, value):
    result = []
    current = value
    for level in range(length):
        result.append(residue(current, prime)[:4])
        if level + 1 != length:
            current = delta(prime, current)
    return tuple(result)


def b_lift(prime, length, value, shift):
    other = add(value, scale(shift, prime ** length))
    AUDIT.check("B.lift.l" + str(prime) + ".n" + str(length),
                psi(prime, length, value) == psi(prime, length, other),
                (value[:4], shift[:4]))


def run_b():
    for prime, length in ((2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2)):
        delta.cache_clear()
        modulus = prime ** length
        expected = prime ** (4 * length)
        seen = {}
        enumerated = 0
        collisions = 0
        evaluated = 0
        label = "B.l" + str(prime) + ".n" + str(length)
        for coefficients in product(range(modulus), repeat=4):
            enumerated += 1
            value = from_four(coefficients)
            key = AUDIT.call(label + ".evaluation", psi, prime, length, value)
            if key is None:
                continue
            evaluated += 1
            valid_range = len(key) == length and all(
                0 <= coefficient < prime for coordinate in key for coefficient in coordinate)
            AUDIT.check(label + ".range_membership", valid_range, (coefficients, key))
            if key in seen:
                collisions += 1
                AUDIT.check(label + ".collision", False, (seen[key], coefficients, key))
            else:
                seen[key] = coefficients
        AUDIT.check(label + ".domain_cardinality", enumerated == expected, enumerated)
        AUDIT.check(label + ".evaluated_cardinality", evaluated == expected, evaluated)
        AUDIT.check(label + ".no_collisions", collisions == 0, collisions)
        AUDIT.check(label + ".image_cardinality", len(seen) == expected, len(seen))
        emit("B_MAP", "l", prime, "n", length, "domain", enumerated,
             "evaluated", evaluated, "image", len(seen), "collisions", collisions)
        for value in BINARY:
            for shift in SHIFTS:
                AUDIT.call(label + ".lift", b_lift, prime, length, value, shift)
        emit("B_LIFT_DOMAIN", "l", prime, "n", length, "cases", len(BINARY) * len(SHIFTS))


def reading(value):
    return relation(value, ONE), relation(value, J)


def fixed_coordinates(value):
    """Coordinates in (1,t), t=-1-j^2-j^3, after cyclic normalisation."""
    if value[1] != 0 or value[2] != value[3] or value[4] != 0:
        raise ArithmeticError("reading is not in the declared fixed integral subring")
    b = -value[2]
    a = value[0] + b
    return a, b


def determinant_by_permutations(matrix):
    size = len(matrix)
    answer = 0
    for permutation in permutations(range(size)):
        inversions = sum(permutation[i] > permutation[k]
                         for i in range(size) for k in range(i + 1, size))
        term = 1
        for row in range(size):
            term *= matrix[row][permutation[row]]
        answer += -term if inversions % 2 else term
    return answer


def c_matrix():
    r_one = reading(ONE)
    r_root = reading(ROOT)
    AUDIT.check("C.relative_matrix", r_one == (integer(2), power(T, 2))
                and r_root == (T, scale(T, 2)), (r_one, r_root))
    relative_determinant = subtract(scale(T, 4), power(T, 3))
    AUDIT.check("C.relative_determinant", relative_determinant == add(ONE, scale(T, 2)),
                relative_determinant[:4])
    AUDIT.check("C.relative_determinant_square", power(relative_determinant, 2) == integer(5),
                power(relative_determinant, 2)[:4])
    columns = []
    for basis in BASE:
        first, second = reading(basis)
        columns.append(fixed_coordinates(first) + fixed_coordinates(second))
    matrix = tuple(tuple(columns[column][row] for column in range(4)) for row in range(4))
    determinant = determinant_by_permutations(matrix)
    AUDIT.check("C.integral_determinant", abs(determinant) == 5, (matrix, determinant))
    emit("C_RELATIVE_MATRIX", "entries", ((integer(2)[:4], T[:4]),
                                         (power(T, 2)[:4], scale(T, 2)[:4])),
         "det", relative_determinant[:4])
    emit("C_INTEGRAL_MATRIX", "domain_basis", "1,j,j2,j3",
         "range_basis", "first(1,t),second(1,t)", "matrix", matrix, "det", determinant)


def run_c():
    fixed = {value for value in BINARY if residue(conjugate(value), 2) == value}
    AUDIT.check("C.fixed_field_size", len(fixed) == 4, tuple(sorted(fixed)))
    period_histogram = Counter()
    norm_fibres = Counter()
    for value in BINARY:
        frobenius = power(value, 2, 2)
        frobenius2 = power(frobenius, 2, 2)
        frobenius4 = power(power(frobenius2, 2, 2), 2, 2)
        AUDIT.check("C.frobenius_fourth", frobenius4 == value, value[:4])
        AUDIT.check("C.conjugation_frobenius_square", residue(conjugate(value), 2) == frobenius2, value[:4])
        period = 1 if frobenius == value else (2 if frobenius2 == value else 4)
        period_histogram[period] += 1
        hv = residue(norm(value), 2)
        AUDIT.check("C.norm_power", hv == power(value, 5, 2), value[:4])
        AUDIT.check("C.norm_fixed", hv in fixed, (value[:4], hv[:4]))
        AUDIT.check("C.alternating", residue(relation(value, value), 2) == ZERO, value[:4])
        norm_fibres[hv] += 1
    AUDIT.check("C.frobenius_exact_order", period_histogram[4] > 0, dict(period_histogram))
    emit("C_FROBENIUS", "inputs", len(BINARY), "element_periods", sorted(period_histogram.items()),
         "fixed_field", len(fixed))

    teich = {value: power(value, 16, 4) for value in BINARY}
    annihilator = []
    different_digit = None
    for left in BINARY:
        all_zero = True
        for right in BINARY:
            got_b = residue(relation(left, right), 2)
            expected_b = residue(add(multiply(left, power(right, 4, 2)),
                                    multiply(power(left, 4, 2), right)), 2)
            AUDIT.check("C.bilinear_formula", got_b == expected_b, (left[:4], right[:4]))
            all_zero = all_zero and got_b == ZERO
            ab = residue(multiply(left, right), 2)
            digit = power(ab, 8, 2)
            if digit != ab and different_digit is None:
                different_digit = (left[:4], right[:4], ab[:4], digit[:4])
            total = residue(add(teich[left], teich[right]), 4)
            decoded = residue(add(teich[residue(add(left, right), 2)], scale(teich[digit], 2)), 4)
            AUDIT.check("C.teich_addition", total == decoded,
                        (left[:4], right[:4], total[:4], decoded[:4]))
        if all_zero:
            annihilator.append(left)
    AUDIT.check("C.nondegenerate", annihilator == [ZERO], tuple(annihilator))
    AUDIT.check("C.teich_witt_difference", different_digit is not None, different_digit)
    emit("C_PAIR_DOMAIN", "ordered_pairs", len(BINARY) ** 2, "annihilator", tuple(x[:4] for x in annihilator))
    emit("C_DIGIT_DIFFERENCE", "a,b,standard_ab,literal_sqrt_ab", different_digit)

    trace_fibres = Counter()
    for value in BINARY:
        cv = residue(conjugate(value), 2)
        digit = power(residue(multiply(value, cv), 2), 8, 2)
        expected = power(residue(norm(value), 2), 2, 2)
        AUDIT.check("C.conjugate_digit", digit == expected, (value[:4], digit[:4], expected[:4]))
        trace_fibres[residue(add(teich[value], teich[cv]), 4)] += 1
    trace_sizes = Counter(trace_fibres.values())
    AUDIT.check("C.teich_trace_image", len(trace_fibres) == 10, len(trace_fibres))
    AUDIT.check("C.teich_trace_fibres", trace_sizes == Counter({1: 4, 2: 6}), dict(trace_sizes))
    emit("C_TEICH_TRACE", "domain", len(BINARY), "image", len(trace_fibres),
         "fibre_size_counts", sorted(trace_sizes.items()))

    AUDIT.call("C.matrix", c_matrix)
    for modulus in (2, 5):
        fibres = Counter()
        count = 0
        for coefficients in product(range(modulus), repeat=4):
            count += 1
            first, second = reading(from_four(coefficients))
            key = residue(first, modulus), residue(second, modulus)
            fibres[key] += 1
        expected_image = 16 if modulus == 2 else 125
        expected_fibres = Counter({1: 16}) if modulus == 2 else Counter({5: 125})
        actual_sizes = Counter(fibres.values())
        AUDIT.check("C.reading_image.mod" + str(modulus), len(fibres) == expected_image, len(fibres))
        AUDIT.check("C.reading_fibres.mod" + str(modulus), actual_sizes == expected_fibres, dict(actual_sizes))
        emit("C_READING", "mod", modulus, "domain", count, "image", len(fibres),
             "fibre_size_counts", sorted(actual_sizes.items()))
    AUDIT.check("C.norm_image_mod2", len(norm_fibres) == 4, len(norm_fibres))
    AUDIT.check("C.norm_fibres_mod2", sorted(norm_fibres.values()) == [1, 5, 5, 5],
                sorted(norm_fibres.values()))
    emit("C_NORM_MOD2", "domain", len(BINARY), "image", len(norm_fibres),
         "fibre_sizes", sorted(norm_fibres.values()))
    kernel = from_four((1, 2, 3, -1))
    kernel_reading = reading(kernel)
    AUDIT.check("C.kernel_witness", residue(kernel, 5) != ZERO
                and kernel_reading == (ZERO, integer(5)), kernel_reading)
    emit("C_KERNEL", "x", kernel[:4], "exact_reading", tuple(v[:4] for v in kernel_reading))


def group_operation(left, right, carry):
    a, b = left
    c, d = right
    return ((a + c + carry * b * d) % 2, (b + d) % 2)


def run_d1():
    bits = (0, 1)
    cocycles = []
    elements = tuple(product(bits, repeat=2))
    for carry in bits:
        is_cocycle = True
        for b, d, e in product(bits, repeat=3):
            left = (carry * b * d + carry * ((b + d) % 2) * e) % 2
            right = (carry * d * e + carry * b * ((d + e) % 2)) % 2
            equal = left == right
            is_cocycle = is_cocycle and equal
            AUDIT.check("D1.cocycle", equal, (carry, b, d, e))
        if is_cocycle:
            cocycles.append(carry)
        for x, y, z in product(elements, repeat=3):
            AUDIT.check("D1.associativity",
                        group_operation(group_operation(x, y, carry), z, carry)
                        == group_operation(x, group_operation(y, z, carry), carry),
                        (carry, x, y, z))
        orders = []
        for element in elements:
            current = (0, 0)
            found = None
            for exponent in range(1, 9):
                current = group_operation(current, element, carry)
                if current == (0, 0) and found is None:
                    found = exponent
            orders.append(found)
        expected = [1, 2, 2, 2] if carry == 0 else [1, 4, 2, 4]
        AUDIT.check("D1.element_orders", orders == expected, (carry, orders))
        emit("D1_GROUP", "carry", carry, "elements", elements, "orders", tuple(orders))
    coboundaries = set()
    for h1 in bits:
        h = (0, h1)
        table = tuple((h[b] + h[d] - h[(b + d) % 2]) % 2 for b, d in elements)
        coboundaries.add(table)
    AUDIT.check("D1.cocycle_count", len(cocycles) == 2, cocycles)
    AUDIT.check("D1.coboundaries", coboundaries == {(0, 0, 0, 0)}, tuple(sorted(coboundaries)))
    emit("D1_COUNTS", "normalized_functions", 2, "cocycles", len(cocycles),
         "normalized_one_cochains", 2, "coboundary_tables", tuple(sorted(coboundaries)))


def run_d2():
    cases = 0
    for x, y, a, b in product(range(-8, 9), range(-8, 9), range(-2, 3), range(-2, 3)):
        cases += 1
        left = (a + b + 2 * x * y - (x + y) ** 2, x + y)
        right = ((a - x * x) + (b - y * y), x + y)
        AUDIT.check("D2.straightening", left == right, (x, y, a, b))
    table = []
    for b, d in product((0, 1), repeat=2):
        intrinsic = (((b + d) % 2) ** 2 - b * b - d * d) % 2
        lifted = (((b + d) ** 2 - b * b - d * d) // 2) % 2
        AUDIT.check("D2.intrinsic_polarization", intrinsic == 0, (b, d, intrinsic))
        AUDIT.check("D2.lifted_carry", lifted == b * d, (b, d, lifted))
        table.append((b, d, intrinsic, lifted))
    emit("D2_STRAIGHTENING", "cases", cases)
    emit("D2_POLARIZATION", "b,d,intrinsic,lifted", tuple(table))


def d3_vector(bits):
    total = sum(bits)
    pairs = sum(bits[i] * bits[k] for i in range(len(bits)) for k in range(i + 1, len(bits)))
    got = residue(delta(2, integer(total)), 2)
    AUDIT.check("D3.carry_parity", got == integer(pairs % 2), bits)


def run_d3():
    sizes = []
    for length in range(9):
        count = 0
        for bits in product((0, 1), repeat=length):
            count += 1
            AUDIT.call("D3.vector", d3_vector, bits)
        sizes.append((length, count))
    emit("D3_DOMAIN", tuple(sizes), "total", sum(count for length, count in sizes))


def run_d4():
    nested_cases = 0
    for x, y, u, v in product(FOUR, repeat=4):
        nested_cases += 1
        first = relation(x, y)
        second = relation(u, v)
        AUDIT.check("D4.nested_B", relation(first, second) == scale(multiply(first, second), 2),
                    (x[:4], y[:4], u[:4], v[:4]))
    left = relation(relation(ROOT, ROOT), ONE)
    right = relation(ROOT, relation(ROOT, ONE))
    AUDIT.check("D4.nonassociativity", left == integer(4) and right == power(T, 2) and left != right,
                (left[:4], right[:4]))
    third_cases = 0
    for x, y, z in product(FOUR, repeat=3):
        third_cases += 1
        cross = subtract(norm(add(add(x, y), z)), norm(add(x, y)))
        cross = subtract(cross, norm(add(x, z)))
        cross = subtract(cross, norm(add(y, z)))
        cross = add(cross, add(add(norm(x), norm(y)), norm(z)))
        cross = subtract(cross, norm(ZERO))
        AUDIT.check("D4.third_cross_effect", cross == ZERO, (x[:4], y[:4], z[:4], cross[:4]))
    emit("D4_DOMAIN", "nested_B", nested_cases, "third_cross_effect", third_cases)
    emit("D4_NONASSOCIATIVITY", "left", left[:4], "right", right[:4])


def run_d5():
    zero_delta = delta(2, ZERO)
    two_delta = delta(2, integer(2))
    twice_delta = delta(2, two_delta)
    AUDIT.check("D5.no_descent", zero_delta == ZERO and two_delta == integer(-1)
                and residue(ZERO, 2) == residue(integer(2), 2)
                and residue(zero_delta, 2) != residue(two_delta, 2),
                (zero_delta[:4], two_delta[:4]))
    AUDIT.check("D5.not_ordinary_digit", twice_delta == integer(-1)
                and residue(twice_delta, 2) == ONE and (2 // 4) % 2 == 0,
                twice_delta[:4])
    AUDIT.check("D5.root_stops", delta(2, ROOT) == ZERO, delta(2, ROOT)[:4])
    emit("D5_WITNESSES", "delta2(0)", zero_delta[:4], "delta2(2)", two_delta[:4],
         "delta2^2(2)", twice_delta[:4], "ordinary_third_digit(2)", (2 // 4) % 2,
         "delta2(j)", delta(2, ROOT)[:4])


def run_d6():
    for exponent in (1, 2, 3, 4):
        difference = subtract(power(ROOT, exponent), ONE)
        AUDIT.check("D6.no_frobenius5_lift", not divisible(difference, 5), (exponent, difference[:4]))
        emit("D6_WITNESS", "a", exponent, "j^a-1", difference[:4], "mod5", residue(difference, 5)[:4])


def run_d7():
    ordinary = (1 + 1) // 3
    witt = residue(negate(mixed(3, ONE, ONE)), 3)
    AUDIT.check("D7.different_carries", ordinary == 0 and witt == ONE, (ordinary, witt[:4]))
    emit("D7_CARRIES", "ordinary", ordinary, "standard_witt", witt[:4])


def run_d8():
    first = delta(2, delta(3, integer(2)))
    second = delta(3, delta(2, integer(2)))
    AUDIT.check("D8.noncommuting_delta", first == integer(-3) and second == ZERO, (first[:4], second[:4]))
    emit("D8_NONCOMMUTATION", "delta2_delta3(2)", first[:4], "delta3_delta2(2)", second[:4])


def finish():
    emit("INTEGRAL_NUMERATOR_COUNTS", tuple(sorted(AUDIT.integrality.items())))
    for name in sorted(AUDIT.checked):
        emit("CHECK", name, "count", AUDIT.checked[name], "violations", AUDIT.failed[name])
    for name in sorted(AUDIT.examples):
        emit("VIOLATION_EXAMPLES", name, tuple(AUDIT.examples[name]))
    for name in sorted(AUDIT.errors):
        emit("STOP_CASES", name, "count", AUDIT.errors[name], "examples", tuple(AUDIT.error_examples[name]))
    violations = sum(AUDIT.failed.values())
    errors = sum(AUDIT.errors.values())
    if errors:
        emit("STOP", "violations", violations, "unevaluable_or_program_error_cases", errors)
        return 2
    if violations:
        emit("FAIL", "violations", violations)
        return 1
    emit("PASS", "all_frozen_finite_comparisons", "single_implementation_only")
    return 0


def main():
    emit("C-J-FROBENIUS-TRANSFER-N", "breaker", "NON-CANONICAL", "NO-AUTHORITY")
    emit("ARITHMETIC", "five-cyclic-coefficients-quotient-all-ones", "integers-only")
    run_a()
    run_b()
    run_c()
    run_d1()
    run_d2()
    run_d3()
    run_d4()
    for name, function in (("D5", run_d5), ("D6", run_d6), ("D7", run_d7), ("D8", run_d8)):
        AUDIT.call(name, function)
    return finish()


if __name__ == "__main__":
    sys.exit(main())
