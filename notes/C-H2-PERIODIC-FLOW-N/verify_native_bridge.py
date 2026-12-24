#!/usr/bin/env python3
"""NON-CANONICAL independent exact H3 / h=2 calculation, stdlib only.

This is an exploratory check, not a preregistered public gate.
Matrix fixture: twist-j PR2346 at 464e7af7142d40ced87e09fb61d5cb88d148f8a2.
H3 law checked against PR2360 at 62d2bd4c75e0f9d89b1c874c96fd101e944181b7.
No imported project verifier, floating point, network, or changed native law.
"""

from fractions import Fraction as Q
from math import lcm
import json


D = [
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


def tr(a):
    return list(map(list, zip(*a)))


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in tr(b)] for row in a]


def mv(a, v):
    return [sum(x*y for x, y in zip(row, v)) for row in a]


def ma(a, b, factor=1):
    return [[x+factor*y for x, y in zip(row, other)] for row, other in zip(a, b)]


def ms(k, a):
    return [[k*x for x in row] for row in a]


def inv(a):
    n = len(a)
    z = [list(map(Q, row + unit)) for row, unit in zip(a, eye(n))]
    for k in range(n):
        p = next(i for i in range(k, n) if z[i][k])
        z[k], z[p] = z[p], z[k]
        v = z[k][k]
        z[k] = [x/v for x in z[k]]
        for i in range(n):
            if i != k:
                f = z[i][k]
                z[i] = [x-f*y for x, y in zip(z[i], z[k])]
    return [row[n:] for row in z]


def power(a, n):
    out = eye(len(a))
    while n:
        if n & 1:
            out = mm(out, a)
        a = mm(a, a)
        n //= 2
    return out


def integers(a):
    assert all(Q(x).denominator == 1 for row in a for x in row)
    return [[int(x) for x in row] for row in a]


