"""Finite-volume ternary support audit. Uses integer flows and cubical boundaries."""
from collections import Counter, deque
from itertools import product


def need(test, message):
    if not test:
        raise ValueError(message)


def step(point, axis, distance, periods):
    result = list(point)
    result[axis] = (result[axis] + distance) % periods[axis]
    return tuple(result)


def base_edges(cells, periods):
    return [(v, step(v, i, 1, periods)) for v in cells for i in range(2)]


def tree_cells(complement, sides):
    pending = set(complement)
    trees = []
    while pending:
        start = min(pending)
        pending.remove(start)
        found, queue = {start}, deque([start])
        degree_sum = 0
        while queue:
            u = queue.popleft()
            for axis, sign in product(range(2), (1, -1)):
                v = step(u, axis, sign, sides)
                if v in complement:
                    degree_sum += 1
                if v in pending:
                    pending.remove(v)
                    found.add(v)
                    queue.append(v)
        if degree_sum == 2 * (len(found) - 1):
            trees.append(found)
    return trees


def loop(shape, sides):
    answer = Counter()
    for u in shape:
        answer[u, 0] += 1
        answer[step(u, 0, 1, sides), 1] += 1
        answer[step(u, 1, 1, sides), 0] -= 1
        answer[u, 1] -= 1
    return {edge: value for edge, value in answer.items() if value}


def witness(shape, cells, periods, mixed, trees):
    field = Counter()
    moves = ((2, 1), (2, -1), (3, 1), (3, -1))

    def sheet(region, axis=None, direction=0, sign=1):
        for v in region:
            p = v + (0, 0)
            if axis is not None:
                p = step(p, axis, direction, periods)
            field[p, 0, 1] += sign

    def transport(region, axis, direction):
        sheet(region, axis, direction)
        for (u, edge_axis), sign in loop(region, periods[:2]).items():
            p = u + (0, 0)
            if direction < 0:
                p = step(p, axis, -1, periods)
            field[p, edge_axis, axis] += sign * direction

    sheet(shape)
    if mixed:
        sheet(cells - shape, sign=-1)
        for axis, direction in moves[:3]:
            transport(shape, axis, direction)
    else:
        holes = set().union(*trees)
        sheet(holes, sign=-1)
        for j, (axis, direction) in enumerate(moves):
            transport(shape | holes if j == 0 else shape, axis, direction)
    return {f: value for f, value in field.items() if value}


def check_field(field, shape, cells, winding, periods):
    edge = Counter()
    projection = Counter()
    for (p, i, j), value in field.items():
        need(abs(value) == 1, "ternary capacity")
        edge[p, i] += value
        edge[step(p, i, 1, periods), j] += value
        edge[step(p, j, 1, periods), i] -= value
        edge[p, j] -= value
        if (i, j) == (0, 1):
            projection[p[:2]] += value
    target = {(u + (0, 0), i): 5 * value
              for (u, i), value in loop(shape, periods[:2]).items()}
    need({key: value for key, value in edge.items() if value} == target,
         "complete four-dimensional integer source")
    need(all(projection[v] == 5 * (v in shape) + winding for v in cells),
         "integer winding")


def min_cut(n, arcs):
    source, sink = n, n + 1
    residual = [Counter() for _ in range(n + 2)]
    for i, j, weight in arcs:
        if weight:
            residual[i][j] += weight
            residual[j][i] += 0
    value = 0
    while True:
        parent = {source: source}
        queue = deque([source])
        while queue and sink not in parent:
            i = queue.popleft()
            for j, capacity in residual[i].items():
                if capacity > 0 and j not in parent:
                    parent[j] = i
                    queue.append(j)
        if sink not in parent:
            return value
        amount = 10 ** 6
        j = sink
        while j != source:
            i = parent[j]
            amount = min(amount, residual[i][j])
            j = i
        j = sink
        while j != source:
            i = parent[j]
            residual[i][j] -= amount
            residual[j][i] += amount
            j = i
        value += amount


