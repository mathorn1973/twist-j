"""Literal ready section, elapsed paths and exact integral incidence."""

import hashlib
import json


PHASES = (
    (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (-1, -1, -1, -1),
)
ZERO = (0, 0, 0, 0)
W = (1, 0, -1, 0)


def freeze_state(state):
    p, field = state
    return p, tuple(tuple(tuple(word) for word in cell) for cell in field)


def digest(value):
    encoded = json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=True)
    return hashlib.sha256(encoded.encode('ascii')).hexdigest()


def read_mark(state):
    """Use only after literal membership in the ready section."""
    p, field = state
    assert p == 0
    clk = field[0][2]
    assert clk in (ZERO, W)
    return int(clk == W), PHASES.index(field[1][0]), PHASES.index(field[5][0])


def column_radiation(state, column):
    _, field = state
    words = [word for cell in field[4 * column:4 * column + 4] for word in cell[2:]]
    return tuple(map(sum, zip(*words)))


def identity(size):
    return [[int(row == column) for column in range(size)] for row in range(size)]


def matmul(left, right):
    columns = list(zip(*right))
    return [[sum(a * b for a, b in zip(row, column)) for column in columns]
            for row in left]


def incidence(edges):
    matrix = [[0] * len(edges) for _ in edges]
    for column, (source, target) in enumerate(edges):
        matrix[source][column] -= 1
        matrix[target][column] += 1
    return matrix


def smith_incidence(original):
    """Unit-pivot incidence reduction carrying both unimodular transforms."""
    size = len(original)
    matrix = [row.copy() for row in original]
    row_transform, column_transform = identity(size), identity(size)
    for pivot in range(size):
        location = next(((row, column) for row in range(pivot, size)
                         for column in range(pivot, size)
                         if matrix[row][column]), None)
        if location is None:
            break
        row, column = location
        assert abs(matrix[row][column]) == 1, (pivot, matrix[row][column])
        for array in (matrix, row_transform):
            array[pivot], array[row] = array[row], array[pivot]
        for array in (matrix, column_transform):
            for entries in array:
                entries[pivot], entries[column] = entries[column], entries[pivot]

        if matrix[pivot][pivot] == -1:
            for array in (matrix, row_transform):
                array[pivot] = [-entry for entry in array[pivot]]
        for row in range(pivot + 1, size):
            multiple = matrix[row][pivot]
            if multiple:
                for array in (matrix, row_transform):
                    array[row] = [a - multiple * b for a, b in
                                  zip(array[row], array[pivot])]
        for column in range(pivot + 1, size):
            multiple = matrix[pivot][column]
            if multiple:
                for array in (matrix, column_transform):
                    for entries in array:
                        entries[column] -= multiple * entries[pivot]

    diagonal = [matrix[index][index] for index in range(size)]
    assert diagonal == [1] * 40 + [0] * 10
    assert all(matrix[row][column] == 0 for row in range(size)
               for column in range(size) if row != column)
    assert matmul(matmul(row_transform, original), column_transform) == matrix
    return diagonal, digest((row_transform, matrix, column_transform))


def permutation_cycles(permutation):
    assert sorted(permutation) == list(range(len(permutation)))
    remaining = set(range(len(permutation)))
    cycles = []
    while remaining:
        first = min(remaining)
        vertex = first
        cycle = []
        while vertex in remaining:
            remaining.remove(vertex)
            cycle.append(vertex)
            vertex = permutation[vertex]
        assert vertex == first
        cycles.append(cycle)
    return cycles


def ready_graph(permutation, cycles):
    edges = list(enumerate(permutation))
    matrix = incidence(edges)
    diagonal, witness = smith_incidence(matrix)
    basis = [[int(index in cycle) for index in range(len(edges))] for cycle in cycles]
    boundaries = [[sum(entry * weight for entry, weight in zip(row, chain))
                   for row in matrix] for chain in basis]
    assert boundaries == [[0] * len(edges) for _ in cycles]
    assert list(map(sum, zip(*basis))) == [1] * len(edges)
    rank = sum(diagonal)
    assert rank == 40 and len(cycles) == len(edges) - rank
    return {
        'vertices': len(permutation),
        'edges': edges,
        'components': cycles,
        'incidence_rank': rank,
        'smith_diagonal': diagonal,
        'smith_witness_sha256': witness,
        'primitive_cycle_chains': basis,
        'cycle_boundaries': boundaries,
        'homology_ranks': [len(permutation) - rank, len(edges) - rank, 0],
    }


