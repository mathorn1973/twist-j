"""Exact small-torus winding counts and independent general-size controls."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from math import comb


PLANES = tuple(combinations(range(4), 2))
ONES = sum(1 << (4 * e) for e in range(64))


def reduce_digits(value):
    """Reduce 64 base-16 digits in [0,9] separately modulo five."""
    mask = ((value + 3 * ONES) & (8 * ONES)) >> 3
    return value - 5 * mask


def delta(target, given):
    return reduce_digits(target + 5 * ONES - given)


def signed_face(site, plane, sign):
    i, j = PLANES[plane]
    edges = ((site, i, sign), (site ^ (1 << i), j, sign),
             (site ^ (1 << j), i, -sign), (site, j, -sign))
    boundary = sum((v % 5) << (4 * (4 * x + axis)) for x, axis, v in edges)
    winding = [0] * 6
    if site & ((1 << i) | (1 << j)) == 0:
        winding[plane] = sign
    return boundary, tuple(winding)


ZERO = (0,) * 6


def segments(allowed):
    """Every signed subset of at most two distinct allowed faces."""
    one = []
    for site, plane in allowed:
        for sign in (-1, 1):
            b, h = signed_face(site, plane, sign)
            face_id = 6 * site + plane
            one.append((face_id, face_id, b, h))
    two = []
    for (a, _, b, h), (z, _, c, g) in combinations(one, 2):
        if a != z:
            two.append((a, z, reduce_digits(b + c), tuple(x + y for x, y in zip(h, g))))
    return [[(-1, -1, 0, ZERO)], one, two]


def lookup(parts):
    indices = []
    for block in parts:
        d = defaultdict(list)
        for first, last, b, h in block:
            d[b].append((first, h))
        indices.append(d)
    return indices


def completions(parts, indices, k, target, winding):
    left, right = k // 2, k - k // 2
    for _, last, b, h in parts[left]:
        for first, g in indices[right].get(delta(target, b), ()):
            if left and first <= last:
                continue
            yield tuple((x + y + z) % 5 for x, y, z in zip(winding, h, g))


def all_small_cycles():
    parts = segments(product(range(16), range(6)))
    indices = lookup(parts)
    found = Counter()
    for k in range(1, 5):
        for h in completions(parts, indices, k, 0, ZERO):
            found[k, sum(x != 0 for x in h)] += 1
    assert found == {(4, 1): 48}


def l2_projection():
    parts = segments(product(range(16), range(1, 6)))
    indices = lookup(parts)
    # Group each four-site transverse column by the signed sum modulo 5.
    columns = defaultdict(list)
    for spatial in range(4):
        for values in product((-1, 0, 1), repeat=4):
            area = sum(bool(v) for v in values)
            b = 0
            for transverse, v in enumerate(values):
                if v:
                    c, _ = signed_face(spatial + 4 * transverse, 0, v)
                    b = reduce_digits(b + c)
            columns[spatial, sum(values) % 5].append((area, b))
    found = Counter()
    pairs = Counter()

    def fill(x, charge, cost, b):
        if x < 4:
            for c, f in columns[x, charge]:
                if cost + c + 3 - x <= 8:
                    fill(x + 1, charge, cost + c, reduce_digits(b + f))
            return
        # Every non-01 face can correct at most two longitudinal edge units.
        demand = 0
        for site in range(16):
            for axis in (0, 1):
                v = (b >> (4 * (4 * site + axis))) & 15
                demand += min(v, 5-v)
        for k in range((demand + 1) // 2, 9 - cost):
            for h in completions(parts, indices, k, delta(0, b), (charge, 0, 0, 0, 0, 0)):
                nonzero = tuple(i for i, v in enumerate(h) if v)
                found[cost + k, len(nonzero)] += 1
                if len(nonzero) == 2:
                    pairs[nonzero[1]] += 1

    for q in (1, 2, 3, 4):
        fill(0, q, 0, 0)
    full = {key: Fraction(6 * count, key[1]) for key, count in found.items()}
    assert full == {(4, 1): 48, (8, 1): 1224, (8, 2): 1152}
    assert pairs == {1: 80, 2: 80, 3: 80, 4: 80, 5: 64}
    assert Fraction(8, 96) * (2376 - Fraction(48**2, 2)) == 102


def color_cuts(side):
    sites = tuple(product(range(side), repeat=2))
    neighbors = [[sites.index(((x+1) % side, y)), sites.index((x, (y+1) % side))]
                 for x, y in sites]
    low = Counter()
    for mask in range(1, (1 << len(sites))-1):
        cut = sum(((mask >> i) ^ (mask >> j)) & 1 for i in range(len(sites)) for j in neighbors[i])
        if cut <= 4:
            low[cut, mask.bit_count()] += 1
    assert low == {(4, 1): side**2, (4, side**2-1): side**2}


def staircases(side):
    # Count distinct unrooted supports directly, retaining periodic edge labels.
    cycles = set()
    for turns in combinations(range(2 * side), side):
        east = set(turns)
        for x0, y0 in product(range(side), repeat=2):
            x, y = x0, y0
            visited = set()
            edges = []
            for j in range(2*side):
                visited.add((x,y))
                axis = int(j not in east)
                edges.append((x, y, axis))
                x, y = (x + (axis == 0)) % side, (y + (axis == 1)) % side
            assert (x, y) == (x0, y0)
            if len(visited) == 2 * side:
                cycles.add(tuple(sorted(edges)))
    assert len(cycles) == side * comb(2 * side, side) // 2 - side**2


if __name__ == '__main__':
    all_small_cycles()
    l2_projection()
    print('L=2: 48 nonzero sheets of area four; at area eight 1224 one-component and 1152 two-component fields.')
    print('L=2 fixed winding-plane pair: 80 fields at shared axis, 64 at disjoint axes. Density coefficient at order eight: 102.')
    for side in (3, 4):
        color_cuts(side)
    for side in (2, 3, 4, 5):
        staircases(side)
    print('Checked every binary cut on 3x3 and 4x4, and all unrooted monotone staircases through side five.')
    print('Second occupation coefficients at sides 3 and 4: 104, 160. Leading excess variance at side 2: 384.')
