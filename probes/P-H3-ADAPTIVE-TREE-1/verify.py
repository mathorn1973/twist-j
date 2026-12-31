"""Exact audit of outcome-selected measurement trees in the H3 law."""

from functools import lru_cache
from itertools import product


ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
RHO = (0, 0, 1, 0)
J = (1, 0, 1, 0)
I = (0, -1, -1, 0)
EMPTY = (ZERO,) * 4


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def times(n, x):
    return tuple(n * a for a in x)


def neg(x):
    return times(-1, x)


def sub(x, y):
    return add(x, neg(y))


def even(x):
    return all(a % 2 == 0 for a in x)


def half(x):
    assert even(x)
    return tuple(a // 2 for a in x)


def reduced(c):
    # j^5 = 1 and j^4 = -(1 + j + j^2 + j^3).
    return tuple(a - c[4] for a in c[:4])


def mul(x, y):
    c = [0] * 5
    for i, a in enumerate(x):
        for k, b in enumerate(y):
            c[(i + k) % 5] += a * b
    return reduced(c)


def bar(x):
    return reduced((x[0], 0, x[3], x[2], x[1]))


@lru_cache(None)
def norm(x):
    """h(x) = a + b phi with phi = -(j^2 + j^3), returned as (a, b)."""
    v = mul(x, bar(x))
    assert v[1] == 0 and v[2] == v[3]
    return v[0], -v[2]


def tnorm(v):
    """Multiplication by h(J) = 2 - phi on a + b phi."""
    return 2 * v[0] - v[1], v[1] - v[0]


def q(x):
    a, b = norm(x)
    return 2 * a + b


def form(x, r):
    """The integer linear form Pi(x, r) = (q(x + r) - q(x - r)) / 2."""
    v = q(add(x, r)) - q(sub(x, r))
    assert v % 2 == 0
    return v // 2


@lru_cache(None)
def contact(x, y, root=RHO):
    if not even(sub(x, y)):
        return x, y
    m, v = half(add(x, y)), mul(root, half(sub(x, y)))
    return add(m, v), sub(m, v)


@lru_cache(None)
def collision(cell):
    x, y, c, w = cell
    if not even(sub(x, y)) or not even(sub(c, w)):
        return cell, 0
    d, f = half(sub(x, y)), half(sub(c, w))
    if d != ZERO and norm(f) == tnorm(norm(d)):
        tag, a, b = 1, mul(J, d), mul(I, f)
    elif f != ZERO and norm(d) == tnorm(norm(f)):
        tag, a, b = 2, mul(I, d), mul(J, f)
    else:
        return cell, 0
    m, s = half(add(x, y)), half(add(c, w))
    return (add(m, a), sub(m, a), add(s, b), sub(s, b)), tag


def transport(field, nx, ny, p, root=RHO):
    """C on a sparse field. Absent sites are zero cells and take part."""
    out = {s: list(c) for s, c in field.items()}
    moved = set()
    for (x, y), cell in field.items():
        for rail, word in enumerate(cell):
            if word == ZERO:
                continue
            place, size = (x, nx) if rail == 3 else (y, ny)
            tail = place % 2 == p
            other = (place + (1 if tail else -1)) % size
            site = (other, y) if rail == 3 else (x, other)
            old = field.get(site, EMPTY)[rail]
            pair = contact(word, old, root) if tail else contact(old, word, root)
            mine, theirs = pair if tail else (pair[1], pair[0])
            if mine != word:
                moved.update((((x, y), rail), (site, rail)))
                out[x, y][rail] = mine
                out.setdefault(site, list(EMPTY))[rail] = theirs
    return {s: tuple(c) for s, c in out.items() if tuple(c) != EMPTY}, moved


def collide(field):
    out, tags = {}, {}
    for site, cell in field.items():
        new, tag = collision(cell)
        if tag:
            tags[site] = tag
        if new != EMPTY:
            out[site] = new
    return out, tags


def tick(field, nx, ny, p):
    cut, moved = transport(field, nx, ny, p)
    out, tags = collide(cut)
    return out, 1 - p, moved, tags


def inverse(field, nx, ny, p):
    cut, _ = collide(field)
    return transport(cut, nx, ny, 1 - p, bar(RHO))[0], 1 - p


def account(field):
    m = r = ZERO
    a = b = 0
    for cell in field.values():
        m = add(m, add(cell[0], cell[1]))
        r = add(r, add(cell[2], cell[3]))
        for x in cell:
            v = norm(x)
            a, b = a + v[0], b + v[1]
    return m, r, (a, b), 2 * a + b


def put(field, site, rail, word):
    """A copy of the field with one word replaced."""
    cell = list(field.get(site, EMPTY))
    cell[rail] = word
    out = dict(field)
    out[site] = tuple(cell)
    if out[site] == EMPTY:
        del out[site]
    return out


V = (0, -2, -1, 0)
A = mul(add(J, I), V)
B0 = mul(sub(I, J), V)
IN = (0, -1, -1, 1)
OUT = sub(IN, times(2, V))
GUARD = ((1, 1, 1, -1), (1, 1, 0, 0))
KEPT = {1: (1, 0, 0, 0), -1: (-1, 0, 1, 3)}
SENT = {1: (-1, 2, 0, 2), -1: (1, 2, -1, -1)}
WIRE = {1: ((1, -4, -4, -2), (-2, 7, 5, 3)),
        -1: ((5, 8, 7, 1), (-4, -5, -7, -3))}
ANSWER = {(1, 0): 1, (8, 7): -1}
ROWS = {1: ("1000 0111 0011 0010 1010", "0111 1000 1100 1101 0101"),
        -1: ("1011 0111 0100 0011 0101", "0111 1011 1000 1111 1001")}
LEFT = {1: "1100 0010 1110 1101 1010", -1: "1111 0010 1001 1100 0101"}


def parity(x):
    return "".join(str(a % 2) for a in x)


@lru_cache(None)
def length(j, d):
    m, residue = reach(j - 2) + 5, 5 if d == 1 else 1
    while m % 10 != residue:
        m += 1
    return m


@lru_cache(None)
def reach(j):
    return 0 if j <= 0 else max(length(j, 1), length(j, -1)) + reach(j - 2)


class Tree:
    """The prepared torus of depth D. No input enters the layout."""

    def __init__(self, depth):
        self.depth, self.cells = depth, {}
        self.node, self.spare, self.path = {}, {}, {}
        self.grow((), (0, 0), 1, IN)
        low = [min(s[i] for s in self.cells) for i in (0, 1)]
        shift = [2 - a // 2 * 2 for a in low]

        def move(s):
            return s[0] + shift[0], s[1] + shift[1]

        self.cells = {move(s): tuple(c) for s, c in self.cells.items()}
        self.node = {k: move(s) for k, s in self.node.items()}
        self.spare = {k: move(s) for k, s in self.spare.items()}
        self.nx, self.ny = (max(s[i] for s in self.cells) // 2 * 2 + 4
                            for i in (0, 1))

    def place(self, site, rail, word):
        cell = self.cells.setdefault(site, [ZERO] * 4)
        assert cell[rail] == ZERO
        cell[rail] = word

    def grow(self, name, site, e, incoming):
        n = len(name)
        axis, sign = n % 2, (-1) ** n
        out = 3 - axis
        x, y = site
        self.node[name], self.spare[name] = site, (x + 2, y + 2)
        self.place(site, 0, A)
        self.place(site, 1, B0)
        self.place(site, 5 - out, incoming)
        self.place(site, out, times(sign, OUT))
        self.place(self.spare[name], 1, neg(B0))
        for rail in (0, 1):
            self.place((x, y + (1 if y % 2 == e else -1)), rail, GUARD[rail])
        if n == self.depth:
            return
        first = 1 if site[axis] % 2 == e else -1
        for d in (1, -1):
            m, step = length(self.depth - n, d), first * d
            sites = [(x + i * step, y) if axis == 0 else (x, y + i * step)
                     for i in range(m + 1)]
            for i in range(1, m):
                self.place(sites[i], out, times(sign, WIRE[d][(i - 1) % 2]))
            self.path[name + (d,)] = m
            self.grow(name + (d,), sites[m], e ^ (d == 1),
                      times(sign, WIRE[d][0]))

    def prepare(self, data):
        field = self.cells
        for name, d in data.items():
            field = put(field, self.node[name], 1, times(d, B0))
            field = put(field, self.spare[name], 1, times(-d, B0))
        return field


def schedule(tree, data):
    """Selected nodes, write times and the predicted first return."""
    names, writes, period = [()], [1], 10
    while len(names[-1]) < tree.depth:
        d = data[names[-1]]
        names.append(names[-1] + (d,))
        m = tree.path[names[-1]]
        writes.append(writes[-1] + m + (d == -1))
        period += 8 * m + 2 * (d == -1)
    return names, writes, period


def answers(field):
    """The local reader, applied to every cell of one state."""
    out = {}
    for site, cell in field.items():
        seen = [ANSWER[norm(w)] for w in cell[2:] if norm(w) in ANSWER]
        assert len(seen) <= 1
        if seen:
            out[site] = seen[0]
    return out


def local():
    assert A == (0, -2, 1, 1) and B0 == (-2, 0, 1, 3) and OUT == (0, 3, 1, 1)
    assert parity(IN) == parity(OUT) == "0111" and parity(A) == parity(B0)
    for word in (ZERO, IN, OUT):
        assert norm(word) not in ANSWER
    for d in (1, -1):
        b = times(d, B0)
        assert form(b, A) == 20 * d and ANSWER[norm(KEPT[d])] == d
        for odd in (False, True):
            def right(c, w):
                return (neg(w), neg(c)) if odd else (c, w)
            before = (A, b) + right(IN, OUT)
            after, tag = collision(before)
            assert tag == (2 if d == 1 else 1)
            assert after[2:] == right(KEPT[d], SENT[d])
            assert collision(after) == (before, 3 - tag)
        rail = 1 if d == 1 else 0
        cell, guard, seen = list(after[:2]), list(GUARD), []
        for _ in range(5):
            assert parity(cell[1 - rail]) == LEFT[d][:4]
            assert contact(cell[1 - rail], GUARD[1 - rail])[0] == cell[1 - rail]
            seen.append(parity(cell[rail]))
            cell[rail], guard[rail] = contact(cell[rail], guard[rail])
        assert " ".join(seen) == LEFT[d]
        assert tuple(cell) == after[:2] and tuple(guard) == GUARD
        for kind, (x, y) in enumerate(((SENT[d], WIRE[d][0]),
                                       (neg(IN), WIRE[d][1]))):
            start, seen = (x, y), []
            assert contact(x, y)[1] == (SENT[d] if kind else neg(IN))
            for _ in range(5):
                assert parity(x) == parity(y) and x != y
                assert norm(x) not in ANSWER and norm(y) not in ANSWER
                seen.append(parity(x))
                x, y = contact(x, y)
            assert (x, y) == start and " ".join(seen) == ROWS[d][kind]
            assert len(set(seen)) == 5 and "0000" not in seen
        assert parity(SENT[-d]) not in ROWS[d][0].split()
    print("local identities, both orientations and both answers: PASS")


def layout():
    for depth in range(11):
        tree = Tree(depth)
        pairs = 0
        for (x, y), cell in tree.cells.items():
            assert 2 <= x < tree.nx - 1 and 2 <= y < tree.ny - 1
            for rail, word in enumerate(cell):
                site = (x + 1, y) if rail == 3 else (x, y + 1)
                if word != ZERO and tree.cells.get(site, EMPTY)[rail] != ZERO:
                    pairs += 1
        assert len(tree.node) == 2 ** (depth + 1) - 1
        assert pairs == sum(tree.path.values()) + 2 * len(tree.node)
        print("layout D", depth, "torus", tree.nx, tree.ny, "sites measured",
              len(tree.node), "Q", account(tree.cells)[3], "PASS")


def orbit(tree, data):
    start = field = tree.prepare(data)
    names, writes, period = schedule(tree, data)
    where = [tree.node[k] for k in names]
    idle = {s for s in tree.node.values() if s not in where}
    bit, total, held, balance = 0, 0, 0, account(start)
    for time in range(1, period + 1):
        old = field, bit
        field, bit, moved, tags = tick(field, tree.nx, tree.ny, bit)
        if tree.depth < 4:
            assert inverse(field, tree.nx, tree.ny, bit) == old
        total += len(tags)
        assert not any(s in idle for s, _ in moved)
        assert not any(s in idle for s in tags)
        for s, t, k in zip(where, writes, names):
            if time <= writes[-1]:
                assert tags.get(s) == ((2 if data[k] == 1 else 1)
                                       if time == t else None)
        seen = answers(field)
        due = {s: data[k] for s, t, k in zip(where, writes, names) if t <= time}
        if time <= writes[-1] + 8:
            assert seen == due
            held += time >= writes[-1]
        else:
            assert where[-1] not in seen
        assert (field == start) == (time == period)
    assert bit == 0 and held == 9 and total == 2 * (tree.depth + 1)
    assert account(field) == balance
    return period, balance


def cases(tree):
    names = list(tree.node)
    if tree.depth <= 2:
        for z in product((1, -1), repeat=len(names)):
            yield dict(zip(names, z))
        return
    for z in product((1, -1), repeat=tree.depth + 1):
        data = {k: (-1) ** (len(k) + k.count(1)) for k in names}
        for i, d in enumerate(z):
            data[z[:i]] = d
        yield data


def orbits():
    for depth in range(5):
        tree = Tree(depth)
        periods, balances = [], set()
        for data in cases(tree):
            period, balance = orbit(tree, data)
            periods.append(period)
            balances.add(balance)
        assert len(balances) == 1
        print("orbits D", depth, "all inputs" if depth <= 2 else "all paths",
              len(periods), "periods", min(periods), "to", max(periods), "PASS")


def sent_word():
    tree, swaps, cuts = Tree(3), 0, 0
    for data in cases(tree):
        names, writes, _ = schedule(tree, data)
        for level in range(3):
            name, write, d = names[level], writes[level], data[names[level]]
            rail, sign = 3 - level % 2, (-1) ** level
            field, bit = tree.prepare(data), 0
            for _ in range(write):
                field, bit, _, _ = tick(field, tree.nx, tree.ny, bit)
            site = tree.node[name]
            assert field[site][rail] == times(sign, SENT[d])
            other = put(field, site, rail, times(sign, SENT[-d]))
            state, b, tags = other, bit, {}
            wait = tree.path[name + (-d,)] + (d == 1)
            for i in range(wait):
                assert not tags
                state, b, _, tags = tick(state, tree.nx, tree.ny, b)
            child = name + (-d,)
            assert tags == {tree.node[child]: 2 if data[child] == 1 else 1}
            swaps += 1
            empty = put(field, site, rail, ZERO)
            state, b = empty, bit
            for i in range(10):
                state, b, _, tags = tick(state, tree.nx, tree.ny, b)
                assert not tags
            assert (state, b) == (empty, bit)
            cuts += 1
    print("sent word D 3 exchanged", swaps, "removed", cuts, "PASS")


def other_bit():
    count = 0
    for depth in range(3):
        tree = Tree(depth)
        for data in cases(tree):
            if data[()] == -1 and depth:
                continue
            start = tree.prepare(data)
            one, bit, moved, tags = tick(start, tree.nx, tree.ny, 1)
            assert not moved and set(tags) == {tree.node[()]}
            two, bit, moved, tags = tick(one, tree.nx, tree.ny, bit)
            assert not moved and set(tags) == {tree.node[()]}
            assert (two, bit) == (start, 1)
            count += 1
    print("initial bit 1 returns after 2 ticks without a second measurement",
          count, "PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert mul(I, J) == ONE and norm(J) == (2, -1)
    local()
    layout()
    orbits()
    sent_word()
    other_bit()
    print("VERIFY PASS")
