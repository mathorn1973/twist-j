#!/usr/bin/env python3
"""NON-CANONICAL exact audit for C-PHOTON-P1-AXIAL-TAIL-N.
Author: A. M. Thorn. Original new text: Apache-2.0.
Run only after public pin/readback. No selected-Gibbs enumeration, sampling,
infinite-volume tail proof, independent confirmation or phase decision.
"""
from fractions import Fraction as F
from itertools import product
from math import comb


def lap(g):
    n = len(g)
    return [2*g[t]-g[(t-1)%n]-g[(t+1)%n] for t in range(n)]


def cyclic_product(p, q):
    n = len(p)
    out = [F(0)]*n
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[(i+j)%n] += x*y
    return out


def h(r, t, length):
    return r**t+r**(length-t)


def profile(length, modes, a=F(2, 3)):
    raw = [F(0)]+[sum(weight*h(r, t, length) for r, weight in modes)
                    for t in range(1, length)]
    mass = a/2
    b = [x*mass/sum(raw) for x in raw]
    g = b[:]
    g[0] = a-sum(b)
    d = [3*x for x in lap(g)]
    return b, g, d


def group_thermal():
    roots = [F(1), F(2, 3), F(1, 2), F(0)]
    eig = [x*x for x in roots]
    mag = [[F(x) for x in row] for row in
           [[0, 1, 2, 1], [1, 1, -1, 2], [2, -1, 0, 1], [1, 2, 1, 0]]]
    ins = [[F(x) for x in row] for row in
           [[0, 1, 2, 0], [-1, 0, 3, 0], [-2, -3, 0, 0], [0, 0, 0, 0]]]
    eabs2 = [[F(0) if not eig[i]*eig[j] else
              ins[i][j]**2/(eig[i]*eig[j]) for j in range(4)] for i in range(4)]
    count = 0
    for length in range(4, 18, 2):
        norm = sum(x**length for x in eig)
        modes = []
        for i in range(3):
            modes.append((F(1), eig[i]**length*mag[i][i]**2/(2*norm)))
            for j in range(i+1, 3):
                r = eig[j]/eig[i]
                modes.append((r, eig[i]**length*(mag[i][j]**2+eabs2[i][j])/norm))
        for t in range(1, length):
            cb = sum(mag[i][j]*mag[j][i]*eig[j]**t*eig[i]**(length-t)
                     for i, j in product(range(4), repeat=2))/norm
            ce = sum(ins[i][j]*ins[j][i]*eig[j]**(t-1)*eig[i]**(length-t-1)
                     for i, j in product(range(4), repeat=2))/norm
            ep = sum(eabs2[i][j]*eig[j]**t*eig[i]**(length-t)
                     for i, j in product(range(4), repeat=2))/norm
            assert cb >= 0 and ce < 0 and ep == -ce
            assert cb-ce == sum(weight*h(r, t, length) for r, weight in modes)
            assert cb+ce != cb-ce  # Wrong electric continuation sign.
            missed_shift = sum(ins[i][j]*ins[j][i]*eig[j]**t*eig[i]**(length-t)
                               for i, j in product(range(4), repeat=2))/norm
            assert missed_shift != ce
            count += 1
    print(f'PASS 1: thermal trace, electric sign, support and time shifts ({count} cases)')


def group_cyclic():
    count = 0
    families = [[(F(1, 2), F(1))], [(F(1), F(1))],
                [(F(1, 3), F(2)), (F(3, 4), F(1)), (F(1), F(1, 5))]]
    for length, modes in product(range(4, 42, 2), families):
        a = F(2, 3)
        b, g, d = profile(length, modes, a)
        m = length//2
        mass = sum(b)
        assert mass <= a*F(length-1, length) and sum(g) == a
        assert all(b[t] >= b[m] > 0 for t in range(1, length))
        assert all(b[t] >= b[t+1] for t in range(1, m))
        delta_poly = [-x for x in b]
        delta_poly[0] = mass
        lam = [F(0)]*length
        lam[0], lam[1], lam[-1] = F(2), F(-1), F(-1)
        remaining = [-x for x in delta_poly]
        remaining[0] += a
        assert [3*x for x in cyclic_product(lam, remaining)] == d
        distance2 = [min(t, length-t)**2 for t in range(length)]
        moment = 4*sum(distance2[t]*d[t] for t in range(length))
        assert moment == -24*a+24*length*b[m]
        assert 0 < a+moment/24 == length*b[m] <= a
        assert all(d[t] <= 0 for t in range(2, length-1))
        assert all(-d[t] <= 24*a/F((t-1)*t*(t+1)) for t in range(2, m+1))
        for radius in range(1, m):
            tail = sum(abs(d[t]) for t in range(length)
                       if min(t, length-t) > radius)
            assert tail <= 24*a/F(radius*(radius+1))
        weighted = sum(distance2[t]*abs(d[t]) for t in range(length)
                       if min(t, length-t) >= 2)
        assert weighted <= 12*a
        delta_pi = sum((1-(-1)**t)*b[t] for t in range(1, length))
        assert 0 < delta_pi <= 2*mass <= a
        lap_distance = lap([F(v) for v in distance2])
        expected = [F(-2)]*length
        expected[m] += 2*length
        assert lap_distance == expected
        assert moment != -24*a  # Dropped midpoint mutation.
        count += 1
    print(f'PASS 2: cyclic Fourier algebra, midpoint identity and nonlocal tails ({count} profiles)')


