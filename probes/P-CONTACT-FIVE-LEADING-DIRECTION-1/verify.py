"""Exact audit of the five-slot leading-direction and cyclic criteria."""

from itertools import product
from random import Random


ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
RHO = (0, 0, 1, 0)
INFINITY = 16
BLOCKS = tuple((a, b) for a, b in product(range(5), repeat=2) if a or b)
FULL = tuple((a, b) for a, b in BLOCKS if a and b)
HALF = tuple((a, b) for a, b in BLOCKS if not (a and b))
IDENTITY = tuple(tuple(ONE if i == j else ZERO for j in range(5)) for i in range(5))


def require(condition, label):
    if not condition:
        raise SystemExit(f"FAIL {label}")


def add(left, right):
    return tuple(a + b for a, b in zip(left, right))


def subtract(left, right):
    return tuple(a - b for a, b in zip(left, right))


def scale(integer, value):
    return tuple(integer * a for a in value)


def multiply(left, right):
    coeff = [0] * 7
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            coeff[i + j] += a * b
    # j^5 = 1 and j^4 = -1-j-j^2-j^3.
    coeff[0] += coeff[5]
    coeff[1] += coeff[6]
    return tuple(a - coeff[4] for a in coeff[:4])


POWERS = [ONE]
for _ in range(4):
    POWERS.append(multiply(POWERS[-1], RHO))
PARAMETERS = tuple((add(ONE, p), subtract(ONE, p)) for p in POWERS)


def residue(value):
    return sum((a & 1) << i for i, a in enumerate(value))


def coefficients(mask):
    return tuple((mask >> i) & 1 for i in range(4))


TIMES = tuple(tuple(residue(multiply(coefficients(a), coefficients(b)))
                    for b in range(16)) for a in range(16))
INVERSE = (None,) + tuple(row.index(1) for row in TIMES[1:])
PHASE = tuple(residue(subtract(p, ONE)) for p in POWERS)


def numerator_step(matrix, block):
    side, a, b = block
    rows = [tuple(scale(2, entry) for entry in row) for row in matrix]
    for i, exponent in ((side, a), (side + 2, b)):
        if exponent:
            p, q = PARAMETERS[exponent]
            pairs = zip(matrix[i], matrix[i + 1])
            upper, lower = zip(*((add(multiply(p, x), multiply(q, y)),
                                  add(multiply(q, x), multiply(p, y)))
                                 for x, y in pairs))
            rows[i], rows[i + 1] = upper, lower
    return tuple(rows)


def exact_depth(word):
    matrix = IDENTITY
    for block in word:
        matrix = numerator_step(matrix, block)
    coefficient_mask = 0
    for row in matrix:
        for entry in row:
            for coefficient in entry:
                coefficient_mask |= abs(coefficient)
    require(coefficient_mask, "invertible exact product")
    valuation = (coefficient_mask & -coefficient_mask).bit_length() - 1
    return max(0, len(word) - valuation)


def step_direction(z, block):
    side, a, b = block
    if a and b:
        ratio = TIMES[PHASE[b]][INVERSE[PHASE[a]]]
        if side == 0:
            return z if z == INFINITY else TIMES[ratio][1 ^ z]
        if z == INFINITY:
            return ratio
        if z == 1:
            return INFINITY
        return TIMES[ratio][TIMES[z][INVERSE[1 ^ z]]]
    if z == ((INFINITY if a else 1) if side == 0 else (1 if a else 0)):
        return None
    return 0 if a else INFINITY


def survives(word):
    z = None
    for block in word:
        _, a, b = block
        if z is None:
            if a and b:
                continue
            z = 0 if a else INFINITY
        else:
            z = step_direction(z, block)
            if z is None:
                return False
    return True


def transfers(word, cyclic=False):
    halves = [i for i, (_, a, b) in enumerate(word) if not (a and b)]
    if len(halves) < 2:
        return []
    ends = halves[1:]
    if cyclic:
        ends = ends + [halves[0] + len(word)]
    bad = []
    for start, end in zip(halves, ends):
        z = 0 if word[start][1] else INFINITY
        for i in range(start + 1, end + 1):
            z = step_direction(z, word[i % len(word)])
        if z is None:
            bad.append((start, end % len(word)))
    return bad


def word_from_blocks(side, blocks):
    return tuple(((side + i) % 2, a, b) for i, (a, b) in enumerate(blocks))


