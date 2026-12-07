"""Finite exact audits of two-readout planar magnetometry; standard library only."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import isqrt


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def mul(x, y):
    return x[0] * y[0] + 5*x[1]*y[1], x[0]*y[1] + x[1]*y[0]


def sign(x):
    a, b = x
    if not b:
        return (a > 0) - (a < 0)
    if b < 0:
        return -sign((-a, -b))
    return 1 if a >= 0 or 5*b*b > a*a else -1


W = ((8, 0), (3, 1), (3, -1), (3, -1), (3, 1))
U = ((0, 0), (1, 0), (0, 1), (0, -1), (-1, 0))
DIMS = (3, 5, 4, 6)
PLANES = tuple(combinations(range(4), 2))


def step(x, i):
    y = list(x)
    y[i] = (y[i] + 1) % DIMS[i]
    return tuple(y)


def edges(x, ij):
    i, j = ij
    return ((x, i), 1), ((step(x, i), j), 1), ((step(x, j), i), -1), ((x, j), -1)


def circle(n):
    extra = ((n+4)//5)*5 - n
    assert 0 <= extra <= n
    out = [0]
    for j in range(n):
        out.append((out[-1]+1+(j < extra)) % 5)
    assert out[-1] == 0
    return out[:-1]


def conditional():
    sites = list(product(*(range(n) for n in DIMS)))
    faces = {(x, ij): edges(x, ij) for x in sites for ij in PLANES}
    incident = defaultdict(set)
    for p, entries in faces.items():
        for e, v in entries:
            incident[e].add(p)
    coords = list(map(circle, DIMS))

    def color(x, ij):
        return sum((-1 if j == ij[1] else 1)*coords[j][y] for j, y in enumerate(x)) % 5
    for ij in PLANES:
        occupied = [set() for _ in range(5)]
        for x in sites:
            affected = incident[x, ij[0]] | incident[x, ij[1]]
            c = color(x, ij)
            assert len(affected) == 11 and occupied[c].isdisjoint(affected)
            occupied[c].update(affected)

    ij = (0, 1)
    plane = [x for x in sites if x[2:] == (2, 4)]
    anchors = [x for x in plane if color(x, ij) == 3]
    assert len(anchors) == 3
    pairs = [((x, 0), (x, 1)) for x in anchors]
    free = [e for pair in pairs for e in pair]
    base = {(x, i): (11*x[(i+1)%4]**2 + (3+i)*x[i]*x[(i+2)%4]
                        + 13*x[3] + 2*i*x[0] + 1) % 5 for x in sites for i in range(4)}
    for e in free:
        base[e] = 0

    groups = [incident[e] | incident[f] for e, f in pairs]
    variable = sorted(set.union(*groups))
    assert len(variable) == 33
    constant = {p: sum(base[e]*sg for e, sg in entries) % 5 for p, entries in faces.items()}
    terms = {p: [(free.index(e), sg) for e, sg in faces[p] if e in free] for p in variable}
    fields = {
        'closed': {(x, ij): 1 for x in plane},
        'open': {(x, ij): (-1 if (3*x[0]+x[1]) % 4 == 2 else 1)
                 for x in plane if x in anchors or (x[0]+2*x[1]) % 4}
    }
    boundaries = {}
    external = {}
    for kind, field in fields.items():
        chain = Counter()
        for p, sg in field.items():
            for e, a in faces[p]:
                chain[e] += sg*a
        boundaries[kind] = [chain[e] % 5 for e in free]
        external[kind] = sum(v*base[e] for e, v in chain.items()) % 5
        assert (kind == 'closed') == all(v % 5 == 0 for v in chain.values())
    direct = {kind: defaultdict(lambda: (0, 0)) for kind in fields}
    independent = {}
    for kind, field in fields.items():
        start = (0, 0)
        for p, sg in field.items():
            if p not in terms:
                start = add(start, U[sg*constant[p] % 5])
        hist = {start: (1, 0)}
        for j, group in enumerate(groups):
            table = defaultdict(lambda: (0, 0))
            for a, b in product(range(5), repeat=2):
                assigned = {2*j: a, 2*j+1: b}
                w, u = (1, 0), (0, 0)
                for p in group:
                    f = (constant[p]+sum(sg*assigned[k] for k, sg in terms[p])) % 5
                    w = mul(w, W[f])
                    if p in field:
                        u = add(u, U[field[p]*f % 5])
                table[u] = add(table[u], w)
            nxt = defaultdict(lambda: (0, 0))
            for u, w in hist.items():
                for v, z in table.items():
                    key = add(u, v)
                    nxt[key] = add(nxt[key], mul(w, z))
            hist = nxt
        independent[kind] = dict(hist)
    for v in product(range(5), repeat=6):
        w = (1, 0)
        reading = {p: (constant[p]+sum(sg*v[k] for k, sg in terms[p])) % 5 for p in variable}
        for f in reading.values():
            w = mul(w, W[f])
        assert sign(w) > 0
        for kind, field in fields.items():
            u = (0, 0)
            for p, sg in field.items():
                u = add(u, U[sg*reading.get(p, constant[p]) % 5])
            observed = external[kind]+sum(s*n for s, n in zip(boundaries[kind], v))
            assert (u[0]+2*u[1]-observed) % 5 == 0
            direct[kind][u] = add(direct[kind][u], w)
    assert all(dict(direct[s]) == independent[s] for s in fields)
    counts = [len(direct[s]) for s in ('closed', 'open')]
    print('G01 periodic colors and nonflat physical conditional: 6 directions, 15625 assignments, cell counts', *counts)


def aliases():
    n = 55
    rows = [(0, 0), (1, 0), (0, 1), (0, -1), (-1, 0)]
    jac = [tuple(rows[j-1][k]+rows[(j+1)%5][k]-2*rows[j][k] for k in range(2))
           for j in range(5)]
    a = sum(x*x for x, y in jac)
    b = sum(x*y for x, y in jac)
    d = sum(y*y for x, y in jac)
    assert a*d-b*b == 100
    zeros = {(u, v) for u, v in product(range(n), repeat=2)
             if all((x*u+y*v) % n == 0 for x, y in jac)}
    assert zeros == {(11*k, 22*k % 55) for k in range(5)}
    hist = Counter()
    for x, y in product(range(-11, 12), range(-8, 11)):
        hist[(x+2*y)%5] += (x+3*y)**2 + (2*x-y+7)**2 + 19
    assert len(set(hist.values())) > 1
    for s in range(5):
        exponents = Counter()
        for k, j in product(range(5), repeat=2):
            exponents[k*(j-s)%5] += hist[j]
        assert [exponents[r]-exponents[4] for r in range(4)] == [5*hist[s], 0, 0, 0]
    print('G02 folded frequency lattice: rank 2, Gram determinant 100, 5/3025 harmonics, all residue transforms exact')


def arithmetic():
    count = 0
    scale = 10**12
    sqrtlo = isqrt(5*scale*scale)
    for a, b, d in [(2, 1, 1), (-1, 1, 2)]:
        for x, y in product(range(-41, 39), range(-31, 45)):
            if x == 0 and y == 0:
                continue
            u, v = d*x+a*y, b*y
            norm = u*u-5*v*v
            assert norm % (d*d) == 0 and abs(norm) >= d*d
            assert sign((u, v)) != 0
            count += 1
        for n in range(1, 294):
            nearest = (2*n*(a*scale+b*sqrtlo)+d*scale)//(2*d*scale)
            u, v = n*a-d*nearest, n*b
            s = sign((u, v))
            assert sign((d-2*s*u, -2*s*v)) >= 0
            assert sign((8*n*s*u-d, 8*n*s*v)) >= 0
            assert (u*u-5*v*v) % (d*d) == 0
    print('G03 native irrational readout norms:', count, 'nonzero integer differences, 586 exact separation checks')


if __name__ == '__main__':
    conditional()
    aliases()
    arithmetic()
