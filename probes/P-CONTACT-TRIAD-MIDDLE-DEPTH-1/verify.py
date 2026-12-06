"""One fixed native read program versus the independently stepped three-word clock."""
from collections import Counter
from itertools import product


ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def scale(a, n):
    return tuple(n * x for x in a)


def rotate(a):
    x, y, z, t = a
    return -t, x - t, y - t, z - t


def j_times(a):
    return add(a, rotate(a))


def j_inverse(a):
    r = rotate(a)
    return scale(add(r, rotate(rotate(r))), -1)


def valuation(a):
    nonzero = [abs(x) for x in a if x]
    return min(((x & -x).bit_length() - 1 for x in nonzero), default=float("inf"))


def contact(a, b, inverse=False):
    delta = sub(a, b)
    if any(x % 2 for x in delta):
        return a, b
    half = tuple(x // 2 for x in delta)
    turned = rotate(half)
    if inverse:
        for _ in range(3):
            turned = rotate(turned)
    shift = sub(turned, half)
    return add(a, shift), sub(b, shift)


def clock(a, b, c):
    a, b = contact(a, b)
    b, c = contact(b, c)
    return a, b, c


def trace_energy(a):
    return 5 * sum(x * x for x in a) - sum(a) ** 2


def accounts(words):
    return (tuple(map(sum, zip(*words))),
            sum(trace_energy(a) for a in words),
            sum(trace_energy(j_times(a)) for a in words))


def turns(a):
    out = [a]
    for _ in range(4):
        out.append(rotate(out[-1]))
    assert rotate(out[-1]) == a
    return out


class FixedReader:
    def __init__(self, center, radial, depth):
        self.depth = depth
        self.center = center
        anchor_phase = radial
        if depth:
            for _ in range(depth - 1):
                anchor_phase = j_times(anchor_phase)
            anchor_phase = sub(anchor_phase, rotate(anchor_phase))
        offsets = turns(scale(anchor_phase, -1))
        self.templates = [add(center, x) for x in offsets]
        u = [j_inverse(x) for x in offsets]
        assert [j_times(x) for x in u] == offsets
        self.pins = [add(a, scale(v, 2)) for a, v in zip(self.templates, u)]
        self.compensation = [sub(v, rotate(v)) for v in u]
        self.records = [add(center, x) for x in self.compensation]
        assert len(set([center, *self.records])) == 6
        parity = {tuple(x % 2 for x in a) for a in [center, *self.templates]}
        assert len(parity) == 6
        anchors = [(0, i + 1) for i in range(depth)]
        self.edges = anchors.copy()
        self.edges.extend((depth, depth + 1 + i) for i in range(6))
        for edge in reversed(anchors):
            self.edges.extend([edge] * 4)
        assert len(self.edges) == 5 * depth + 6

    def audit(self, source, phase):
        # The edge schedule is complete before the input is supplied.
        # The expected phase is used only after applying every forward contact.
        before = [source, *([self.center] * self.depth), *self.pins, self.center]
        state = before.copy()
        for a, b in self.edges:
            state[a], state[b] = contact(state[a], state[b])
        want = before.copy()
        if phase is not None:
            want[-1] = self.records[phase]
            pin = self.depth + 1 + phase
            want[pin] = sub(want[pin], self.compensation[phase])
        assert state == want
        assert accounts(state) == accounts(before)
        for a, b in reversed(self.edges):
            state[a], state[b] = contact(state[a], state[b], inverse=True)
        assert state == before


def fixture(mask):
    residue = tuple((mask >> i) & 1 for i in range(4))
    radial = add(residue, scale((mask % 3 - 1, 2 - mask % 4, -(mask % 5), 1), 2))
    center = (mask % 7 - 3, 1 - mask % 3, mask % 5, -(mask % 4))
    return center, radial


def one_orbit(center, radial, depth):
    assert valuation(radial) == 0
    base = scale(radial, 2 ** depth)
    start = add(center, base), sub(center, base), center
    deep = [(add(center, r), sub(center, r), center) for r in turns(base)]
    reader = FixedReader(center, radial, depth)
    span = (4 ** (depth + 1) - 1) // 3
    period = 5 * span
    current = start
    counts = Counter()
    for tick in range(period):
        x, y, z = current
        whole_depth = min(valuation(sub(x, y)), valuation(sub(y, z)), valuation(sub(z, x)))
        assert whole_depth == valuation(sub(y, center))
        counts[whole_depth] += 1
        phase = tick // span if tick % span == 0 else None
        assert (phase is not None) == (whole_depth == depth)
        if phase is not None:
            assert current == deep[phase]
        reader.audit(y, phase)
        current = clock(x, y, z)
        assert (current == start) == (tick == period - 1)
    assert counts == {h: 5 * 4 ** (depth - h) for h in range(depth + 1)}
    return period


def main():
    for mask, depth in product(range(16), range(3)):
        a, b = fixture(mask)
        b = add(a, scale(b, 2 ** depth))
        pair = a, b
        for _ in range(4):
            pair = contact(*pair)
        assert pair == contact(a, b, inverse=True)
        assert contact(*pair) == (a, b)
    orbits = 0
    snapshots = 0
    for d, masks in enumerate([range(1, 16)] * 4 + [(1, 6, 9, 15), (11,)]):
        for mask in masks:
            snapshots += one_orbit(*fixture(mask), d)
            orbits += 1
    assert (orbits, snapshots) == (65, 22045)
    print("65 complete clock orbits; 22045 unmarked whole-tick snapshots; depths 0 through 5.")
    print("Middle-word valuation equals full difference depth; each depth histogram and all five deepest states agree.")
    print("One physical port; every source, normalization anchor, compensating pin and inverse agrees in the fixed 5d+6-contact circuit.")
    print("Two independent trace energies and the total cyclotomic word are conserved on every audited snapshot.")


if __name__ == "__main__":
    main()
