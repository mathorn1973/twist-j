#!/usr/bin/env python3
"""Exact local audit for the prospective C-2I-PHASE-ACTIONS-1 preregistration."""

from collections import Counter
from itertools import product
from math import gcd


def require(condition, label):
    if not condition:
        raise SystemExit(f"FAIL {label}")


def group_power(value, exponent, multiply, identity):
    result = identity
    for _ in range(exponent):
        result = multiply(result, value)
    return result


def group_order(value, multiply, identity, limit):
    current = value
    for exponent in range(1, limit + 1):
        if current == identity:
            return exponent
        current = multiply(current, value)
    raise SystemExit(f"FAIL no order at most {limit} for {value}")


def generate(generators, multiply, identity, limit):
    known = {identity}
    pending = [identity]
    while pending:
        current = pending.pop()
        for generator in generators:
            result = multiply(current, generator)
            if result not in known:
                known.add(result)
                pending.append(result)
                require(len(known) <= limit, "closure exceeded the declared bound")
    return known


def count_text(counter):
    return " ".join(f"{key}:{value}" for key, value in sorted(counter.items()))


# Cyclotomic integers use the integral basis 1, j, j^2, j^3.
ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
J_ROOT = (0, 1, 0, 0)


def c_add(left, right):
    return tuple(a + b for a, b in zip(left, right))


def c_neg(value):
    return tuple(-entry for entry in value)


def c_mul(left, right):
    cyclic = [0] * 5
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            cyclic[(i + j) % 5] += a * b
    return tuple(coefficient - cyclic[4] for coefficient in cyclic[:4])


def c_power(value, exponent):
    return group_power(value, exponent, c_mul, ONE)


def c_matrix_multiply(left, right):
    a, b, c, d = left
    e, f, g, h = right
    return (
        c_add(c_mul(a, e), c_mul(b, g)),
        c_add(c_mul(a, f), c_mul(b, h)),
        c_add(c_mul(c, e), c_mul(d, g)),
        c_add(c_mul(c, f), c_mul(d, h)),
    )


def c_det(matrix):
    a, b, c, d = matrix
    return c_add(c_mul(a, d), c_neg(c_mul(b, c)))


def c_diagonal(first, second):
    return first, ZERO, ZERO, second


def reduce_matrix(matrix):
    return tuple(sum(entry) % 5 for entry in matrix)


def check_cyclotomic():
    identity = c_diagonal(ONE, ONE)
    j = J_ROOT
    j_inverse = c_power(j, 4)
    s = ZERO, c_neg(ONE), ONE, ZERO
    t = j, ONE, ZERO, j_inverse
    delta = c_add(j, c_neg(j_inverse))
    eigenbasis = delta, c_neg(ONE), ZERO, delta
    diagonal = c_diagonal(j, j_inverse)
    require(c_det(eigenbasis) != ZERO, "invertible marked eigenbasis")
    require(c_matrix_multiply(t, eigenbasis) == c_matrix_multiply(eigenbasis, diagonal),
            "marked conjugacy")
    require(c_det(c_diagonal(j, j)) == c_power(j, 2) != ONE, "scalar determinant")
    require(c_det(diagonal) == ONE, "determinant-one phase pair")

    signs = (1, -1, -1, 1)
    marked = []
    phases = []
    phi_values = []
    for exponent, sign in enumerate(signs, start=1):
        j_a = c_power(j, exponent)
        big_j = c_add(ONE, c_power(j_a, 2))
        phi = c_neg(c_add(c_power(j_a, 2), c_power(j_a, 3)))
        phi_values.append(phi)
        require(c_mul(big_j, phi) == j_a, "J phi = j in each embedding")
        require(c_power(phi, 2) == c_add(phi, ONE), "golden equation in each embedding")
        require(phi != ONE and phi != c_neg(ONE), "nonunit absolute value of phi")
        require(c_power(big_j, 5) != ONE, "raw J has no fifth return")

        element = group_power(t, exponent, c_matrix_multiply, identity)
        factor = j_a
        if sign == -1:
            element = tuple(c_neg(entry) for entry in element)
            factor = c_neg(factor)
        require(element[0] == factor and element[2] == ZERO, "first marked eigenline")
        phases.append(group_order(factor, c_mul, ONE, 10))
        marked.append(group_order(element, c_matrix_multiply, identity, 10))
    require(phi_values[0] == phi_values[3] and phi_values[1] == phi_values[2],
            "real conjugate pairs")
    require(phi_values[0] != phi_values[1] and c_add(phi_values[0], phi_values[1]) == ONE,
            "two distinct real roots in the marked pairs")
    require(phases == marked == [5, 10, 10, 5], "marked phase orders")

    big_j = c_add(ONE, c_power(j, 2))
    reciprocal = c_diagonal(big_j, phi_values[0])
    require(c_det(reciprocal) == j and c_power(c_det(reciprocal), 5) == ONE,
            "reciprocal area multiplier and fifth return")
    require(reduce_matrix(reciprocal) == (2, 0, 0, 3), "reciprocal ramified reduction")
    spin_step = tuple(c_neg(entry) for entry in group_power(t, 3, c_matrix_multiply, identity))
    require(c_matrix_multiply(spin_step, spin_step) == t, "coherent pentagonal lift squares to T")
    require(group_order(spin_step, c_matrix_multiply, identity, 10) == 10,
            "coherent pentagonal lift order")
    print("F1 PASS: marked phase orders 5 10 10 5; area multiplier j; spin square T")
    return s, t, identity


