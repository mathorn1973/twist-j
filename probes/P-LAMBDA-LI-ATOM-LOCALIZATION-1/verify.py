from fractions import Fraction as F
from math import factorial, isqrt, prod


def multiply(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def value(p, x):
    acc = 0
    for term in reversed(p):
        acc = acc * x + term
    return acc


def complex_product(z, w):
    return z[0] * w[0] - z[1] * w[1], z[1] * w[0] + z[0] * w[1]


def basis_gate():
    # T_n(1-u) as a polynomial in u, then divide 1-T_n by u.
    previous, current = [F(1)], [F(1), F(-1)]
    for n in range(1, 18):
        poly = [-t for t in current[1:]]
        assert current[0] == 1 and len(poly) == n
        assert poly[0] == n * n and poly[-1] == (-1)**(n + 1) * 2**(n - 1)
        for a, b in [(0, 5), (2, 7), (3, 8), (5, 4), (1, 1)]:
            denom = a * a + b * b
            z = F(b*b - a*a, denom), F(2*a*b, denom)
            power, total = (F(1), F(0)), [F(0), F(0)]
            for _ in range(n):
                for d in range(2):
                    total[d] += power[d]
                power = complex_product(power, z)
            assert sum(t*t for t in total) == value(poly, 1 - z[0])
        following = multiply([2, -2], current)
        for i, a in enumerate(previous):
            following[i] -= a
        previous, current = current, following

    nodes = [F(i*i + 3, 57) for i in range(10)]
    weights = [1 / prod(x-y for y in nodes if y != x) for x in nodes]
    for degree in range(10):
        plus = sum(w * x**degree for x, w in zip(nodes, weights) if w > 0)
        minus = sum(-w * x**degree for x, w in zip(nodes, weights) if w < 0)
        assert plus > 0 and minus > 0 and plus-minus == int(degree == 9)
    print("G01 exact Li basis 17; Cayley evaluations 85; disjoint quadratures 5+5 PASS")


def infinite_moment(poly):
    return sum(c / (2**(d + 2) - 1) for d, c in enumerate(poly))


def localizer_gate():
    moment_mass = F(1, 3)
    for k in (5, 7, 10):
        for j in (1, 2, 4):
            target = F(1, 2**j)
            mass = target**2
            others = [F(1, 2**i) for i in range(1, k+2) if i != j]
            p = [F(1)]
            for u in others:
                p = multiply(p, [-u / (target-u), 1 / (target-u)])
            assert len(p)-1 == k and value(p, target) == 1
            assert all(value(p, u) == 0 for u in others)
            p2 = multiply(p, p)
            centered = multiply(p2, [target**2, -2*target, 1])
            assert len(centered)-1 == 2*k+2
            for n in (2*k+3, 2*k+4):
                assert (n-3)//2 == k and len(centered) <= n
            envelope = prod(u / abs(target-u) for u in others)**2
            energy = infinite_moment(p2)
            spread = infinite_moment(centered)
            assert mass < energy < mass + moment_mass*envelope
            assert 0 < spread < moment_mass * target**2 * envelope
            assert moment_mass * target**2 * envelope * energy / mass > spread
            cutoff = k+9
            # This independent direct route uses a factored product, never expanded P.
            s0, s2 = mass, F(0)
            for i in range(k+2, cutoff+1):
                x = F(1, 2**i)
                tilted_mass = x*x * prod((x-u)/(target-u) for u in others)**2
                s0 += tilted_mass
                s2 += tilted_mass * (x-target)**2
            tail = F(1, 3 * 4**cutoff)
            assert s0 < energy < s0 + tail*envelope
            assert s2 < spread < s2 + tail*target**2*envelope
    print("G02 infinite-law moments and independent tail brackets; 9 strict localizers PASS")


def factorial_gate():
    for k in (8, 13, 21, 34):
        for j in (1, 3, 6):
            target = F(1, j*j)
            direct = F(1)
            for i in range(1, k+2):
                if i != j:
                    u = F(1, i*i)
                    direct *= u / abs(target - u)
            closed = F(2 * j**(2*k+2), factorial(k+1-j)*factorial(k+1+j))
            assert direct == closed and direct > 0
    print("G03 inverse-square law; 12 products equal independent factorial expressions PASS")


def grid_gate():
    denominators = [4 * 5**i for i in range(6)]
    for d in denominators:
        for e in denominators:
            for h in {0, 1, d//4, d//2}:
                for k in {0, 1, e//4, e//2}:
                    gap = abs(F(h,d)-F(k,e))
                    assert not gap or gap >= F(1, max(d,e))
            smaller, larger = sorted((d,e))
            witness = F(1, smaller) - F(larger//smaller-1, larger)
            assert witness == F(1, larger)
        for b in (3, 7, 11):
            for p in range(1, (b+1)//2):
                lo = p*d//b
                for h in (lo,lo+1):
                    assert abs(F(p,b)-F(h,d)) >= F(1, b*d)
        for target in (F(1,4), F(1,20), F(7,125)):
            if d % target.denominator == 0:
                assert F(int(target*d),d) == target
    assert 0 < F(1,4)-F(1,5) < F(1,5)
    approximants = []
    for d in denominators:
        lo = isqrt(2*d*d)//10
        assert (10*lo)**2 <= 2*d*d < (10*(lo+1))**2
        h = lo + int((5*(2*lo+1))**2 < 2*d*d)
        approximants.append(F(h,d))
        assert (10*h+5)**2 >= 2*d*d
        assert h == 0 or (10*h-5)**2 <= 2*d*d
    changes = [abs(b-a) for a,b in zip(approximants,approximants[1:])]
    assert sum(bool(change) for change in changes) >= 3
    assert all(not change or change >= F(1,d) for change,d in zip(changes,denominators[1:]))
    print("G04 all 36 ordered grid-depth pairs; rational, irrational and nonnested controls PASS")


def substituted_atom_gate():
    for k in (4, 5, 7):
        n = 2*k + 3
        nodes = [F(1, 2**i) for i in range(1, n+1)]
        weights = [x*x for x in nodes]
        target, mass = nodes[0], weights[0]
        new = target + F(1, 2**(2*n*n))
        cardinal = [prod((new-z)/(x-z) for z in nodes if z != x) for x in nodes]
        moved = mass / cardinal[0]
        new_weights = [w - moved*c for w,c in zip(weights,cardinal)]
        assert new_weights[0] == 0 and min(new_weights[1:]) > 0 and moved > 0
        for d in range(n):
            old_moment = sum(w*x**d for w,x in zip(weights,nodes))
            new_moment = moved*new**d + sum(w*x**d for w,x in zip(new_weights,nodes))
            assert old_moment == new_moment
        envelope = prod(z/(target-z) for z in nodes[1:k+1])
        radius = n*envelope
        gap = target - nodes[1]
        assert new-target < radius < gap
        total = sum(weights)
        lower = (mass-total*target**2*envelope**2/radius**2)/(1+radius/gap)**(2*k)
        upper = (mass+total*envelope**2)/(1-radius/gap)**(2*k)
        assert 0 < lower < moved < upper
    print("G05 positive atom substitutions; original nodes removed; 3 unweighted mass brackets PASS")


if __name__ == "__main__":
    basis_gate()
    localizer_gate()
    factorial_gate()
    grid_gate()
    substituted_atom_gate()
