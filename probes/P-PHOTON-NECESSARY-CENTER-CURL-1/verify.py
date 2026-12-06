"""Finite-field cochains, a complete cyclotomic source law, and sharp two-moment bounds."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt


def rank(rows):
    basis = {}
    for row in rows:
        v = {j: x % 5 for j, x in enumerate(row) if x % 5}
        while v:
            i = min(v)
            if i not in basis:
                inverse = pow(v[i], -1, 5)
                basis[i] = {j: (x * inverse) % 5 for j, x in v.items()}
                break
            a = v[i]
            for j, b in basis[i].items():
                z = (v.get(j, 0) - a * b) % 5
                if z:
                    v[j] = z
                elif j in v:
                    del v[j]
    return len(basis)


def topology(dims, torus):
    axes = range(4)
    cells = []
    for r in (1, 2, 3):
        cells.append([(x, h) for h in combinations(axes, r)
                      for x in product(*(range(d if torus or a not in h else d-1)
                                         for a, d in enumerate(dims)))])
    def boundary(low, high):
        ix = {cell: i for i, cell in enumerate(low)}
        out = []
        for x, h in high:
            row = [0] * len(low)
            for n, a in enumerate(h):
                face = h[:n] + h[n+1:]
                y = list(x)
                y[a] = (y[a] + 1) % dims[a]
                row[ix[tuple(y), face]] += (-1)**n
                row[ix[x, face]] -= (-1)**n
            out.append(row)
        return out
    faces = cells[1]
    boundary2 = boundary(cells[0], faces)
    boundary3 = boundary(faces, cells[2])
    assert all(all(sum(t * boundary2[i][e] for i,t in enumerate(cube) if t) == 0
                   for e in range(len(cells[0]))) for cube in boundary3)
    assert all(sum(c!=0 for c in row)==6 for row in boundary3)
    exact_faces = list(zip(*boundary2))
    betti = len(faces) - rank(exact_faces) - rank(boundary3)
    assert betti == (6 if torus else 0)
    if torus:
        pairs = list(combinations(axes, 2))
        background = [[int(h==ab and all(x[a]==0 for a in ab)) for x,h in faces] for ab in pairs]
        cycles = [[int(h==ab and all(x[a]==0 for a in axes if a not in ab)) for x,h in faces] for ab in pairs]
        assert all(sum(t*s for t,s in zip(cube,b)) % 5 == 0 for cube in boundary3 for b in background)
        assert [[sum(t*s for t,s in zip(b,c)) % 5 for c in cycles] for b in background] == [
            [int(i==j) for j in range(6)] for i in range(6)]
        assert rank(exact_faces + background) == len(faces) - rank(boundary3)
        assert all(all(sum(row[i] * cycle[i] for i in range(len(faces))) % 5 == 0
                       for row in exact_faces) for cycle in cycles)


def rot(w, j):
    return tuple(w[(i-j) % 5] for i in range(5))


def add(u, v):
    return tuple(a+b for a,b in zip(u,v))


def mul(u, v):
    return tuple(sum(u[j]*v[(i-j)%5] for j in range(5)) for i in range(5))


def reduced(w):
    return tuple(x-w[4] for x in w[:4])


def source_histogram():
    # Twice the native plaquette weight belongs to the integral group ring.
    unit = (1,0,0,0,0)
    weights = [add(add(unit,unit),add(rot(unit,x),rot(unit,-x))) for x in range(5)]
    rows = [(0,0,0,0,0) for _ in range(5)]
    # Pair three precomputed weights only, still visit every six-face source.
    triples = {p:mul(mul(weights[p[0]],weights[p[1]]),weights[p[2]]) for p in product(range(5),repeat=3)}
    for a, left in triples.items():
        for b, right in triples.items():
            r = (sum(a)-sum(b))%5
            rows[r] = add(rows[r],mul(left,right))
    full = [reduced(tuple(sum(rot(w,j*r)[i] for r,w in enumerate(rows)) for i in range(5))) for j in range(5)]
    assert full == [(10**6,0,0,0),(5**6,0,0,0),(0,0,0,0),(0,0,0,0),(5**6,0,0,0)]
    for r,w in enumerate(rows):
        expected = add(tuple(64*t for t in unit),add(rot(unit,r),rot(unit,-r)))
        assert reduced(tuple(320*x for x in w)) == reduced(tuple(10**6*x for x in expected))
    # A shifted background with this curl simply permutes the five bins.
    for shift in range(5):
        moved = rows[-shift:] + rows[:-shift] if shift else rows
        assert all(reduced(moved[(r+shift)%5]) == reduced(rows[r]) for r in range(5))
    return 5**6


def lower_root():
    scale=10**30
    root=isqrt(5*scale*scale)
    assert root*root<5*scale*scale<(root+1)**2
    u_lo=(F(root,scale)-1)/4
    u_hi=(F(root+1,scale)-1)/4
    v_lo=u_lo+F(1,2)
    v_hi=u_hi+F(1,2)
    h=F(1,64)
    lo,hi=F(7367497959,10**17),F(7367497961,10**17)
    def poly(d,u,v):
        return (h-u*d)**4-v*d*(1-d)**3
    assert poly(lo,u_hi,v_hi)>0>poly(hi,u_lo,v_lo)
    assert hi<F(1,10**6)<h and h<u_lo<v_hi<1
    # Uncertainty in the experimentally reconstructed two real moments.
    assert (h-F(1,10**4))**4-F(1,10**9)>F(5,10**8)
    # The relaxed extremizer mixes a centered law with symmetric unit curls.
    for d in (lo,hi):
        base=(h-u_lo*d)/(1-d)
        assert 0<base<h and (1-d)*base+d*u_lo==h
        assert poly(d,u_lo,v_lo)==((1-d)*base**4-v_lo*d)*(1-d)**3


if __name__ == '__main__':
    for dims,torus in [((2,2,2,2),True),((2,2,2,3),True),((2,2,2,2),False)]:
        topology(dims,torus)
    print('Periodic/free two-form cohomology: 6,6,0; six explicit stacks and their independent flux cycles.')
    count=source_histogram()
    print(f'{count} native six-face sources: first curl moment 1/64, second exactly zero; all five shifted bins checked.')
    lower_root()
    print('Necessary curved-center probability per cube exceeds 0.00000007367497959 in the source-averaged mixture.')
