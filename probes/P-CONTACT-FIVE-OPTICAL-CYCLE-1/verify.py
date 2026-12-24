#!/usr/bin/env python3
"""Exact certificates for one five-slot cycle and its assumed coherent encoding."""

from fractions import Fraction
from itertools import combinations, product
from math import factorial


ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
ROOTS = (ONE, (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (-1, -1, -1, -1))
J, RHO = ROOTS[1:3]
EDGES = (0, 2, 1, 3)
MASKS = tuple(product((False, True), repeat=4))


def scale(n, x):
    return tuple(n * a for a in x)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def total(words):
    return tuple(map(sum, zip(*words)))


def mul(x, y):
    coefficients = [0] * 5
    for i, a in enumerate(x):
        for k, b in enumerate(y):
            coefficients[(i + k) % 5] += a * b
    return tuple(a - coefficients[4] for a in coefficients[:4])


def embedding(x, exponent):
    return total(scale(a, ROOTS[(i * exponent) % 5]) for i, a in enumerate(x))


def inner(xs, ys):
    return total(mul(embedding(x, -1), y) for x, y in zip(xs, ys))


def squared_distance(xs, ys):
    delta = tuple(sub(x, y) for x, y in zip(xs, ys))
    return inner(delta, delta)


def price(xs):
    return sum((5 * sum(a * a for a in x) - sum(x) ** 2) // 2 for x in xs)


def congruent(x, y, n):
    return all((a - b) % n == 0 for a, b in zip(x, y))


def apply_word(xs, forced=None, inverse=False):
    """Apply the guard, or the selected linear branch on an exactly divisible input."""
    current = list(xs)
    order = reversed(range(4)) if inverse else range(4)
    phase = ROOTS[3] if inverse else RHO
    bits, changes = [False] * 4, [False] * 4
    for k in order:
        i = EDGES[k]
        x, y = current[i:i + 2]
        bits[k] = congruent(x, y, 2) if forced is None else forced[k]
        if bits[k]:
            twice_move = mul(sub(phase, ONE), sub(x, y))
            assert congruent(twice_move, ZERO, 2)
            move = tuple(a // 2 for a in twice_move)
            current[i:i + 2] = add(x, move), sub(y, move)
            changes[k] = move != ZERO
    return tuple(current), tuple(bits), tuple(changes)


PI = sub(ONE, J)
SQRT5 = add(ONE, scale(2, add(J, ROOTS[4])))


def marked_field(words):
    return tuple(mul(PI, x) for x in words)


def finite_pair():
    minus = scale(-1, ONE)
    a = marked_field((scale(-1, RHO), minus, add(minus, scale(2, RHO)), J, scale(-1, J)))
    b = marked_field((ONE, minus, add(scale(2, minus), RHO), J, scale(-1, J)))
    middle = add(minus, RHO)
    rho_sq = mul(RHO, RHO)
    tail = mul(RHO, J)
    ga = marked_field((scale(-1, RHO), sub(middle, rho_sq), add(middle, rho_sq), tail, scale(-1, tail)))
    gb = marked_field((RHO, sub(middle, rho_sq), add(sub(minus, RHO), rho_sq), tail, scale(-1, tail)))
    assert total(a) == total(b) == mul(PI, sub(RHO, scale(2, ONE)))
    assert all(x != ZERO for x in a + b)
    assert all(sum(x) % 5 == 0 for x in a + b + ga + gb)
    assert tuple(inner((x,), (x,)) for x in a) == tuple(inner((x,), (x,)) for x in b)
    for start, target, mask in ((a, ga, (False, False, True, True)),
                                (b, gb, (True, False, True, True))):
        assert apply_word(start) == (target, mask, mask)
        assert apply_word(target, inverse=True) == (start, mask, mask)
        assert price(start) == price(target) == 45
        assert total(start) == total(target) and inner(start, start) == inner(target, target)
    assert [i + 1 for i in range(5) if ga[i] != gb[i]] == [1, 3]
    assert mul(SQRT5, SQRT5) == scale(5, ONE)
    initial = sub(scale(10, ONE), scale(4, SQRT5))
    final = add(initial, scale(10, ONE))
    for e in (1, 2, 3, 4):
        ax, bx, ay, by = (tuple(embedding(x, e) for x in field) for field in (a, b, ga, gb))
        assert squared_distance(ax, bx) == embedding(initial, e)
        assert squared_distance(ay, by) == embedding(final, e)
        assert sub(squared_distance(ay, by), squared_distance(ax, bx)) == scale(10, ONE)
    # Both positive rational controls make 1/10 < t = 1 - 2 sqrt(5)/5 < 66/625.
    lo, hi = Fraction(559, 250), Fraction(9, 4)
    assert lo ** 2 < 5 < hi ** 2
    t_max = 1 - 2 * lo / 5
    assert 1 - 2 * hi / 5 == Fraction(1, 10) and t_max == Fraction(66, 625)
    exp_in_lower = sum((-t_max) ** i / factorial(i) for i in range(4))
    exp_out_lower = sum(Fraction(11, 10) ** i / factorial(i) for i in range(7))
    sin_upper, sout_lower = Fraction(19, 60), Fraction(49, 60)
    assert exp_in_lower > 1 - sin_upper ** 2
    assert 1 / exp_out_lower < 1 - sout_lower ** 2
    assert (sout_lower - sin_upper) / 2 == Fraction(1, 4)
    assert sin_upper < Fraction(1, 3) and 1 - 1 / exp_out_lower > Fraction(5, 8)
    print("Q=45 on both inputs and outputs; matched five slot norms, sum and marked residues")
    print("masks and moving edges 0011 / 1011; both literal endpoints and inverses verified")
    print("ports 1,3; squared gap 10-4sqrt(5) -> 20-4sqrt(5); increment 10 at 4 embeddings")
    print("conditional light-only contrast <1/3, target >5/8; sharp pair loss >1/4")


def center(xs):
    s = total(xs)
    return tuple(sub(scale(5, x), s) for x in xs)


def seed(mask):
    decision = dict(zip(EDGES, mask))
    colors = [0]
    for edge in range(4):
        colors.append(colors[-1] if decision[edge] else 1 - colors[-1])
    return marked_field(center(tuple(scale(color, ONE) for color in colors)))


def branch_certificates(v):
    targets = []
    matrices = []
    for mask in MASKS:
        columns = []
        for i in range(5):
            basis = tuple(scale(4 if k == i else 0, ONE) for k in range(5))
            columns.append(apply_word(basis, forced=mask)[0])
        for i, x in enumerate(columns):
            for k, y in enumerate(columns):
                assert inner(x, y) == scale(16 if i == k else 0, ONE)
        for bit, edge in zip(mask, EDGES):
            assert bit == any(columns[i][k] != ZERO for i in range(edge + 1) for k in range(edge + 1, 5))
        matrices.append(tuple(columns))
        targets.append(apply_word(v, forced=mask)[0])
    assert len(set(matrices)) == len(set(targets)) == 16
    return targets


def minimax():
    v = tuple(scale(4, x) for x in marked_field(center(tuple(scale(2 ** i, ONE) for i in range(5)))))
    assert total(v) == ZERO
    targets = branch_certificates(v)
    eta = add(J, ROOTS[4])
    assert scale(2, eta) == sub(SQRT5, ONE) and add(mul(eta, eta), eta) == ONE
    assert 1 < 5 < Fraction(7, 3) ** 2 and Fraction(2, 3) ** 6 < Fraction(1, 8)
    u = ONE
    for _ in range(6):
        u = mul(u, eta)
    assert congruent(u, ONE, 4)
    # The principal squared gap g is positive. Since g is an algebraic integer
    # in the real subfield, g*g' is a positive integer. Bound g' by an integer B.
    bound = 1
    for a, b in combinations(targets, 2):
        gap = squared_distance(a, b)
        conjugate_gap = embedding(gap, 2)
        norm = mul(gap, conjugate_gap)
        assert norm[0] >= 1 and norm == scale(norm[0], ONE)
        bound = max(bound, sum(map(abs, conjugate_gap)))
    # Positive integer T with exp(-T^2/(20B)) < 2^-32 at |kappa|^2=1/10.
    T = 32 * bound
    assert Fraction(T * T, 20 * bound) >= 32
    worst_seed = 0
    tested = 0
    for mask, image in zip(MASKS, targets):
        s = seed(mask)
        assert total(s) == ZERO and apply_word(s)[:2] == (s, mask)
        worst_seed = max(worst_seed, sum(sum(map(abs, x)) ** 2 for x in s))
        u_k = ONE
        for k in range(17):
            if k in (0, 1, 4, 8, 16):
                for t in (1, 4, 31, T):
                    x = tuple(add(scale(t, vi), mul(u_k, si)) for vi, si in zip(v, s))
                    y = tuple(add(scale(t, wi), mul(u_k, si)) for wi, si in zip(image, s))
                    assert total(x) == ZERO and all(sum(w) % 5 == 0 for w in x)
                    assert apply_word(x)[:2] == (y, mask) and price(x) == price(y)
                    tested += 1
            u_k = mul(u_k, u)
    assert tested == 320
    # Each input-to-center or output-to-center trace distance is <= ||delta||.
    assert Fraction(worst_seed, 10 * 8 ** 32) < Fraction(1, 2 ** 64)
    n = len(MASKS)
    overlap = delta = Fraction(1, 2 ** 32)
    mixture_correct = sum((Fraction(1, n) for _ in MASKS), Fraction(0))
    assert mixture_correct == 1
    optimum = 1 - Fraction(1, n)
    finite_lower = 1 - (1 + (n - 1) * overlap) / n - 2 * delta
    assert optimum - Fraction(1, 2 ** 30) < finite_lower < optimum == Fraction(15, 16)
    print("16 distinct unitary branches; 64 prefix cuts; 16 distinct images on the fixed sum-zero ray")
    print(f"120 positive gap norms; B={bound} T={T} seed squared bound={worst_seed}")
    print(f"{tested} integral cluster controls; k=16 finite lower certificate >15/16-2^-30")
    print("unrestricted-account conditional minimax 15/16: limiting lower bound and uniform mixture")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run with assertions enabled")
    finite_pair()
    minimax()
