"""Exact finite illustrations B and C. Coordinates use (1, rho, rho^2, rho^3)."""

from functools import lru_cache


N = 32
ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
RHO = (0, 1, 0, 0)
RHO4 = (-1, -1, -1, -1)
TWO = (2, 0, 0, 0)
J = (1, 1, 0, 0)
NEG_J = (-1, -1, 0, 0)
W = (1, -1, 0, 0)
U = (3, 1, 0, 0)
NEG_U = (-3, -1, 0, 0)
R1 = (2, -1, -1, 0)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


@lru_cache(maxsize=None)
def mul(x, y):
    cyc = [0] * 5
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            cyc[(i + j) % 5] += a * b
    return tuple(a - cyc[4] for a in cyc[:4])


def conjugate(x):
    cyc = [0] * 5
    for i, a in enumerate(x):
        cyc[-i % 5] = a
    return tuple(a - cyc[4] for a in cyc[:4])


@lru_cache(maxsize=None)
def h(x):
    return mul(x, conjugate(x))


@lru_cache(maxsize=None)
def q(x):
    numerator = 5 * sum(a * a for a in x) - sum(x) ** 2
    assert numerator % 2 == 0
    return numerator // 2


@lru_cache(maxsize=None)
def contact(x, y, factor):
    difference = sub(x, y)
    if any(a % 2 for a in difference):
        return x, y
    half = tuple(a // 2 for a in difference)
    change = mul(sub(factor, ONE), half)
    return add(x, change), sub(y, change)


def sum_field(state):
    s, herm, halftrace = ZERO, ZERO, 0
    for lane in state:
        for word in lane:
            s = add(s, word)
            herm = add(herm, h(word))
            halftrace += q(word)
    assert 2 * halftrace == 5 * herm[0] - sum(herm)
    return s, herm, halftrace


def excess(ledger, background):
    return (sub(ledger[0], background[0]), sub(ledger[1], background[1]),
            ledger[2] - background[2])


def stationary_contacts(state, apparatus, factor):
    receiver = state[0]
    pulse = state[1]
    if apparatus == "B":
        for i in range(N):
            old = receiver[i], pulse[i]
            receiver[i], pulse[i] = contact(*old, factor)
            if i:
                assert old == (receiver[i], pulse[i])
    else:
        ref = state[3]
        if factor == RHO:
            pulse[0], ref[0] = contact(pulse[0], ref[0], factor)
            receiver[0], pulse[0] = contact(receiver[0], pulse[0], factor)
        else:
            receiver[0], pulse[0] = contact(receiver[0], pulse[0], factor)
            pulse[0], ref[0] = contact(pulse[0], ref[0], factor)


def swap_layer(right, left, offset):
    for i in range(N):
        j = (i + offset) % N
        left[i], right[j] = right[j], left[i]


def tick(previous, apparatus, backward=False):
    state = [list(lane) for lane in previous]
    if not backward:
        stationary_contacts(state, apparatus, RHO)
    for lane in range(1, len(state), 2):
        right, left = state[lane:lane + 2]
        offsets = (1, 0) if backward else (0, 1)
        for offset in offsets:
            swap_layer(right, left, offset)
    if backward:
        stationary_contacts(state, apparatus, RHO4)
    return tuple(tuple(lane) for lane in state)


def background(apparatus):
    values = (RHO, ONE, ONE) if apparatus == "B" else (ZERO, ZERO, ZERO, U, U)
    state = [[v] * N for v in values]
    if apparatus == "C":
        state[0][0] = W
    return tuple(tuple(lane) for lane in state)


def run(apparatus, initial_bit, order):
    base = background(apparatus)
    assert tick(base, apparatus) == base
    bits = (ZERO, W) if apparatus == "B" else (W, R1)
    plus, minus = (TWO, NEG_J) if apparatus == "B" else (U, NEG_U)
    inputs = {"+": plus, "-": minus}
    state = [list(lane) for lane in base]
    state[0][0] = bits[initial_bit]
    state[1][-2] = inputs[order[0]]
    state[1][-5] = inputs[order[1]]
    state[1][-10] = plus
    history = [tuple(tuple(lane) for lane in state)]
    base_accounts = sum_field(base)
    accounts = excess(sum_field(history[0]), base_accounts)
    expected_bit = initial_bit
    checkpoints = []
    for n in range(1, 14):
        state = tick(history[-1], apparatus)
        history.append(state)
        assert excess(sum_field(state), base_accounts) == accounts
        if n in (3, 6, 11):
            value = {3: order[0], 6: order[1], 11: "+"}[n]
            expected_bit = int(value == "+")
            checkpoints.append(expected_bit)
        assert state[0][0] == bits[expected_bit]
    read_state = history[11]
    output = read_state[1][1]
    expected = plus if order[-1] == "+" else add(plus, sub(*bits))
    assert output == expected
    # The three positions are distinct and each moves one place per tick.
    # Hence these are the spent words from the two writes and the read.
    spent_pulses = tuple(history[13][1][(13 - d) % N] for d in (2, 5, 10))
    assert spent_pulses[2] == output
    spent_refs = tuple(history[13][3][(13 - d) % N] for d in (2, 5, 10)) if apparatus == "C" else ()
    state = history[-1]
    for previous in reversed(history[:-1]):
        state = tick(state, apparatus, backward=True)
        assert state == previous
        assert excess(sum_field(state), base_accounts) == accounts
    print(f"{apparatus} init={initial_bit} order={order} "
          f"bits@3,6,11={tuple(checkpoints)} read@11,+1={output} "
          f"spent@13={spent_pulses} spent_refs@13={spent_refs}")
    return accounts


def main():
    print("Basis=(1,rho,rho^2,rho^3) ring=32 horizon=13")
    for apparatus in ("B", "C"):
        for initial_bit in (0, 1):
            accounts = [run(apparatus, initial_bit, order) for order in ("+-", "-+")]
            assert accounts[0] == accounts[1]
            s, herm, halftrace = accounts[0]
            print(f"{apparatus} init={initial_bit} equal_launch S={s} H={herm} Q={halftrace}")
    print("8/8 PASS; 104 forward full ticks; 104 inverse full ticks; all ledgers and inverse states exact.")


if __name__ == "__main__":
    main()
