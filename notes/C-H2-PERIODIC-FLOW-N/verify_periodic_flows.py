#!/usr/bin/env python3
"""NON-CANONICAL exact independent audit of the h=2 cochain dynamics.

Python standard library only.  The literal incidence matrices are transcribed
from PR 2346, commit 464e7af7142d40ced87e09fb61d5cb88d148f8a2.
No predecessor implementation is imported or executed.
"""

from fractions import Fraction as Q
import json

C = [
    [1, 1, 1, 1, 1, 0, 0, 0, 0, 0],
    [0, 0, 1, 0, 1, 1, 1, 1, 0, 0],
    [-1, -1, 0, 0, 0, 0, 1, 1, 1, 0],
    [0, -1, 0, 0, -1, -1, 0, 0, 1, 1],
    [1, 0, 0, 1, 0, -1, 0, -1, 0, 1],
    [0, 0, 1, 1, 0, 0, 1, 0, 1, 1],
]
D3 = [
    [-1, -1, 0, 0, 0], [0, 0, -1, -1, 0], [1, 0, 1, 0, 0],
    [0, 0, 0, 1, -1], [0, 1, 0, 0, 1], [-1, 0, 0, 1, 0],
    [0, -1, 0, -1, 0], [0, 0, -1, 0, -1], [-1, 0, 0, 0, 1],
    [0, 1, -1, 0, 0],
]


def unit(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def tr(a):
    return [list(row) for row in zip(*a)]


def matmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in tr(b)] for row in a]


def add(a, b, scale=1):
    return [[x + scale * y for x, y in zip(row, other)] for row, other in zip(a, b)]


def scal(a, c):
    return [[c * x for x in row] for row in a]


def vecmul(a, v):
    return [sum(x * y for x, y in zip(row, v)) for row in a]


def outer(a, b):
    return [[x * y for y in b] for x in a]


def rref(a):
    a = [list(map(Q, row)) for row in a]
    pivots = []
    for j in range(len(a[0])):
        k = next((k for k in range(len(pivots), len(a)) if a[k][j]), None)
        if k is None:
            continue
        i = len(pivots)
        a[i], a[k] = a[k], a[i]
        d = a[i][j]
        a[i] = [x / d for x in a[i]]
        for k in range(len(a)):
            if k != i:
                d = a[k][j]
                a[k] = [x - d * y for x, y in zip(a[k], a[i])]
        pivots.append(j)
        if len(pivots) == len(a):
            break
    return a, pivots


def inverse(a):
    n = len(a)
    reduced, pivots = rref([left + right for left, right in zip(a, unit(n))])
    assert pivots[:n] == list(range(n))
    return [row[n:] for row in reduced]


def nullspace(a):
    reduced, pivots = rref(a)
    n = len(a[0])
    result = []
    for j in range(n):
        if j in pivots:
            continue
        v = [Q(0)] * n
        v[j] = Q(1)
        for i, p in enumerate(pivots):
            v[p] = -reduced[i][j]
        result.append(v)
    return result


def determinant(a):
    a = [list(map(Q, row)) for row in a]
    value = Q(1)
    for j in range(len(a)):
        k = next((k for k in range(j, len(a)) if a[k][j]), None)
        if k is None:
            return Q(0)
        if k != j:
            a[j], a[k] = a[k], a[j]
            value = -value
        d = a[j][j]
        value *= d
        for k in range(j + 1, len(a)):
            f = a[k][j] / d
            a[k] = [x - f * y for x, y in zip(a[k], a[j])]
    return value


def charpoly(a):
    n = len(a)
    b = unit(n)
    coeff = [Q(1)]
    for k in range(1, n + 1):
        ab = matmul(a, b)
        c = -sum(ab[i][i] for i in range(n)) / Q(k)
        coeff.append(c)
        b = add(ab, unit(n), c)
    assert not any(x for row in b for x in row)
    return coeff


