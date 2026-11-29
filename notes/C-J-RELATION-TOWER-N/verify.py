#!/usr/bin/env python3
"""Frozen exact audit for C-J-RELATION-TOWER-N.

NON-CANONICAL / NO AUTHORITY. Scientific execution status at authorship: UNRUN.
Contract: c48a4efca2b040610a8b26a5134ad0e3eb850de8, PREREG.md.
This primary implementation uses four cyclotomic polynomial coefficients.
All scientific operations are exact integers; no numerical libraries are used.
The program must be publicly frozen and read back before its one accepted run.

D3 witness digest: ASCII lines "L,r,h,x0\n", decimal integers, no spaces,
ordered by outer L=3,...,64 and inner r=0,1. No header enters the digest.
"""

from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from math import comb
import os
import sys


class UndefinedCase(Exception):
    """An operation cannot be evaluated within the frozen exact convention."""


class Audit:
    def __init__(self):
        self.checks = 0
        self.failures = 0
        self.undefined = 0
        self.completed = []
        self.active = "startup"

    def check(self, condition, label):
        self.checks += 1
        if not condition:
            self.failures += 1
            if self.failures <= 30:
                print("FAIL", self.active, label)
        return bool(condition)

    def need(self, condition, label):
        if not self.check(condition, label):
            raise UndefinedCase(label)

    def run(self, name, fn):
        self.active = name
        start_checks, start_fail = self.checks, self.failures
        start_undefined = self.undefined
        try:
            fn()
        except UndefinedCase as exc:
            self.undefined += 1
            print("UNDEFINED", name, str(exc))
        except Exception as exc:
            self.undefined += 1
            self.failures += 1
            print("UNEXPECTED", name, type(exc).__name__, str(exc)[:200])
        else:
            self.completed.append(name)
        passed = (name in self.completed and self.failures == start_fail
                  and self.undefined == start_undefined)
        print("PART", name, "verdict", "PASS" if passed else "FAIL",
              "checks", self.checks - start_checks,
              "failures", self.failures - start_fail,
              "undefined", self.undefined - start_undefined,
              "completed", int(name in self.completed))


AUDIT = Audit()


def exact_div(a, b, label="exact integer division"):
    AUDIT.need(b != 0 and a % b == 0, label)
    return a // b


def valuation(n, p=2):
    if n == 0:
        raise UndefinedCase("valuation of zero")
    n = abs(n)
    if p == 2:
        return (n & -n).bit_length() - 1
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def vector_valuation(v, cap=None):
    nonzero = [valuation(a) for a in v if a]
    if not nonzero:
        if cap is None:
            raise UndefinedCase("valuation of zero vector")
        return cap
    result = min(nonzero)
    return min(result, cap) if cap is not None else result


def va(x, y):
    return tuple(a + b for a, b in zip(x, y))


def vs(x, y):
    return tuple(a - b for a, b in zip(x, y))


def sc(k, x):
    return tuple(k * a for a in x)


def red(x, m):
    return tuple(a % m for a in x)


def half(x):
    return tuple(exact_div(a, 2, "coefficientwise division by two") for a in x)


# Real basis (1, phi), phi^2=phi+1.
E0, E1 = (0, 0), (1, 0)
PHI_E = (0, 1)


def emul(x, y):
    a, b = x
    c, d = y
    return (a * c + b * d, a * d + b * c + b * d)


def ekappa(x):
    a, b = x
    return (a + b, -b)


def etrace(x):
    return 2 * x[0] + x[1]


def enorm(x):
    a, b = x
    return a * a + a * b - b * b


def edelta(x):
    return half(vs(ekappa(x), emul(x, x)))


def delta0(n):
    return exact_div(n - n * n, 2, "scalar delta integrality")


def shortcut(n):
    b = n % 2
    return exact_div((3 if b else 1) * n + b, 2,
                     "shortcut Collatz integrality")


