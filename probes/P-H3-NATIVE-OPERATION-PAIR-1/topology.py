# SPDX-License-Identifier: Apache-2.0
"""Integer operation-path complexes, not spatial geometry."""

from math import gcd


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def multiply(a, b):
    if not a:
        return []
    assert len(a[0]) == len(b)
    cols = list(zip(*b))
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def unit_smith(original):
    """Produce and check a unimodular unit-diagonal certificate.

    A Euclidean fallback creates a unit when the remaining block has
    content one but no visible unit. A certified nonunit factor rejects
    the frozen no-torsion prediction. All operations are elementary.
    """
    a = [row[:] for row in original]
    rows, cols = len(a), len(a[0])
    left, right = identity(rows), identity(cols)
    rank = 0
    while rank < min(rows, cols):
        pivot = next(((i, j) for i in range(rank, rows)
                      for j in range(rank, cols) if abs(a[i][j]) == 1), None)
        if pivot is None:
            nonzero = [(abs(a[i][j]), i, j) for i in range(rank, rows)
                       for j in range(rank, cols) if a[i][j]]
            if not nonzero:
                break
            _, i, j = min(nonzero)
            a[rank], a[i] = a[i], a[rank]
            left[rank], left[i] = left[i], left[rank]
            for matrix in (a, right):
                for row in matrix:
                    row[rank], row[j] = row[j], row[rank]
            while abs(a[rank][rank]) != 1:
                changed = False
                for i in range(rank+1, rows):
                    if a[i][rank]:
                        coefficient = a[i][rank]//a[rank][rank]
                        for matrix in (a, left):
                            matrix[i] = [x-coefficient*y for x, y
                                         in zip(matrix[i], matrix[rank])]
                        if a[i][rank]:
                            a[rank], a[i] = a[i], a[rank]
                            left[rank], left[i] = left[i], left[rank]
                        changed = True
                        break
                if changed:
                    continue
                for j in range(rank+1, cols):
                    if a[rank][j]:
                        coefficient = a[rank][j]//a[rank][rank]
                        for matrix in (a, right):
                            for row in matrix:
                                row[j] -= coefficient*row[rank]
                        if a[rank][j]:
                            for matrix in (a, right):
                                for row in matrix:
                                    row[rank], row[j] = row[j], row[rank]
                        changed = True
                        break
                if changed:
                    continue
                offender = next((i for i in range(rank+1, rows)
                                 if any(a[i][j] % a[rank][rank]
                                        for j in range(rank+1, cols))), None)
                assert offender is not None, 'certified nonunit Smith factor'
                for matrix in (a, left):
                    matrix[rank] = [x+y for x, y in
                                    zip(matrix[rank], matrix[offender])]
            pivot = (rank, rank)
        i, j = pivot
        a[rank], a[i] = a[i], a[rank]
        left[rank], left[i] = left[i], left[rank]
        for matrix in (a, right):
            for row in matrix:
                row[rank], row[j] = row[j], row[rank]
        if a[rank][rank] == -1:
            a[rank] = [-v for v in a[rank]]
            left[rank] = [-v for v in left[rank]]
        assert a[rank][rank] == 1
        for i in range(rows):
            if i == rank:
                continue
            coefficient = a[i][rank]
            if coefficient:
                a[i] = [x-coefficient*y for x, y in zip(a[i], a[rank])]
                left[i] = [x-coefficient*y for x, y in zip(left[i], left[rank])]
        for j in range(cols):
            if j == rank:
                continue
            coefficient = a[rank][j]
            if coefficient:
                for matrix in (a, right):
                    for row in matrix:
                        row[j] -= coefficient*row[rank]
        rank += 1
    expected = [[int(i == j and i < rank) for j in range(cols)]
                for i in range(rows)]
    assert a == expected
    assert multiply(multiply(left, original), right) == expected, 'Smith certificate'
    return rank