def polynomial_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def polynomial_power(a, n):
    result = [1]
    for _ in range(n):
        result = polynomial_mul(result, a)
    return result


S = matmul(C, tr(C))
R = scal(add(S, unit(6), -5), Q(1, 2))
A = [[0] * 6 + row for row in C]
A += [[-x for x in row] + [0] * 10 for row in tr(C)]
T = matmul(inverse(add(unit(16), A, -1)), add(unit(16), A))
POWERS = [unit(16)]
for _ in range(5):
    POWERS.append(matmul(POWERS[-1], T))


def flow_orbit(x):
    flow = [[Q(0)] * 10 for _ in range(6)]
    initial = x[:]
    states = []
    for _ in range(5):
        states.append(x[:])
        y = vecmul(T, x)
        em = [(a + b) / Q(2) for a, b in zip(x[:6], y[:6])]
        bm = [(a + b) / Q(2) for a, b in zip(x[6:], y[6:])]
        step = [[2 * C[i][j] * em[i] * bm[j] for j in range(10)] for i in range(6)]
        assert [sum(row) for row in step] == [(b*b-a*a)/Q(2) for a,b in zip(x[:6],y[:6])]
        assert [sum(row) for row in tr(step)] == [(a*a-b*b)/Q(2) for a,b in zip(x[6:],y[6:])]
        flow = add(flow, step)
        x = y
    assert x == initial
    assert all(sum(row) == 0 for row in flow)
    assert all(sum(row) == 0 for row in tr(flow))
    return flow, states


def flow_formula(x):
    u, v = x[:6], vecmul(C, x[6:])
    z = add(outer(u, v), outer(v, u), -1)
    projected_twice = add(z, scal(matmul(matmul(R, z), R), Q(1, 5)))
    w = scal(matmul(add(scal(unit(6), 105), S, -11), projected_twice), Q(1, 32))
    assert add(w, tr(w)) == [[0] * 6 for _ in range(6)]
    assert matmul(S, w) == matmul(w, S)
    wc = matmul(w, C)
    return [[C[i][j] * wc[i][j] for j in range(10)] for i in range(6)]


