#!/usr/bin/env python3
"""C-J-UNIT-DISTANCE-TOWER-N: exact finite audit F1-F6 (verify.py).

Contract: notes/C-J-UNIT-DISTANCE-TOWER-N/PREREG.md, sections 3 and 4.

Representation (PREREG section 4): an element of K = Q(j), j = exp(2 pi i/5),
is a coefficient vector [x0, x1, x2, x3] in the basis 1, j, j^2, j^3 (integers
for O = Z[j], Fractions otherwise).  Products are polynomial products reduced
modulo Phi_5, i.e. j^5 = 1 and j^4 = -(1 + j + j^2 + j^3).  The embedding
sigma_a (j -> j^a) acts by the exponent permutation m -> a*m mod 5 followed by
the same reduction; complex conjugation is c = sigma_4.  Elements of
K+ = Q(phi), phi = -j^2 - j^3, are pairs (s, t) meaning s + t*phi, with
sigma_2(phi) = 1 - phi.  Enumerations run over coefficient boxes whose bounds
are justified below.

Standard library only; exact integers and fractions.Fraction; no floating
point.  Output: exactly one JSON document on stdout.
"""

import json
import sys
from fractions import Fraction
from math import isqrt

CANDIDATE = "C-J-UNIT-DISTANCE-TOWER-N"

# --------------------------------------------------------------------------
# Arithmetic in K = Q(j) on coefficient vectors.
# --------------------------------------------------------------------------


def reduce5(c5):
    """Reduce a length-5 vector (coefficients of 1, j, ..., j^4) to the basis
    1, j, j^2, j^3 using j^4 = -(1 + j + j^2 + j^3)."""
    t = c5[4]
    return [c5[0] - t, c5[1] - t, c5[2] - t, c5[3] - t]


def add(x, y):
    return [x[0] + y[0], x[1] + y[1], x[2] + y[2], x[3] + y[3]]


def sub(x, y):
    return [x[0] - y[0], x[1] - y[1], x[2] - y[2], x[3] - y[3]]


def scal(q, x):
    return [q * x[0], q * x[1], q * x[2], q * x[3]]


def mul(x, y):
    """Polynomial product, folded with j^5 = 1, then reduced with Phi_5."""
    c5 = [0, 0, 0, 0, 0]
    for m in range(4):
        xm = x[m]
        if xm == 0:
            continue
        for n in range(4):
            c5[(m + n) % 5] += xm * y[n]
    return reduce5(c5)


def sigma(a, x):
    """Embedding/automorphism sigma_a: j -> j^a (a in 1..4)."""
    c5 = [0, 0, 0, 0, 0]
    for m in range(4):
        c5[(a * m) % 5] += x[m]
    return reduce5(c5)


def conj(x):
    return sigma(4, x)


ONE = [1, 0, 0, 0]
ZERO = [0, 0, 0, 0]
J = [0, 1, 0, 0]
PHI = [0, 0, -1, -1]          # phi = -j^2 - j^3
SQRT5 = sub(scal(2, PHI), ONE)  # 2 phi - 1


def jpow(k):
    """j^k for any integer k, as a reduced vector."""
    c5 = [0, 0, 0, 0, 0]
    c5[k % 5] = 1
    return reduce5(c5)


def is_rational(x):
    return x[1] == 0 and x[2] == 0 and x[3] == 0


def norm(x):
    """N(x) = product of the four conjugates sigma_1..sigma_4 (a rational)."""
    p = mul(mul(sigma(1, x), sigma(2, x)), mul(sigma(3, x), sigma(4, x)))
    if not is_rational(p):
        raise ArithmeticError("norm not rational")
    return p[0]


def inverse(x):
    """x^(-1) = sigma_2(x) sigma_3(x) sigma_4(x) / N(x)."""
    n = Fraction(norm(x))
    if n == 0:
        raise ZeroDivisionError("inverse of zero")
    p = mul(mul(sigma(2, x), sigma(3, x)), sigma(4, x))
    return [Fraction(c) / n for c in p]


def div(x, y):
    return mul(x, inverse(y))


def power(x, e):
    if e < 0:
        x = inverse(x)
        e = -e
    r = [Fraction(1), Fraction(0), Fraction(0), Fraction(0)]
    for _ in range(e):
        r = mul(r, x)
    return r


def is_integral(x):
    """Membership in O = Z[j]: all basis coefficients are integers."""
    return all(Fraction(c).denominator == 1 for c in x)


