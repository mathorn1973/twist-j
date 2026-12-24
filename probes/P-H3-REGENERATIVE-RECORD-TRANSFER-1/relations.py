"""Exact incidence and ready return audit of the canonical evolution packet."""

import hashlib
import json


def freeze_state(state):
    p, field = state
    return p, tuple(tuple(tuple(word) for word in cell) for cell in field)


def steps(path):
    return zip(path, path[1:])


def identity(size):
    return [[int(row == column) for column in range(size)] for row in range(size)]


def matmul(left, right):
    columns = list(zip(*right))
    return [[sum(a * b for a, b in zip(row, column)) for column in columns]
            for row in left]


def boundary(matrix, chain):
    return [sum(entry * weight for entry, weight in zip(row, chain))
            for row in matrix]


def incidence(vertex_count, edges):
    matrix = [[0] * len(edges) for _ in range(vertex_count)]
    for column, (source, target) in enumerate(edges):
        matrix[source][column] -= 1
        matrix[target][column] += 1
    return matrix


def smith_incidence(original):
    """Reduce a graph incidence matrix, tracking its two basis changes."""
    rows, columns = len(original), len(original[0])
    matrix = [row.copy() for row in original]
    row_transform, column_transform = identity(rows), identity(columns)
    for pivot in range(min(rows, columns)):
        location = next(((row, column) for row in range(pivot, rows)
                         for column in range(pivot, columns)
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

        for row in range(pivot + 1, rows):
            multiple = matrix[row][pivot]
            if multiple:
                for array in (matrix, row_transform):
                    array[row] = [a - multiple * b for a, b in
                                  zip(array[row], array[pivot])]
        for column in range(pivot + 1, columns):
            multiple = matrix[pivot][column]
            if multiple:
                for array in (matrix, column_transform):
                    for entries in array:
                        entries[column] -= multiple * entries[pivot]

    diagonal = [matrix[index][index] for index in range(min(rows, columns))]
    assert set(diagonal) <= {0, 1} and diagonal == sorted(diagonal, reverse=True)
    assert all(matrix[row][column] == 0 for row in range(rows)
               for column in range(columns) if row != column)
    assert matmul(matmul(row_transform, original), column_transform) == matrix
    witness = json.dumps([row_transform, matrix, column_transform],
                         separators=(',', ':'), ensure_ascii=True).encode('ascii')
    return diagonal, hashlib.sha256(witness).hexdigest()


def components(vertex_count, edges):
    neighbors = [set() for _ in range(vertex_count)]
    for source, target in edges:
        neighbors[source].add(target)
        neighbors[target].add(source)

    unused = set(range(vertex_count))
    groups = []
    while unused:
        first = min(unused)
        unused.remove(first)
        pending = [first]
        group = {first}
        while pending:
            new = neighbors[pending.pop()] & unused
            unused.difference_update(new)
            group.update(new)
            pending.extend(sorted(new))
        groups.append(tuple(sorted(group)))
    return groups


def directed_cycles(edges, groups, length):
    """Get one traversal and its integral chain for each directed cycle."""
    outgoing = {source: (target, edge) for edge, (source, target) in enumerate(edges)}
    assert len(outgoing) == len(edges) == len({target for _, target in edges})
    cycles = []
    for group in groups:
        assert len(group) == length
        vertex = group[0]
        visited = []
        traversal = []
        for _ in group:
            visited.append(vertex)
            vertex, edge = outgoing[vertex]
            traversal.append(edge)
        assert vertex == group[0] and sorted(visited) == list(group)
        cycles.append(chain_from_edges(len(edges), traversal))
    return cycles


def chain_from_edges(edge_count, traversal):
    chain = [0] * edge_count
    for edge in traversal:
        chain[edge] += 1
    return chain


def audit_graph(vertex_count, edges, component_count, rank, cycle_length=None):
    matrix = incidence(vertex_count, edges)
    diagonal, witness = smith_incidence(matrix)
    groups = components(vertex_count, edges)
    assert len(groups) == component_count
    assert diagonal == [1] * rank + [0] * (min(vertex_count, len(edges)) - rank)
    assert vertex_count - rank == component_count
    cycles = [] if cycle_length is None else directed_cycles(edges, groups, cycle_length)
    assert len(cycles) == len(edges) - rank
    boundaries = [boundary(matrix, cycle) for cycle in cycles]
    assert all(result == [0] * vertex_count for result in boundaries)
    if cycles:
        assert list(map(sum, zip(*cycles))) == [1] * len(edges)
    return matrix, {
        'vertices': vertex_count,
        'edges': len(edges),
        'indexed_edges': edges,
        'components': groups,
        'incidence_rank': rank,
        'smith_diagonal': diagonal,
        'smith_witness_sha256': witness,
        'cycle_basis': cycles,
        'cycle_boundaries': boundaries,
        'homology_ranks': [vertex_count - rank, len(edges) - rank, 0],
    }


def changing_clk_bonds(paths):
    bonds = set()
    for path in paths:
        for (p, before), (_, after) in steps(path):
            for x in range(2):
                for y in (p, p + 2):
                    endpoints = (4 * x + y, 4 * x + (y + 1) % 4)
                    if any(before[site][2] != after[site][2] for site in endpoints):
                        bonds.add((x, y))
    return tuple(sorted(bonds))


def compose(first, second):
    return tuple(first[index] for index in second)


def return_group(ready_edges):
    assert tuple(source for source, _ in ready_edges) == (0, 1, 2, 3)
    generator = tuple(target for _, target in ready_edges)
    neutral = tuple(range(4))
    assert generator == (1, 0, 3, 2)
    elements = [neutral]
    current = generator
    while current not in elements:
        elements.append(current)
        current = compose(generator, current)
    assert current == neutral and len(elements) == 2
    assert all(compose(a, b) == compose(b, a) for a in elements for b in elements)
    assert all(compose(a, b) in elements for a in elements for b in elements)
    return {'permutation': generator, 'elements': elements, 'order': len(elements),
            'abelian': True}


def run(packet):
    runs = packet['runs']
    assert [tuple(entry['key']) for entry in runs] == [(0, 0), (0, 1), (1, 0), (1, 1)]
    paths = [tuple(freeze_state(state) for state in entry['states']) for entry in runs]
    assert all(len(path) == 19 and path[18] == path[0] for path in paths)
    ready_states = tuple(path[0] for path in paths)
    ready_index = {state: index for index, state in enumerate(ready_states)}
    assert len(ready_index) == 4
    for index, path in enumerate(paths):
        hits = [(tick, ready_index[state]) for tick, state in enumerate(path)
                if state in ready_index]
        assert hits == [(0, index), (9, index ^ 1), (18, index)], hits
        assert len(set(path[:18])) == 18
        assert path[9:] == paths[index ^ 1][:10]

    states = sorted({state for path in paths for state in path})
    state_index = {state: index for index, state in enumerate(states)}
    edges = tuple(sorted({(state_index[a], state_index[b]) for path in paths
                          for a, b in steps(path)}))
    assert len(states) == len(edges) == 36
    full_matrix, full = audit_graph(len(states), edges, 2, 34, cycle_length=18)

    ready_edges = tuple((index, ready_index[path[9]]) for index, path in enumerate(paths))
    ready_matrix, ready = audit_graph(4, ready_edges, 2, 2, cycle_length=2)
    edge_index = {edge: index for index, edge in enumerate(edges)}
    ready_vertex_images = tuple(state_index[state] for state in ready_states)
    subdivisions = []
    for index, path in enumerate(paths):
        traversal = [edge_index[state_index[a], state_index[b]] for a, b in steps(path[:10])]
        full_chain = chain_from_edges(len(edges), traversal)
        image_boundary = [0] * len(states)
        for ready_vertex, full_vertex in enumerate(ready_vertex_images):
            image_boundary[full_vertex] = ready_matrix[ready_vertex][index]
        assert boundary(full_matrix, full_chain) == image_boundary
        assert len(traversal) == len(set(traversal)) == 9
        subdivisions.append(traversal)

    cycle_images = []
    for cycle in ready['cycle_basis']:
        traversal = [edge for weight, subpath in zip(cycle, subdivisions) if weight
                     for edge in subpath]
        assert len(traversal) == len(set(traversal)) == 18
        cycle_images.append(chain_from_edges(len(edges), traversal))
    assert sorted(cycle_images) == sorted(full['cycle_basis'])

    bonds = changing_clk_bonds(paths)
    assert bonds == tuple(map(tuple, packet['controls']['used_clk_bonds']))
    assert bonds == ((0, 0), (0, 1), (1, 0), (1, 1))
    site_edges = tuple((4 * x + y, 4 * x + (y + 1) % 4) for x, y in bonds)
    _, support = audit_graph(8, site_edges, 4, 4)
    assert support['components'] == [(0, 1, 2), (3,), (4, 5, 6), (7,)]

    return {
        'chronology': full,
        'ready': ready,
        'clk_support': support,
        'subdivision': {'vertex_images': ready_vertex_images, 'edge_paths': subdivisions,
                        'cycle_images': cycle_images},
        'return_group': return_group(ready_edges),
    }
