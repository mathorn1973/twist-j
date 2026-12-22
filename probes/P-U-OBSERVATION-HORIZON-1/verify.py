"""Exact audit of passive linear histories on the synchronized U sheets."""

from collections import Counter
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from math import prod
from pathlib import Path
import runpy


P = 5
SOURCE = Path("probes/P-U-PREPARATION-EVENT-RECORD-1/verify.py")
SOURCE_SHA = "74c767060cd4c908d48cc52cb078f8ac7e42987fd8d3290b63895db26cd980fd"
DELAYED = ((6, 4), (8, 1))
SUBSETS = tuple(s for k in range(7) for s in combinations(range(6), k))


class Discrepancy(Exception):
    """A completed comparison contradicted its frozen prediction."""


def check(condition, reason):
    if not condition:
        raise Discrepancy(reason)


def theta(n):
    return n.bit_count() % 2


def sheet(z):
    return ((*u, (z - sum(u)) % P) for u in product(range(P), repeat=5))


def origin(z):
    return (0, 0, 0, 0, 0, z)


def swap(x):
    a, b, c, d, q, r = x
    return c, d, a, b, q, r


def difference(x, y):
    return tuple((a - b) % P for a, b in zip(x, y))


def path(native_step, x, n, steps):
    states = [x]
    for i in range(steps):
        states.append(native_step(states[-1], theta(n + i)))
    return states


def audit_dynamics(native_step):
    heads = product(range(P), repeat=6)
    reachable = {path(native_step, x, 0, 3)[-1] for x in heads}
    check(reachable == set(sheet(1)), "reachable image at n=3")
    for z, bit in product((1, 4), (0, 1)):
        index = (z + 2 * bit) % P
        base = origin(z)
        base_image = native_step(base, bit)
        images = set()
        for x in sheet(z):
            y = native_step(x, bit)
            images.add(y)
            h = difference(x, base)
            signed = difference(base_image, y)
            check(signed == (swap(h) if index == 1 else h),
                  f"native signed difference z={z} bit={bit} x={x}")
        check(images == set(sheet(4 - 3 * bit)), f"next sheet z={z} bit={bit}")
    # Every TM triple has a complementary pair at an even/odd boundary.
    # For odd n this pair ends at n; for even n it starts at n.
    covered = set()
    for previous, current, following in product(range(2), repeat=3):
        if previous == current == following:
            continue
        first_z, second_z = 4 - 3 * previous, 4 - 3 * current
        first = (first_z + 2 * current) % P
        second = (second_z + 2 * following) % P
        check((first == 1) == (previous != current), "first switch selector")
        check((second == 1) == (current != following), "second switch selector")
        check(1 in (first, second), "swap missing from synchronized window")
        covered.add((previous, current, following))
    # Each admissible pattern actually occurs on the native schedule.
    observed = {tuple(theta(n + j) for j in (-1, 0, 1)) for n in range(3, 33)}
    check(observed == covered, "native three-bit pattern coverage")
    print("native heads=15625 reachable_at_3=3125 sheet_bit_state_steps=12500"
          " admissible_driver_triples=6")


def sharp_witnesses(native_step):
    for n, z, steps in ((6, 4, 2), (8, 1, 2), (5, 4, 3), (7, 1, 3)):
        synced = z == 4 - 3 * theta(n - 1)
        check(synced == (steps == 2), "witness preparation phase")
        left = origin(z)
        right = (0, 0, 1, 0, 0, (z - 1) % P)
        a = tuple(x[0] for x in path(native_step, left, n, steps))
        b = tuple(x[0] for x in path(native_step, right, n, steps))
        check(a[:-1] == b[:-1] and a[-1] != b[-1], f"witness n={n} z={z}")
        if synced:
            check((a, b) == ((0, 2, 2), (0, 2, 3)), f"exact sharp readings n={n}")
        print(f"witness n={n} z={z} synchronized={int(synced)}"
              f" first_distinction={steps} read_a={a}/{b}")


def reduced(rows):
    """Canonical row space in any number of columns over F5."""
    m = [[a % P for a in row] for row in rows]
    if not m:
        return ()
    rank = 0
    for col in range(len(m[0])):
        pivot = next((i for i in range(rank, len(m)) if m[i][col]), None)
        if pivot is None:
            continue
        m[rank], m[pivot] = m[pivot], m[rank]
        inverse = pow(m[rank][col], -1, P)
        pivot_row = [(inverse * a) % P for a in m[rank]]
        m[rank] = pivot_row
        for i, row in enumerate(m):
            if i != rank and row[col]:
                factor = row[col]
                m[i] = [(a - factor * b) % P for a, b in zip(row, pivot_row)]
        rank += 1
    return tuple(map(tuple, m[:rank]))


def enumerate_spaces(k):
    for pivots in combinations(range(5), k):
        free = [(i, j) for i, pivot in enumerate(pivots)
                for j in range(pivot + 1, 5) if j not in pivots]
        for values in product(range(P), repeat=len(free)):
            rows = [[0] * 5 for _ in pivots]
            for i, pivot in enumerate(pivots):
                rows[i][pivot] = 1
            for (i, j), value in zip(free, values):
                rows[i][j] = value
            yield tuple(map(tuple, rows))


@cache
def gaussian(n, k):
    return prod(P**n - P**i for i in range(k)) // prod(P**k - P**i for i in range(k))


def analytic_counts(k):
    counts = {}
    for plus, minus in product(range(4), range(3)):
        glue = plus + minus - k
        if 0 <= glue <= min(plus, minus):
            counts[plus, minus] = (gaussian(3, plus) * gaussian(2, minus)
                                   * gaussian(plus, glue) * gaussian(minus, glue)
                                   * prod(P**glue - P**i for i in range(glue)))
    return counts