def as_int_vec(x):
    return [int(Fraction(c)) for c in x]


def eq(x, y):
    return all(Fraction(a) == Fraction(b) for a, b in zip(x, y))


def to_kplus(x):
    """Write an element of K+ as (s, t) = s + t*phi; None if x not in K+.

    K+ is spanned by 1 and phi = -j^2 - j^3 inside the basis; an element
    s + t phi has vector [s, 0, -t, -t]."""
    if x[1] != 0 or x[2] != x[3]:
        return None
    return (x[0], -x[2])


# Fast exact |sigma_1(x)|^2 for integer vectors x = [a, b, c, d].
# x c(x) = sum_{m,n} x_m x_n j^(m-n) = e0 + e1 (j + j^4) + e2 (j^2 + j^3),
# where e_k = sum_n x_{n+k} x_n (indices mod 5, x_4 = 0):
#   e0 = a^2 + b^2 + c^2 + d^2,  e1 = ab + bc + cd,  e2 = ac + bd + ad.
# With j^2 + j^3 = -phi and j + j^4 = -1 - (j^2 + j^3) = phi - 1:
#   x c(x) = (e0 - e1) + (e1 - e2) phi = s + t phi  (an element of K+).
# Then |sigma_1(x)|^2 = sigma_1(s + t phi) = s + t phi, and
#      |sigma_2(x)|^2 = sigma_2(s + t phi) = s + t (1 - phi),
# and N(x) = (s + t phi)(s + t - t phi) = s^2 + s t - t^2 (phi^2 = phi + 1).
# The unit tests compare this with the generic mul/conj path.


def st_of(a, b, c, d):
    e0 = a * a + b * b + c * c + d * d
    e1 = a * b + b * c + c * d
    e2 = a * c + b * d + a * d
    return e0 - e1, e1 - e2


def fast_norm(a, b, c, d):
    s, t = st_of(a, b, c, d)
    return s * s + s * t - t * t


# --------------------------------------------------------------------------
# Coefficient bounds (justification for every complete enumeration).
#
# Tr = Tr_{K/Q}; Tr(j^e) = 4 if 5 | e, else -1.  For x = sum_{m=0}^{3} x_m j^m
# and k in {0,1,2,3}:
#   Tr(x j^(-k)) = sum_m x_m Tr(j^(m-k)) = 4 x_k - sum_{m != k} x_m = 5 x_k - S,
#     S = x_0 + x_1 + x_2 + x_3  (m - k is in -3..3, divisible by 5 only if m=k),
#   Tr(x j)      = sum_m x_m Tr(j^(m+1)) = -S       (m + 1 in 1..4).
# Hence 5 x_k = Tr(x j^(-k)) - Tr(x j).  Each trace is a sum of the four
# conjugates sigma_a(.) and |sigma_a(j^e)| = 1, so if |sigma_a(x)| <= R for all
# a then |Tr(x j^e)| <= 4R and |x_k| <= 8R/5.
#
# U_D: u c(u) = 1 gives, after applying sigma_a (which commutes with c because
# Gal(K/Q) is abelian), |sigma_a(u)| = 1 for all a.  For A = D u in O:
# |sigma_a(A)| = D, so |A_k| <= floor(8D/5).
# W(R,D): |sigma_1(x)|, |sigma_2(x)| <= R and |sigma_4| = |sigma_1|,
# |sigma_3| = |sigma_2| (sigma_4 = c sigma_1, sigma_3 = c sigma_2), so for
# A = D x: |A_k| <= floor(8 R D / 5).
#
# Additional exact pruning (still complete): the trace form
#   Q(A) = Tr(A c(A)) = sum_a |sigma_a(A)|^2 = sum_{m,n} A_m A_n Tr(j^(m-n))
#        = 5 (A0^2 + A1^2 + A2^2 + A3^2) - (A0 + A1 + A2 + A3)^2.
# For U_D, Q(A) = 4 D^2; for W(R,D), Q(A) <= 4 (R D)^2.  With
# S3 = A0 + A1 + A2, q3 = A0^2 + A1^2 + A2^2:
#   Q = 4 A3^2 - 2 S3 A3 + 5 q3 - S3^2,  equivalently
#   (4 A3 - S3)^2 = 5 S3^2 - 20 q3 + 4 Q,
# and the minimum over real A3 is (5/4)(4 q3 - S3^2).
# So Q <= Qmax forces (4 A3 - S3)^2 <= 5 S3^2 - 20 q3 + 4 Qmax (A3 range), and
# solvability in real A3 forces 4 q3 - S3^2 <= 4 Qmax / 5.  With s2 = A0 + A1,
# q2 = A0^2 + A1^2 that last inequality is
#   (3 A2 - s2)^2 <= (12 Qmax + 20 s2^2 - 60 q2) / 5          (A2 range).
# A0, A1 run over the full box |A_k| <= floor(8 R D / 5).  For U_D the equation
# Q = 4 D^2 determines A3 = (S3 +- r) / 4 with r^2 = 5 S3^2 - 20 q3 + 16 D^2.
# Every candidate is then tested by the full exact condition on (s, t).
#
# Cost estimates (number of innermost (A0, A1, A2) iterations).  The A2 loop
# covers the projection {4 q3 - S3^2 <= 4 Qmax/5}, an ellipsoid of volume
# (pi/3) (4 Qmax/5)^(3/2) / sqrt(det(4I - J)) with det = 16, i.e. about
# 6.0 D^3 for U_D (Qmax = 4 D^2):
#   F3: sum_{D<=40} 6 D^3 + 6 * 55^3 + 6 * 121^3 ~ 4.0e6 + 1.0e6 + 10.6e6
#       ~ 1.6e7 iterations with one isqrt each: roughly 10-40 s in CPython.
#   F4 windows: the candidates are lattice points of {Q <= 4 (R D)^2}, volume
#       (pi^2/2) (4 (RD)^2)^2 / sqrt(125) ~ 7.1 (RD)^4:
#       (4,1) ~ 1.8e3, (8,1) ~ 2.9e4, (1/2,11) ~ 6.5e3, (1,11) ~ 1.0e5 points;
#       |W| ~ (pi (RD)^2)^2 / (sqrt(125)/4): ~ 9.0e2, 1.4e4, 3.2e3, 5.2e4.
#       nu via x + u: |W| * |U_D| set lookups, at most ~ 4.7e6 for (1,11).
#       Direct pairs: |W|^2/2 ~ 4e5 for (4,1) and ~ 5.2e6 for (1/2,11).
#   F2: one pass over 21^4 = 194481 box vectors with the fast norm.
#   F5, F6: negligible (Fractions of a few hundred digits).
# Total target: a few minutes at most on one core.
# --------------------------------------------------------------------------