def build(m, n):
    vertices = m*n
    edges = 2*vertices

    def vertex(a, b):
        return (a % m)*n+b % n

    def edge_a(a, b):
        return vertex(a, b)

    def edge_b(a, b):
        return vertices+vertex(a, b)

    endpoints = []
    for kind in (0, 1):
        for a in range(m):
            for b in range(n):
                endpoints.append((vertex(a, b), vertex(a+1, b) if kind == 0
                                  else vertex(a, b+1)))
    d1 = [[0]*edges for _ in range(vertices)]
    for e, (source, target) in enumerate(endpoints):
        d1[source][e] -= 1
        d1[target][e] += 1
    squares = [[0]*vertices for _ in range(edges)]
    for a in range(m):
        for b in range(n):
            v = vertex(a, b)
            for e, sign in ((edge_a(a, b), 1), (edge_b(a+1, b), 1),
                            (edge_a(a, b+1), -1), (edge_b(a, b), -1)):
                squares[e][v] += sign
    round_column = [0]*edges
    for a in range(m):
        round_column[edge_a(a, 0)] += 1
    for b in range(n):
        round_column[edge_b(0, b)] -= 1
    completed = [row+[r] for row, r in zip(squares, round_column)]
    assert not any(any(row) for row in multiply(d1, completed)), 'boundary squared'

    # Explicit comb tree. Each root path uses A(a,0), then B(a,b).
    tree = {edge_a(a, 0) for a in range(m-1)}
    tree.update(edge_b(a, b) for a in range(m) for b in range(n-1))
    assert len(tree) == vertices-1
    chords = [e for e in range(edges) if e not in tree]
    paths = []
    for a in range(m):
        for b in range(n):
            path = [0]*edges
            for k in range(a):
                path[edge_a(k, 0)] = 1
            for k in range(b):
                path[edge_b(a, k)] = 1
            paths.append(path)
    cycles = [[0]*len(chords) for _ in range(edges)]
    for column, e in enumerate(chords):
        source, target = endpoints[e]
        for k in range(edges):
            cycles[k][column] = int(k == e)+paths[source][k]-paths[target][k]
    assert not any(any(row) for row in multiply(d1, cycles))
    assert [cycles[e] for e in chords] == identity(len(chords))
    cycle_square = [squares[e][:] for e in chords]
    cycle_complete = [completed[e][:] for e in chords]
    assert multiply(cycles, cycle_square) == squares
    assert multiply(cycles, cycle_complete) == completed

    ranks = [unit_smith(d1), unit_smith(squares), unit_smith(completed)]
    assert ranks == [vertices-1, vertices-1, vertices]
    assert unit_smith(cycle_square) == vertices-1
    assert unit_smith(cycle_complete) == vertices
    homology = [[1, len(chords), 0],
                [1, len(chords)-ranks[1], vertices-ranks[1]],
                [1, len(chords)-ranks[2], vertices+1-ranks[2]]]
    assert homology == [[1, vertices+1, 0], [1, 2, 1], [1, 1, 1]]

    # Chain refinement into actual forward F ticks. Both axial loops
    # map to one entire native period; every relation boundary maps to0.
    assert gcd(m, n) == 1
    period = 2*vertices
    native_cut = [2*((n*a+m*b) % vertices)
                  for a in range(m) for b in range(n)]
    assert len(set(native_cut)) == vertices
    refinement = [[0]*edges for _ in range(period)]
    for e, (source, target) in enumerate(endpoints):
        duration = 2*n if e < vertices else 2*m
        assert (native_cut[source]+duration) % period == native_cut[target]
        for t in range(duration):
            refinement[(native_cut[source]+t) % period][e] += 1
    assert not any(any(row) for row in multiply(refinement, completed))
    for loop in ([edge_a(a, 0) for a in range(m)],
                 [edge_b(0, b) for b in range(n)]):
        assert [sum(refinement[t][e] for e in loop)
                for t in range(period)] == [1]*period

    return {'dimensions': [m, n], 'd1': d1, 'squares': squares,
            'round': round_column, 'ranks': ranks, 'homology': homology,
            'smith': [[1]*rank for rank in ranks]}


def run():
    return [build(9, 5), build(7, 6)]