def audit_bounded_depth():
    count = 0

    def visit(word, matrix, side):
        nonlocal count
        for pair in BLOCKS:
            block = (side, *pair)
            next_word = word + (block,)
            next_matrix = numerator_step(matrix, block)
            leading = any(residue(entry) for row in next_matrix for entry in row)
            direction = survives(next_word)
            require(leading == direction, ("leading residue", next_word))
            require(leading == (not transfers(next_word)), ("linear transfer", next_word))
            count += 1
            if len(next_word) < 3:
                visit(next_word, next_matrix, 1 - side)

    for side in range(2):
        visit((), IDENTITY, side)
    require(count == 28848, "alternating word census")
    print(f"Exact leading residue, direction and transfer agree on {count} alternating words.")


def audit_cyclic():
    categories = [0, 0, 0]
    for pairs in product(BLOCKS, repeat=2):
        word = word_from_blocks(0, pairs)
        for side_word in (word, word[1:] + word[:1]):
            check_rotation(side_word, categories)
    commutator = ((0, 1, 0), (1, 0, 1), (0, 4, 0), (1, 0, 4))
    matrix = IDENTITY
    for block in commutator:
        matrix = numerator_step(matrix, block)
    require(len(transfers(commutator, cyclic=True)) == 4, "commutator transfers")
    require(matrix == tuple(tuple(scale(16, entry) for entry in row) for row in IDENTITY),
            "commutator identity")
    return categories


def check_rotation(word, categories):
    bad = transfers(word, cyclic=True)
    categories[min(2, len(bad))] += 1
    if not bad:
        require(exact_depth(word) == len(word), ("zero-bad rotation", word))
    elif len(bad) == 1:
        end = bad[0][1]
        rotation = word[end:] + word[:end]
        require(survives(rotation) and exact_depth(rotation) == len(word),
                ("one-bad rotation", word))


def random_word(rng, length, half_rate, balance_rate):
    def draw(rate):
        # Two unsigned outputs yield 53 bits, with integer comparisons.
        bits = (rng.getrandbits(32) >> 5) * (1 << 26) + (rng.getrandbits(32) >> 6)
        return 100 * bits < rate * (1 << 53)

    side = rng.randint(0, 1)
    blocks = []
    for _ in range(length):
        if draw(half_rate):
            a, b = rng.choice(HALF)
        else:
            a, b = rng.choice(FULL)
            if draw(balance_rate):
                b = a
        blocks.append((a, b))
    return word_from_blocks(side, blocks)


def audit_context_and_cyclic():
    rng = Random(2026112916)
    categories = audit_cyclic()
    # This proposal schedule reconstructs the order of a prior exploratory
    # sample. Only the declared bounded controls below use exact products.
    for i in range(4000):
        length = rng.randint(4, 40)
        word = random_word(rng, length, rng.choice((10, 30, 60)), rng.choice((0, 50, 100)))
        if i < 128:
            require(survives(word) == (exact_depth(word) == length), ("deep word", word))
    for i in range(6000):
        length = 2 * rng.randint(2, 15)
        word = random_word(rng, length, rng.choice((15, 40)), rng.choice((30, 100)))
        if i < 256:
            check_rotation(word, categories)
    require(all(categories), "cyclic coverage of zero, one and multiple bad transfers")
    print(f"Cyclic words by bad-transfer count 0, 1, >=2: {categories}.")
    print("The A,D commutator is the identity and has four cyclic bad transfers.")

    for _ in range(4000):
        length = rng.randint(4, 30)
        word = random_word(rng, length, rng.choice((20, 50)), rng.choice((50, 100)))
        bad = transfers(word)
        if len(bad) != 1:
            continue
        left, right = bad[0]
        if right - left < 2:
            continue
        isolated = word[left:right + 1]
        loss = length - exact_depth(word)
        isolated_loss = len(isolated) - exact_depth(isolated)
        if loss > 1 and isolated_loss == 1:
            print(f"Context control: blocks {word}; isolated interval [{left},{right}]; "
                  f"isolated loss {isolated_loss}; contextual loss {loss}.")
            return
    require(False, "one bad transfer costs more in context than alone")


def main():
    audit_bounded_depth()
    lone_half = ((0, 1, 0),)
    require(step_direction(INFINITY, (0, 1, 0)) is None and survives(lone_half)
            and exact_depth(lone_half) == 1, "fixed direction versus global operator")
    print("A half block kills an incoming direction while its global top residue survives.")
    audit_context_and_cyclic()
    print("PASS five-slot leading-direction and cyclic obstruction audit")


if __name__ == "__main__":
    main()