def lattice_mod4_index(powers):
    """Count every mod-4 lift using only 2^n binary residues.

    Here the stacked congruence matrix has binary rank one.  For x=a+2b,
    Bx=0 mod4 iff Ba is even and (Ba)/2 is in im(B mod2).
    Every accepted binary a has exactly 2^(n-1) binary b lifts.
    """
    n = len(powers[0])
    b = [list(map(int, row)) for p in powers[1:] for row in scal(p, 4)]
    assert all(Q(x).denominator == 1 for p in powers[1:] for row in scal(p, 4) for x in row)
    columns = tr(b)
    binary_columns = {tuple(x % 2 for x in col) for col in columns}
    zero = (0,) * len(b)
    nonzero = binary_columns - {zero}
    assert len(nonzero) == 1
    image = {zero, next(iter(nonzero))}
    total = [0] * len(b)
    old_gray = 0
    accepted_binary = 0
    for t in range(1 << n):
        gray = t ^ (t >> 1)
        if t:
            changed = gray ^ old_gray
            j = changed.bit_length() - 1
            sign = 1 if gray & changed else -1
            total = [x + sign*y for x,y in zip(total, columns[j])]
        old_gray = gray
        if all(x % 2 == 0 for x in total):
            halves = tuple((x // 2) % 2 for x in total)
            accepted_binary += halves in image
    residues = accepted_binary * (1 << (n - 1))
    return (4 ** n) // residues, accepted_binary


def main():
    zero6 = [[0] * 6 for _ in range(6)]
    assert matmul(R, R) == scal(unit(6), 5)
    assert add(add(matmul(S, S), S, -10), unit(6), 5) == zero6
    assert matmul(C, D3) == [[0] * 5 for _ in range(6)]
    assert len(rref(C)[1]) == 6 and len(rref(D3)[1]) == 4
    # One determinant +/-1 proves that C^T Z^6 is saturated.
    from itertools import combinations
    primitive_minor = next(ix for ix in combinations(range(10), 6)
                           if abs(determinant([[row[j] for j in ix] for row in C])) == 1)
    assert POWERS[5] == unit(16)
    assert matmul(tr(T), T) == unit(16)
    phi5_cubed = polynomial_power([1, 1, 1, 1, 1], 3)
    expected_poly = polynomial_mul(polynomial_power([1, -1], 4), phi5_cubed)
    assert charpoly(T) == expected_poly
    assert len(rref(add(T, unit(16), -1))[1]) == 12
    constraints = [[0] * 6 + row for row in tr(D3)]
    assert matmul(constraints, T) == constraints
    t1 = matmul(inverse(add(scal(unit(16), 2), A, -1)),
                 add(scal(unit(16), 2), A))
    assert T[0][0] == Q(-1, 4)
    assert matmul(t1, t1)[0][0] == Q(-919, 3721)
    assert matmul(t1, t1) != T

    # Exact finite part of the proof for all positive rational h.
    # The proof in the report reduces a root-of-unity order to phi(m)<=4.
    # phi(m)^2 >= m/2 then bounds m by 32.
    from math import gcd, isqrt
    orders = [m for m in range(1, 33)
              if sum(gcd(k, m) == 1 for k in range(1, m+1)) <= 4]
    assert orders == [1, 2, 3, 4, 5, 6, 8, 10, 12]
    def quotient_qsqrt5(x, y):
        a, b = map(Q, x)
        c, d = map(Q, y)
        denominator = c*c - 5*d*d
        return ((a*c-5*b*d)/denominator, (b*c-a*d)/denominator)
    lambdas = [(5, 2), (5, -2)]
    tan_squares = lambdas + [(1, Q(2, 5)), (1, Q(-2, 5))]
    rational_t = set()
    for tan_squared in tan_squares:
        for lam in lambdas:
            real, radical = quotient_qsqrt5(tan_squared, lam)
            if not radical:
                rational_t.add(real)
    assert rational_t == {Q(1), Q(1, 5)}
    rational_h_squared = [4*t for t in rational_t
                          if isqrt((4*t).numerator)**2 == (4*t).numerator
                          and isqrt((4*t).denominator)**2 == (4*t).denominator]
    assert rational_h_squared == [4]

    edges = [(i, 6+j) for i in range(6) for j in range(10) if C[i][j]]
    reached = {0}
    while True:
        old = set(reached)
        for i, j in edges:
            if i in reached or j in reached:
                reached.update((i, j))
        if reached == old:
            break
    assert len(edges) == 30 and len(reached) == 16

    # Exhaustion of all quadratic coefficients gives a polynomial identity,
    # not just a collection of random examples.
    basis = unit(16)
    checked = 0
    for i in range(16):
        for j in range(i, 16):
            x = [a + b for a, b in zip(basis[i], basis[j])]
            assert flow_orbit(x)[0] == flow_formula(x)
            checked += 1

    # Exact basis of the skew commutant and a unit-determinant flow minor.
    pairs = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    skew = []
    for i, j in pairs:
        w = [[0] * 6 for _ in range(6)]
        w[i][j], w[j][i] = 1, -1
        skew.append(w)
    equations = tr([[x for row in add(matmul(w, S), matmul(S, w), -1) for x in row] for w in skew])
    coefficients = nullspace(equations)
    assert len(coefficients) == 6
    w_basis = []
    f_basis = []
    for coeff in coefficients:
        w = [[sum(c * block[i][j] for c, block in zip(coeff, skew)) for j in range(6)] for i in range(6)]
        wc = matmul(w, C)
        f = [[C[i][j]*wc[i][j] for j in range(10)] for i in range(6)]
        w_basis.append(w)
        f_basis.append(f)
        assert all(sum(row) == 0 for row in f)
        assert all(sum(row) == 0 for row in tr(f))
    six = [(0, 0), (0, 1), (0, 2), (0, 3), (1, 2), (1, 5)]
    minor = [[f[i][j] for f in f_basis] for i, j in six]
    assert determinant(minor) == -1

    # Complete integral orbit lattice in constrained (e,p) coordinates.
    qtop_left = scal(add(scal(unit(6), -1), R, -1), Q(1, 4))
    qtop_right = scal(add(scal(unit(6), 5), R), Q(1, 4))
    qbottom_left = scal(add(scal(unit(6), -3), R), Q(1, 4))
    u = [a+b for a,b in zip(qtop_left,qtop_right)] + [a+b for a,b in zip(qbottom_left,qtop_left)]
    up = [unit(12)]
    for _ in range(5):
        up.append(matmul(up[-1], u))
    assert up[5] == unit(12)
    d6 = unit(6)
    d6[-1] = [-1] * 5 + [2]
    z = [[0] * 6 for _ in range(6)]
    lattice = [a+b for a,b in zip(d6,z)] + [a+b for a,b in zip(d6,scal(d6,2))]
    assert abs(determinant(lattice)) == 256
    assert all(Q(x).denominator == 1 for p in up for row in matmul(p,lattice) for x in row)
    constrained_index, constrained_lifts = lattice_mod4_index(up[:5])
    full_index, full_lifts = lattice_mod4_index(POWERS[:5])
    assert constrained_index == full_index == 256
    assert constrained_lifts == 32 and full_lifts == 512

    example = [2,0,0,0,0,0,0,0,2,0,2,2,2,2,0,0]
    flow, states = flow_orbit(example)
    assert flow == flow_formula(example)
    assert flow[0] == [1, Q(-3,2), 1, Q(-3,2), 1, 0, 0, 0, 0, 0]
    assert all(sum(t*t for t in x) == 24 for x in states)
    assert all(Q(t).denominator == 1 for x in states for t in x)
    assert vecmul(constraints, example) == [0] * 5
    # Trace-form K basis: e0,e1,e2 and their R images is a rational basis.
    first_three = [row[:3] for row in unit(6)]
    rb = matmul(R, first_three)
    kbasis = [a+b for a,b in zip(first_three,rb)]
    assert determinant(kbasis) == 4

    print(json.dumps({
        "status": "NON-CANONICAL independent local audit; no native or physical promotion",
        "source_head": "464e7af7142d40ced87e09fb61d5cb88d148f8a2",
        "T_characteristic_descending": [str(x) for x in charpoly(T)],
        "T_fifth_power_identity": True,
        "T2_is_T1_squared": False,
        "root_of_unity_order_candidates": orders,
        "positive_rational_step_with_dynamic_period": "2",
        "periods": {"full": [1,5], "nonzero_constrained": [5]},
        "primitive_C_minor_columns_zero_based": primitive_minor,
        "quadratic_identity_coefficient_checks": checked,
        "flow_dimension": 6,
        "incidence_cycle_space_dimension": 30-16+1,
        "injective_flow_minor_positions_zero_based": six,
        "injective_flow_minor_determinant": str(determinant(minor)),
        "integral_lattice_index_full": full_index,
        "integral_lattice_index_constrained": constrained_index,
        "integral_quotient_both": "Z/4 plus six copies of Z/2",
        "example_states": [[str(x) for x in state] for state in states],
        "example_energy": "12",
        "example_integrated_flow": [[str(x) for x in row] for row in flow],
        "skew_commutant_upper_triangle_basis": [[str(x) for x in c] for c in coefficients],
        "flow_basis": [[[str(x) for x in row] for row in f] for f in f_basis],
    }, sort_keys=True, separators=(",", ":")))
    print("VERIFY PASS: periods, all quadratic flow coefficients, full and constrained integral lattices")


if __name__ == "__main__":
    main()
