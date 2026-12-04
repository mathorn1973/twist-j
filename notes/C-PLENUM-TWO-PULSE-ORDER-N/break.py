"""Same-session blind breaker for the two constructed apparatuses, B and C."""
from functools import lru_cache
from itertools import product

# Z[z]/Phi5. Work with FIVE cyclic coefficients. Translation of every
# coefficient by a common integer represents the same element.
def canon(v):
    low = min(v)
    return tuple(n - low for n in v)


def z(n):
    return canon((n, 0, 0, 0, 0))


@lru_cache(None)
def add(x, y):
    return canon(tuple(a + b for a, b in zip(x, y)))


@lru_cache(None)
def sub(x, y):
    return canon(tuple(a - b for a, b in zip(x, y)))


@lru_cache(None)
def mul(x, y):
    return canon(tuple(sum(x[k] * y[(i-k) % 5] for k in range(5)) for i in range(5)))


@lru_cache(None)
def bar(x):
    return tuple(x[(-i) % 5] for i in range(5))


zero, one, two = map(z, (0, 1, 2))
rho = (0, 0, 1, 0, 0)
w = sub(one, rho)
J = add(one, rho)
u = add(z(3), rho)
middle = sub(sub(two, rho), mul(rho, rho))
neg = lambda x: sub(zero, x)


@lru_cache(None)
def contact(a, b, inverse=False):
    difference = sub(a, b)
    if any(d % 2 for d in difference):
        return a, b
    half = tuple(d // 2 for d in difference)
    relative = mul(half, sub(bar(rho) if inverse else rho, one))
    return add(a, relative), sub(b, relative)


def accounts(field):
    total, herm = zero, zero
    for rail in field:
        for x in rail:
            total = add(total, x)
            herm = add(herm, mul(x, bar(x)))
    numerator = 5 * herm[0] - sum(herm)
    assert numerator % 2 == 0
    return total, herm, numerator // 2


class Device:
    def __init__(self, letter):
        self.letter = letter
        if letter == 'B':
            self.states = (zero, w)
            self.words = (neg(J), one, two)  # write zero, idle, write one
            self.wall = rho
        else:
            self.states = (w, middle)
            self.words = (neg(u), zero, u)
            self.wall = zero

    def local(self, state, drive):
        if self.letter == 'B':
            nxt, out = contact(state, drive)
            return nxt, out, None
        signal, spent = contact(drive, u)
        nxt, out = contact(state, signal)
        return nxt, out, spent

    def full(self, start, placements, size):
        mem = [self.wall] * size
        mem[0] = self.states[start]
        drive = [self.words[1]] * size
        for site, input_id in placements.items():
            drive[site % size] = self.words[input_id]
        if self.letter == 'B':
            return (mem, drive, [one] * size)
        return (mem, drive, [u] * size, [zero] * size, [zero] * size)

    def step(self, field, inverse=False):
        rails = [r.copy() for r in field]
        def move(back):
            # Index-shift directly, independent of the two SWAP layers.
            for idx, rail in enumerate(rails[1:], 1):
                go_right = idx == 1 if self.letter == 'B' else idx in (1, 2)
                if go_right != back:
                    rails[idx] = rail[-1:] + rail[:-1]
                else:
                    rails[idx] = rail[1:] + rail[:1]
        if inverse:
            move(True)
        mem, drive = rails[:2]
        if self.letter == 'B':
            for i, (a, b) in enumerate(zip(mem, drive)):
                mem[i], drive[i] = contact(a, b, inverse)
        else:
            ref = rails[2]
            if inverse:
                mem[0], drive[0] = contact(mem[0], drive[0], True)
                drive[0], ref[0] = contact(drive[0], ref[0], True)
            else:
                drive[0], ref[0] = contact(drive[0], ref[0])
                mem[0], drive[0] = contact(mem[0], drive[0])
        if not inverse:
            move(False)
        return tuple(rails)


def check(letter):
    d = Device(letter)
    # Markov closure on all finite histories follows from these six local
    # rows plus unperturbed propagation of every emitted word through walls.
    rows = []
    for current, s in enumerate(d.states):
        for k, inp in enumerate(d.words):
            ns, out, spent = d.local(s, inp)
            correct = current if k == 1 else k // 2
            assert ns == d.states[correct]
            pairs = [(s, inp), (ns, out)]
            if letter == 'C':
                pairs[0] += (u,)
                pairs[1] += (spent,)
            assert accounts([pairs[0]]) == accounts([pairs[1]])
            if letter == 'B':
                for v in [inp, out]:
                    assert contact(d.wall, v) == (d.wall, v)
            rows.append((current, k, ns, out))
    # Probe must separate both old states even though it writes the same bit.
    out = tuple(d.local(s, d.words[2])[1] for s in d.states)
    assert out[0] != out[1]
    orientations = 0
    for state in (0, 1):
        for history in product(range(3), repeat=6):
            bit, actual = state, d.states[state]
            for a in history:
                if a != 1:
                    bit = a // 2
                actual = d.local(actual, d.words[a])[0]
                assert actual == d.states[bit]
            orientations += 1
    rings = equalities = 0
    for size, first, second, probe, final in (
        (32, 2, 5, 10, 13), (71, 3, 21, 45, 52), (97, 7, 39, 72, 84)):
        for begin in (0, 1):
            initial_accounts = None
            for a, b in ((0, 2), (2, 0)):
                source = d.full(begin, {-first: a, -second: b, -probe: 2}, size)
                field = source
                invariant = accounts(source)
                if initial_accounts is None:
                    initial_accounts = invariant
                else:
                    assert initial_accounts == invariant
                last = begin
                for tick in range(1, final + 1):
                    field = d.step(field)
                    assert accounts(field) == invariant
                    if tick == first + 1:
                        last = a // 2
                    if tick == second + 1:
                        last = b // 2
                    if tick == probe + 1:
                        assert field[1][1] == out[last]
                        last = 1
                    assert field[0][0] == d.states[last]
                    equalities += 1
                for _ in range(final):
                    field = d.step(field, inverse=True)
                    assert accounts(field) == invariant
                assert field == source
                rings += 1
    print(letter, 'truth_rows', len(rows), 'length6_words_with_two_starts', orientations,
          'no_wrap_trials', rings, 'full_step_comparisons', equalities,
          'readouts_at_old_0_and_1_ascending_powers_mod_Phi5',
          tuple(tuple(n - x[4] for n in x[:4]) for x in out))


def adversarial_finite_word():
    # Stress the affine-coset argument on additional nonsymmetric preparations.
    rho2 = mul(rho, rho)
    stock = [(-3, rho), (2, two), (7, w), (0, rho2)]
    pairs = ((0,1), (2,1), (0,3), (2,0), (1,3), (3,2), (1,0))
    def record(amplitude):
        slots = [add(z(s * amplitude), v) for s,v in stock]
        for a,b in pairs:
            slots[a], slots[b] = contact(slots[a], slots[b])
            slots[0], slots[2] = slots[2], slots[0]
        return tuple(slots)
    stride = 2 ** len(pairs)
    for t in range(-stride, stride):
        left, center, right = map(record, (t-stride, t, t+stride))
        assert all(sub(c,a) == sub(b,c) for a,c,b in zip(left,center,right))
    print('affine_residue_test', 'contacts', len(pairs), 'stride', stride,
          'central_indices', 2 * stride, 'outputs', len(stock))


if __name__ == '__main__':
    check('B')
    check('C')
    adversarial_finite_word()
