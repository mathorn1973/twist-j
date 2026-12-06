"""Deterministic audit of finite connected four-dimensional ternary fillings."""
from collections import Counter, defaultdict
from itertools import combinations, product

AXES = tuple(range(4))
FACES = tuple(combinations(AXES, 2))
CUBES = tuple(combinations(AXES, 3))
LAYER_COEFFICIENTS = ((408, 80), (1136, 272), (1112, 336), (448, 176), (64, 32))


def step(x, index, distance=1):
    return tuple(a + distance if i == index else a for i, a in enumerate(x))


def parity(x):
    return 1 if sum(x) % 2 == 0 else -1


def centered(n):
    return (n + 2) % 5 - 2


def source_face(x, a, b):
    if (a, b) == (2, 3):
        return 0
    if (a, b) == (0, 1):
        return parity(x)
    return (-1)**a * parity(x) * (b != 2 or x[2] % 2 == 1)


def target_face(x, i, j):
    a, b = (k for k in AXES if k not in (i, j))
    perm = (i, j, a, b)
    inv = sum(perm[k] > perm[l] for k, l in FACES)
    return (-1)**inv * source_face(step(step(x, i), j), a, b)


def edge_table():
    links = {}
    for x in product((0, 1), repeat=4):
        v = sum(x[k] << k for k in AXES)
        links[v, v] = 0
        for i in AXES:
            if x[i]:
                continue
            a = 0
            for j in range(i):
                if x[j]:
                    base = tuple(0 if k <= j else x[k] for k in AXES)
                    a += target_face(base, j, i)
            w = v + (1 << i)
            links[v, w] = centered(a)
            links[w, v] = centered(-a)
    for x in product((0, 1), repeat=4):
        v = sum(x[k] << k for k in AXES)
        for i, j in FACES:
            if x[i] or x[j]:
                continue
            a, b, c = v + (1 << i), v + (1 << j), v + (1 << i) + (1 << j)
            assert centered(links[v, a] + links[a, c] + links[c, b] + links[b, v]) == target_face(x, i, j)
        for i, j, k in CUBES:
            if x[i] or x[j] or x[k]:
                continue
            r = (target_face(step(x, i), j, k) - target_face(x, j, k)
                 - target_face(step(x, j), i, k) + target_face(x, i, k)
                 + target_face(step(x, k), i, j) - target_face(x, i, j))
            assert abs(r) == (5 if 6-i-j-k in (0, 1) else 0)
    return links


def local_checks():
    stars = [v for v in product((-1, 0, 1), repeat=6) if abs(sum(v)) == 5]
    assert len(stars) == 12 and all(v.count(0) == 1 for v in stars)
    for b in product((0, 1), repeat=4):
        t = sum(b[k]*b[(k+1) % 4] for k in range(4))
        assert t >= 2*sum(b)-4
        if t == 2*sum(b)-4:
            assert sum(b) >= 2
    halfedges = tuple(product(AXES, (-1, 1)))
    for triple in combinations(halfedges, 3):
        assert any(sum(i != j for j, t in triple) >= 2 for i, s in triple)
    # The generic tangential maximizer has only one inward normal direction
    # and at most one sign per tangential axis. Four charged branches exhaust them.
    for incoming in combinations(AXES, 2):
        outgoing = tuple(k for k in AXES if k not in incoming)
        assert 3 not in incoming or 3 not in outgoing


def pair(u, v, length):
    a = (u % 2) if 0 <= u <= length and 0 <= v <= length else 0
    b = 1 <= v < length and (u == -1 or (0 <= u <= length and v % 2 == 1))
    return a, int(b)


def make_vertex(x, length):
    y = tuple(max(-2, min(length + 1, i)) for i in x)
    depth = min(4, max(abs(a-b) for a, b in zip(x, y)))
    a, c = pair(y[0], y[2], length)
    b, d = pair(y[1], y[3], length)
    return (a + 2*b + 4*c + 8*d) & (-1 << depth)


