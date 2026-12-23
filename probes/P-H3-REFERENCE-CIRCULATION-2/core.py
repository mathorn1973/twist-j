# SPDX-License-Identifier: Apache-2.0
"""Literal integer H3, with exact native contact currents. No external inputs."""

from functools import lru_cache

ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
j = (0, 1, 0, 0)
RHO = (0, 0, 1, 0)
J = (1, 0, 1, 0)
INVJ = (0, -1, -1, 0)
PHI = (0, 0, -1, -1)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def scale(n, a):
    return tuple(n*x for x in a)


@lru_cache(maxsize=131072)
def mul(a, b):
    c = [0]*7
    for k, x in enumerate(a):
        for l, y in enumerate(b):
            c[k+l] += x*y
    for k in range(6, 3, -1):
        for l in range(1, 5):
            c[k-l] -= c[k]
    return tuple(c[:4])


def conj(a):
    a0, a1, a2, a3 = a
    return a0-a1, -a1, a3-a1, a2-a1


@lru_cache(maxsize=131072)
def h(a):
    return mul(a, conj(a))


def trace(a):
    return 4*a[0]-sum(a[1:])


@lru_cache(maxsize=131072)
def q(a):
    numerator = 5*sum(x*x for x in a)-sum(a)**2
    assert numerator % 2 == 0
    return numerator//2


def power(a, n):
    if n < 0:
        assert h(a) == ONE
        return power(conj(a), -n)
    result = ONE
    while n:
        if n & 1:
            result = mul(result, a)
        a = mul(a, a)
        n //= 2
    return result


THETA = h(J)


def even(a):
    return all(x % 2 == 0 for x in a)


def half(a):
    assert even(a), ('nonintegral half', a)
    return tuple(x//2 for x in a)


def blank(nx, ny):
    assert nx >= 2 and ny >= 2 and nx % 2 == ny % 2 == 0
    return [[ZERO for _ in range(4)] for _ in range(nx*ny)]


def freeze(field):
    return tuple(tuple(tuple(word) for word in cell) for cell in field)


@lru_cache(maxsize=131072)
def pair(a, b, backwards=False):
    difference = sub(a, b)
    if not even(difference):
        return a, b, False
    center, gap = half(add(a, b)), half(difference)
    rotation = conj(RHO) if backwards else RHO
    rotated = mul(rotation, gap)
    return add(center, rotated), sub(center, rotated), True


def transport(field, p, nx, ny, backwards=False):
    assert len(field) == nx*ny and p in (0, 1)
    out = [list(cell) for cell in field]
    flux = []
    for rail in range(4):
        if rail == 3:
            pairs = ((((p+2*k) % nx)*ny+y,
                      ((p+2*k+1) % nx)*ny+y)
                     for y in range(ny) for k in range(nx//2))
        else:
            pairs = ((x*ny+(p+2*k) % ny,
                      x*ny+(p+2*k+1) % ny)
                     for x in range(nx) for k in range(ny//2))
        for source, target in pairs:
            before_a, before_b = field[source][rail], field[target][rail]
            a, b, admitted = pair(before_a, before_b, backwards)
            out[source][rail], out[target][rail] = a, b
            dh = sub(h(b), h(before_b))
            dq = q(b)-q(before_b)
            flux.append((source, target, rail, dh, dq, admitted))
    return freeze(out), tuple(flux)


@lru_cache(maxsize=65536)
def collision(cell):
    r0, r2, clk, corr = cell
    md, rd = sub(r0, r2), sub(clk, corr)
    if not even(md) or not even(rd):
        return cell, 0
    d, f = half(md), half(rd)
    mc, fc = half(add(r0, r2)), half(add(clk, corr))
    tag = 0
    if d != ZERO and h(f) == mul(THETA, h(d)):
        d, f, tag = mul(J, d), mul(INVJ, f), 1
    elif f != ZERO and h(d) == mul(THETA, h(f)):
        d, f, tag = mul(INVJ, d), mul(J, f), 2
    return (add(mc, d), sub(mc, d), add(fc, f), sub(fc, f)), tag


def scatter(field):
    values = tuple(collision(cell) for cell in field)
    return tuple(x[0] for x in values), tuple(x[1] for x in values)


def step(field, p, nx, ny):
    field = freeze(field)
    c, flux = transport(field, p, nx, ny)
    b, tags = scatter(c)
    return {'c': c, 'b': b, 'p': 1-p, 'tags': tags, 'flux': flux}


def inverse(field, next_p, nx, ny):
    before_b, _ = scatter(freeze(field))
    before_c, _ = transport(before_b, 1-next_p, nx, ny, True)
    return before_c, 1-next_p


def account(field):
    matter = radiation = hermitian = ZERO
    scalar = 0
    for r0, r2, clk, corr in field:
        matter = add(matter, add(r0, r2))
        radiation = add(radiation, add(clk, corr))
        for word in (r0, r2, clk, corr):
            hermitian = add(hermitian, h(word))
            scalar += q(word)
    assert 2*scalar == trace(hermitian)
    return matter, radiation, hermitian, scalar


def site_h(field):
    result = []
    for cell in field:
        total = ZERO
        for word in cell:
            total = add(total, h(word))
        result.append(total)
    return tuple(result)


def site_q(field):
    return tuple(sum(q(word) for word in cell) for cell in field)


def audit_step(field, p, nx, ny):
    field = freeze(field)
    result = step(field, p, nx, ny)
    ac = account(field)
    assert account(result['c']) == ac, ('C account', p)
    assert account(result['b']) == ac, ('B account', p)
    assert inverse(result['b'], result['p'], nx, ny) == (field, p), 'inverse'
    hs = site_h(field)
    hc = site_h(result['c'])
    hb = site_h(result['b'])
    delta_h = [ZERO]*len(field)
    delta_q = [0]*len(field)
    for source, target, rail, dh, dq, admitted in result['flux']:
        assert trace(dh) == 2*dq
        assert dq % 5 == 0, ('native contact current is not divisible by five', dq)
        assert sub(h(result['c'][source][rail]), h(field[source][rail])) == neg(dh)
        assert add(field[source][rail], field[target][rail]) == add(
            result['c'][source][rail], result['c'][target][rail])
        if not admitted:
            assert dh == ZERO and dq == 0
        delta_h[source] = sub(delta_h[source], dh)
        delta_h[target] = add(delta_h[target], dh)
        delta_q[source] -= dq
        delta_q[target] += dq
    assert tuple(sub(v, u) for u, v in zip(hs, hc)) == tuple(delta_h), 'local H continuity'
    assert hb == hc, 'B preserves each whole-site H'
    assert tuple(v-u for u, v in zip(site_q(field), site_q(result['b']))) == tuple(delta_q)
    undone_c, undo_tags = scatter(result['b'])
    assert undone_c == result['c']
    assert undo_tags == tuple(3-t if t else 0 for t in result['tags'])
    return result
