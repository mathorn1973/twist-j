#!/usr/bin/env python3
"""Exact finite audit for C-POINT-READOUT-COHERENCE-BARRIER-N.

NON-CANONICAL. Author: A. M. Thorn. SPDX-License-Identifier: Apache-2.0.
This audits witnesses; arbitrary protocol/continuity results rest on PROOF.md.
No floating point, numerical exponential, external input, or predecessor code.
"""
from fractions import Fraction as F
from itertools import permutations, product

ZERO = (F(0),) * 8
ONE = (F(1),) + (F(0),) * 7
II = (F(0),) * 4 + (F(1),) + (F(0),) * 3
JJ = (F(0), F(1)) + (F(0),) * 6


def const(x):
    return (F(x),) + (F(0),) * 7


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(a, x):
    x = F(x)
    return tuple(x * y for y in a)


def qm(a, b):
    """Multiply in Q[j]/(1+j+j^2+j^3+j^4)."""
    r = [F(0)] * 7
    for k, x in enumerate(a):
        if x:
            for l, y in enumerate(b):
                if y:
                    r[k + l] += x * y
    for k in range(6, 3, -1):
        v = r[k]
        r[k] = F(0)
        for l in range(4):
            r[k - 4 + l] -= v
    return tuple(r[:4])


def mul(a, b):
    if a == ZERO or b == ZERO:
        return ZERO
    if a == ONE:
        return b
    if b == ONE:
        return a
    ac, bd = qm(a[:4], b[:4]), qm(a[4:], b[4:])
    ad, bc = qm(a[:4], b[4:]), qm(a[4:], b[:4])
    return tuple(x-y for x, y in zip(ac, bd)) + tuple(x+y for x, y in zip(ad, bc))


def qc(a):
    return (a[0]-a[1], -a[1], a[3]-a[1], a[2]-a[1])


def conj(a):
    return qc(a[:4]) + tuple(-x for x in qc(a[4:]))


def power(a, n):
    assert n >= 0
    r = ONE
    while n:
        if n % 2:
            r = mul(r, a)
        a = mul(a, a)
        n //= 2
    return r


def zeros(n, m=None):
    return [[ZERO for _ in range(n if m is None else m)] for _ in range(n)]


def ident(n):
    a = zeros(n)
    for k in range(n):
        a[k][k] = ONE
    return a


def ma(a, b):
    return [[add(x, y) for x, y in zip(r, s)] for r, s in zip(a, b)]


def ms(a, x):
    return [[mul(x, y) for y in r] for r in a]


def dag(a):
    return [[conj(a[k][l]) for k in range(len(a))] for l in range(len(a[0]))]


def mm(a, b):
    assert len(a[0]) == len(b)
    r = zeros(len(a), len(b[0]))
    for k, row in enumerate(a):
        for l, x in enumerate(row):
            if x != ZERO:
                for m, y in enumerate(b[l]):
                    if y != ZERO:
                        r[k][m] = add(r[k][m], mul(x, y))
    return r


def mp(a, n):
    assert n >= 0
    r = ident(len(a))
    while n:
        if n % 2:
            r = mm(r, a)
        a = mm(a, a)
        n //= 2
    return r


def tr(a):
    r = ZERO
    for k in range(len(a)):
        r = add(r, a[k][k])
    return r


def mean(a, rho):
    return tr(mm(a, rho))


def outer(a, b):
    return [[mul(x, conj(y)) for y in b] for x in a]


