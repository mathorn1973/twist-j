"""Reconstruct the quaternionic 600-cell directly from the public integral generators."""
from collections import Counter, deque
from fractions import Fraction
from itertools import combinations, permutations, product
from math import gcd
import argparse
import json
from pathlib import Path


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def zadd(x, y):
    return tuple(a + b for a, b in zip(x, y))


def zneg(x):
    return tuple(-a for a in x)


def zmul(x, y):
    powers = [0] * 5
    for i, a in enumerate(x):
        for k, b in enumerate(y):
            powers[(i + k) % 5] += a * b
    return tuple(a - powers[4] for a in powers[:4])


ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
JROOT = (0, 1, 0, 0)
IDENTITY = (ONE, ZERO, ZERO, ONE)
S = (ZERO, zneg(ONE), ONE, ZERO)
T = (JROOT, ONE, ZERO, (-1, -1, -1, -1))


def mmul(x, y):
    return tuple(zadd(zmul(x[2*i], y[k]), zmul(x[2*i+1], y[2+k]))
                 for i in range(2) for k in range(2))


def inv(x):
    a, b, c, d = x
    return d, zneg(b), zneg(c), a


def sign_phi(x):
    a, b = x
    m = 2*a + b
    if b == 0:
        return (m > 0) - (m < 0)
    if m == 0 or (m > 0) == (b > 0):
        return 1 if b > 0 else -1
    diff = m*m - 5*b*b
    return (1 if m > 0 else -1) * ((diff > 0) - (diff < 0))


def psub(x, y):
    return x[0] - y[0], x[1] - y[1]


def pmul(x, y):
    a, b = x
    c, d = y
    return a*c + b*d, a*d + b*c + b*d


def parity(seq):
    return (-1) ** sum(a > b for a, b in combinations(seq, 2))


def pdet(matrix):
    n = len(matrix)
    a = b = 0
    for perm in permutations(range(n)):
        term = (parity(perm), 0)
        for i, j in enumerate(perm):
            term = pmul(term, matrix[i][j])
        a += term[0]
        b += term[1]
    return a, b


def elements():
    seen = {IDENTITY}
    queue = deque([IDENTITY])
    while queue:
        x = queue.popleft()
        for g in (S, T):
            y = mmul(g, x)
            if y not in seen:
                seen.add(y)
                require(len(seen) <= 120, 'group order exceeds 120')
                queue.append(y)
    mats = sorted(seen)
    require(len(mats) == 120, 'group order below 120')
    require(all(mmul(x, inv(x)) == IDENTITY for x in mats), 'determinant')
    reductions = {tuple(sum(q) % 5 for q in x) for x in mats}
    target = {(a,b,c,d) for a,b,c,d in product(range(5), repeat=4) if (a*d-b*c)%5 == 1}
    require(reductions == target, 'SL2(F5) reduction')
    return mats


def metric(mats, index, mult, inverse):
    trace = []
    for x in mats:
        a, b, c, d = zadd(x[0], x[3])
        require(b == 0 and c == d, 'trace outside Z[phi]')
        trace.append((a, -c))
    gram = [[trace[k] for k in mult[inv_i]] for inv_i in inverse]
    require(all(gram[i][i] == (2,0) for i in range(120)), 'unit norm')
    require(all(gram[i][j] == gram[j][i] for i,j in combinations(range(120),2)), 'asymmetric Gram')
    require(all(sign_phi(psub(gram[i][j], (0,1))) <= 0
                for i,j in combinations(range(120),2)), 'larger distinct trace')
    basis = [index[x] for x in (IDENTITY, S, T, mmul(S,T))]
    frame = [[gram[i][j] for j in basis] for i in basis]
    require(sign_phi(pdet(frame)) > 0, 'frame fails to span four dimensions')
    require(all(tuple(zneg(row) for row in x) in index for x in mats), 'antipode missing')
    return gram, basis, frame


def faces(gram):
    n = len(gram)
    neighbors = [{j for j in range(n) if gram[i][j] == (0,1)} for i in range(n)]
    levels = [[(i,) for i in range(n)]]
    for _ in range(3):
        levels.append([cell + (j,) for cell in levels[-1]
                       for j in sorted(set.intersection(*(neighbors[i] for i in cell)))
                       if j > cell[-1]])
    require([len(cells) for cells in levels] == [120,720,1200,600], 'cover f-vector')
    incidence = [Counter() for _ in range(3)]
    for face in levels[3]:
        for dim in (1,2):
            incidence[dim].update(combinations(face,dim+1))
        for v in range(n):
            entries = [gram[u][v] for u in face]
            total = tuple(map(sum,zip(*entries)))
            cmp = sign_phi(psub(total, (2,3)))
            require((cmp == 0 if v in face else cmp < 0), f'facet support {face} {v}')
    for dim, target in ((1,5),(2,2)):
        require(incidence[dim] == {f:target for f in levels[dim]}, f'incidence dimension {dim}')
    return levels


def flag_orbit(tetrahedra, mult, inverse, generators):
    moves = ([mult[g] for g in generators] +
             [[row[g] for row in mult] for g in generators] + [inverse])
    flags = {seq for tetra in tetrahedra for seq in permutations(tetra)}
    start = min(flags)
    seen = {start}
    queue = deque([start])
    while queue:
        f = queue.popleft()
        for move in moves:
            g = tuple(move[i] for i in f)
            require(g in flags, 'flag isometry does not preserve facets')
            if g not in seen:
                seen.add(g)
                queue.append(g)
    require(seen == flags, 'flag action not transitive')
    return len(flags)


