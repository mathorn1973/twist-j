"""Direct vacuum spectral projectors on the neutral electric support, stdlib only."""

from collections import Counter
from fractions import Fraction
from itertools import product


def multiply(a, b):
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def trprod(a, b):
    return sum(value*b[j][i] for i, row in enumerate(a) for j, value in enumerate(row))


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def scale(a, k):
    return [[k*x for x in row] for row in a]


def shifted(f, site, amount):
    g = list(f)
    g[site] = (g[site]-amount) % 5
    g[(site+1) % 4] = (g[(site+1) % 4]+amount) % 5
    return tuple(g)


def multiply_mode(table, atoms):
    new = Counter()
    for f, coefficient in table.items():
        for site, amount, weight in atoms:
            new[shifted(f, site, amount)] += coefficient*weight
    return new


def source_matrices(states, source):
    spatial = Counter({(0, 0, 0, 0): 1})
    for j in range(4):
        spatial = multiply_mode(spatial, [(j, 0, 2), (j, 1, 1), (j, -1, 1)])
    modes = [(j, s, s*v) for j, v in enumerate(source) for s in (-1, 1)]
    first = multiply_mode(spatial, modes)
    second = multiply_mode(first, modes)
    def matrix(table):
        return [[table[tuple((x-y) % 5 for x, y in zip(a, b))]*2**b.count(0)
                 for b in states] for a in states]
    return tuple(matrix(table) for table in (spatial, first, second))


def projector8(states, k, parity):
    """Eight times the real projector; k=1 contains both conjugate momenta."""
    where = {v: i for i, v in enumerate(states)}
    weights = ((1, 1, 1, 1), (2, 0, -2, 0), (1, -1, 1, -1))[k]
    pro = [[0]*len(states) for _ in states]
    for i, a in enumerate(states):
        for j, weight in enumerate(weights):
            b = a[j:]+a[:j]
            pro[i][where[b]] += weight
            pro[i][where[tuple(-v for v in b)]] += weight*parity
    assert multiply(pro, pro) == scale(pro, 8)
    return pro


def coefficients(traces):
    c = [1]
    for n in range(1, len(traces)+1):
        a = -sum(c[n-j]*traces[j-1] for j in range(1, n+1))
        assert a % n == 0
        c.append(a//n)
    return c


def point(x):
    return Fraction(x), Fraction(x)


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def neg(a):
    return -a[1], -a[0]


def mul(a, b):
    values = [x*y for x in a for y in b]
    return min(values), max(values)


def div(a, b):
    assert b[0]*b[1] > 0
    return mul(a, (1/b[1], 1/b[0]))


def poly(c, x):
    result = 0
    for v in c:
        result = result*x+v
    return result


def all_roots(c, bound):
    windows = []
    for i in range(bound):
        v = poly(c, i)
        if v == 0:
            windows.append(point(i))
        elif v*poly(c, i+1) < 0:
            l, u = Fraction(i), Fraction(i+1)
            for _ in range(164):
                z = (l+u)/2
                if poly(c, z) == 0:
                    l = u = z
                    break
                if poly(c, z)*v>0:
                    l = z
                else:
                    u = z
            windows.append((l, u))
    assert len(windows) == len(c)-1
    return windows


def spectral_data(projector, powers, multiplicity, row_bound):
    norm = 8*multiplicity
    traces = [trprod(projector, power) for power in powers[:6]]
    assert all(t % norm == 0 for t in traces)
    dimension = traces[0]//norm
    c = coefficients([t//norm for t in traces[1:dimension+1]])
    return c, all_roots(c, row_bound)


def adj(c, x):
    """Ascending coefficients of (p(t)-p(x))/(t-x), with interval x."""
    a = [point(1)]
    for coefficient in c[1:-1]:
        a.append(add(point(coefficient), mul(x, a[-1])))
    return list(reversed(a))


def at_interval(c, x):
    v = point(0)
    for a in c:
        v = add(mul(v, x), point(a))
    return v


def dot(a, b):
    total = point(0)
    for x, y in zip(a, b):
        total = add(total, mul(x, y))
    return total


def pow_interval(x, n):
    assert x[0] >= 0
    return x[0]**n, x[1]**n


def cell(x, digits):
    l, u = x
    a = (l*10**digits).__floor__()
    b = (u*10**digits).__ceil__()
    assert b-a == 1 and Fraction(a, 10**digits) < l and u < Fraction(b, 10**digits)
    return a


def audit(k, src, lag, expected_roots, expected_atoms, expected_speed):
    states = [e for e in product((-1, 0, 1), repeat=4) if sum(e) == 0]
    assert len(states) == 19
    M, J, H = source_matrices(states, src)
    n = len(states)
    power = [[[int(i==j) for j in range(n)] for i in range(n)]]
    for _ in range(lag):
        power.append(multiply(power[-1], M))
    bound = max(map(sum, M))+1
    q0, qk = projector8(states, 0, 1), projector8(states, k, -1)
    c0, r0 = spectral_data(q0, power, 1, bound)
    ck, rk = spectral_data(qk, power, 2 if k == 1 else 1, bound)
    assert c0 == [1, -655, 48124, -1005552, 6642624, -9123840]
    assert ck == ([1, -170, 3040, -13600] if k == 1 else [1, -101, 404])
    alpha = r0[-1]
    vac = adj(c0, alpha)
    even = [multiply(q0, p) for p in power[:len(vac)]]
    den = dot(vac, [point(trprod(H, p)) for p in even])
    odd = [multiply(J, multiply(qk, multiply(p, J))) for p in power[:len(rk)]]
    table = [dot(vac, [point(trprod(o, e)) for e in even]) for o in odd]
    weights, ratios = [], []
    deriv = [x*(len(ck)-1-i) for i, x in enumerate(ck[:-1])]
    for beta in rk:
        ratios.append(div(beta, alpha))
        num = dot(adj(ck, beta), table)
        weights.append(div(num, mul(point(8), mul(beta, mul(den, at_interval(deriv, beta))))))
    contact = point(1)
    for value in weights:
        contact = add(contact, neg(value))
    weights = [contact]+weights
    assert all(0<a<=b<1 for a,b in weights)
    assert [cell(r, 12) for r in ratios] == expected_roots
    assert [cell(v, 10) for v in weights] == expected_atoms
    r = ratios[-1]
    v2 = div(pow_interval(add(point(1), neg(r)), 2), mul(point(2*k), r))
    assert cell(v2, 9) == expected_speed

    # Fresh direct lag identity uses neither the odd projector nor its roots.
    span = multiply(J, multiply(power[lag-1], J))
    direct = div(dot(vac, [point(trprod(span, e)) for e in even]),
                 mul(den, pow_interval(alpha, lag)))
    recon = dot(weights[1:], [pow_interval(r, lag) for r in ratios])
    assert 0 < direct[0] and max(direct[0],recon[0]) <= min(direct[1],recon[1])
    assert max(direct[1],recon[1])-min(direct[0],recon[0]) < Fraction(1, 10**32)
    print('k index', k, 'ratios / 1e-12 lower cells', *expected_roots)
    print('contact then positive weights / 1e-10 lower cells', *expected_atoms)
    print('squared velocity / 1e-9 lower cell', expected_speed, 'lag', lag, 'direct agreement < 1e-32')
    return v2


a = audit(1, (2,-3,-2,3), 19, [12907615297,21249525425,261904368638],
          [173124118,18351985,116529310,9691994585], 1040045960)
b = audit(2, (-7,7,-7,7), 23, [7266328986,168629038340],
          [221979511,5008492,9773011996], 1024701443)
assert b[1] < a[0]
