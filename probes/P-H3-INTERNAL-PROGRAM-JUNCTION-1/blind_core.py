#!/usr/bin/env python3
"""Same-session blind H3 countercheck using five circular coefficients."""

from dataclasses import dataclass
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
import json


ZERO = (0, 0, 0, 0, 0)
ONE = (1, 0, 0, 0, 0)
J = (1, 0, 1, 0, 0)
J_INVERSE = (0, -1, -1, 0, 0)
EMPTY_CELL = (ZERO, ZERO, ZERO, ZERO)


def canonical(values):
    tail = values[-1]
    return tuple(value - tail for value in values)


def integer(value):
    return value, 0, 0, 0, 0


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def negate(a):
    return tuple(-x for x in a)


def subtract(a, b):
    return tuple(x - y for x, y in zip(a, b))


def shift(a, exponent):
    """Multiply by j**exponent using the unordered five-power relation."""
    exponent %= 5
    return canonical(tuple(a[(index - exponent) % 5] for index in range(5)))


def scale(a, factor):
    return tuple(factor * x for x in a)


def by_j_unit(a):
    return add(a, shift(a, 2))


def by_j_unit_inverse(a):
    return negate(add(shift(a, 1), shift(a, 2)))


def half(a):
    if any(x % 2 for x in a):
        raise ValueError(f"nonintegral half of {a}")
    return tuple(x // 2 for x in a)


def total(values):
    result = ZERO
    for value in values:
        result = add(result, value)
    return result


@lru_cache(maxsize=65536)
def norm(a):
    return canonical(tuple(sum(a[i] * a[(i + power) % 5] for i in range(5))
                           for power in range(5)))


@lru_cache(maxsize=65536)
def trace_account(a):
    return sum((x - y) ** 2 for x, y in combinations(a, 2)) // 2


def four_coefficients(word):
    return word[:4]


def four_field(state):
    return tuple(tuple(four_coefficients(word) for word in cell) for cell in state)


@lru_cache(maxsize=65536)
def contact(left, right, backwards=False):
    difference = subtract(left, right)
    if any(entry % 2 for entry in difference):
        return left, right, False
    relative = half(difference)
    delta = subtract(shift(relative, -2 if backwards else 2), relative)
    return add(left, delta), subtract(right, delta), True


@lru_cache(maxsize=65536)
def collide(cell):
    r0, r2, clk, corr = cell
    md, rd = subtract(r0, r2), subtract(clk, corr)
    if any(entry % 2 for entry in (*md, *rd)):
        return cell, 0
    d, f = half(md), half(rd)
    jd, jf = by_j_unit(d), by_j_unit(f)
    if d != ZERO and norm(f) == norm(jd):
        dn, fn, tag = jd, by_j_unit_inverse(f), 1
    elif f != ZERO and norm(d) == norm(jf):
        dn, fn, tag = by_j_unit_inverse(d), jf, 2
    else:
        return cell, 0
    md, rd = subtract(dn, d), subtract(fn, f)
    return (add(r0, md), subtract(r2, md), add(clk, rd), subtract(corr, rd)), tag


@dataclass(frozen=True)
class Edge:
    rail: int
    first: int
    second: int
    admitted: bool
    first_before: tuple
    first_after: tuple


@dataclass(frozen=True)
class Tick:
    post_c: tuple
    field: tuple
    parity: int
    branches: tuple
    edges: tuple


class Torus:
    def __init__(self, nx, ny):
        if nx < 2 or ny < 2 or nx % 2 or ny % 2:
            raise ValueError("H3 torus must have positive even sizes at least two")
        self.nx = nx
        self.ny = ny
        self.sites = tuple((x, y) for x in range(nx) for y in range(ny))
        self.matchings = tuple(self.make_edges(parity) for parity in (0, 1))

    def index(self, x, y):
        return (x % self.nx) * self.ny + (y % self.ny)

    def make_edges(self, parity):
        edges = []
        for x, y in self.sites:
            if y % 2 == parity:
                for rail in range(3):
                    edges.append((rail, self.index(x, y), self.index(x, y + 1)))
            if x % 2 == parity:
                edges.append((3, self.index(x, y), self.index(x + 1, y)))
        return tuple(edges)

    def transport(self, field, parity, backwards=False, record=False):
        output = [list(cell) for cell in field]
        edge_log = []
        for rail, first, second in self.matchings[parity]:
            old, partner = field[first][rail], field[second][rail]
            left, right, admitted = contact(old, partner, backwards)
            output[first][rail] = left
            output[second][rail] = right
            if record:
                edge_log.append(Edge(rail, first, second, admitted, old, left))
        return tuple(map(tuple, output)), tuple(edge_log)

    def advance(self, field, parity, record=False):
        transported, edges = self.transport(field, parity, record=record)
        final, branches = zip(*(collide(cell) for cell in transported))
        return Tick(transported, final, 1 - parity, branches, edges)

    def retreat(self, field, parity):
        old_parity = 1 - parity
        post_c = tuple(collide(cell)[0] for cell in field)
        initial, _ = self.transport(post_c, old_parity, backwards=True)
        return initial, old_parity, post_c


def accounts(field):
    return (
        total(word for cell in field for word in cell[:2]),
        total(word for cell in field for word in cell[2:]),
        total(norm(word) for cell in field for word in cell),
        sum(trace_account(word) for cell in field for word in cell),
    )


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def packet(value):
    return (json.dumps(value, separators=(",", ":")) + "\n").encode("ascii")


@dataclass(frozen=True)
class Case:
    key: str
    host: Torus
    initial: tuple
    bit: int
    maximum: int


def rail_cell(d, f):
    return d, negate(d), f, negate(f)


def flow_row(a, b):
    return a, b, negate(a), negate(b)


def rows(host, top, bottom=None, matter=ZERO):
    if bottom is None:
        bottom = (ZERO,) * host.nx
    return tuple((matter, negate(matter), ZERO, (top if y == 0 else bottom)[x])
                 for x, y in host.sites)


def color_state(host, positive, negative):
    return tuple((positive if (x + y) % 2 == 0 else negative) for x, y in host.sites)


def phase_state(host, phase):
    relative = shift(ONE, 2 * phase)
    return color_state(host, rail_cell(ONE, add(ONE, relative)), rail_cell(ONE, subtract(ONE, relative)))


def case_roster():
    host = Torus(4, 2)
    rho = shift(ONE, 2)
    rho_squared = shift(ONE, 4)
    d = subtract(ONE, rho)
    flow_inputs = (
        ("FORWARD", integer(2), ZERO),
        ("REVERSE", ZERO, integer(2)),
        ("ZERO", add(ONE, rho_squared), subtract(ONE, rho_squared)),
        ("DENSITY_ALIAS", J, negate(d)),
        ("TRACE_BLIND", J, d),
    )
    for label, a, b in flow_inputs:
        yield Case(f"flow_{label}", host, rows(host, flow_row(a, b)), 0, 10)
    for n in range(-3, 4):
        yield Case(f"flow_n_{n}", host, rows(host, flow_row(integer(1 + n), integer(1 - n))), 0, 10)

    for size in (2, 4):
        torus = Torus(size, size)
        for k in range(5):
            yield Case(f"phase_{size}x{size}_k{k}", torus, phase_state(torus, k), 0, 18)
        relative = color_state(torus, rail_cell(ONE, J), rail_cell(ONE, negate(J)))
        yield Case(f"relative_{size}x{size}", torus, relative, 0, 10)

    for b in (0, 1):
        row = tuple(map(integer, (b + 1, b - 1, b + 1, b)))
        for parity in (0, 1):
            yield Case(f"memory_offset{b}_p{parity}", host, rows(host, row), parity, 18)
    forward = flow_row(integer(2), ZERO)
    reverse = flow_row(ZERO, integer(2))
    yield Case("product", host, rows(host, forward, tuple(map(integer, (2, 0, 2, 1)))), 0, 90)

    for group, stock in (("J", J), ("INVJ", J_INVERSE)):
        for direction, signal in (("FORWARD", forward), ("REVERSE", reverse)):
            yield Case(f"coupled_{group}_{direction}", host, rows(host, signal, matter=stock), 0, 32768)


@lru_cache(maxsize=65536)
def site_accounts(cell):
    return total(norm(word) for word in cell), sum(trace_account(word) for word in cell)


def edge_transfer(host, field, tick, case_key, elapsed):
    horizontal_q = [0] * host.nx
    vertical_q = [0] * host.ny
    horizontal_h = [ZERO] * host.nx
    vertical_h = [ZERO] * host.ny
    balance_q = [0] * len(field)
    balance_h = [ZERO] * len(field)
    admissions = 0
    changes = 0
    label = case_key, elapsed
    for edge in tick.edges:
        old_second = field[edge.second][edge.rail]
        new_second = tick.post_c[edge.second][edge.rail]
        transfer_h = subtract(norm(new_second), norm(old_second))
        transfer_q = trace_account(new_second) - trace_account(old_second)
        require(transfer_h == subtract(norm(edge.first_before), norm(edge.first_after)),
                (label, "Hermitian endpoint balance", edge))
        require(transfer_q == trace_account(edge.first_before) - trace_account(edge.first_after),
                (label, "scalar endpoint balance", edge))
        require(transfer_q % 5 == 0, (label, "contact trace current divisible by five", edge))
        difference = subtract(edge.first_before, old_second)
        require(edge.admitted == all(entry % 2 == 0 for entry in difference),
                (label, "literal C admission", edge))
        changed = edge.first_before != edge.first_after or old_second != new_second
        require(edge.admitted or not changed, (label, "refusal fixes both endpoints", edge))
        admissions += int(edge.admitted)
        changes += int(changed)
        balance_q[edge.first] -= transfer_q
        balance_q[edge.second] += transfer_q
        balance_h[edge.first] = subtract(balance_h[edge.first], transfer_h)
        balance_h[edge.second] = add(balance_h[edge.second], transfer_h)
        x, y = host.sites[edge.first]
        if edge.rail == 3:
            horizontal_q[x] += transfer_q
            horizontal_h[x] = add(horizontal_h[x], transfer_h)
        else:
            vertical_q[y] += transfer_q
            vertical_h[y] = add(vertical_h[y], transfer_h)

    for site, (old, post_c, post_b) in enumerate(zip(field, tick.post_c, tick.field)):
        old_h, old_q = site_accounts(old)
        new_h, new_q = site_accounts(post_c)
        require(site_accounts(post_b) == (new_h, new_q), (label, "B is spatially local", site))
        require((subtract(new_h, old_h), new_q - old_q) == (balance_h[site], balance_q[site]),
                (label, "site continuity", site))
    return (horizontal_q, vertical_q, horizontal_h, vertical_h), admissions, changes


def accumulate(old, new):
    return [[x + y for x, y in zip(old[i], new[i])] for i in range(2)] + [
        [add(x, y) for x, y in zip(old[i], new[i])] for i in range(2, 4)
    ]


def describe(case):
    host, initial, initial_bit, maximum = case.host, case.initial, case.bit, case.maximum
    field, parity = initial, initial_bit
    account = accounts(initial)
    trace = sha256(packet(["INITIAL", 0, parity, four_field(field)]))
    cuts = [[0] * host.nx, [0] * host.ny, [ZERO] * host.nx, [ZERO] * host.ny]
    branches = [0, 0, 0]
    admitted = 0
    changed = 0
    returned = None
    history = []
    phase_case = case.key.startswith(("phase_", "relative_"))
    for elapsed in range(1, maximum + 1):
        tick = host.advance(field, parity, record=True)
        label = case.key, elapsed
        require(accounts(tick.post_c) == accounts(tick.field) == account, (label, "complete accounts"))
        require(host.retreat(tick.field, tick.parity) == (field, parity, tick.post_c),
                (label, "complete inverse"))
        stage_cuts, stage_admitted, stage_changed = edge_transfer(host, field, tick, case.key, elapsed)
        cuts = accumulate(cuts, stage_cuts)
        admitted += stage_admitted
        changed += stage_changed
        for branch in tick.branches:
            branches[branch] += 1
        trace.update(packet(["C", elapsed, parity, four_field(tick.post_c)]))
        trace.update(packet(["B", elapsed, tick.parity, four_field(tick.field)]))
        if phase_case:
            history.append((field, parity, tick))
        field, parity = tick.field, tick.parity
        if (field, parity) == (initial, initial_bit):
            returned = elapsed
            require(all(len(set(axis)) == 1 for axis in cuts), (label, "complete parallel cut equality"))
            break

    if not case.key.startswith("coupled_"):
        require(returned == maximum, (case.key, "declared least complete return", returned))
    if phase_case:
        audit_phase(case, account, history)
    return {
        "nx": host.nx,
        "ny": host.ny,
        "initial_bit": initial_bit,
        "max_ticks": maximum,
        "initial_account": [*(four_coefficients(word) for word in account[:3]), account[3]],
        "executed_ticks": elapsed,
        "return_tick": returned,
        "trajectory_sha256": trace.hexdigest(),
        "endpoint_sha256": sha256(packet([four_field(field), parity])).hexdigest(),
        "branch_counts": branches,
        "horizontal_q_cuts": cuts[0],
        "vertical_q_cuts": cuts[1],
        "horizontal_h_cuts": [four_coefficients(word) for word in cuts[2]],
        "vertical_h_cuts": [four_coefficients(word) for word in cuts[3]],
        "admitted_C_pairs": admitted,
        "changed_C_pairs": changed,
    }


def gaps(cell):
    d, f = cell[0], cell[2]
    require(cell == rail_cell(d, f), "two-color carrier has zero site means")
    return d, f


def color_cells(host, field):
    positive = field[host.index(0, 0)]
    negative = field[host.index(1, 0)]
    require(field == color_state(host, positive, negative), "literal two-color expansion")
    return gaps(positive), gaps(negative)


def phase_ready(host, field):
    (d, f), (other_d, other_f) = color_cells(host, field)
    return d == other_d == ONE and add(f, other_f) == integer(2)


def fixed_read(host, field):
    (_, f), (_, other_f) = color_cells(host, field)
    value = subtract(f, ONE)
    require(value == half(subtract(f, other_f)), "same-point ready reading equals marked pair reading")
    return value


def check_color_reduction(host, old, tick):
    (d, f), (other_d, other_f) = color_cells(host, old)
    da, db, _ = contact(d, other_d)
    fa, fb, _ = contact(f, other_f)
    before_a, before_b = rail_cell(da, fa), rail_cell(db, fb)
    require(tick.post_c == color_state(host, before_a, before_b), "forward reduced C expansion")
    a, tag_a = collide(before_a)
    b, tag_b = collide(before_b)
    require(tick.field == color_state(host, a, b), "forward reduced B expansion")
    require(tick.branches == tuple(tag_a if (x + y) % 2 == 0 else tag_b for x, y in host.sites),
            "forward reduced tags")
    inverse_a, inverse_b = collide(a)[0], collide(b)[0]
    require(tick.post_c == color_state(host, inverse_a, inverse_b), "inverse reduced B expansion")
    da, db, _ = contact(inverse_a[0], inverse_b[0], backwards=True)
    fa, fb, _ = contact(inverse_a[2], inverse_b[2], backwards=True)
    require(old == color_state(host, rail_cell(da, fa), rail_cell(db, fb)), "inverse reduced C expansion")


def audit_phase(case, account, history):
    host = case.host
    require(all(tick.parity == 1 - parity for _, parity, tick in history), (case.key, "parity flip"))
    for old, _, tick in history:
        check_color_reduction(host, old, tick)
    size = host.nx * host.ny
    if case.key.startswith("relative_"):
        require(account == (ZERO, ZERO, scale(add(ONE, norm(J)), 2 * size), 10 * size),
                (case.key, "relative phase complete stock"))
        for n, (_, _, tick) in enumerate(history, start=1):
            d, f = (J, shift(ONE, 2 * n)) if n % 2 else (ONE, shift(J, 2 * n))
            expected = color_state(host, rail_cell(d, f), rail_cell(d, negate(f)))
            require(tick.field == expected, (case.key, "relative phase full state", n))
            require(tick.branches == (1 if n % 2 else 2,) * size, (case.key, "alternating branches", n))
        back, bit, _ = host.retreat(case.initial, case.bit)
        back, bit, _ = host.retreat(back, bit)
        require(back == history[7][2].field and back[0][2] == shift(J, 1) and bit == case.bit,
                (case.key, "two-tick inverse phase"))
        return

    require(account == (ZERO, ZERO, integer(6 * size), 12 * size), (case.key, "selector complete stock"))
    k = int(case.key[-1])
    cuts = [(case.initial, case.bit), *((tick.field, tick.parity) for _, _, tick in history)]
    require(len(set(cuts[:-1])) == 18, (case.key, "distinct complete selector cuts"))
    require(cuts[9] == (case.initial, 1 - case.bit), (case.key, "nine-tick field recurrence"))
    phase_outputs = (integer(2), ONE, negate(shift(ONE, 3)), negate(shift(ONE, 4)), shift(ONE, 3))
    expected_tags = (0, 1, 2, 2, 1)
    ready_cuts = [n for n, (field, _) in enumerate(cuts) if phase_ready(host, field)]
    require(len(ready_cuts) == 11, (case.key, "ten distinct ready cuts and recurrence"))
    ready_words = [fixed_read(host, cuts[n][0]) for n in ready_cuts]
    for arrival, word in enumerate(ready_words):
        phase = (k + arrival) % 5
        require(word == shift(ONE, 2 * phase), (case.key, "ready phase", arrival))
        if arrival >= 3:
            require(word == shift(ready_words[arrival - 3], 1), (case.key, "three ready advances give j", arrival))
        if arrival == 0:
            continue
        start, end = ready_cuts[arrival - 1], ready_cuts[arrival]
        first = history[start][2]
        expected_tag = expected_tags[phase]
        require(end - start == (2 if expected_tag else 1), (case.key, "first-ready waiting time", arrival))
        require(first.field[0][2] == phase_outputs[phase], (case.key, "literal first positive gap", arrival))
        require(first.branches == tuple(expected_tag if (x + y) % 2 == 0 else 0 for x, y in host.sites),
                (case.key, "selector native branch", arrival))
        if expected_tag:
            inverse = history[start + 1][2]
            require(not any(edge.admitted for edge in inverse.edges), (case.key, "reciprocal C refuses", arrival))
            require(inverse.field == first.post_c, (case.key, "reciprocal B restores phase reduction", arrival))
    for _, _, tick in history:
        for field in (tick.post_c, tick.field):
            negative_material = field[host.index(1, 0)][0]
            require(sum(negative_material) % 5 == 1, (case.key, "negative-color residue rules out global sign"))
    require(all(field != tuple(tuple(negate(word) for word in cell) for cell in case.initial) for field, _ in cuts),
            (case.key, "no literal global negative field"))
    if k == 0:
        require(tuple(tick.branches[0] for _, _, tick in history[:9]) == (1, 2, 2, 1, 2, 1, 1, 2, 0),
                (case.key, "nine-tick branch word"))
        require(ready_cuts[:6] == [0, 2, 4, 6, 8, 9], (case.key, "initial ready times"))
        require(fixed_read(host, cuts[6][0]) == shift(ONE, 1), (case.key, "same-point j at six ticks"))
        require(cuts[3][0][0][2] == negate(cuts[7][0][0][2]) == negate(shift(ONE, 3)),
                (case.key, "actual local sign pair"))


def phase_controls():
    def rotate(field, power):
        return tuple((r0, r2, shift(clk, power), shift(corr, power)) for r0, r2, clk, corr in field)

    for size in (2, 4):
        host = Torus(size, size)
        for k in range(5):
            relative = shift(ONE, 2 * k)
            reference_deleted = color_state(host, rail_cell(ONE, relative), rail_cell(ONE, negate(relative)))
            first = host.advance(reference_deleted, 0)
            require(not any(first.branches), (size, k, "reference deletion silences the branch"))
            require(accounts(first.post_c) == accounts(first.field) == accounts(reference_deleted),
                    (size, k, "deleted-reference control account"))
            all_fields = [rotate(phase_state(host, k), power) for power in (0, 2, 4, 6, 8)]
            all_accounts = [accounts(field) for field in all_fields]
            for elapsed in range(18):
                transitions = [host.advance(field, elapsed % 2) for field in all_fields]
                original = transitions[0]
                for power, expected, other in zip((0, 2, 4, 6, 8), all_accounts, transitions):
                    require(other.post_c == rotate(original.post_c, power)
                            and other.field == rotate(original.field, power)
                            and other.branches == original.branches,
                            (size, k, elapsed, power, "common rotation covariance"))
                    require(accounts(other.post_c) == accounts(other.field) == expected,
                            (size, k, elapsed, power, "common rotation complete accounts"))
                all_fields = [transition.field for transition in transitions]


def audit():
    cases = list(case_roster())
    require(len(cases) == len({case.key for case in cases}) == 33, "exact shared 33-case roster")
    descriptors = {case.key: describe(case) for case in cases}
    phase_controls()
    return descriptors


if __name__ == "__main__":
    print(json.dumps(audit(), sort_keys=True, separators=(",", ":")))
