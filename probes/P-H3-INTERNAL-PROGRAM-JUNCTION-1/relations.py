# SPDX-License-Identifier: Apache-2.0
"""Exact relations of the two-write trace, independent of the H3 engines."""

from fractions import Fraction


ZERO = (0, 0, 0, 0)
W = (1, 0, -1, 0)
REF = {"A": (2, 0, 0, 0), "B": (-1, 0, -1, 0)}
WRITES = {"A": W, "B": ZERO}


def state_key(packet):
    bit, field = packet
    assert len(field) == 8
    for cell in field:
        assert len(cell) == 4 and all(len(word) == 4 for word in cell)
    return bit, tuple(tuple(tuple(word) for word in cell) for cell in field)


def rank_over_q(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    rank = 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(rank + 1, len(rows)):
            if rows[i][col]:
                factor = rows[i][col] / rows[rank][col]
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def run(write_records):
    labels = ("A", "B")
    keys = [(r, a, b) for r in (0, 1) for a in labels for b in labels]
    assert [tuple(record["key"]) for record in write_records] == keys
    paths = {}
    payload_maps = {(a, b): [] for a in labels for b in labels}

    for record in write_records:
        r, first, second = record["key"]
        initial, middle, terminal = map(state_key, record["states"])
        assert [initial[0], middle[0], terminal[0]] == [0, 1, 0]
        payload = (ZERO, W)[r]
        complement = {"A": "B", "B": "A"}
        expected_clk = (
            payload, REF[first], REF[second], REF[second],
            REF[complement[first]], REF[complement[second]], REF[complement[second]],
            (W, ZERO)[r],
        )
        assert initial[1] == tuple((ZERO, ZERO, word, ZERO) for word in expected_clk)
        assert middle[1][0][2] == WRITES[first]
        assert terminal[1][0][2] == WRITES[second]
        assert terminal[1][7][2] == WRITES[complement[first]]

        column_words = [terminal[1][y][2] for y in range(4)]
        recovered = tuple(
            sum(parts) - a - 2 * b
            for parts, a, b in zip(zip(*column_words), REF[first], REF[second])
        )
        assert recovered == payload
        payload_maps[first, second].append(int(terminal[1][0][2] == W))
        paths[r, first, second] = (initial, middle, terminal)

    assert payload_maps == {
        ("A", "A"): [1, 1], ("A", "B"): [0, 0],
        ("B", "A"): [1, 1], ("B", "B"): [0, 0],
    }
    starts = {initial: key for key, (initial, _, _) in paths.items()}
    stops = {terminal: key for key, (_, _, terminal) in paths.items()}
    assert len(starts) == len(stops) == len(paths) == 8
    seam_keys = []
    for key in keys:
        match = starts.get(paths[key][2])
        if match is not None:
            assert match == key
            seam_keys.append(list(key))
    assert seam_keys == [[0, "B", "B"], [1, "A", "A"]]

    vertex_ids = {}
    edges = {}
    for path in paths.values():
        for state in path:
            if state not in vertex_ids:
                vertex_ids[state] = len(vertex_ids)
        for before, after in zip(path, path[1:]):
            endpoints = (vertex_ids[before], vertex_ids[after])
            if endpoints not in edges:
                edges[endpoints] = len(edges)
    vertices = len(vertex_ids)
    incidence = [[0] * len(edges) for _ in range(vertices)]
    adjacency = [set() for _ in range(vertices)]
    for (source, target), edge in edges.items():
        incidence[source][edge] -= 1
        incidence[target][edge] += 1
        adjacency[source].add(target)
        adjacency[target].add(source)

    unseen = set(range(vertices))
    component_sizes = []
    while unseen:
        root = min(unseen)
        unseen.remove(root)
        pending = [root]
        size = 0
        while pending:
            vertex = pending.pop()
            size += 1
            for neighbor in sorted(adjacency[vertex] & unseen):
                unseen.remove(neighbor)
                pending.append(neighbor)
        component_sizes.append(size)

    components = len(component_sizes)
    rank = rank_over_q(incidence)
    cycle_rank = len(edges) - rank
    assert sorted(component_sizes) == [2, 2, 3, 3, 3, 3, 3, 3]
    assert (vertices, len(edges), components, rank, cycle_rank) == (22, 16, 8, 14, 2)
    assert rank == vertices - components

    return {
        "vertices": vertices,
        "edges": len(edges),
        "components": components,
        "incidence_rank": rank,
        "cycle_rank": cycle_rank,
        "H1_rank": cycle_rank,
        "H2_rank": 0,
        "payload_maps": {"".join(word): values for word, values in payload_maps.items()},
        "seam_keys": seam_keys,
    }
