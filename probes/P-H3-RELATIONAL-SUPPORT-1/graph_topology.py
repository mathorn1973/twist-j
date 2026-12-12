# SPDX-License-Identifier: Apache-2.0
"""Integral topology of three specified readings of one 4 by 4 spatial skeleton."""

from collections import deque


SIDE = 4
SITES = SIDE * SIDE


def site(x, y):
    return SIDE * (x % SIDE) + (y % SIDE)


def edge(axis, x, y):
    return axis * SITES + site(x, y)


def endpoints(axis, source):
    x, y = divmod(source, SIDE)
    target = site(x + int(axis == 0), y + int(axis == 1))
    return source, target


def require(condition, message):
    if not condition:
        raise ValueError(message)


def boundary_one(nvertices, edges):
    result = [[0] * len(edges) for _ in range(nvertices)]
    for j, (source, target) in enumerate(edges):
        result[source][j] -= 1
        result[target][j] += 1
    return result


def multiply(left, right):
    cols = list(zip(*right, strict=True))
    return [[sum(a*b for a, b in zip(row, col, strict=True)) for col in cols]
            for row in left]


def dot(left, right):
    return sum(a*b for a, b in zip(left, right, strict=True))


def smith(matrix):
    """Integer Smith factors by signed row/column swaps and unimodular additions."""
    a = [row[:] for row in matrix]
    n = len(a)
    m = len(a[0]) if n else 0
    require(all(len(row) == m for row in a), 'ragged matrix')
    factors = []
    for k in range(min(n, m)):
        pivot = next(((i, j) for i in range(k, n) for j in range(k, m)
                      if a[i][j]), None)
        if pivot is None:
            break
        i, j = pivot
        a[k], a[i] = a[i], a[k]
        for row in a:
            row[k], row[j] = row[j], row[k]
        while True:
            i = next((r for r in range(k+1, n) if a[r][k]), None)
            if i is not None:
                quotient, remainder = divmod(a[i][k], a[k][k])
                a[i] = [x-quotient*y for x, y in zip(a[i], a[k])]
                if remainder:
                    a[k], a[i] = a[i], a[k]
                continue
            j = next((c for c in range(k+1, m) if a[k][c]), None)
            if j is not None:
                quotient, remainder = divmod(a[k][j], a[k][k])
                for row in a:
                    row[j] -= quotient * row[k]
                if remainder:
                    for row in a:
                        row[k], row[j] = row[j], row[k]
                continue
            # If divisibility fails, bring the offending entry into the pivot
            # row. The next column division then strictly reduces |pivot|.
            i = next((r for r in range(k+1, n)
                      if any(a[r][c] % a[k][k] for c in range(k+1, m))), None)
            if i is None:
                break
            a[k] = [x+y for x, y in zip(a[k], a[i])]
        if a[k][k] < 0:
            a[k] = [-x for x in a[k]]
        factors.append(a[k][k])
    require(all(a[i][j] == (factors[i] if i == j and i < len(factors) else 0)
                for i in range(n) for j in range(m)), 'Smith off diagonal')
    require(all(b % a == 0 for a, b in zip(factors, factors[1:])),
            'Smith divisibility')
    return factors


def tree_chart(edges):
    """Give integer cycle basis by greedy tree and oriented chord cycles."""
    parent = list(range(SITES))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    tree = [[] for _ in range(SITES)]
    chords = []
    for j, (u, v) in enumerate(edges):
        ru, rv = root(u), root(v)
        if ru == rv:
            chords.append(j)
        else:
            parent[rv] = ru
            tree[u].append((v, j, 1))
            tree[v].append((u, j, -1))
    require(len({root(i) for i in range(SITES)}) == 1, 'disconnected site graph')
    chart = [[0] * len(chords) for _ in edges]
    for column, j in enumerate(chords):
        u, v = edges[j]
        chart[j][column] = 1
        # First use the chord u->v. Then use the unique tree path v->u.
        paths = {v: None}
        todo = deque([v])
        while u not in paths:
            node = todo.popleft()
            for neighbor, idx, sign in tree[node]:
                if neighbor not in paths:
                    paths[neighbor] = (node, idx, sign)
                    todo.append(neighbor)
        node = u
        while node != v:
            node, idx, sign = paths[node]
            chart[idx][column] = sign
    return chords, chart


def topology(d1, faces, chords, chart):
    # A cycle supported wholly on a tree is zero, by peeling leaves.
    # Projection to chords identifies ker(d1) integrally with Z^17.
    d2 = [[face[i] for face in faces] for i in range(len(chart))]
    require(not any(map(any, multiply(d1, d2))), 'boundary composition')
    restricted = [d2[i] for i in chords]
    require(multiply(chart, restricted) == d2, 'tree chart reconstruction')
    factors = smith(restricted)
    rank = len(factors)
    return {
        'chain_ranks': [len(d1), len(chart), len(faces)],
        'boundary_two': d2, 'boundary_two_in_tree_chart_smith': factors,
        'H1_free_rank':len(chords)-rank,
        'H1_torsion':[x for x in factors if x > 1],
        'H2_free_rank':len(faces)-rank,
    }


