#!/usr/bin/env python3
"""break.py -- second verifier for C-J-UNIT-DISTANCE-TOWER-N (PREREG.md).

NON-CANONICAL incubation. Implements the finite audit F1-F6 and the output
certificate of section 4 of notes/C-J-UNIT-DISTANCE-TOWER-N/PREREG.md.

Representation (mandatory for break.py, PREREG section 4):

  K+ = Q(phi), phi = (1+sqrt5)/2, phi^2 = phi + 1.  An element x + y phi is
  the pair (x, y).  sigma (the restriction of sigma_2 to K+) is
  phi -> 1 - phi, i.e. (x, y) -> (x + y, -y).  N_{K+/Q}(x + y phi) =
  (x + y phi)(x + y - y phi) = x^2 + x y - y^2.

  K = K+ + K+ j, j = exp(2 pi i/5).  Derivation of the relation:
  j + j^4 = 2 cos(2 pi/5) = (sqrt5 - 1)/2 = phi - 1 and j * j^4 = 1, so j is
  a root of X^2 - (phi - 1) X + 1 over K+, i.e. j^2 = (phi - 1) j - 1.
  [K:K+] = 2 because j is not real.  Also phi = -j^2 - j^3 since
  j^2 + j^3 = 2 cos(4 pi/5) = -(1 + sqrt5)/2.

  An element a + b j (a, b in K+) is the flat 4-tuple (a0, a1, b0, b1) with
  a = a0 + a1 phi, b = b0 + b1 phi.

  O = Z[j] = Z[phi] + Z[phi] j.  Proof: phi = -j^2 - j^3 lies in Z[j], so
  Z[phi] + Z[phi] j is contained in Z[j].  Conversely it contains 1 and j and
  is closed under multiplication by j because j^2 = (phi - 1) j - 1, so it
  contains all j^k.  Explicitly, with phi j = -j^3 - j^4 = 1 + j + j^2,
       1 = (1,0,0,0), j = (0,1,0,0), phi = (0,0,-1,-1), phi j = (1,1,1,0)
  in the basis 1, j, j^2, j^3; this matrix has determinant 1, so
  {1, phi, j, phi j} is a Z-basis of O.  Hence x in K lies in O iff its four
  tower coordinates are integers.

  Conversions used (only for F1 "u0_times_11" and the F2 search box):
     a0 + a1 phi + b0 j + b1 phi j
       = (a0 + b1) + (b0 + b1) j + (b1 - a1) j^2 + (-a1) j^3,
  inverse: a1 = -c3, b1 = c2 - c3, b0 = c1 - b1, a0 = c0 - b1.

  Multiplication: (a + b j)(c + d j) = (a c - b d) + (a d + b c + (phi-1) b d) j.
  Complex conjugation c: j -> j^{-1} = j^4 = (phi - 1) - j, fixing K+:
     c(a + b j) = (a + (phi - 1) b) - b j.
  sigma_2: phi -> 1 - phi on coefficients and j -> j^2:
     sigma_2(a + b j) = sigma(a) + sigma(b) ((phi - 1) j - 1).
  sigma_3 = c o sigma_2, sigma_4 = c (both checked, sigma_4 in F1).
  Hermitian norm: (a + b j) c(a + b j) = a^2 + b^2 + (phi - 1) a b in K+.
  |sigma_1(x)|^2 is the embedding phi -> (1+sqrt5)/2 of x c(x), and
  |sigma_2(x)|^2 = sigma(x c(x)) under the same embedding (sigma_2 commutes
  with c), i.e. x c(x) under phi -> (1-sqrt5)/2.
  N_{K/Q}(x) = N_{K+/Q}(x c(x)).
  Inverse: y^{-1} = c(y) / (y c(y)), and h^{-1} = sigma(h) / N_{K+/Q}(h) in K+.

No floating point is used anywhere; all arithmetic is in int and Fraction.
"""

import json
import sys
from fractions import Fraction
from math import isqrt

CANDIDATE = "C-J-UNIT-DISTANCE-TOWER-N"

# ---------------------------------------------------------------------------
# K+ = Q(phi) arithmetic on pairs (x, y) = x + y phi
# ---------------------------------------------------------------------------

PHI = (0, 1)
PHIM1 = (-1, 1)          # phi - 1 = j + j^4


def kp_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def kp_sub(x, y):
    return (x[0] - y[0], x[1] - y[1])


def kp_mul(x, y):
    # (x0 + x1 phi)(y0 + y1 phi) = x0 y0 + x1 y1 + (x0 y1 + x1 y0 + x1 y1) phi
    return (x[0] * y[0] + x[1] * y[1],
            x[0] * y[1] + x[1] * y[0] + x[1] * y[1])


def kp_scale(c, x):
    return (c * x[0], c * x[1])