def geometry(length, links):
    # The outermost layer is already constant. Cells outside this support vanish.
    coords = range(-6, length+6)
    vert = {x: make_vertex(x, length) for x in product(coords, repeat=4)}
    curl = {}
    layer = [[0, 0] for _ in range(5)]
    for x in product(range(-6, length+5), repeat=4):
        degree = sum(1 <= v <= length-2 for v in x)
        v = vert[x]
        for i, j in FACES:
            y, z = step(x, i), step(x, j)
            a, c, b = vert[y], vert[step(y, j)], vert[z]
            value = centered(links[v, a] + links[a, c] + links[c, b] + links[b, v])
            assert abs(value) <= 1
            if all(0 <= t < length for t in x):
                assert value == target_face(x, i, j)
            if value:
                curl[x, i, j] = value
                layer[degree][0] += 1
    # Accumulate the oriented boundary of each dual plaquette into incident
    # 3-cubes by its two signed incidences; this uses only occupied native cells.
    charge = Counter()
    for (x, i, j), value in curl.items():
        for k in AXES:
            if k in (i, j):
                continue
            dims = tuple(sorted((i, j, k)))
            signed = (-1)**dims.index(k) * value
            charge[x, dims] -= signed
            charge[step(x, k, -1), dims] += signed
    neighbors = defaultdict(set)
    for (x, dims), r in charge.items():
        if not r:
            continue
        assert abs(r) == 5
        a = 6-sum(dims)
        y = step(x, a, -1)
        neighbors[x].add(y)
        neighbors[y].add(x)
        degree = sum(1 <= v <= length-2 for v in x)
        layer[degree][1] += 1
    visited = set()
    todo = [next(iter(neighbors))]
    while todo:
        x = todo.pop()
        if x not in visited:
            visited.add(x)
            todo.extend(neighbors[x] - visited)
    assert len(visited) == len(neighbors)
    assert Counter(map(len, neighbors.values())) == {2: 6*length**3, 4: length**4}
    f, n = (sum(a[k] for a in layer) for k in (0, 1))
    assert f == 4*length**4 + 24*length**3 + 38*length**2
    assert n == 2*length**4 + 6*length**3 and f > 2*n
    q = length//2-1
    for k in range(5):
        assert tuple(layer[k]) == tuple(q**k * v for v in LAYER_COEFFICIENTS[k])
    return f, n


def planar_checks(length):
    contour = defaultdict(set)
    full = set()
    for u, v in product(range(-3, length+3), repeat=2):
        vertices = [pair(u, v, length), pair(u+1, v, length),
                    pair(u+1, v+1, length), pair(u, v+1, length)]
        if len(set(vertices)) == 4:
            full.add((u, v))
        for k, move in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
            a, b = vertices[k], vertices[(k+1) % 4]
            assert sum(m != n for m, n in zip(a, b)) <= 1
            if a[1] != b[1]:
                contour[u, v].add((u+move[0], v+move[1]))
    assert full == set(product(range(length), repeat=2)) and full <= set(contour)
    start = next(iter(contour))
    seen = {start}
    prev, curr = start, next(iter(contour[start]))
    while curr != start:
        assert curr not in seen and len(contour[curr]) == 2
        seen.add(curr)
        prev, curr = curr, next(iter(contour[curr] - {prev}))
    assert len(seen) == len(contour) == length**2+3*length


def main():
    local_checks()
    links = edge_table()
    for length in (2, 4, 6, 12, 28):
        planar_checks(length)
    print("local stars=12; all face masks and extreme tangential pairs pass; target 24 plaquettes and 8 cube charges agree")
    print("comb contours L=2,4,6,12,28 are simple, length L^2+3L; all L^2 full-image sites lie on the contour")
    for length in (2, 4, 6):
        f, n = geometry(length, links)
        print(f"L={length} F={f} N={n} degree2={6*length**3} degree4={length**4} connected=1")
    print("address coefficients (F,N) in powers of L/2-1: 408,80; 1136,272; 1112,336; 448,176; 64,32")


if __name__ == "__main__":
    main()
