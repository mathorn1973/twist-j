#!/usr/bin/env python3
"""P-INTEGRAL-READ-LATTICE-1. Exact: int, Fraction, Gaussian pairs. No float."""
import sys
from fractions import Fraction as Q

FAILED = []


def check(name, cond, info=""):
    if not cond:
        FAILED.append(name)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))


# Laurent polynomials in z over Q: {exponent: coefficient}
def ladd(f, g):
    h = dict(f)
    for e, c in g.items():
        h[e] = h.get(e, 0) + c
    return {e: c for e, c in h.items() if c}


def lmul(f, g):
    h = {}
    for e, c in f.items():
        for k, d in g.items():
            h[e + k] = h.get(e + k, 0) + c * d
    return {e: c for e, c in h.items() if c}


def mat(a, b):
    return [[ladd(lmul(a[i][0], b[0][j]), lmul(a[i][1], b[1][j]))
             for j in (0, 1)] for i in (0, 1)]


def const(m):
    return [[{0: Q(x)} if x else {} for x in r] for r in m]


def integral(f):
    return all(Q(c).denominator == 1 for c in f.values())


def dyadic(f):
    return all(Q(c).denominator & (Q(c).denominator - 1) == 0 for c in f.values())


def allm(test, m):
    return all(test(x) for r in m for x in r)


def tr(m):
    return ladd(m[0][0], m[1][1])


def show(f):
    return "{" + ", ".join("z^%d: %s" % (e, f[e]) for e in sorted(f)) + "}"


I2 = const([[1, 0], [0, 1]])
S = [[{1: Q(1)}, {}], [{}, {-1: Q(1)}]]


def beat(coin, luc, fib):
    """phi^n = (L_n I + F_n sqrt5 A)/2, with sqrt5 A the integer coin matrix."""
    return const([[Q(luc * (i == j) + fib * coin[i][j], 2) for j in (0, 1)]
                  for i in (0, 1)])


# A. the pair and the one-rung beat
pair = [(a, b) for a in range(1, 6) for b in range(1, 6) if a * a + b * b == 5]
check("A1 positive integer coins [[a,b],[b,-a]] with a^2+b^2=5", pair == [(1, 2), (2, 1)], str(pair))
COIN = {"beta_1": [[1, 2], [2, -1]], "beta_3": [[2, 1], [1, -2]]}
G = {k: beat(c, 1, 1) for k, c in COIN.items()}
for k in COIN:
    plus = [[ladd(G[k][i][j], I2[i][j]) for j in (0, 1)] for i in (0, 1)]
    check("A2 G^2 = G + I for " + k, mat(G[k], G[k]) == plus)

# B. the theorem: trace obstruction and witness lattice
t = {k: tr(mat(S, G[k])) for k in COIN}
check("B1 tr(S G) not integral for beta_3", not integral(t["beta_3"]), show(t["beta_3"]))
check("B2 tr(S G) integral for beta_1", integral(t["beta_1"]), show(t["beta_1"]))
g = G["beta_1"]
det = ladd(lmul(g[0][0], g[1][1]), {e: -c for e, c in lmul(g[0][1], g[1][0]).items()})
check("B3 beta_1: S and G preserve Z[z,1/z]^2, det G = -1", allm(integral, g) and allm(integral, S) and det == {0: -1})
# independent route: a stable lattice bounds the denominators of all powers
p, top = I2, []
for n in range(1, 13):
    p = mat(p, mat(S, G["beta_3"]))
    top.append(tr(p)[n].denominator)
check("B4 beta_3: denominators of tr((S G)^n) grow without bound, 2^n for n<=12", top == [2 ** n for n in range(1, 13)])

# C. every part of the declared choice is needed
check("C1 drop Z: over Z[1/2] both beats are admitted", all(allm(dyadic, G[k]) for k in COIN))
G3 = {k: beat(c, 4, 2) for k, c in COIN.items()}
check("C2 drop the single rung: at three rungs both beats are integral", all(allm(integral, G3[k]) for k in COIN))
P = const([[1, 1], [1, -1]])
PI = const([[Q(1, 2), Q(1, 2)], [Q(1, 2), Q(-1, 2)]])
cb = {k: allm(integral, mat(mat(PI, G[k]), P)) for k in COIN}
check("C3 counter-choice: the checkerboard lattice admits beta_3 and not beta_1", cb == {"beta_1": False, "beta_3": True}, str(cb))
check("C4 the shift does not preserve the checkerboard lattice", not allm(integral, mat(mat(PI, S), P)))


# D. consequence: S(-i z) U^-1 (I + i m X) U = -i S(z) [[1,m],[m,-1]], U = diag(1,-i)
def gm(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gauge(m):
    u, ui, s = [(1, 0), (0, -1)], [(1, 0), (0, 1)], [(0, -1), (0, 1)]
    d = [[(1, 0), (0, m)], [(0, m), (1, 0)]]
    left = [[gm(s[i], gm(ui[i], gm(d[i][j], u[j]))) for j in (0, 1)] for i in (0, 1)]
    c = [[1, m], [m, -1]]
    return left == [[gm((0, -1), (c[i][j], 0)) for j in (0, 1)] for i in (0, 1)]


check("D1 Dirac step is the coin [[1,m],[m,-1]] up to gauge and phase, m = 1..50", all(gauge(m) for m in range(1, 51)))
check("D2 at m = 2 that coin is beta_1", [[1, 2], [2, -1]] == COIN["beta_1"])
print("RESULT " + ("FAILED " + ", ".join(FAILED) if FAILED else "ALL PASS"))
sys.exit(1 if FAILED else 0)