def enum_unit_scaled(D):
    """All integer vectors A with A c(A) = D^2, i.e. A = D u for u in U_D.

    Complete by the bounds justified above."""
    DD = D * D
    B = (8 * D) // 5
    out = []
    rng = range(-B, B + 1)
    for x0 in rng:
        for x1 in rng:
            s2 = x0 + x1
            q2 = x0 * x0 + x1 * x1
            disc5 = 48 * DD + 20 * s2 * s2 - 60 * q2
            if disc5 < 0:
                continue
            r2 = isqrt(disc5 // 5)
            lo = -((r2 - s2) // 3)
            hi = (s2 + r2) // 3
            for x2 in range(lo, hi + 1):
                S3 = s2 + x2
                q3 = q2 + x2 * x2
                disc = 5 * S3 * S3 - 20 * q3 + 16 * DD
                if disc < 0:
                    continue
                r = isqrt(disc)
                if r * r != disc:
                    continue
                for num in ((S3 + r, S3 - r) if r else (S3,)):
                    if num % 4:
                        continue
                    x3 = num // 4
                    s, t = st_of(x0, x1, x2, x3)
                    if s == DD and t == 0:
                        out.append((x0, x1, x2, x3))
    return out


def enum_window_scaled(R, D):
    """All integer vectors A = D x with |sigma_1(x)| <= R, |sigma_2(x)| <= R.

    Exact test: with A c(A) = s + t phi and L = (R D)^2,
      s + t phi <= L       <=>  t sqrt5 <= w,
      s + t (1 - phi) <= L <=> -t sqrt5 <= w,      w = 2 L - 2 s - t,
    (using phi = (1 + sqrt5)/2), i.e. w >= 0 and 5 t^2 <= w^2."""
    R = Fraction(R)
    L = (R * D) ** 2
    Ln, Ld = L.numerator, L.denominator
    Qmax = 4 * L
    Qn, Qd = Qmax.numerator, Qmax.denominator
    B = (8 * R.numerator * D) // (5 * R.denominator)
    out = []
    rng = range(-B, B + 1)
    for x0 in rng:
        for x1 in rng:
            s2 = x0 + x1
            q2 = x0 * x0 + x1 * x1
            num2 = 12 * Qn + (20 * s2 * s2 - 60 * q2) * Qd
            if num2 < 0:
                continue
            r2 = isqrt(num2 // (5 * Qd))
            lo = -((r2 - s2) // 3)
            hi = (s2 + r2) // 3
            for x2 in range(lo, hi + 1):
                S3 = s2 + x2
                q3 = q2 + x2 * x2
                num3 = (5 * S3 * S3 - 20 * q3) * Qd + 4 * Qn
                if num3 < 0:
                    continue
                r3 = isqrt(num3 // Qd)
                lo3 = -((r3 - S3) // 4)
                hi3 = (S3 + r3) // 4
                for x3 in range(lo3, hi3 + 1):
                    s, t = st_of(x0, x1, x2, x3)
                    wL = 2 * Ln - (2 * s + t) * Ld
                    if wL >= 0 and 5 * t * t * Ld * Ld <= wL * wL:
                        out.append((x0, x1, x2, x3))
    return out


# --------------------------------------------------------------------------
# Small integer helpers.
# --------------------------------------------------------------------------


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
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


# --------------------------------------------------------------------------
# F1
# --------------------------------------------------------------------------


def run_f1(failures):
    # Phi_5 reduction: j^4 = -(1+j+j^2+j^3), j^5 = 1, Phi_5(j) = 0.
    j4 = mul(jpow(3), J)
    phi5_ok = (j4 == [-1, -1, -1, -1] and mul(j4, J) == ONE
               and add(add(add(ONE, J), add(jpow(2), jpow(3))), j4) == ZERO)
    phi_square = phi5_ok and mul(PHI, PHI) == add(PHI, ONE)
    sqrt5_square = mul(SQRT5, SQRT5) == [5, 0, 0, 0]
    # conj_is_sigma4: what is checked (all exact):
    #  (i)   sigma_4(j) = j^4 satisfies Phi_5, so sigma_4 is a field
    #        automorphism of K (a well-defined substitution j -> j^4);
    #  (ii)  j * sigma_4(j) = 1, i.e. sigma_4(j) = j^(-1); since |j| = 1 the
    #        complex conjugate of j is j^(-1), so sigma_4 agrees with complex
    #        conjugation on the generator, hence on K;
    #  (iii) sigma_4 is an involution (on every basis vector);
    #  (iv)  sigma_4 fixes phi and sqrt5 = 2 phi - 1 (real elements);
    #  (v)   sigma_4 is multiplicative on a sample pair, and for x = 2 + j
    #        the element x sigma_4(x) is fixed by sigma_4.
    s4j = sigma(4, J)
    p5 = [0, 0, 0, 0]
    for e in range(5):
        p5 = add(p5, sigma(4, jpow(e)))
    c_ok = p5 == ZERO
    c_ok = c_ok and mul(J, s4j) == ONE
    c_ok = c_ok and all(sigma(4, sigma(4, jpow(e))) == jpow(e)
                        for e in range(4))
    c_ok = c_ok and sigma(4, PHI) == PHI and sigma(4, SQRT5) == SQRT5
    xa = [2, 1, 0, 0]
    xb = [1, 0, 0, 2]
    c_ok = c_ok and sigma(4, mul(xa, xb)) == mul(sigma(4, xa), sigma(4, xb))
    xx = mul(xa, sigma(4, xa))
    c_ok = c_ok and sigma(4, xx) == xx
    conj_is_sigma4 = bool(c_ok and phi5_ok)

    two_plus_j = [2, 1, 0, 0]
    n2j = norm(two_plus_j)
    two_plus_j4 = add([2, 0, 0, 0], jpow(4))
    # 2 + j^4 is the complex conjugate of 2 + j (used as the denominator).
    u0 = div(two_plus_j, two_plus_j4)
    u0_norm_one = eq(mul(u0, conj(u0)), ONE) and eq(two_plus_j4,
                                                     conj(two_plus_j))
    u0_integral = is_integral(u0)
    u11 = scal(11, u0)
    if is_integral(u11):
        u11_out = as_int_vec(u11)
        u11_ok = u11_out == [12, 10, 3, 6]
    else:
        u11_out = [Fraction(c).numerator // Fraction(c).denominator
                   for c in u11]
        u11_ok = False
    n2j_out = int(n2j)  # integer: 2 + j has integer coefficients
    if Fraction(n2j) != 11:
        failures.add("F1:N_2_plus_j")
    for key, val in (("conj_is_sigma4", conj_is_sigma4),
                     ("phi_square", phi_square),
                     ("sqrt5_square", sqrt5_square),
                     ("u0_norm_one", u0_norm_one)):
        if not val:
            failures.add("F1:" + key)
    if u0_integral:
        failures.add("F1:u0_integral")
    if not u11_ok:
        failures.add("F1:u0_times_11")
    return {
        "N_2_plus_j": n2j_out,
        "conj_is_sigma4": bool(conj_is_sigma4),
        "phi_square": bool(phi_square),
        "sqrt5_square": bool(sqrt5_square),
        "u0_norm_one": bool(u0_norm_one),
        "u0_integral": bool(u0_integral),
        "u0_times_11": u11_out,
    }


# --------------------------------------------------------------------------
# F2
# --------------------------------------------------------------------------

F2_PRIMES = [p for p in range(2, 200) if p % 5 == 1 and is_prime(p)]


def search_split_generators(primes, box):
    """First pi (lexicographic order: x0 outermost, each coordinate from -box
    to +box) with N(pi) = p, for each p in primes.  None if absent."""
    found = {}
    want = set(primes)
    rng = range(-box, box + 1)
    for a in rng:
        for b in rng:
            for c in rng:
                for d in rng:
                    n = fast_norm(a, b, c, d)
                    if n in want and n not in found:
                        v = [a, b, c, d]
                        if norm(v) == n:  # confirm by the generic path
                            found[n] = v
                            if len(found) == len(want):
                                return found
    return found


def f2_checks(p, pi):
    """Checks of F2 for a generator pi of norm p; returns (row, beta, gamma)."""
    distinct = True
    for a in range(1, 5):
        for b in range(1, 5):
            if a != b and is_integral(div(sigma(a, pi), sigma(b, pi))):
                distinct = False
    beta = div(pi, conj(pi))
    gamma = sigma(2, beta)
    beta_norm_one = eq(mul(beta, conj(beta)), ONE)
    p_beta_integral = is_integral(scal(p, beta))
    beta_integral = is_integral(beta)
    row = {"p": p, "found": True, "four_distinct_primes": bool(distinct),
           "beta_norm_one": bool(beta_norm_one),
           "p_beta_integral": bool(p_beta_integral),
           "beta_integral": bool(beta_integral)}
    return row, beta, gamma


def run_f2(failures, primes=None, box=10):
    if primes is None:
        primes = F2_PRIMES
    found = search_split_generators(primes, box)
    rows = []
    bg = {}
    for p in sorted(primes):
        if p not in found:
            rows.append({"p": p, "found": False, "four_distinct_primes": None,
                         "beta_norm_one": None, "p_beta_integral": None,
                         "beta_integral": None})
            failures.add("F2:p=%d:found" % p)
            continue
        row, beta, gamma = f2_checks(p, found[p])
        rows.append(row)
        bg[p] = (beta, gamma)
        for key in ("four_distinct_primes", "beta_norm_one",
                    "p_beta_integral"):
            if not row[key]:
                failures.add("F2:p=%d:%s" % (p, key))
        if row["beta_integral"]:
            failures.add("F2:p=%d:beta_integral" % p)
    return rows, bg


# --------------------------------------------------------------------------
# F3
# --------------------------------------------------------------------------

F3_DOMAIN = list(range(1, 41)) + [55, 121]


def roots_of_unity():
    return [scal(sgn, jpow(k)) for sgn in (1, -1) for k in range(5)]


def predicted_size(D):
    r = 10
    for p, v in factor(D).items():
        if p % 5 == 1:
            r *= (2 * v + 1) ** 2
    return r


def structural_set(D, bg):
    """Set of D*u (as tuples) for u in the structural set of A2; None if a
    needed beta_p is unavailable.  Non-integral D*u stay as Fraction tuples
    (and then cannot equal any enumerated integer tuple)."""
    elems = [[Fraction(c) for c in z] for z in roots_of_unity()]
    for p, v in sorted(factor(D).items()):
        if p % 5 != 1:
            continue
        if p not in bg:
            return None
        beta, gamma = bg[p]
        facs = []
        for a in range(-v, v + 1):
            ba = power(beta, a)
            for b in range(-v, v + 1):
                facs.append(mul(ba, power(gamma, b)))
        elems = [mul(e, f) for e in elems for f in facs]
    out = set()
    for e in elems:
        de = scal(D, e)
        if is_integral(de):
            out.add(tuple(as_int_vec(de)))
        else:
            out.add(tuple(Fraction(c) for c in de))
    return out


def run_f3(failures, bg, domain=None):
    if domain is None:
        domain = F3_DOMAIN
    rows = []
    usets = {}
    for D in sorted(domain):
        U = set(enum_unit_scaled(D))
        usets[D] = U
        pred = predicted_size(D)
        st = structural_set(D, bg)
        matches = st is not None and st == U
        rows.append({"D": D, "count": len(U), "predicted": pred,
                     "matches_structure": bool(matches)})
        # PREREG section 3 lists the predicted sizes explicitly; they agree
        # with the A2 formula on this domain, and both are enforced.
        if D in (11, 22, 31, 33, 55):
            listed = 90
        elif D == 121:
            listed = 250
        else:
            listed = 10
        if len(U) != pred or (D in F3_DOMAIN and len(U) != listed):
            failures.add("F3:D=%d:count" % D)
        if not matches:
            failures.add("F3:D=%d:matches_structure" % D)
    return rows, usets


# --------------------------------------------------------------------------
# F4
# --------------------------------------------------------------------------

F4_DOMAIN = [(Fraction(4), 1), (Fraction(8), 1), (Fraction(1, 2), 11),
             (Fraction(1), 11)]
F4_DIRECT = {(Fraction(4), 1), (Fraction(1, 2), 11)}


def window_audit(R, D, U, direct):
    """U: set of integer tuples D*u, u in U_D."""
    R = Fraction(R)
    W = enum_window_scaled(R, D)
    Wset = set(W)
    ulist = sorted(U)
    pairs = 0
    maxdeg = 0
    for x in W:
        x0, x1, x2, x3 = x
        deg = 0
        for u in ulist:
            y = (x0 + u[0], x1 + u[1], x2 + u[2], x3 + u[3])
            if y in Wset:
                deg += 1
                if y > x:
                    pairs += 1
        if deg > maxdeg:
            maxdeg = deg
    row = {"R": str(R), "D": D, "points": len(W), "unit_pairs": pairs,
           "max_degree": maxdeg, "U_D": len(U),
           "degree_bound_holds": maxdeg <= len(U),
           "all_pairs_count": None, "all_pairs_agree": None,
           "lower_bound": None, "lower_bound_holds": None}
    if direct:
        DD = D * D
        n = len(W)
        cnt = 0
        for i in range(n):
            a0, a1, a2, a3 = W[i]
            for k in range(i + 1, n):
                b = W[k]
                d0 = a0 - b[0]
                d1 = a1 - b[1]
                d2 = a2 - b[2]
                d3 = a3 - b[3]
                # (x - y) c(x - y) = 1  <=>  s = D^2 and t = 0 for D(x - y)
                s, t = st_of(d0, d1, d2, d3)
                if s == DD and t == 0:
                    cnt += 1
        row["all_pairs_count"] = cnt
        row["all_pairs_agree"] = cnt == pairs
    if R.denominator == 1 and R >= 4:
        lb = (2 * ((R.numerator * D) // 4) + 1) ** 4
        row["lower_bound"] = lb
        row["lower_bound_holds"] = len(W) >= lb
    return row


def run_f4(failures, usets, domain=None, direct=None):
    if domain is None:
        domain = F4_DOMAIN
    if direct is None:
        direct = F4_DIRECT
    rows = []
    for R, D in domain:
        R = Fraction(R)
        if D in usets:
            U = usets[D]
        else:
            U = set(enum_unit_scaled(D))
        row = window_audit(R, D, U, (R, D) in direct)
        rows.append(row)
        tag = "F4:R=%s,D=%d:" % (str(R), D)
        for key in ("degree_bound_holds", "all_pairs_agree",
                    "lower_bound_holds"):
            if row[key] is False:
                failures.add(tag + key)
    return rows


# --------------------------------------------------------------------------
# F5
# --------------------------------------------------------------------------

T_SET = [3, 5, 7, 11, 13, 17]
GENS = [5, 13, 17, 21, 33]


def sqclass_vector(n, primes):
    """Class of the nonzero integer n modulo rational squares, as a bitmask
    over (sign, primes...).  Raises if n has a prime factor outside primes."""
    v = 0
    if n < 0:
        v |= 1
        n = -n
    for i, q in enumerate(primes):
        e = 0
        while n % q == 0:
            n //= q
            e += 1
        if e % 2:
            v |= 1 << (i + 1)
    if n != 1:
        raise ValueError("unexpected prime factor")
    return v


def f2_rank(vectors):
    basis = {}
    for v in vectors:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                break
    return len(basis)


def in_span(v, vectors):
    return f2_rank(list(vectors) + [v]) == f2_rank(vectors)


def run_f5(failures, T=None, gens=None, p=101):
    if T is None:
        T = T_SET
    if gens is None:
        gens = GENS
    qstar = [(-1) ** ((q - 1) // 2) * q for q in T]
    prods = []
    for mask in range(1 << len(T)):
        pr = 1
        for i in range(len(T)):
            if mask >> i & 1:
                pr *= qstar[i]
        prods.append(pr)
    pos = [x for x in prods if x > 0]
    primes = sorted(set(T) | {q for g in gens for q in factor(g)})
    pv = [sqclass_vector(x, primes) for x in pos]
    gv = [sqclass_vector(g, primes) for g in gens]
    rank = f2_rank(pv)
    spanned = (f2_rank(gv) == len(gens)
               and all(in_span(v, gv) for v in pv))
    gen14 = all(g % 4 == 1 for g in gens)
    euler = {}
    for g in gens:
        e = pow(g, (p - 1) // 2, p)
        euler[str(g)] = -1 if e == p - 1 else e
    r_prime = 1
    for q in T:
        r_prime *= q
    r = 2 * r_prime
    out = {"positive_products": len(pos), "rank": rank,
           "spanned_by_5_13_17_21_33": bool(spanned),
           "generators_1_mod_4": bool(gen14), "euler_101": euler,
           "p101_prime": is_prime(p), "p101_mod_5": p % 5,
           "p101_mod_4": p % 4, "r_prime": r_prime, "r": r,
           "T_odd": all(q % 2 == 1 for q in T), "five_in_T": 5 in T}
    expect = {"positive_products": 32, "rank": 5,
              "spanned_by_5_13_17_21_33": True, "generators_1_mod_4": True,
              "p101_prime": True, "p101_mod_5": 1, "p101_mod_4": 1,
              "r_prime": 255255, "r": 510510, "T_odd": True,
              "five_in_T": True}
    for key, val in expect.items():
        if out[key] != val:
            failures.add("F5:" + key)
    if any(v != 1 for v in euler.values()):
        failures.add("F5:euler_101")
    return out


# --------------------------------------------------------------------------
# F6: certified rational enclosures.
#
# pi: Machin, pi = 16 atan(1/5) - 4 atan(1/239).  For n >= 2 the series
# atan(1/n) = sum_{i>=0} (-1)^i / ((2i+1) n^(2i+1)) is alternating with
# strictly decreasing term magnitudes, so consecutive partial sums S_N and
# S_(N+1) bracket the limit.
# log: for integer y >= 1 write y = 2^m z with 1 <= z < 2; then
# log y = m log 2 + 2 atanh((z-1)/(z+1)) and log 2 = 2 atanh(1/3).
# For 0 <= x < 1, atanh x = sum_{i>=0} x^(2i+1)/(2i+1) has positive terms;
# the partial sum S_N is a lower bound and the tail is at most
# x^(2N+1) / ((2N+1) (1 - x^2)) (geometric majorant), giving an upper bound.
# After each series the bounds are rounded outward to denominator 10^PREC.
# log(1 + x) for 0 < x < 1: x - x^2/2 <= log(1 + x) <= x.
# --------------------------------------------------------------------------

PREC = 120
TERMS = 120


def outward(lo, hi):
    s = 10 ** PREC
    return (Fraction((lo.numerator * s) // lo.denominator, s),
            Fraction(-((-hi.numerator * s) // hi.denominator), s))


def atan_inv(n, terms=TERMS):
    """Enclosure of atan(1/n), n >= 2."""
    s = Fraction(0)
    prev = None
    for i in range(terms + 1):
        prev = s
        term = Fraction(1, (2 * i + 1) * n ** (2 * i + 1))
        s = s + term if i % 2 == 0 else s - term
    lo, hi = (prev, s) if prev < s else (s, prev)
    return outward(lo, hi)


def pi_enclosure():
    a5lo, a5hi = atan_inv(5)
    a239lo, a239hi = atan_inv(239)
    return 16 * a5lo - 4 * a239hi, 16 * a5hi - 4 * a239lo


def atanh_enc(x, terms=TERMS):
    """Enclosure of atanh(x), 0 <= x < 1 (Fraction)."""
    x = Fraction(x)
    s = Fraction(0)
    x2 = x * x
    pw = x
    for i in range(terms):
        s += pw / (2 * i + 1)
        pw *= x2
    # pw = x^(2*terms+1)
    tail = pw / ((2 * terms + 1) * (1 - x2))
    return outward(s, s + tail)


def log2_enc():
    lo, hi = atanh_enc(Fraction(1, 3))
    return 2 * lo, 2 * hi


def log_int_enc(y):
    """Enclosure of log y for an integer y >= 1."""
    m = y.bit_length() - 1
    z = Fraction(y, 1 << m)
    l2lo, l2hi = log2_enc()
    alo, ahi = atanh_enc((z - 1) / (z + 1))
    return m * l2lo + 2 * alo, m * l2hi + 2 * ahi


def fmt3(v):
    """'d.dde-NN' (three significant digits, round half up) for v > 0, or
    None if v <= 0."""
    v = Fraction(v)
    if v <= 0:
        return None
    e = len(str(v.numerator)) - len(str(v.denominator))
    while Fraction(10) ** e > v:
        e -= 1
    while Fraction(10) ** (e + 1) <= v:
        e += 1
    m = v / Fraction(10) ** e          # 1 <= m < 10
    n = (m * 200 + 1) // 2            # round half up: floor(100 m + 1/2)
    if n >= 1000:
        n //= 10
        e += 1
    sign = "-" if e < 0 else "+"
    return "%d.%02de%s%02d" % (n // 100, n % 100, sign, abs(e))


def certified_str(lo, hi):
    a, b = fmt3(lo), fmt3(hi)
    if a is None or a != b:
        return "UNCERTIFIED"
    return a


def ceil_frac(q):
    return -((-q.numerator) // q.denominator)


def f6_entry(r, p):
    pilo, pihi = pi_enclosure()
    c = 18 * r ** 3
    ylo, yhi = Fraction(c) / pihi, Fraction(c) / pilo
    entry = {"r": r, "p": p, "k": None, "E_disp": "UNCERTIFIED",
             "E_lemma": "UNCERTIFIED"}
    if ceil_frac(ylo) != ceil_frac(yhi):
        return entry
    k = ceil_frac(ylo) - 1
    entry["k"] = k
    xlo = Fraction(k + 1) * pilo / c - 1
    xhi = Fraction(k + 1) * pihi / c - 1
    if xlo <= 0 or xhi >= 1:
        return entry
    nlo = xlo - xlo * xlo / 2
    nhi = xhi
    l36lo, l36hi = log_int_enc(36)
    lplo, lphi = log_int_enc(p)
    dd_lo = l36lo + 4 * (k + 1) * lplo
    dd_hi = l36hi + 4 * (k + 1) * lphi
    dl_lo = l36lo + 4 * k * lplo
    dl_hi = l36hi + 4 * k * lphi
    if dd_lo > 0:
        entry["E_disp"] = certified_str(nlo / dd_hi, nhi / dd_lo)
    if dl_lo > 0:
        entry["E_lemma"] = certified_str(nlo / dl_hi, nhi / dl_lo)
    return entry


F6_DOMAIN = [(510510, 101), (255255, 101)]


def run_f6(failures, domain=None):
    if domain is None:
        domain = F6_DOMAIN
    rows = []
    for r, p in domain:
        e = f6_entry(r, p)
        rows.append(e)
        if e["k"] is None:
            failures.add("F6:r=%d:k" % r)
        for key in ("E_disp", "E_lemma"):
            if e[key] == "UNCERTIFIED":
                failures.add("F6:r=%d:%s" % (r, key))
        if r == 510510 and e["E_disp"] != "6.24e-38":
            failures.add("F6:r=%d:E_disp" % r)
    return rows


# --------------------------------------------------------------------------


def main():
    failures = set()
    f1 = run_f1(failures)
    f2, bg = run_f2(failures)
    f3, usets = run_f3(failures, bg)
    f4 = run_f4(failures, usets)
    f5 = run_f5(failures)
    f6 = run_f6(failures)
    obj = {"candidate": CANDIDATE, "F1": f1, "F2": f2, "F3": f3, "F4": f4,
           "F5": f5, "F6": f6, "failures": sorted(failures)}
    sys.stdout.write(json.dumps(obj, sort_keys=True, indent=1,
                                ensure_ascii=True) + "\n")
    return 0


if __name__ == "__main__":
    main()