def group_scalar_constants():
    count = 0
    rates = sorted(set(F(p, q) for q in range(2, 11) for p in range(1, q)))
    for length, r in product(range(4, 34, 2), rates):
        s = 1-r
        mass = sum(h(r, t, length) for t in range(1, length))
        assert mass == 2*r*(1-r**(length-1))/s
        lam = s*s/r
        assert 1/(1-r**(length-1)) <= 1+1/((length-1)*s)
        for t in range(2, length//2+1):
            ratio = lam*h(r, t, length)/mass
            exact = s**3*(r**(t-2)+r**(length-t-2))/(2*(1-r**(length-1)))
            assert ratio == exact
            assert s**3*r**(t-2) <= F(1, comb(t+1, 3))
            assert s**2*r**(t-2) <= F(1, comb(t, 2))
            bound = F(6, (t+1)*t*(t-1))+F(2, (length-1)*t*(t-1))
            assert ratio <= bound <= F(8, (t-1)*t*(t+1))
            count += 1
    for radius in range(1, 30):
        for end in [radius+1, radius+7, radius+30]:
            value = sum(F(1, (t-1)*t*(t+1)) for t in range(radius+1, end+1))
            assert value == F(1, 2*radius*(radius+1))-F(1, 2*end*(end+1))
    print(f'PASS 3: exact cubic envelope and telescoping tail constants ({count} cases)')


def group_winding_floor():
    # Exact character Fourier calculation in Q[z]/(1+z+z^2+z^3+z^4).
    one, zero = (1, 0, 0, 0), (0, 0, 0, 0)
    def add(x, y): return tuple(a+b for a, b in zip(x, y))
    def times(x, y):
        p = [0]*7
        for i, a in enumerate(x):
            for j, b in enumerate(y): p[i+j] += a*b
        for k in range(6, 3, -1):
            c = p[k]
            for j in range(1, 5): p[k-j] -= c
            p[k] = 0
        return tuple(p[:4])
    powers = [one]
    for _ in range(4): powers.append(times(powers[-1], (0, 1, 0, 0)))
    w = [add((2, 0, 0, 0), add(powers[f], powers[-f%5])) for f in range(5)]
    electric = [add(powers[-f%5], tuple(-x for x in powers[f])) for f in range(5)]
    def ft(values, r):
        out = zero
        for f in range(5): out = add(out, times(values[f], powers[-r*f%5]))
        return out
    assert [ft(w, r) for r in range(5)] == [(v, 0, 0, 0) for v in (10, 5, 0, 0, 5)]
    assert [ft(electric, r) for r in range(5)] == [(v, 0, 0, 0) for v in (0, -5, 0, 0, 5)]
    for length in (4, 6, 8):
        vertices = list(product(range(length), repeat=3))
        current = {((x, 0, 0), 0): 1 for x in range(length)}
        for x in vertices:
            divergence = 0
            for direction in range(3):
                before = list(x)
                before[direction] = (before[direction]-1)%length
                divergence += current.get((tuple(before), direction), 0)-current.get((x, direction), 0)
            assert divergence == 0
        assert sum(current.values()) == length
        assert F(2*length**2, length**3) == F(2, length)
        links = 3*length**3
        assert links*length*5 == 15*length**4
        # Symbolic exponent audit of L*b_floor >= 2*lambda_min^L/dim_bound.
        floor = F(2, 2**(15*length**4)*5**links)
        lam_min = F(1, 32**links)
        assert floor == 2*lam_min**length/F(5**links) and floor > 0
    print('PASS 4: W/electric Fourier support, winding current and rational finite-volume floor')


def group_nonuniform_control():
    a = F(2, 3)
    for radius in range(2, 34):
        length = 4*radius
        r = 1-F(1, 2*radius)
        b, g, d = profile(length, [(r, F(1))], a)
        weighted = sum(F(t*t)*(-d[t]) for t in range(radius+1, 2*radius+1))
        assert r**radius >= F(1, 2) and r**(2*radius) >= F(1, 4)
        assert weighted >= 3*a/128
        bf, _, _ = profile(length, [(F(1, 2), F(1))], a)
        assert 0 < length*bf[length//2] <= a*length/F(2**(length//2))
        bz, _, dz = profile(length, [(F(1), F(1))], a)
        assert length*bz[length//2] == a*F(length, 2*(length-1))
        assert all(dz[t] == 0 for t in range(2, length-1))
    print('PASS 5: rational soft-mode weighted-tail obstruction and finite positivity controls')


def main():
    group_thermal()
    group_cyclic()
    group_scalar_constants()
    group_winding_floor()
    group_nonuniform_control()
    print('ALL PASS: exact finite algebra; uniform positive P1 and full tensor tails NOT PROVED')


if __name__ == '__main__':
    main()
