# SPDX-License-Identifier: Apache-2.0
"""Exact relations derived from the agreed literal native histories."""

from hashlib import sha256
from itertools import product
import json


def digest(value):
    encoded = json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=True)
    return sha256(encoded.encode('ascii')).hexdigest()


def freeze(value):
    if isinstance(value, (list, tuple)):
        return tuple(freeze(item) for item in value)
    return value


def identity(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def multiply(left, right):
    columns = list(zip(*right))
    return [[sum(a * b for a, b in zip(row, column)) for column in columns]
            for row in left]


def smith(boundary):
    """Track only integral row/column swaps, sign changes and additions."""
    size = len(boundary)
    matrix = [row[:] for row in boundary]
    left = identity(size)
    right = identity(size)
    rank = 0
    for index in range(size):
        pivot = next(((row, col) for row in range(index, size)
                      for col in range(index, size) if matrix[row][col]), None)
        if pivot is None:
            break
        row, col = pivot
        for array in (matrix, left):
            array[index], array[row] = array[row], array[index]
        for array in (matrix, right):
            for values in array:
                values[index], values[col] = values[col], values[index]

        assert abs(matrix[index][index]) == 1, ('nonunit pivot', index)
        if matrix[index][index] == -1:
            for array in (matrix, left):
                array[index] = [-value for value in array[index]]
        for row in range(index + 1, size):
            coefficient = matrix[row][index]
            if coefficient:
                for array in (matrix, left):
                    array[row] = [a - coefficient * b
                                  for a, b in zip(array[row], array[index])]
        for col in range(index + 1, size):
            coefficient = matrix[index][col]
            if coefficient:
                for array in (matrix, right):
                    for values in array:
                        values[col] -= coefficient * values[index]
        rank += 1

    diagonal = [int(i < rank) for i in range(size)]
    expected = [[value if i == j else 0 for j in range(size)]
                for i, value in enumerate(diagonal)]
    assert matrix == expected == multiply(multiply(left, boundary), right)
    return diagonal, left, right


def predicted_key(key):
    b, k, l = key
    return (1 - b, (k + (2 if b else 4)) % 5, (l + (0 if b else 4)) % 5)


def component(key):
    b, k, l = key
    return (k + l - 3 * b) % 5


ZERO = (0, 0, 0, 0)
UNITS = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
         (-1, -1, -1, -1))


def ready_state(key):
    b, k, l = key
    clock = (1, 0, 1, 0)
    controller = (1, 0, 0, 1) if b else (-1, -1, 0, -1)
    cells = []
    for column, exponent in enumerate((k, l)):
        word = UNITS[exponent]
        opposite = tuple(-coefficient for coefficient in word)
        corr = tuple((-1) ** column * coefficient for coefficient in controller)
        cells.extend(((opposite, word, ZERO, ZERO), (word, opposite, clock, corr),
                      (ZERO,) * 4, (ZERO,) * 4))
    return b, tuple(cells)


