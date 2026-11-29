#!/usr/bin/env python3
"""NON-CANONICAL opposition audit. Source authored blind and UNRUN.

Agent: Codex-Relation-Tower-20261130
Contract: c48a4efca2b040610a8b26a5134ad0e3eb850de8
The author did not read the primary implementation before this source freeze.
Five cyclic coefficients implement Z[j], modulo the all-ones relation.
The quadratic levels use separate coordinate arithmetic. Direct trajectories
never use the polynomial prediction as their update rule.
"""

from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import sys


CONTRACT_SHA = "b14ea000267cd36b9801176e518a1947ca342b71e3907d37c7ff864a766346f3"
GAMMAS = (-1, 0, 3)
FAILURES = 0
UNDEFINED = 0
CHECKS = Counter()
COMPLETED = []


class UndefinedArithmetic(Exception):
    pass


def demand(condition, label):
    global FAILURES
    CHECKS[label.split(".")[0]] += 1
    if not condition:
        FAILURES += 1
        if FAILURES <= 30:
            print("VIOLATION", label)
    return condition


def exact_div(value, divisor):
    q, r = divmod(value, divisor)
    if r:
        raise UndefinedArithmetic("nonintegral division by " + str(divisor))
    return q


def valuation(value, prime=2):
    if value == 0:
        raise UndefinedArithmetic("uncapped valuation of zero")
    value = abs(value)
    k = 0
    while value % prime == 0:
        value //= prime
        k += 1
    return k


def capped(values, n):
    result = n
    for value in values:
        if value:
            result = min(result, valuation(value))
    return result


def report(part, start, **fields):
    print(part, " ".join(str(k) + "=" + str(v) for k, v in fields.items()),
          "violations=" + str(FAILURES - start))


# Independent real quadratic arithmetic: a+b*phi, phi^2=phi+1.
def ra(x, y):
    return (x[0] + y[0], x[1] + y[1])


def rn(x):
    return (-x[0], -x[1])


def rs(x, y):
    return ra(x, rn(y))


def rm(x, y):
    a, b = x
    c, d = y
    return (a*c + b*d, a*d + b*c + b*d)


def rz(x, n):
    return (n*x[0], n*x[1])


def rr(x, modulus):
    return tuple(a % modulus for a in x)


def rc(x):
    return (x[0] + x[1], -x[1])


def rt(x):
    return 2*x[0] + x[1]


def rnorm(x):
    a, b = x
    return a*a + a*b - b*b


def rd(x):
    y = rs(rc(x), rm(x, x))
    return tuple(exact_div(a, 2) for a in y)


def rpow(x, exponent, modulus):
    out = (1, 0)
    x = rr(x, modulus)
    while exponent:
        if exponent & 1:
            out = rr(rm(out, x), modulus)
        x = rr(rm(x, x), modulus)
        exponent >>= 1
    return out


# Cyclotomic arithmetic: five cyclic positions; subtract the last position.
def canonical(x):
    shift = x[4]
    return tuple(t - shift for t in x)


OZERO = (0, 0, 0, 0, 0)
OONE = (1, 0, 0, 0, 0)
JROOT = (0, 1, 0, 0, 0)
PHI = (0, 0, -1, -1, 0)
J = (1, 0, 1, 0, 0)


def oa(x, y):
    return tuple(a+b for a, b in zip(x, y))


def oz(x, factor):
    return tuple(factor*a for a in x)


def os(x, y):
    return oa(x, oz(y, -1))


def om(x, y):
    out = [0]*5
    for i, a in enumerate(x):
        for k, b in enumerate(y):
            out[(i+k) % 5] += a*b
    return canonical(out)


def op(x, multiplier):
    out = [0]*5
    for i, a in enumerate(x):
        out[(i*multiplier) % 5] += a
    return canonical(out)


def oc(x):
    return op(x, 4)


def ot(x):
    return oa(x, oc(x))


def onorm(x):
    return om(x, oc(x))


def od(x):
    y = os(op(x, 2), om(x, x))
    return tuple(exact_div(a, 2) for a in y)


def ored(x, modulus):
    return tuple(a % modulus for a in x)


def opow(x, exponent, modulus):
    out = OONE
    x = ored(x, modulus)
    while exponent:
        if exponent & 1:
            out = ored(om(out, x), modulus)
        x = ored(om(x, x), modulus)
        exponent >>= 1
    return out


def embed_real(x):
    return (x[0], 0, -x[1], -x[1], 0)


def extract_real(x):
    if x[1] != 0 or x[2] != x[3] or x[4] != 0:
        raise UndefinedArithmetic("cyclotomic element is not in the real subring")
    return (x[0], -x[2])


