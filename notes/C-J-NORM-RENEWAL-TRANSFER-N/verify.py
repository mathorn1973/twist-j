#!/usr/bin/env python3
"""Exact primary finite audit of C-J-NORM-RENEWAL-TRANSFER-N.

NON-CANONICAL. A passing run is candidate-C on the frozen finite domains.
Contract: e9b4c85eb4fd40758862804183ca6ff2dafd7732, PREREG.md.
Self-contained CPython 3.12 standard library implementation. This source
does not import scientific code, inspect the opposition source, write files,
search multiplicative orders, or use floating arithmetic.

The three digests hash the exact ASCII streams specified by A1, B2 and E1.
C2 deliberately performs no factorization. B and C1/C3 factor only the
specified positive norms; large resultants and LCM budgets are not factored.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from hashlib import sha256
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path
import sys
import traceback


CONTRACT_SHA256 = "2873c04817b093d84fb9efa1c59ed2bd702774f9c31fb334c5c091fb461a9d69"
CONTRACT_BYTES = 17228
CANDIDATE = "C-J-NORM-RENEWAL-TRANSFER-N"


class AuditFailure(Exception):
    """First exact counterexample; no following case is evaluated."""


class Audit:
    def __init__(self) -> None:
        self.checks = 0
        self.failures = 0
        self.undefined = 0

    def fail(self, label: str, **context: object) -> None:
        self.failures += 1
        details = ", ".join(f"{key}={value!r}" for key, value in context.items())
        raise AuditFailure(f"{label}: {details}")

    def require(self, condition: bool, label: str, **context: object) -> None:
        self.checks += 1
        if not condition:
            self.fail(label, **context)

    def equal(self, actual: object, expected: object, label: str,
              **context: object) -> None:
        self.checks += 1
        if actual != expected:
            self.fail(label, actual=actual, expected=expected, **context)

    def divide(self, numerator: int, denominator: int, label: str,
               **context: object) -> int:
        if denominator == 0:
            self.undefined += 1
            self.fail(label, reason="zero denominator", **context)
        quotient, remainder = divmod(numerator, denominator)
        self.equal(remainder, 0, label, numerator=numerator,
                   denominator=denominator, **context)
        return quotient


AUDIT = Audit()


def valuation(n: int, p: int) -> int:
    AUDIT.require(p >= 2, "valuation prime domain", p=p)
    if n == 0:
        AUDIT.undefined += 1
        AUDIT.fail("valuation of zero", p=p)
    n = abs(n)
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def norm_polynomial(n: int) -> int:
    return n * n + n - 1


def shortcut(n: int) -> int:
    b = n % 2
    return AUDIT.divide((3 if b else 1) * n + b, 2,
                        "integer shortcut step", n=n, b=b)


def trajectory(n0: int, steps: int, positive: bool = True
               ) -> tuple[list[int], str]:
    AUDIT.require(steps >= 0, "trajectory length", steps=steps)
    states = [n0]
    bits: list[str] = []
    if positive:
        AUDIT.require(n0 > 0, "positive trajectory input", n0=n0)
    for index in range(steps):
        n = states[-1]
        bits.append(str(n % 2))
        nxt = shortcut(n)
        if positive:
            AUDIT.require(nxt > 0, "positive trajectory state",
                          n0=n0, index=index + 1, state=nxt)
        states.append(nxt)
    return states, "".join(bits)


def binary_words(minimum: int, maximum: int):
    for length in range(minimum, maximum + 1):
        for code in range(1 << length):
            yield "" if length == 0 else format(code, f"0{length}b")


Quadratic = tuple[int | Fraction, int | Fraction]


def qadd(x: Quadratic, y: Quadratic) -> Quadratic:
    return x[0] + y[0], x[1] + y[1]


def qscale(scalar: int | Fraction, x: Quadratic) -> Quadratic:
    return scalar * x[0], scalar * x[1]


def qmul(x: Quadratic, y: Quadratic) -> Quadratic:
    a, b = x
    c, d = y
    return a * c + b * d, a * d + b * c + b * d


def qbar(x: Quadratic) -> Quadratic:
    return x[0] + x[1], -x[1]


def qnorm(x: Quadratic) -> int | Fraction:
    a, b = x
    return a * a + a * b - b * b


def polar(x: Quadratic, y: Quadratic) -> int | Fraction:
    return qnorm(qadd(x, y)) - qnorm(x) - qnorm(y)


@dataclass(frozen=True)
class Word:
    bits: str
    c: int
    d: int
    A: int
    k: int
    U: int
    V: int
    t: int
    D: int
    E: int

    @property
    def eta(self) -> Quadratic:
        return self.A, -self.k

    @property
    def length(self) -> int:
        return len(self.bits)

    @property
    def odd_count(self) -> int:
        return self.bits.count("1")


@cache
def word_data(bits: str) -> Word:
    c, d, A = 1, 1, 0
    for character in bits:
        AUDIT.require(character in "01", "binary word alphabet", word=bits)
        b = int(character)
        scale = 3 if b else 1
        c, d, A = scale * c, 2 * d, scale * A + b * d
    k = c - d
    U, V, t = A - k, A, 2 * A - k
    D = A * A - A * k - k * k
    return Word(bits, c, d, A, k, U, V, t, D, D - 5 * c * d)


def weighted_coefficients(bits: str) -> tuple[int, int, int]:
    positions = [index for index, bit in enumerate(bits) if bit == "1"]
    odd_count = len(positions)
    A = sum((1 << position) * 3 ** (odd_count - rank - 1)
            for rank, position in enumerate(positions))
    return 3 ** odd_count, 1 << len(bits), A


def initial_residue(word: Word) -> int:
    if word.d == 1:
        AUDIT.equal(word.bits, "", "modulus-one word exception")
        return 0
    return (-pow(word.c, -1, word.d) * word.A) % word.d


def geometric_sum(c: int, d: int, repetitions: int) -> int:
    AUDIT.require(repetitions >= 0, "geometric sum length",
                  repetitions=repetitions)
    return sum(c ** (repetitions - 1 - q) * d ** q
               for q in range(repetitions))


class Factorizer:
    """Complete trial division using a reusable certified prime sieve."""

    def __init__(self) -> None:
        self.limit = 1
        self.primes: list[int] = []
        self.memo: dict[int, tuple[tuple[int, int], ...]] = {1: ()}

    def extend(self, needed: int) -> None:
        if needed <= self.limit:
            return
        limit = max(needed, 2 * self.limit, 32)
        flags = bytearray(b"\x01") * (limit + 1)
        flags[0:2] = b"\x00\x00"
        for p in range(2, isqrt(limit) + 1):
            if flags[p]:
                count = (limit - p * p) // p + 1
                flags[p * p:limit + 1:p] = b"\x00" * count
        self.primes = [p for p in range(2, limit + 1) if flags[p]]
        self.limit = limit

    def factor(self, n: int) -> dict[int, int]:
        AUDIT.require(n > 0, "positive factorization input", n=n)
        cached = self.memo.get(n)
        if cached is None:
            self.extend(isqrt(n))
            remainder = n
            factors: list[tuple[int, int]] = []
            for p in self.primes:
                if p * p > remainder:
                    break
                exponent = 0
                while remainder % p == 0:
                    remainder //= p
                    exponent += 1
                if exponent:
                    factors.append((p, exponent))
            # Every prime at most sqrt(the remaining integer) has been
            # exhausted. The remainder is therefore 1 or provably prime.
            if remainder > 1:
                factors.append((remainder, 1))
            cached = tuple(factors)
            self.memo[n] = cached
        AUDIT.equal(prod(p ** e for p, e in cached), n,
                    "factorization reconstruction", n=n)
        AUDIT.require(all(p >= 2 and e >= 1 for p, e in cached),
                      "factorization exponent domain", n=n)
        return dict(cached)


FACTORS = Factorizer()


def factored_norm(n: int) -> tuple[int, dict[int, int]]:
    AUDIT.require(n > 0, "positive norm-line input", n=n)
    W = norm_polynomial(n)
    factors = FACTORS.factor(W)
    AUDIT.require(all(p == 5 or p % 5 in (1, 4) for p in factors),
                  "norm prime classes", n=n, factors=factors)
    AUDIT.equal(factors.get(5, 0), 1 if n % 5 == 2 else 0,
                "ramified norm valuation", n=n)
    return W, factors


def audit_A() -> list[Word]:
    records: list[Word] = []
    codes: dict[tuple[int, int], set[int]] = defaultdict(set)
    group_counts: Counter[tuple[int, int]] = Counter()
    digest = sha256()
    for bits in binary_words(0, 12):
        word = word_data(bits)
        records.append(word)
        context = {"word": bits or "-"}
        AUDIT.equal((word.c, word.d, word.A), weighted_coefficients(bits),
                    "A1 weighted sum versus composition", **context)
        AUDIT.require(word.U >= 0 and word.V >= 0,
                      "A1 positive coefficient cone", **context)
        AUDIT.equal(qnorm(word.eta), word.D, "A1 quadratic norm", **context)
        AUDIT.equal(qadd(qscale(word.U, (0, 1)),
                         qscale(word.V, (1, -1))), word.eta,
                    "A1 reference coordinates", **context)
        if bits:
            AUDIT.require(word.t > 0 and word.D != 0,
                          "A1 positive trace and nonzero norm", **context)
        else:
            AUDIT.equal((word.c, word.d, word.A, word.k, word.t, word.D),
                        (1, 1, 0, 0, 0, 0), "A1 empty word")
        discriminant = 4 * word.D + 5 * word.k * word.k
        AUDIT.equal(discriminant, word.t * word.t,
                    "A1 trace discriminant", **context)
        AUDIT.require(discriminant >= 0, "A1 square root domain", **context)
        root = isqrt(discriminant)
        AUDIT.equal(root * root, discriminant, "A1 exact square", **context)
        recovered_A = AUDIT.divide(root + word.k, 2,
                                   "A1 A inverse parity", **context)
        AUDIT.equal(recovered_A, word.A, "A1 A inverse", **context)
        a = initial_residue(word)
        start = a if a > 0 else word.d
        states, actual = trajectory(start, word.length)
        AUDIT.equal(actual, bits, "A1 inverse itinerary", a=a, **context)
        AUDIT.equal(word.d * states[-1], word.c * start + word.A,
                    "A1 inverse endpoint", **context)
        key = word.length, word.odd_count
        codes[key].add(word.D)
        group_counts[key] += 1
        digest.update(f"{word.length},{word.odd_count},{bits or '-'},"
                      f"{word.A},{word.D}\n".encode("ascii"))
    AUDIT.equal(len(records), 8191, "A1 word count")
    for length in range(13):
        for odd_count in range(length + 1):
            key = length, odd_count
            expected = comb(length, odd_count)
            AUDIT.equal(group_counts[key], expected, "A1 group input count",
                        length=length, odd_count=odd_count)
            AUDIT.equal(len(codes[key]), expected, "A1 distinct norm code",
                        length=length, odd_count=odd_count)
    print(f"A1 words={len(records)} groups={len(codes)} sha256={digest.hexdigest()}")

    short = [word for word in records if word.length <= 4]
    AUDIT.equal(len(short), 31, "A2 word domain")
    pairs = 0
    for u in short:
        for v in short:
            pairs += 1
            uv = word_data(u.bits + v.bits)
            context = {"u": u.bits or "-", "v": v.bits or "-"}
            AUDIT.equal((uv.c, uv.d, uv.A),
                        (v.c * u.c, v.d * u.d, v.c * u.A + u.d * v.A),
                        "A2 chronological affine composition", **context)
            AUDIT.equal(uv.eta, qadd(qscale(v.c, u.eta), qscale(u.d, v.eta)),
                        "A2 polarized argument composition", **context)
            cross = polar(u.eta, v.eta)
            AUDIT.equal(uv.D, v.c * v.c * u.D + u.d * u.d * v.D
                        + v.c * u.d * cross, "A2 polarized norm", **context)
            AUDIT.equal(2 * cross, u.t * v.t - 5 * u.k * v.k,
                        "A2 trace expression for polarization", **context)
    AUDIT.equal(pairs, 961, "A2 pair count")
    print(f"A2 words={len(short)} ordered_pairs={pairs}")

    repetitions = 0
    for word in records:
        if not 1 <= word.length <= 5:
            continue
        for r in range(1, 7):
            repetitions += 1
            repeated = word_data(word.bits * r)
            U = geometric_sum(word.c, word.d, r)
            context = {"word": word.bits, "r": r}
            AUDIT.equal((repeated.c, repeated.d, repeated.A),
                        (word.c ** r, word.d ** r, U * word.A),
                        "A3 repeated coefficients", **context)
            AUDIT.equal(repeated.eta, qscale(U, word.eta),
                        "A3 repeated argument", **context)
            AUDIT.equal(repeated.D, U * U * word.D,
                        "A3 repeated norm", **context)
            AUDIT.equal((word.c - word.d) * U, word.c ** r - word.d ** r,
                        "A3 geometric identity", **context)
    AUDIT.equal(repetitions, 372, "A3 repetition count")
    print(f"A3 word_repetitions={repetitions}")
    return short


@dataclass
class History:
    n0: int
    states: list[int]
    bits: str
    norms: list[int]
    factors: list[dict[int, int]]


@dataclass
class Tree:
    value_lcm: int
    value_product: int
    gcd_product: int
    resultant_budget: int
    maxima: dict[int, int]
    overlap: dict[int, int]


def balanced_tree(history: History, resultants: list[list[int]],
                  lo: int, hi: int) -> Tree:
    if hi - lo == 1:
        return Tree(history.norms[lo], history.norms[lo], 1, 1,
                    history.factors[lo].copy(), {})
    AUDIT.require(hi - lo > 1 and (hi - lo) % 2 == 0,
                  "B3 balanced split", n0=history.n0, lo=lo, hi=hi)
    mid = (lo + hi) // 2
    left = balanced_tree(history, resultants, lo, mid)
    right = balanced_tree(history, resultants, mid, hi)
    shared = gcd(left.value_lcm, right.value_lcm)
    cross_lcm = 1
    for i in range(lo, mid):
        for j in range(mid, hi):
            value = resultants[i][j]
            AUDIT.require(value > 0, "B3 positive cross resultant",
                          n0=history.n0, i=i, j=j)
            cross_lcm = lcm(cross_lcm, value)
    AUDIT.equal(cross_lcm % shared, 0, "B3 node gcd divides cross budget",
                n0=history.n0, lo=lo, hi=hi)
    maxima: dict[int, int] = {}
    overlap: dict[int, int] = {}
    for p in left.maxima.keys() | right.maxima.keys():
        a, b = left.maxima.get(p, 0), right.maxima.get(p, 0)
        maxima[p] = max(a, b)
        overlap[p] = (left.overlap.get(p, 0) + right.overlap.get(p, 0)
                      + min(a, b))
    return Tree(lcm(left.value_lcm, right.value_lcm),
                left.value_product * right.value_product,
                left.gcd_product * right.gcd_product * shared,
                left.resultant_budget * right.resultant_budget * cross_lcm,
                maxima, overlap)


def common_root_case(n: int, m: int, p: int, exponent: int,
                     label: str, **context: object) -> str:
    power = p ** exponent
    same = (m - n) % p == 0
    switched = (m + n + 1) % p == 0
    if p == 5:
        AUDIT.equal(exponent, 1, label + " ramified exponent", **context)
        AUDIT.require(same, label + " ramified same root", **context)
        AUDIT.equal((m - n) % power, 0,
                    label + " ramified prime-power root", **context)
        return "ramified"
    AUDIT.require(same != switched, label + " exactly one root",
                  n=n, m=m, p=p, **context)
    difference = m - n if same else m + n + 1
    AUDIT.equal(difference % power, 0,
                label + " prime-power root", p=p, exponent=exponent, **context)
    return "same" if same else "switch"


def audit_B() -> list[History]:
    histories: list[History] = []
    occurrences = 0
    adjacent = 0
    histogram = {1: 0, 11: 0, 31: 0}
    for n0 in range(1, 257):
        states, bits = trajectory(n0, 32)
        norms: list[int] = []
        factors: list[dict[int, int]] = []
        for n in states:
            W, prime_map = factored_norm(n)
            norms.append(W)
            factors.append(prime_map)
            occurrences += 1
        history = History(n0, states, bits, norms, factors)
        histories.append(history)
        AUDIT.equal(len(states), 33, "B history length", n0=n0)
        for index in range(32):
            adjacent += 1
            n = states[index]
            actual_gcd = gcd(norms[index], norms[index + 1])
            expected = gcd(n - 3, 11) if n % 2 == 0 else gcd(3 * n + 8, 31)
            AUDIT.equal(actual_gcd, expected, "B1 adjacent gcd",
                        n0=n0, index=index, n=n)
            AUDIT.require(actual_gcd in histogram, "B1 allowed gcd",
                          n0=n0, index=index, value=actual_gcd)
            histogram[actual_gcd] += 1
    AUDIT.equal(occurrences, 8448, "B state occurrences")
    AUDIT.equal(adjacent, 8192, "B1 adjacent transition count")
    print(f"B histories={len(histories)} state_occurrences={occurrences}")
    print(f"B1 transitions={adjacent} gcd_histogram="
          + ",".join(f"{g}:{histogram[g]}" for g in (1, 11, 31)))

    digest = sha256()
    pair_count = 0
    common_counts = {"same": 0, "switch": 0, "ramified": 0}
    window_stats = {
        L: {"count": 0, "ratio_bits": 0, "tree_bits": 0,
            "K_lt_L": 0, "high_minimum": 0}
        for L in (2, 4, 8, 16, 32)
    }
    for history in histories:
        n0 = history.n0
        resultants = [[0] * 32 for _ in range(32)]
        for i in range(31):
            for j in range(i + 1, 32):
                pair_count += 1
                word = word_data(history.bits[i:j])
                n, m = history.states[i], history.states[j]
                context = {"n0": n0, "i": i, "j": j}
                AUDIT.equal(word.d * m, word.c * n + word.A,
                            "B2 affine endpoint", **context)
                AUDIT.require(word.D != 0 and word.E != 0,
                              "B2 nonzero resultant factors", **context)
                resultant = abs(word.D * word.E)
                resultants[i][j] = resultant
                shared = gcd(history.norms[i], history.norms[j])
                AUDIT.equal(resultant % shared, 0,
                            "B2 gcd divides resultant", **context)
                common = history.factors[i].keys() & history.factors[j].keys()
                gcd_from_factors = 1
                for p in sorted(common):
                    e = min(history.factors[i][p], history.factors[j][p])
                    power = p ** e
                    gcd_from_factors *= power
                    category = common_root_case(n, m, p, e, "B2", **context)
                    common_counts[category] += 1
                    factor = word.E if category == "switch" else word.D
                    AUDIT.equal(factor % power, 0,
                                "B2 root-aware resultant factor",
                                p=p, e=e, category=category, **context)
                    AUDIT.require(power < 9 ** (j - i + 1),
                                  "B2 prime-power bound", p=p, e=e, **context)
                AUDIT.equal(gcd_from_factors, shared,
                            "B2 gcd factor reconstruction", **context)
                AUDIT.require(resultant < 24 * 81 ** (j - i),
                              "B2 coarse resultant bound", **context)
                digest.update(f"{n0},{i},{j},{shared},{word.D},{word.E}\n"
                              .encode("ascii"))

        for L, stats in window_stats.items():
            stats["count"] += 1
            tree = balanced_tree(history, resultants, 0, L)
            h = L.bit_length() - 1
            AUDIT.equal(1 << h, L, "B3 dyadic length", L=L)
            M = min(history.states[:L])
            split = sorted(p for p in tree.maxima if p != 5)
            K = len(split)
            context = {"n0": n0, "L": L, "M": M, "K": K}
            for p in split:
                exponents = [factors.get(p, 0) for factors in history.factors[:L]]
                E_p = sum(exponents) - max(exponents)
                AUDIT.equal(tree.overlap[p], E_p,
                            "B3 child-max minima identity", p=p, **context)
                AUDIT.require(p ** E_p < 9 ** (L * h),
                              "B3 dyadic recurrence budget", p=p, E_p=E_p,
                              **context)
            if K < L:
                stats["K_lt_L"] += 1
                AUDIT.require(M ** (2 * (L - K))
                              <= 5 ** (L - K) * 9 ** (K * L * h),
                              "B3 size/diversity bound", **context)
            if M * M > 5 * 9 ** (L * h):
                stats["high_minimum"] += 1
                AUDIT.require(2 * K > L, "B3 high-minimum implication", **context)
            P = prod(history.norms[:L])
            Q = lcm(*history.norms[:L])
            AUDIT.equal(tree.value_product, P, "B3 tree product", **context)
            AUDIT.equal(tree.value_lcm, Q, "B3 tree LCM", **context)
            AUDIT.equal(prod(p ** e for p, e in tree.maxima.items()), Q,
                        "B3 prime-exponent LCM", **context)
            ratio = AUDIT.divide(P, Q, "B3 product/LCM integrality", **context)
            AUDIT.equal(tree.gcd_product, ratio,
                        "B3 exact tree aggregation", **context)
            AUDIT.equal(tree.resultant_budget % ratio, 0,
                        "B3 ratio divides tree budget", **context)
            all_pair_product = prod(resultants[i][j]
                                    for i in range(L - 1)
                                    for j in range(i + 1, L))
            AUDIT.equal(all_pair_product % tree.resultant_budget, 0,
                        "B3 tree budget divides pair product", **context)
            exponent_24 = AUDIT.divide(L * (L - 1), 2,
                                       "B3 pair exponent", **context)
            exponent_81 = AUDIT.divide(L * (L * L - 1), 6,
                                       "B3 distance exponent", **context)
            AUDIT.require(Q * 24 ** exponent_24 * 81 ** exponent_81 > P,
                          "B3 coarse LCM lower bound", **context)
            stats["ratio_bits"] = max(stats["ratio_bits"], ratio.bit_length())
            stats["tree_bits"] = max(stats["tree_bits"],
                                     tree.resultant_budget.bit_length())

    AUDIT.equal(pair_count, 126976, "B2 pair count")
    print(f"B2 pairs={pair_count} common_prime_power_events="
          f"{sum(common_counts.values())} same={common_counts['same']} "
          f"switch={common_counts['switch']} ramified={common_counts['ramified']} "
          f"sha256={digest.hexdigest()}")
    for L, stats in window_stats.items():
        AUDIT.equal(stats["count"], 256, "B3 per-length window count", L=L)
        print(f"B3 L={L} windows={stats['count']} "
              f"max_product_over_lcm_bits={stats['ratio_bits']} "
              f"max_tree_budget_bits={stats['tree_bits']} "
              f"K_lt_L_cases={stats['K_lt_L']} "
              f"high_minimum_cases={stats['high_minimum']}")
    windows = sum(stats["count"] for stats in window_stats.values())
    AUDIT.equal(windows, 1280, "B3 total window count")
    print(f"B3 total_windows={windows}")
    return histories


def audit_C(short: list[Word]) -> None:
    families = 0
    occurrences = 0
    prime_budgets = 0
    rows: list[tuple[int, int, int, int]] = []
    for R in range(1, 6):
        for m in range(1, 5):
            families += 1
            n0 = 8 ** R * m - 5
            states, bits = trajectory(n0, 3 * R)
            AUDIT.equal(bits, "110" * R, "C1 actual repeated word", R=R, m=m)
            maps: list[dict[int, int]] = []
            for j in range(R):
                n = states[3 * j]
                AUDIT.equal(n, 9 ** j * 8 ** (R - j) * m - 5,
                            "C1 block-start formula", R=R, m=m, j=j)
                _, factors = factored_norm(n)
                maps.append(factors)
                occurrences += 1
            split = sorted({p for factors in maps for p in factors if p != 5})
            K = len(split)
            AUDIT.require(10 * K > 3 * R, "C1 linear prime diversity",
                          R=R, m=m, K=K)
            AUDIT.require(K >= (R + 3) // 4, "C1 weaker diversity consequence",
                          R=R, m=m, K=K)
            if R >= 2:
                bound = 19 * 2 ** (R - 2) * 9 ** (4 * (R - 1))
                for p in split:
                    prime_budgets += 1
                    exponents = [factors.get(p, 0) for factors in maps]
                    E_p = sum(exponents) - max(exponents)
                    AUDIT.require(p ** E_p < bound, "C1 repeated-word budget",
                                  R=R, m=m, p=p, E_p=E_p)
            rows.append((R, m, n0, K))
    AUDIT.equal(families, 20, "C1 family count")
    AUDIT.equal(occurrences, 60, "C1 block-start occurrence count")
    print(f"C1 families={families} block_start_occurrences={occurrences} "
          f"prime_budget_cases={prime_budgets}")
    print("C1 rows=R,m,n0,K")
    for row in rows:
        print("C1_row " + ",".join(str(value) for value in row))

    witnesses = 0
    for R in range(1, 17):
        for m in (1, 3, 5):
            witnesses += 1
            n0 = 8 ** R * m - 5
            # C2 is intentionally independent of factorization and norms.
            states, bits = trajectory(n0, 3 * R + 3)
            AUDIT.equal(bits[:3 * R], "110" * R,
                        "C2 actual repeated prefix", R=R, m=m)
            for j in range(R):
                AUDIT.equal(states[3 * j], 9 ** j * 8 ** (R - j) * m - 5,
                            "C2 block-start formula", R=R, m=m, j=j)
            AUDIT.equal(valuation(n0 + 5, 2), 3 * R,
                        "C2 exact input precision", R=R, m=m)
            AUDIT.require(n0 >= 8 ** R - 5, "C2 input size", R=R, m=m)
            AUDIT.require(bits[3 * R:3 * R + 3] != "110",
                          "C2 next block differs", R=R, m=m,
                          next_bits=bits[3 * R:3 * R + 3])
    AUDIT.equal(witnesses, 48, "C2 witness count")
    print(f"C2 input_budget_witnesses={witnesses} factorizations=0")

    growth_words = [word for word in short if word.length > 0 and word.c > word.d]
    AUDIT.equal(len(growth_words), 11, "C3 growth-word count")
    families = 0
    occurrences = 0
    block_pairs = 0
    common_counts = {"same": 0, "switch": 0}
    for word in growth_words:
        for r in (1, 2, 3):
            repeated = word_data(word.bits * r)
            a = initial_residue(repeated)
            AUDIT.require(a > 0, "C3 positive repeated-word residue",
                          word=word.bits, r=r, a=a)
            for q in (0, 1):
                families += 1
                n0 = a + q * (1 << (word.length * r))
                context = {"word": word.bits, "r": r, "q": q, "n0": n0}
                states, bits = trajectory(n0, word.length * r)
                AUDIT.equal(bits, word.bits * r, "C3 actual repeated prefix",
                            **context)
                H = word.k * n0 + word.A
                AUDIT.require(H > 0, "C3 positive input displacement", **context)
                AUDIT.require(word.length * r <= valuation(H, 2),
                              "C3 input valuation budget", **context)
                starts: list[int] = []
                maps: list[dict[int, int]] = []
                for j in range(r):
                    numerator = word.c ** j * n0 + word.A * geometric_sum(
                        word.c, word.d, j)
                    expected = AUDIT.divide(numerator, word.d ** j,
                                            "C3 block-start integrality",
                                            j=j, **context)
                    n = states[word.length * j]
                    AUDIT.equal(n, expected, "C3 block-start formula",
                                j=j, **context)
                    starts.append(n)
                    _, factors = factored_norm(n)
                    maps.append(factors)
                    occurrences += 1
                for i in range(r - 1):
                    for j in range(i + 1, r):
                        block_pairs += 1
                        gap = j - i
                        U = geometric_sum(word.c, word.d, gap)
                        common = maps[i].keys() & maps[j].keys()
                        for p in sorted(common):
                            if p == 5:
                                continue
                            e = min(maps[i][p], maps[j][p])
                            category = common_root_case(starts[i], starts[j], p, e,
                                                        "C3", i=i, j=j, **context)
                            AUDIT.require(category in common_counts,
                                          "C3 split-prime category", p=p, **context)
                            common_counts[category] += 1
                            if category == "same":
                                bound = valuation(word.D, p) + valuation(U, p)
                            else:
                                switch_factor = (word.D * U * U
                                                 - 5 * word.c ** gap * word.d ** gap)
                                AUDIT.require(switch_factor != 0,
                                              "C3 nonzero switched factor",
                                              i=i, j=j, p=p, **context)
                                bound = valuation(switch_factor, p)
                            AUDIT.require(e <= bound, "C3 root-aware return bound",
                                          i=i, j=j, p=p, e=e, bound=bound,
                                          category=category, **context)
    AUDIT.equal(families, 66, "C3 family count")
    AUDIT.equal(occurrences, 132, "C3 block-start occurrence count")
    print(f"C3 growth_words={len(growth_words)} families={families} "
          f"block_start_occurrences={occurrences} block_pairs={block_pairs} "
          f"common_prime_power_events={sum(common_counts.values())} "
          f"same={common_counts['same']} switch={common_counts['switch']}")

    exposed, bits = trajectory(315, 3)
    AUDIT.equal(bits, "110", "C3 negative-control actual word")
    AUDIT.equal(exposed[-1], 355, "C3 negative-control endpoint")
    word = word_data("110")
    left_e = valuation(norm_polynomial(315), 11)
    right_e = valuation(norm_polynomial(355), 11)
    AUDIT.equal((left_e, right_e), (1, 1), "C3 negative-control valuations")
    AUDIT.equal((315 % 11, 355 % 11), (7, 3), "C3 negative-control roots")
    AUDIT.equal(common_root_case(315, 355, 11, 1, "C3 exposed"), "switch",
                "C3 negative-control switched root")
    false_bound = valuation(word.D, 11) + valuation(geometric_sum(word.c, word.d, 1), 11)
    AUDIT.require(min(left_e, right_e) > false_bound,
                  "C3 expected failure after deleting same-root premise",
                  e=min(left_e, right_e), false_bound=false_bound)
    print("C3 negative_control input=315 endpoint=355 prime=11 "
          f"roots=7,3 valuations={left_e},{right_e} "
          f"unjustified_same_root_bound={false_bound} expected_failure=1")


Quartic = tuple[int, int, int, int]
O_ZERO: Quartic = (0, 0, 0, 0)
O_ONE: Quartic = (1, 0, 0, 0)
O_J: Quartic = (0, 1, 0, 0)


def oadd(x: Quartic, y: Quartic) -> Quartic:
    return tuple(x[i] + y[i] for i in range(4))


def osub(x: Quartic, y: Quartic) -> Quartic:
    return tuple(x[i] - y[i] for i in range(4))


def oscale(scalar: int, x: Quartic) -> Quartic:
    return tuple(scalar * coefficient for coefficient in x)


def omul(x: Quartic, y: Quartic) -> Quartic:
    coefficients = [0] * 7
    for i in range(4):
        for j in range(4):
            coefficients[i + j] += x[i] * y[j]
    # j^4 = -1-j-j^2-j^3, applied from highest degree downward.
    for degree in range(6, 3, -1):
        leading = coefficients[degree]
        for offset in range(1, 5):
            coefficients[degree - offset] -= leading
        coefficients[degree] = 0
    return tuple(coefficients[:4])


def opower(x: Quartic, exponent: int) -> Quartic:
    AUDIT.require(exponent >= 0, "quartic exponent domain", exponent=exponent)
    answer = O_ONE
    while exponent:
        if exponent & 1:
            answer = omul(answer, x)
        x = omul(x, x)
        exponent //= 2
    return answer


def automorphism(x: Quartic, exponent: int) -> Quartic:
    answer = O_ZERO
    for i, coefficient in enumerate(x):
        answer = oadd(answer, oscale(coefficient, opower(O_J, (i * exponent) % 5)))
    return answer


def ohalf(x: Quartic, label: str) -> Quartic:
    return tuple(AUDIT.divide(coefficient, 2, label, coefficient_index=i)
                 for i, coefficient in enumerate(x))


def hermitian(x: Quartic) -> Quartic:
    return omul(x, automorphism(x, 4))


def delta(x: Quartic) -> Quartic:
    return ohalf(osub(automorphism(x, 2), omul(x, x)), "quartic delta integrality")


def mixed_F(x: Quartic, representative: Quartic, gamma: int) -> Quartic:
    summed = oadd(x, representative)
    correction = ohalf(omul(summed, summed), "quartic correction integrality")
    return oadd(oadd(delta(x), correction), oscale(gamma, delta(representative)))


def audit_D(short: list[Word]) -> None:
    eta0: Quadratic = (0, 1)
    eta1: Quadratic = (1, -1)
    gram = ((polar(eta0, eta0), polar(eta0, eta1)),
            (polar(eta1, eta0), polar(eta1, eta1)))
    AUDIT.equal(gram, ((-2, 3), (3, -2)), "D1 reference Gram matrix")
    determinant = gram[0][0] * gram[1][1] - gram[0][1] * gram[1][0]
    AUDIT.equal(determinant, -5, "D1 Gram determinant")
    cases = 0
    for a in range(-8, 9):
        for b in range(-8, 9):
            z: Quadratic = (a, b)
            N = qnorm(z)
            AUDIT.equal(qmul(z, qbar(z)), (N, 0),
                        "D1 direct field norm", a=a, b=b)
            for word in short:
                cases += 1
                context = {"a": a, "b": b, "word": word.bits or "-"}
                AUDIT.require(word.d != 0, "D1 affine denominator", **context)
                output: Quadratic = (Fraction(word.c * a + word.A, word.d),
                                     Fraction(word.c * b - word.k, word.d))
                R = polar(z, word.eta)
                D = qnorm(word.eta)
                AUDIT.equal(qnorm(output),
                            Fraction(word.c * word.c * N + word.c * R + D,
                                     word.d * word.d),
                            "D1 polarized norm update", **context)
                AUDIT.equal(polar(output, word.eta),
                            Fraction(word.c * R + 2 * D, word.d),
                            "D1 fixed-translation cross update", **context)
                R0, R1 = polar(z, eta0), polar(z, eta1)
                output_R0, output_R1 = polar(output, eta0), polar(output, eta1)
                AUDIT.equal(output_R0,
                            Fraction(word.c * R0 - 2 * word.U + 3 * word.V, word.d),
                            "D1 fixed first reference update", **context)
                AUDIT.equal(output_R1,
                            Fraction(word.c * R1 + 3 * word.U - 2 * word.V, word.d),
                            "D1 fixed second reference update", **context)
                U = Fraction(2 * R0 + 3 * R1, 5)
                V = Fraction(3 * R0 + 2 * R1, 5)
                AUDIT.equal((U, V), (a + b, a),
                            "D1 complete reference inverse", **context)
                AUDIT.equal(qadd(qscale(U, eta0), qscale(V, eta1)), z,
                            "D1 inverse state reconstruction", **context)
                AUDIT.equal(5 * N, R0 * R0 + 3 * R0 * R1 + R1 * R1,
                            "D1 reference norm identity", **context)
    AUDIT.equal(cases, 8959, "D1 input/block count")
    print(f"D1 inputs=289 words={len(short)} input_block_cases={cases} "
          "gram=-2,3;3,-2 determinant=-5")

    residue_inputs = 0
    for k in range(1, 13):
        modulus = 1 << k
        fibres: dict[int, list[int]] = defaultdict(list)
        complete: dict[tuple[int, int], int] = {}
        for n in range(modulus):
            residue_inputs += 1
            w = norm_polynomial(n) % modulus
            AUDIT.require(w % 2 == 1, "D2 odd norm residue", k=k, n=n)
            fibres[w].append(n)
            key = w, n % 2
            AUDIT.require(key not in complete, "D2 norm-plus-parity injective",
                          k=k, n=n, key=key)
            complete[key] = n
        AUDIT.equal(len(fibres), modulus // 2, "D2 image count", k=k)
        AUDIT.equal(len(complete), modulus, "D2 complete reading count", k=k)
        for w, inputs in fibres.items():
            AUDIT.equal(len(inputs), 2, "D2 exact fibre size", k=k, w=w)
            n, m = inputs
            AUDIT.require(n % 2 != m % 2, "D2 opposite-parity fibre", k=k, w=w)
            AUDIT.equal(m, (-n - 1) % modulus,
                        "D2 exact reflected fibre", k=k, w=w)
            AUDIT.require((w, 0) in complete and (w, 1) in complete,
                          "D2 both parity branches", k=k, w=w)
        print(f"D2 k={k} inputs={modulus} W_images={len(fibres)} "
              f"fibre_size=2 parity_images={len(complete)}")
    AUDIT.equal(residue_inputs, 8190, "D2 total residue inputs")

    exact_pairs = 0
    exceptional = 0
    for n in range(0, 4097, 2):
        exact_pairs += 1
        m = -n - 1
        AUDIT.equal(norm_polynomial(n), norm_polynomial(m),
                    "D2 exact norm fibre", n=n)
        next_n, next_m = shortcut(n), shortcut(m)
        difference = norm_polynomial(next_m) - norm_polynomial(next_n)
        AUDIT.equal(difference, n * (2 * n + 1),
                    "D2 exact next-norm difference", n=n)
        if n == 0:
            exceptional += 1
            AUDIT.equal((next_n, next_m, difference), (0, -1, 0),
                        "D2 exceptional fixed pair")
        else:
            AUDIT.equal(valuation(difference, 2), valuation(norm_polynomial(n) + 1, 2),
                        "D2 exact ambiguity precision", n=n)
    AUDIT.equal(exact_pairs, 2049, "D2 exact pair count")
    AUDIT.equal(exceptional, 1, "D2 exceptional pair count")

    positive_pairs = 0
    for k in range(2, 17):
        positive_pairs += 1
        n, m = 1, (1 << k) - 2
        AUDIT.require(n > 0 and m > 0 and n % 2 != m % 2,
                      "D2 positive exposed domain", k=k)
        AUDIT.equal(norm_polynomial(n) % (1 << k), norm_polynomial(m) % (1 << k),
                    "D2 positive current norm equality", k=k)
        if k >= 3:
            AUDIT.require(norm_polynomial(shortcut(n)) % 4
                          != norm_polynomial(shortcut(m)) % 4,
                          "D2 positive next norm distinction", k=k)
    AUDIT.equal(positive_pairs, 15, "D2 exposed positive pair count")

    precision_pairs = 0
    for k in range(2, 13):
        for n in range(16):
            precision_pairs += 1
            m = n + (1 << k)
            AUDIT.equal(n % 2, m % 2, "D2 same input parity", k=k, n=n)
            AUDIT.equal(norm_polynomial(n) % (1 << k),
                        norm_polynomial(m) % (1 << k),
                        "D2 same input norm precision", k=k, n=n)
            difference = norm_polynomial(shortcut(m)) - norm_polynomial(shortcut(n))
            AUDIT.equal(valuation(difference, 2), k - 1,
                        "D2 one-digit loss", k=k, n=n)
    AUDIT.equal(precision_pairs, 176, "D2 same-parity precision pair count")
    print(f"D2 total_inputs={residue_inputs} exact_pairs={exact_pairs} "
          f"zero_exceptions={exceptional} positive_pairs={positive_pairs} "
          f"same_parity_precision_pairs={precision_pairs}")

    AUDIT.equal(opower(O_J, 5), O_ONE, "D3 fifth-root relation")
    root_sum = O_ZERO
    for exponent in range(5):
        root_sum = oadd(root_sum, opower(O_J, exponent))
    AUDIT.equal(root_sum, O_ZERO, "D3 cyclotomic relation")
    inverse_j = opower(O_J, 4)
    t = oadd(O_J, inverse_j)
    phi = oscale(-1, oadd(opower(O_J, 2), opower(O_J, 3)))
    AUDIT.equal(omul(phi, phi), oadd(phi, O_ONE), "D3 golden embedding")
    linear = oadd(O_ONE, oscale(2, O_J))
    x = omul(linear, linear)
    y = omul(linear, oadd(O_ONE, oscale(2, inverse_j)))
    AUDIT.equal(tuple(value % 2 for value in x), O_ONE, "D3 complete residue x")
    AUDIT.equal(tuple(value % 2 for value in y), O_ONE, "D3 complete residue y")
    AUDIT.equal(hermitian(x), hermitian(y), "D3 equal input upper norm")
    expected_x = oadd(oscale(28, O_ONE), oscale(4, t))
    expected_y = oadd(oscale(50, O_ONE), oscale(13, t))
    gamma_count = 0
    for gamma in range(-3, 4):
        gamma_count += 1
        output_x = mixed_F(x, O_ONE, gamma)
        output_y = mixed_F(y, O_ONE, gamma)
        actual_x, actual_y = hermitian(output_x), hermitian(output_y)
        AUDIT.equal(actual_x, expected_x, "D3 mixed x norm", gamma=gamma)
        AUDIT.equal(actual_y, expected_y, "D3 mixed y norm", gamma=gamma)
        AUDIT.require(actual_x != actual_y, "D3 mixed norm obstruction", gamma=gamma)
    AUDIT.equal(gamma_count, 7, "D3 gamma count")
    print(f"D3 gamma_cases={gamma_count} upper_norm_x={expected_x} "
          f"upper_norm_y={expected_y}")

    rho = opower(O_J, 2)
    first_outputs: list[Quartic] = []
    contact_norms: list[Quartic] = []
    for y_input, expected in (
        (oscale(2, O_J), oadd(oscale(3, O_ONE), oscale(2, phi))),
        (oscale(2, inverse_j), osub(oscale(5, O_ONE), oscale(2, phi))),
    ):
        x_input = oscale(2, O_ONE)
        AUDIT.require(all(value % 2 == 0 for value in osub(x_input, y_input)),
                      "D3 admitted contact domain")
        AUDIT.equal((hermitian(x_input), hermitian(y_input)),
                    (oscale(4, O_ONE), oscale(4, O_ONE)),
                    "D3 equal contact input norms")
        numerator = oadd(omul(oadd(O_ONE, rho), x_input),
                         omul(osub(O_ONE, rho), y_input))
        first = ohalf(numerator, "D3 contact integrality")
        second = osub(oadd(x_input, y_input), first)
        first_norm = hermitian(first)
        AUDIT.equal(first_norm, expected, "D3 contact first norm")
        AUDIT.equal(oadd(first_norm, hermitian(second)), oscale(8, O_ONE),
                    "D3 contact total norm")
        first_outputs.append(first)
        contact_norms.append(first_norm)
    AUDIT.require(first_outputs[0] != first_outputs[1], "D3 distinct contact outputs")
    AUDIT.require(contact_norms[0] != contact_norms[1], "D3 distinct contact norms")
    print(f"D3 contact_cases=2 first_norms={contact_norms} total_norm=8")


def positive_divisors(n: int) -> list[int]:
    factors = FACTORS.factor(n)
    divisors = [1]
    for p, exponent in sorted(factors.items()):
        old = divisors[:]
        for e in range(1, exponent + 1):
            divisors.extend(value * p ** e for value in old)
    divisors.sort()
    AUDIT.equal(len(divisors), prod(e + 1 for e in factors.values()),
                "E2 divisor cardinality", n=n)
    AUDIT.equal(len(set(divisors)), len(divisors), "E2 distinct divisors", n=n)
    AUDIT.require(all(n % value == 0 for value in divisors),
                  "E2 exact divisors", n=n)
    return divisors


def audit_E(histories: list[History]) -> None:
    digest = sha256()
    rows = 0
    new_prime_steps = 0
    raised_exponent_steps = 0
    overlap_steps = 0
    quiet_steps = 0
    for history in histories:
        maximum: dict[int, int] = {}
        ledger = 1
        for index, (n, W, factors) in enumerate(zip(
                history.states, history.norms, history.factors, strict=True)):
            rows += 1
            context = {"n0": history.n0, "t": index, "n": n}
            old_ledger = ledger
            arithmetic_lcm = lcm(old_ledger, W)
            next_maximum = maximum.copy()
            for p, exponent in factors.items():
                next_maximum[p] = max(maximum.get(p, 0), exponent)
            factor_lcm = prod(p ** e for p, e in next_maximum.items())
            AUDIT.equal(factor_lcm, arithmetic_lcm,
                        "E1 independent LCM constructions", **context)
            increment = AUDIT.divide(arithmetic_lcm, old_ledger,
                                     "E1 ledger quotient", **context)
            expected_increment = AUDIT.divide(W, gcd(W, old_ledger),
                                              "E1 norm/gcd quotient", **context)
            AUDIT.equal(increment, expected_increment,
                        "E1 exact ledger increment", **context)
            prime_increment = 1
            for p in maximum.keys() | factors.keys():
                expected_e = max(0, factors.get(p, 0) - maximum.get(p, 0))
                AUDIT.equal(valuation(increment, p), expected_e,
                            "E1 increment valuation", p=p, **context)
                prime_increment *= p ** expected_e
            AUDIT.equal(prime_increment, increment,
                        "E1 complete increment reconstruction", **context)
            has_new = any(p not in maximum for p in factors)
            has_raise = any(p in maximum and e > maximum[p]
                            for p, e in factors.items())
            quiet = increment == 1
            AUDIT.equal(quiet, not (has_new or has_raise),
                        "E1 exhaustive step categories", **context)
            new_prime_steps += int(has_new)
            raised_exponent_steps += int(has_raise)
            overlap_steps += int(has_new and has_raise)
            quiet_steps += int(quiet)
            ledger = arithmetic_lcm
            maximum = next_maximum
            digest.update(f"{history.n0},{index},{n},{W},{ledger},{increment}\n"
                          .encode("ascii"))
    AUDIT.equal(rows, 8448, "E1 ledger row count")
    AUDIT.equal(new_prime_steps + raised_exponent_steps - overlap_steps + quiet_steps,
                rows, "E1 category inclusion-exclusion")
    print(f"E1 rows={rows} new_prime_steps={new_prime_steps} "
          f"raised_existing_exponent_steps={raised_exponent_steps} "
          f"overlap_steps={overlap_steps} no_new_prime_power_steps={quiet_steps} "
          f"sha256={digest.hexdigest()}")

    certificates = 0
    for B in (1, 5, 11, 55, 319, 2151655):
        certificates += 1
        from_divisors: set[int] = set()
        for divisor in positive_divisors(B):
            discriminant = 4 * divisor + 5
            root = isqrt(discriminant)
            if root * root == discriminant and root >= 3 and root % 2 == 1:
                n = (root - 1) // 2
                AUDIT.equal(norm_polynomial(n), divisor,
                            "E2 square inverse", B=B, divisor=divisor)
                from_divisors.add(n)
        exhaustive = {n for n in range(1, isqrt(B) + 1)
                      if B % norm_polynomial(n) == 0}
        AUDIT.equal(from_divisors, exhaustive, "E2 exhaustive closure set", B=B)
        closed = all(shortcut(n) in from_divisors for n in sorted(from_divisors))
        print(f"E2 B={B} A=" + ",".join(str(n) for n in sorted(from_divisors))
              + f" closed={str(closed).lower()}")
        if B == 5:
            AUDIT.equal(from_divisors, {1, 2}, "E2 usual-cycle closure set")
            AUDIT.require(closed, "E2 usual-cycle closure")
        if B == 2151655:
            R = {1, 2, 3, 4, 5, 8}
            AUDIT.require(3 in R and R <= from_divisors,
                          "E2 supplied subset membership")
            AUDIT.require(all(shortcut(n) in R for n in R),
                          "E2 supplied subset forward invariance")
            AUDIT.equal(lcm(*(norm_polynomial(n) for n in R)), B,
                        "E2 supplied subset norm LCM")
            cycles: set[tuple[int, ...]] = set()
            for start in sorted(R):
                seen: dict[int, int] = {}
                path: list[int] = []
                n = start
                while n not in seen:
                    AUDIT.require(n in R, "E2 finite cycle traversal", start=start, n=n)
                    seen[n] = len(path)
                    path.append(n)
                    n = shortcut(n)
                cycles.add(tuple(sorted(path[seen[n]:])))
            AUDIT.equal(cycles, {(1, 2)}, "E2 only admitted cycle")
            print("E2 supplied_certificate start=3 states=1,2,3,4,5,8 "
                  "norm_lcm=2151655 only_cycle=1,2")
    AUDIT.equal(certificates, 6, "E2 certificate input count")
    print(f"E2 finite_sets={certificates}")


def verify_runtime_contract() -> None:
    if sys.implementation.name != "cpython" or sys.version_info[:2] != (3, 12):
        raise RuntimeError("the frozen execution contract requires CPython 3.12")
    contract = Path(__file__).with_name("PREREG.md").read_bytes()
    if len(contract) != CONTRACT_BYTES or sha256(contract).hexdigest() != CONTRACT_SHA256:
        raise RuntimeError("PREREG.md differs from the public byte pin")


def main() -> None:
    verify_runtime_contract()
    print(f"{CANDIDATE} primary finite audit; status=candidate-C")
    short = audit_A()
    histories = audit_B()
    audit_C(short)
    audit_D(short)
    audit_E(histories)
    print(f"PASS A-E failures={AUDIT.failures} undefined={AUDIT.undefined} errors=0")


if __name__ == "__main__":
    try:
        main()
    except AuditFailure as error:
        print(f"FAIL first_counterexample: {error}")
        print(f"SUMMARY failures={AUDIT.failures} undefined={AUDIT.undefined} errors=0")
        sys.exit(1)
    except Exception as error:
        print(f"STOP runtime_error={type(error).__name__}: {error}")
        traceback.print_exc(file=sys.stdout)
        print(f"SUMMARY failures={AUDIT.failures} undefined={AUDIT.undefined} errors=1")
        sys.exit(2)
