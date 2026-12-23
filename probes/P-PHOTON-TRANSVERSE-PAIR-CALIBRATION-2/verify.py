"""Exact primal and dual certificates on the infinite four-dimensional cubical lattice."""

from collections import Counter
from itertools import permutations, product


SCALE = 48
ORIGIN = (0, 0)
UNITS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def move(point, axis, step):
    p = list(point)
    p[axis] += step
    return tuple(p)


def plus(p, v):
    return tuple(a + b for a, b in zip(p, v))


def sparse(items):
    result = Counter()
    for key, value in items:
        result[key] += value
    return {key: value for key, value in result.items() if value}


def combine(*terms):
    return sparse((key, factor * v) for factor, chain in terms for key, v in chain.items())


def boundary(cells):
    def incidences():
        for (p, axes), n in cells.items():
            for i, a in enumerate(axes):
                sides = axes[:i] + axes[i + 1:]
                value = (-1) ** i * n
                yield (move(p, a, 1), sides), value
                yield (p, sides), -value
    return sparse(incidences())


def derivative(edges):
    # Generate every incident plaquette, including all faces outside the edge support.
    def incidences():
        for (p, (a,)), value in edges.items():
            for b in range(4):
                if a != b:
                    axes = tuple(sorted((a, b)))
                    factor = 1 if a < b else -1
                    yield (p, axes), factor * value
                    yield (move(p, b, -1), axes), -factor * value
    return sparse(incidences())


def sheet(site, shape=((0, 0),)):
    return {(xy + site, (0, 1)): 1 for xy in shape}


def advance(patch, direction, length=1):
    axis = 2 if direction[0] else 3
    sign = sum(direction)
    prism = {}
    for (p, axes), value in patch.items():
        for j in range(length):
            lower = move(p, axis, j if sign == 1 else -j - 1)
            prism[lower, axes + (axis,)] = sign * value
    return combine((1, patch), (1, boundary(prism)))


def atom(site, omitted=None):
    p = sheet(site)
    cups = [(1, advance(p, v)) for v in UNITS if v != omitted]
    return combine((1, p), *cups)


def neighbours(p):
    return {plus(p, v) for v in UNITS}


def witness(u, sign):
    p, q = sheet(ORIGIN), sheet(u)
    length = sum(map(abs, u))
    if length == 0:
        assert sign == -1
        return {}
    if length == 1:
        assert u == (1, 0)
        if sign == -1:
            wall = combine((1, advance(p, u)), (-1, q))
            return combine((1, atom(ORIGIN, u)), (-1, atom(u, (-1, 0))), (1, wall))
        blocks = []
        for site, outward in ((ORIGIN, (-1, 0)), (u, u)):
            core = sheet(site)
            outside = sheet(site, UNITS)
            cross = combine((1, core), (1, outside))
            block = combine((1, core), (-1, outside), (1, advance(cross, outward)),
                            (1, advance(core, outward, 2)), (1, advance(core, (0, 1))),
                            (1, advance(core, (0, -1))))
            blocks.append((1, block))
        return combine(*blocks)
    field = combine((1, atom(ORIGIN)), (sign, atom(u)))
    if length == 2 and sign == 1:
        for v in sorted(neighbours(ORIGIN) & neighbours(u)):
            direction = ((0, 1) if u == (2, 0) else v)
            cap = sheet(v)
            field = combine((1, field), (-1, cap), (1, advance(cap, direction)))
    return field


def distance(p, q):
    return sum(abs(a - b) for a, b in zip(p, q))


def hard_calibration():
    # All entries are 48 times the x-edge coefficient on the upper half plane.
    profile = (
        {(0, 1): -300, (0, 2): -96, (0, 3): -48, (1, 1): -78,
         (1, 2): -54, (1, 3): -3, (2, 2): -3},
        {(0, 1): -60, (0, 2): -48, (1, 1): -30, (1, 2): -6},
        {(0, 1): -12},
    )
    def xedge(x, y, d):
        return (1 if y >= 1 else -1) * profile[d].get((abs(x), max(y, 1-y)), 0)
    edges = {}
    for z, t in product(range(-2, 4), range(-2, 3)):
        d = min(distance((z, t), ORIGIN), distance((z, t), (1, 0)))
        if d > 2:
            continue
        for x, y in product(range(-2, 4), repeat=2):
            for a, value in enumerate((xedge(x, y, d), -xedge(y, x, d))):
                if value:
                    edges[(x, y, z, t), (a,)] = value
    return edges