def quotient(levels, mult):
    reps, maps = [], []
    for cells in levels:
        which = {}
        reps.append([])
        for cell in cells:
            if cell in which:
                continue
            orbit_id = len(reps[-1])
            reps[-1].append(cell)
            for left_map in mult:
                vertices = tuple(left_map[i] for i in cell)
                key = tuple(sorted(vertices))
                require(key not in which, 'cell action has nontrivial stabilizer or colliding orbit')
                which[key] = (orbit_id, parity(vertices))
        require(set(which) == set(cells), 'cells not partitioned')
        maps.append(which)
    require(list(map(len,reps)) == [1,6,10,5], 'quotient f-vector')
    boundaries = []
    for dim in range(1,4):
        matrix = [[0 for _ in reps[dim]] for _ in reps[dim-1]]
        for j,cell in enumerate(reps[dim]):
            for k in range(dim+1):
                face = cell[:k] + cell[k+1:]
                i, sign = maps[dim-1][face]
                matrix[i][j] += ((-1)**k)*sign
        boundaries.append(matrix)
    for lower,upper in zip(boundaries,boundaries[1:]):
        require(all(sum(a*b for a,b in zip(row,col)) == 0
                    for row in lower for col in zip(*upper)), 'boundary composition')
    return reps,boundaries


def rank_q(matrix):
    a = [list(map(Fraction, row)) for row in matrix]
    pivot = 0
    for col in range(len(a[0])):
        idx = next((i for i in range(pivot,len(a)) if a[i][col]), None)
        if idx is None:
            continue
        a[pivot],a[idx] = a[idx],a[pivot]
        for i in range(pivot+1,len(a)):
            q = a[i][col] / a[pivot][col]
            a[i] = [x-q*y for x,y in zip(a[i],a[pivot])]
        pivot += 1
    return pivot


def idet(matrix):
    a = [row[:] for row in matrix]
    denom, sgn = 1, 1
    for k in range(len(a)-1):
        p = next((i for i in range(k,len(a)) if a[i][k]), None)
        if p is None:
            return 0
        if p != k:
            a[k],a[p] = a[p],a[k]
            sgn *= -1
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                num = a[i][j]*a[k][k] - a[i][k]*a[k][j]
                require(num % denom == 0, 'inexact Bareiss division')
                a[i][j] = num // denom
        denom = a[k][k]
    return sgn*a[-1][-1]


def smith_ones(matrix, target_rank):
    r = rank_q(matrix)
    require(r == target_rank, 'unexpected boundary rank')
    if r == 0:
        return []
    divisor = 0
    for rows in combinations(range(len(matrix)),r):
        for cols in combinations(range(len(matrix[0])),r):
            divisor = gcd(divisor, idet([[matrix[i][j] for j in cols] for i in rows]))
            if divisor == 1:
                return [1]*r
    raise ValueError(f'nonunit maximal determinantal divisor {divisor}')


def build_geometry():
    mats = elements()
    index = {x:i for i,x in enumerate(mats)}
    mult = [[index[mmul(x,y)] for y in mats] for x in mats]
    inverse = [index[inv(x)] for x in mats]
    gram,basis,frame = metric(mats,index,mult,inverse)
    levels = faces(gram)
    flag_count = flag_orbit(levels[-1],mult,inverse,[index[S],index[T]])
    reps,boundaries = quotient(levels,mult)
    snf = [smith_ones(d,r) for d,r in zip(boundaries,(0,6,4))]
    return {
        'frame_det_doubled_gram':pdet(frame),
        'D1':boundaries[0], 'D2':boundaries[1], 'D3':boundaries[2],
        'coefficient_order':'(1,j,j^2,j^3) for O; (1,phi) for real pairs',
        'ordering':'ascending row-major matrix tuples; ascending vertex tuples for cells',
        'coordinate_definition':'2<x,b> for b=(I,S,T,ST); metric recovered from doubled frame Gram',
        'group_matrices':mats, 'frame_vertex_ids':basis, 'doubled_frame_gram':frame,
        'vertex_coordinates':[[row[i] for i in basis] for row in gram],
        'cover_f':list(map(len,levels)), 'flags':flag_count, 'quotient_representatives':reps,
        'quotient_f':list(map(len,reps)), 'boundaries':boundaries, 'smith_nonzero':snf,
        'homology_free_ranks':[1,0,0,1], 'homology_torsion':[[],[],[],[]]
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, help='write exact quotient geometry JSON')
    args = parser.parse_args()
    result = build_geometry()
    if args.out:
        args.out.write_text(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n')
    print('group=120 reduction=SL2(F5) frame_det_doubled_gram=',result['frame_det_doubled_gram'],sep='')
    print('cover_f=',result['cover_f'],' flags=',result['flags'],' support=PASS ridge_incidence=2',sep='')
    print('quotient_f=',result['quotient_f'],' free_left_action=PASS',sep='')
    for i,(matrix,invariants) in enumerate(zip(result['boundaries'],result['smith_nonzero']),1):
        print(f'd{i}={matrix} smith_nonzero={invariants}')
    print('integral_homology=Z,0,0,Z')

if __name__ == '__main__':
    main()