def block3(a):
    return [[a[i % 4][j % 4] if i//4 == j//4 else 0 for j in range(12)]
            for i in range(12)]


# Independent ring implementation: circular convolution, then quotient by
# 1+j+j^2+j^3+j^4, with the fifth coefficient normalized to zero.
ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
JROOT = (0, 1, 0, 0)
RHO = (0, 0, 1, 0)
JJ = (1, 0, 1, 0)
JI = (0, -1, -1, 0)


def plus(a, b):
    return tuple(x+y for x, y in zip(a, b))


def scale(k, a):
    return tuple(k*x for x in a)


def minus(a, b):
    return plus(a, scale(-1, b))


def prod(a, b):
    c = [0]*5
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[(i+j) % 5] += x*y
    return tuple(c[i]-c[4] for i in range(4))


def bar(a):
    c = [0]*5
    for i, x in enumerate(a):
        c[-i % 5] = x
    return tuple(c[i]-c[4] for i in range(4))


def herm(a):
    return prod(a, bar(a))


def trace(a):
    return 4*a[0]-sum(a[1:])


def q(a):
    value = trace(herm(a))
    assert value % 2 == 0
    result = value//2
    assert 2*result == 5*sum(x*x for x in a)-sum(a)**2
    return result


def rp(a, n):
    result = ONE
    for _ in range(n):
        result = prod(result, a)
    return result


def representation(a):
    return tr([prod(a, tuple(row)) for row in eye(4)])


def even(a):
    return all(x % 2 == 0 for x in a)


def half(a):
    assert even(a)
    return tuple(x//2 for x in a)


def contact(a, b, reverse=False):
    if not even(minus(a, b)):
        return a, b, False
    s = half(plus(a, b))
    d = half(minus(a, b))
    rot = prod(bar(RHO) if reverse else RHO, d)
    return plus(s, rot), minus(s, rot), True


def collision(cell):
    a, b, c, d = cell
    md, rd = minus(a, b), minus(c, d)
    if not even(md) or not even(rd):
        return tuple(cell), 0
    m, r = half(md), half(rd)
    ms_, rs_ = half(plus(a, b)), half(plus(c, d))
    tag = 0
    theta = herm(JJ)
    if m != ZERO and herm(r) == prod(theta, herm(m)):
        m, r, tag = prod(JJ, m), prod(JI, r), 1
    elif r != ZERO and herm(m) == prod(theta, herm(r)):
        m, r, tag = prod(JI, m), prod(JJ, r), 2
    return (plus(ms_, m), minus(ms_, m), plus(rs_, r), minus(rs_, r)), tag


def blank(nx, ny):
    assert nx >= 2 and ny >= 2 and nx % 2 == ny % 2 == 0
    return [[ZERO for _ in range(4)] for _ in range(nx*ny)]


def freeze(field):
    return tuple(tuple(cell) for cell in field)


def pairs(nx, ny, p):
    for rail in range(4):
        if rail == 3:
            for y in range(ny):
                for x in range(p, nx, 2):
                    yield rail, x*ny+y, ((x+1) % nx)*ny+y
        else:
            for x in range(nx):
                for y in range(p, ny, 2):
                    yield rail, x*ny+y, x*ny+(y+1) % ny


def transport(field, p, nx, ny, reverse=False):
    out = [list(cell) for cell in field]
    events = []
    for rail, source, target in pairs(nx, ny, p):
        a, b = field[source][rail], field[target][rail]
        c, d, admitted = contact(a, b, reverse)
        out[source][rail], out[target][rail] = c, d
        dq = q(d)-q(b)
        dh = minus(herm(d), herm(b))
        assert plus(a, b) == plus(c, d)
        assert plus(herm(a), herm(b)) == plus(herm(c), herm(d))
        assert q(c)-q(a) == -dq
        events.append((rail, source, target, admitted, dq, dh))
    return freeze(out), tuple(events)


def account(field):
    m = r = h = ZERO
    for cell in field:
        m = plus(m, plus(cell[0], cell[1]))
        r = plus(r, plus(cell[2], cell[3]))
        for word in cell:
            h = plus(h, herm(word))
    return m, r, h, trace(h)//2


def tick(field, p, nx, ny):
    c, events = transport(field, p, nx, ny)
    entries = [collision(cell) for cell in c]
    b = tuple(v for v, _ in entries)
    tags = tuple(tag for _, tag in entries)
    assert account(field) == account(c) == account(b)
    undone_b = tuple(collision(cell)[0] for cell in b)
    undone_c, _ = transport(undone_b, p, nx, ny, True)
    assert undone_b == c and undone_c == freeze(field)
    return b, 1-p, c, tags, events


def opposite_carrier(gaps, static=ZERO):
    """All 16 O words of the 2x2 host; three gaps and one static center."""
    f = blank(2, 2)
    f[0][3], f[2][3] = gaps[0], scale(-1, gaps[0])
    f[1][3], f[3][3] = gaps[1], scale(-1, gaps[1])
    f[0][2], f[1][2] = gaps[2], scale(-1, gaps[2])
    f[2][2] = f[3][2] = static
    return freeze(f)


def flowing_carrier(words):
    """Three literal length-four travelling profiles on the 4x4 H3 torus."""
    f = blank(4, 4)
    for y, r in enumerate(words):
        f[y][3] = scale(2, r)
        f[8+y][3] = scale(-2, r)
    return freeze(f)


def native_audit_opposite(gaps, static=ZERO):
    start = opposite_carrier(gaps, static)
    field, p = start, 0
    h = scale(2, herm(static))
    for g in gaps:
        h = plus(h, scale(2, herm(g)))
    expected_account = (ZERO, scale(2, static), h, trace(h)//2)
    assert account(start) == expected_account
    for t in range(10):
        expected = opposite_carrier([prod(rp(RHO, t), g) for g in gaps], static)
        assert (field, p) == (expected, t % 2)
        field, p, c, tags, events = tick(field, p, 2, 2)
        assert tags == (0,)*4
        assert all(event[3] and event[4] == 0 and event[5] == ZERO for event in events)
        assert len(events) == 8
        assert account(field) == expected_account
        if any(g != ZERO for g in gaps):
            assert (field, p) != (start, 0) or t == 9
    assert (field, p) == (start, 0)
    return expected_account


def native_audit_flowing(words):
    start = flowing_carrier(words)
    field, p = start, 0
    totals = {}
    for t in range(10):
        if t % 2 == 0:
            assert field == flowing_carrier([prod(rp(RHO, t//2), r) for r in words])
        field, p, c, tags, events = tick(field, p, 4, 4)
        assert tags == (0,)*16
        assert all(event[3] for event in events)
        for rail, source, target, _, dq, dh in events:
            key = (rail, source, target)
            old_q, old_h = totals.get(key, (0, ZERO))
            totals[key] = (old_q+dq, plus(old_h, dh))
    assert (field, p) == (start, 0)
    w = minus(ONE, RHO)
    for (rail, source, _), (dq, dh) in totals.items():
        y = source % 4
        expected_h = scale(5, herm(prod(w, words[y]))) if rail == 3 and y < 3 else ZERO
        assert (dq, dh) == (trace(expected_h)//2, expected_h)
    return totals


def energy(v):
    return sum(Q(x)*x for x in v)/2


def incidence_flow(t, x):
    flow = [[Q(0) for _ in range(10)] for _ in range(6)]
    start = x
    for _ in range(5):
        new = mv(t, x)
        for i in range(6):
            for j in range(10):
                flow[i][j] += Q(D[i][j], 2)*(x[i]+new[i])*(x[6+j]+new[6+j])
        x = new
    assert x == start
    assert not any(map(sum, flow)) and not any(map(sum, tr(flow)))
    return flow


def audit():
    unit = eye(16)
    a = [[0]*6 + row for row in D]
    a += [[-x for x in row] + [0]*10 for row in tr(D)]
    t = mm(inv(ma(unit, a, -1)), ma(unit, a))
    t_inv = tr(t)
    assert power(t, 5) == unit and mm(t, t_inv) == unit
    half_step = mm(inv(ma(ms(2, unit), a, -1)), ma(ms(2, unit), a))
    assert power(half_step, 2) != t
    constraints = [[0]*6+row for row in tr(D3)]
    p = integers(tr([mv(power(t_inv, k), [4*int(i == row) for row in range(16)])
                     for i in range(3) for k in range(4)]))
    # The first twelve rows are square and nonsingular: certificate of rank12.
    left = [row+[Q(0)]*4 for row in inv(p[:12])]
    encoder = integers(ms(4, left))
    assert mm(left, p) == eye(12)
    assert mm(constraints, p) == [[0]*12 for _ in range(5)]
    r = block3(representation(rp(RHO, 2)))
    u = block3(representation(RHO))
    alpha = (-1, -2, 0, -2)
    assert mm(t, p) == mm(p, r)
    assert mm(power(t, 3), p) == mm(p, u)
    assert mm(a, p) == mm(p, block3(representation(alpha)))
    assert plus(bar(alpha), alpha) == ZERO
    assert prod(minus(ONE, alpha), rp(RHO, 2)) == plus(ONE, alpha)
    x_user = [2,0,0,0,0,0,0,0,2,0,2,2,2,2,0,0]
    g_user = mv(encoder, x_user)
    assert g_user == [2,0,0,0,2,4,0,4,0,0,0,0]
    assert mv(p, g_user) == [4*x for x in x_user]
    native_user = native_audit_opposite([tuple(g_user[i:i+4]) for i in range(0,12,4)])
    assert native_user == (ZERO, ZERO, (64,0,32,32), 96)
    assert energy(x_user) == 12
    # Whole 16D extension, including the unconstrained static four-dimensional part.
    static = [[0]*4 for _ in range(6)] + [row[:4] for row in D3]
    full = [x+y for x, y in zip(p, static)]
    full_inverse = inv(full)
    denom = lcm(*(v.denominator for row in full_inverse for v in row))
    assert denom == 20
    full_encoder = integers(ms(denom, full_inverse))
    rr = [row+[0]*4 for row in r] + [[0]*12+row for row in eye(4)]
    assert mm(t, full) == mm(full, rr)
    assert mm(full_encoder, full) == ms(20, eye(16))
    # Independent native tests on a spanning family and combinations; all-time
    # assertions rest on the displayed formula, not on this finite selection.
    basis_inputs = []
    for row in eye(12):
        gaps = [tuple(row[i:i+4]) for i in range(0, 12, 4)]
        basis_inputs.append(gaps)
    basis_inputs += [[(1,2,3,4),(2,-1,1,0),(4,0,-1,2)], [ZERO]*3]
    for gaps in basis_inputs:
        native_audit_opposite(gaps)
    for s in eye(4):
        native_audit_opposite([ZERO]*3, tuple(s))
    # An energy-preserving four-dimensional bridge for the supplied minimum witness.
    witness = [-1,0,-1,0,1,-1,-1,0,0,-1,-1,1,0,0,0,0]
    small = integers(tr([mv(power(t_inv, k), witness) for k in range(4)]))
    small_gram = mm(tr(small), small)
    assert small_gram == [[10*int(i == j)-2 for j in range(4)] for i in range(4)]
    assert mm(t, small) == mm(small, representation(rp(RHO, 2)))
    assert mm(power(t,3), small) == mm(small, representation(RHO))
    assert mv(constraints, witness) == [0]*5
    assert energy(witness) == 4
    small_flow = incidence_flow(t, witness)
    assert small_flow[0] == [Q(3,2),-2,Q(-3,2),0,2,0,0,0,0,0]
    small_native = native_audit_opposite([ONE,ZERO,ZERO])
    assert small_native[-1] == energy(witness) == 4
    # The equality E(small*g)=2q(g)=native Q is the exact Gram identity.
    for word in eye(4) + [[1,2,3,4], [-2,1,0,3]]:
        assert energy(mv(small, word)) == 2*q(tuple(word))
    # A different full-rank bridge ALSO transports the global metric.
    # This is not a no-go for energy matching; it is a choice of exact coding.
    reversed_witness = witness[:6] + [-x for x in witness[6:]]
    reversed_small = tr([mv(power(t_inv, k), reversed_witness) for k in range(4)])
    e3 = [int(i == 3) for i in range(16)]
    third = tr([mv(power(t_inv, k), e3) for k in range(4)])
    assert mm(tr(small), reversed_small) == [[0]*4 for _ in range(4)]
    assert mm(tr(small), third) == mm(tr(reversed_small), third) == [[0]*4 for _ in range(4)]
    assert mm(tr(reversed_small), reversed_small) == small_gram
    assert ms(8, mm(tr(third), third)) == small_gram
    metric_bridge = [v+w+z for v,w,z in zip(
        ms(Q(1,2),ma(small,reversed_small)),
        ms(Q(1,2),ma(small,reversed_small,-1)),ms(2,third))]
    metric_gram4 = [[5*int(i == j)-1 for j in range(4)] for i in range(4)]
    metric_gram = block3(metric_gram4)
    assert mm(tr(metric_bridge),metric_bridge) == metric_gram
    assert mm(t,metric_bridge) == mm(metric_bridge,r)
    assert mm(power(t,3),metric_bridge) == mm(metric_bridge,u)
    metric_left = mm(inv(metric_gram),tr(metric_bridge))
    assert mm(metric_left,metric_bridge) == eye(12)
    assert lcm(*(Q(v).denominator for row in metric_bridge for v in row)) == 2
    assert lcm(*(Q(v).denominator for row in metric_left for v in row)) == 10
    # Integral encoding at multiplier5 needs only x and Tx integral.
    # 5L = Z + R T, with both Z and R integral, is an exact certificate.
    rr_integral = [[0]*16 for _ in range(12)]
    for i in (0,4):
        rr_integral[i][1] = rr_integral[i][3] = 1
    for i in (2,3,6,7):
        rr_integral[i][0] = rr_integral[i][4] = 1
    rr_integral[8][0] = 2
    zz_integral = integers(ma(ms(5,metric_left),mm(rr_integral,t),-1))
    metric_user_g = mv(ms(5,metric_left),x_user)
    assert metric_user_g == [-4,-4,5,-7,2,4,1,3,-2,-2,0,-6]
    metric_user_g = [int(x) for x in metric_user_g]
    assert mv(metric_bridge,metric_user_g) == [5*x for x in x_user]
    metric_user_account = native_audit_opposite([tuple(metric_user_g[i:i+4]) for i in range(0,12,4)])
    assert metric_user_account[-1] == 50*energy(x_user) == 600
    # The matrix Gram identity proves Q_native = 50 E_Maxwell for all encoded
    # constrained states. It still leaves EVERY native local current zero.
    # The large bridge does NOT identify the original unit-mass energy and Q.
    same_q_words = [[(4,0,0,0),(4,0,0,0),ZERO], [(4,0,0,0),(0,4,0,0),ZERO]]
    equal_accounts, distinct_energies = [], []
    for words in same_q_words:
        equal_accounts.append(native_audit_opposite(words))
        encoded = [v for word in words for v in word]
        distinct_energies.append(energy([Q(v,4) for v in mv(p, encoded)]))
    assert equal_accounts[0] == equal_accounts[1] == (ZERO,ZERO,(64,0,0,0),128)
    assert distinct_energies == [16,12]
    # Three actual native circulating profiles, also covering rank12.
    flowing_p = integers(tr([mv(power(t, 3*k), [4*int(i == row) for row in range(16)])
                             for i in range(3) for k in range(4)]))
    assert mm(t, flowing_p) == mm(flowing_p, block3(representation(RHO)))
    assert mm(inv(flowing_p[:12]), flowing_p[:12]) == eye(12)
    words_a, words_b = [ONE,ONE,ZERO], [ONE,RHO,ZERO]
    currents_a, currents_b = native_audit_flowing(words_a), native_audit_flowing(words_b)
    assert currents_a == currents_b
    assert any(qval for qval, _ in currents_a.values())
    xa = mv(flowing_p, [v for word in words_a for v in word])
    xb = mv(flowing_p, [v for word in words_b for v in word])
    fa, fb = incidence_flow(t, xa), incidence_flow(t, xb)
    assert not any(any(row) for row in fa)
    assert fb[0] == [-8,7,-3,7,-3,0,0,0,0,0]
    assert account(flowing_carrier(words_a)) == account(flowing_carrier(words_b))
    return {
        "status": "NON-CANONICAL exploratory exact result; no physical identification",
        "source_heads": {"2346":"464e7af7142d40ced87e09fb61d5cb88d148f8a2",
                         "2358":"289d3280b27e9b86b6837906766e65812d010d1b",
                         "2360":"62d2bd4c75e0f9d89b1c874c96fd101e944181b7"},
        "T2_power5_identity": True,
        "T2_is_T1_squared": False,
        "dynamic_rank": 12,
        "native_host": {"nx":2,"ny":2,"ring_words":16,"matching_bit":1,
                        "independent_gaps":3,"occupied_words_generic":6,
                        "macro_ticks":2,"complete_period_nonstatic":10,
                        "native_integrated_q_and_H_currents":"identically zero"},
        "P": p, "encoder_4_left_inverse":encoder,
        "user_encoding":g_user,"user_native_accounts":native_user,
        "whole_16D_encoder_multiplier":20,
        "small_energy_preserving_bridge":small,
        "small_gram":small_gram,"small_Maxwell_flow":small_flow,
        "metric_bridge":metric_bridge,
        "metric_left_inverse":metric_left,
        "metric_encoding_integrality_Z":zz_integral,
        "metric_encoding_integrality_R":rr_integral,
        "metric_user_encoding":metric_user_g,
        "metric_user_native_account":metric_user_account,
        "metric_energy_identity":"Q_native=50 E_Maxwell for g=5Lx; E(Bg)=sum q(g_i)",
        "large_bridge_same_native_accounts":equal_accounts[0],
        "large_bridge_distinct_Maxwell_energies":distinct_energies,
        "flowing_host":{"nx":4,"ny":4,"ring_words":64,"matching_bit":1,
                        "independent_profiles":3,"occupied_words_even_cut_generic":6,
                        "occupied_words_intermediate_generic":12},
        "flowing_same_native_current_Q_per_active_bond":25,
        "flowing_same_native_accounts":account(flowing_carrier(words_a)),
        "flowing_Maxwell_current_A_is_zero":True,
        "flowing_Maxwell_current_B_first_row":fb[0],
        "scope":"literal H3 F^2 implements a supplied rational conjugate of T2; "
                "encoding, preparation, physical current, topology selection and native U bridge are not derived",
    }


def serialize(v):
    if isinstance(v, Q):
        return int(v) if v.denominator == 1 else str(v)
    if isinstance(v, dict):
        return {key:serialize(value) for key,value in v.items()}
    if isinstance(v, (tuple,list)):
        return [serialize(x) for x in v]
    return v


if __name__ == "__main__":
    print(json.dumps(serialize(audit()),sort_keys=True,indent=2))