def kp_sigma(x):
    # phi -> 1 - phi
    return (x[0] + x[1], -x[1])


def kp_norm(x):
    return x[0] * x[0] + x[0] * x[1] - x[1] * x[1]


def kp_inv(x):
    n = Fraction(kp_norm(x))
    s = kp_sigma(x)
    return (Fraction(s[0]) / n, Fraction(s[1]) / n)


# ---------------------------------------------------------------------------
# K = K+ + K+ j arithmetic on flat 4-tuples (a0, a1, b0, b1)
# ---------------------------------------------------------------------------

def k_make(a, b):
    return (a[0], a[1], b[0], b[1])


def k_parts(X):
    return (X[0], X[1]), (X[2], X[3])


def k_add(X, Y):
    return tuple(X[i] + Y[i] for i in range(4))


def k_sub(X, Y):
    return tuple(X[i] - Y[i] for i in range(4))


def k_neg(X):
    return tuple(-X[i] for i in range(4))


def k_scale(c, X):
    return tuple(c * X[i] for i in range(4))


def k_mul(X, Y):
    a, b = k_parts(X)
    c, d = k_parts(Y)
    bd = kp_mul(b, d)
    first = kp_sub(kp_mul(a, c), bd)
    second = kp_add(kp_add(kp_mul(a, d), kp_mul(b, c)), kp_mul(PHIM1, bd))
    return k_make(first, second)


def k_conj(X):
    # c(a + b j) = a + b j^{-1} = (a + (phi - 1) b) - b j
    a, b = k_parts(X)
    return k_make(kp_add(a, kp_mul(PHIM1, b)), kp_scale(-1, b))


def k_sigma2(X):
    # sigma_2(a + b j) = sigma(a) + sigma(b) j^2,  j^2 = -1 + (phi - 1) j
    a, b = k_parts(X)
    sa, sb = kp_sigma(a), kp_sigma(b)
    return k_make(kp_sub(sa, sb), kp_mul(sb, PHIM1))


def k_sigma(e, X):
    # sigma_e for e in {1,2,3,4} built from the tower maps
    if e == 1:
        return X
    if e == 2:
        return k_sigma2(X)
    if e == 3:
        return k_conj(k_sigma2(X))
    if e == 4:
        return k_conj(X)
    raise ValueError(e)


def k_herm(X):
    # x c(x) = a^2 + b^2 + (phi - 1) a b  in K+
    a, b = k_parts(X)
    return kp_add(kp_add(kp_mul(a, a), kp_mul(b, b)),
                  kp_mul(PHIM1, kp_mul(a, b)))


def k_norm(X):
    return kp_norm(k_herm(X))


def k_inv(X):
    hinv = kp_inv(k_herm(X))
    a, b = k_parts(k_conj(X))
    return k_make(kp_mul(a, hinv), kp_mul(b, hinv))


def k_div(X, Y):
    return k_mul(X, k_inv(Y))


def k_is_integral(X):
    return all(Fraction(c).denominator == 1 for c in X)


def k_eq(X, Y):
    return all(Fraction(X[i]) == Fraction(Y[i]) for i in range(4))


def k_pow(X, n):
    R = ONE
    if n < 0:
        X = k_inv(X)
        n = -n
    for _ in range(n):
        R = k_mul(R, X)
    return R


ONE = (1, 0, 0, 0)
ZERO = (0, 0, 0, 0)
J = (0, 0, 1, 0)
PHI_K = (0, 1, 0, 0)


def to_basis(X):
    # a0 + a1 phi + b0 j + b1 phi j  ->  coefficients of 1, j, j^2, j^3
    a0, a1, b0, b1 = X
    return (a0 + b1, b0 + b1, b1 - a1, -a1)


def from_basis(c):
    c0, c1, c2, c3 = c
    a1 = -c3
    b1 = c2 - c3
    b0 = c1 - b1
    a0 = c0 - b1
    return (a0, a1, b0, b1)


def sigma_via_basis(e, X):
    # Independent route for sigma_e: j^i -> j^(e i mod 5) in the power basis,
    # then the Phi_5 reduction j^4 = -1 - j - j^2 - j^3.
    c = to_basis(X)
    poly = [0, 0, 0, 0, 0]
    for i in range(4):
        poly[(e * i) % 5] += c[i]
    e4 = poly[4]
    return from_basis(tuple(poly[i] - e4 for i in range(4)))


# ---------------------------------------------------------------------------
# Integer helpers in Z[phi]
# ---------------------------------------------------------------------------

