#!/usr/bin/env python3
"""Blind, exact opposition for C-J-NORM-RENEWAL-TRANSFER-N.

NON-CANONICAL / NO AUTHORITY. Finite results are at most candidate-C.
Authored from the public PREREG and its four proof papers, without reading
verify.py or importing predecessor scientific code. Execution custody belongs
to the frozen contract; static parsing this file does not execute its audit.

The main word path is a weighted sum. The checking path composes branches.
Quadratic arithmetic uses the integral basis (phi, bar(phi)); quartic
arithmetic uses five cyclic coefficients with the last coefficient removed.
Factorization is exhaustive deterministic trial division, with cached proofs.
No multiplicative orders, random choices, floating assertions or network I/O.
"""

from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from hashlib import sha256
from math import comb, gcd, isqrt, prod
import json
import platform
import sys
import traceback


CANDIDATE = "C-J-NORM-RENEWAL-TRANSFER-N"
CONTRACT_COMMIT = "e9b4c85eb4fd40758862804183ca6ff2dafd7732"
CONTRACT_SHA256 = "2873c04817b093d84fb9efa1c59ed2bd702774f9c31fb334c5c091fb461a9d69"
REQUIRED_PARTS = (
    "A1", "A2", "A3", "B", "B1", "B2", "B3", "C1", "C2", "C3",
    "D1", "D2", "D3", "E1", "E2",
)


def emit(label, data):
    print(label + " " + json.dumps(data, sort_keys=True, separators=(",", ":")), flush=True)


class UndefinedOperand(Exception):
    """An explicitly forbidden arithmetic argument, a finite failure."""


class Audit:
    def __init__(self):
        self.part = "BOOT"
        self.checks = Counter()
        self.failures = Counter()
        self.undefined = Counter()
        self.completed = []
        self.first_counterexample = None

    def check(self, condition, claim, witness=None):
        self.checks[self.part] += 1
        if not condition:
            self.failures[self.part] += 1
            if self.first_counterexample is None:
                self.first_counterexample = {
                    "part": self.part,
                    "claim": claim,
                    "witness": repr(witness),
                }
                emit("FIRST_COUNTEREXAMPLE", self.first_counterexample)
        return bool(condition)

    def count(self, name, actual, expected):
        self.check(actual == expected, "mandatory count: " + name,
                   {"actual": actual, "expected": expected})

    def forbidden(self, claim, witness):
        self.undefined[self.part] += 1
        self.check(False, claim, witness)
        raise UndefinedOperand(claim)

    def invoke(self, name, function, *args):
        self.part = name
        result = function(*args)
        self.completed.append(name)
        emit("PART", {
            "name": name,
            "checks": self.checks[name],
            "failures": self.failures[name],
            "undefined": self.undefined[name],
        })
        return result

    def finish(self, disposition):
        emit("AUDIT", {
            "candidate": CANDIDATE,
            "disposition": disposition,
            "status_ceiling": "candidate-C",
            "completed_parts": self.completed,
            "missing_parts": [p for p in REQUIRED_PARTS if p not in self.completed],
            "checks": sum(self.checks.values()),
            "failures": sum(self.failures.values()),
            "undefined": sum(self.undefined.values()),
            "first_counterexample": self.first_counterexample,
            "scope": "frozen finite domains; one local architecture; no Canon authority",
        })


audit = Audit()


def exact_quotient(a, b, claim):
    if b == 0:
        audit.forbidden("zero denominator: " + claim, (a, b))
    q, r = divmod(a, b)
    if r != 0:
        audit.forbidden("nonintegral division: " + claim, (a, b, r))
    return q


def valuation(n, p):
    if n == 0:
        audit.forbidden("valuation of zero", (n, p))
    if p < 2:
        audit.forbidden("invalid valuation base", (n, p))
    n = abs(n)
    e = 0
    while n % p == 0:
        e += 1
        n //= p
    return e