ROOTS = tuple(canonical(tuple(int(i == a) for i in range(5))) for a in range(5))
BOXO = tuple(tuple(v)+(0,) for v in product((-1, 0, 1), repeat=4))
BOXR = tuple(product((-1, 0, 1), repeat=2))
SECTION_VALUES = (OZERO,) + ROOTS + tuple(oa(ROOTS[a], ROOTS[b])
                                             for a, b in combinations(range(5), 2))
SECTION = {ored(x, 2): x for x in SECTION_VALUES}


def F(x, gamma):
    reference = SECTION[ored(x, 2)]
    twice = oa(x, reference)
    square = om(twice, twice)
    half_square = tuple(exact_div(t, 2) for t in square)
    return oa(oa(od(x), half_square), oz(od(reference), gamma))


class Base:
    """Coefficient carrier for each independently enumerated quadratic level."""
    def __init__(self, dimension):
        self.dimension = dimension
        self.zero = (0,)*dimension
        self.one = (1,) + (0,)*(dimension-1)

    def add(self, x, y):
        return tuple(a+b for a, b in zip(x, y))

    def scale(self, x, a):
        return tuple(a*b for b in x)

    def sub(self, x, y):
        return self.add(x, self.scale(y, -1))

    def mul(self, x, y):
        return (x[0]*y[0],) if self.dimension == 1 else rm(x, y)

    def red(self, x, modulus):
        return tuple(a % modulus for a in x)

    def elements(self, modulus):
        return tuple(product(range(modulus), repeat=self.dimension))

    def inverse(self, x, modulus):
        if self.dimension == 1:
            return (pow(x[0] % modulus, -1, modulus),)
        denominator = rnorm(x) % modulus
        scalar = pow(denominator, -1, modulus)
        return self.red(self.scale(rc(x), scalar), modulus)


class Quadratic:
    def __init__(self, dimension):
        self.base = Base(dimension)
        self.q = 2**dimension
        self.d = (-1,) if dimension == 1 else (1, 1)
        B = self.base
        self.delta = B.sub(B.one, B.scale(self.d, 4))
        self.reference_coefficient = B.sub(B.one, B.scale(self.d, 2))

    def trace(self, x):
        a, b = x
        return self.base.add(self.base.scale(a, 2), b)

    def norm(self, x):
        a, b = x
        B = self.base
        return B.add(B.add(B.mul(a, a), B.mul(a, b)),
                     B.mul(self.d, B.mul(b, b)))

    def conjugate(self, x):
        a, b = x
        B = self.base
        return (B.add(a, b), B.scale(b, -1))

    def reference(self, x):
        a, b = x
        B = self.base
        return (self.trace(x), B.add(a, B.mul(self.reference_coefficient, b)))

    def reduce(self, x, modulus):
        return tuple(self.base.red(a, modulus) for a in x)

    def orbit(self, x, modulus):
        return min(self.reduce(x, modulus), self.reduce(self.conjugate(x), modulus))


