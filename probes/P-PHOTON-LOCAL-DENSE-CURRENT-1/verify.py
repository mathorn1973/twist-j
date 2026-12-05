"""Exact prospective controls for the local Born large-deviation theorem."""

from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import product


def shifted(p, i, step):
    return p[:i] + (p[i]+step,) + p[i+1:]


def neighbours(p):
    return [shifted(p, i, step) for i in range(2) for step in (-1, 1)]


def nonzero(c):
    return {key: value for key, value in c.items() if value}


def bd(chain):
    result = Counter()
    for (p, axes), n in chain.items():
        for j, a in enumerate(axes):
            face = axes[:j] + axes[j+1:]
            result[shifted(p, a, 1), face] += n * (-1)**j
            result[p, face] -= n * (-1)**j
    return nonzero(result)


def all_mod_five_nullvectors(rows, size):
    matrix = [list(row) for row in rows]
    pivots = []
    for col in range(size):
        r = len(pivots)
        idx = next((k for k in range(r, len(matrix)) if matrix[k][col] % 5), None)
        if idx is None:
            continue
        matrix[r], matrix[idx] = matrix[idx], matrix[r]
        inv = pow(matrix[r][col] % 5, -1, 5)
        matrix[r] = [v*inv % 5 for v in matrix[r]]
        for k, row in enumerate(matrix):
            if k != r and row[col] % 5:
                m = row[col] % 5
                matrix[k] = [(x-m*y) % 5 for x, y in zip(row, matrix[r])]
        pivots.append(col)
    free = [j for j in range(size) if j not in pivots]
    assert len(free) == 5
    for freevals in product(range(5), repeat=len(free)):
        v = [0]*size
        for j, value in zip(free, freevals):
            v[j] = value
        for r, j in enumerate(pivots):
            v[j] = -sum(matrix[r][k]*v[k] for k in free) % 5
        if all(x in (0, 1, 4) for x in v):
            yield tuple(-1 if x == 4 else x for x in v)


def power_two(k):
    return Fraction(2)**k


def finite_born_control():
    core = ((0, 0, 0, 0), (0, 1))
    atom = Counter({core: 1})
    for axis, step in product((2, 3), (-1, 1)):
        lower = shifted(core[0], axis, min(0, step))
        cup = Counter(bd({(lower, (0, 1, axis)): step}))
        cup[core] += 1
        atom.update(nonzero(cup))
    atom = nonzero(atom)
    spectator = bd({((0, 0, 1, 0), (0, 1, 2)): 1})
    faces = sorted(set(atom) | set(spectator))
    incident = [bd({f: 1}) for f in faces]
    edges = sorted(set().union(*incident))
    rows = [[d.get(e, 0) for d in incident] for e in edges]
    assert len(atom) == 21 and len(faces) == 26 and len(set(atom) & set(spectator)) == 1
    basis = list(all_mod_five_nullvectors(rows, len(faces)))
    sources = [{j: (-1)**j for j in range(i, len(faces), 5+i)} for i in (0, 1, 3)]
    moment = [Fraction(0) for _ in sources]
    masks = [set(range(0, len(faces), 3)), {j for j, f in enumerate(faces) if f in atom}]
    zeros = [0, 0]
    weight_sum = plus = minus = 0
    target = bd({core: 5})
    atoms = tuple(atom.get(f, 0) for f in faces)
    states = set(basis)
    for v in basis:
        weight = 1 << (len(faces)-sum(map(abs, v)))
        weight_sum += weight
        boundary = {e: sum(a*b for a, b in zip(row, v)) for e, row in zip(edges, rows)}
        plus += weight * (nonzero(boundary) == target)
        minus += weight * (nonzero(boundary) == {e: -n for e, n in target.items()})
        for k, h in enumerate(sources):
            moment[k] += weight*power_two(sum(s*v[j] for j, s in h.items()))
        for k, mask in enumerate(masks):
            if all(v[j] == 0 for j in mask):
                zeros[k] += weight
                if k == 1:
                    assert tuple(x+y for x, y in zip(v, atoms)) in states
    assert plus == minus > 0 and plus*(1 << len(atom)) >= zeros[1]
    assert all(z*(1 << len(mask)) >= weight_sum for z, mask in zip(zeros, masks))
    assert all(0 < m <= weight_sum*Fraction(5, 4)**len(h) for m, h in zip(moment, sources))
    print('G1 full finite Born controls', len(basis), 'native states; plus-current probability', Fraction(plus, weight_sum))


def div(flux):
    out = Counter()
    for (p, q), v in flux.items():
        out[p] += v
        out[q] -= v
    return nonzero(out)