def directions(native_step, n, z):
    """Columns of native time-1,2 differences in the first five coordinates."""
    base = path(native_step, origin(z), n, 2)
    columns = [[], []]
    for i in range(5):
        u = tuple(int(j == i) for j in range(5))
        shifted = path(native_step, (*u, (z - 1) % P), n, 2)
        for t in (1, 2):
            columns[t - 1].append(difference(shifted[t], base[t])[:5])
    return tuple(tuple(block) for block in columns)


@cache
def pullback(row, columns):
    return tuple(sum(a * b for a, b in zip(row, col)) % P for col in columns)


def census(native_step):
    windows = [directions(native_step, n, z) for n, z in DELAYED]
    populations, initial, full = [], [], []
    closures, fixed = set(), set()
    digest = sha256()
    for k in range(6):
        seen = set()
        tally = Counter()
        for w in enumerate_spaces(k):
            check(w not in seen and reduced(w) == w, "duplicate or noncanonical RREF")
            seen.add(w)
            # Evaluate rows on actual plus/minus eigenvectors of S in H.
            plus = len(reduced((a+c, b+d, q) for a, b, c, d, q in w))
            minus = len(reduced((a-c, b-d) for a, b, c, d, q in w))
            swapped = tuple((c, d, a, b, q) for a, b, c, d, q in w)
            stable = reduced(w + swapped)
            closures.add(stable)
            if stable == w:
                fixed.add(w)
            check(len(stable) == plus + minus, f"projection ranks W={w}")
            for first, second in windows:
                prefix = reduced(w + tuple(pullback(row, first) for row in w))
                end = reduced(prefix + tuple(pullback(row, second) for row in w))
                check(prefix == w and end == stable, f"native history span W={w}")
            tally[plus, minus] += 1
            # k and stable rank determine the length of both RREF matrices.
            digest.update(bytes([k, len(stable), plus, minus]))
            for row in w + stable:
                digest.update(bytes(row))
        check(tally == analytic_counts(k), f"quotient-graph count rank={k}")
        populations.append(len(seen))
        initial.append(sum(v for (a, b), v in tally.items() if a+b == k))
        full.append(sum(v for (a, b), v in tally.items() if a+b == 5))
        check(max(a+b for a, b in tally) == min(k, 3) + min(k, 2), f"max rank={k}")
        print(f"k={k} population={len(seen)} stable_at_start={initial[-1]}"
              f" fully_separating={full[-1]} types="
              + ",".join(f"{a}/{b}/{v}" for (a, b), v in sorted(tally.items())))
    check(populations == [1, 781, 20306, 20306, 781, 1], "rank populations")
    check(initial == [1, 37, 218, 218, 37, 1], "stable-at-start counts")
    check(full == [0, 0, 0, 14880, 744, 1], "fully separating counts")
    check(closures == fixed and len(closures) == 512, "distinct limiting partitions")
    print(f"row_spaces={sum(populations)} stable={sum(initial)}"
          f" improve={sum(populations)-sum(initial)} full={sum(full)}"
          f" distinct_limits={len(closures)}"
          f" census_sha256={digest.hexdigest()}")


def select(x, sub):
    return tuple(x[j] for j in sub)


def coordinate_fibers(native_step):
    complete = {tuple(sorted((a, b, p))) for a, b, p in product((0, 2), (1, 3), (4, 5))}
    for n, z in DELAYED:
        paths = [path(native_step, x, n, 2) for x in sheet(z)]
        found = set()
        for sub in SUBSETS:
            predicted_to_native, native_to_predicted = {}, {}
            sizes = Counter()
            for x, middle, end in paths:
                prediction = select(x, sub), select(swap(x), sub)
                history = select(x, sub), select(middle, sub), select(end, sub)
                if (predicted_to_native.setdefault(prediction, history) != history
                        or native_to_predicted.setdefault(history, prediction) != prediction):
                    raise Discrepancy(f"literal partition n={n} coordinates={sub}")
                sizes[history] += 1
            # Restrict each coordinate row to H via r = -a-b-c-d-q.
            rows = [tuple(int(i == j) - int(j == 5) for i in range(5)) for j in sub]
            stable = rows + [(c, d, a, b, q) for a, b, c, d, q in rows]
            dimension = len(reduced(stable))
            check(len(sizes) == P**dimension and set(sizes.values()) == {P**(5-dimension)},
                  f"literal fiber sizes n={n} coordinates={sub}")
            if len(sub) == 3 and dimension == 5:
                found.add(sub)
        check(found == complete, f"complete coordinate triples n={n}")
        print(f"literal n={n} z={z} checkpoints={len(paths)} coordinate_readers={len(SUBSETS)}"
              f" complete_coordinate_triples={len(found)}")


def main():
    # Consume exactly the published LF file from a clean repository-root run.
    if sha256(SOURCE.read_bytes()).hexdigest() != SOURCE_SHA:
        raise RuntimeError("native U source SHA-256 mismatch")
    native_step = runpy.run_path(str(SOURCE))["native_step"]
    print("native_source_sha256=" + SOURCE_SHA)
    audit_dynamics(native_step)
    sharp_witnesses(native_step)
    census(native_step)
    coordinate_fibers(native_step)
    print("PASS NON-CANONICAL L1")


if __name__ == "__main__":
    try:
        main()
    except Discrepancy as failure:
        print("FALSIFIED", failure)
