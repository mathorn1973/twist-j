#!/usr/bin/env python3
"""NON-CANONICAL. Exact integer checks for Q(zeta_5) unit distances.

No floating point, external packages, network or source-code imports.
Run: python3 notes/C-J-UNIT-DISTANCE-LOWER-N/verify.py
The general proofs and asymptotics are in the companion Markdown.
"""
import argparse
import csv
import hashlib
import itertools
import json
from pathlib import Path
import sys

ONE = (1, 0, 0, 0)
ZERO = (0, 0, 0, 0)
J = (0, 1, 0, 0)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def scale(n, x):
    return tuple(n * a for a in x)


def mul(x, y):
    z = [0] * 7
    for i in range(4):
        for k in range(4):
            z[i + k] += x[i] * y[k]
    for i in range(6, 3, -1):
        for k in range(1, 5):
            z[i - k] -= z[i]
    return tuple(z[:4])


JP = [ONE]
for _ in range(4):
    JP.append(mul(JP[-1], J))


def sigma(x, a):
    z = ZERO
    for i, v in enumerate(x):
        z = add(z, scale(v, JP[(a * i) % 5]))
    return z


def conj(x):
    return sigma(x, 4)


def st(x):
    """x*conj(x)=s+t*phi, phi=-j^2-j^3, via separate quadratic formula."""
    a, b, c, d = x
    l = a*b + b*c + c*d
    return a*a + b*b + c*c + d*d - l, l - a*c - b*d - a*d


def norm(x):
    s, t = st(x)
    return s*s + s*t - t*t


def in_window(x, R, D):
    """Both squared moduli <= (R*D)^2, using only integer comparisons.
    Larger conjugate of s+t*phi is (2s+t+|t|sqrt(5))/2.
    """
    s, t = st(x)
    A = 2*(R*D)**2 - 2*s - t
    return A >= 0 and A*A >= 5*t*t


def prime(p):
    if p < 2:
        return False
    d = 2
    while d*d <= p:
        if p % d == 0:
            return False
        d += 1
    return True