def cut_bound(shape, sites, edge_pairs, winding, cache):
    # g(v) = 5 indicator_R(v) - h(v) for the central horizontal layer h.
    # Split the necessary one-dimensional absolute variations at integer levels.
    n = len(sites)
    base_values = [5 * int(v in shape) for v in sites]
    bound = 0
    for level in range(min(-1, -winding) + 1, max(6, -winding) + 1):
        # Only the truth value of -winding >= level enters this binary problem.
        key = level, -winding >= level
        if key not in cache:
            arcs = []
            for i, b in enumerate(base_values):
                unary = (int(b >= level), int(-winding >= level))
                cost_zero = sum(unary)
                cost_one = 2 - cost_zero
                if b - 1 >= level:
                    cost_zero += 10 ** 5
                if b + 1 < level:
                    cost_one += 10 ** 5
                arcs.extend(((n, i, cost_zero), (i, n + 1, cost_one)))
            for i, j in edge_pairs:
                arcs.extend(((i, j, 1), (j, i, 1)))
            cache[key] = min_cut(n, arcs)
        bound += cache[key]
    return bound


def run_case(name, periods, rule):
    sides = periods[:2]
    cells = set(product(range(sides[0]), range(sides[1])))
    original = {v for v in cells if rule(*v)}
    shape = original if 2 * len(original) <= len(cells) else cells - original
    sign = 1 if shape == original else -1
    trees = tree_cells(cells - shape, sides)
    p = len(loop(shape, sides))
    base = 5 * len(shape) + 4 * p - 2 * len(trees)
    other = len(cells) + 3 * len(shape) + 3 * p
    for mixed, predicted in ((False, base), (True, other)):
        f = witness(shape, cells, periods, mixed, trees)
        check_field(f, shape, cells, -int(mixed), periods)
        signed = {key: sign * value for key, value in f.items()}
        original_winding = -int(mixed) if sign == 1 else int(mixed) - 5
        check_field(signed, original, cells, original_winding, periods)
        need(len(f) == predicted, "witness support")
    sites = sorted(cells)
    index = {v: i for i, v in enumerate(sites)}
    pairs = [(index[u], index[v]) for u, v in base_edges(sites, sides)]
    t = periods[2] * periods[3]
    necessary = [5 * int(v in shape) for v in sites]
    sectors = range(-t - min(necessary), t - max(necessary) + 1)
    cache = {}
    bounds = {c: cut_bound(shape, sites, pairs, c, cache) for c in sectors}
    need(bounds[0] == base, "zero-sector independent cut certificate")
    need(min(v for c, v in bounds.items() if c) == other,
         "nonzero-sector independent cut certificate")
    print(f"{name} A={len(original)} B={len(shape)} p={p} trees={len(trees)} "
          f"zero={base} nonzero={other} min={min(base, other)}")


def main():
    cases = (
        ("empty", (5, 4, 3, 4), lambda x, y: False),
        ("whole", (5, 4, 3, 4), lambda x, y: True),
        ("cyclic-band", (5, 8, 3, 4), lambda x, y: x in (4, 0)),
        ("seam", (5, 5, 4, 3), lambda x, y: x in (4, 0, 1) and y in (4, 0, 1)),
        ("crossover", (4, 7, 3, 4), lambda x, y: x < 2 and y < 4),
        ("winding-wins", (7, 5, 3, 4), lambda x, y: x < 3 and y < 4),
        ("near-full", (8, 7, 4, 3), lambda x, y: x < 7 and y < 6),
        ("equal-halves", (6, 5, 3, 4), lambda x, y: (x + y) % 2 == 0),
        ("tree-domino", (8, 7, 3, 4),
         lambda x, y: x < 4 and y < 4 and (x, y) not in ((1, 1), (2, 1))),
        ("two-trees", (12, 8, 4, 3),
         lambda x, y: x < 6 and y < 5 and (x, y) not in ((1, 2), (4, 2))),
        ("islands", (5, 6, 3, 4),
         lambda x, y: (x, y) in ((0, 0), (1, 0), (3, 2), (3, 3), (0, 4))),
    )
    for name, periods, shape in cases:
        run_case(name, periods, shape)
    print("integer-cut-lower-and-four-dimensional-upper PASS")


if __name__ == "__main__":
    main()
