"""NON-CANONICAL exact arithmetic and unchanged H3 law for the current bridge.
Derived from the separately written verify_native_bridge.py; no import-time execution.
Python standard library only.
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