def herm_int(a0, a1, b0, b1):
    """Hermitian norm of (a0 + a1 phi) + (b0 + b1 phi) j as (x, y) = x + y phi.

    a^2 = (a0^2 + a1^2) + (2 a0 a1 + a1^2) phi, same for b;
    a b = u + v phi with u = a0 b0 + a1 b1, v = a0 b1 + a1 b0 + a1 b1;
    (phi - 1)(u + v phi) = (v - u) + u phi.
    """
    u = a0 * b0 + a1 * b1
    v = a0 * b1 + a1 * b0 + a1 * b1
    x = a0 * a0 + a1 * a1 + b0 * b0 + b1 * b1 + v - u
    y = 2 * a0 * a1 + a1 * a1 + 2 * b0 * b1 + b1 * b1 + u
    return x, y


def zphi_sqrt(x, y):
    """Return (m, n) with (m + n phi)^2 = x + y phi, or None.

    For s = m + n phi: s^2 = (m^2 + n^2) + (2 m n + n^2) phi, Tr(s) = 2m + n,
    N(s) = m^2 + m n - n^2, Tr(s)^2 = Tr(s^2) + 2 N(s) and
    5 n^2 = (s - sigma(s))^2 = Tr(s)^2 - 4 N(s).  If a root s exists then
    N(s)^2 = N(x + y phi), so N(s) = +-isqrt(N); then |Tr(s)| and |n| follow,
    and all sign choices are tried and verified by squaring.  Complete.
    """
    nd = x * x + x * y - y * y
    if nd < 0:
        return None
    r = isqrt(nd)
    if r * r != nd:
        return None
    tr = 2 * x + y
    for ns in (r, -r):
        t2 = tr + 2 * ns
        if t2 < 0:
            continue
        t = isqrt(t2)
        if t * t != t2:
            continue
        q = t2 - 4 * ns
        if q < 0 or q % 5:
            continue
        n2 = q // 5
        n = isqrt(n2)
        if n * n != n2:
            continue
        for tt in (t, -t):
            for nn in (n, -n):
                if (tt - nn) % 2:
                    continue
                m = (tt - nn) // 2
                if m * m + nn * nn == x and 2 * m * nn + nn * nn == y:
                    return (m, nn)
    return None


def frac_floor(q):
    q = Fraction(q)
    return q.numerator // q.denominator