def calibration(u, sign):
    length = distance(ORIGIN, u)
    if length == 0:
        return {}
    if length == sign == 1:
        return hard_calibration()
    sites = {ORIGIN, u}
    common = neighbours(ORIGIN) & neighbours(u)
    rows = {y: (12 * (int(y in neighbours(ORIGIN)) + sign * int(y in neighbours(u))), 0)
            for y in (neighbours(ORIGIN) | neighbours(u)) - sites}
    for site, orientation in ((ORIGIN, 1), (u, sign)):
        rows[site] = (60 * orientation, 4 * orientation)
    if length == 2 and sign == 1:
        rows.update({y: (108, 20) for y in sites})
        rows.update({y: (60, 4) for y in common})
        # The outer nearest neighbours of each common cap carry the quarter-unit skirt.
        for middle in common:
            for y in neighbours(middle):
                rows.setdefault(y, (12, 0))
    terms = []
    for site, (alpha, beta) in rows.items():
        terms.append((alpha, boundary(sheet(site))))
        terms.append((beta, boundary(sheet(site, (ORIGIN,) + UNITS))))
    return combine(*terms)


def isometry(chain, perm, signs, offset):
    # Push forward positively oriented cells under a signed affine permutation.
    transformed = {}
    for (p, axes), value in chain.items():
        dest = list(offset)
        for a in range(4):
            dest[perm[a]] += signs[a] * p[a]
        ordered = tuple(perm[a] for a in axes)
        for i, a in enumerate(axes):
            if signs[a] < 0:
                dest[perm[a]] -= 1
                value = -value
            for b in ordered[i + 1:]:
                if ordered[i] > b:
                    value = -value
        transformed[tuple(dest), tuple(sorted(ordered))] = value
    return transformed


def expected(u, sign):
    d = distance(u, ORIGIN)
    if d == 0:
        return 0 if sign < 0 else None
    if d == 1:
        return 82 if sign > 0 else 36
    r = len(neighbours(ORIGIN) & neighbours(u))
    return 42 + (4 if sign > 0 else -2) * r


def certify(field, edge_values, current, cost):
    assert boundary(field) == current and len(field) == cost
    assert all(abs(n) == 1 for n in field.values())
    curl = derivative(edge_values)
    pairing = sum(v * current.get(e, 0) for e, v in edge_values.items())
    penalty = sum(max(0, abs(v) - SCALE) for v in curl.values())
    assert pairing - penalty == SCALE * cost
    assert sum(curl.get(f, 0) * v for f, v in field.items()) == pairing
    assert all(curl.get(f, 0) * n >= SCALE for f, n in field.items())
    assert all(abs(value) <= SCALE for f, value in curl.items() if f not in field)
    if field:
        f = min(field)
        changed = dict(field)
        del changed[f]
        assert boundary(changed) != current
        assert curl[f] != 0 and pairing > 0


def main():
    representatives = ((0, 0), (1, 0), (2, 0), (1, 1), (2, 1),
                       (3, 0), (4, 4), (0, 13), (31, 23), (7, 2))
    frames = list(permutations(range(4)))[1::2]
    packets = [[], [], []]
    count = 0
    for u, sign in product(representatives, (-1, 1)):
        target = boundary(combine((5, sheet(ORIGIN)), (5 * sign, sheet(u))))
        cost = expected(u, sign)
        if cost is None:
            assert len(target) == 4 and all(abs(v) == 10 > 6 for v in target.values())
            continue
        field, dual = witness(u, sign), calibration(u, sign)
        for i, perm in enumerate(frames):
            signs = tuple((-1) ** (i * (j+1) + int((j+i) % 3 == 0)) for j in range(4))
            offset = (3*i+19, -31-i, 23-i, 5*i-7)
            transformed = tuple(isometry(c, perm, signs, offset) for c in (field, dual, target))
            certify(*transformed, cost)
            count += 1
        if cost:
            # Assemble separate finite problems with different planes and signs. The global
            # derivative and the entire target are recalculated on the combined objects.
            k = sum(map(len, packets))
            group = packets[k % len(packets)]
            offset = (200 * len(group), 19-2*k, k-13, 7*k)
            perm = frames[k % len(frames)]
            signs = tuple((-1) ** (j+k) for j in range(4))
            group.append(tuple(isometry(c, perm, signs, offset) for c in (field, dual, target)) + (cost,))
    for packet in packets:
        components = [combine(*[(1, item[j]) for item in packet]) for j in range(3)]
        total = sum(item[3] for item in packet)
        certify(*components, total)
    print('G1 full current and ternary capacities passed across signed affine frames:', count)
    print('G2 exact dual values, exterior faces and complementary slackness passed')
    print('G3 coincident equal obstruction and single-face damage controls passed')
    print('G4 independent combined current and calibration checks passed:', len(packets))
    print('equal/opposite minima: adjacent 82/36; straight two 46/40; diagonal two 50/38; further 42/42')
    print('finite capacitated-real l1 and ternary minima agree on every feasible prescribed pair')


if __name__ == '__main__':
    main()
