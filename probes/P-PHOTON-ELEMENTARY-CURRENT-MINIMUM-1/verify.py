"""Exact incidence, projection and equality audits for a prescribed cubical current."""

from collections import Counter
from itertools import combinations, product


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def move(point, axis, distance, periods):
    v = list(point)
    v[axis] += distance
    if periods:
        v[axis] %= periods[axis]
    return tuple(v)


def bd_cell(cell, periods):
    anchor, axes = cell
    result = {}
    for i, axis in enumerate(axes):
        sign = (-1) ** i
        rest = axes[:i] + axes[i+1:]
        result[(move(anchor, axis, 1, periods), rest)] = sign
        result[(anchor, rest)] = -sign
    return result


def boundary(chain, periods):
    result = Counter()
    for cell, value in chain.items():
        for face, sign in bd_cell(cell, periods).items():
            result[face] += value * sign
    return {f: n for f, n in result.items() if n}


def adjacent_faces(edge, d, periods):
    anchor, (axis,) = edge
    for other in range(d):
        if axis != other:
            plane = tuple(sorted((axis, other)))
            yield (anchor, plane)
            yield (move(anchor, other, -1, periods), plane)


def projection(chain, plane):
    amounts = Counter()
    for (x, axes), n in chain.items():
        if axes == plane:
            amounts[tuple(x[i] for i in plane)] += n
    return amounts


def cups_from_rails(base, directions, d, periods):
    point, plane = base
    field = {base: 1}
    for axis, step in directions:
        cap = (move(point, axis, step, periods), plane)
        require(cap not in field, 'distinct cap')
        field[cap] = 1
        for edge, sign in bd_cell(base, periods).items():
            side = (edge[0] if step == 1 else move(edge[0], axis, -1, periods),
                    tuple(sorted((edge[1][0], axis))))
            require(side not in field, 'distinct side')
            field[side] = sign * bd_cell(side, periods)[edge]
    return field


def audit_families():
    cases = 0
    for d, periods in ((2, None), (3, None), (4, (3, 3, 3, 3)),
                       (5, None), (6, (3, 4, 3, 4, 3, 4))):
        site = tuple(n-1 for n in periods) if periods else tuple(-i for i in range(d))
        plane = (0, d-1)
        base = (site, plane)
        directions = [(i, s) for i in range(d) if i not in plane for s in (-1, 1)]
        seen = set()
        for k in range(len(directions)+1):
            q = k+1
            for subset in combinations(directions, k):
                field = cups_from_rails(base, subset, d, periods)
                require(boundary(field, periods) == {e:q*v for e, v in bd_cell(base, periods).items()},
                        'prescribed entire current')
                require(len(field) == 5*q-4 and set(field.values()) <= {-1,1}, 'sharp size')
                require(projection(field, plane) == {tuple(site[i] for i in plane):q}, 'unit flux column')
                code = frozenset(field.items())
                require(code not in seen, 'different subsets are different minimizer candidates')
                seen.add(code)
                cases += 1
        require(len(seen) == 2 ** len(directions), 'all transverse choices')
    return cases


def audit_local_certificates(periods, plane, site):
    base = (site, plane)
    boundary_edges = bd_cell(base, periods)
    other = []
    for e, target_sign in boundary_edges.items():
        neighbours = list(adjacent_faces(e, 4, periods))
        require(len(set(neighbours)) == 6 and base in neighbours, 'six genuine incident faces')
        row = []
        for face in neighbours:
            if face != base:
                coeff = target_sign * bd_cell(face, periods)[e]
                require(sum(k in boundary_edges for k in bd_cell(face, periods)) == 1,
                        'outer dependency meets exactly one target edge')
                require(face[1] != plane or coeff == -1, 'coplanar outer orientation')
                row.append((face, coeff))
        other.append(tuple(row))
    require(len({face for row in other for face, _ in row}) == 20, 'twenty distinct outer faces')
    axes_lengths = [periods[i] for i in plane]
    area = axes_lengths[0]*axes_lengths[1]
    xy_base = tuple(site[i] for i in plane)
    xy_cells = list(product(*(range(n) for n in axes_lengths)))
    successes = []
    count = 0
    for p in (0,1):
        # If p=0 each outer face is required, if p=1 one of five outer faces is omitted per edge.
        # p=-1 cannot reach five at any target edge. Every chosen face has the forced sign.
        choices = product(range(5), repeat=4) if p else [(-1,)*4]
        for omitted in choices:
            chosen = {base:1} if p else {}
            for k, row in enumerate(other):
                chosen.update((face, sign) for j, (face, sign) in enumerate(row) if j != omitted[k])
            current = boundary(chosen, periods)
            require(all(current[e] == 5*v for e, v in boundary_edges.items()), 'four prescribed edges')
            projected = projection(chosen, plane)
            on_plane = sum(f[1] == plane for f in chosen)
            # Any tentative size <=21 has |c|<=21 by looking at a noncentral projected cell.
            # Check all such integer winding sheets. Their projected deficit costs at least its l1 norm.
            for winding in range(-21,22):
                # Native projected row is 5 times the base square plus a constant sheet.
                needed = sum(abs(winding + 5 * (x == xy_base) - projected[x]) for x in xy_cells)
                lower = len(chosen) + needed
                if winding:
                    require(abs(5+winding)+(area-1)*abs(winding)+len(chosen)-on_plane >= 24,
                            'nonzero wrapping flux cannot minimize')
                if lower <= 21:
                    require(lower == 21 and winding == 0 and p == 1, 'only equality admissible')
                    require(on_plane == 1, 'every required outer side is transverse')
                    successes.append(chosen)
            count += 1
    require(count == 626 and len(successes) == 1, 'unique equality boundary star')
    shell = successes[0]
    caps = {f:v for f,v in cups_from_rails(base, [(j,s) for j in range(4) if j not in plane
                                                   for s in (-1,1)], 4, periods).items() if f not in shell}
    residual = boundary(shell, periods)
    desired = {edge:5*sgn for edge,sgn in boundary_edges.items()}
    deficit = Counter(desired)
    deficit.subtract(residual)
    deficit = {e:v for e,v in deficit.items() if v}
    require(len(deficit) == 16 and boundary(caps, periods) == deficit, 'four separate directed cap loops')
    for cap in caps:
        bad = dict(caps)
        bad[cap] = -1
        require(boundary(bad, periods) != deficit, 'flipped cap is a wrong-current control')
    require(len(shell) == 17 and residual != desired, 'target-edge counts alone admit an incomplete shell')
    return count


if __name__ == '__main__':
    families = audit_families()
    print(f'G1 PASS {families} oriented cup fields; full integer boundaries, projections and sizes')
    for periods, plane, site in (((3,3,3,3),(0,1),(2,2,2,2)),
                                ((3,4,3,5),(0,3),(2,3,2,4)),
                                ((4,4,4,4),(1,2),(0,3,3,1))):
        count = audit_local_certificates(periods, plane, site)
        print(f'G2 PASS periods={periods} plane={plane}; {count} local stars, unique equality, four caps')
    print('G3 PASS negative cap signs and the incomplete seventeen-face shell are rejected')
    print('The minimum is 21 with one oriented minimizer; the proof covers all fields in the stated domains.')
