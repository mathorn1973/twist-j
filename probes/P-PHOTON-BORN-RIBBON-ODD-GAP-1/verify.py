"""Exact finite premise audits for the fixed-Born open plaquette ribbon."""

from collections import Counter
from fractions import Fraction
from itertools import product


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def factor_exponent(k):
    """Return e for b(k)=2^-e; None represents an exact zero."""
    return {0: 0, 1: 1, 4: 1}.get(k % 5)


def exponent(labels):
    values = [factor_exponent(k) for k in labels]
    return None if None in values else sum(values)


def ladder_edges(m):
    # Number each row's vertices left to right, with the upper row first.
    return ([(i, i + 1) for i in range(m)]
            + [(m + 1 + i, m + 2 + i) for i in range(m)]
            + [(i, m + 1 + i) for i in range(m + 1)])


def circulations(links, m):
    # upper right, upright down, lower left, upright up
    return tuple((links[i] + links[2*m+i+1] - links[m+i] - links[2*m+i]) % 5
                 for i in range(m))


def dual_edge_labels(face, m):
    edge_coefficients = []
    for i in range(3*m+1):
        basis = [int(j == i) for j in range(3*m+1)]
        edge_coefficients.append(sum(a * b for a, b in zip(face, circulations(basis, m))) % 5)
    return edge_coefficients


def row_exponent(s):
    extended = (0,) + tuple(s) + (0,)
    return exponent(list(s) * 2 + [a-b for a, b in zip(extended, extended[1:])])


def audit_gauge_and_character():
    # Independent character orthogonality using Laurent coefficients modulo zeta^5=1.
    # The normalised face potential is h(a)=1+(zeta^a+zeta^-a)/2 = w(a)/2.
    for k in range(5):
        twice_hat = 2 * int(k == 0) + int(k == 1) + int(k == 4)
        exp_k = factor_exponent(k)
        actual = Fraction() if exp_k is None else Fraction(1, 2 ** exp_k)
        require(Fraction(twice_hat, 2) == actual, 'Born Fourier entries')
    fibers = Counter(circulations(links, 2) for links in product(range(5), repeat=7))
    require(len(fibers) == 25 and set(fibers.values()) == {5**5}, 'gauge orbit count')
    for m in (1, 2, 3):
        edges = ladder_edges(m)
        for face in product(range(5), repeat=m):
            dual = dual_edge_labels(face, m)
            divergence = [0] * (2*m+2)
            for k, (a, b) in zip(dual, edges):
                divergence[a] += k
                divergence[b] -= k
            require(all(value % 5 == 0 for value in divergence), 'Gauss')
            require(exponent(dual) == row_exponent(face), 'exact kinetic eigenvalue')
            require(row_exponent([(-r) % 5 for r in face]) == row_exponent(face), 'reflection')
    require(row_exponent((1, -1)) is None and row_exponent((1, 1)) == 6, 'adjacent phase gate')


def strip_edges(m, period):
    edges = []
    for t in range(period):
        for i in range(m):
            a = m*t+i
            edges.append((a, m*((t + 1) % period)+i))
            if i + 1 < m:
                edges.append((a, a+1))
            if i == 0:
                edges.append((a, -1))
            if i + 1 == m:
                edges.append((a, -1))
    return edges


def components(mask, adjacency):
    pending = set(mask)
    result = []
    while pending:
        seed = pending.pop()
        piece = {seed}
        stack = [seed]
        while stack:
            neighbours = adjacency[stack.pop()] & pending
            pending.difference_update(neighbours)
            stack.extend(neighbours)
            piece.update(neighbours)
        result.append(frozenset(piece))
    return result


def crossing_count(subset, edges):
    return sum((a in subset) != (b in subset) for a, b in edges)