def collector(g, box):
    lattice = set(box) | set().union(*(set(neighbours(p)) for p in box))
    start, end = ('start',), ('end',)
    residual = defaultdict(Counter)
    for p in sorted(lattice):
        residual[p][end] = 2
        for q in neighbours(p):
            if q in lattice:
                residual[p][q] = 1
    for p, n in g.items():
        residual[start][p] = n
    needed = sum(g.values())
    sent = 0
    while sent < needed:
        back = {start: None}
        queue = deque([start])
        while queue and end not in back:
            p = queue.popleft()
            for q, val in residual[p].items():
                if val and q not in back:
                    back[q] = p
                    queue.append(q)
        if end not in back:
            return None
        p, amount = end, needed - sent
        while p != start:
            q = back[p]
            amount = min(amount, residual[q][p])
            p = q
        p = end
        while p != start:
            q = back[p]
            residual[q][p] -= amount
            residual[p][q] += amount
            p = q
        sent += amount
    a = nonzero({p: 2-residual[p][end] for p in lattice})
    b = nonzero({(p, q): 1-residual[p][q] for p in lattice for q in neighbours(p) if q in lattice and p < q})
    assert all(g.get(p, 0) == a.get(p, 0)+div(b).get(p, 0) for p in lattice)
    return a, b


def test_cuts():
    box = tuple(product(range(2), range(3)))
    masks = [{p for i, p in enumerate(box) if bits >> i & 1} for bits in range(1 << len(box))]
    caps = [2*len(U)+sum(q not in U for p in U for q in neighbours(p)) for U in masks]
    ok = 0
    for occupied in masks:
        feasible = all(5*len(occupied & U) <= k for U, k in zip(masks, caps))
        g = {p: 5 for p in occupied}
        assert (collector(g, box) is not None) == feasible
        ok += feasible
    assert 0 < ok < len(masks)
    print('G2 exact cuts versus directed integer transshipment;', ok, 'feasible of', len(masks))


def ring_lift():
    L = 8
    box = set(product(range(L), repeat=2))
    g = {p: 5 for p in box if (2*p[0]-p[1]+3) % 5 in (0, 2) and p != (2, 2)}
    a, b = collector(g, box)
    D = {p for p, v in a.items() if v == 2}
    M = L+3
    def translated(h):
        return {shifted(p, 1, h): 1 for p in D}
    def difference(f, h):
        return nonzero({x: f.get(x, 0)-h.get(x, 0) for x in set(f)|set(h)})
    base = {p: 1 for p in a}
    assert not (set(base) & set(translated(M)))
    base.update(translated(M))
    profiles = [base] + [difference(translated(j), translated(0)) for j in range(M, -1, -1)]
    field = {}
    for j in range(M+1):
        if j == 0:
            flux = b
        else:
            h = M-j+1
            flux = {(shifted(p, 1, h-1), shifted(p, 1, h)): 1 for p in D}
        coords = range(-j, j+1)
        sq = {((x, y), (0, 1)): 1 for x, y in product(coords, repeat=2)}
        for (x, y), _ in sq:
            if max(abs(x), abs(y)) == j:
                for zt, v in profiles[j].items():
                    field[(x, y)+zt, (0, 1)] = v
        for (xy, axes), v in bd(sq).items():
            for (p, q), d in flux.items():
                ax = 2 if p[0] != q[0] else 3
                f = xy+p, axes+(ax,)
                assert f not in field
                field[f] = v*d
    assert all(abs(n) == 1 for n in field.values())
    goal = bd({((0, 0)+p, (0, 1)): n for p, n in g.items()})
    assert bd(field) == goal
    E = sum(g.values()) - L*L
    R = E // (4*L)
    assert E > 0 and R >= 1
    for r in range(1, R+1):
        for x in range(-r, r+1):
            for y in {r-abs(x), abs(x)-r}:
                value = sum(field.get(((x, y)+zt, (0, 1)), 0) for zt in box)
                assert -value >= E-4*L*r
    print('G3 native entire 4D current;', len(g), 'sources;', len(field), 'ternary faces; local cone passed')


def constants():
    for m in (1, 3, 7, 11):
        L, e = 40*m, Fraction(1, 2)
        E = int(e*L**2)
        R = E//(4*L)
        shell = sum(Fraction(4*r*(E-4*L*r)**2, 2*L**2) for r in range(1, R+1))
        grid = sum(Fraction((E-4*L*(abs(x)+abs(y)))**2, 2*L**2)
                   for x,y in product(range(-R, R+1), repeat=2) if 0 < abs(x)+abs(y) <= R)
        assert grid == shell == e**4*L**4/96-e**2*L**2/6
    n = 160
    partial = sum(Fraction(1, 4*(2*k+1)*(2*k+2)*(2*k+3)*(2*k+4)) for k in range(n))
    tail = Fraction(1, 192*(n-1)**3)
    loglower = 2*sum(Fraction(1, (2*k+1)*3**(2*k+1)) for k in range(30))
    logupper = loglower + Fraction(9, 4*61*3**61)
    assert partial < (8*loglower-5)/48 < (8*logupper-5)/48 < partial+tail
    print('G4 radial grid, exact finite-size correction and endpoint rate interval passed')


if __name__ == '__main__':
    finite_born_control()
    test_cuts()
    ring_lift()
    constants()
