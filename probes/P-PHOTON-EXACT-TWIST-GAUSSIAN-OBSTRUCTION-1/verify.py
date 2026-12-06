"""Finite Born flux and uniform periodized-Gaussian comparison, using exact integers."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import factorial, gcd


def field_product(x, y):
    a, b = x
    c, d = y
    return a*c + 5*b*d, a*d + b*c


def field_sign(x):
    a, b = x
    if b < 0:
        return -field_sign((-a, -b))
    if b == 0:
        return (a > 0) - (a < 0)
    if a >= 0:
        return 1
    return (5*b*b > a*a) - (5*b*b < a*a)


def reduce_ratio(a, b, d):
    k = gcd(gcd(abs(a), abs(b)), d)
    return a//k, b//k, d//k


def spin_ratios():
    # The binary bits give the actual three periodic coordinates. In particular
    # i->i xor 4 and its return are two separately counted directed bonds.
    def kind(x):
        k = x % 5
        return min(k, 5-k)

    sites = range(8)
    bonds = [(i, i ^ (1 << mu), mu == 2 and i < 4)
             for i in sites for mu in range(3)]
    hist = [Counter() for q in range(5)]
    for tail in product(range(5), repeat=7):
        spins = (0, *tail)
        fixed = [0, 0, 0]
        seam = []
        for i, j, marked in bonds:
            val = spins[j]-spins[i]
            if marked:
                seam.append(val)
            else:
                fixed[kind(val)] += 1
        for q in range(5):
            n = fixed.copy()
            for v in seam:
                n[kind(v+q)] += 1
            hist[q][tuple(n)] += 1
    scaled = [(8, 0), (3, 1), (3, -1)]
    sectors = []
    for counts in hist:
        assert sum(counts.values()) == 5**7
        a = b = 0
        for ns, multiplicity in counts.items():
            term = (multiplicity, 0)
            for i, count in enumerate(ns):
                for _ in range(count):
                    term = field_product(term, scaled[i])
            a += term[0]
            b += term[1]
        sectors.append((a, b))
    assert sectors[0][1] == 0 and sectors[0][0] > 0
    return [reduce_ratio(a, b, sectors[0][0]) for a, b in sectors]


def electric_ratios():
    # Use four named square corners, oriented horizontal and vertical bonds
    # in both directions, and a single translation acting on the two slices.
    edges = [(0, 1), (1, 0), (2, 3), (3, 2),
             (0, 2), (2, 0), (1, 3), (3, 1)]
    spatial = Counter()
    for current in product((-1, 0, 1), repeat=8):
        boundary = [0]*4
        for (u, v), amplitude in zip(edges, current):
            boundary[u] -= amplitude
            boundary[v] += amplitude
        spatial[tuple(t % 5 for t in boundary)] += 2**current.count(0)
    assert sum(spatial.values()) == 4**8
    for b, v in spatial.items():
        assert v == spatial[tuple(-x % 5 for x in b)]
    modes = list(product((-1, 0, 1), repeat=4))
    trace = [0]*5
    for p in modes:
        h = sum(p) % 5
        for q in modes:
            if sum(q) % 5 == h:
                boundary = tuple((s-t) % 5 for s, t in zip(p, q))
                amp = spatial[boundary]
                trace[h] += amp*amp * 2**(p.count(0)+q.count(0))
    assert trace[1] == trace[4] and trace[2] == trace[3]
    assert all(v > 0 for v in trace)
    denominator = 2*sum(trace)
    out = [(1, 0, 1)]
    for j in (1, 2, 3, 4):
        h = min(j, 5-j)
        a, b = trace[h], trace[3-h]
        out.append(reduce_ratio(2*trace[0]-a-b, a-b, denominator))
    return out


def uniform_controls():
    r = Fraction(3, 4)
    threshold = sum(r**k for k in range(4))
    # m=(3+sqrt(5))/2.
    assert 2*threshold > 3 and (2*threshold-3)**2 > 5
    assert sum(Fraction(5, 4)**k/factorial(k) for k in range(4)) > Fraction(10, 3)
    y = Fraction(3, 10)
    assert y**6 < Fraction(1, 1000) and y**10 < Fraction(1, 1000)
    assert (8*y*y + 2*y**4) * Fraction(1000, 999) < Fraction(10, 13)
    # e^(-1/4) is in (3/4,4/5) by 1+1/4 < e^(1/4) < 1/(1-1/4).
    first, last = Fraction(3, 4), Fraction(4, 5)
    tail = 10*last**324

    def finite(x, j):
        return sum(x**((j+5*n)**2) for n in range(-3, 4))

    for k in range(64):
        lo = first + k*(last-first)/64
        hi = first + (k+1)*(last-first)/64
        assert finite(lo, 2) * finite(lo, 0)**3 > (finite(hi, 1)+tail)**4


def main():
    direct = spin_ratios()
    assert direct == electric_ratios()
    target = (1827365663, 738084381, 9014111808)
    a, b, d = target
    assert direct == [(1, 0, 1), target, (a, -b, d), (a, -b, d), target]
    assert field_sign((a, -b)) > 0 and field_sign((d-a, -b)) > 0
    sq = field_product((a, b), (a, b))
    nr, ni = field_product(sq, sq)
    assert field_sign((nr - a*d**3, ni + b*d**3)) > 0
    uniform_controls()
    print("Physical 23 stack on (2,2,2,1): direct 5^7 spin sum equals the independent 81-mode electric transfer.")
    print("R1=(1827365663+738084381 sqrt(5))/9014111808; R2 is its conjugate; 0<R2<R1^4<1.")
    print("Periodized Gaussian: both analytic tail inequalities and 64 closed rational crossover intervals passed.")
    print("The external unit- and double-flux ratios on this finite carrier cannot share any positive Gaussian parameter.")


if __name__ == "__main__":
    main()