def run(packet):
    entries = packet['native']
    keys = list(product(range(2), range(5), range(5)))
    assert [tuple(entry['key']) for entry in entries] == keys
    paths = {key: freeze(entry['states']) for key, entry in zip(keys, entries)}
    roster = {ready_state(key): key for key in keys}
    assert len(roster) == 50
    permutation = {}
    negative_w = (-1, 0, 1, 0)
    zero = ZERO
    marked_edges = ((1, 5), (5, 1))
    for key, entry in zip(keys, entries):
        states = paths[key]
        assert len(states) == 31 and len(entry['history']) == 30
        assert states[0] == ready_state(key)
        totals = [[0] * 4 for _ in range(32)]
        for tick, record in enumerate(entry['history']):
            assert record[0] == states[tick][0]
            assert states[tick + 1] == (1 - record[0], freeze(record[2]))
            slots = set()
            for rail, source, _, _, _, dc, dh, dq in record[4]:
                slot = 8 * rail + source
                assert 0 <= slot < 32 and slot not in slots
                slots.add(slot)
                totals[slot] = [a + b for a, b in zip(totals[slot], dc)]
                assert tuple(dh) == zero and dq == 0
            assert len(slots) == 16
        hits = [(tick, *roster[state]) for tick, state in enumerate(states[1:], 1)
                if state in roster]
        assert [hit[0] for hit in hits] == list(range(3, 31, 3))
        assert tuple(hits) == freeze(entry['ready_hits'])
        assert [tick for tick, state in enumerate(states[1:], 1)
                if state == states[0]] == [30]
        assert entry['least_period'] == 30
        target = roster[states[3]]
        assert target == predicted_key(key) == tuple(entry['output_key'])
        assert component(target) == component(key)
        permutation[key] = target
        assert roster[states[6]] == (key[0], (key[1] + 1) % 5, (key[2] + 4) % 5)
        for block in range(5):
            sums = [[0] * 4 for _ in marked_edges]
            for record in entry['history'][6 * block:6 * block + 6]:
                for rail, source, target, _, _, dc, dh, dq in record[4]:
                    assert tuple(dh) == zero and dq == 0
                    if rail == 3 and (source, target) in marked_edges:
                        index = marked_edges.index((source, target))
                        sums[index] = [a + b for a, b in zip(sums[index], dc)]
            assert freeze(sums) == (negative_w, negative_w)
            assert freeze(entry['corr_laps'][block]) == freeze(sums)
        assert len(entry['currents']) == 32
        for index, (dc, dh, dq) in enumerate(entry['currents']):
            expected = (-5, 0, 5, 0) if index in (25, 29) else zero
            assert tuple(dc) == tuple(totals[index]) == expected
            assert tuple(dh) == zero and dq == 0
        b, k, l = key
        assert paths[1 - b, k, l][0] not in states

    assert set(permutation.values()) == set(keys)
    index_by_key = {key: index for index, key in enumerate(keys)}
    boundary = [[0] * 50 for _ in keys]
    for index, key in enumerate(keys):
        boundary[index][index] -= 1
        boundary[index_by_key[permutation[key]]][index] += 1
    diagonal, left, right = smith(boundary)
    assert diagonal == [1] * 45 + [0] * 5

    fragments = [state for key in keys for state in paths[key][:3]]
    assert len(set(fragments)) == 150
    cycles = []
    chains = []
    chain_boundaries = []
    orbit_hashes = []
    visited = set()
    for label in range(5):
        start = next(key for key in keys if component(key) == label)
        cycle = [start]
        for _ in range(9):
            cycle.append(permutation[cycle[-1]])
        assert permutation[cycle[-1]] == start and len(set(cycle)) == 10
        assert all(component(key) == label for key in cycle)
        assert not visited.intersection(cycle)
        visited.update(cycle)
        cycles.append(cycle)
        chain = [int(key in cycle) for key in keys]
        chain_boundary = [sum(a * b for a, b in zip(row, chain)) for row in boundary]
        assert chain_boundary == [0] * 50 and sum(chain) == 10
        chains.append(chain)
        chain_boundaries.append(chain_boundary)
        for offset, key in enumerate(cycle):
            rotated = cycle[offset:] + cycle[:offset]
            joined = tuple(state for vertex in rotated for state in paths[vertex][:3])
            assert len(joined) == 30 and len(set(joined)) == 30
            assert paths[key] == joined + (joined[0],)
            for position, vertex in enumerate(rotated):
                assert paths[vertex][3] == paths[rotated[(position + 1) % 10]][0]
        orbit_hashes.append(digest(paths[start][:30]))
    assert visited == set(keys)
    assert all(sum(chain[index] for chain in chains) == 1 for index in range(50))

    # Obtain the actual translations from complete ready edges before composing.
    translations = {}
    for (b, k, l), (_, next_k, next_l) in permutation.items():
        shift = ((next_k - k) % 5, (next_l - l) % 5)
        assert translations.setdefault(b, shift) == shift
    assert translations == {0: (4, 4), 1: (2, 0)}
    first, second = translations[0], translations[1]
    add = lambda a, b: tuple((x + y) % 5 for x, y in zip(a, b))
    assert add(first, second) == add(second, first) == (1, 4)
    projected = {tuple((u * x + v * y) % 5 for x, y in zip(first, second))
                 for u, v in product(range(5), repeat=2)}
    assert len(projected) == 25

    boundary_by_site = [[0] * 4 for _ in range(8)]
    collapsed = [0] * 4
    for index, (source, target) in enumerate(marked_edges):
        for coordinate, coefficient in enumerate(negative_w):
            boundary_by_site[source][coordinate] -= coefficient
            boundary_by_site[target][coordinate] += coefficient
            collapsed[coordinate] += (-1) ** index * coefficient
    assert freeze(boundary_by_site) == (zero,) * 8 and tuple(collapsed) == zero

    return {
        'ready_edges': [(key, permutation[key]) for key in keys],
        'ready_cycles': cycles,
        'smith_diagonal': diagonal,
        'smith_u': left,
        'smith_v': right,
        'primitive_chains': chains,
        'chain_boundaries': chain_boundaries,
        'rank': 45,
        'h_ranks': [5, 5, 0],
        'ready_order': 10,
        'chrono_vertices': len(fragments),
        'orbit_lengths': [30] * len(cycles),
        'orbit_sha256': orbit_hashes,
        'projected_translations': [first, second],
        'projected_closure': sorted(projected),
        'pure_flip_absent': True,
        'corr_loop': {
            'edges': marked_edges,
            'coefficients': [negative_w, negative_w],
            'boundary_by_site': boundary_by_site,
            'collapsed': collapsed,
        },
    }