def part_a():
    start = FAILURES
    totals = []
    saved = {}
    for dimension, top_n in ((1, 7), (2, 3)):
        Q = Quadratic(dimension)
        B = Q.base
        if dimension == 2:
            u = om(PHI, JROOT)
            demand(oa(os(om(u, u), u), om(PHI, PHI)) == OZERO,
                   "A.upper_integral_presentation")
            demand(om(os(PHI, OONE), u) == JROOT, "A.upper_basis_comparison")
            demand(oc(u) == os(OONE, u), "A.upper_conjugation")
        layer_total = 0
        for n in range(1, top_n+1):
            modulus = 1 << n
            values = B.elements(modulus)
            norm_groups = Counter()
            pair_groups = defaultdict(list)
            reference_values = set()
            absolute = Counter()
            inverse_delta = B.inverse(Q.delta, modulus)
            domain_count = 0
            for a, b in product(values, repeat=2):
                x = (a, b)
                norm = B.red(Q.norm(x), modulus)
                trace = B.red(Q.trace(x), modulus)
                norm_groups[norm] += 1
                pair_groups[(trace, norm)].append(x)
                readings = tuple(B.red(v, modulus) for v in Q.reference(x))
                reference_values.add(readings)
                r0, r1 = readings
                aa = B.mul(inverse_delta, B.sub(B.mul(Q.reference_coefficient, r0), r1))
                bb = B.mul(inverse_delta, B.sub(B.scale(r1, 2), r0))
                demand(Q.reduce((aa, bb), modulus) == x, "A.reference_inverse")
                if dimension == 2:
                    absolute[rnorm(norm) % modulus] += 1
                domain_count += 1
            demand(domain_count == Q.q**(2*n), "A.complete_domain")
            layer_total += domain_count
            expected_images = {v for v in values if v == B.zero or capped(v, n) % 2 == 0}
            demand(set(norm_groups) == expected_images, "A.norm_image")
            demand(norm_groups[B.zero] == Q.q**(2*(n//2)), "A.zero_fibre")
            nonzero_fibre = (Q.q+1)*Q.q**(n-1)
            for value, count in norm_groups.items():
                if value != B.zero:
                    demand(count == nonzero_fibre, "A.nonzero_fibre")
            demand(norm_groups[B.one] == nonzero_fibre, "A.relative_unit_kernel")
            if dimension == 2:
                demand(absolute[1] == 15*8**(n-1), "A.absolute_unit_kernel")
            for members in pair_groups.values():
                for x in members:
                    v = capped(x[1], n)
                    expected = 2*Q.q**v if n > 2*v else Q.q**(n//2)
                    demand(len(members) == expected, "A.trace_norm_fibre")
            expected_pairs = Q.q**n + ((Q.q-1)*Q.q**n//2)*sum(
                Q.q**(n-1-2*r) for r in range((n-1)//2+1))
            demand(len(pair_groups) == expected_pairs, "A.trace_norm_image_count")
            demand(len(reference_values) == domain_count, "A.reference_images")
            saved[(dimension, n)] = pair_groups
            print("A.fibres", "base_dimension="+str(dimension), "n="+str(n),
                  "inputs="+str(domain_count), "norm_images="+str(len(norm_groups)),
                  "norm_fibre_sizes="+str(sorted(Counter(norm_groups.values()).items())),
                  "trace_norm_images="+str(len(pair_groups)),
                  "trace_norm_fibre_sizes="+str(sorted(Counter(map(len, pair_groups.values())).items())),
                  "reference_images="+str(len(reference_values)),
                  "absolute_unit_kernel="+str(absolute.get(1, "not_applicable")))
        totals.append(layer_total)
        demand(layer_total == (21844 if dimension == 1 else 4368), "A.layer_total")
        box = tuple(product((-1, 0, 1), repeat=dimension))
        identity_cases = 0
        for a, b, c in product(box, repeat=3):
            original = (a, b)
            shifted = (B.sub(a, c), B.add(b, B.scale(c, 2)))
            lhs = B.sub(Q.norm(shifted), Q.norm(original))
            rhs = B.scale(B.mul(Q.delta, B.mul(c, B.add(c, b))), -1)
            demand(lhs == rhs, "A.integral_trace_fibre_identity")
            identity_cases += 1
        demand(identity_cases == (27 if dimension == 1 else 729), "A.identity_domain")
        orbit_cases = 0
        for target_n in range(1, 5 if dimension == 1 else 3):
            source_n = 2*target_n-1
            grouped = saved[(dimension, source_n)]
            for members in grouped.values():
                orbits = {Q.orbit(x, 1 << target_n) for x in members}
                demand(len(orbits) == 1, "A.uniform_orbit_recovery")
                orbit_cases += 1
            demand(bool(grouped), "A.nonempty_orbit_domain")
        for n in range(1, 17):
            scale = 1 << (n-1)
            zero = (B.zero, B.zero)
            witness = (B.scale(B.one, -scale), B.scale(B.one, 2*scale))
            demand(Q.trace(witness) == B.zero, "A.sharp_trace")
            demand(B.red(Q.norm(witness), 1 << (2*n-2)) == B.zero, "A.sharp_norm")
            demand(Q.orbit(witness, 1 << n) != Q.orbit(zero, 1 << n), "A.sharp_distinct_orbits")
        history_cases = 0
        for n in range(2, 17):
            if dimension == 1:
                state = (1 << (n-1), 0)
                for k in range(n):
                    precision = n-k
                    demand(rt(state) % (1 << precision) == 0, "A.lower_hidden_history")
                    history_cases += 1
                    if precision > 1:
                        state = rr(rd(state), 1 << (precision-1))
            else:
                state = (1 << (n-1), 0, 0, 0, 0)
                for k in range(n):
                    precision = n-k
                    demand(ored(ot(state), 1 << precision) == OZERO, "A.upper_hidden_history")
                    history_cases += 1
                    if precision > 1:
                        state = ored(od(state), 1 << (precision-1))
        demand(history_cases == 135, "A.history_domain")
        print("A.auxiliary", dimension, "integral_identity_cases="+str(identity_cases),
              "orbit_output_groups="+str(orbit_cases), "sharpness_cases=16",
              "shrinking_history_cases="+str(history_cases))
    report("A", start, layer_inputs=totals)


def part_b():
    start = FAILURES
    demand(len(SECTION_VALUES) == 16 and len(SECTION) == 16, "B.section_size")
    for anchor in (OZERO, OONE, J):
        demand(SECTION[ored(anchor, 2)] == anchor, "B.section_anchor")
    for x in SECTION_VALUES:
        for root in ROOTS:
            demand(SECTION[ored(om(root, x), 2)] == om(root, x), "B.section_phase")
        for exponent in range(4):
            image = op(x, 2**exponent)
            demand(SECTION[ored(image, 2)] == image, "B.section_galois")
    fibres = Counter(onorm(x) for x in SECTION_VALUES)
    expected = {OZERO: 1, OONE: 5, om(PHI, PHI): 5, os(oz(OONE, 2), PHI): 5}
    demand(dict(fibres) == expected, "B.exact_section_norms")
    scalar_cases = covariance_cases = pair_cases = 0
    for gamma in GAMMAS:
        for n in range(-64, 65):
            demand(F((n, 0, 0, 0, 0), gamma) == (shortcut(n), 0, 0, 0, 0), "B.scalar_collatz")
            scalar_cases += 1
        for x in BOXO:
            fx = F(x, gamma)
            demand(F(op(x, 2), gamma) == op(fx, 2), "B.galois_covariance")
            demand(F(om(JROOT, x), gamma) == om(ROOTS[2], fx), "B.phase_covariance")
            covariance_cases += 1
        for u, v in combinations(ROOTS, 2):
            expected_pair = oa(oa(oz(om(u, u), 2), oz(om(u, v), 3-gamma)), oz(om(v, v), 2))
            demand(F(oa(u, v), gamma) == expected_pair, "B.root_pair_formula")
            pair_cases += 1
    demand(F(J, 0) != F(J, 3), "B.intentional_nonuniqueness")
    demand(scalar_cases == 387 and covariance_cases == 243 and pair_cases == 30,
           "B.first_domains")
    precision_cases = 0
    for x, a, k, gamma in product(BOXO, SECTION_VALUES[1:], range(1, 7), GAMMAS):
        y = oa(x, oz(a, 1 << k))
        difference = os(F(y, gamma), F(x, gamma))
        if difference == OZERO:
            raise UndefinedArithmetic("B exact precision difference unexpectedly zero")
        value = min(valuation(t) for t in difference if t)
        demand(value == k-1, "B.precision_drop")
        precision_cases += 1
    demand(precision_cases == 21870, "B.precision_domain")
    branch_cases = 0
    for gamma in GAMMAS:
        for n in (1, 2):
            modulus = 1 << n
            summary = Counter()
            for reference in SECTION_VALUES:
                images = set()
                tail_count = 0
                for coefficients in product(range(modulus), repeat=4):
                    tail = coefficients + (0,)
                    images.add(ored(F(oa(reference, oz(tail, 2)), gamma), modulus))
                    tail_count += 1
                demand(tail_count == 16**n, "B.branch_domain")
                demand(len(images) == 16**n, "B.branch_permutation")
                summary[len(images)] += 1
                branch_cases += tail_count
            print("B.branch_images", gamma, n, sorted(summary.items()))
    demand(branch_cases == 13056, "B.all_branch_inputs")
    ray_cases = 0
    for n, a, gamma in product(range(-8, 9), range(5), GAMMAS):
        state = oz(ROOTS[a], n)
        scalar = n
        for t in range(5):
            demand(state == oz(ROOTS[((1 << t)*a) % 5], scalar), "B.exact_ray")
            ray_cases += 1
            if t < 4:
                state = F(state, gamma)
                scalar = shortcut(scalar)
    demand(ray_cases == 1275, "B.ray_domain")
    orbit = [J]
    for _ in range(8):
        orbit.append(od(orbit[-1]))
    expected_orbit = [J] + [oz(ROOTS[pow(2, t, 5)], -1) for t in range(1, 9)]
    demand(orbit == expected_orbit, "B.delta_J_eight_iterates")
    tail = orbit[1:5]
    traces = [ot(x) for x in tail]
    norms = [onorm(x) for x in tail]
    demand(len(set(tail)) == 4 and orbit[5:9] == tail, "B.state_period_four")
    demand(len(set(traces)) == 2 and traces[0:2] == traces[2:4], "B.trace_period_two")
    demand(len(set(norms)) == 1, "B.norm_period_one")
    fixed = oz(OONE, -1)
    demand(od(fixed) == fixed, "B.scalar_fixed_point")
    for x in tail:
        demand(x != fixed and onorm(x) == onorm(fixed), "B.norm_blind_cycle")
    print("B.section_norm_fibres", sorted(fibres.items()))
    print("B.nonunique_J", "gamma0="+str(F(J, 0)), "gamma3="+str(F(J, 3)))
    print("B.delta_J_orbit", orbit)
    report("B", start, scalar_cases=scalar_cases, covariance_cases=covariance_cases,
           root_pair_cases=pair_cases, precision_cases=precision_cases,
           branch_inputs=branch_cases, ray_states=ray_cases)


def part_c():
    start = FAILURES
    lift_cases = state_cases = 0
    for n in range(1, 17):
        precision = n+2
        modulus = 1 << precision
        advertised = 1 << n
        # Frobenius-power contraction, independently of a correction Newton solver.
        omega = rpow((-1, 1), 4**precision, modulus)
        omega2 = rr(rm(omega, omega), modulus)
        demand(rr(omega, 2) == (1, 1), "C.omega_initial_residue")
        demand(rr(ra(ra(omega2, omega), (1, 0)), modulus) == (0, 0), "C.omega_polynomial")
        demand(rr(rc(omega), modulus) == omega2, "C.omega_frobenius")
        demand(rr(rd(omega), 1 << (precision-1)) == (0, 0), "C.omega_delta_zero")
        beta = rr(ra((1, 0), rz(omega, 2)), modulus)
        demand(rr(rm(beta, beta), modulus) == rr((-3, 0), modulus), "C.beta_square")
        states = [beta, rr(rs((1, 0), omega), modulus), rr(rn(beta), modulus),
                  rr(rs((1, 0), omega2), modulus), rr(rs(omega, (1, 0)), modulus),
                  rr(rs(omega2, (1, 0)), modulus)]
        successors = (1, 0, 3, 2, 4, 5)
        expected_traces = (0, 3, 0, 3, -3, -3)
        if n >= 2:
            demand(len({rr(x, advertised) for x in states}) == 6, "C.six_distinct_states")
        for index, state in enumerate(states):
            first = rr(rd(state), 1 << (precision-1))
            second = rr(rd(first), advertised)
            demand(rr(first, advertised) == rr(states[successors[index]], advertised), "C.norm_three_transition")
            demand(second == rr(state, advertised), "C.norm_three_two_steps")
            demand(rnorm(state) % advertised == 3 % advertised, "C.norm_three")
            demand(rt(state) % advertised == expected_traces[index] % advertised, "C.norm_three_trace")
            state_cases += 1
        teich_J = opow(J, 16**precision, modulus)
        proposed = om(JROOT, embed_real(omega))
        demand(ored(teich_J, advertised) == ored(proposed, advertised), "C.teich_J_identity")
        demand(opow(teich_J, 15, advertised) == OONE, "C.teich_J_order_divides_15")
        demand(opow(J, 15, 2) == OONE, "C.residue_J_order15")
        for proper in (1, 3, 5):
            demand(opow(J, proper, 2) != OONE, "C.residue_J_proper_order_excluded")
        demand(ored(om(om(J, PHI), embed_real(omega)), advertised) ==
               ored(om(JROOT, embed_real(omega)), advertised), "C.J_phi_omega")
        lift_cases += 1
    for x in BOXO:
        left = onorm(x)
        tx = extract_real(ot(x))
        right = os(ot(od(x)), embed_real(rd(tx)))
        demand(left == right, "C.upper_norm_trace_delta")
    for y in BOXR:
        norm = rnorm(y)
        trace = rt(y)
        delta = rd(y)
        demand(norm == rt(delta) - scalar_delta(trace), "C.lower_norm_trace_delta")
        demand(4*rnorm(delta) == norm-trace**3+3*norm*trace+norm**2,
               "C.norm_delta_polynomial")
    demand(lift_cases == 16 and state_cases == 96, "C.complete_lift_domains")
    demand(len(BOXO) == 81 and len(BOXR) == 9, "C.integral_box_domains")
    report("C", start, lift_precisions=lift_cases, norm_three_states=state_cases,
           upper_integral_inputs=len(BOXO), lower_integral_inputs=len(BOXR))


def shortcut(n):
    # Direct branch test is deliberately separate from the affine prediction.
    return (3*n+1)//2 if n & 1 else n//2


def scalar_delta(n):
    return exact_div(n-n*n, 2)


# Ascending coefficient arrays. All operations are integer-only.
def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def padd(p, q):
    out = [0]*max(len(p), len(q))
    for i, a in enumerate(p):
        out[i] += a
    for i, a in enumerate(q):
        out[i] += a
    return trim(out)


def pscale(p, a):
    return trim([a*v for v in p])


def pmul(p, q):
    out = [0]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    return trim(out)


def peval(p, x, modulus=None):
    out = 0
    for a in reversed(p):
        out = out*x+a
        if modulus is not None:
            out %= modulus
    return out


def affine_compose(p, slope, intercept):
    out = [0]
    for a in reversed(p):
        out = padd(pmul(out, [intercept, slope]), [a])
    return out


def derivative_at(p, x):
    return peval([i*p[i] for i in range(1, len(p))], x)


def fixed_polynomial():
    m, w = [17, 256], [6971, 104976]
    v, z = [1743, 26244], [7843, 118098]
    A = pscale(pmul(m, m), 2187)
    first = padd(w, pscale(A, -16))
    B = padd(A, pmul(first, first))
    second = padd(v, pscale(B, -4))
    C = padd(pscale(B, 9), pscale(pmul(second, second), 3))
    third = padd(z, pscale(C, -2))
    return padd(pscale(C, 3), pscale(pmul(third, third), 3))


def fixed_prediction(h):
    m = 17+256*h
    w = 6971+104976*h
    v = 1743+26244*h
    z = 7843+118098*h
    A = 2187*m*m
    B = A+(w-16*A)**2
    C = 9*B+3*(v-4*B)**2
    return 3*C+3*(z-2*C)**2


def direct_pair(initial, omitted, d, limit):
    x = y = initial
    original = []
    first_difference = None
    at_d = None
    for t in range(limit+1):
        if (x & 1) != (y & 1) and first_difference is None:
            first_difference = t
        if t <= d:
            original.append(x)
        if t == d:
            at_d = (x, y)
        if t >= d and first_difference is not None:
            break
        if t < limit:
            x = shortcut(x)
            y = scalar_delta(y) if t in omitted else shortcut(y)
    return original, at_d, first_difference


def affine_word(bits):
    # Composition numerator, independently checked by direct trajectories.
    ones = 0
    constant = 0
    for t, bit in enumerate(bits):
        constant = (3 if bit else 1)*constant + bit*(1 << t)
        ones += bit
    modulus = 1 << len(bits)
    representative = (-constant*pow(3**ones, -1, modulus)) % modulus
    return representative, ones, constant


def isometry_polynomial(p, residue, label):
    composed = affine_compose(p, 2, residue)
    demand(all(a % 8 == 0 for a in composed), label+".integer_division")
    g = [exact_div(a, 8) for a in composed]
    demand(len(g) > 1 and g[1] % 2 == 1, label+".odd_linear")
    demand(all(a % 2 == 0 for a in g[2:]), label+".even_higher")
    return g


def part_d():
    start = FAILURES
    omitted = {0, 8, 12, 14}
    expected_bits = [1]*8+[0]*4+[1]*2+[0, 1]
    delay_distribution = Counter()
    for h in range(4096):
        initial = 4351+65536*h
        predicted = fixed_prediction(h)
        if predicted <= 0:
            raise UndefinedArithmetic("D1 nonpositive predicted difference")
        delay = valuation(predicted)
        original, at_d, first = direct_pair(initial, omitted, 16, 16+delay)
        bits = [x & 1 for x in original[:16]]
        demand(bits == expected_bits, "D.fixed_prefix")
        demand([valuation(original[t]+bits[t]) for t in sorted(omitted)] == [8, 4, 2, 1], "D.fixed_depths")
        demand([sum(bits[t+1:16]) % 2 for t in sorted(omitted)] == [0, 1, 0, 1], "D.fixed_suffixes")
        demand(at_d is not None and at_d[0]-at_d[1] == predicted, "D.fixed_direct_difference")
        demand(predicted % 32 == 12*h*(7+5*h) % 32, "D.fixed_mod32")
        demand(first == 16+delay, "D.fixed_first_difference")
        if first is not None:
            delay_distribution[first-16] += 1
    demand(sum(delay_distribution.values()) == 4096, "D.fixed_domain")
    print("D1.delay_distribution", sorted(delay_distribution.items()))

    p = fixed_polynomial()
    demand(len(p) == 17, "D.polynomial_degree16")
    demand(all(c % 4 == 0 for c in p[1:]), "D.nonconstant_divisible4")
    gs = [isometry_polynomial(p, r, "D") for r in (0, 1)]
    permutation_inputs = 0
    for r, g in enumerate(gs):
        counts = []
        for k in range(1, 13):
            modulus = 1 << k
            actual = {peval(g, h, modulus) for h in range(modulus)}
            demand(len(actual) == modulus, "D.G_permutation")
            permutation_inputs += modulus
            counts.append(len(actual))
        print("D2.images", r, counts)
    demand(permutation_inputs == 16380, "D.G_domain")

    digest = sha256()
    bit_lengths = []
    witness_count = 0
    for delay in range(3, 65):
        for residue, g in enumerate(gs):
            target = 1 << (delay-3)
            H = 0
            for bit in range(delay-2):
                modulus = 1 << (bit+1)
                choices = [v for v in (H, H+(1 << bit)) if peval(g, v, modulus) == target % modulus]
                demand(len(choices) == 1, "D.unique_bit_lift")
                if len(choices) != 1:
                    raise UndefinedArithmetic("D3 bit lifting not unique")
                H = choices[0]
            demand(0 <= H < (1 << (delay-2)), "D.least_H")
            h = 2*H+residue
            initial = 4351+65536*h
            predicted = peval(p, h)
            demand(predicted == fixed_prediction(h), "D.expanded_polynomial_agreement")
            demand(valuation(predicted) == delay, "D.target_valuation")
            _, at_d, first = direct_pair(initial, omitted, 16, 16+delay)
            demand(at_d[0]-at_d[1] == predicted, "D.witness_direct_difference")
            demand(first == 16+delay, "D.witness_first_difference")
            digest.update((str(delay)+","+str(residue)+","+str(h)+","+str(initial)+"\n").encode("ascii"))
            bit_lengths.append(initial.bit_length())
            witness_count += 1
    demand(witness_count == 124, "D.witness_domain")
    print("D3.witness_encoding ASCII L,r,h,x0 newline; outer L=3..64 inner r=0,1")
    print("D3.witness_sha256", digest.hexdigest())
    print("D3.input_bit_lengths", bit_lengths)

    word_count = direct_count = eligible = 0
    by_n = {}
    for number in range(1, 7):
        local_words = local_inputs = local_eligible = 0
        for theta in product((0, 1), repeat=number):
            depths = [1]*number
            for i in range(number-2, -1, -1):
                depths[i] = 2*depths[i+1] + int(theta[i] == theta[i+1])
            d = 2*depths[0]
            times = [d-2*k for k in depths]
            ends = [d-k for k in depths]
            last_parity = 1-theta[-1]
            bits = []
            previous = 0
            for i, end in enumerate(ends):
                parity = last_parity ^ ((number-1-i) & 1)
                demand(previous <= times[i] < end, "D.selected_inside_run")
                demand(times[i]-previous in (0, 1), "D.selected_offset")
                bits.extend([parity]*(end-previous))
                previous = end
            bits.append(1-last_parity)
            demand(len(bits) == d and ends[-1] == d-1, "D.constructed_word_length")
            demand(tuple(sum(bits[t+1:d]) % 2 for t in times) == theta, "D.constructed_suffix_word")
            a, ones, constant = affine_word(bits)
            time_to_depth = dict(zip(times, depths))
            state_intercept, state_slope = a, 1 << d
            prediction = [0]
            for t, bit in enumerate(bits):
                old = prediction
                prediction = pscale(old, 3 if bit else 1)
                if t in time_to_depth:
                    k = time_to_depth[t]
                    m = [exact_div(state_intercept+bit, 1 << k),
                         exact_div(state_slope, 1 << k)]
                    correction = padd(m, pscale(old, -(1 << k)))
                    prediction = padd(prediction, pmul(correction, correction))
                state_intercept = exact_div((3 if bit else 1)*state_intercept+bit, 2)
                state_slope = exact_div((3 if bit else 1)*state_slope, 2)
            demand(all(c % 4 == 0 for c in prediction[1:]), "D.general_polynomial_coefficients")
            demand(valuation(derivative_at(prediction, 0)) == 2, "D.general_derivative_zero")
            demand(valuation(derivative_at(prediction, 1)) == 2, "D.general_derivative_one")
            expected_mod8 = theta.count(0)+3*theta.count(1)
            if expected_mod8 % 8 == 0:
                for residue in (0, 1):
                    isometry_polynomial(prediction, residue, "D")
                eligible += 1
                local_eligible += 1
            for h in range(8):
                initial = a+(1 << d)*h
                demand(initial > 0, "D.original_positive")
                predicted = peval(prediction, h)
                if predicted <= 0:
                    raise UndefinedArithmetic("D4 nonpositive predicted difference")
                delay = valuation(predicted)
                original, at_d, first = direct_pair(initial, set(times), d, d+delay)
                actual_bits = [x & 1 for x in original[:d]]
                demand(actual_bits == bits, "D.general_prefix")
                actual_depths = [valuation(original[t]+actual_bits[t]) for t in times]
                demand(actual_depths == depths, "D.general_selected_depths")
                demand(all(t+2*k == d for t, k in zip(times, actual_depths)), "D.general_common_deadlines")
                demand(tuple(sum(actual_bits[t+1:d]) % 2 for t in times) == theta, "D.general_suffixes")
                q = 0
                for t, bit in enumerate(actual_bits):
                    before = q
                    q *= 3 if bit else 1
                    if t in time_to_depth:
                        k = time_to_depth[t]
                        m = exact_div(original[t]+bit, 1 << k)
                        q += (m-(1 << k)*before)**2
                demand(at_d[0]-at_d[1] == q == predicted and q > 0, "D.general_three_paths_agree")
                demand(q % 8 == expected_mod8 % 8, "D.general_mod8")
                demand(first == d+delay, "D.general_first_difference")
                if number % 2:
                    demand(delay == 0, "D.odd_number_no_delay")
                if number == 2:
                    demand(delay in (1, 2), "D.two_correction_bound")
                if expected_mod8 % 8:
                    demand(delay == valuation(expected_mod8 % 8), "D.nonzero_mod8_exact")
                direct_count += 1
                local_inputs += 1
            word_count += 1
            local_words += 1
        demand(local_words == 1 << number and local_inputs == 8*(1 << number), "D.word_layer_domain")
        by_n[number] = (local_words, local_inputs, local_eligible)
    demand(word_count == 126 and direct_count == 1008, "D.all_word_domains")
    print("D4.word_input_isometry_counts", sorted(by_n.items()))
    report("D", start, fixed_inputs=4096, permutation_inputs=permutation_inputs,
           target_witnesses=witness_count, suffix_words=word_count,
           actual_word_instances=direct_count, isometry_words=eligible)


def part_e():
    start = FAILURES
    growth_inputs = growth_states = 0
    for N in range(1, 33):
        for r in range(1, 9):
            x = (1 << N)*5**r-1
            for t in range(N+1):
                expected = (1 << (N-t))*3**t*5**r-1
                demand(x == expected and x > 0, "E.growth_exact_state")
                demand(valuation(x+1) == N-t and valuation(x+1, 5) == r, "E.growth_joint_valuations")
                growth_states += 1
                if t < N:
                    demand(x & 1 == 1, "E.growth_odd_prefix")
                    next_x = shortcut(x)
                    demand(next_x > x, "E.strict_growth")
                    x = next_x
            growth_inputs += 1
    demand(growth_inputs == 256 and growth_states == 4480, "E.growth_domains")
    crt_cases = words = 0
    residue_counts = Counter()
    for length in range(1, 6):
        for bits in product((0, 1), repeat=length):
            # The displayed sum is recomputed backwards, not the composition recurrence.
            suffix_ones = 0
            C = 0
            for t in range(length-1, -1, -1):
                C += bits[t]*(1 << t)*3**suffix_ones
                suffix_ones += bits[t]
            modulus2 = 1 << length
            a_word = (-C*pow(3**suffix_ones, -1, modulus2)) % modulus2
            demand((a_word, suffix_ones, C) == affine_word(bits), "E.two_affine_constructions")
            for r in (1, 2, 3):
                modulus5 = 5**r
                residues = sorted({0, 1, 2, 4, modulus5-1})
                demand(len(residues) == (4 if r == 1 else 5), "E.distinct_residue_domain")
                for residue in residues:
                    correction = ((residue-a_word)*pow(modulus2, -1, modulus5)) % modulus5
                    R = a_word+modulus2*correction
                    whole_modulus = modulus2*modulus5
                    initial = whole_modulus if R == 0 else R
                    demand(0 <= R < whole_modulus and 0 < initial <= whole_modulus, "E.CRT_interval")
                    demand(initial % modulus2 == a_word and initial % modulus5 == residue, "E.CRT_residues")
                    x = initial
                    observed = []
                    for _ in range(length):
                        observed.append(x & 1)
                        x = shortcut(x)
                    demand(tuple(observed) == bits, "E.CRT_actual_word")
                    demand(modulus2*x == 3**suffix_ones*initial+C, "E.CRT_affine_identity")
                    crt_cases += 1
                    residue_counts[r] += 1
            words += 1
    demand(words == 62 and crt_cases == 868, "E.CRT_complete_domains")
    print("E.CRT_instances_by_five_precision", sorted(residue_counts.items()))
    report("E", start, growth_inputs=growth_inputs, growth_states=growth_states,
           binary_words=words, CRT_instances=crt_cases)


def main():
    global FAILURES, UNDEFINED
    print("NON-CANONICAL C-J-RELATION-TOWER-N blind opposition audit")
    print("arithmetic=integers cyclic_five_coefficients real_pairs direct_trajectories")
    contract = Path(__file__).with_name("PREREG.md").read_bytes()
    observed = sha256(contract).hexdigest()
    print("contract_sha256", observed)
    if not demand(observed == CONTRACT_SHA, "custody.contract"):
        print("FAIL contract custody mismatch; no scientific domains executed")
        return 1
    for name, operation in (("A", part_a), ("B", part_b), ("C", part_c),
                            ("D", part_d), ("E", part_e)):
        try:
            operation()
            COMPLETED.append(name)
        except Exception as error:
            UNDEFINED += 1
            FAILURES += 1
            print("UNDEFINED", name, type(error).__name__, str(error))
            break
    demand(COMPLETED == ["A", "B", "C", "D", "E"], "completion.all_parts")
    demand(all(CHECKS[name] > 0 for name in "ABCDE"), "completion.nonempty_parts")
    print("completed_parts", COMPLETED)
    print("condition_checks", sorted(CHECKS.items()))
    print("failures="+str(FAILURES))
    print("undefined_cases="+str(UNDEFINED))
    if FAILURES == 0 and UNDEFINED == 0:
        print("PASS all_frozen_domains; one_implementation_one_architecture")
        return 0
    print("FAIL frozen_contract_not_satisfied")
    return 1


if __name__ == "__main__":
    sys.exit(main())