def exact_div(x, d):
    if any(a % d for a in x):
        raise ArithmeticError((x, d))
    return tuple(a // d for a in x)


def product(items):
    x = ONE
    for y in items:
        x = mul(x, y)
    return x


def find_generator(p):
    for B in range(1, 7):
        for x in itertools.product(range(-B, B+1), repeat=4):
            if norm(x) == p:
                return x
    raise RuntimeError('No small generator found; this is not a nonexistence proof.')


def local_directions(p):
    assert prime(p) and p % 5 == 1
    pi = find_generator(p)
    assert product(sigma(pi, a) for a in (1, 2, 3, 4)) == scale(p, ONE)
    roots = [r for r in range(p) if sum(pow(r, k, p) for k in range(5)) % p == 0]
    zeros = []
    for a in (1, 2, 3, 4):
        q = sigma(pi, a)
        rr = [r for r in roots if sum(q[k]*pow(r, k, p) for k in range(4)) % p == 0]
        assert len(rr) == 1
        zeros.append(rr[0])
    assert len(roots) == len(set(zeros)) == 4
    # B=p*pi/conj(pi), integral because p=product of all four conjugates.
    B = product([pi, pi, sigma(pi, 2), sigma(pi, 3)])
    G = sigma(B, 2)
    assert mul(B, conj(B)) == mul(G, conj(G)) == scale(p*p, ONE)
    local = []
    for a, b in itertools.product((-1, 0, 1), repeat=2):
        ba = B if a == 1 else conj(B) if a == -1 else scale(p, ONE)
        gb = G if b == 1 else conj(G) if b == -1 else scale(p, ONE)
        v = exact_div(mul(ba, gb), p)
        assert mul(v, conj(v)) == scale(p*p, ONE)
        local.append(v)
    assert len(set(local)) == 9
    return local, {'p': p, 'pi': pi, 'roots_mod_p': roots, 'conjugate_zero_roots': zeros}


ROOTS = [scale(s, x) for s in (-1, 1) for x in JP]


def enum_units(D):
    # Trace inversion: |a_i| <= 8D/5 for every unit direction a/D.
    B = 8*D // 5
    return {x for x in itertools.product(range(-B, B+1), repeat=4) if st(x) == (D*D, 0)}


def enum_window(R, D):
    # Same trace bound for all four conjugates <= R*D.
    B = 8*R*D // 5
    return {x for x in itertools.product(range(-B, B+1), repeat=4) if in_window(x, R, D)}


def run():
    assert mul(JP[-1], J) == ONE
    assert sum((v[0] for v in JP)) == 0
    # Cross-check the independent quadratic and polynomial representations.
    algebra_cases = 0
    for x in itertools.product(range(-3, 4), repeat=4):
        s, t = st(x)
        assert mul(x, conj(x)) == (s, 0, -t, -t)
        assert norm(x) >= 0 and (norm(x) == 0) == (x == ZERO)
        algebra_cases += 1

    U = set(ROOTS)
    D = 1
    rows = []
    generators = []
    saved = {}
    for m, p in enumerate([None, 11, 31, 41, 61]):
        if p is not None:
            local, g = local_directions(p)
            generators.append(g)
            U = {mul(x, y) for x in U for y in local}
            D *= p
        assert len(U) == 10*9**m
        assert ZERO not in U and {scale(-1, u) for u in U} == U
        assert all(mul(u, conj(u)) == scale(D*D, ONE) for u in U)
        assert all(st(u) == (D*D, 0) for u in U)
        M = 3*D // 4
        corners = list(itertools.product((-M, M), repeat=4))
        assert all(in_window(x, 3, D) for x in corners)
        checked = 0
        for x in corners:
            for u in U:
                assert in_window(add(x, u), 4, D)
                checked += 1
        rows.append({'m': m, 'D': D, 'directions': len(U), 'cube_M': M,
                     'core_cube_points': (2*M+1)**4,
                     'edge_lower_bound': len(U)//2 * (2*M+1)**4,
                     'corner_direction_checks': checked,
                     'outer_points_lower_bound': (2*D+1)**4,
                     'outer_points_upper_bound': (2*(32*D//5)+1)**4})
        if D in (1, 11, 341):
            saved[D] = U.copy()

    enumerations = []
    for d in (1, 2, 5, 11):
        V = enum_units(d)
        expected = saved[11] if d == 11 else {scale(d, r) for r in ROOTS}
        assert V == expected
        enumerations.append({'D': d, 'directions': len(V), 'complete_box_bound': 8*d//5})

    W3 = enum_window(3, 1)
    W4 = enum_window(4, 1)
    assert W3 <= W4
    for x in W3:
        assert sum(add(x, u) in W4 for u in saved[1]) == 10
    arcs = {(x, add(x, u)) for x in W4 for u in saved[1] if add(x, u) in W4}
    assert all((y, x) in arcs for x, y in arcs)
    edges = {tuple(sorted((x, y))) for x, y in arcs}
    assert len(arcs) == 2*len(edges)
    direct = set()
    for x, y in itertools.combinations(sorted(W4), 2):
        if st(add(x, scale(-1, y))) == (1, 0):
            direct.add((x, y))
    assert direct == edges
    inner_arcs = sum(x in W3 for x, y in arcs)
    assert inner_arcs == 10*len(W3)
    assert 2*len(edges) >= inner_arcs
    assert len(edges) >= 5*(2*(3//4)+1)**4
    return {
        'status': 'PASS', 'scientific_status': 'INTERNAL / NON-CANONICAL / candidate-C',
        'source_commit': '6805cfdbf9d0698b32e3b290b0b0e0baaa1559a9',
        'algebra_cases': algebra_cases, 'generators': generators, 'families': rows,
        'complete_unit_enumerations': enumerations,
        'complete_window_audit': {'D': 1, 'W3_points': len(W3), 'W4_points': len(W4),
                                  'inner_arcs': inner_arcs, 'all_arcs': len(arcs),
                                  'edges': len(edges), 'all_pairs_agree': True},
        'limitations': ['No enumeration of W(3,341) or W(4,341).',
                        'Completeness of structural U_341 uses the written classification.',
                        'Asymptotics are proved in the text, not established by finite tests.',
                        'One author/session and one architecture; no human review.']
    }, saved[341]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output')
    parser.add_argument('--directions-csv')
    args = parser.parse_args()
    result, directions = run()
    result['verifier_sha256'] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    body = json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + '\n'
    if args.output:
        Path(args.output).write_text(body, encoding='utf-8')
    if args.directions_csv:
        with open(args.directions_csv, 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(['D', 'a0', 'a1', 'a2', 'a3'])
            w.writerows((341, *x) for x in sorted(directions))
    sys.stdout.write(body)


if __name__ == '__main__':
    main()