# Cyclotomic basis (1,j,j^2,j^3); j^4=-1-j-j^2-j^3.
K0, K1 = (0, 0, 0, 0), (1, 0, 0, 0)
ROOTS = (K1, (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
         (-1, -1, -1, -1))
J = (1, 0, 1, 0)
PHI_K = (0, 0, -1, -1)
U_K = (1, 1, 1, 0)  # phi*j


def kmul(x, y):
    out = [0] * 7
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            out[i + j] += a * b
    for i in range(6, 3, -1):
        a = out[i]
        for j in range(i - 4, i):
            out[j] -= a
        out[i] = 0
    return tuple(out[:4])


def sigma(x, power=1):
    multiplier = pow(2, power, 5)
    out = K0
    for i, a in enumerate(x):
        out = va(out, sc(a, ROOTS[(i * multiplier) % 5]))
    return out


def kdelta(x):
    return half(vs(sigma(x), kmul(x, x)))


def kh(x):
    return kmul(x, sigma(x, 2))


def embed(x):
    a, b = x
    return (a, 0, -b, -b)


def to_real(x):
    AUDIT.need(x[1] == 0 and x[2] == x[3], "real subring membership")
    return (x[0], -x[2])


def ktrace(x):
    return to_real(va(x, sigma(x, 2)))


def modpow(base, exponent, modulus, mul, one):
    out = one
    base = red(base, modulus)
    while exponent:
        if exponent & 1:
            out = red(mul(out, base), modulus)
        exponent >>= 1
        if exponent:
            base = red(mul(base, base), modulus)
    return red(out, modulus)


class Base:
    """Integer or real-quadratic base of a declared quadratic presentation."""
    def __init__(self, upper):
        self.upper = upper
        self.degree = 2 if upper else 1
        self.q = 4 if upper else 2
        self.zero = (0,) * self.degree
        self.one = (1,) + (0,) * (self.degree - 1)
        self.d = (1, 1) if upper else (-1,)
        self.Delta = vs(self.one, sc(4, self.d))

    def mul(self, x, y):
        return emul(x, y) if self.upper else (x[0] * y[0],)

    def norm_top(self, x):
        a, b = x
        return va(va(self.mul(a, a), self.mul(a, b)),
                  self.mul(self.d, self.mul(b, b)))

    def trace_top(self, x):
        a, b = x
        return va(sc(2, a), b)

    def reference(self, x):
        a, b = x
        return (self.trace_top(x),
                va(a, self.mul(vs(self.one, sc(2, self.d)), b)))

    def conjugate(self, x):
        a, b = x
        return (va(a, b), sc(-1, b))

    def inv(self, x, modulus):
        if self.upper:
            norm = enorm(x)
            AUDIT.need(norm % 2 == 1, "base inverse must be a two-adic unit")
            return red(sc(pow(norm, -1, modulus), ekappa(x)), modulus)
        AUDIT.need(x[0] % 2 == 1, "scalar inverse must be odd")
        return (pow(x[0], -1, modulus),)

    def values(self, modulus):
        return list(product(range(modulus), repeat=self.degree))


def top_red(x, modulus):
    return (red(x[0], modulus), red(x[1], modulus))


def canonical_orbit(base, x, modulus):
    a = top_red(x, modulus)
    b = top_red(base.conjugate(x), modulus)
    return min(a, b)


def fibre_distribution(groups):
    return sorted(Counter(len(v) for v in groups.values()).items())


def part_a():
    AUDIT.check(kmul(PHI_K, ROOTS[1]) == U_K, "A upper basis u equals phi j")
    AUDIT.check(kmul(vs(PHI_K, K1), U_K) == ROOTS[1], "A integral upper basis inverse")
    AUDIT.check(va(vs(kmul(U_K, U_K), U_K), kmul(PHI_K, PHI_K)) == K0,
                "A upper quadratic defining equation")
    totals = {}
    for upper, precisions in ((False, range(1, 8)), (True, range(1, 4))):
        base = Base(upper)
        name = "upper" if upper else "lower"
        total = 0
        for n in precisions:
            modulus = 1 << n
            values = base.values(modulus)
            norm_groups = defaultdict(list)
            tn_groups = defaultdict(list)
            readings = set()
            absolute_kernel = 0
            inv_delta = base.inv(base.Delta, modulus)
            AUDIT.check(red(base.mul(base.Delta, inv_delta), modulus) == base.one,
                        "A3 discriminant inverse")
            count = 0
            for a in values:
                for b in values:
                    count += 1
                    x = (a, b)
                    nv = red(base.norm_top(x), modulus)
                    tv = red(base.trace_top(x), modulus)
                    rv = tuple(red(v, modulus) for v in base.reference(x))
                    norm_groups[nv].append(x)
                    tn_groups[(tv, nv)].append(x)
                    readings.add(rv)
                    ra = base.mul(inv_delta,
                                  vs(base.mul(vs(base.one, sc(2, base.d)), rv[0]),
                                     rv[1]))
                    rb = base.mul(inv_delta, vs(sc(2, rv[1]), rv[0]))
                    AUDIT.check(top_red((ra, rb), modulus) == x,
                                "A3 reference inverse recovery")
                    if upper:
                        kx = va(embed(a), kmul(embed(b), U_K))
                        AUDIT.check(red(kh(kx), modulus) == red(embed(nv), modulus),
                                    "A1 tower norm versus cyclotomic norm")
                        AUDIT.check(red(ktrace(kx), modulus) == tv,
                                    "A2 tower trace versus cyclotomic trace")
                        if enorm(nv) % modulus == 1:
                            absolute_kernel += 1
            total += count
            AUDIT.check(count == base.q ** (2 * n), "A nonempty full input domain")
            zero_size = len(norm_groups[base.zero])
            AUDIT.check(zero_size == base.q ** (2 * (n // 2)), "A1 zero norm fibre")
            norm_fibre = (base.q + 1) * base.q ** (n - 1)
            expected_norm_images = 0
            for value in values:
                order = vector_valuation(value, n)
                permitted = order == n or order % 2 == 0
                if permitted:
                    expected_norm_images += 1
                AUDIT.check((value in norm_groups) == permitted,
                            "A1 complete norm image criterion")
                if value != base.zero and value in norm_groups:
                    AUDIT.check(len(norm_groups[value]) == norm_fibre,
                                "A1 nonzero norm fibre size")
            AUDIT.check(len(norm_groups) == expected_norm_images,
                        "A1 number of norm images")
            AUDIT.check(len(norm_groups[base.one]) == norm_fibre,
                        "A1 unit norm kernel")
            if upper:
                AUDIT.check(absolute_kernel == 15 * 8 ** (n - 1),
                            "A1 absolute norm unit kernel")
            for members in tn_groups.values():
                for a, b in members:
                    order = vector_valuation(b, n)
                    expected = (2 * base.q ** order if n > 2 * order
                                else base.q ** (n // 2))
                    AUDIT.check(len(members) == expected, "A2 pointwise trace/norm fibre")
            series = sum(base.q ** (n - 1 - 2 * r)
                         for r in range((n - 1) // 2 + 1))
            expected_tn = base.q ** n + exact_div(
                (base.q - 1) * base.q ** n * series, 2, "A2 output count integrality")
            AUDIT.check(len(tn_groups) == expected_tn, "A2 total trace/norm images")
            AUDIT.check(len(readings) == count, "A3 complete reference bijection")
            orbit_groups = 0
            if n % 2:
                target = (n + 1) // 2
                for members in tn_groups.values():
                    orbits = {canonical_orbit(base, x, 1 << target) for x in members}
                    AUDIT.check(len(orbits) == 1, "A4 orbit recovery at twice precision minus one")
                    orbit_groups += 1
                AUDIT.check(orbit_groups > 0, "A4 nonempty orbit domain")
            print("A", name, "n", n, "inputs", count,
                  "norm_images", len(norm_groups), "norm_zero", zero_size,
                  "norm_fibres", fibre_distribution(norm_groups),
                  "TN_images", len(tn_groups), "TN_fibres", fibre_distribution(tn_groups),
                  "R_images", len(readings), "orbit_groups", orbit_groups,
                  "absolute_unit_kernel", absolute_kernel if upper else "NA")
        totals[name] = total
        box = list(product((-1, 0, 1), repeat=base.degree))
        identity_count = 0
        for a, b, c in product(box, repeat=3):
            shifted = (vs(a, c), va(b, sc(2, c)))
            lhs = vs(base.norm_top(shifted), base.norm_top((a, b)))
            rhs = sc(-1, base.mul(base.Delta, base.mul(c, va(c, b))))
            AUDIT.check(lhs == rhs, "A2 integral governing identity")
            identity_count += 1
        AUDIT.check(identity_count == (729 if upper else 27), "A2 identity domain")
        for n in range(1, 17):
            c = sc(1 << (n - 1), base.one)
            x = (base.zero, base.zero)
            y = (sc(-1, c), sc(2, c))
            AUDIT.check(base.trace_top(y) == base.zero, "A4 sharpness exact trace")
            AUDIT.check(red(base.norm_top(y), 1 << (2 * n - 2)) == base.zero,
                        "A4 sharpness equal coarse norm")
            AUDIT.check(canonical_orbit(base, x, 1 << n) !=
                        canonical_orbit(base, y, 1 << n), "A4 sharpness distinct orbits")
        history_checks = 0
        for n in range(2, 17):
            cur = sc(1 << (n - 1), K1 if upper else E1)
            for k in range(n):
                precision = n - k
                if upper:
                    AUDIT.check(red(ktrace(cur), 1 << precision) == E0,
                                "A5 upper shrinking trace history")
                else:
                    AUDIT.check(etrace(cur) % (1 << precision) == 0,
                                "A5 lower shrinking trace history")
                history_checks += 1
                if precision > 1:
                    cur = red(kdelta(cur) if upper else edelta(cur),
                              1 << (precision - 1))
        AUDIT.check(history_checks == 135, "A5 complete shrinking history domain")
        print("A", name, "integral_identity_triples", identity_count,
              "sharpness_cases", 16, "shrinking_trace_readings", history_checks)
    AUDIT.check(totals == {"lower": 21844, "upper": 4368}, "A complete input totals")


RSET = None
SECTION = None
GAMMAS = (-1, 0, 3)
KBOX = tuple(product((-1, 0, 1), repeat=4))
EBOX = tuple(product((-1, 0, 1), repeat=2))


def fgamma(x, gamma):
    residue = red(x, 2)
    AUDIT.need(residue in SECTION, "B section covers input residue")
    r = SECTION[residue]
    summand = va(x, r)
    correction = half(kmul(summand, summand))
    return va(va(kdelta(x), correction), sc(gamma, kdelta(r)))


def period_of_cycle(values):
    for p in range(1, len(values) + 1):
        if all(values[i] == values[(i + p) % len(values)] for i in range(len(values))):
            return p
    raise UndefinedCase("finite cycle has no period")


def part_b():
    global RSET, SECTION
    RSET = [K0] + list(ROOTS) + [va(ROOTS[a], ROOTS[b])
                                      for a, b in combinations(range(5), 2)]
    SECTION = {red(r, 2): r for r in RSET}
    AUDIT.need(len(RSET) == len(SECTION) == 16, "B all sixteen section residues")
    AUDIT.check(SECTION[red(K0, 2)] == K0 and SECTION[red(K1, 2)] == K1
                and SECTION[red(J, 2)] == J, "B section anchors")
    section_checks = 0
    for r in RSET:
        for a in range(5):
            lhs = SECTION[red(kmul(ROOTS[a], r), 2)]
            AUDIT.check(lhs == kmul(ROOTS[a], r), "B section phase equivariance")
            section_checks += 1
        for b in range(4):
            AUDIT.check(SECTION[red(sigma(r, b), 2)] == sigma(r, b),
                        "B section Galois equivariance")
            section_checks += 1
    observed_norms = Counter(kh(r) for r in RSET)
    expected_norms = {K0: 1, K1: 5, kmul(PHI_K, PHI_K): 5,
                      vs(sc(2, K1), PHI_K): 5}
    AUDIT.check(dict(observed_norms) == expected_norms, "B actual exact section norm fibres")
    print("B section_residues", len(SECTION), "equivariance_cases", section_checks,
          "norm_fibres", sorted(observed_norms.items()))
    scalar_count, box_count, pair_count = 0, 0, 0
    for gamma in GAMMAS:
        for n in range(-64, 65):
            AUDIT.check(fgamma(sc(n, K1), gamma) == sc(shortcut(n), K1),
                        "B1 scalar Collatz restriction")
            scalar_count += 1
        for x in KBOX:
            value = fgamma(x, gamma)
            AUDIT.check(fgamma(sigma(x), gamma) == sigma(value), "B1 Galois covariance")
            AUDIT.check(fgamma(kmul(ROOTS[1], x), gamma) == kmul(ROOTS[2], value),
                        "B1 phase covariance")
            box_count += 1
        for u, v in combinations(ROOTS, 2):
            rhs = va(va(sc(2, kmul(u, u)), sc(3 - gamma, kmul(u, v))),
                     sc(2, kmul(v, v)))
            AUDIT.check(fgamma(va(u, v), gamma) == rhs, "B1 exact pair relation")
            pair_count += 1
    AUDIT.check(fgamma(J, 0) != fgamma(J, 3), "B1 intended nonuniqueness witness")
    AUDIT.check((scalar_count, box_count, pair_count) == (387, 243, 30), "B1 domains")
    print("B1 scalar_cases", scalar_count, "box_cases", box_count,
          "root_pair_cases", pair_count, "J_distinct", int(fgamma(J, 0) != fgamma(J, 3)))
    drop_count = 0
    for gamma in GAMMAS:
        for x in KBOX:
            fx = fgamma(x, gamma)
            for a in RSET[1:]:
                for k in range(1, 7):
                    y = va(x, sc(1 << k, a))
                    AUDIT.check(vector_valuation(vs(fgamma(y, gamma), fx)) == k - 1,
                                "B2 exact one-level precision drop")
                    drop_count += 1
    AUDIT.check(drop_count == 21870, "B2 precision drop domain")
    branch_inputs = 0
    for gamma in GAMMAS:
        for n in (1, 2):
            modulus = 1 << n
            image_counts = []
            for r in RSET:
                images = set()
                count = 0
                for tail in product(range(modulus), repeat=4):
                    images.add(red(fgamma(va(r, sc(2, tail)), gamma), modulus))
                    count += 1
                branch_inputs += count
                AUDIT.check(count == 16 ** n and len(images) == 16 ** n,
                            "B2 full finite branch permutation")
                image_counts.append(len(images))
            print("B2 gamma", gamma, "n", n, "branches", len(image_counts),
                  "images_per_branch", image_counts)
    AUDIT.check(branch_inputs == 13056, "B2 branch total inputs")
    print("B2 precision_cases", drop_count, "branch_total_inputs", branch_inputs)
    ray_count = 0
    for gamma in GAMMAS:
        for n in range(-8, 9):
            for a in range(5):
                x, scalar = sc(n, ROOTS[a]), n
                for t in range(5):
                    expected = sc(scalar, ROOTS[((1 << t) * a) % 5])
                    AUDIT.check(x == expected, "B3 exact ray law")
                    ray_count += 1
                    if t < 4:
                        x, scalar = fgamma(x, gamma), shortcut(scalar)
    orbit = [J]
    for _ in range(8):
        orbit.append(kdelta(orbit[-1]))
    expected = [J] + [sc(-1, ROOTS[(1 << t) % 5]) for t in range(1, 9)]
    AUDIT.check(orbit == expected, "B3 exact eight-iterate J orbit")
    tail = orbit[1:5]
    periods = (period_of_cycle(tail), period_of_cycle([ktrace(x) for x in tail]),
               period_of_cycle([kh(x) for x in tail]))
    AUDIT.check(periods == (4, 2, 1), "B3 state trace norm periods")
    fixed = sc(-1, K1)
    AUDIT.check(kdelta(fixed) == fixed, "B3 comparison point is fixed")
    AUDIT.check([kh(x) for x in tail] == [kh(fixed)] * 4,
                "B3 whole four-step norm cycle agrees with fixed point")
    AUDIT.check(ray_count == 1275, "B3 ray domain")
    print("B3 ray_checks", ray_count, "J_iterates", len(orbit) - 1,
          "periods", periods, "norm_cycle_equals_fixed", 1)


def omega_lift(precision):
    omega = (1, 1)  # phi-1 modulo two.
    for k in range(1, precision):
        modulus = 1 << (k + 1)
        lifts = []
        for digit in product((0, 1), repeat=2):
            trial = va(omega, sc(1 << k, digit))
            if red(va(va(emul(trial, trial), trial), E1), modulus) == E0:
                lifts.append(trial)
        AUDIT.need(len(lifts) == 1, "C1 unique Hensel digit for omega")
        omega = lifts[0]
    return omega


def part_c():
    for n in range(1, 17):
        precision = n + 2
        modulus = 1 << precision
        omega = omega_lift(precision)
        omega2 = red(emul(omega, omega), modulus)
        AUDIT.check(red(va(va(omega2, omega), E1), modulus) == E0,
                    "C1 defining cubic-root equation")
        AUDIT.check(red(ekappa(omega), modulus) == omega2, "C1 kappa omega equals square")
        AUDIT.check(red(edelta(omega), 1 << (n + 1)) == E0,
                    "C1 delta omega at retained precision")
        beta = va(E1, sc(2, omega))
        AUDIT.check(red(emul(beta, beta), modulus) == red((-3, 0), modulus),
                    "C1 beta square minus three")
        states = [beta, vs(E1, omega), sc(-1, beta), vs(E1, omega2),
                  vs(omega, E1), vs(omega2, E1)]
        successor = (1, 0, 3, 2, 4, 5)
        traces = (0, 3, 0, 3, -3, -3)
        for i, state in enumerate(states):
            image = edelta(state)
            AUDIT.check(red(image, 1 << (n + 1)) ==
                        red(states[successor[i]], 1 << (n + 1)), "C1 one-step norm-three dynamics")
            AUDIT.check(red(edelta(image), 1 << n) ==
                        red(states[successor[successor[i]]], 1 << n),
                        "C1 two-step norm-three dynamics")
            AUDIT.check(enorm(state) % modulus == 3 % modulus, "C1 six norms equal three")
            AUDIT.check(etrace(state) % modulus == traces[i] % modulus,
                        "C1 exact modular trace labels")
        distinct = len({red(s, 1 << n) for s in states})
        if n >= 2:
            AUDIT.check(distinct == 6, "C1 six distinct states")
        # Independent Teichmuller construction for J, not a fitted use of omega.
        tau_j = modpow(J, 1 << (4 * precision), modulus, kmul, K1)
        AUDIT.check(red(tau_j, 2) == red(J, 2), "C1 Teichmuller residue J")
        AUDIT.check(modpow(tau_j, 16, modulus, kmul, K1) == tau_j,
                    "C1 independent Teichmuller fixed power")
        AUDIT.check(tau_j == red(kmul(ROOTS[1], embed(omega)), modulus),
                    "C1 tau J equals j omega")
        AUDIT.check(modpow(J, 15, 2, kmul, K1) == K1 and
                    all(modpow(J, d, 2, kmul, K1) != K1 for d in (1, 3, 5)),
                    "C1 exact residue order fifteen")
        AUDIT.check(red(kmul(kmul(J, PHI_K), embed(omega)), modulus) ==
                    red(kmul(ROOTS[1], embed(omega)), modulus),
                    "C1 J phi omega anchor")
        print("C1 n", n, "input_digits", precision, "states", 6,
              "distinct_at_n", distinct, "tau_order_mod2", 15)
    upper_count = 0
    for x in KBOX:
        lhs = to_real(kh(x))
        rhs = vs(ktrace(kdelta(x)), edelta(ktrace(x)))
        AUDIT.check(lhs == rhs, "C2 upper typed norm trace delta identity")
        upper_count += 1
    lower_count = 0
    for y in EBOX:
        norm, trace = enorm(y), etrace(y)
        AUDIT.check(norm == etrace(edelta(y)) - delta0(trace),
                    "C2 lower typed norm trace delta identity")
        AUDIT.check(4 * enorm(edelta(y)) ==
                    norm - trace ** 3 + 3 * norm * trace + norm * norm,
                    "C2 norm evolution identity")
        lower_count += 1
    AUDIT.check((upper_count, lower_count) == (81, 9), "C2 complete boxes")
    print("C2 upper_inputs", upper_count, "lower_inputs", lower_count,
          "norm_evolution_inputs", lower_count)


# Integer coefficient polynomials, lowest coefficient first.
def ptrim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def padd(a, b):
    out = [0] * max(len(a), len(b))
    for i, c in enumerate(a):
        out[i] += c
    for i, c in enumerate(b):
        out[i] += c
    return ptrim(out)


def pscale(c, p):
    return ptrim([c * a for a in p])


def psub(a, b):
    return padd(a, pscale(-1, b))


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] += x * y
    return ptrim(out)


def peval(p, x):
    value = 0
    for c in reversed(p):
        value = value * x + c
    return value


def pderivative(p):
    return ptrim([i * p[i] for i in range(1, len(p))] or [0])


def pevenodd(p, residue):
    """Coefficient array of p(2H+residue), without interpolation."""
    if residue == 0:
        return [c << i for i, c in enumerate(p)]
    out = [0] * len(p)
    for i, c in enumerate(p):
        for j in range(i + 1):
            out[j] += c * comb(i, j) * (1 << j)
    return ptrim(out)


def divide_poly(p, denominator):
    return [exact_div(c, denominator, "polynomial coefficient division") for c in p]


def isometry_coefficients(g, label):
    AUDIT.check(len(g) >= 2 and g[1] % 2 == 1, label + " odd linear coefficient")
    AUDIT.check(all(c % 2 == 0 for c in g[2:]), label + " even nonlinear coefficients")


def fixed_polynomial():
    m, w, v, z = [17, 256], [6971, 104976], [1743, 26244], [7843, 118098]
    a = pscale(2187, pmul(m, m))
    gap = psub(w, pscale(16, a))
    b = padd(a, pmul(gap, gap))
    gap = psub(v, pscale(4, b))
    c = padd(pscale(9, b), pscale(3, pmul(gap, gap)))
    gap = psub(z, pscale(2, c))
    return padd(pscale(3, c), pscale(3, pmul(gap, gap)))


def fixed_value(h):
    m, w = 17 + 256 * h, 6971 + 104976 * h
    v, z = 1743 + 26244 * h, 7843 + 118098 * h
    a = 2187 * m * m
    b = a + (w - 16 * a) ** 2
    c = 9 * b + 3 * (v - 4 * b) ** 2
    return 3 * c + 3 * (z - 2 * c) ** 2


def direct_pair(x0, omissions, last_time):
    """Actual integer updates of each current state, including negative states."""
    x = y = x0
    xs, ys = [x], [y]
    first = 0 if x % 2 != y % 2 else None
    for t in range(last_time):
        x = shortcut(x)
        y = delta0(y) if t in omissions else shortcut(y)
        xs.append(x)
        ys.append(y)
        if first is None and x % 2 != y % 2:
            first = t + 1
    return xs, ys, first


def affine_word(word):
    coefficient, constant = 1, 0
    for t, b in enumerate(word):
        coefficient *= 3 if b else 1
        constant = (3 if b else 1) * constant + b * (1 << t)
    modulus = 1 << len(word)
    residue = (-pow(coefficient, -1, modulus) * constant) % modulus
    return residue, coefficient, constant


def bit_lift(g, target, digits):
    value = 0
    for k in range(digits):
        modulus = 1 << (k + 1)
        candidates = [a for a in (value, value + (1 << k))
                      if peval(g, a) % modulus == target % modulus]
        AUDIT.need(len(candidates) == 1, "D3 unique deterministic lifted bit")
        value = candidates[0]
    return value


def correction_word(theta):
    count = len(theta)
    depths = [0] * count
    depths[-1] = 1
    for i in range(count - 2, -1, -1):
        depths[i] = 2 * depths[i + 1] + int(theta[i] == theta[i + 1])
    deadline = 2 * depths[0]
    times = [deadline - 2 * k for k in depths]
    ends = [deadline - k for k in depths]
    last_parity = 1 - theta[-1]
    word = []
    starts = []
    for i, end in enumerate(ends):
        starts.append(len(word))
        parity = (last_parity + count - 1 - i) % 2
        word.extend([parity] * (end - len(word)))
    word.append(1 - last_parity)
    AUDIT.check(len(word) == deadline, "D4 declared word length")
    for start, t, end in zip(starts, times, ends):
        AUDIT.check(start <= t < end, "D4 omission lies in its actual run")
    return word, depths, times, deadline


def word_polynomial(word, times, depths, residue):
    """Use exact affine state formulas, not samples fitted to a polynomial."""
    d = len(word)
    selected = dict(zip(times, depths))
    q = [0]
    affine_coefficient, affine_constant = 1, 0
    local_forms = {}
    for t, b in enumerate(word):
        factor = 3 if b else 1
        if t in selected:
            k = selected[t]
            denominator = 1 << (t + k)
            intercept = exact_div(affine_coefficient * residue + affine_constant
                                  + b * (1 << t), denominator,
                                  "D4 exact affine odd-part intercept")
            slope = exact_div(affine_coefficient * (1 << d), denominator,
                              "D4 exact affine odd-part slope")
            local_forms[t] = (intercept, slope)
            gap = psub([intercept, slope], pscale(1 << k, q))
            q = padd(pscale(factor, q), pmul(gap, gap))
        else:
            q = pscale(factor, q)
        affine_constant = factor * affine_constant + b * (1 << t)
        affine_coefficient *= factor
    return q, local_forms


def part_d():
    omissions = {0, 8, 12, 14}
    word = [1] * 8 + [0] * 4 + [1] * 2 + [0, 1]
    delay_distribution = Counter()
    negative_cases = 0
    for h in range(4096):
        x0 = 4351 + 65536 * h
        predicted = fixed_value(h)
        AUDIT.check(predicted > 0, "D1 strictly positive correction polynomial")
        delay = valuation(predicted)
        xs, ys, first = direct_pair(x0, omissions, 16 + delay)
        AUDIT.check([x % 2 for x in xs[:16]] == word, "D1 actual positive prefix")
        depths = [valuation(xs[t] + xs[t] % 2) for t in sorted(omissions)]
        AUDIT.check(depths == [8, 4, 2, 1], "D1 actual selected depths")
        suffixes = [sum(x % 2 for x in xs[t + 1:16]) % 2 for t in sorted(omissions)]
        AUDIT.check(suffixes == [0, 1, 0, 1], "D1 actual suffix parities")
        AUDIT.check(xs[16] - ys[16] == predicted, "D1 direct difference versus nested polynomial")
        AUDIT.check(predicted % 32 == (12 * h * (7 + 5 * h)) % 32,
                    "D1 low-order polynomial congruence")
        AUDIT.check(first == 16 + delay, "D1 actual first parity difference")
        delay_distribution[delay] += 1
        negative_cases += int(any(y < 0 for y in ys))
    AUDIT.check(sum(delay_distribution.values()) == 4096, "D1 full frozen parameter domain")
    print("D1 inputs", 4096, "actual_delay_distribution", sorted(delay_distribution.items()),
          "negative_modified_cases", negative_cases)

    polynomial = fixed_polynomial()
    AUDIT.check(len(polynomial) - 1 == 16, "D2 exact symbolic degree")
    AUDIT.check(all(c % 4 == 0 for c in polynomial[1:]), "D2 all nonconstant coefficients divisible by four")
    # Cross-check both declared presentations without deriving one from samples.
    for h in range(4096):
        AUDIT.check(peval(polynomial, h) == fixed_value(h), "D2 expansion versus defining expression")
    gs = []
    for r in (0, 1):
        g = divide_poly(pevenodd(polynomial, r), 8)
        isometry_coefficients(g, "D2")
        gs.append(g)
        for k in range(1, 13):
            modulus = 1 << k
            images = {peval(g, h) % modulus for h in range(modulus)}
            AUDIT.check(len(images) == modulus, "D2 complete G finite permutation")
            print("D2 branch", r, "digits", k, "inputs", modulus, "images", len(images))
    print("D2 degree", len(polynomial) - 1, "coefficient_isometries", len(gs))

    witness_hash = sha256()
    input_bits, parameter_bits = [], []
    witnesses = 0
    for length in range(3, 65):
        for r in (0, 1):
            target = 1 << (length - 3)
            digits = length - 2
            hhalf = bit_lift(gs[r], target, digits)
            AUDIT.check(0 <= hhalf < (1 << digits), "D3 least nonnegative lifted representative")
            h = 2 * hhalf + r
            value = peval(polynomial, h)
            AUDIT.check(valuation(value) == length, "D3 exact prescribed valuation")
            x0 = 4351 + 65536 * h
            xs, ys, first = direct_pair(x0, omissions, 16 + length)
            AUDIT.check(xs[16] - ys[16] == value, "D3 actual difference matches polynomial")
            AUDIT.check(first == 16 + length, "D3 actual exact parity delay")
            witness_hash.update(f"{length},{r},{h},{x0}\n".encode("ascii"))
            input_bits.append(x0.bit_length())
            parameter_bits.append(h.bit_length())
            witnesses += 1
    AUDIT.check(witnesses == 124, "D3 complete specified witnesses")
    print("D3 witnesses", witnesses, "L_range", (3, 64), "r_order", (0, 1))
    print("D3 digest_encoding ASCII_decimal_L,r,h,x0_newline_outer_L_inner_r")
    print("D3 witness_sha256", witness_hash.hexdigest())
    print("D3 input_bit_lengths", input_bits)
    print("D3 parameter_bit_lengths", parameter_bits)

    word_count = instance_count = isometry_words = 0
    for count in range(1, 7):
        n_words = n_instances = n_isometries = 0
        delays = Counter()
        deadlines = Counter()
        for theta in product((0, 1), repeat=count):
            actual_word, depths, times, deadline = correction_word(theta)
            residue, _, _ = affine_word(actual_word)
            p, forms = word_polynomial(actual_word, times, depths, residue)
            AUDIT.check(len(p) - 1 == (1 << count), "D4 exact symbolic degree")
            AUDIT.check(all(c % 4 == 0 for c in p[1:]), "D4 nonconstant coefficients divisible by four")
            derivative = pderivative(p)
            AUDIT.check(valuation(peval(derivative, 0)) == 2 and
                        valuation(peval(derivative, 1)) == 2,
                        "D4 derivative valuations at zero and one")
            n1 = sum(theta)
            n0 = count - n1
            coarse = (n0 + 3 * n1) % 8
            if coarse == 0:
                for r in (0, 1):
                    g = divide_poly(pevenodd(p, r), 8)
                    isometry_coefficients(g, "D4")
                n_isometries += 1
            selected = dict(zip(times, depths))
            for h in range(8):
                x0 = residue + (1 << deadline) * h
                AUDIT.need(x0 > 0, "D4 direct original input positive")
                predicted = peval(p, h)
                AUDIT.check(predicted > 0, "D4 positive correction difference")
                delay = valuation(predicted)
                xs, ys, first = direct_pair(x0, set(times), deadline + delay)
                prefix = [x % 2 for x in xs[:deadline]]
                AUDIT.check(prefix == actual_word, "D4 actual Collatz prefix")
                q = 0
                for t, b in enumerate(prefix):
                    AUDIT.check(xs[t] - ys[t] == q * (1 << (deadline - t)),
                                "D4 normalized recurrence versus intermediate direct difference")
                    factor = 3 if b else 1
                    if t in selected:
                        k = selected[t]
                        observed_k = valuation(xs[t] + b)
                        AUDIT.check(observed_k == k and t + 2 * observed_k == deadline,
                                    "D4 actual common deadline and depth")
                        m = exact_div(xs[t] + b, 1 << k, "D4 actual odd part")
                        AUDIT.check(m % 2 == 1 and m == forms[t][0] + forms[t][1] * h,
                                    "D4 actual affine odd part")
                        i = times.index(t)
                        AUDIT.check(sum(prefix[t + 1:]) % 2 == theta[i],
                                    "D4 actual suffix parity")
                        q = factor * q + (m - (1 << k) * q) ** 2
                    else:
                        q *= factor
                AUDIT.check(q > 0 and q == predicted and q == xs[deadline] - ys[deadline],
                            "D4 final polynomial recurrence and direct agreement")
                AUDIT.check(q % 8 == coarse, "D4 exact suffix count modulo eight")
                AUDIT.check(first == deadline + delay, "D4 actual first parity divergence")
                if count % 2:
                    AUDIT.check(delay == 0, "D4 odd number gives zero delay")
                if count == 2:
                    AUDIT.check(delay in (1, 2), "D4 two omissions give one or two")
                if coarse:
                    AUDIT.check(delay == valuation(coarse), "D4 nonzero coarse residue fixes valuation")
                n_instances += 1
                delays[delay] += 1
            n_words += 1
            deadlines[deadline] += 1
        AUDIT.check(n_words == (1 << count) and n_instances == 8 * (1 << count),
                    "D4 full words and instances at N")
        word_count += n_words
        instance_count += n_instances
        isometry_words += n_isometries
        print("D4 N", count, "words", n_words, "instances", n_instances,
              "deadlines", sorted(deadlines.items()), "actual_delays", sorted(delays.items()),
              "words_with_two_coefficient_isometries", n_isometries)
    AUDIT.check((word_count, instance_count, isometry_words) == (126, 1008, 18),
                "D4 all frozen domains and isometry words")
    print("D4 total_words", word_count, "total_instances", instance_count,
          "coefficient_isometries", 2 * isometry_words)


def part_e():
    size_inputs = size_states = 0
    for n in range(1, 33):
        for r in range(1, 9):
            x = (1 << n) * 5 ** r - 1
            for t in range(n + 1):
                expected = (1 << (n - t)) * 3 ** t * 5 ** r - 1
                AUDIT.check(x == expected, "E1 exact actual positive trajectory")
                AUDIT.check(x > 0 and valuation(x + 1) == n - t and
                            valuation(x + 1, 5) == r, "E1 joint exact valuations")
                size_states += 1
                if t < n:
                    AUDIT.check(x % 2 == 1, "E1 actual odd step")
                    nxt = shortcut(x)
                    AUDIT.check(nxt > x, "E1 actual strict growth")
                    x = nxt
            size_inputs += 1
    AUDIT.check(size_inputs == 256 and size_states == 4480, "E1 full finite size domain")
    print("E1 initial_inputs", size_inputs, "observed_states", size_states)
    word_count = instance_count = 0
    for n in range(1, 6):
        n_instances = 0
        for word in product((0, 1), repeat=n):
            residue, coefficient, constant = affine_word(word)
            ones = sum(word)
            explicit_c = sum(b * (1 << t) * 3 ** sum(word[t + 1:])
                             for t, b in enumerate(word))
            AUDIT.check(coefficient == 3 ** ones and constant == explicit_c,
                        "E2 independent affine coefficient formula")
            AUDIT.check(residue == (-pow(3, -ones, 1 << n) * explicit_c) % (1 << n),
                        "E2 parity class formula")
            for r in (1, 2, 3):
                five = 5 ** r
                residues = sorted({0, 1, 2, 4, five - 1})
                for a in residues:
                    k = ((a - residue) * pow(1 << n, -1, five)) % five
                    raw = residue + (1 << n) * k
                    total_modulus = (1 << n) * five
                    x0 = raw if raw else total_modulus
                    AUDIT.check(0 <= raw < total_modulus and 1 <= x0 <= total_modulus,
                                "E2 least positive CRT interval")
                    AUDIT.check(x0 % (1 << n) == residue and x0 % five == a,
                                "E2 both prescribed residues")
                    x = x0
                    observed = []
                    for _ in range(n):
                        observed.append(x % 2)
                        x = shortcut(x)
                    AUDIT.check(tuple(observed) == word, "E2 actual Collatz word")
                    AUDIT.check((1 << n) * x == coefficient * x0 + explicit_c,
                                "E2 actual endpoint affine identity")
                    n_instances += 1
            word_count += 1
        instance_count += n_instances
        AUDIT.check(n_instances == (1 << n) * 14, "E2 distinct residue counts at N")
        print("E2 N", n, "words", 1 << n, "CRT_instances", n_instances)
    AUDIT.check((word_count, instance_count) == (62, 868), "E2 complete domains")
    print("E2 total_words", word_count, "total_CRT_instances", instance_count)


def main():
    print("C-J-RELATION-TOWER-N primary exact audit")
    print("NON-CANONICAL candidate-C on actual execution architecture only")
    print("contract_commit c48a4efca2b040610a8b26a5134ad0e3eb850de8")
    AUDIT.check(sys.version_info[:2] == (3, 12), "CPython 3.12 required")
    AUDIT.check(sys.implementation.name == "cpython", "CPython runtime required")
    for key, value in (("LC_ALL", "C"), ("LANG", "C"), ("TZ", "UTC"),
                       ("PYTHONHASHSEED", "0"), ("PYTHONDONTWRITEBYTECODE", "1")):
        AUDIT.check(os.environ.get(key) == value, "frozen environment " + key)
    if AUDIT.failures:
        print("failures", AUDIT.failures)
        print("undefined_cases", AUDIT.undefined)
        print("FAIL frozen_runtime_not_satisfied_no_scientific_parts_started")
        return 1
    for name, fn in (("A", part_a), ("B", part_b), ("C", part_c),
                     ("D", part_d), ("E", part_e)):
        AUDIT.run(name, fn)
    AUDIT.check(AUDIT.completed == ["A", "B", "C", "D", "E"], "all frozen parts completed")
    print("total_checks", AUDIT.checks)
    print("failures", AUDIT.failures)
    print("undefined_cases", AUDIT.undefined)
    print("completed_parts", ",".join(AUDIT.completed))
    if AUDIT.failures == 0 and AUDIT.undefined == 0 and len(AUDIT.completed) == 5:
        print("PASS all_frozen_A_to_E exact_finite_audit single_implementation_only")
        return 0
    print("FAIL frozen_contract_not_satisfied")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
