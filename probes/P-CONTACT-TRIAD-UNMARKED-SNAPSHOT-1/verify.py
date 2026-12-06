"""Full, reversible wire audit of an unmarked three-site contact-clock snapshot."""
from functools import reduce


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def scale(n, a):
    return tuple(n*x for x in a)


def mul(a, b):
    coefficients = [0]*5
    for i, x in enumerate(a):
        for k, y in enumerate(b):
            coefficients[(i+k) % 5] += x*y
    return tuple(x-coefficients[4] for x in coefficients[:4])


def bar(a):
    lifted = (a[0], 0, a[3], a[2], a[1])
    return tuple(x-lifted[4] for x in lifted[:4])


one = (1, 0, 0, 0)
zero = scale(0, one)
rho = (0, 0, 1, 0)  # second power of the polynomial-basis fifth root
J, D = add(one, rho), sub(one, rho)
Ji = (0,-1,-1,0)
assert mul(J, Ji) == one
phases = [one]
for k in range(4):
    phases.append(mul(phases[-1], rho))
five_over_D = reduce(add, [scale(4-i, phases[i]) for i in range(4)])
assert mul(five_over_D, D) == scale(5, one)


def apply(row, i, j, inverse=False):
    a, b = row[i], row[j]
    diff = sub(a, b)
    if any(v % 2 for v in diff):
        return
    half = tuple(v//2 for v in diff)
    increment = sub(mul(phases[-1] if inverse else rho, half), half)
    row[i], row[j] = add(a, increment), sub(b, increment)


def accounts(row):
    return reduce(add, row), reduce(add, (mul(a, bar(a)) for a in row))


def template(e, p):
    offset = sub(p, e)
    w = mul(mul(Ji, Ji), offset)
    residue5 = (-sum(offset) * pow(4, -1, 5)) % 5
    w = add(w, scale(2*((residue5-sum(w))*pow(2,-1,5) % 5), one))
    nh = mul(five_over_D, add(offset, scale(2, mul(rho, mul(J,w)))))
    assert all(v % 5 == 0 for v in nh)
    h = tuple(v//5 for v in nh)
    return add(e,scale(4,w)), sub(e,scale(2,mul(J,w))), add(e,scale(2,h))


def circuit(e, u, d, order):
    # The first three slots are placeholders. No part of the compilation reads them.
    row = [e, e, e, e]
    steps = []
    normalized = []
    for source in (0, 2):
        for _ in range(d):
            normalized.append((source, len(row)))
            row.append(e)
    steps.extend(normalized)
    amplitude = u
    for _ in range(d):
        amplitude = mul(J, amplitude)
    targets = [mul(amp, amplitude) for amp in phases]
    bank = []
    for i in order:
        off = targets[i]
        p = add(e, add(off, scale(2, mul(Ji, off))))
        n = len(row)
        row.extend(template(e, p))
        steps.extend([(2,n), (2,n+1), (n+1,n+2)])
        bank.append(n+1)
    steps.extend((0,i) for i in bank)
    steps.append((0,3))
    steps.extend(pair for pair in reversed(normalized) for _ in range(4))
    assert len(steps) == 10*d+21
    return row, steps, targets


def run_orbit(e, u, d, order):
    r = scale(2**d, u)
    clock = [add(e,r), sub(e,r), e]
    start = clock[:]
    period_segment = (4**(1+d)-1)//3
    ready, steps, targets = circuit(e, u, d, order)
    outputs = set()
    for t in range(5*period_segment):
        k, offset = divmod(t, period_segment)
        marked = offset == 0
        assert (clock[2] == e) == marked and clock[0] != e
        if marked:
            assert sub(clock[0],e) == mul(r,phases[k])
        row = ready[:]
        row[:3] = clock
        before = row[:]
        old_accounts = accounts(row)
        for i,j in steps:
            apply(row,i,j)
        expected = add(e, mul(D, mul(Ji,targets[k]))) if marked else e
        assert row[3] == expected and row[:3] == clock
        assert row[4:4+2*d] == before[4:4+2*d]
        assert accounts(row) == old_accounts
        outputs.add(row[3])
        for i,j in reversed(steps):
            apply(row,i,j,inverse=True)
        assert row == before
        apply(clock,0,1)
        apply(clock,1,2)
        assert (clock == start) == (t+1 == 5*period_segment)
    assert len(outputs) == (5 if d == 0 else 6)
    return 5*period_segment


if __name__ == '__main__':
    fixtures = [
        ((3,-1,4,0), (1,2,-1,0), (4,3,2,1,0)),
        ((-2,0,1,5), (0,1,1,-1), (1,4,2,0,3)),
        ((0,-3,1,2), (3,-2,0,1), (2,1,0,4,3)),
    ]
    n = sum(run_orbit(e,u,d,order) for e,u,order in fixtures for d in range(4))
    print('G1 full source periods and third-word exact mark selector: 12 orbits')
    print(f'G2 one-port material read, nonmark idle, source and anchors restored: {n} snapshots')
    print(f'G3 bilateral accounts and inverse on every prepared wire: {n} snapshots')
    print('Cost: 10*d+21 forward contacts per paused snapshot, common ready apparatus.')
