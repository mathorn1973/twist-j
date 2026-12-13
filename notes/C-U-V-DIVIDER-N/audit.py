"""NON-CANONICAL L1 reproduction of C-U-V-DIVIDER-N. See PREREG.md."""
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
from runpy import run_path


def require(ok, *witness):
    if not ok:
        raise AssertionError(witness)


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "probes/P-U-NATIVE-MEMORY-EVENT-1/verify.py"
PIN = "61b84f7d6f9c02f74c2227b29ae43bd90c1253a8056ca2e0a1c4f37266797528"
require(sha256(SOURCE.read_bytes()).hexdigest() == PIN, "source pin")
# Import the pinned arithmetic definitions. Do not invoke the probe main.
native = run_path(str(SOURCE))
step = native["step_bit"]
g = native["generator"]
F = range(5)
BITS = (0, 1)
SIGNS = (1, 4)
X0 = (0, 0, 3, 4, 4, 0)
Y0 = (1, 0, 0, 0, 4, 0)


def z(x):
    return sum(x) % 5


def L(x):
    return (x[0] - x[2] - 2 * (x[1] - x[3])) % 5


def v(x):
    return (x[1] + x[3]) % 5


def ratio(a, b):
    return a * pow(b, -1, 5) % 5


def shift(s, amount):
    return s[:4] + ((s[4] + amount) % 5, s[5])


def mix(s, x, sign):
    return tuple((a + sign*b) % 5 for a, b in zip(s, x))


def tick(x, y, h, t, connected=True):
    """The round has no counter argument. The link uses the old source."""
    mark = x[0] if connected else 0
    xp = step(x, t)
    yp = mix(step(shift(y, mark-1), t), xp, -1)
    hp = mix(step(shift(h, -1), t), xp, -1)
    return xp, yp, hp


def source_check(cells):
    coarse = {x for x in cells if z(x) in SIGNS and v(x) in SIGNS
              and L(x) == 0 and x[0] == (1 + v(x)) % 5}
    stable = coarse.copy()
    while True:
        keep = {x for x in stable if all(step(x, t) in stable for t in BITS)}
        if keep == stable:
            break
        stable = keep
    reach = {X0}
    while True:
        extra = {step(x, t) for x in reach for t in BITS} - reach
        if not extra:
            break
        reach.update(extra)
    explicit = {x for x in cells if z(x) in SIGNS and x[1] in BITS
                and x[:4] == (2*x[1], x[1], (2*x[1]-2) % 5, (x[1]-1) % 5)}
    require(len(coarse) == 100 and len(stable) == 20, "cardinality")
    require(stable == reach == explicit, "domain", stable ^ reach, stable ^ explicit)
    exits = 0
    for x in coarse - stable:
        for t in BITS:
            leaves = step(x, t) not in coarse
            require(leaves == (z(x) != (2*t-1) % 5), "exit", x, t)
            exits += int(leaves)
    require(exits == 80, exits)
    print("coarse=100 stable=reachable=20 other_states=80 exits=80 stays=80")
    return stable


def memory_check(X, cells):
    Y = {s for s in cells if z(s) == 0 and L(s) != 0}
    next_h = {L(s): s for s in sorted(Y)}
    counts = Counter(map(L, Y))
    require(counts == {a: 625 for a in (1, 2, 3, 4)}, counts)
    for s in Y:
        require(g(3, g(4, s)) == shift(s, -1), "shift", s)
    totals = [0, 0]
    triples = calibrated = 0
    for x, t in product(sorted(X), BITS):
        w = 2*t - 1
        xp = step(x, t)
        require(xp in X and xp[1] == 1-x[1] and L(xp) == 0
                and z(xp) == w % 5, "source", x, t)
        require(g((z(x)+2*t) % 5, xp) == x, "source inverse", x, t)
        responses = []
        for slot, mark in enumerate((x[0], 0)):
            out = set()
            signs = {}
            before_z = (mark-1) % 5
            require(before_z == (v(x) if slot == 0 else 4), "entry", x, slot)
            for s in Y:
                raw = shift(s, mark-1)
                sp = mix(step(raw, t), xp, -1)
                factor = -v(x)*w if slot == 0 else w
                require(sp in Y and L(sp) == (factor*L(s)) % 5,
                        "slot", x, t, slot, s, sp)
                inv = g((before_z+2*t) % 5, mix(sp, xp, 1))
                require(shift(inv, 1-mark) == s, "inverse", x, t, slot, s)
                require(signs.setdefault(L(s), L(sp)) == L(sp), "factor", s)
                totals[slot] += 1
                out.add(sp)
            require(out == Y, "onto", x, t, slot)
            responses.append(signs)
        A, B = responses
        for a, b in product(counts, repeat=2):
            old = ratio(a, b)
            new = ratio(A[a], B[b])
            require(new == (-v(x)*old) % 5, "ratio", a, b, x, t)
            require(ratio(B[a], B[b]) == old, "open link")
            other_h = mix(step(shift(next_h[b], -1), 1-t), xp, -1)
            require(ratio(A[a], L(other_h)) == -new % 5 and z(other_h) != 0,
                    "opposite auxiliary bits", x, t, a, b)
            n = counts[a]*counts[b]
            triples += n
            if old in SIGNS:
                require(int(new == 4) == (int(old == 4) ^ x[1]), "XOR")
                calibrated += n
    require(totals == [100000, 100000], totals)
    require(triples == 250000000 and calibrated == 125000000, triples, calibrated)
    print("slot transitions with inverses: y=100000 h=100000")
    print("factored joint inputs including t: nonzero=250000000 ratio_sign=125000000")


def example():
    on = off = (X0, Y0, Y0)
    hits = []
    for n in range(62):
        x, y, h = on
        D = int(L(y) != L(h))
        require(L(y) in SIGNS and L(h) in SIGNS and 2*D+x[1] == n % 4, n, on)
        require(x == off[0] and off[1] == off[2], "disconnected", n, off)
        if n in (31, 61):
            hits.append((x, L(y), L(h), D))
            print("n", n, "source", x, "L(y) L(h) D", L(y), L(h), D)
        if n < 61:
            t = n.bit_count() % 2
            on = tick(*on, t)
            off = tick(*off, t, connected=False)
    common = (2, 1, 0, 0, 1, 0)
    require(hits == [(common, 4, 1, 1), (common, 4, 4, 0)], hits)


if __name__ == "__main__":
    cells = list(product(F, repeat=6))
    memory_check(source_check(cells), cells)
    example()
    print("PASS")