def chronological_graph(paths, cycles):
    half_open_states = {state for path in paths for state in path[:-1]}
    assert len(half_open_states) == 4500
    orbits = []
    for cycle in cycles:
        for source, target in zip(cycle, cycle[1:] + cycle[:1]):
            assert paths[source][-1] == paths[target][0]
        orbit = tuple(state for index in cycle for state in paths[index][:-1])
        assert len(orbit) == len(set(orbit)) == 450
        orbits.append({'ready_indices': cycle, 'length': len(orbit), 'sha256': digest(orbit)})
    assert sum(orbit['length'] for orbit in orbits) == len(half_open_states)
    return {'vertices': len(half_open_states), 'edges': len(half_open_states),
            'components': len(orbits), 'least_period': 450, 'orbits': orbits}


def compose(first, second):
    return tuple(first[index] for index in second)


def closure(generators, expected_size):
    neutral = tuple(range(len(generators[0])))
    found = {neutral}
    pending = [neutral]
    while pending:
        old = pending.pop()
        for generator in generators:
            product = compose(generator, old)
            if product not in found:
                found.add(product)
                assert len(found) <= expected_size
                pending.append(product)
    assert len(found) == expected_size
    return sorted(found)


def audit_actions(expected_marks, permutation):
    native = closure((permutation,), 5)
    data_keys = [mark[1:] for mark in expected_marks[:25]]
    data_index = {key: index for index, key in enumerate(data_keys)}
    data_actions = []
    for b in (0, 1):
        targets = [expected_marks[permutation[25 * b + index]] for index in range(25)]
        assert all(target[0] == b for target in targets)
        action = tuple(data_index[target[1:]] for target in targets)
        assert sorted(action) == list(range(25))
        closure((action,), 5)
        data_actions.append(action)
    first, second = data_actions
    assert first != second
    assert compose(first, second) == compose(second, first)
    abstract = closure(data_actions, 25)
    return {'native_order': len(native), 'native_elements_sha256': digest(native),
            'projected_permutations': data_actions, 'projected_commute': True,
            'abstract_order': len(abstract), 'abstract_elements_sha256': digest(abstract)}


def run(packet):
    expected_marks = [(b, k, l) for b in (0, 1) for k in range(5) for l in range(5)]
    entries = packet['native']
    assert [tuple(entry['key']) for entry in entries] == expected_marks
    paths = [tuple(freeze_state(state) for state in entry['states']) for entry in entries]
    assert all(len(path) == 91 for path in paths)
    starts = tuple(path[0] for path in paths)
    ready_index = {state: index for index, state in enumerate(starts)}
    assert len(ready_index) == 50
    assert list(map(read_mark, starts)) == expected_marks

    permutation = []
    for index, (entry, path) in enumerate(zip(entries, paths)):
        b, k, l = expected_marks[index]
        hits = [(tick, ready_index[state]) for tick, state in enumerate(path[1:], 1)
                if state in ready_index]
        assert len(hits) == 1 and hits[0][0] == 90, (expected_marks[index], hits)
        target = hits[0][1]
        mark = read_mark(path[90])
        assert mark == expected_marks[target] == (b, (k + 2 * b) % 5, (l + 2 * (1 - b)) % 5)
        assert tuple(entry['output_key']) == mark
        assert list(map(tuple, entry['ready_hits'])) == [(90, *mark)]
        permutation.append(target)

        for column, loaded in enumerate((b, 1 - b)):
            radiation = (2 + loaded, 0, -1 - loaded, 0)
            assert all(column_radiation(state, column) == radiation for state in path)

    permutation = tuple(permutation)
    cycles = permutation_cycles(permutation)
    assert [len(cycle) for cycle in cycles] == [5] * 10
    return {'ready': ready_graph(permutation, cycles),
            'chronology': chronological_graph(paths, cycles),
            'action': audit_actions(expected_marks, permutation)}