def lcm_int(a, b):
    if a <= 0 or b <= 0:
        audit.forbidden("LCM requires positive inputs", (a, b))
    return (a // gcd(a, b)) * b


def lcm_many(values):
    answer = 1
    for value in values:
        answer = lcm_int(answer, value)
    return answer


def norm_integer(n):
    return n * (n + 1) - 1


def shortcut(n):
    # Python's bit operation gives the residue in {0,1}, also for negative n.
    b = n & 1
    return exact_quotient((3 * n + 1) if b else n, 2, "shortcut")


def actual_path(start, length, positive=True):
    states = [start]
    letters = []
    if positive:
        audit.check(start > 0, "positive initial state", (start, length))
    for t in range(length):
        n = states[-1]
        letters.append("1" if n & 1 else "0")
        next_n = shortcut(n)
        if positive:
            audit.check(next_n > 0, "positive actual successor", (start, t, n, next_n))
        states.append(next_n)
    return tuple(states), "".join(letters)


# Quadratic coordinates are U*phi+V*bar(phi), not (1,phi).
def golden_add(x, y):
    return x[0] + y[0], x[1] + y[1]


def golden_scale(c, x):
    return c * x[0], c * x[1]


def golden_multiply(x, y):
    u, v = x
    a, b = y
    cross = u * b + v * a
    return 2 * u * a - cross + v * b, u * a - cross + 2 * v * b


def golden_norm(x):
    # x*bar(x) has equal coordinates, since 1=phi+bar(phi).
    product = golden_multiply(x, (x[1], x[0]))
    audit.check(product[0] == product[1], "quadratic norm is scalar", (x, product))
    return product[0]


def golden_polar(x, y):
    return golden_norm(golden_add(x, y)) - golden_norm(x) - golden_norm(y)


@dataclass(frozen=True)
class Word:
    text: str
    ell: int
    s: int
    c: int
    d: int
    A: int
    k: int
    U: int
    V: int
    trace: int
    D: int
    E: int

    @property
    def eta(self):
        return self.U, self.V

    @property
    def resultant(self):
        return self.D * self.E


@cache
def weighted_word(text):
    ell = len(text)
    s = text.count("1")
    ones_after = s
    translation = 0
    for position, character in enumerate(text):
        if character == "1":
            ones_after -= 1
            translation += (1 << position) * 3 ** ones_after
    c, d = 3 ** s, 1 << ell
    k = c - d
    A = translation
    D = A * A - A * k - k * k
    return Word(text, ell, s, c, d, A, k, A - k, A, 2 * A - k,
                D, D - 5 * c * d)


def composed_coefficients(text):
    # This path is intentionally separate from the weighted formula.
    numerator_multiplier, denominator, translation = 1, 1, 0
    for letter in text:
        if letter == "1":
            translation = 3 * translation + denominator
            numerator_multiplier *= 3
        denominator *= 2
    return numerator_multiplier, denominator, translation


def binary_words(first, last):
    for ell in range(first, last + 1):
        for code in range(1 << ell):
            yield "" if ell == 0 else format(code, "0" + str(ell) + "b")


def initial_residue(w):
    if w.ell == 0:
        return 0
    return (-pow(w.c, -1, w.d) * w.A) % w.d


def geometric_sum(c, d, r):
    return sum(c ** (r - 1 - q) * d ** q for q in range(r))


class ExactFactors:
    def __init__(self):
        self.sieve_limit = 1
        self.primes = []
        self.cache = {1: ()}
        self.certified_primes = set()
        self.calls = 0

    def prepare_primes(self, limit):
        if limit <= self.sieve_limit:
            return
        # Only a deterministic arithmetic helper grows, never the audit domain.
        limit = max(limit, 2 * self.sieve_limit, 16)
        sieve = bytearray(b"\x01") * (limit + 1)
        sieve[0] = sieve[1] = 0
        for p in range(2, isqrt(limit) + 1):
            if sieve[p]:
                start = p * p
                sieve[start:limit + 1:p] = b"\x00" * ((limit - start) // p + 1)
        self.primes = [p for p in range(2, limit + 1) if sieve[p]]
        self.sieve_limit = limit

    def prove_prime(self, p):
        if p in self.certified_primes:
            return True
        if p < 2:
            return False
        self.prepare_primes(isqrt(p))
        for q in self.primes:
            if q * q > p:
                break
            if p % q == 0:
                return False
        self.certified_primes.add(p)
        return True

    def factor(self, value):
        self.calls += 1
        if value < 1:
            audit.forbidden("factorization requires positive input", value)
        if value not in self.cache:
            self.prepare_primes(isqrt(value))
            remainder = value
            out = []
            for p in self.primes:
                if p * p > remainder:
                    break
                if remainder % p:
                    continue
                exponent = 0
                while remainder % p == 0:
                    remainder //= p
                    exponent += 1
                out.append((p, exponent))
            if remainder > 1:
                # Exhaustion through sqrt(remainder) certifies this factor.
                out.append((remainder, 1))
            self.cache[value] = tuple(out)
        factors = self.cache[value]
        audit.check(prod(p ** e for p, e in factors) == value,
                    "complete factorization reconstructs input", (value, factors))
        audit.check(all(e > 0 and self.prove_prime(p) for p, e in factors),
                    "all reported factors are proved prime", (value, factors))
        audit.check(len({p for p, _ in factors}) == len(factors),
                    "factor exponents are consolidated", (value, factors))
        return dict(factors)


factorizer = ExactFactors()


def check_prime_support(n, factors):
    audit.check(all(p == 5 or p % 5 in (1, 4) for p in factors),
                "norm prime splitting", (n, factors))
    audit.check(factors.get(5, 0) == (1 if n % 5 == 2 else 0),
                "exact ramified valuation", (n, factors.get(5, 0)))


def split_support(factorizations):
    return sorted({p for factors in factorizations for p in factors if p != 5})


def a1_words():
    digest = sha256()
    groups = defaultdict(set)
    total = 0
    by_length = Counter()
    for text in binary_words(0, 12):
        w = weighted_word(text)
        total += 1
        by_length[w.ell] += 1
        case = (w.ell, text or "-")
        audit.check((w.c, w.d, w.A) == composed_coefficients(text),
                    "weighted/composed affine coefficients", case)
        audit.check(w.U >= 0 and w.V >= 0, "positive word cone", (case, w.U, w.V))
        if text:
            audit.check(w.trace > 0 and w.D != 0, "nonempty positive trace/nonzero norm", case)
        else:
            audit.check((w.c, w.d, w.A, w.k, w.trace, w.D) == (1, 1, 0, 0, 0, 0),
                        "empty word tuple", case)
        audit.check(golden_norm(w.eta) == w.D, "word norm in independent basis", case)
        discriminant = 4 * w.D + 5 * w.k * w.k
        audit.check(discriminant == w.trace * w.trace, "word discriminant square", case)
        if discriminant < 0:
            audit.forbidden("negative square-root argument", (case, discriminant))
        root = isqrt(discriminant)
        audit.check(root * root == discriminant and root == w.trace,
                    "nonnegative trace branch", (case, root, w.trace))
        recovered_A = exact_quotient(root + w.k, 2, "recover translation")
        audit.check(recovered_A == w.A, "recover A from length, count and D", case)
        residue = initial_residue(w)
        audit.check(0 <= residue < w.d and (w.c * residue + w.A) % w.d == 0,
                    "initial parity residue", (case, residue))
        start = residue if residue > 0 else w.d
        states, realized = actual_path(start, w.ell)
        audit.check(realized == text, "recover actual full parity word", (case, start, realized))
        audit.check(w.d * states[-1] == w.c * start + w.A, "word actual endpoint", case)
        groups[(w.ell, w.s)].add(w.D)
        digest.update(f"{w.ell},{w.s},{text or '-'},{w.A},{w.D}\n".encode("ascii"))
    for ell in range(13):
        for s in range(ell + 1):
            audit.count(f"distinct D for ({ell},{s})", len(groups[(ell, s)]), comb(ell, s))
        audit.count(f"words of length {ell}", by_length[ell], 1 << ell)
    audit.count("A1 words", total, 8191)
    emit("A1", {"words": total, "length_count_groups": len(groups),
                "by_length": dict(sorted(by_length.items())), "sha256": digest.hexdigest()})


def a2_composition():
    words = list(binary_words(0, 4))
    total = 0
    for u_text in words:
        u = weighted_word(u_text)
        for v_text in words:
            v = weighted_word(v_text)
            w = weighted_word(u_text + v_text)
            case = (u_text or "-", v_text or "-")
            total += 1
            expected = (v.c * u.c, v.d * u.d, v.c * u.A + u.d * v.A)
            audit.check((w.c, w.d, w.A) == expected, "chronological composition", case)
            eta = golden_add(golden_scale(v.c, u.eta), golden_scale(u.d, v.eta))
            audit.check(w.eta == eta, "eta concatenation", case)
            cross = golden_polar(u.eta, v.eta)
            audit.check(w.D == v.c ** 2 * u.D + u.d ** 2 * v.D + v.c * u.d * cross,
                        "polarized concatenation norm", case)
            audit.check(2 * cross == u.trace * v.trace - 5 * u.k * v.k,
                        "trace expression for polarization", case)
    audit.count("A2 input words", len(words), 31)
    audit.count("A2 ordered pairs", total, 961)
    emit("A2", {"words": len(words), "ordered_pairs": total})


def a3_repetitions():
    total = 0
    words = list(binary_words(1, 5))
    for text in words:
        w = weighted_word(text)
        for r in range(1, 7):
            total += 1
            repeated = weighted_word(text * r)
            geometric = geometric_sum(w.c, w.d, r)
            case = (text, r)
            audit.check((repeated.c, repeated.d, repeated.A) ==
                        (w.c ** r, w.d ** r, w.A * geometric),
                        "repeated affine coefficients", case)
            audit.check(repeated.eta == golden_scale(geometric, w.eta),
                        "repeated eta", case)
            audit.check(repeated.D == geometric ** 2 * w.D, "repeated norm", case)
            audit.check((w.c - w.d) * geometric == w.c ** r - w.d ** r,
                        "geometric identity without division", case)
    audit.count("A3 words", len(words), 62)
    audit.count("A3 repetitions", total, 372)
    emit("A3", {"words": len(words), "cases": total})


@dataclass
class History:
    n0: int
    states: tuple
    letters: str
    norms: tuple
    factors: tuple
    returns: dict


def b_histories():
    histories = []
    occurrences = 0
    for n0 in range(1, 257):
        states, letters = actual_path(n0, 32)
        norms = tuple(norm_integer(n) for n in states)
        factorizations = []
        for n, norm in zip(states, norms):
            occurrences += 1
            audit.check(norm >= n * n and norm > 0, "positive norm size", (n0, n, norm))
            factors = factorizer.factor(norm)
            check_prime_support(n, factors)
            factorizations.append(factors)
        audit.count("states in one B history", len(states), 33)
        histories.append(History(n0, states, letters, norms, tuple(factorizations), {}))
    audit.count("B histories", len(histories), 256)
    audit.count("B state occurrences", occurrences, 8448)
    emit("B", {"histories": len(histories), "state_occurrences": occurrences,
               "distinct_norms_factored_so_far": len(factorizer.cache)})
    return histories


def b1_adjacent(histories):
    histogram = Counter()
    total = 0
    for history in histories:
        for i in range(32):
            n = history.states[i]
            g = gcd(history.norms[i], history.norms[i + 1])
            expected = gcd(n - 3, 11) if n % 2 == 0 else gcd(3 * n + 8, 31)
            audit.check(g == expected, "exact adjacent gcd", (history.n0, i, n, g, expected))
            audit.check(g in (1, 11, 31), "adjacent gcd allowed values", (history.n0, i, g))
            histogram[g] += 1
            total += 1
    audit.count("B1 adjacent transitions", total, 8192)
    audit.count("B1 histogram total", sum(histogram.values()), 8192)
    emit("B1", {"transitions": total, "gcd_histogram": dict(sorted(histogram.items()))})


def b2_returns(histories):
    digest = sha256()
    pairs = 0
    categories = Counter({"same": 0, "switch": 0, "ramified": 0, "invalid": 0})
    for history in histories:
        for i in range(32):
            n = history.states[i]
            for j in range(i + 1, 32):
                pairs += 1
                m = history.states[j]
                word = weighted_word(history.letters[i:j])
                g = gcd(history.norms[i], history.norms[j])
                case = (history.n0, i, j, n, m)
                audit.check(word.d * m == word.c * n + word.A, "actual pair affine endpoint", case)
                audit.check(word.D != 0 and word.E != 0, "nonzero resultant factors", case)
                absolute_resultant = abs(word.resultant)
                audit.check(absolute_resultant % g == 0, "pair gcd divides resultant", (case, g))
                audit.check(absolute_resultant < 24 * 81 ** (j - i),
                            "coarse resultant bound", (case, absolute_resultant))
                common = sorted(set(history.factors[i]) & set(history.factors[j]))
                for p in common:
                    e = min(history.factors[i][p], history.factors[j][p])
                    power = p ** e
                    audit.check(e > 0, "positive common prime exponent", (case, p, e))
                    same = (m - n) % p == 0
                    switched = (m + n + 1) % p == 0
                    if p == 5:
                        categories["ramified"] += 1
                        audit.check(e == 1 and same, "ramified same-root case", (case, e))
                        audit.check((m - n) % power == 0 and word.D % power == 0,
                                    "ramified prime power divides D", (case, power, word.D))
                    else:
                        audit.check(same != switched, "exclusive split root classification", (case, p))
                        if same and not switched:
                            categories["same"] += 1
                            audit.check((m - n) % power == 0 and word.D % power == 0,
                                        "same root prime-power bound", (case, power, word.D))
                        elif switched and not same:
                            categories["switch"] += 1
                            audit.check((m + n + 1) % power == 0 and word.E % power == 0,
                                        "switched root prime-power bound", (case, power, word.E))
                        else:
                            categories["invalid"] += 1
                    audit.check(power < 9 ** (j - i + 1), "local prime-power size bound", (case, p, e))
                history.returns[(i, j)] = absolute_resultant
                digest.update(f"{history.n0},{i},{j},{g},{word.D},{word.E}\n".encode("ascii"))
    audit.count("B2 pairs", pairs, 126976)
    audit.count("B2 invalid root events", categories["invalid"], 0)
    audit.check(sum(categories.values()) > 0, "nonempty common-prime domain", dict(categories))
    emit("B2", {"pairs": pairs, "common_prime_power_events": sum(categories.values()),
                "root_categories": dict(categories), "sha256": digest.hexdigest()})


def exponent_tree(exponents):
    if len(exponents) == 1:
        return exponents[0], 0
    midpoint = len(exponents) // 2
    left_max, left_mass = exponent_tree(exponents[:midpoint])
    right_max, right_mass = exponent_tree(exponents[midpoint:])
    return max(left_max, right_max), left_mass + right_mass + min(left_max, right_max)


def lcm_tree(history, lo, hi):
    if hi - lo == 1:
        return history.norms[lo], 1, 1
    mid = (lo + hi) // 2
    left_lcm, left_gcd_product, left_budget = lcm_tree(history, lo, mid)
    right_lcm, right_gcd_product, right_budget = lcm_tree(history, mid, hi)
    cross_budget = lcm_many(history.returns[(i, j)]
                           for i in range(lo, mid) for j in range(mid, hi))
    common = gcd(left_lcm, right_lcm)
    audit.check(cross_budget % common == 0, "node child-LCM gcd divides cross-resultant LCM",
                (history.n0, lo, mid, hi, common))
    return (lcm_int(left_lcm, right_lcm),
            left_gcd_product * right_gcd_product * common,
            left_budget * right_budget * cross_budget)


def b3_trees(histories):
    total = 0
    prime_events = 0
    eligible_size = 0
    triggered_half = 0
    summary = {}
    for length in (2, 4, 8, 16, 32):
        h = length.bit_length() - 1
        audit.check(1 << h == length and h >= 1, "dyadic tree length", length)
        row = {"windows": 0, "max_product_over_lcm_bits": 0, "max_B_tree_bits": 0}
        for history in histories:
            row["windows"] += 1
            total += 1
            case = (history.n0, length)
            factors = history.factors[:length]
            primes = split_support(factors)
            for p in primes:
                prime_events += 1
                exponents = [f.get(p, 0) for f in factors]
                excess = sum(exponents) - max(exponents)
                top_max, tree_mass = exponent_tree(exponents)
                audit.check(top_max == max(exponents) and excess == tree_mass,
                            "balanced tree exponent identity", (case, p, exponents))
                audit.check(p ** excess < 9 ** (length * h),
                            "dyadic recurrence budget", (case, p, excess))
            minimum = min(history.states[:length])
            K = len(primes)
            if K < length:
                eligible_size += 1
                audit.check(minimum ** (2 * (length - K)) <=
                            5 ** (length - K) * 9 ** (K * length * h),
                            "size/diversity inequality", (case, minimum, K))
            if minimum * minimum > 5 * 9 ** (length * h):
                triggered_half += 1
                audit.check(2 * K > length, "strict half-diversity implication", (case, minimum, K))
            P = prod(history.norms[:length])
            Q = lcm_many(history.norms[:length])
            overlap = exact_quotient(P, Q, "product over LCM")
            tree_lcm, tree_gcd_product, tree_budget = lcm_tree(history, 0, length)
            all_pairs = prod(history.returns[(i, j)]
                             for i in range(length) for j in range(i + 1, length))
            audit.check(tree_lcm == Q and tree_gcd_product == overlap,
                        "exact LCM tree identity", case)
            audit.check(tree_budget % overlap == 0, "P/Q divides B_tree", case)
            audit.check(all_pairs % tree_budget == 0, "B_tree divides all-pair product", case)
            pair_count = exact_quotient(length * (length - 1), 2, "pair-count exponent")
            gap_sum = exact_quotient(length * (length * length - 1), 6, "pair-gap exponent")
            audit.check(Q * 24 ** pair_count * 81 ** gap_sum > P,
                        "coarse unconditional LCM inequality", case)
            row["max_product_over_lcm_bits"] = max(row["max_product_over_lcm_bits"], overlap.bit_length())
            row["max_B_tree_bits"] = max(row["max_B_tree_bits"], tree_budget.bit_length())
        audit.count(f"B3 windows at length {length}", row["windows"], 256)
        summary[length] = row
    audit.count("B3 total windows", total, 1280)
    audit.check(prime_events > 0, "nonempty dyadic split-prime domain", prime_events)
    emit("B3", {"windows": total, "split_prime_events": prime_events,
                "K_less_than_L_cases": eligible_size, "strict_size_trigger_cases": triggered_half,
                "by_length": summary})


def c1_repeated_110():
    families = 0
    occurrences = 0
    budget_events = 0
    rows = []
    for R in range(1, 6):
        for m in range(1, 5):
            families += 1
            n0 = 8 ** R * m - 5
            states, letters = actual_path(n0, 3 * R)
            audit.check(letters == "110" * R, "C1 actual repeated 110", (R, m, letters))
            block_factors = []
            for j in range(R):
                occurrences += 1
                expected = 9 ** j * 8 ** (R - j) * m - 5
                audit.check(states[3 * j] == expected, "110 block-start formula", (R, m, j))
                factors = factorizer.factor(norm_integer(states[3 * j]))
                check_prime_support(states[3 * j], factors)
                block_factors.append(factors)
            primes = split_support(block_factors)
            K = len(primes)
            audit.check(10 * K > 3 * R, "110 strict diversity", (R, m, K))
            audit.check(K >= (R + 3) // 4, "110 claimed quarter bound", (R, m, K))
            if R >= 2:
                budget = 19 * 2 ** (R - 2) * 9 ** (4 * (R - 1))
                for p in primes:
                    budget_events += 1
                    exponents = [f.get(p, 0) for f in block_factors]
                    excess = sum(exponents) - max(exponents)
                    audit.check(p ** excess < budget, "110 per-prime recurrence budget",
                                (R, m, p, exponents))
            rows.append((R, m, n0, K))
    audit.count("C1 families", families, 20)
    audit.count("C1 block-start occurrences", occurrences, 60)
    audit.check(budget_events > 0, "nonempty 110 recurrence-budget domain", budget_events)
    emit("C1", {"families": families, "block_start_occurrences": occurrences,
                "split_prime_budget_events": budget_events})
    for row in rows:
        print("C1_ROW " + ",".join(map(str, row)), flush=True)


def c2_input_budget():
    # There is intentionally no factorization call in this domain.
    factor_calls_before = factorizer.calls
    total = 0
    next_words = Counter()
    for R in range(1, 17):
        for m in (1, 3, 5):
            total += 1
            n0 = 8 ** R * m - 5
            states, letters = actual_path(n0, 3 * R + 3)
            audit.check(letters[:3 * R] == "110" * R, "C2 actual repeated prefix", (R, m))
            for j in range(R):
                audit.check(states[3 * j] == 9 ** j * 8 ** (R - j) * m - 5,
                            "C2 block-start formula", (R, m, j))
            audit.check(valuation(n0 + 5, 2) == 3 * R, "exact 110 input precision", (R, m, n0))
            audit.check(n0 >= 8 ** R - 5, "110 positive input lower bound", (R, m, n0))
            following = letters[3 * R:3 * R + 3]
            audit.check(following != "110", "exact 110 repetition termination", (R, m, following))
            next_words[following] += 1
    audit.count("C2 witnesses", total, 48)
    factor_calls = factorizer.calls - factor_calls_before
    audit.count("C2 factorization calls", factor_calls, 0)
    emit("C2", {"witnesses": total, "following_three_bit_histogram": dict(sorted(next_words.items())),
                "factorizations_in_this_domain": factor_calls})


def c3_growth_words():
    growth = [weighted_word(text) for text in binary_words(1, 4)
              if weighted_word(text).c > weighted_word(text).d]
    by_length = Counter(w.ell for w in growth)
    families = 0
    occurrences = 0
    categories = Counter({"same": 0, "switch": 0, "invalid": 0})
    for w in growth:
        for r in (1, 2, 3):
            repeated = weighted_word(w.text * r)
            residue = initial_residue(repeated)
            audit.check(residue > 0, "growth word has positive initial residue", (w.text, r, residue))
            for q in (0, 1):
                families += 1
                n0 = residue + q * repeated.d
                states, letters = actual_path(n0, w.ell * r)
                case = (w.text, r, q, n0)
                audit.check(letters == w.text * r, "actual growth repeated prefix", case)
                audit.check(w.ell * r <= valuation(w.k * n0 + w.A, 2),
                            "growth word input precision bound", case)
                block_states = []
                factors = []
                for j in range(r):
                    occurrences += 1
                    n = states[w.ell * j]
                    numerator = w.c ** j * n0 + w.A * geometric_sum(w.c, w.d, j)
                    audit.check(w.d ** j * n == numerator, "growth block-start affine formula", (case, j))
                    block_states.append(n)
                    factors.append(factorizer.factor(norm_integer(n)))
                    check_prime_support(n, factors[-1])
                for i in range(r):
                    for j in range(i + 1, r):
                        separation = j - i
                        geometric = geometric_sum(w.c, w.d, separation)
                        switched_bound = w.D * geometric * geometric - 5 * w.c ** separation * w.d ** separation
                        common = sorted((set(factors[i]) & set(factors[j])) - {5})
                        for p in common:
                            e = min(factors[i][p], factors[j][p])
                            first, second = block_states[i], block_states[j]
                            same = (second - first) % p == 0
                            switched = (second + first + 1) % p == 0
                            event = (case, i, j, p, e)
                            audit.check(same != switched, "C3 exclusive root classification", event)
                            if same and not switched:
                                categories["same"] += 1
                                audit.check((second - first) % (p ** e) == 0,
                                            "C3 same root lifts to full common power", event)
                                bound = valuation(w.D, p) + valuation(geometric, p)
                                audit.check(e <= bound, "sharp repeated same-root valuation bound", (event, bound))
                            elif switched and not same:
                                categories["switch"] += 1
                                audit.check((second + first + 1) % (p ** e) == 0,
                                            "C3 switched root lifts to full common power", event)
                                bound = valuation(switched_bound, p)
                                audit.check(e <= bound, "repeated switched-root valuation bound", (event, bound))
                            else:
                                categories["invalid"] += 1
    audit.count("C3 growth words", len(growth), 11)
    audit.check(dict(by_length) == {1: 1, 2: 1, 3: 4, 4: 5}, "growth words by length", dict(by_length))
    audit.count("C3 families", families, 66)
    audit.count("C3 block-start occurrences", occurrences, 132)
    audit.count("C3 invalid root events", categories["invalid"], 0)
    # Exposed negative control: removing the root premise must fail.
    control_states, control_word = actual_path(315, 3)
    control = weighted_word("110")
    first_e = valuation(norm_integer(315), 11)
    second_e = valuation(norm_integer(355), 11)
    inappropriate_bound = valuation(control.D, 11) + valuation(geometric_sum(control.c, control.d, 1), 11)
    audit.check(control_word == "110" and control_states[-1] == 355,
                "negative control actual path", (control_states, control_word))
    audit.check(first_e == second_e == 1 and (315 % 11, 355 % 11) == (7, 3),
                "negative control valuations and opposite roots", (first_e, second_e))
    audit.check(min(first_e, second_e) > inappropriate_bound,
                "expected failure after deleting same-root premise", inappropriate_bound)
    emit("C3", {"growth_words": len(growth), "growth_words_by_length": dict(sorted(by_length.items())),
                "families": families, "block_start_occurrences": occurrences,
                "common_split_prime_power_events": sum(categories.values()),
                "root_categories": dict(categories),
                "expected_negative_control": {"input": 315, "output": 355, "prime": 11,
                                              "actual_exponent": 1, "inapplicable_same_root_bound": inappropriate_bound}})


def d1_quadratic_closure():
    reference_zero, reference_one = (1, 0), (0, 1)
    gram = ((golden_polar(reference_zero, reference_zero), golden_polar(reference_zero, reference_one)),
            (golden_polar(reference_one, reference_zero), golden_polar(reference_one, reference_one)))
    determinant = gram[0][0] * gram[1][1] - gram[0][1] * gram[1][0]
    audit.check(gram == ((-2, 3), (3, -2)) and determinant == -5,
                "fixed-reference Gram matrix", (gram, determinant))
    words = [weighted_word(text) for text in binary_words(0, 4)]
    total = 0
    negative_norm_cases = 0
    zero_eta_cases = 0
    for a in range(-8, 9):
        for b in range(-8, 9):
            z = (Fraction(a + b), Fraction(a))
            for w in words:
                total += 1
                case = (a, b, w.text or "-")
                input_norm = golden_norm(z)
                R = golden_polar(z, w.eta)
                numerator = golden_add(golden_scale(w.c, z), w.eta)
                output = (Fraction(numerator[0], w.d), Fraction(numerator[1], w.d))
                output_norm = golden_norm(output)
                output_R = golden_polar(output, w.eta)
                audit.check(output_norm == Fraction(w.c * w.c * input_norm + w.c * R + w.D, w.d * w.d),
                            "closed norm update for fixed eta", case)
                audit.check(output_R == Fraction(w.c * R + 2 * w.D, w.d),
                            "closed polarized update for fixed eta", case)
                R0, R1 = golden_polar(z, reference_zero), golden_polar(z, reference_one)
                next_R0 = golden_polar(output, reference_zero)
                next_R1 = golden_polar(output, reference_one)
                audit.check(next_R0 == Fraction(w.c * R0 - 2 * w.U + 3 * w.V, w.d),
                            "first fixed-reference update", case)
                audit.check(next_R1 == Fraction(w.c * R1 + 3 * w.U - 2 * w.V, w.d),
                            "second fixed-reference update", case)
                audit.check(Fraction(2 * R0 + 3 * R1, 5) == z[0]
                            and Fraction(3 * R0 + 2 * R1, 5) == z[1],
                            "complete inverse in fixed references", case)
                audit.check(5 * input_norm == R0 * R0 + 3 * R0 * R1 + R1 * R1,
                            "input norm from reference readings", case)
                audit.check(5 * output_norm == next_R0 * next_R0 + 3 * next_R0 * next_R1 + next_R1 * next_R1,
                            "output norm from reference readings", case)
                audit.check(R == w.U * R0 + w.V * R1,
                            "fixed readings determine varying polarized term", case)
                negative_norm_cases += int(input_norm < 0)
                zero_eta_cases += int(w.eta == (0, 0))
    audit.count("D1 input/block cases", total, 8959)
    audit.check(negative_norm_cases > 0 and zero_eta_cases > 0,
                "negative norm and zero eta are included", (negative_norm_cases, zero_eta_cases))
    emit("D1", {"cases": total, "input_states": 289, "words": len(words),
                "negative_norm_cases": negative_norm_cases, "zero_eta_cases": zero_eta_cases,
                "gram": gram, "determinant": determinant})


def d2_norm_fibres():
    total = 0
    fibres_by_precision = []
    for k in range(1, 13):
        modulus = 1 << k
        fibres = defaultdict(list)
        oriented = {}
        for n in range(modulus):
            total += 1
            residue = norm_integer(n) % modulus
            fibres[residue].append(n)
            key = residue, n & 1
            audit.check(key not in oriented, "finite norm plus parity is injective", (k, n, key))
            oriented[key] = n
            partner = (-n - 1) % modulus
            audit.check(norm_integer(partner) % modulus == residue and (partner & 1) != (n & 1),
                        "explicit opposite-parity finite fibre", (k, n, partner))
            audit.check(residue & 1 == 1, "finite norm residue is odd", (k, n, residue))
        audit.count(f"W residue count at k={k}", len(fibres), modulus // 2)
        audit.count(f"oriented input count at k={k}", len(oriented), modulus)
        for residue, inputs in fibres.items():
            audit.check(len(inputs) == 2 and (inputs[0] + inputs[1] + 1) % modulus == 0
                        and (inputs[0] & 1) != (inputs[1] & 1),
                        "exactly the declared two-point fibre", (k, residue, inputs))
        fibres_by_precision.append((k, modulus, len(fibres)))
    audit.count("D2 residue inputs", total, 8190)
    symmetric_pairs = 0
    for n in range(0, 4097, 2):
        symmetric_pairs += 1
        partner = -n - 1
        audit.check(norm_integer(n) == norm_integer(partner), "global quadratic fibre", (n, partner))
        difference = norm_integer(shortcut(partner)) - norm_integer(shortcut(n))
        audit.check(difference == n * (2 * n + 1), "next norm fibre difference", (n, difference))
        if n == 0:
            audit.check(shortcut(0) == 0 and shortcut(-1) == -1 and difference == 0,
                        "exceptional fixed fibre without valuation", (n, partner))
        else:
            audit.check(valuation(difference, 2) == valuation(norm_integer(n) + 1, 2),
                        "exact precision of fibre ambiguity", n)
    audit.count("D2 exact symmetry pairs", symmetric_pairs, 2049)
    positive_pairs = 0
    distinct_mod_four = 0
    for k in range(2, 17):
        positive_pairs += 1
        n, partner = 1, (1 << k) - 2
        audit.check(n > 0 and partner > 0 and (n & 1) != (partner & 1)
                    and (norm_integer(n) - norm_integer(partner)) % (1 << k) == 0,
                    "exposed positive finite fibre", (k, n, partner))
        if k >= 3:
            distinct_mod_four += 1
            audit.check(norm_integer(shortcut(n)) % 4 != norm_integer(shortcut(partner)) % 4,
                        "positive fibre distinguishes next norm mod four", (k, n, partner))
    audit.count("D2 positive exposed pairs", positive_pairs, 15)
    audit.count("D2 next-mod-four positive pairs", distinct_mod_four, 14)
    precision_pairs = 0
    for k in range(2, 13):
        for n in range(16):
            precision_pairs += 1
            partner = n + (1 << k)
            audit.check((n & 1) == (partner & 1)
                        and (norm_integer(n) - norm_integer(partner)) % (1 << k) == 0,
                        "same-parity input precision pair", (k, n, partner))
            difference = norm_integer(shortcut(partner)) - norm_integer(shortcut(n))
            audit.check(valuation(difference, 2) == k - 1,
                        "one-digit loss in next norm", (k, n, difference))
    audit.count("D2 same-parity precision pairs", precision_pairs, 176)
    emit("D2", {"residue_inputs": total, "precision_rows_k_inputs_fibres": fibres_by_precision,
                "exact_symmetry_pairs": symmetric_pairs, "positive_exposed_pairs": positive_pairs,
                "next_mod_four_pairs": distinct_mod_four, "same_parity_precision_pairs": precision_pairs})


# In Z[j]/Phi_5, cyclic five-tuples are reduced by subtracting coefficient 4
# from every coefficient. The last entry is always zero after reduction.
def cyclo_reduce(coefficients):
    last = coefficients[4]
    return tuple(coefficients[i] - last for i in range(5))


def cyclo_add(x, y):
    return cyclo_reduce(tuple(a + b for a, b in zip(x, y)))


def cyclo_scale(c, x):
    return cyclo_reduce(tuple(c * a for a in x))


def cyclo_subtract(x, y):
    return cyclo_add(x, cyclo_scale(-1, y))


def cyclo_multiply(x, y):
    coefficients = [0] * 5
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            coefficients[(i + j) % 5] += a * b
    return cyclo_reduce(coefficients)


def cyclo_automorphism(x, exponent):
    coefficients = [0] * 5
    for i, a in enumerate(x):
        coefficients[(i * exponent) % 5] += a
    return cyclo_reduce(coefficients)


def cyclo_halve(x, label):
    return tuple(exact_quotient(a, 2, label) for a in x)


def cyclo_h(x):
    return cyclo_multiply(x, cyclo_automorphism(x, 4))


def cyclo_delta(x):
    return cyclo_halve(cyclo_subtract(cyclo_automorphism(x, 2), cyclo_multiply(x, x)), "quartic delta")


def d3_quartic_obstructions():
    one = (1, 0, 0, 0, 0)
    j = (0, 1, 0, 0, 0)
    j_inverse = cyclo_automorphism(j, 4)
    j_squared = cyclo_multiply(j, j)
    j_cubed = cyclo_multiply(j_squared, j)
    t = cyclo_add(j, j_inverse)
    phi = cyclo_scale(-1, cyclo_add(j_squared, j_cubed))
    seed = cyclo_add(one, cyclo_scale(2, j))
    x = cyclo_multiply(seed, seed)
    y = cyclo_multiply(seed, cyclo_add(one, cyclo_scale(2, j_inverse)))
    audit.check(tuple(a % 2 for a in x) == one and tuple(a % 2 for a in y) == one,
                "equal complete quartic residue one", (x, y))
    audit.check(cyclo_h(x) == cyclo_h(y), "quartic input norms agree", (x, y))
    expected_x = cyclo_add(cyclo_scale(28, one), cyclo_scale(4, t))
    expected_y = cyclo_add(cyclo_scale(50, one), cyclo_scale(13, t))
    gamma_count = 0
    delta_one = cyclo_delta(one)
    for gamma in range(-3, 4):
        gamma_count += 1
        outputs = []
        for value in (x, y):
            shifted = cyclo_add(value, one)
            output = cyclo_add(cyclo_delta(value),
                               cyclo_halve(cyclo_multiply(shifted, shifted), "quartic correction"))
            output = cyclo_add(output, cyclo_scale(gamma, delta_one))
            outputs.append(output)
        hx, hy = map(cyclo_h, outputs)
        audit.check(hx == expected_x and hy == expected_y,
                    "actual predecessor-family output norms", (gamma, hx, hy))
        audit.check(hx != hy, "predecessor full-residue norm closure obstruction", gamma)
    audit.count("D3 gamma witnesses", gamma_count, 7)
    contact_first_norms = []
    contact_first_outputs = []
    expected_contact_norms = (
        cyclo_add(cyclo_scale(3, one), cyclo_scale(2, phi)),
        cyclo_subtract(cyclo_scale(5, one), cyclo_scale(2, phi)),
    )
    for index, second_unit in enumerate((j, j_inverse)):
        first_input, second_input = cyclo_scale(2, one), cyclo_scale(2, second_unit)
        audit.check(all(a % 2 == 0 for a in cyclo_subtract(first_input, second_input)),
                    "contact admitted parity domain", index)
        audit.check(cyclo_h(first_input) == cyclo_scale(4, one)
                    and cyclo_h(second_input) == cyclo_scale(4, one),
                    "contact equal initial norm pair", index)
        numerator = cyclo_add(
            cyclo_multiply(cyclo_add(one, j_squared), first_input),
            cyclo_multiply(cyclo_subtract(one, j_squared), second_input),
        )
        first_output = cyclo_halve(numerator, "admitted arithmetic contact")
        second_output = cyclo_subtract(cyclo_add(first_input, second_input), first_output)
        first_norm, second_norm = cyclo_h(first_output), cyclo_h(second_output)
        audit.check(first_norm == expected_contact_norms[index], "explicit first contact norm", (index, first_norm))
        audit.check(cyclo_add(first_norm, second_norm) == cyclo_scale(8, one),
                    "contact total norm conservation", index)
        contact_first_norms.append(first_norm)
        contact_first_outputs.append(first_output)
    audit.check(contact_first_norms[0] != contact_first_norms[1]
                and contact_first_outputs[0] != contact_first_outputs[1],
                "contact output depends on retained relation", contact_first_norms)
    audit.count("D3 contacts", len(contact_first_norms), 2)
    emit("D3", {"gamma_cases": gamma_count, "contact_cases": len(contact_first_norms),
                "quartic_output_norms_canonical_five_coefficients": [expected_x, expected_y],
                "contact_first_norms_canonical_five_coefficients": contact_first_norms})


def e1_ledgers(histories):
    digest = sha256()
    rows = 0
    categories = Counter({"steps_new_prime": 0, "steps_raise_existing_exponent": 0,
                          "steps_both": 0, "steps_no_new_prime_power": 0})
    for history in histories:
        ledger = 1
        previous_exponents = {}
        for t, (n, norm, factors) in enumerate(zip(history.states, history.norms, history.factors)):
            rows += 1
            old_ledger = ledger
            by_gcd = exact_quotient(norm, gcd(norm, old_ledger), "norm ledger increment")
            ledger = lcm_int(old_ledger, norm)
            delta = exact_quotient(ledger, old_ledger, "LCM ledger increment")
            audit.check(delta == by_gcd, "ledger increment by gcd", (history.n0, t, n))
            all_primes = sorted(set(previous_exponents) | set(factors))
            following_exponents = {
                p: max(previous_exponents.get(p, 0), factors.get(p, 0)) for p in all_primes
            }
            exponent_ledger = prod(p ** e for p, e in following_exponents.items())
            exponent_delta = prod(p ** max(0, factors.get(p, 0) - previous_exponents.get(p, 0))
                                  for p in all_primes)
            audit.check(ledger == exponent_ledger and delta == exponent_delta,
                        "independent prime-exponent ledger", (history.n0, t, n))
            for p in all_primes:
                expected = max(0, factors.get(p, 0) - previous_exponents.get(p, 0))
                audit.check(valuation(delta, p) == expected, "each prime-power increment",
                            (history.n0, t, p, expected))
            introduces = any(p not in previous_exponents for p in factors)
            raises = any(previous_exponents.get(p, 0) > 0 and e > previous_exponents[p]
                         for p, e in factors.items())
            unchanged = delta == 1
            audit.check(unchanged == (not introduces and not raises),
                        "ledger step categories are exhaustive", (history.n0, t))
            categories["steps_new_prime"] += int(introduces)
            categories["steps_raise_existing_exponent"] += int(raises)
            categories["steps_both"] += int(introduces and raises)
            categories["steps_no_new_prime_power"] += int(unchanged)
            digest.update(f"{history.n0},{t},{n},{norm},{ledger},{delta}\n".encode("ascii"))
            previous_exponents = following_exponents
    audit.count("E1 ledger rows", rows, 8448)
    covered = (categories["steps_new_prime"] + categories["steps_raise_existing_exponent"]
               - categories["steps_both"] + categories["steps_no_new_prime_power"])
    audit.count("E1 category union", covered, rows)
    emit("E1", {"rows": rows, "step_categories_include_five": dict(categories),
                "sha256": digest.hexdigest()})


def complete_divisors(factors):
    divisors = [1]
    for p, e in sorted(factors.items()):
        powers = [p ** k for k in range(e + 1)]
        divisors = [d * power for d in divisors for power in powers]
    return sorted(divisors)


def e2_finite_closures():
    inputs = (1, 5, 11, 55, 319, 2151655)
    results = {}
    for B in inputs:
        factors = factorizer.factor(B)
        divisors = complete_divisors(factors)
        audit.check(len(set(divisors)) == len(divisors)
                    and len(divisors) == prod(e + 1 for e in factors.values())
                    and all(B % d == 0 for d in divisors),
                    "complete distinct divisor set", (B, factors))
        from_divisors = set()
        for d in divisors:
            discriminant = 4 * d + 5
            root = isqrt(discriminant)
            if root * root == discriminant and root >= 3 and root % 2:
                n = (root - 1) // 2
                audit.check(n >= 1 and norm_integer(n) == d, "exact positive norm inverse", (B, d, n))
                from_divisors.add(n)
        from_states = {n for n in range(1, isqrt(B) + 1) if B % norm_integer(n) == 0}
        audit.check(from_divisors == from_states, "two constructions of A(B)",
                    (B, sorted(from_divisors), sorted(from_states)))
        closed = all(shortcut(n) in from_divisors for n in from_divisors)
        audit.check(closed == all(shortcut(n) in from_states for n in from_states),
                    "closure truth agrees in both constructions", B)
        results[B] = from_divisors
        if B == 5:
            audit.check(from_divisors == {1, 2} and closed, "B=5 fixed closure certificate", sorted(from_divisors))
        emit("E2_SET", {"B": B, "A": sorted(from_divisors), "closed_under_S": closed})
    supplied = {1, 2, 3, 4, 5, 8}
    B = 2151655
    audit.check(3 in supplied and supplied <= results[B], "exposed certificate subset", sorted(supplied))
    audit.check(all(shortcut(n) in supplied for n in supplied), "exposed certificate is closed", sorted(supplied))
    actual_lcm = lcm_many(norm_integer(n) for n in sorted(supplied))
    audit.check(actual_lcm == B, "exposed certificate norm LCM", actual_lcm)
    cycles = set()
    for start in sorted(supplied):
        order = []
        positions = {}
        n = start
        while n not in positions:
            if n not in supplied:
                audit.forbidden("finite certificate walk left supplied closed set", (start, n))
            positions[n] = len(order)
            order.append(n)
            n = shortcut(n)
        cycle = tuple(order[positions[n]:])
        canonical_cycle = min(cycle[k:] + cycle[:k] for k in range(len(cycle)))
        cycles.add(canonical_cycle)
    audit.check(cycles == {(1, 2)}, "exposed certificate has exactly the supplied cycle", sorted(cycles))
    audit.count("E2 finite closure inputs", len(results), 6)
    emit("E2", {"finite_inputs": len(results), "exposed_R": sorted(supplied),
                "exposed_norm_lcm": actual_lcm, "exposed_cycles": sorted(cycles)})


def run():
    emit("HEADER", {
        "candidate": CANDIDATE,
        "authority": "NON-CANONICAL / NO AUTHORITY",
        "status_ceiling": "candidate-C",
        "implementation": "blind opposition; independently authored standard-library arithmetic",
        "contract_commit": CONTRACT_COMMIT,
        "contract_sha256": CONTRACT_SHA256,
        "python": sys.version,
        "python_implementation": platform.python_implementation(),
        "system": platform.system(),
        "machine": platform.machine(),
        "kernel": platform.release(),
    })
    audit.invoke("A1", a1_words)
    audit.invoke("A2", a2_composition)
    audit.invoke("A3", a3_repetitions)
    histories = audit.invoke("B", b_histories)
    audit.invoke("B1", b1_adjacent, histories)
    audit.invoke("B2", b2_returns, histories)
    audit.invoke("B3", b3_trees, histories)
    audit.invoke("C1", c1_repeated_110)
    audit.invoke("C2", c2_input_budget)
    audit.invoke("C3", c3_growth_words)
    audit.invoke("D1", d1_quadratic_closure)
    audit.invoke("D2", d2_norm_fibres)
    audit.invoke("D3", d3_quartic_obstructions)
    audit.invoke("E1", e1_ledgers, histories)
    audit.invoke("E2", e2_finite_closures)
    audit.part = "FINAL"
    audit.check(tuple(audit.completed) == REQUIRED_PARTS, "all mandatory domains completed", audit.completed)
    audit.check(all(audit.checks[p] > 0 for p in REQUIRED_PARTS), "all mandatory domains nonempty", dict(audit.checks))
    emit("FACTOR_CERTIFICATION", {"factor_calls": factorizer.calls,
                                  "distinct_positive_inputs": len(factorizer.cache),
                                  "distinct_primes_proved": len(factorizer.certified_primes),
                                  "trial_prime_sieve_limit": factorizer.sieve_limit})
    if sum(audit.failures.values()) or sum(audit.undefined.values()):
        audit.finish("FAIL")
        return 1
    audit.finish("PASS")
    return 0


if __name__ == "__main__":
    try:
        exit_code = run()
    except UndefinedOperand as error:
        emit("FINITE_UNDEFINED", {"part": audit.part, "error": str(error)})
        audit.finish("FAIL_INCOMPLETE")
        exit_code = 1
    except Exception as error:
        emit("RUNTIME_STOP", {"part": audit.part, "type": type(error).__name__, "error": str(error)})
        traceback.print_exc()
        audit.finish("STOP")
        exit_code = 2
    sys.exit(exit_code)