def tensor(a, b):
    return [[mul(a[i][j], b[k][l])
             for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]


def comm(a, b):
    return ma(mm(a, b), ms(mm(b, a), const(-1)))


def diagonal(a):
    return [a[k][k] for k in range(len(a))]


def monomial(p, phases):
    a = zeros(len(p))
    for k, dest in enumerate(p):
        a[dest][k] = phases[k]
    return a


def filter_rows(a, mask):
    return [list(row) if (mask >> k) & 1 else [ZERO] * len(row)
            for k, row in enumerate(a)]


def phase_state(jp, s, n=5, f=0, g=2):
    v = [ZERO] * n
    v[f], v[g] = ONE, jp[s % 5]
    return ms(outer(v, v), const(F(1, 2)))


def main():
    jp = [power(JJ, k) for k in range(5)]
    assert power(JJ, 5) == ONE and mul(II, II) == const(-1)
    assert add(add(add(add(jp[0], jp[1]), jp[2]), jp[3]), jp[4]) == ZERO
    for k in range(5):
        assert conj(jp[k]) == jp[-k % 5]
        assert mul(jp[k], conj(jp[k])) == ONE
    assert conj(II) == scale(II, -1)
    phi = scale(add(jp[2], jp[3]), -1)
    assert mul(phi, phi) == add(phi, ONE)
    assert mul(add(ONE, jp[2]), phi) == JJ
    sine = mul(scale(II, F(-1, 2)), add(jp[1], scale(jp[4], -1)))
    w = scale(sine, F(1, 2))
    assert conj(sine) == sine
    assert mul(w, w) == scale(add(phi, const(2)), F(1, 16))
    assert w != ZERO
    print('PASS field: exact cyclotomic conjugation and w^2=(phi+2)/16')

    n = 5
    Id = ident(n)
    S = monomial((2, 1, 0, 3, 4), [ONE] * n)
    Q = zeros(n)
    Q[0][0] = Q[2][2] = ONE
    Field = zeros(n)
    Field[2][2] = const(F(1, 2))
    K = ma(Id, ms(S, const(-1)))
    W = ms(comm(K, Field), II)
    assert W == dag(W)
    assert mm(W, W) == ms(Q, const(F(1, 4)))
    rhos = {s: phase_state(jp, s) for s in (1, -1)}
    assert diagonal(rhos[1]) == diagonal(rhos[-1])
    for s in (1, -1):
        assert mean(W, rhos[s]) == scale(w, s)
    assert mean(K, rhos[1]) == mean(K, rhos[-1])
    assert mean(Field, rhos[1]) == mean(Field, rhos[-1])
    print('PASS target: inherited equal-diagonal j/j^-1 pair has opposite work')

    forms = units = 0
    for p in permutations(range(n)):
        M = monomial(p, jp)
        assert mm(dag(M), M) == Id
        for mask in range(1 << n):
            A = filter_rows(M, mask)
            effect = mm(dag(A), A)
            target = zeros(n)
            for a in range(n):
                target[a][a] = const((mask >> p[a]) & 1)
            assert effect == target
            for a in range(n):
                for b in range(n):
                    out = outer([A[r][a] for r in range(n)],
                                [A[r][b] for r in range(n)])
                    expected = zeros(n)
                    if ((mask >> p[a]) & 1) and ((mask >> p[b]) & 1):
                        expected[p[a]][p[b]] = jp[(a-b) % 5]
                    assert out == expected
                    if a != b:
                        assert diagonal(out) == [ZERO] * n
                    units += 1
            forms += 1
    assert forms == 3840 and units == 96000
    print(f'PASS point effects: {forms} permutation/mask forms, {units} matrix units')

    sigma = [[const(F(1, 2)) for _ in range(2)] for _ in range(2)]
    source = {s: phase_state(jp, s, n=2, f=0, g=1) for s in (1, -1)}
    joint = {s: tensor(source[s], sigma) for s in (1, -1)}
    tests = 0
    for p in permutations(range(4)):
        M = monomial(p, jp[:4])
        for mask in range(16):
            A = filter_rows(M, mask)
            eff = mm(dag(A), A)
            probs = [mean(eff, joint[s]) for s in (1, -1)]
            assert probs[0] == probs[1]
            for idx, s in enumerate((1, -1)):
                assert tr(mm(mm(A, joint[s]), dag(A))) == probs[idx]
            tests += 1
    assert tests == 384
    Swap = monomial((0, 2, 1, 3), [ONE] * 4)
    point = [[ONE, ZERO], [ZERO, ZERO]]
    transferred = mm(mm(Swap, tensor(point, sigma)), dag(Swap))
    reduced = [[add(transferred[2*a][2*b], transferred[2*a+1][2*b+1])
                for b in range(2)] for a in range(2)]
    assert reduced == sigma and reduced[0][1] != ZERO
    print('PASS auxiliary: 384 coherent-ready records; SWAP transfers supplied coherence')

    scores = 0
    for a, b, real in product((-1, 0, 1), repeat=3):
        for imag in (F(-1, 2), F(0), F(1, 2)):
            A = zeros(n)
            A[0][0], A[2][2] = const(a), const(b)
            A[0][2] = add(const(real), scale(II, imag))
            A[2][0] = conj(A[0][2])
            diff = add(mean(A, rhos[1]), scale(mean(A, rhos[-1]), -1))
            assert diff == scale(sine, -2*imag)
            scores += 1
    assert scores == 81
    print('PASS score: 81 exact Hermitian witnesses for Delta_mean=-2 Im(A_fg) sin(theta)')

    projectors, quarters = {}, {}
    for eta in (1, -1):
        B = ma(Q, ms(mm(Q, S), const(eta)))
        P = ms(B, const(F(1, 2)))
        assert P == dag(P) and mm(P, P) == P
        assert tr(P) == ONE
        assert diagonal(B) == diagonal(Q)
        Uq = ma(Id, ms(P, add(const(-1), scale(II, -1))))
        assert mm(dag(Uq), Uq) == Id
        assert mp(Uq, 4) == Id
        for tick in range(9):
            assert mp(Uq, 4*tick) == Id
        for inactive in (1, 3, 4):
            assert [Uq[r][inactive] for r in range(n)] == [Id[r][inactive] for r in range(n)]
        scaled_work = ms(comm(B, Field), II)
        assert scaled_work == ms(W, const(-eta))
        for s in (1, -1):
            assert mean(scaled_work, rhos[s]) == scale(w, -eta*s)
        Pg = ms(Field, const(2))
        effect = mm(mm(dag(Uq), Pg), Uq)
        assert effect == ma(ms(Q, const(F(1, 2))), ms(W, const(-eta)))
        for s in (1, -1):
            assert mean(effect, rhos[s]) == add(const(F(1, 2)), scale(w, -eta*s))
        projectors[eta], quarters[eta] = P, Uq
    assert mm(projectors[1], projectors[-1]) == zeros(n)
    assert ma(projectors[1], projectors[-1]) == Q
    cols = {e: [quarters[e][r][0] for r in range(n)] for e in (1, -1)}
    inner = ZERO
    for x, y in zip(cols[1], cols[-1]):
        inner = add(inner, mul(conj(x), y))
    assert inner == ZERO
    print('PASS loops: both projectors, equal diagonals, inactive identity and exact integer ticks')
    print('PASS nonmonomial control: opposite quarter-tick phases, detection and work signs')

    Y = ms(W, const(2))
    assert mm(Y, Y) == Q
    v = [ONE, ZERO, II, ZERO, ZERO]
    balanced = ms(outer(v, v), const(F(1, 2)))
    mixed = ms(Q, const(F(1, 2)))
    delta = ma(balanced, ms(mixed, const(-1)))
    assert mean(Y, balanced) == ONE and mean(Y, mixed) == ZERO
    assert mm(delta, delta) == ms(Q, const(F(1, 4)))
    assert tr(delta) == ZERO
    print('PASS trace gap: norm-one witness and exact attainment of distance 1/2')
    print('RESULT: finite audit PASS; universal protocol and continuity claims are proof-only')
    print('BOUNDARY: native preparation, physical work and generator NOT DERIVED')


if __name__ == '__main__':
    main()
