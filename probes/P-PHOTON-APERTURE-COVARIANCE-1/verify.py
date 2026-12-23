"""Exact local spanning, conditioned covariance, aperture and source controls."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product


def clean(c):
    return {f: n for f, n in c.items() if n}


def shift(p, a, step, L=None):
    q = list(p)
    q[a] += step
    if L:
        q[a] %= L[a]
    return tuple(q)


def boundary(chain, L=None):
    out = Counter()
    for (p, axes), n in chain.items():
        for j, a in enumerate(axes):
            sides = axes[:j] + axes[j+1:]
            out[shift(p, a, 1, L), sides] += n*(-1)**j
            out[p, sides] -= n*(-1)**j
    return clean(out)


def atom(p, axes, L=None):
    base = p, axes
    cups = []
    cube_bds = []
    for transverse in (a for a in range(4) if a not in axes):
        for side in (-1, 1):
            dirs = tuple(sorted(axes+(transverse,)))
            corner = shift(p, transverse, min(side, 0), L)
            cube = boundary({(corner, dirs): 1}, L)
            orient = -cube[base]
            cube = {f: orient*v for f, v in cube.items()}
            assert cube[base] == -1
            cube_bds.append(cube)
            cup = Counter(cube)
            cup[base] += 1
            cups.append(clean(cup))
    m = Counter({base: 1})
    for s in cups:
        m.update(s)
    assert len(m) == 21 and all(abs(v) == 1 for v in m.values())
    reconstructed = Counter({base: 5})
    for s in cube_bds:
        reconstructed.update(s)
    assert clean(reconstructed) == m and boundary(m, L) == boundary({base: 5}, L)
    return dict(m), cups


def packing(L):
    blocks = []
    touching = defaultdict(set)
    for p in product(*map(range, L)):
        for axes in combinations(range(4), 2):
            m, _ = atom(p, axes, L)
            edges = set().union(*(set(boundary({f: 1}, L)) for f in m))
            index = len(blocks)
            blocks.append((p, edges))
            for e in edges:
                touching[e].add(index)
    colours = {}
    maxconf = 0
    for i, (p, edges) in enumerate(blocks):
        conflicts = set().union(*(touching[e] for e in edges))
        maxconf = max(len(conflicts), maxconf)
        forbidden = {colours[j] for j in conflicts if j in colours}
        colour = next(c for c in range(len(forbidden)+1) if c not in forbidden)
        colours[i] = colour
        for j in conflicts:
            q = blocks[j][0]
            assert all(min((x-y)%period, (y-x)%period) <= 2 for x, y, period in zip(p, q, L))
    assert maxconf <= 3750 and max(colours.values()) < 3750
    assert all(len({colours[i] for i in indices}) == len(indices) for indices in touching.values())
    return len(blocks), maxconf


def null_basis(rows, size):
    data = [list(r) for r in rows]
    pivots = []
    for j in range(size):
        n = len(pivots)
        z = next((k for k in range(n, len(data)) if data[k][j] % 5), None)
        if z is None:
            continue
        data[n], data[z] = data[z], data[n]
        inv = pow(data[n][j] % 5, -1, 5)
        data[n] = [inv*x % 5 for x in data[n]]
        for k, row in enumerate(data):
            if k != n and row[j] % 5:
                data[k] = [(x-row[j]*v) % 5 for x, v in zip(row, data[n])]
        pivots.append(j)
    free = [j for j in range(size) if j not in pivots]
    basis = []
    for j in free:
        v = [0]*size
        v[j] = 1
        for k, p in enumerate(pivots):
            v[p] = -data[k][j] % 5
        basis.append(v)
    return basis


def psd(matrix):
    x = matrix
    while x:
        assert all(x[i][i] >= 0 for i in range(len(x)))
        j = next((i for i in range(len(x)) if x[i][i] > 0), None)
        if j is None:
            return all(not v for row in x for v in row)
        others = [i for i in range(len(x)) if i != j]
        x = [[x[a][b]-x[a][j]*x[j][b]/x[j][j] for b in others] for a in others]
    return True


def fibres():
    p = (0, 0, 0, 0)
    core = p, (0, 1)
    m, cups = atom(p, core[1])
    outside = set()
    for a in (2, 3):
        attached = boundary({(shift(p, a, 1), (0, 1, a)): 1})
        outside.update(set(attached)-set(m))
    faces = sorted(set(m)|outside)
    assert len(faces) == 31
    matrix = [boundary({f: 1}) for f in faces]
    edges = set().union(*matrix)
    basis = null_basis(([col.get(e, 0) for col in matrix] for e in sorted(edges)), len(faces))
    assert len(basis) == 6
    exterior = [j for j, f in enumerate(faces) if f in outside]
    interior = [j for j, f in enumerate(faces) if f in m]
    modes = [(faces.index(core), 1)]
    for cup in cups:
        # A wall, unlike a shared outer cap, reads out the entire sheet coefficient.
        f = next(f for f in cup if f[1] != (0, 1))
        modes.append((faces.index(f), cup[f]))
    bins = defaultdict(list)
    for coordinates in product(range(5), repeat=6):
        state = [sum(a*b for a, b in zip(coordinates, col)) % 5 for col in zip(*basis)]
        if any(s in (2, 3) for s in state):
            continue
        state = [s if s <= 1 else -1 for s in state]
        w = 1 << (len(faces)-sum(map(abs, state)))
        empty = not any(state[j] for j in interior)
        y = [state[j]*sign for j, sign in modes]
        bins[tuple(state[j] for j in exterior)].append((w, empty, y))
    tau = Fraction(50, (1 << 21)+256)
    forbidden = 0
    allweight = vacuum = 0
    for states in bins.values():
        Z = sum(w for w, _, _ in states)
        zero = sum(w for w, e, _ in states if e)
        mean = [Fraction(sum(w*y[i] for w, _, y in states), Z) for i in range(5)]
        moment = [[Fraction(sum(w*y[i]*y[j] for w, _, y in states), Z)-mean[i]*mean[j]
                   for j in range(5)] for i in range(5)]
        moment[0][0] -= tau*zero/Z
        assert psd(moment)
        forbidden += not zero
        allweight += Z
        vacuum += zero
    assert 0 < forbidden < len(bins) and vacuum*(1 << 21) >= allweight
    return len(bins), forbidden


def source_control():
    # Physical Haar integration on a disk with prescribed boundary holonomy
    # convolves each sheet's face weights; the five-sheet boundary is shared.
    coef = {0: Fraction(1)}
    for area in (1, 5, 5, 5, 5):
        new = Counter()
        for degree, v in coef.items():
            for j in (-1, 0, 1):
                new[degree+j] += v*(Fraction(1, 2)**(area*abs(j)))
        coef = new
    kept = {j: v for j, v in coef.items() if j % 5 == 0}
    Z = sum(kept.values())
    assert set(kept) == {-5, 0, 5}
    curvature = sum(v*Fraction(j, 5)**2 for j, v in kept.items())/Z
    # Direct integer-current law from the shared-edge native chain constraints.
    weights = Counter()
    for s in product((-1, 0, 1), repeat=5):
        if sum(s) % 5 == 0:
            weights[sum(s)//5] += Fraction(1,2)**(abs(s[0])+5*sum(map(abs,s[1:])))
    direct = sum(j*j*w for j, w in weights.items())/sum(weights.values())
    assert curvature == direct > 0 and kept[5] == kept[-5] == Fraction(1, 1 << 21)
    return curvature


def aperture(periods, side, normal, origin):
    faces = Counter()
    total = 0
    for p in product(*map(range, periods)):
        if p[normal] != origin[normal]:
            continue
        if not all((p[j]-origin[j]) % periods[j] < side for j in range(4) if j != normal):
            continue
        total += 1
        for a in range(4):
            if a != normal:
                axes = tuple(sorted((a, normal)))
                sign = 1 if normal < a else -1
                faces[p, axes] += sign
                faces[shift(p, a, -1, periods), axes] -= sign
    field = clean(faces)
    assert total == side**3
    if all(side == periods[j] for j in range(4) if j != normal):
        assert field == {}
    else:
        assert all(side < periods[j] for j in range(4) if j != normal)
        assert len(field) == 6*side**2 and all(abs(v) == 1 for v in field.values())


def fourier():
    phase = ((1,0),(0,1),(-1,0),(0,-1))
    def times(v,w):
        return v[0]*w[0]-v[1]*w[1], v[0]*w[1]+v[1]*w[0]
    def minus(v,w):
        return v[0]-w[0],v[1]-w[1]
    def norm(v):
        return v[0]**2+v[1]**2
    count = 0
    for k in product(range(4), repeat=4):
        v = [minus(phase[j], (1,0)) for j in k]
        for a in ([(1,2),(-2,1),(3,0),(0,1)], v):
            dot = [times((z[0],-z[1]),w) for z,w in zip(v,a)]
            rhs = sum(map(norm,v))*sum(map(norm,a))-norm(tuple(map(sum,zip(*dot))))
            native = 0
            for i,j in combinations(range(4),2):
                delta_i = minus(times(phase[k[i]],a[j]),a[j])
                delta_j = minus(times(phase[k[j]],a[i]),a[i])
                native += norm(minus(delta_i,delta_j))
            assert native == rhs
            count += 1
    return count


if __name__ == '__main__':
    counts = [packing(L) for L in ((3,3,3,3),(3,4,3,3))]
    print('G1 anchored native blocks and maximum conflicting counts', counts)
    print('G2 exact conditional covariance matrices: exteriors, empty forbidden', fibres())
    print('G3 physical weak-source curvature equals ordinary integer current variance', source_control())
    for n in range(4):
        for r in (1,2,3,4):
            aperture((4,4,4,4), r, n, (3,2,1,3))
    print('G4 periodic aperture walls, full-section zero, and exact Fourier polarisations', fourier())
