#!/usr/bin/env python3
"""Blind, same-session golden-quaternion countercheck of lane A."""

from collections import Counter, defaultdict
from itertools import combinations, permutations, product


ZERO = (0, 0)
ONE = (1, 0)
PHI = (0, 1)
PHI_INVERSE = (-1, 1)
IDENTITY = ((2, 0), ZERO, ZERO, ZERO)
S = (ZERO, (2, 0), ZERO, ZERO)
T = (PHI_INVERSE, (-1, 0), ZERO, PHI)


def check(condition, message):
    if not condition:
        raise SystemExit(f"COUNTEREXAMPLE {message}")


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def scale(scalar, value):
    return scalar * value[0], scalar * value[1]


def mul(a, b):
    return a[0] * b[0] + a[1] * b[1], a[0] * b[1] + a[1] * b[0] + a[1] * b[1]


def total(values):
    result = ZERO
    for value in values:
        result = add(result, value)
    return result


def halve(value):
    check(all(coefficient % 2 == 0 for coefficient in value), f"nonintegral half of {value}")
    return value[0] // 2, value[1] // 2


def sign(value):
    a, b = value
    rational = 2 * a + b
    if rational >= 0 and b >= 0:
        return int(rational != 0 or b != 0)
    if rational <= 0 and b <= 0:
        return -1
    comparison = rational * rational - 5 * b * b
    check(comparison != 0, f"unexpected rational equality of sqrt(5) at {value}")
    return 1 if rational * comparison > 0 else -1


def orientation(indices):
    inversions = sum(a > b for a, b in combinations(indices, 2))
    return (-1) ** inversions


def q_conjugate(q):
    return q[0], *(scale(-1, part) for part in q[1:])


def q_product(left, right):
    a, x, y, z = left
    b, u, v, w = right
    return (
        halve(total((mul(a, b), scale(-1, mul(x, u)), scale(-1, mul(y, v)), scale(-1, mul(z, w))))),
        halve(total((mul(a, u), mul(x, b), mul(y, w), scale(-1, mul(z, v))))),
        halve(total((mul(a, v), mul(y, b), mul(z, u), scale(-1, mul(x, w))))),
        halve(total((mul(a, w), mul(z, b), mul(x, v), scale(-1, mul(y, u))))),
    )


def doubled_dot(a, b):
    return halve(total(mul(x, y) for x, y in zip(a, b)))


def build_vertices():
    points = set()
    for position, direction in product(range(4), (-2, 2)):
        points.add(tuple((direction, 0) if index == position else ZERO for index in range(4)))
    points.update(tuple((direction, 0) for direction in directions)
                  for directions in product((-1, 1), repeat=4))
    for order in permutations(range(4)):
        if orientation(order) != 1:
            continue
        for signs in product((-1, 1), repeat=3):
            entries = (ZERO, scale(signs[0], ONE), scale(signs[1], PHI), scale(signs[2], PHI_INVERSE))
            points.add(tuple(entries[index] for index in order))
    check(len(points) == 120, "coordinate vertex count")
    check(all(doubled_dot(point, point) == (2, 0) for point in points), "unit quaternion norm")
    check(all(tuple(scale(-1, x) for x in point) in points for point in points), "antipodes")
    check(all(point in points for point in (IDENTITY, S, T)), "marked quaternion generators")
    st = q_product(S, T)
    check(st[0] == ONE and T[0] == PHI_INVERSE, "marked traces")
    check(S[1] == (2, 0) and T[2] == ZERO and T[3] != ZERO and st[2] != ZERO,
          "ordered quaternion frame has nonzero determinant")

    seen = {IDENTITY}
    pending = [IDENTITY]
    while pending:
        for generator in (S, T):
            point = q_product(pending[-1], generator)
            check(point in points, f"generator leaves the coordinate set at {point}")
            if point not in seen:
                seen.add(point)
                pending.append(point)
                break
        else:
            pending.pop()
    check(seen == points, "marked group closure is the complete coordinate set")
    return sorted(points)


def build_complex(points):
    size = len(points)
    dots = [[doubled_dot(x, y) for y in points] for x in points]
    adjacency = defaultdict(set)
    edges = []
    for left, right in combinations(range(size), 2):
        position = sign(add(dots[left][right], scale(-1, PHI)))
        check(position <= 0, f"closer distinct pair {(left, right)}")
        if position == 0:
            adjacency[left].add(right)
            adjacency[right].add(left)
            edges.append((left, right))
    triangles = sorted((a, b, c) for a, b in edges for c in adjacency[a] & adjacency[b] if c > b)
    facets = sorted((a, b, c, d) for a, b, c in triangles
                    for d in adjacency[a] & adjacency[b] & adjacency[c] if d > c)
    check(tuple(map(len, (points, edges, triangles, facets))) == (120, 720, 1200, 600), "f-vector")

    ridge_count = Counter()
    edge_count = Counter()
    support = (2, 3)
    for facet in facets:
        ridge_count.update(combinations(facet, 3))
        edge_count.update(combinations(facet, 2))
        for vertex in range(size):
            gap = add(support, scale(-1, total(dots[f][vertex] for f in facet)))
            if vertex in facet:
                check(gap == ZERO, f"support misses a facet vertex {(facet, vertex)}")
            else:
                check(sign(gap) == 1, f"support includes another vertex {(facet, vertex)}")
    check(ridge_count == dict.fromkeys(triangles, 2), "every triangular ridge has two facets")
    check(edge_count == dict.fromkeys(edges, 5), "every edge has five facets")
    return ([tuple([i]) for i in range(size)], edges, triangles, facets)


