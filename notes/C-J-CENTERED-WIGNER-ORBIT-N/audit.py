"""Local exact arithmetic audit of the algebraic proof. Uses Python integers."""

from collections import Counter


def cyclotomic(coefficients):
    """Reduce coefficients of powers 0,...,4 in the basis 1,j,j^2,j^3."""
    return tuple(c - coefficients[4] for c in coefficients[:4])


def phases(exponents):
    counts = Counter(e % 5 for e in exponents)
    return cyclotomic([counts[r] for r in range(5)])


def step(v):
    return tuple(x + v[(r + 1) % 5] for r, x in enumerate(v))


def project(v):
    coefficients = [0] * 5
    for r, x in enumerate(v):
        coefficients[(-2 * r) % 5] += x
    return cyclotomic(coefficients)


def check_step():
    for s in range(5):
        v = tuple(int(r == s) for r in range(5))
        powers = [v]
        for _ in range(4):
            powers.append(step(powers[-1]))
        coefficients = (1, -2, 4, -3, 1)
        readout = tuple(sum(c * x for c, x in zip(coefficients, entries))
                        for entries in zip(*powers))
        assert readout == (1,) * 5
        assert project(powers[1]) == phases([-2 * s, 2 - 2 * s])


def check_limiting_pairs():
    # Each entry below is 10 times W, for j^n e_1 + e_4 of squared norm 2.
    expected = Counter({phases([]): 10, phases([0]): 10, phases([0, 0]): 1,
                        phases([1, 4]): 2, phases([2, 3]): 2})
    for n in range(5):
        amplitudes = {1: n, 4: 0}
        profile = []
        for q in range(5):
            for p in range(5):
                terms = []
                for y in range(5):
                    a, b = (q - y) % 5, (q + y) % 5
                    if a in amplitudes and b in amplitudes:
                        terms.append(amplitudes[b] - amplitudes[a] - 2 * p * y)
                profile.append(phases(terms))
        assert Counter(profile) == expected


def check_cubic():
    assert project((1,) * 5) == (0,) * 4
    assert phases(r**3 - 2 * r for r in range(5)) == phases([0, 1, 1, 4, 4])


if __name__ == '__main__':
    check_step()
    check_limiting_pairs()
    check_cubic()
    print('PASS: five basis vectors; five limiting profiles of 25 cells; cubic sum.')