def frac_ceil(q):
    q = Fraction(q)
    return -((-q.numerator) // q.denominator)


def zphi_box(rho):
    """All b = m + n phi in Z[phi] with |tau1(b)| <= 106 rho/100 and
    |tau2(b)| <= 171 rho/100 (a superset; returned as (m, n) pairs).

    Justification of use.  For t real, |t| < 2, the binary form
    Q_t(a, b) = a^2 + t a b + b^2 = (a + t b/2)^2 + (1 - t^2/4) b^2, so
    Q_t(a, b) <= rho^2 implies b^2 <= 4 rho^2/(4 - t^2), and by symmetry the
    same for a.  The Hermitian norm a^2 + b^2 + (phi-1) a b has, under the two
    real embeddings tau1: phi -> (1+sqrt5)/2 and tau2: phi -> (1-sqrt5)/2,
    t1 = (sqrt5 - 1)/2 (t1^2 = (3 - sqrt5)/2, 4 - t1^2 = (5 + sqrt5)/2) and
    t2 = -(1 + sqrt5)/2 (t2^2 = (3 + sqrt5)/2, 4 - t2^2 = (5 - sqrt5)/2).
    Hence |tau1(b)|^2 <= 8 rho^2/(5 + sqrt5) <= 8 rho^2/(36/5) < (106/100)^2
    rho^2 using sqrt5 >= 11/5, and |tau2(b)|^2 <= 8 rho^2/(5 - sqrt5)
    <= 8 rho^2/(69/25) < (171/100)^2 rho^2 using sqrt5 <= 56/25
    (8/7.2 = 1.111.. < 1.1236; 8/2.76 = 2.8985.. < 2.9241).  Identical bounds
    hold for a.  With b = m + n phi: tau1(b) - tau2(b) = n sqrt5 and
    tau1(b) + tau2(b) = 2m + n, so |2m + n| <= 277 rho/100 and
    |n| <= (277 rho/100)/sqrt5 <= (277 rho/100)(5/11).
    Size: about (2 * 1.26 rho + 1)(2.77 rho + 1) ~ 7 rho^2 elements.
    """
    rho = Fraction(rho)
    smax = frac_floor(rho * 277 / 100)
    nmax = frac_floor(rho * 277 * 5 / 1100)
    out = []
    for n in range(-nmax, nmax + 1):
        for s in range(-smax, smax + 1):
            if (s - n) % 2:
                continue
            out.append(((s - n) // 2, n))
    return out


# ---------------------------------------------------------------------------
# Small number theory helpers
# ---------------------------------------------------------------------------

def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def factor(n):
    out = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def is_square_int(n):
    return n >= 0 and isqrt(n) ** 2 == n


# ---------------------------------------------------------------------------
# F1
# ---------------------------------------------------------------------------

def f1(failures):
    j = J
    j2 = k_mul(j, j)
    j3 = k_mul(j2, j)
    j4 = k_mul(j3, j)
    # Phi_5 reduction in the tower: 1 + j + j^2 + j^3 + j^4 = 0
    phi5_ok = k_eq(k_add(k_add(k_add(k_add(ONE, j), j2), j3), j4), ZERO)
    # phi = -j^2 - j^3 computed in the tower, and phi^2 = phi + 1
    e = k_neg(k_add(j2, j3))
    phi_square = (phi5_ok and k_eq(e, PHI_K)
                  and k_eq(k_mul(e, e), k_add(e, ONE)))
    # (2 phi - 1)^2 = 5
    s5 = k_sub(k_scale(2, PHI_K), ONE)
    sqrt5_square = k_eq(k_mul(s5, s5), (5, 0, 0, 0))
    # c = sigma_4: c(j) = j^4 in the tower, c fixes K+, c is an involution,
    # and c agrees with j -> j^4 computed in the power basis on a Z-basis.
    basis = [ONE, PHI_K, J, k_mul(PHI_K, J)]
    conj_ok = k_eq(k_conj(j), j4) and k_eq(k_conj(PHI_K), PHI_K)
    for x in basis:
        conj_ok = conj_ok and k_eq(k_conj(k_conj(x)), x)
        conj_ok = conj_ok and k_eq(k_conj(x), sigma_via_basis(4, x))
    # u0 = (2 + j)/(2 + j^4)
    two_j = k_add(k_scale(2, ONE), j)
    n2j = k_norm(two_j)
    u0 = k_div(two_j, k_add(k_scale(2, ONE), j4))
    u0_norm_one = k_eq(k_mul(u0, k_conj(u0)), ONE)
    u0_integral = k_is_integral(u0)
    t11 = k_scale(11, u0)
    t11_int = k_is_integral(t11)
    vec = [frac_floor(c) for c in to_basis(t11)]
    out = {
        "N_2_plus_j": int(n2j),
        "conj_is_sigma4": bool(conj_ok),
        "phi_square": bool(phi_square),
        "sqrt5_square": bool(sqrt5_square),
        "u0_norm_one": bool(u0_norm_one),
        "u0_integral": bool(u0_integral),
        "u0_times_11": vec,
    }
    if out["N_2_plus_j"] != 11:
        failures.append("F1:N_2_plus_j")
    for key in ("conj_is_sigma4", "phi_square", "sqrt5_square",
                "u0_norm_one"):
        if not out[key]:
            failures.append("F1:" + key)
    if out["u0_integral"]:
        failures.append("F1:u0_integral")
    if (not t11_int) or vec != [12, 10, 3, 6]:
        failures.append("F1:u0_times_11")
    return out


# ---------------------------------------------------------------------------
# F2
# ---------------------------------------------------------------------------

def find_pi(p, box=10):
    """First (lexicographic, c0 outermost, each from -box to box) coefficient
    vector in the basis 1, j, j^2, j^3 with N(pi) = p.  Cost: at most
    (2 box + 1)^4 = 194481 integer norm evaluations per prime."""
    rng = range(-box, box + 1)
    for c0 in rng:
        for c1 in rng:
            for c2 in rng:
                for c3 in rng:
                    a1 = -c3
                    b1 = c2 - c3
                    b0 = c1 - b1
                    a0 = c0 - b1
                    x, y = herm_int(a0, a1, b0, b1)
                    if x * x + x * y - y * y == p:
                        return (a0, a1, b0, b1)
    return None


def split_prime_data(p, box=10):
    pi = find_pi(p, box)
    if pi is None:
        return None, None
    four = True
    for a in (1, 2, 3, 4):
        for b in (1, 2, 3, 4):
            if a != b and k_is_integral(k_div(k_sigma(a, pi),
                                              k_sigma(b, pi))):
                four = False
    beta = k_div(pi, k_conj(pi))
    gamma = k_sigma2(beta)
    rec = {
        "four_distinct_primes": four,
        "beta_norm_one": k_eq(k_mul(beta, k_conj(beta)), ONE),
        "p_beta_integral": k_is_integral(k_scale(p, beta)),
        "beta_integral": k_is_integral(beta),
    }
    return rec, (beta, gamma)


def f2(failures, primes):
    out = []
    bg = {}
    for p in primes:
        rec, pair = split_prime_data(p)
        if rec is None:
            out.append({"p": p, "found": False,
                        "four_distinct_primes": None,
                        "beta_norm_one": None, "p_beta_integral": None,
                        "beta_integral": None})
            failures.append("F2:p=%d:found" % p)
            continue
        bg[p] = pair
        row = {"p": p, "found": True}
        row.update({k: bool(v) for k, v in rec.items()})
        out.append(row)
        for key in ("four_distinct_primes", "beta_norm_one",
                    "p_beta_integral"):
            if not row[key]:
                failures.append("F2:p=%d:%s" % (p, key))
        if row["beta_integral"]:
            failures.append("F2:p=%d:beta_integral" % p)
    return out, bg


# ---------------------------------------------------------------------------
# F3
# ---------------------------------------------------------------------------

def enumerate_UD(D):
    """Complete enumeration of D * U_D = {A in O : A c(A) = D^2}.

    u in U_D iff A = D u in O and |sigma_1(u)| = 1 iff A c(A) = D^2 (A c(A)
    lies in K+, which embeds injectively into R by tau1).  Write A = a + b j,
    a, b in Z[phi]: a^2 + b^2 + (phi-1) a b = D^2.  Both real embeddings of
    the left side equal D^2, so by zphi_box(D) b lies in the box.  For fixed b
    the equation is a^2 + (phi-1) b a + (b^2 - D^2) = 0 with discriminant
    Delta = (phi-1)^2 b^2 - 4 b^2 + 4 D^2 = 4 D^2 - (2 + phi) b^2
    ((phi-1)^2 = 2 - phi), so a = (-(phi-1) b +- sqrt(Delta))/2 with
    sqrt(Delta) in Z[phi] (Z[phi] is integrally closed).  Every root is found.
    Returns the set of int tuples (a0, a1, b0, b1).
    Cost: |box(D)| ~ 7 D^2 square-root tests.
    """
    D2 = D * D
    out = set()
    for (m, n) in zphi_box(D):
        u = m * m + n * n
        v = 2 * m * n + n * n
        # (2 + phi)(u + v phi) = (2u + v) + (u + 3v) phi
        dx = 4 * D2 - (2 * u + v)
        dy = -(u + 3 * v)
        s = zphi_sqrt(dx, dy)
        if s is None:
            continue
        # w = -(phi - 1) b = (1 - phi)(m + n phi) = (m - n) - m phi
        w0, w1 = m - n, -m
        for sg in (1, -1):
            t0 = w0 + sg * s[0]
            t1 = w1 + sg * s[1]
            if t0 % 2 or t1 % 2:
                continue
            a0, a1 = t0 // 2, t1 // 2
            if herm_int(a0, a1, m, n) == (D2, 0):
                out.add((a0, a1, m, n))
    return out


def roots_of_unity():
    out = []
    x = ONE
    for _ in range(5):
        out.append(x)
        out.append(k_neg(x))
        x = k_mul(x, J)
    return out


def structural_set(D, bg):
    """D * { zeta prod beta_p^a gamma_p^b } as int tuples, or None if some
    needed beta_p is unavailable or an element is not in D^{-1} O."""
    fac = factor(D)
    elems = roots_of_unity()
    for p in sorted(fac):
        if p % 5 != 1:
            continue
        if p not in bg:
            return None
        v = fac[p]
        beta, gamma = bg[p]
        facs = []
        for a in range(-v, v + 1):
            ba = k_pow(beta, a)
            for b in range(-v, v + 1):
                facs.append(k_mul(ba, k_pow(gamma, b)))
        elems = [k_mul(x, f) for x in elems for f in facs]
    out = set()
    for x in elems:
        y = k_scale(D, x)
        if not k_is_integral(y):
            return None
        out.add(tuple(int(Fraction(c)) for c in y))
    return out


def predicted_count(D):
    pred = 10
    for p, v in factor(D).items():
        if p % 5 == 1:
            pred *= (2 * v + 1) ** 2
    return pred


def f3(failures, Ds, bg):
    out = []
    sets = {}
    for D in Ds:
        U = enumerate_UD(D)
        sets[D] = U
        S = structural_set(D, bg)
        pred = predicted_count(D)
        row = {"D": D, "count": len(U), "predicted": pred,
               "matches_structure": (S is not None and S == U)}
        out.append(row)
        if row["count"] != pred:
            failures.append("F3:D=%d:count" % D)
        if not row["matches_structure"]:
            failures.append("F3:D=%d:matches_structure" % D)
    return out, sets


# ---------------------------------------------------------------------------
# F4
# ---------------------------------------------------------------------------

def window(R, D):
    """W(R, D) scaled by D: all A in O with |sigma_1(A)|, |sigma_2(A)| <= R D.

    With rho = R D, |sigma_1(A)|^2 = tau1(A c(A)) and
    |sigma_2(A)|^2 = tau2(A c(A)) (see module docstring); both <= rho^2
    imply by zphi_box(rho) that a and b lie in the box.  Each pair (a, b) of
    box elements is tested exactly: for A c(A) = x + y phi and rho^2 = P/Q,
    tau1 <= rho^2 iff alpha - beta sqrt5 >= 0 and tau2 <= rho^2 iff
    alpha + beta sqrt5 >= 0, where alpha = 2P - Q(2x + y), beta = Q y;
    both together iff alpha >= 0 and alpha^2 >= 5 beta^2.
    Cost: |box(rho)|^2 ~ 49 rho^4 tests (rho = 11: about 7 * 10^5).
    """
    rho = Fraction(R) * D
    r2 = rho * rho
    P, Q = r2.numerator, r2.denominator
    box = zphi_box(rho)
    out = set()
    for (b0, b1) in box:
        for (a0, a1) in box:
            x, y = herm_int(a0, a1, b0, b1)
            alpha = 2 * P - Q * (2 * x + y)
            if alpha < 0:
                continue
            beta = Q * y
            if alpha * alpha >= 5 * beta * beta:
                out.add((a0, a1, b0, b1))
    return out


def f4(failures, cases, UD_sets):
    out = []
    for (R, Rs, D, direct) in cases:
        W = window(R, D)
        U = sorted(UD_sets[D])
        Wl = sorted(W)
        pairs = 0
        maxdeg = 0
        # Cost: |W| * |U_D| set lookups.
        for x in Wl:
            deg = 0
            for u in U:
                y = (x[0] + u[0], x[1] + u[1], x[2] + u[2], x[3] + u[3])
                if y in W:
                    deg += 1
                    if y > x:
                        pairs += 1
            if deg > maxdeg:
                maxdeg = deg
        # Each unordered pair {x, y} with y - x in U_D is counted once (from
        # its smaller element in tuple order), because U_D = -U_D: both
        # D u in O and |sigma_1(u)| = 1 are invariant under u -> -u.
        row = {"R": Rs, "D": D, "points": len(W), "unit_pairs": pairs,
               "max_degree": maxdeg, "U_D": len(U),
               "degree_bound_holds": maxdeg <= len(U),
               "all_pairs_count": None, "all_pairs_agree": None,
               "lower_bound": None, "lower_bound_holds": None}
        if direct:
            # Cost: |W|(|W|-1)/2 exact tests of (x-y) c(x-y) = 1, i.e.
            # (A-B) c(A-B) = D^2.
            D2 = D * D
            cnt = 0
            n = len(Wl)
            for i in range(n):
                a0, a1, b0, b1 = Wl[i]
                for k in range(i + 1, n):
                    z = Wl[k]
                    if herm_int(a0 - z[0], a1 - z[1], b0 - z[2],
                                b1 - z[3]) == (D2, 0):
                        cnt += 1
            row["all_pairs_count"] = cnt
            row["all_pairs_agree"] = (cnt == pairs)
        Rf = Fraction(R)
        if Rf.denominator == 1 and Rf >= 4:
            lb = (2 * frac_floor(Rf * D / 4) + 1) ** 4
            row["lower_bound"] = lb
            row["lower_bound_holds"] = len(W) >= lb
        out.append(row)
        tag = "F4:R=%s,D=%d:" % (Rs, D)
        if not row["degree_bound_holds"]:
            failures.append(tag + "degree_bound_holds")
        if row["all_pairs_agree"] is False:
            failures.append(tag + "all_pairs_agree")
        if row["lower_bound_holds"] is False:
            failures.append(tag + "lower_bound_holds")
    return out


# ---------------------------------------------------------------------------
# F5
# ---------------------------------------------------------------------------

def f2_rank(vectors):
    rows = [v for v in vectors]
    rank = 0
    basis = []
    for v in rows:
        for b in basis:
            if v ^ b < v:
                v ^= b
        if v:
            basis.append(v)
            basis.sort(reverse=True)
            rank += 1
    return rank


def sq_class_vector(n, primes):
    # bit 0: sign; bit i+1: parity of the exponent of primes[i]
    v = 1 if n < 0 else 0
    m = abs(n)
    for i, q in enumerate(primes):
        e = 0
        while m % q == 0:
            m //= q
            e += 1
        if e % 2:
            v |= 1 << (i + 1)
    if m != 1:
        raise ValueError(n)
    return v


def f5(failures):
    T = [3, 5, 7, 11, 13, 17]
    qstar = [q if ((q - 1) // 2) % 2 == 0 else -q for q in T]
    prods = []
    for mask in range(64):
        p = 1
        for i in range(6):
            if mask >> i & 1:
                p *= qstar[i]
        prods.append(p)
    pos = [p for p in prods if p > 0]
    rank = f2_rank([sq_class_vector(p, T) for p in pos])
    gens = [5, 13, 17, 21, 33]
    indep = True
    for mask in range(1, 32):
        g = 1
        for i in range(5):
            if mask >> i & 1:
                g *= gens[i]
        if is_square_int(g):
            indep = False
    spanned = indep
    for p in pos:
        ok = False
        for mask in range(32):
            g = 1
            for i in range(5):
                if mask >> i & 1:
                    g *= gens[i]
            if is_square_int(p * g):
                ok = True
        if not ok:
            spanned = False
    euler = {}
    for d in gens:
        e = pow(d, 50, 101)
        euler[str(d)] = -1 if e == 100 else e
    r_prime = 1
    for q in T:
        r_prime *= q
    out = {
        "positive_products": len(pos),
        "rank": rank,
        "spanned_by_5_13_17_21_33": spanned,
        "generators_1_mod_4": all(g % 4 == 1 for g in gens),
        "euler_101": euler,
        "p101_prime": is_prime(101),
        "p101_mod_5": 101 % 5,
        "p101_mod_4": 101 % 4,
        "r_prime": r_prime,
        "r": 2 * r_prime,
        "T_odd": all(q % 2 == 1 for q in T),
        "five_in_T": 5 in T,
    }
    if out["positive_products"] != 32:
        failures.append("F5:positive_products")
    if out["rank"] != 5:
        failures.append("F5:rank")
    for key in ("spanned_by_5_13_17_21_33", "generators_1_mod_4",
                "p101_prime", "T_odd", "five_in_T"):
        if not out[key]:
            failures.append("F5:" + key)
    if any(v != 1 for v in euler.values()):
        failures.append("F5:euler_101")
    if out["p101_mod_5"] != 1:
        failures.append("F5:p101_mod_5")
    if out["p101_mod_4"] != 1:
        failures.append("F5:p101_mod_4")
    if out["r_prime"] != 255255:
        failures.append("F5:r_prime")
    if out["r"] != 510510:
        failures.append("F5:r")
    return out


# ---------------------------------------------------------------------------
# F6: rigorous enclosures of pi and logarithms
# ---------------------------------------------------------------------------

GRID = 10 ** 100


def outward(lo, hi):
    lo = Fraction(lo)
    hi = Fraction(hi)
    return (Fraction(frac_floor(lo * GRID), GRID),
            Fraction(frac_ceil(hi * GRID), GRID))


def pi_enclosure(K=80):
    """BBP: pi = sum_k 16^-k (4/(8k+1) - 2/(8k+4) - 1/(8k+5) - 1/(8k+6)).
    Each term is positive (2/(8k+4) + 1/(8k+5) + 1/(8k+6) <= 4/(8k+4)
    < 4/(8k+1)) and at most 4 * 16^-k, so the partial sum S_K satisfies
    S_K < pi <= S_K + 4 * 16^-K * 16/15 = S_K + (64/15) 16^-K.
    K = 80 gives width below 3 * 10^-96."""
    S = Fraction(0)
    for k in range(K):
        t = (Fraction(4, 8 * k + 1) - Fraction(2, 8 * k + 4)
             - Fraction(1, 8 * k + 5) - Fraction(1, 8 * k + 6))
        S += t / (16 ** k)
    tail = Fraction(64, 15) / (16 ** K)
    return outward(S, S + tail)


def atanh_enclosure(y):
    """atanh(y) = sum_n y^(2n+1)/(2n+1) for rational 0 < y < 1; positive
    terms, tail after N terms <= y^(2N+1) / ((2N+1)(1 - y^2)).  N is chosen
    so that y^(2N+1) < 10^-110."""
    y = Fraction(y)
    y2 = y * y
    S = Fraction(0)
    pw = y
    n = 0
    eps = Fraction(1, 10 ** 110)
    while pw >= eps:
        S += pw / (2 * n + 1)
        pw *= y2
        n += 1
    tail = pw / ((2 * n + 1) * (1 - y2))
    return outward(S, S + tail)


def iv_lin(terms):
    """Interval of sum c_i * I_i for rational c_i and intervals I_i."""
    lo = Fraction(0)
    hi = Fraction(0)
    for c, (a, b) in terms:
        if c >= 0:
            lo += c * a
            hi += c * b
        else:
            lo += c * b
            hi += c * a
    return (lo, hi)


def log_enclosures():
    """log(4/3) = 2 atanh(1/7), log(9/8) = 2 atanh(1/17),
    log(81/80) = 2 atanh(1/161), log(101/100) = 2 atanh(1/201).
    With A = log(4/3), B = log(9/8), C = log(81/80):
    log 2 = B + 2A, log 3 = 2B + 3A, log 5 = 4B + 4A - C.
    log 36 = 2 log 2 + 2 log 3 = 10A + 6B,
    log 101 = 2 (log 2 + log 5) + log(101/100) = 12A + 10B - 2C + E."""
    A = atanh_enclosure(Fraction(1, 7))
    B = atanh_enclosure(Fraction(1, 17))
    C = atanh_enclosure(Fraction(1, 161))
    E = atanh_enclosure(Fraction(1, 201))
    # each log is twice the atanh
    L2 = iv_lin([(2, B), (4, A)])
    L3 = iv_lin([(4, B), (6, A)])
    L5 = iv_lin([(8, B), (8, A), (-2, C)])
    L36 = iv_lin([(20, A), (12, B)])
    L101 = iv_lin([(24, A), (20, B), (-4, C), (2, E)])
    return {"2": L2, "3": L3, "5": L5, "36": L36, "101": L101}


def log_prime_enclosure(p, logs):
    if p == 101:
        return logs["101"]
    # generic route: p = 2^e z with 1 <= z < 2,
    # log p = e log 2 + 2 atanh((z - 1)/(z + 1))
    e = 0
    while 2 ** (e + 1) <= p:
        e += 1
    z = Fraction(p, 2 ** e)
    if z == 1:
        return iv_lin([(e, logs["2"])])
    return iv_lin([(e, logs["2"]), (2, atanh_enclosure((z - 1) / (z + 1)))])


def fmt3(v):
    """d.dde-NN: v = m 10^e with 1 <= m < 10, m rounded half-up to two
    decimals on the exact rational."""
    v = Fraction(v)
    if v <= 0:
        return None
    e = len(str(v.numerator)) - len(str(v.denominator))
    while v < Fraction(10) ** e:
        e -= 1
    while v >= Fraction(10) ** (e + 1):
        e += 1
    m = v / Fraction(10) ** e
    r = frac_floor(m * 100 + Fraction(1, 2))
    if r >= 1000:
        r //= 10
        e += 1
    sign = "-" if e < 0 else "+"
    return "%d.%02de%s%02d" % (r // 100, r % 100, sign, abs(e))


def certified_str(lo, hi):
    a = fmt3(lo)
    b = fmt3(hi)
    if a is None or b is None or a != b:
        return "UNCERTIFIED"
    return a


def f6_entry(r, p, pi_iv, logs):
    pi_lo, pi_hi = pi_iv
    M = 18 * r ** 3
    # y = M / pi lies strictly inside (M/pi_hi, M/pi_lo) (pi irrational);
    # floor(y) is certified if M/pi_lo <= floor(M/pi_hi) + 1.  Since y is
    # not an integer, k = ceil(y) - 1 = floor(y).
    ylo = Fraction(M) / pi_hi
    yhi = Fraction(M) / pi_lo
    n = frac_floor(ylo)
    if yhi > n + 1:
        return {"r": r, "p": p, "k": None, "E_disp": "UNCERTIFIED",
                "E_lemma": "UNCERTIFIED"}
    k = n
    # log((k+1) pi / M) = log(1 + x), x in [x_lo, x_hi];
    # for x > 0: x - x^2/2 <= log(1 + x) <= x.
    x_lo = (k + 1) * pi_lo / M - 1
    x_hi = (k + 1) * pi_hi / M - 1
    if x_lo <= 0:
        num = None
    else:
        num = (x_lo - x_lo * x_lo / 2, x_hi)
    L36 = logs["36"]
    Lp = log_prime_enclosure(p, logs)
    res = {"r": r, "p": p, "k": k}
    for key, mult in (("E_disp", k + 1), ("E_lemma", k)):
        den = iv_lin([(1, L36), (4 * mult, Lp)])
        if num is None or den[0] <= 0:
            res[key] = "UNCERTIFIED"
        else:
            res[key] = certified_str(num[0] / den[1], num[1] / den[0])
    return res


def f6(failures, rs, p):
    pi_iv = pi_enclosure()
    logs = log_enclosures()
    out = []
    for r in rs:
        row = f6_entry(r, p, pi_iv, logs)
        out.append(row)
        tag = "F6:r=%d:" % r
        if row["k"] is None:
            failures.append(tag + "k")
        for key in ("E_disp", "E_lemma"):
            if row[key] == "UNCERTIFIED":
                failures.append(tag + key)
        if r == 510510 and row["E_disp"] != "6.24e-38":
            if (tag + "E_disp") not in failures:
                failures.append(tag + "E_disp")
    return out


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    failures = []
    F1 = f1(failures)
    primes = [p for p in range(2, 200) if p % 5 == 1 and is_prime(p)]
    F2, bg = f2(failures, primes)
    Ds = list(range(1, 41)) + [55, 121]
    F3, sets = f3(failures, Ds, bg)
    cases = [(Fraction(4), "4", 1, True), (Fraction(8), "8", 1, False),
             (Fraction(1, 2), "1/2", 11, True), (Fraction(1), "1", 11, False)]
    F4 = f4(failures, cases, sets)
    F5 = f5(failures)
    F6 = f6(failures, [510510, 255255], 101)
    obj = {"candidate": CANDIDATE, "F1": F1, "F2": F2, "F3": F3, "F4": F4,
           "F5": F5, "F6": F6, "failures": sorted(failures)}
    sys.stdout.write(json.dumps(obj, sort_keys=True, indent=1,
                                ensure_ascii=True) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
