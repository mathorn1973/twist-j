"""Independent integral cycle and Smith checker for the operation complexes."""

from collections import deque


def smith_factors(matrix):
    """Use unimodular Euclidean row and column operations on a copy."""
    work = [row.copy() for row in matrix]
    height, width = len(work), len(work[0])
    factors = []
    for pivot in range(min(height, width)):
        first = next(
            ((i, j) for i in range(pivot, height)
             for j in range(pivot, width) if work[i][j]),
            None,
        )
        if first is None:
            break
        row, col = first
        work[pivot], work[row] = work[row], work[pivot]
        for line in work:
            line[pivot], line[col] = line[col], line[pivot]
        while True:
            lower = next((i for i in range(pivot + 1, height) if work[i][pivot]), None)
            if lower is not None:
                quotient = work[lower][pivot] // work[pivot][pivot]
                work[lower] = [x - quotient * y for x, y in zip(work[lower], work[pivot])]
                if work[lower][pivot]:
                    work[lower], work[pivot] = work[pivot], work[lower]
                continue
            right = next((j for j in range(pivot + 1, width) if work[pivot][j]), None)
            if right is not None:
                quotient = work[pivot][right] // work[pivot][pivot]
                for line in work:
                    line[right] -= quotient * line[pivot]
                if work[pivot][right]:
                    for line in work:
                        line[pivot], line[right] = line[right], line[pivot]
                continue
            offender = next(
                (i for i in range(pivot + 1, height)
                 if any(x % work[pivot][pivot] for x in work[i][pivot + 1:])),
                None,
            )
            if offender is None:
                break
            work[pivot] = [x + y for x, y in zip(work[pivot], work[offender])]
        if work[pivot][pivot] < 0:
            work[pivot] = [-x for x in work[pivot]]
        factors.append(work[pivot][pivot])
    for i, row in enumerate(work):
        for j, entry in enumerate(row):
            assert entry == (factors[i] if i == j and i < len(factors) else 0)
    assert all(b % a == 0 for a, b in zip(factors, factors[1:]))
    return factors


def path_chain(edges, path, start):
    """Translate a closed signed attaching path to its integral 1-chain."""
    position = start
    chain = [0] * len(edges)
    for edge_index, direction in path:
        source, target = edges[edge_index]
        if direction == -1:
            source, target = target, source
        assert position == source
        position = target
        chain[edge_index] += direction
    assert position == start
    return chain


def tree_path(adjacency, start, finish):
    """Return the signed edge indices on the unique tree path."""
    pending = deque([start])
    predecessor = {start: None}
    while pending:
        source = pending.popleft()
        if source == finish:
            break
        for target, edge, sign in adjacency[source]:
            if target not in predecessor:
                predecessor[target] = (source, edge, sign)
                pending.append(target)
    assert finish in predecessor
    path = []
    while finish != start:
        finish, edge, sign = predecessor[finish]
        path.append((edge, sign))
    return path[::-1]


def chain_panel(m, n):
    size = m * n

    def vertex(a, b):
        return (a % m) * n + b % n

    def move_a(a, b):
        return vertex(a, b)

    def move_b(a, b):
        return size + vertex(a, b)

    sites = [(a, b) for a in range(m) for b in range(n)]
    edges = [(vertex(a, b), vertex(a + 1, b)) for a, b in sites]
    edges.extend((vertex(a, b), vertex(a, b + 1)) for a, b in sites)
    incidence = [[0] * len(edges) for _ in sites]
    for index, (source, target) in enumerate(edges):
        incidence[source][index] -= 1
        incidence[target][index] += 1

    square_columns = []
    for a, b in sites:
        path = [
            (move_a(a, b), 1),
            (move_b(a + 1, b), 1),
            (move_a(a, b + 1), -1),
            (move_b(a, b), -1),
        ]
        square_columns.append(path_chain(edges, path, vertex(a, b)))

    round_path = [(move_a(a, 0), 1) for a in range(m)]
    round_path.extend((move_b(0, b), -1) for b in reversed(range(n)))
    round_column = path_chain(edges, round_path, 0)
    all_columns = square_columns + [round_column]

    tree = {move_a(a, 0) for a in range(m - 1)}
    tree.update(move_b(a, b) for a in range(m) for b in range(n - 1))
    assert len(tree) == size - 1
    adjacency = [[] for _ in sites]
    for index in sorted(tree):
        source, target = edges[index]
        adjacency[source].append((target, index, 1))
        adjacency[target].append((source, index, -1))
    # Connectivity plus |V|-1 edges certifies a tree.
    for index in range(size):
        tree_path(adjacency, 0, index)

    chords = [index for index in range(len(edges)) if index not in tree]
    basis = []
    for index in chords:
        source, target = edges[index]
        closed = [(index, 1)] + tree_path(adjacency, target, source)
        basis.append(path_chain(edges, closed, source))
    assert len(basis) == size + 1
    for j, column in enumerate(basis):
        assert [column[index] for index in chords] == [
            int(i == j) for i in range(len(chords))
        ]

    # Chord coefficients determine a cycle integrally: a cycle supported
    # only on a tree vanishes, by successively taking its leaf boundaries.
    for relator in all_columns:
        assert all(not sum(a * b for a, b in zip(row, relator)) for row in incidence)
        coordinates = [relator[index] for index in chords]
        assert relator == [
            sum(coefficient * column[index] for coefficient, column in zip(coordinates, basis))
            for index in range(len(edges))
        ]

    cycle_square = [[column[index] for column in square_columns] for index in chords]
    cycle_round = [[column[index] for column in all_columns] for index in chords]
    smith = list(map(smith_factors, (incidence, cycle_square, cycle_round)))
    assert smith == [[1] * (size - 1), [1] * (size - 1), [1] * size]
    rank_1, rank_square, rank_round = map(len, smith)
    cycle_rank = len(edges) - rank_1
    homology = [
        [size - rank_1, cycle_rank, 0],
        [size - rank_1, cycle_rank - rank_square, len(square_columns) - rank_square],
        [size - rank_1, cycle_rank - rank_round, len(all_columns) - rank_round],
    ]
    assert homology == [[1, size + 1, 0], [1, 2, 1], [1, 1, 1]]
    return {
        "dimensions": [m, n],
        "d1": incidence,
        "squares": [list(row) for row in zip(*square_columns)],
        "round": round_column,
        "ranks": [rank_1, rank_square, rank_round],
        "homology": homology,
        "smith": smith,
    }


def run():
    return [chain_panel(m, n) for m, n in ((9, 5), (7, 6))]
