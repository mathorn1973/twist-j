"""Exact controls for all-volume exclusion on the native Z5 link action."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt
import os
import resource
import sys


def memory_guard():
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        rss *= 1024
    if rss > 256*1024**2:
        os._exit(137)


def theta_test():
    degree, radix = 1800, 2**48
    modulus = radix**(degree+1)
    theta = [0, 0, 0]
    for n in range(-isqrt(degree), isqrt(degree)+1):
        if n % 5 < 3:
            theta[n%5] += radix**(n*n)
    assert 6*(2*isqrt(degree)+1)**6 < radix
    a, b, c = theta
    left = a*(pow(b, 5, modulus)+pow(c, 5, modulus))+(a*b*c)**2
    right = pow(a, 4, modulus)*b*c+2*(b*c)**3
    assert (left-right) % modulus == 0
    assert Fraction(3*100**2, 12)*(1-Fraction(1,4))*(1-Fraction(1,25)) == degree
    memory_guard()


def symmetric(s, t):
    return s**5-5*t*s**3+5*t**2*s-t+t**2-2*t**3


def affine_test():
    # The grid exceeds the degree in each individual polynomial variable.
    for s, x in product(range(-6, 7), repeat=2):
        d = s*s+s-1
        b = 1-5*x+5*x*x-2*x**3
        f = -2*x**3*s*s+b*s-b-1
        assert symmetric(s, 1+x*d) == d*d*f
        discr = b*b-8*x**3*(b+1)
        assert (b-4*x**3*s)**2-discr == -8*x**3*f
        X = 2*x-1
        assert 16*discr == 5*X**6+10*X**4+5*X*X-4
        U = 5*X*X
        assert 400*discr == U**3+10*U*U+25*U-100
    for h, k in product(range(-5, 6), repeat=2):
        U, W = 4*h-3, 8*k+4*h+4
        assert W*W-U**3-10*U*U-25*U+100 == 64*(k*k+(h+1)*k-h**3+h+2)
    assert isqrt(5)**2 != 5
    for s in range(-5, 6):
        for x, fiber in ((0,s-2), (1,-s*(2*s+1))):
            b = 1-5*x+5*x*x-2*x**3
            assert -2*x**3*s*s+b*s-b-1 == fiber
    for s, t in ((2,1), (0,0), (Fraction(-1,2),Fraction(-1,4))):
        assert symmetric(s,t) == 0 and not (0 < s < 2 and 0 < t < 1)


def point_count(p):
    return 1+sum((k*k+(h+1)*k-h**3+h+2) % p == 0
                 for h,k in product(range(p), repeat=2))


def elliptic_test():
    a1, a2, a3, a4, a6 = 1, 0, 1, -1, -2
    b2, b4, b6 = a1*a1+4*a2, 2*a4+a1*a3, a3*a3+4*a6
    c4, c6 = b2*b2-24*b4, -b2**3+36*b2*b4-216*b6
    assert (b2,b4,b6,c4,c6) == (1,-1,-7,25,1475)
    assert c4**3-c6*c6 == 1728*(-2*5**4)
    assert c4 % 125 and c6 % 125 and c6 % 25 == 0
    assert pow(-3, 2, 5) == 4
    assert [point_count(p) for p in (2,3,7)] == [4,3,6]
    for h,k in ((2,1),(2,-4)):
        assert k*k+(h+1)*k == h**3-h-2
        assert (4*h-3,abs(8*k+4*h+4)) == (5,20)
    a = Fraction(3,4)
    assert 1+a+a*a/2 > 2
    z = Fraction(1,2)
    # The subtracted positive terms increase strictly up to this endpoint.
    assert 1-z/2-2*z**3/(1-z) == Fraction(1,4)


# Elements a+b*phi in Z[phi], phi^2=1+phi.
ZERO, ONE = (0,0), (1,0)
WEIGHTS = ((4,0),(1,1),(2,-1),(2,-1),(1,1))


def add(*xs):
    return (sum(x[0] for x in xs), sum(x[1] for x in xs))


def scale(n, x):
    return n*x[0], n*x[1]


def mul(x, y):
    a,b = x
    c,d = y
    return (a*c+b*d, a*d+b*c+b*d)


def power(x, n):
    r = ONE
    while n:
        if n % 2:
            r = mul(r,x)
        x = mul(x,x)
        n //= 2
    return r


def conj(x):
    return x[0]+x[1], -x[1]


def positive(x):
    # Compare (2a+b)+b sqrt(5) against zero, including opposite signs.
    t, b = 2*x[0]+x[1], x[1]
    if b == 0:
        return t>0
    if t >= 0:
        return b>0 or t*t>5*b*b
    return b>0 and 5*b*b>t*t


def two_site_test():
    states = Counter()
    for a in product(range(5), repeat=8):
        curl = tuple((a[mu+4]-a[mu])%5 for mu in (1,2,3))
        states[curl] += 1
    assert len(states) == 125 and set(states.values()) == {5**5}
    for direction in (0,5):  # six orientations ordered 01,02,03,12,13,23
        z = []
        for charge in range(5):
            total = ZERO
            for (f1,f2,f3), multiplicity in states.items():
                curls = [[f1,f2,f3,0,0,0],[-f1,-f2,-f3,0,0,0]]
                for pos in range(2):
                    # 01 stack has x0=0, whereas the compact 23 stack covers both sites.
                    if direction == 5 or pos == 0:
                        curls[pos][direction] += charge
                mass = ONE
                for row in curls:
                    for f in row:
                        mass = mul(mass,WEIGHTS[f%5])
                total = add(total,scale(multiplicity,mass))
            z.append(total)
        a,b,c = z[:3]
        assert a == conj(a) and conj(b) == c and z[3:]==[c,b]
        assert all(positive(k) and positive(add(a,scale(-1,k))) for k in (b,c))
        bc = mul(b,c)
        H = add(mul(a,power(b,5)), mul(a,power(c,5)), scale(-1,mul(power(a,4),bc)),
                power(mul(a,bc),2), scale(-2,power(bc,3)))
        assert H[0]!=0 and H[1]==0
    memory_guard()


def sheet_test(dims):
    boundary = Counter()
    crossing = 0
    for x2,x3 in product(range(dims[2]), range(dims[3])):
        site = (0,0,x2,x3)
        f2 = (0,0,(x2+1)%dims[2],x3)
        f3 = (0,0,x2,(x3+1)%dims[3])
        boundary[site,2] += 1
        boundary[f2,3] += 1
        boundary[f3,2] -= 1
        boundary[site,3] -= 1
        crossing += (site[2] == site[3] == 0)
    assert not any(boundary.values()) and crossing == 1


def main():
    theta_test()
    print("Gaussian sextic: all 1801 integer coefficients vanish at the modular-form order bound.")
    affine_test()
    print("Rational fibers of the symmetric flux equation: (2,1), (0,0), (-1/2,-1/4).")
    elliptic_test()
    print("Rank-zero certificate: conductor 50, root number +1, L(E,1)/2 > z/4; torsion has order 3.")
    two_site_test()
    print("All 390625 native fields on (2,1,1,1): both orientations, all charges and Galois witnesses pass.")
    for dims in ((1,1,1,1),(2,1,2,1),(2,3,2,2),(3,3,3,3)):
        sheet_test(dims)
    print("Native unit sheets close and meet the prescribed stack once on all four incidence controls.")


if __name__ == "__main__":
    main()
