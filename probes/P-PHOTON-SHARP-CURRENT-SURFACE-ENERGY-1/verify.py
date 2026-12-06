"""Native integer incidence audit for area, current and fixed-sector entropy."""
from collections import Counter
from itertools import combinations, product
from math import prod
from random import Random

PLANES = tuple(combinations(range(4), 2))


def shift(x, axis, by, dims):
    return tuple((z + by) % dims[k] if k == axis else z for k, z in enumerate(x))


def faces_of(cell, dims):
    x, axes = cell
    result = []
    for k, axis in enumerate(axes):
        smaller = axes[:k] + axes[k + 1:]
        sign = (-1)**k
        result.extend([((x, smaller), -sign), ((shift(x, axis, 1, dims), smaller), sign)])
    return result


def corners(face, dims):
    x, (i, j) = face
    return [(x, (i,)), (shift(x, i, 1, dims), (j,)),
            (shift(x, j, 1, dims), (i,)), (x, (j,))]


def audit(n, dims):
    """Compare polarities, both slack terms and the entire native current."""
    assert set(n.values()) <= {-1, 0, 1}
    bd = Counter()
    for face, value in n.items():
        if value:
            for edge, orient in faces_of(face, dims):
                bd[edge] += value * orient
    assert all(a in (-5, 0, 5) for a in bd.values())
    current = {edge: a//5 for edge, a in bd.items() if a}
    incoming, outgoing = {}, {}
    for (x, (d,)), sgn in current.items():
        y = shift(x, d, 1, dims)
        tail, head = (x, y) if sgn == 1 else (y, x)
        outgoing.setdefault(tail, []).append(d)
        incoming.setdefault(head, []).append(d)
    assert incoming.keys() == outgoing.keys()
    b2 = straight = admissible = 0
    for v in incoming:
        a, b = incoming[v], outgoing[v]
        assert len(a) == len(b) and len(a) in (1, 2)
        collinear = sum(i == j for i in a for j in b)
        b2 += len(a) == 1
        straight += collinear
        admissible += len(a)**2 - collinear
    charged_incidence, linked_corners, face_slack = 0, 0, 0
    missing_corners = Counter()
    for face, value in n.items():
        if value == 0:
            continue
        for edge, sgn in faces_of(face, dims):
            assert edge not in current or current[edge] == sgn * value
        mask = [e in current for e in corners(face, dims)]
        k = sum(mask)
        t = sum(mask[i] and mask[(i+1) % 4] for i in range(4))
        charged_incidence += k
        linked_corners += t
        face_slack += t - 2*k + 4
        missing_corners[t - 2*k + 4] += 1
    mass = sum(abs(a) for a in n.values())
    edges = len(current)
    assert charged_incidence == 5 * edges
    vertex_slack = admissible - linked_corners
    slack = 4*mass - 8*edges - b2 - straight
    assert face_slack >= 0 and vertex_slack >= 0 and slack == face_slack + vertex_slack
    assert (slack == 0) == (not any(k for k in missing_corners) and vertex_slack == 0)
    assert (mass == 2*edges) == (slack == b2 == straight == 0)
    return current, (mass, edges, b2, straight)


def increments():
    qualified = [row for row in product((-1,0,1), repeat=6) if abs(sum(row)) == 5]
    assert len(qualified) == 12 and all(row.count(0) == 1 for row in qualified)
    for row in qualified:
        assert set(row) <= {0, sum(row)//5}
    for mask in product((0,1), repeat=4):
        k = sum(mask)
        t = sum(mask[i] * mask[(i+1) % 4] for i in range(4))
        assert t >= 2*k - 4
        assert (t == 2*k - 4) == (k >= 3 or (k == 2 and t == 0))


def rectangular_charge():
    dims = (6, 6, 4, 4)
    n = Counter()
    # Four offset sheets cap the planar two-square rectangle. Their fivefold
    # boundary is computed again from the final ternary field in audit().
    for x in ((1, 1, 1, 1), (2, 1, 1, 1)):
        p = (x, (0, 1))
        n[p] += 5
        for axis in (2, 3):
            for base in (x, shift(x, axis, -1, dims)):
                sheet = dict(faces_of((base, (0, 1, axis)), dims))
                scale = -sheet[p]
                for face, coefficient in sheet.items():
                    n[face] += coefficient * scale
    current, counts = audit(n, dims)
    assert counts == (34, 6, 6, 2) and len(current) == 6


def extremizer(dims, bits, flip=()):
    sites = list(product(*(range(l) for l in dims)))
    candidates = [(a,b,c,d) for a,b,c,d in sites if (a+b)%2 == 0 and c%2 == d%2 == 0]
    assert len(candidates) == len(sites)//8 and len(bits) == len(candidates)
    selected = {p for p, v in zip(candidates, bits) if v}
    def alternate(axis, point):
        x, y, z, t = point
        tile = (z-z%2, t-t%2)
        if axis == 0:
            return (x,y,*tile) in selected or (x,(y-1)%dims[1],*tile) in selected
        return (x,y,*tile) in selected or ((x-1)%dims[0],y,*tile) in selected

    n, target = {}, {}
    for x in sites:
        s = (-1)**sum(x)
        n[x,(0,1)], n[x,(2,3)] = s, 0
        target[x,(0,)], target[x,(1,)] = s, -s
        for a in (0,1):
            vertical = alternate(a,x)
            for k in (2,3):
                missing = k == (3 if vertical else 2) and x[k]%2 == 0
                n[x,(a,k)] = (-1)**a * s * (not missing)
    # Recover the bit from the positive 0-edge based at the black square.
    # This edge belongs to one black square, and its transverse tile base is even.
    recovered = [n[(a,b,c,d),(0,3)] == 0 for a,b,c,d in candidates]
    assert recovered == list(bits)
    if flip:
        assert not any(bits)
        cubes = [x for x in sites if x[2]%2 == 0 and (x[0]+x[1])%2 == 0]
        assert len(cubes) == len(sites)//4 and len(cubes) == len(flip)
        used = set()
        for x, chosen in zip(cubes, flip):
            bd = dict(faces_of((x,(0,1,2)), dims))
            assert len(bd) == 6 and not (used & bd.keys())
            used.update(bd)
            if chosen:
                for face, sign in bd.items():
                    n[face] += (-1)**sum(x) * sign
    j, counts = audit(n, dims)
    assert j == target
    assert counts == (4*len(sites) + 2*sum(flip), 2*len(sites), 0, 0)
    return tuple(n.values())


def construction():
    small = (2,2,2,2)
    assert len({extremizer(small, bits) for bits in product((False,True), repeat=2)}) == 4
    assert len({extremizer(small, (False,False), bits) for bits in product((False,True), repeat=4)}) == 16
    rng = Random(90517)
    for dims in ((4,4,4,4), (2,4,6,4), (6,6,6,6)):
        v = prod(dims)
        counters = [False] * (v//8)
        for pos in (0, len(counters)//2, len(counters)-1):
            single = counters[:]
            single[pos] = True
            extremizer(dims, single)
        extremizer(dims, [True]*len(counters))
        extremizer(dims, [bool(rng.randrange(2)) for _ in counters])
        extremizer(dims, counters, [True]*(v//4))
        extremizer(dims, counters, [bool(rng.randrange(2)) for _ in range(v//4)])


if __name__ == '__main__':
    increments()
    print('All 729 signed local stars and 16 cyclic masks: star saturation and sharp corner slack verified.')
    rectangular_charge()
    print('Native two-square current: F=34, N=6, six degree-two vertices and two straight passages.')
    construction()
    print('2^4, 4^4, 2x4x6x4 and 6^4: F=4V, N=2V; independent V/8 ground bits recovered from native faces.')
    print('Two-cost cube flips: V/4 disjoint supports, unchanged integer current, independently verified energy.')
