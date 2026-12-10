#!/usr/bin/env python3
"""Exact NON-CANONICAL unit-mass midpoint Maxwell calculation."""

import argparse
from fractions import Fraction
from functools import cache
import hashlib
import json
from pathlib import Path


def identity(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def transpose(matrix):
    return list(map(list, zip(*matrix, strict=True)))


def multiply(left, right):
    columns = transpose(right)
    return [
        [sum(a * b for a, b in zip(row, column, strict=True)) for column in columns]
        for row in left
    ]


def matrix_sum(left, right, right_scale=1):
    return [
        [a + right_scale * b for a, b in zip(lrow, rrow, strict=True)]
        for lrow, rrow in zip(left, right, strict=True)
    ]


def rank(matrix, modulus=None):
    if modulus is None:
        rows = [list(map(Fraction, row)) for row in matrix]
    else:
        rows = [[entry % modulus for entry in row] for row in matrix]
    next_row = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(next_row, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[next_row], rows[pivot] = rows[pivot], rows[next_row]
        pivot_row = rows[next_row]
        pivot_value = pivot_row[column]
        reciprocal = 1 / pivot_value if modulus is None else pow(pivot_value, -1, modulus)
        for row in rows[next_row + 1:]:
            factor = row[column] * reciprocal
            for j in range(column, len(row)):
                row[j] -= factor * pivot_row[j]
                if modulus is not None:
                    row[j] %= modulus
        next_row += 1
    return next_row


def inverse(matrix):
    size = len(matrix)
    rows = [
        list(map(Fraction, left + right))
        for left, right in zip(matrix, identity(size), strict=True)
    ]
    for column in range(size):
        pivot = next(i for i in range(column, size) if rows[i][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        value = rows[column][column]
        rows[column] = [x / value for x in rows[column]]
        for i, row in enumerate(rows):
            if i != column:
                factor = row[column]
                rows[i] = [x - factor * y for x, y in zip(row, rows[column], strict=True)]
    return [row[size:] for row in rows]


def characteristic_polynomial(matrix):
    """Return coefficients in ascending order via Faddeev-LeVerrier."""
    size = len(matrix)
    unit = identity(size)
    work = unit
    coefficients = [1]
    for degree in range(1, size + 1):
        product = multiply(matrix, work)
        minus_trace = -sum(product[i][i] for i in range(size))
        coefficient, remainder = divmod(minus_trace, degree)
        assert remainder == 0
        coefficients.append(coefficient)
        work = matrix_sum(product, unit, coefficient)
    assert not any(map(any, work))
    return tuple(reversed(coefficients))


def polynomial_trim(polynomial):
    while polynomial and not polynomial[-1]:
        polynomial.pop()
    return tuple(polynomial)


def polynomial_multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, left_coefficient in enumerate(left):
        for j, right_coefficient in enumerate(right):
            result[i + j] += left_coefficient * right_coefficient
    return polynomial_trim(result)


def polynomial_divide(numerator, divisor):
    assert divisor[-1] == 1
    remainder = list(numerator)
    quotient = [0] * max(0, len(remainder) - len(divisor) + 1)
    for shift in range(len(quotient) - 1, -1, -1):
        leading = remainder[len(divisor) - 1 + shift]
        quotient[shift] = leading
        for i, coefficient in enumerate(divisor):
            remainder[shift + i] -= leading * coefficient
    return polynomial_trim(quotient), polynomial_trim(remainder)


@cache
def cyclotomic(order):
    polynomial = (-1,) + (0,) * (order - 1) + (1,)
    for divisor in range(1, order):
        if order % divisor == 0:
            polynomial, remainder = polynomial_divide(polynomial, cyclotomic(divisor))
            assert not remainder
    return polynomial


def cayley_polynomial(characteristic):
    """Homogenize using x=-4(z-1)^2/(z+1)^2, with no division."""
    x_part = (-4, 8, -4)
    unit_part = (1, 2, 1)
    powers_x = [(1,)]
    powers_unit = [(1,)]
    degree = len(characteristic) - 1
    for _ in range(degree):
        powers_x.append(polynomial_multiply(powers_x[-1], x_part))
        powers_unit.append(polynomial_multiply(powers_unit[-1], unit_part))
    result = [0] * (2 * degree + 1)
    for power, coefficient in enumerate(characteristic):
        term = polynomial_multiply(powers_x[power], powers_unit[degree - power])
        for i, value in enumerate(term):
            result[i] += coefficient * value
    assert result[0] and result[-1]
    return tuple(result)


def root_of_unity_orders(polynomial):
    degree = len(polynomial) - 1
    tested_orders = []
    root_orders = []
    for order in range(2, 2 * degree**2 + 1):
        factor = cyclotomic(order)
        if len(factor) - 1 > degree:
            continue
        tested_orders.append(order)
        _, remainder = polynomial_divide(polynomial, factor)
        if not remainder:
            root_orders.append(order)
    return tested_orders, root_orders


def audit(fixture):
    d1, d2, d3 = (fixture[f"D{degree}"] for degree in range(1, 4))
    counts = (len(d1), len(d2), len(d3), len(d3[0]))
    if "f" in fixture:
        assert tuple(fixture["f"]) == counts
    assert counts == (1, 6, 10, 5), ("cell counts", counts)
    vertex_count, edge_count, face_count, cell_count = counts
    for matrix, rows, columns in zip((d1, d2, d3), counts, counts[1:]):
        assert len(matrix) == rows and all(len(row) == columns for row in matrix)
        assert all(type(value) is int for row in matrix for value in row)
    assert not any(map(any, multiply(d1, d2)))
    assert not any(map(any, multiply(d2, d3)))
    ranks = tuple(rank(matrix) for matrix in (d1, d2, d3))
    r1, r2, r3 = ranks
    harmonic = (edge_count - r1 - r2, face_count - r2 - r3)
    assert min(harmonic) >= 0

    d2t = transpose(d2)
    a = [[0] * edge_count + row for row in d2]
    a += [[-x for x in row] + [0] * face_count for row in d2t]
    size = edge_count + face_count
    unit = identity(size)
    double_unit = [[2 * value for value in row] for row in unit]
    pr = matrix_sum(double_unit, a, -1)
    pl = matrix_sum(double_unit, a)
    t = multiply(inverse(pr), pl)
    reverse = multiply(inverse(pl), pr)
    assert multiply(pr, t) == pl
    assert multiply(transpose(t), t) == unit
    assert multiply(reverse, t) == multiply(t, reverse) == unit
    constraints = [row + [0] * face_count for row in d1]
    constraints += [[0] * edge_count + row for row in transpose(d3)]
    assert len(constraints) == vertex_count + cell_count
    assert multiply(constraints, t) == constraints
    fractional_entry = next(
        ((i, j, str(value)) for i, row in enumerate(t) for j, value in enumerate(row)
         if value.denominator != 1),
        None,
    )

    s = multiply(d2, d2t)
    characteristic = characteristic_polynomial(s)
    zeros_at_origin = edge_count - r2
    assert not any(characteristic[:zeros_at_origin])
    reduced_characteristic = characteristic[zeros_at_origin:]
    assert reduced_characteristic[0]
    polynomial = cayley_polynomial(reduced_characteristic)
    tested, surviving = root_of_unity_orders(polynomial)
    return {
        "cell_counts": counts,
        "chain_square_zero": True,
        "rational_boundary_ranks": ranks,
        "F5_boundary_ranks": tuple(rank(matrix, 5) for matrix in (d1, d2, d3)),
        "harmonic_dimensions": harmonic,
        "midpoint_update_reversal_energy_constraints": True,
        "F5_midpoint_denominator_rank": rank(pr, 5),
        "fractional_midpoint_entry_zero_based": fractional_entry,
        "curl_square_characteristic_ascending": characteristic,
        "cayley_oscillatory_polynomial_ascending": polynomial,
        "cyclotomic_orders_tested": tested,
        "dynamic_periodic_orders": surviving,
        "dynamical_periodic_rational_or_integral_states_exist": bool(surviving),
        "nonzero_all_tick_integral_states_exist": bool(any(harmonic) or surviving),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path, help="JSON with f and integer D1, D2, D3")
    parser.add_argument("--fixture-sha256", required=True, help="Frozen input SHA-256")
    arguments = parser.parse_args()
    data = arguments.fixture.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    assert digest == arguments.fixture_sha256, ("fixture SHA-256", digest)
    result = audit(json.loads(data))
    result["fixture_sha256"] = digest
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