I5 = (1, 0, 0, 1)
NEG_I5 = (4, 0, 0, 4)


def f_mul(left, right):
    a, b, c, d = left
    e, f, g, h = right
    return (
        (a * e + b * g) % 5,
        (a * f + b * h) % 5,
        (c * e + d * g) % 5,
        (c * f + d * h) % 5,
    )


def f_inv(matrix):
    a, b, c, d = matrix
    return d, (-b) % 5, (-c) % 5, a


def f_commutator(left, right):
    # Compute xy(yx)^-1 directly.
    return f_mul(f_mul(left, right), f_inv(f_mul(right, left)))


def project(matrix):
    return min(matrix, tuple((-entry) % 5 for entry in matrix))


def q_mul(left, right):
    return project(f_mul(left, right))


def cyclic_subgroups(group, orders, n):
    return {
        frozenset(group_power(g, k, f_mul, I5) for k in range(n))
        for g in group if orders[g] == n
    }


def conjugate(by, element):
    return f_mul(f_mul(by, element), f_inv(by))


def check_subgroup_controls(group, orders):
    controls = []
    for n in (1, 2, 3, 4, 5, 6, 10):
        generator = min(g for g in group if orders[g] == n)
        cyclic = generate((generator,), f_mul, I5, 120)
        require(len(cyclic) == n, f"cyclic control order {n}")
        expected = Counter(n // gcd(n, k) for k in range(n))
        controls.append((f"C{n}", cyclic, {I5}, expected))

    order_four = sorted(g for g in group if orders[g] == 4)
    pair = next(((u, v) for u, v in product(order_four, repeat=2)
                 if v not in (u, f_inv(u)) and conjugate(v, u) == f_inv(u)), None)
    require(pair is not None, "no pair satisfies the Q8 conjugation presentation")
    u, v = pair
    require(f_mul(u, u) == f_mul(v, v) == NEG_I5, "Q8 central square presentation")
    quaternion = generate((u, v), f_mul, I5, 120)
    require(len(quaternion) == 8, "Q8 order")
    order_four_groups = cyclic_subgroups(quaternion, orders, 4)
    require(len(order_four_groups) == 3, "Q8 cyclic subgroups")
    controls.append(("Q8", quaternion, {I5, NEG_I5}, Counter({1: 1, 2: 3})))

    for a in sorted(g for g in group if orders[g] == 3):
        images = {subgroup: frozenset(conjugate(a, g) for g in subgroup) for subgroup in order_four_groups}
        if set(images.values()) == order_four_groups and all(left != right for left, right in images.items()):
            break
    else:
        raise SystemExit("FAIL no C3 cyclically permutes the Q8 order-four groups")
    require({conjugate(a, g) for g in quaternion} == quaternion, "binary tetrahedral split presentation")
    tetrahedral = generate((u, v, a), f_mul, I5, 120)
    require(len(tetrahedral) == 24, "binary tetrahedral order")
    controls.append(("2T", tetrahedral, quaternion, Counter({1: 1, 3: 2})))
    controls.append(("2I", group, group, Counter({1: 1})))

    for name, subgroup, expected_derived, expected_orders in controls:
        commutators = sorted({f_commutator(g, h) for g in subgroup for h in subgroup})
        derived = generate(commutators, f_mul, I5, 120)
        require(derived == expected_derived, f"{name} commutator subgroup")

        def coset(g):
            return min(f_mul(g, h) for h in derived)

        def coset_multiply(left, right):
            return coset(f_mul(left, right))

        quotient = {coset(g) for g in subgroup}
        quotient_orders = Counter(group_order(g, coset_multiply, coset(I5), len(quotient)) for g in quotient)
        require(quotient_orders == expected_orders, f"{name} abelianization type")
        print(f"F6 PASS: {name} order {len(subgroup)}; derived {len(derived)}; quotient orders {count_text(quotient_orders)}")


def check_finite(s, t, integral_identity):
    group = {
        (a, b, c, d)
        for a, b, c, d in product(range(5), repeat=4) if (a * d - b * c) % 5 == 1
    }
    require(len(group) == 120, "SL2 order")
    integral = generate((s, t), c_matrix_multiply, integral_identity, 120)
    require(len(integral) == 120 and {reduce_matrix(matrix) for matrix in integral} == group,
            "marked integral closure and bijective reduction")
    orders = {g: group_order(g, f_mul, I5, 120) for g in group}
    order_counts = Counter(orders.values())
    require(order_counts == {1: 1, 2: 1, 3: 20, 4: 30, 5: 24, 6: 20, 10: 24},
            "SL2 order census")

    center = {g for g in group if all(f_mul(g, h) == f_mul(h, g) for h in group)}
    require(center == {I5, NEG_I5}, "SL2 center")
    commutators = {f_commutator(g, h) for g in group for h in group}
    derived = generate(sorted(commutators), f_mul, I5, 120)
    require(derived == group, "SL2 perfectness")

    quotient = {project(g) for g in group}
    quotient_orders = {g: group_order(g, q_mul, project(I5), 60) for g in quotient}
    quotient_counts = Counter(quotient_orders.values())
    require(len(quotient) == 60 and quotient_counts == {1: 1, 2: 15, 3: 20, 5: 24},
            "projective quotient order census")
    expected_lift_orders = {1: [1, 2], 2: [4, 4], 3: [3, 6], 5: [5, 10]}
    fibre_orders = {g: [] for g in quotient}
    for g, order in orders.items():
        fibre_orders[project(g)].append(order)
    require(all(sorted(fibre_orders[g]) == expected_lift_orders[quotient_orders[g]] for g in quotient),
            "every projective fibre has the prescribed lift types")

    for n, expected_count in ((4, 15), (6, 10), (10, 6)):
        subgroups = cyclic_subgroups(group, orders, n)
        require(len(subgroups) == expected_count, f"cyclic order-{n} subgroup census")
        require(all(NEG_I5 in subgroup and len({project(g) for g in subgroup}) == n // 2
                    for subgroup in subgroups), f"full central order-{n} cyclic lift")
    c5_groups = cyclic_subgroups(group, orders, 5)
    c10_groups = cyclic_subgroups(group, orders, 10)
    c10_extensions = {
        frozenset(subgroup | {f_mul(g, NEG_I5) for g in subgroup}) for subgroup in c5_groups
    }
    require(len(c5_groups) == 6 and c10_extensions == c10_groups,
            "six C5 subgroups and their corresponding C10 extensions")

    pentagon = reduce_matrix(t)
    cyclic = generate((pentagon,), f_mul, I5, 5)
    centralizer = {g for g in group if f_mul(g, pentagon) == f_mul(pentagon, g)}
    normalizer = {
        g for g in group if {f_mul(f_mul(g, h), f_inv(g)) for h in cyclic} == cyclic
    }
    inverter = (2, 0, 0, 3)
    require(centralizer == generate((pentagon, NEG_I5), f_mul, I5, 10), "marked centralizer")
    require(len(centralizer) == 10 and len(normalizer) == 20, "C5 control sizes")
    require(f_mul(inverter, inverter) == NEG_I5, "inverter square")
    require(f_mul(f_mul(inverter, pentagon), f_inv(inverter)) == f_inv(pentagon),
            "marked inversion relation")
    require(normalizer == centralizer | {f_mul(inverter, h) for h in centralizer},
            "normalizer coset description")
    dihedral = {project(g) for g in normalizer}
    dihedral_counts = Counter(quotient_orders[g] for g in dihedral)
    require(dihedral_counts == {1: 1, 2: 5, 5: 4}, "dihedral order and involutions")

    print(f"F2 PASS: SL2 orders {count_text(order_counts)}; derived {len(derived)}; center {len(center)}")
    print(f"F2 PASS: PSL2 orders {count_text(quotient_counts)}; lift types checked on 60 fibres")
    print("F2 PASS: C4/C6/C10 counts 15/10/6; C5 count 6; marked C5 normalizer 20")
    check_subgroup_controls(group, orders)
    return group


def w_mul(left, right):
    a, b, c = left
    x, y, z = right
    return (a + x) % 5, (b + y) % 5, (c + z + a * y) % 5


def w_inv(label):
    a, b, c = label
    return (-a) % 5, (-b) % 5, (a * b - c) % 5


def w_apply(label, basis, phase):
    a, b, c = label
    return (basis + b) % 5, (phase + c + a * basis) % 5


def f_vector(matrix, vector):
    a, b, c, d = matrix
    x, y = vector
    return (a * x + b * y) % 5, (c * x + d * y) % 5


def area(left, right):
    a, b = left
    x, y = right
    return (a * y - b * x) % 5


def check_weyl(group):
    labels = list(product(range(5), repeat=3))
    matrices = {tuple(w_apply(label, basis, 0) for basis in range(5)) for label in labels}
    require(len(matrices) == 125, "faithful Weyl monomial labels")
    center = set(labels)
    commutators = set()
    for left, right in product(labels, repeat=2):
        composed = w_mul(left, right)
        reverse = w_mul(right, left)
        require(all(w_apply(composed, basis, 0) == w_apply(left, *w_apply(right, basis, 0))
                    for basis in range(5)), "Weyl action and multiplication")
        if composed != reverse:
            center.discard(left)
        commutators.add(w_mul(composed, w_inv(reverse)))
    expected_center = {(0, 0, factor) for factor in range(5)}
    require(center == commutators == expected_center, "Weyl center and derived subgroup")
    for left in labels:
        for right in labels:
            a, b, c = left
            x, y, z = right
            ab, bb, cb = w_mul(left, right)
            centered = (cb - 3 * ab * bb) % 5
            predicted = (c - 3 * a * b + z - 3 * x * y + 3 * area((a, b), (x, y))) % 5
            require(centered == predicted, "centered Weyl law")

    z = (1, 0, 0)
    x = (0, 1, 0)
    commutator = w_mul(w_mul(z, x), w_inv(w_mul(x, z)))
    require(commutator == (0, 0, 1), "Weyl ZX convention")
    require(group_order(commutator, w_mul, (0, 0, 0), 5) == 5, "Weyl holonomy order")
    require({label[:2] for label in labels} == set(product(range(5), repeat=2)),
            "Weyl quotient label domain")

    vectors = list(product(range(5), repeat=2))
    for matrix in group:
        images = {vector: f_vector(matrix, vector) for vector in vectors}
        for left, right in product(vectors, repeat=2):
            require(area(images[left], images[right]) == area(left, right),
                    "SL2 action preserves centered Weyl product")
    require(len({(f_vector(matrix, (1, 0)), f_vector(matrix, (0, 1))) for matrix in group}) == 120,
            "faithful SL2 action on the Weyl labels")
    for a, b, c in labels:
        for basis in range(5):
            old_index, phase = w_apply((a, b, c), 2 * basis % 5, 0)
            image = 3 * old_index % 5, phase
            require(image == w_apply((2 * a % 5, 3 * b % 5, c), basis, 0),
                    "ramified inverter implemented by D e_k = e_(3k)")
    print("F5 PASS: Weyl group 125; center and derived 5; ZX commutator j; SL2 covariance 120")


def main():
    s, t, identity = check_cyclotomic()
    group = check_finite(s, t, identity)
    check_weyl(group)
    print("F3, F4 and the geometric F6 statements use proof; finite supporting data checked.")


if __name__ == "__main__":
    main()