def check_strip(m, period):
    n = m * period
    vertices = range(n)
    edges = strip_edges(m, period)
    adjacency = [set() for _ in vertices]
    for a, b in edges:
        if b >= 0:
            adjacency[a].add(b)
            adjacency[b].add(a)
    # This common denominator clears every local row and pair factor.
    scale_exp = 2*n + len(edges)
    t = period // 2
    first, later = set(range(m)), set(range(m*t, m*t+m))
    trace = 0
    magnetic = 0
    # Use the nonsymmetric C D representative of sqrt(D) C sqrt(D) inside the trace.
    for labels in product((-1, 0, 1), repeat=n):
        rows = [labels[m*s:m*(s+1)] for s in range(period)]
        terms = [row_exponent(r) for r in rows]
        terms.extend(exponent(a-b for a, b in zip(rows[s-1], rows[s])) for s in range(period))
        if None not in terms:
            weight = 1 << (scale_exp - sum(terms))
            trace += weight
            magnetic += weight * labels[0] * labels[m*t]
    gas = 0
    pair_connected = 0
    rows_connected = 0
    inclusion = Counter()
    for bits in range(1 << n):
        mask = {v for v in vertices if bits & (1 << v)}
        pieces = components(mask, adjacency)
        energy_exp = 2 * len(mask) + sum(crossing_count(c, edges) for c in pieces)
        weight = 1 << (scale_exp - energy_exp + len(pieces))
        gas += weight
        if any(0 in c and m*t in c for c in pieces):
            pair_connected += weight
        if any(c & first and c & later for c in pieces):
            rows_connected += weight
        for c in pieces:
            inclusion[c] += weight
    require(trace == gas and magnetic == pair_connected, 'partition and odd correlation identities')
    for c, count in inclusion.items():
        outer = set().union(*(adjacency[v] for v in c)) - c
        boundary = crossing_count(c, edges)
        polymer = Fraction(2, 2 ** (2*len(c) + boundary))
        bernoulli = Fraction(1, 4) ** len(c) * Fraction(3, 4) ** len(outer)
        require(Fraction(count, gas) <= polymer <= 2 * bernoulli, 'deletion and iid comparison')
        require(len(outer) <= boundary, 'distinct exterior neighbours versus cut edges')
    require(Fraction(rows_connected, gas) <= Fraction(2*m, 3) * Fraction(3, 4) ** t,
            'row-connectivity tail')
    return trace, pair_connected, len(inclusion)


def audit_nonlocal_odd_cancellation():
    m, period = 3, 3
    edges = strip_edges(m, period)
    adj = [set() for _ in range(m * period)]
    for a, b in edges:
        if b >= 0:
            adj[a].add(b)
            adj[b].add(a)
    first, later = set(range(m)), set(range(m, 2*m))
    for bits in range(1 << (m * period)):
        cs = components({v for v in range(m * period) if bits & (1 << v)}, adj)
        if any(c & first and c & later for c in cs):
            continue
        total = 0
        for signs in product((-1, 1), repeat=len(cs)):
            labels = [0] * (m * period)
            for cluster, sign in zip(cs, signs):
                for v in cluster:
                    labels[v] = sign
            f = (labels[0] + 2*labels[1] - 3*labels[2]) ** 3
            g = labels[m] + labels[m+1] * labels[m+2]
            total += f * g
        require(total == 0, 'every disconnected boundary-sign slice cancels')


if __name__ == '__main__':
    audit_gauge_and_character()
    print('G1 PASS exact Born character coefficients, gauge fibres and kinetic incidence')
    for m, period in ((1, 3), (2, 3), (2, 4)):
        trace_num, pair_num, count = check_strip(m, period)
        print(f'G2 PASS m={m} T={period} scaled_Z={trace_num} scaled_odd={pair_num} connected_sets={count}')
    audit_nonlocal_odd_cancellation()
    print('G3 PASS all disconnected masks tested with a nonlinear odd row observable')
    print('The uniform 3/4 odd spectral ratio follows from the proof for all lengths.')