def audit_ports(active_sites, horizontal_sites, vertical_sites):
    """Supply actual source site IDs; a switch is a live two-radiation-word B."""
    active = set(active_sites)
    horizontal, vertical = set(horizontal_sites), set(vertical_sites)
    require(horizontal == vertical == set(range(SITES)), 'full support missing')
    black = {i for i in range(SITES) if sum(divmod(i, SIDE)) % 2 == 1}
    require(active == black, 'live switch sites differ')
    # First 16 port IDs are CORR, next 16 are CLK. Switch orientation is
    # a bookkeeping convention that carries no net account prediction.
    edges = [endpoints(0, i) for i in sorted(horizontal)]
    edges += [(u+SITES, v+SITES)
              for i in sorted(vertical) for u, v in [endpoints(1, i)]]
    edges += [(i+SITES, i) for i in sorted(active)]
    adjacency = [[] for _ in range(2*SITES)]
    for u, v in edges:
        adjacency[u].append(v)
        adjacency[v].append(u)
    remaining = set(range(2*SITES))
    components = []
    while remaining:
        start = min(remaining)
        vertices = {start}
        todo = deque([start])
        while todo:
            u = todo.popleft()
            for v in adjacency[u]:
                if v not in vertices:
                    vertices.add(v)
                    todo.append(v)
        remaining -= vertices
        edge_count = sum(u in vertices and v in vertices for u, v in edges)
        components.append({'port_ids':sorted(vertices), 'vertices':len(vertices),
                           'edges':edge_count, 'cycle_rank':edge_count-len(vertices)+1})
    predicted = []
    for parity in (0, 1):
        ids = {site(x, y) for x in range(SIDE) for y in range(SIDE) if y%2 == parity}
        ids |= {SITES+site(x, y) for x in range(SIDE) for y in range(SIDE)
                if x%2 != parity}
        predicted.append(sorted(ids))
    require(sorted(c['port_ids'] for c in components) == sorted(predicted),
            'wrong port components')
    require(all((c['vertices'], c['edges'], c['cycle_rank']) == (16,20,5)
                for c in components), 'port graph ranks')
    require(len(edges) == 40 and len(components) == 2, 'port graph counts')
    return {'port_vertices':32, 'transport_edges':32, 'switch_edges':8,
            'switch_site_ids':sorted(active), 'components':components,
            'H1_free_rank_total':sum(c['cycle_rank'] for c in components)}


def audit():
    edges = [endpoints(axis, i) for axis in (0, 1) for i in range(SITES)]
    d1 = boundary_one(SITES, edges)
    d1_smith = smith(d1)
    require(d1_smith == [1]*15, 'connected incidence Smith factors')
    chords, chart = tree_chart(edges)
    require(len(chords) == 17 and not any(map(any, multiply(d1, chart))),
            'invalid cycle chart')
    faces = []
    seam_x = [int(axis == 0 and i//SIDE == SIDE-1)
              for axis in (0,1) for i in range(SITES)]
    seam_y = [int(axis == 1 and i%SIDE == SIDE-1)
              for axis in (0,1) for i in range(SITES)]
    loop_x, loop_y = [0]*32, [0]*32
    for i in range(SIDE):
        loop_x[edge(0, i, 0)] = 1
        loop_y[edge(1, 0, i)] = 1
    for x in range(SIDE):
        for y in range(SIDE):
            face = [0]*len(edges)
            face[edge(0, x, y)] += 1
            face[edge(1, x+1, y)] += 1
            face[edge(0, x, y+1)] -= 1
            face[edge(1, x, y)] -= 1
            faces.append(face)
    for seam in (seam_x, seam_y):
        require(not any(dot(seam, face) for face in faces), 'seam on square')
    loops = (loop_x, loop_y)
    require(all(not any(dot(row, loop) for row in d1) for loop in loops),
            'axis loop has boundary')
    pairings = [[dot(seam, loop) for loop in loops] for seam in (seam_x,seam_y)]
    require(pairings == [[1,0],[0,1]], 'oriented axis/seam convention')
    unit_flow = [1]*len(edges)
    require(not any(dot(row, unit_flow) for row in d1), 'unit flow boundary')
    windings = [dot(seam, unit_flow) for seam in (seam_x,seam_y)]
    require(windings == [4,4], 'unit flow cut')
    geometries = {}
    for key, boundary_columns, betti, expected_rank in (
        ('unfilled', [], (17,0), 0),
        ('squares', faces, (2,1), 15),
        ('squares_plus_positive_y_disk', faces+[loop_y], (1,1), 16),
    ):
        result = topology(d1, boundary_columns, chords, chart)
        require((result['H1_free_rank'], result['H2_free_rank']) == betti,
                f'homology {key}')
        require(result['boundary_two_in_tree_chart_smith'] == [1]*expected_rank,
                f'torsion or incorrect rank {key}')
        geometries[key] = result
    return {
        'edges':edges, 'boundary_one':d1, 'boundary_one_smith':d1_smith,
        'chord_ids':chords, 'H0_free_rank':1, 'H0_torsion':[],
        'positive_x_loop':loop_x, 'added_disk_positive_y_boundary':loop_y,
        'seam_x':seam_x, 'seam_y':seam_y, 'positive_x_y_seam_pairings':pairings,
        'seam_pairings_added_y_disk':[dot(seam_x,loop_y),dot(seam_y,loop_y)],
        'uniform_unit_flow_windings':windings, 'readings':geometries,
    }