def action_permutations(points):
    index = {point: key for key, point in enumerate(points)}
    left = [tuple(index[q_product(g, h)] for h in points) for g in points]
    right = [tuple(index[q_product(h, g)] for h in points) for g in (S, T)]
    inversion = tuple(index[q_conjugate(q)] for q in points)
    return left, [left[index[S]], left[index[T]], *right, inversion]


def check_flag_orbit(flag_actions, facets):
    start = facets[0]
    seen = {start}
    pending = [start]
    while pending:
        flag = pending.pop()
        for action in flag_actions:
            image = tuple(action[vertex] for vertex in flag)
            if image not in seen:
                seen.add(image)
                pending.append(image)
    check({tuple(sorted(flag)) for flag in seen} == set(facets), "all flag facets reached")
    check(len(seen) == 600 * 24, "full flag transitivity")


def cell_orbits(cells, left):
    available = set(cells)
    lookup = {}
    representatives = []
    for cell in cells:
        if cell in lookup:
            continue
        orbit_index = len(representatives)
        representatives.append(cell)
        images = set()
        for action in left:
            oriented = tuple(action[vertex] for vertex in cell)
            image = tuple(sorted(oriented))
            check(image in available and image not in images, f"cell action fails freeness at {cell}")
            check(image not in lookup, f"distinct cell orbits overlap at {image}")
            images.add(image)
            lookup[image] = orbit_index, orientation(oriented)
        check(len(images) == 120, f"cell orbit length for {cell}")
    return representatives, lookup


def boundary(source, target, target_size):
    matrix = [[0] * len(source) for _ in range(target_size)]
    for column, cell in enumerate(source):
        for omitted in range(len(cell)):
            face = cell[:omitted] + cell[omitted + 1:]
            row, relative_orientation = target[face]
            matrix[row][column] += (-1) ** omitted * relative_orientation
    return matrix


def swap_columns(matrix, a, b):
    for row in matrix:
        row[a], row[b] = row[b], row[a]


def smith(matrix):
    matrix = [row[:] for row in matrix]
    rows, columns = len(matrix), len(matrix[0])
    diagonal = []
    for k in range(min(rows, columns)):
        nonzero = next(((i, j) for i in range(k, rows) for j in range(k, columns) if matrix[i][j]), None)
        if nonzero is None:
            break
        i, j = nonzero
        matrix[k], matrix[i] = matrix[i], matrix[k]
        swap_columns(matrix, k, j)
        while True:
            i = next((i for i in range(k + 1, rows) if matrix[i][k]), None)
            if i is not None:
                multiple = matrix[i][k] // matrix[k][k]
                matrix[i] = [x - multiple * y for x, y in zip(matrix[i], matrix[k])]
                if matrix[i][k]:
                    matrix[k], matrix[i] = matrix[i], matrix[k]
                continue
            j = next((j for j in range(k + 1, columns) if matrix[k][j]), None)
            if j is not None:
                multiple = matrix[k][j] // matrix[k][k]
                for row in matrix:
                    row[j] -= multiple * row[k]
                if matrix[k][j]:
                    swap_columns(matrix, k, j)
                continue
            bad = next((i for i in range(k + 1, rows)
                        if any(matrix[i][j] % matrix[k][k] for j in range(k + 1, columns))), None)
            if bad is None:
                break
            matrix[k] = [x + y for x, y in zip(matrix[k], matrix[bad])]
        if matrix[k][k] < 0:
            matrix[k] = [-value for value in matrix[k]]
        diagonal.append(matrix[k][k])
    check(all(not value or i == j for i, row in enumerate(matrix) for j, value in enumerate(row)),
          "Smith reduction leaves off-diagonal entries")
    check(all(right % left == 0 for left, right in zip(diagonal, diagonal[1:])), "Smith divisibility")
    return tuple(diagonal)


def check_quotient(cells, left):
    orbits = [cell_orbits(dimension, left) for dimension in cells]
    counts = tuple(len(representatives) for representatives, _ in orbits)
    check(counts == (1, 6, 10, 5), "quotient cell counts")
    matrices = []
    for lower, higher in zip(orbits, orbits[1:]):
        representatives, lookup = lower
        matrices.append(boundary(higher[0], lookup, len(representatives)))
    for lower, higher in zip(matrices, matrices[1:]):
        check(all(not sum(x * y for x, y in zip(row, column)) for row in lower for column in zip(*higher)),
              "boundary composite is nonzero")
    diagonals = tuple(smith(matrix) for matrix in matrices)
    check(diagonals == ((), (1,) * 6, (1,) * 4), f"Smith diagonals {diagonals}")
    print(f"quaternion quotient counts {counts}; Smith diagonals {diagonals}")
    for degree, matrix in enumerate(matrices, 1):
        print(f"boundary d{degree} in quaternion orbit coordinates")
        for row in matrix:
            print(" ".join(map(str, row)))


def main():
    points = build_vertices()
    cells = build_complex(points)
    left, flag_actions = action_permutations(points)
    check_flag_orbit(flag_actions, cells[3])
    print("quaternion 600-cell counts (120, 720, 1200, 600); flags 14400; strict supports 600")
    check_quotient(cells, left)


if __name__ == "__main__":
    main()
