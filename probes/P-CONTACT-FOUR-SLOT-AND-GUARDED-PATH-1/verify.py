"""Exact audit of positive pair contacts over the fifth cyclotomic integers."""
import hashlib
import json
from collections import Counter
from functools import lru_cache
from itertools import combinations, product

ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
ROOTS = (ONE, (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (-1, -1, -1, -1))
RHO = tuple(ROOTS[2 * i % 5] for i in range(5))
FRAME = ((1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1))
EYE = tuple(tuple(ONE if i == j else ZERO for j in range(3)) for i in range(3))


def linear(k, word):
    return tuple(k * x for x in word)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def subtract(a, b):
    return tuple(x - y for x, y in zip(a, b))


@lru_cache(maxsize=32768)
def mul(a, b):
    # Cyclic convolution, then eliminate j^4 with the cyclotomic relation.
    accum = [0] * 5
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            accum[(i + j) % 5] += x * y
    return tuple(x - accum[4] for x in accum[:4])


def exact_div(a, k):
    assert all(x % k == 0 for x in a)
    return tuple(x // k for x in a)


def sum_words(words):
    return tuple(map(sum, zip(*words)))


def twice_contact(a, b, power):
    center = add(a, b)
    rotated = mul(RHO[power % 5], subtract(a, b))
    return add(center, rotated), subtract(center, rotated)


def frame_matrix(edges, depth):
    # Compute 2*operator on four literal slots. The inverse frame pairs each
    # output with the orthogonal basis vectors and divides by four.
    columns = []
    for source in FRAME:
        raw = tuple(linear(sign, ONE) for sign in source)
        out = [linear(2, value) for value in raw]
        for i, j, exponent in edges:
            out[i], out[j] = twice_contact(raw[i], raw[j], exponent)
        assert sum_words(out) == ZERO
        coordinates = []
        for basis in FRAME:
            dot = sum_words(linear(sign, value) for sign, value in zip(basis, out))
            coordinates.append(exact_div(dot, 4 if depth else 8))
        columns.append(coordinates)
    return tuple(zip(*columns))


def matrix_product(left, right):
    columns = tuple(zip(*right))
    result = []
    for row in left:
        values = []
        for column in columns:
            value = ZERO
            for a, b in zip(row, column):
                if a != ZERO and b != ZERO:
                    value = add(value, mul(a, b))
            values.append(value)
        result.append(tuple(values))
    return tuple(result)


def scale_matrix(k, matrix):
    return tuple(tuple(linear(k, x) for x in row) for row in matrix)


def four_generators():
    ends, middle = [], []
    two = linear(2, ONE)
    for a, c in product(range(5), repeat=2):
        if (a, c) == (0, 0):
            continue
        depth = int(a != c)
        actual = frame_matrix(((0, 1, a), (2, 3, c)), depth)
        s, d = add(RHO[a], RHO[c]), subtract(RHO[a], RHO[c])
        expected = ((two, ZERO, ZERO), (ZERO, s, d), (ZERO, d, s))
        if not depth:
            expected = tuple(tuple(exact_div(x, 2) for x in row) for row in expected)
        assert actual == expected
        ends.append((actual, depth))
    for b in range(1, 5):
        actual = frame_matrix(((1, 2, b),), 1)
        s, d = add(ONE, RHO[b]), subtract(ONE, RHO[b])
        assert actual == ((s, d, ZERO), (d, s, ZERO), (ZERO, ZERO, two))
        middle.append((actual, 1))
    return ends, middle


def audit_four():
    groups = four_generators()
    counts = Counter()
    seen = set()

    def extend(matrix, depth, length, side):
        if length == 4:
            return
        for next_matrix, next_depth in groups[side]:
            new = matrix_product(matrix, next_matrix)
            total_depth = depth + next_depth
            # An odd coefficient in the integral power basis means v_2=0.
            assert any(c % 2 for row in new for word in row for c in word)
            assert total_depth > 0 or new != EYE
            key = (total_depth, new)
            assert key not in seen
            seen.add(key)
            counts[length + 1, total_depth] += 1
            extend(new, total_depth, length + 1, 1 - side)

    for side in (0, 1):
        extend(EYE, 0, 0, side)
    # Independent counts: the end-block weight is 4 + 20*t, middle 4*t.
    distributions = ({0: 4, 1: 24}, {1: 32, 2: 160},
                     {1: 64, 2: 704, 3: 1920}, {2: 512, 3: 5120, 4: 12800})
    for length, expected in enumerate(distributions, 1):
        actual = {d: count for (k, d), count in counts.items() if k == length}
        assert actual == expected
        pairs = " ".join(f"{d}={actual[d]}" for d in sorted(actual))
        print(f"four blocks={length} words={sum(actual.values())} depth: {pairs}")
    assert len(seen) == 21340
    for b in range(1, 5):
        scaled = groups[1][b - 1][0]
        inverse = groups[1][4 - b][0]
        assert matrix_product(scaled, inverse) == scale_matrix(4, EYE)
    # An equal-phase end block has frame depth zero and ordinary slot depth one.
    for a in range(1, 5):
        scaled_left, scaled_right = twice_contact(ONE, ZERO, a)
        assert any(c % 2 for c in scaled_left) and any(c % 2 for c in scaled_right)
        assert frame_matrix(((0, 1, a), (2, 3, a)), 0) == (
            (ONE, ZERO, ZERO), (ZERO, RHO[a], ZERO), (ZERO, ZERO, RHO[a]))
    print("four distinct nonidentity=21340 inverse cancellations=4 frame/slot controls=4")


PATH_RESIDUES = tuple(tuple((i >> k) & 1 for k in range(4)) for i in range(16))


def path_residue(word):
    return tuple(x % 2 for x in word)


def path_sum(field):
    return tuple(map(sum, zip(*field)))


def path_reduced(word):
    """Each repeated edge has a distinct touching edge since its preceding copy."""
    for k, (edge, power) in enumerate(word):
        if power not in (1, 2, 3, 4):
            return False
        for earlier, _ in reversed(word[:k]):
            if earlier == edge:
                return False
            if abs(earlier-edge) == 1:
                break
    return True


def path_walk(source, word, certify=False):
    field, mask = list(source), []
    for edge, power in word:
        u, v = field[edge:edge+2]
        allowed = path_residue(u) == path_residue(v)
        mask.append(allowed)
        if allowed:
            left, right = twice_contact(u, v, power)
            u2, v2 = exact_div(left, 2), exact_div(right, 2)
            field[edge:edge+2] = u2, v2
            if certify:
                assert add(u2, v2) == add(u, v)
                assert subtract(u2, v2) == mul(RHO[power], subtract(u, v))
                assert path_residue(u2) == path_residue(v2)
        elif certify:
            # A rejected power does not have an integral unguarded image.
            left, right = twice_contact(u, v, power)
            assert path_residue(left) != ZERO and path_residue(right) != ZERO
    return tuple(field), tuple(mask)


def path_inverse(word):
    return tuple((edge, 5-power) for edge, power in reversed(word))


def path_chain(word):
    chain = [0]
    last = word[0][0]
    for k, (edge, _) in enumerate(word[1:], 1):
        if abs(edge-last) <= 1:
            assert edge != last
            chain.append(k)
            last = edge
    return tuple(chain)


def path_witness(n, word):
    assert n >= 2 and word and path_reduced(word)
    assert all(0 <= edge < n-1 for edge, _ in word)
    # Outside the current edge, even and odd slots keep distinct residues.
    background = tuple(PATH_RESIDUES[1+i % 2] for i in range(n))
    source = list(background)
    first = word[0][0]
    source[first:first+2] = ZERO, ZERO
    chain = path_chain(word)
    multiplier = ONE
    for depth, pos in enumerate(chain, 1):
        edge, power = word[pos]
        field, prefix_mask = path_walk(source, word[:pos+1])
        assert tuple(i for i, flag in enumerate(prefix_mask) if flag) == chain[:depth]
        assert path_residue(field[edge]) == path_residue(field[edge+1])
        assert all(path_residue(field[i]) == background[i]
                   for i in range(n) if i not in (edge, edge+1))
        if depth < len(chain):
            next_edge = word[chain[depth]][0]
            outsider = edge+2 if next_edge > edge else edge-1
            target = background[outsider]
        else:
            target = path_residue(add(source[edge], ONE))
        multiplier = path_residue(mul(multiplier, subtract(RHO[power], ONE)))
        assert multiplier != ZERO
        needed = path_residue(subtract(target, field[edge]))
        coefficient, = (x for x in PATH_RESIDUES if path_residue(mul(multiplier, x)) == needed)
        source[first] = add(source[first], linear(1 << depth, coefficient))
    return tuple(source), chain


def path_case(n, word, label, receipt):
    source, chain = path_witness(n, word)
    final, mask = path_walk(source, word, certify=True)
    assert tuple(i for i, flag in enumerate(mask) if flag) == chain
    terminal = word[chain[-1]][0]
    assert path_residue(final[terminal]) == path_residue(add(source[terminal], ONE))
    assert path_residue(final[terminal]) != path_residue(source[terminal])
    total = path_sum(source)
    assert path_sum(final) == total
    inverse = path_inverse(word)
    assert path_walk(final, inverse, certify=True) == (source, mask[::-1])

    if n % 2:
        centered = tuple(subtract(linear(n, x), total) for x in source)
        expected = tuple(subtract(linear(n, x), total) for x in final)
        assert path_sum(centered) == path_sum(expected) == ZERO
        assert path_residue(expected[terminal]) != path_residue(centered[terminal])
        assert path_walk(centered, word, certify=True) == (expected, mask)
        assert path_walk(expected, inverse, certify=True) == (centered, mask[::-1])

    negative = tuple(linear(i % 2, ONE) for i in range(n))
    assert path_walk(negative, word, certify=True) == (negative, (False,)*len(word))
    payload = (label, n, word, source, final, mask)
    receipt.update(json.dumps(payload, separators=(",", ":")).encode("ascii")+b"\n")
    return len(chain), len(word)-len(chain)


def path_canonical_shapes(length):
    """For a short edge spelling, close under every adjacent disjoint swap."""
    for shape in product(range(4), repeat=length):
        orbit, pending = {shape}, [shape]
        while pending:
            trial = pending.pop()
            for i in range(length-1):
                a, b = trial[i:i+2]
                if abs(a-b) <= 1:
                    continue
                moved = trial[:i]+(b, a)+trial[i+2:]
                if moved not in orbit:
                    orbit.add(moved)
                    pending.append(moved)
        if shape != min(orbit):
            continue
        if any(any(a == b for a, b in zip(trial, trial[1:])) for trial in orbit):
            continue
        yield shape


def path_local_relations():
    n = 6
    even = tuple(linear(2, (i-3, 2-i*i, 1-i, (i+1)**2)) for i in range(n))
    fields = ((ZERO,)*n, even,
              tuple(add(x, linear(i % 2, ONE)) for i, x in enumerate(even)),
              tuple(add(x, linear((i//2) % 2, ONE)) for i, x in enumerate(even)))
    group_relations = [0, 0, 0, 0]
    nonreduced = ((0, 2), (2, 3), (0, 3), (2, 2))
    assert not path_reduced(nonreduced)
    for field in fields:
        for edge in range(n-1):
            one = ((edge, 1),)
            assert path_walk(field, one*5, certify=True)[0] == field
            group_relations[0] += 1
            for power in range(1, 5):
                direct, mask = path_walk(field, ((edge, power),), certify=True)
                assert path_walk(field, one*power, certify=True) == (direct, mask*power)
                group_relations[1] += 1
        for a, b in combinations(range(n-1), 2):
            if b-a < 2:
                continue
            for p, q in product(range(1, 5), repeat=2):
                pair = ((a, p), (b, q))
                result, mask = path_walk(field, pair, certify=True)
                assert path_walk(field, pair[::-1], certify=True) == (result, mask[::-1])
                group_relations[2] += 1
        assert path_walk(field, nonreduced, certify=True)[0] == field
        group_relations[3] += 1
    assert group_relations == [20, 80, 384, 4]
    return tuple(group_relations)


def path_deep_control(n, word):
    source, chain = path_witness(n, word)
    assert n == 41 and chain == tuple(range(79))
    final, mask = path_walk(source, word, certify=True)
    shifted = list(source)
    first = word[0][0]
    shifted[first] = add(shifted[first], linear(1 << 79, ONE))
    shifted = tuple(shifted)
    other, decisions = path_walk(shifted, word, certify=True)
    assert decisions == mask == (True,)*79
    multiplier = ONE
    for _, power in word:
        multiplier = path_residue(mul(multiplier, subtract(RHO[power], ONE)))
    last = word[-1][0]
    differences = tuple(path_residue(subtract(y, x)) for x, y in zip(final, other))
    assert multiplier != ZERO
    assert differences == tuple(multiplier if i in (last, last+1) else ZERO for i in range(n))
    assert path_walk(other, path_inverse(word), certify=True) == (shifted, mask)
    return multiplier


def audit_paths():
    receipt = hashlib.sha256()
    counts, centered_count, admitted, refused = [], 0, 0, 0
    for length in (1, 2, 3):
        count = 0
        for shape in path_canonical_shapes(length):
            for powers in product(range(1, 5), repeat=length):
                word = tuple(zip(shape, powers))
                hits, skips = path_case(5, word, "canonical", receipt)
                count += 1
                admitted += hits
                refused += skips
        counts.append(count)
        centered_count += count
    assert counts == [16, 144, 1152]

    suite_count = 0
    for power in range(1, 5):
        hits, skips = path_case(2, ((0, power),), "single", receipt)
        assert (hits, skips) == (1, 0)
        admitted += hits
        suite_count += 1
    for n in (3, 4, 5, 6, 17, 41):
        sweep = tuple(range(0, n-1, 2))+tuple(range(1, n-1, 2))
        for mirrored, shift in product((False, True), range(4)):
            word = tuple((n-2-e if mirrored else e, 1+(t+shift) % 4)
                         for t, e in enumerate(sweep*3))
            hits, skips = path_case(n, word, "sweep", receipt)
            admitted += hits
            refused += skips
            suite_count += 1
            centered_count += n % 2

    snake = tuple((e, 1+t % 4) for t, e in enumerate(tuple(range(40))+tuple(range(38, -1, -1))))
    hits, skips = path_case(41, snake, "return", receipt)
    assert (hits, skips) == (79, 0)
    admitted += hits
    suite_count += 1
    centered_count += 1
    assert suite_count == 53 and sum(counts)+suite_count == 1365 and centered_count == 1345
    assert admitted > 0 and refused > 0
    coefficient = path_deep_control(41, snake)
    relations = path_local_relations()
    print("guarded five-slot canonical powered spheres", *counts)
    print("guarded paths sizes 2,3,4,5,6,17,41 witness/inverse=1365 odd-centered=1345 all-refused controls=1365")
    print("witness itinerary totals admitted", admitted, "refused", refused)
    print("41-slot round trip all 79 powers admitted and reversed, 2^79 terminal coefficient", coefficient)
    print("guarded local fifth/single-power/disjoint/nonreduced checks", *relations)
    print("guarded chronological word/input/output/mask SHA256", receipt.hexdigest())


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    print("P-CONTACT-FOUR-SLOT-AND-GUARDED-PATH-1")
    failures = 0
    for section, audit in (("four-slot", audit_four), ("guarded-path", audit_paths)):
        try:
            audit()
        except AssertionError as error:
            where = error.__traceback__
            while where.tb_next is not None:
                where = where.tb_next
            print(f"FALSIFIER FIRED {section} line={where.tb_lineno}")
            failures += 1
    print(f"completed sections=2 fired={failures} NON-CANONICAL L1")


if __name__ == "__main__":
    main()
