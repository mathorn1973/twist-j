# SPDX-License-Identifier: Apache-2.0
"""Independent junction audit using the five-coefficient H3 engine."""

from collections import Counter
from hashlib import sha256
from itertools import product
import json

from blind_core import (
    J,
    ONE,
    ZERO,
    Torus,
    accounts,
    add,
    contact,
    edge_transfer,
    four_field,
    integer,
    negate,
    norm,
    require,
    scale,
    shift,
    subtract,
    total,
    trace_account,
)


HOST = Torus(2, 4)
RHO = shift(ONE, 2)
PHI = negate(add(RHO, shift(ONE, 3)))
W = subtract(ONE, RHO)
COMMANDS = {"A": integer(2), "B": negate(J)}
OPPOSITE = {"A": "B", "B": "A"}
DESIRED = {"A": W, "B": ZERO}
WRITE_ACCOUNT = ZERO, scale(W, 4), subtract(integer(20), scale(PHI, 2)), 38
SELECT_ACCOUNT = ZERO, integer(4), integer(36), 72


def digest(packet):
    message = json.dumps(packet, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return sha256(message.encode("ascii")).hexdigest()


def account_packet(account):
    return (*(word[:4] for word in account[:3]), account[3])


def state_packet(field, bit):
    return bit, four_field(field)


def write_field(rbit, first, second):
    payload = scale(W, rbit)
    early, late = COMMANDS[first], COMMANDS[second]
    early_mirror = COMMANDS[OPPOSITE[first]]
    late_mirror = COMMANDS[OPPOSITE[second]]
    clk = (payload, early, late, late, early_mirror, late_mirror,
           late_mirror, subtract(W, payload))
    return tuple((ZERO, ZERO, word, ZERO) for word in clk)


def select_field(c, k, l):
    corr = {}
    for block, enable, phase in ((0, c, k), (1, 1 - c, l)):
        d = shift(integer(2), 4 * phase)
        means = ((0, 0), (1, 1)) if enable else ((0, 1), (1, 0))
        for row, (u, v) in enumerate(means, 2 * block):
            corr[0, row] = add(d, integer(u))
            corr[1, row] = add(negate(d), integer(v))
    return tuple((ZERO, ZERO, ZERO, corr[site]) for site in HOST.sites)


def stage_contact(old, new, edge):
    rail, source, target = edge.rail, edge.first, edge.second
    old_target, new_target = old[target][rail], new[target][rail]
    gain_h = subtract(norm(new_target), norm(old_target))
    gain_q = trace_account(new_target) - trace_account(old_target)
    changed = (edge.first_before, old_target) != (edge.first_after, new_target)
    return rail, source, target, int(edge.admitted), int(changed), gain_h[:4], gain_q


def residues(field):
    return tuple(tuple(sum(word) % 5 for word in cell) for cell in field)


def tick_record(field, bit, expected, label):
    tick = HOST.advance(field, bit, record=True)
    require(accounts(field) == accounts(tick.post_c) == accounts(tick.field) == expected,
            (label, "every-stage account"))
    require(HOST.retreat(tick.field, tick.parity) == (field, bit, tick.post_c),
            (label, "native inverse"))
    require(residues(field) == residues(tick.post_c) == residues(tick.field),
            (label, "all marked slot residues"))
    _, admitted, changed = edge_transfer(HOST, field, tick, label, bit)
    require(len(tick.edges) == 16 and tick.branches == (0,) * 8,
            (label, "roster and B0"))
    contacts = sorted(stage_contact(field, tick.post_c, edge) for edge in tick.edges)
    record = bit, four_field(tick.post_c), four_field(tick.field), tick.branches, contacts
    counts = admitted, len(contacts) - admitted, changed, 8, 0, 0
    return tick, record, counts


def check_truth_table():
    companions = {
        (0, "A"): J, (0, "B"): negate(J),
        (1, "A"): integer(2), (1, "B"): scale(RHO, -2),
    }
    for rbit, label in product((0, 1), COMMANDS):
        payload, reference = scale(W, rbit), COMMANDS[label]
        expected = DESIRED[label], companions[rbit, label]
        left, right, admitted = contact(payload, reference)
        require((left, right) == expected and admitted == (payload != left),
                ("write pair truth table", rbit, label))
        back_left, back_right, _ = contact(left, right, backwards=True)
        require((back_left, back_right) == (payload, reference),
                ("write pair inverse", rbit, label))


def add_counts(counter, counts):
    counter.update(dict(enumerate(counts)))


def execute_survey(key, start, roster):
    field, initial_bit = start
    bit = initial_bit
    records, visits = [], []
    counts = Counter()
    first_return = None
    first_outside = None
    horizon = 512
    for elapsed in range(1, horizon + 1):
        tick, record, hits = tick_record(field, bit, WRITE_ACCOUNT, (key, "survey", elapsed))
        field, bit = tick.field, tick.parity
        cut = field, bit
        records.append(record)
        add_counts(counts, hits)
        if cut in roster:
            require(roster[cut] == key, (key, "roster label cannot change", elapsed))
            visits.append((elapsed, roster[cut]))
        if first_outside is None and field[0][2] not in (ZERO, W):
            first_outside = elapsed
        if cut == start:
            first_return = elapsed
            break
    return {
        "horizon": horizon,
        "ticks": len(records),
        "first_return": first_return,
        "trace_sha256": digest(records),
        "ready_visits": visits,
        "first_payload_outside": first_outside,
        "event_counts": tuple(counts[i] for i in range(6)),
    }


def written_label(word):
    require(word in (ZERO, W), ("decode payload alphabet", word))
    return "A" if word == W else "B"


def decode_terminal(field):
    first = written_label(subtract(W, field[7][2]))
    second = written_label(field[0][2])
    first_column_sum = total(field[site][2] for site in range(4))
    payload = subtract(subtract(first_column_sum, COMMANDS[first]), scale(COMMANDS[second], 2))
    require(payload in (ZERO, W), "recover initial payload by column sum")
    return int(payload == W), first, second


def write_panel():
    check_truth_table()
    roster = {(write_field(*key), 0): key for key in product((0, 1), COMMANDS, COMMANDS)}
    require(len(roster) == 8, "eight distinct WRITE launches")
    outputs = []
    terminals = set()
    for start, key in roster.items():
        field, bit = start
        rbit, first, second = key
        states = [state_packet(field, bit)]
        records = []
        readings = [trace_account(field[0][2])]
        for elapsed, command in enumerate((first, second), 1):
            tick, record, _ = tick_record(field, bit, WRITE_ACCOUNT, (key, "prefix", elapsed))
            field, bit = tick.field, tick.parity
            require(field[0][2] == DESIRED[command], (key, "literal write", elapsed))
            states.append(state_packet(field, bit))
            records.append(record)
            readings.append(trace_account(field[0][2]))
        require(bit == 0 and field[7][2] == subtract(W, DESIRED[first]),
                (key, "mirror write and bit"))
        decoded = decode_terminal(field)
        require(decoded == key, (key, "recover complete prepared input"))
        terminal = field, bit
        require(terminal not in terminals, (key, "terminal collision"))
        terminals.add(terminal)
        seam = roster.get(terminal)
        expected = key if key in ((1, "A", "A"), (0, "B", "B")) else None
        require(seam == expected, (key, "literal loader intersection", seam))
        survey = execute_survey(key, start, roster)
        if expected is not None:
            require(survey["first_return"] == 2, (key, "fixed two-tick return"))
        outputs.append({
            "key": key,
            "account": account_packet(WRITE_ACCOUNT),
            "states": states,
            "prefix_sha256": digest(records),
            "payload_q": readings,
            "decoded": decoded,
            "seam_key": seam,
            "survey": survey,
        })
    return outputs


def row_sums(field):
    return tuple(add(field[row][3], field[4 + row][3]) for row in range(4))


def select_panel():
    keys = tuple(product((0, 1), range(5), range(5)))
    loader = {key: select_field(*key) for key in keys}
    require(len(set(loader.values())) == 50, "50 distinct SELECT launches")
    output = []
    for key in keys:
        c, k, l = key
        field = initial = loader[key]
        bit = 0
        reference_sums = row_sums(initial)
        counts = Counter()
        records = []
        end_key = c, (k + c) % 5, (l + 1 - c) % 5
        for elapsed in range(1, 11):
            tick, record, hits = tick_record(field, bit, SELECT_ACCOUNT, (key, elapsed))
            require(row_sums(tick.post_c) == row_sums(tick.field) == reference_sums,
                    (key, "conserved physical row sums", elapsed))
            field, bit = tick.field, tick.parity
            records.append(record)
            add_counts(counts, hits)
            require(((field, bit) == (initial, 0)) == (elapsed == 10),
                    (key, "least SELECT period", elapsed))
            if elapsed % 2 == 0:
                steps = elapsed // 2
                predicted = c, (k + steps * c) % 5, (l + steps * (1 - c)) % 5
                require((field, bit) == (loader[predicted], 0),
                        (key, "literal SELECT seam", elapsed))
        output.append({
            "key": key,
            "account": account_packet(SELECT_ACCOUNT),
            "end_key": end_key,
            "period": 10,
            "trace_sha256": digest(records),
            "event_counts": tuple(counts[i] for i in range(6)),
            "row_sums": tuple(word[:4] for word in reference_sums),
        })
    return output


def multiply(a, b):
    return total(scale(shift(a, exponent), factor) for exponent, factor in enumerate(b))


def determinant(matrix):
    (a, b), (c, d) = matrix
    return subtract(multiply(a, d), multiply(b, c))


def raw_numerator_matrix(pair):
    vectors = ((ONE, negate(ONE), ZERO), (ZERO, ONE, negate(ONE)))
    columns = []
    i, j = pair
    for vector in vectors:
        doubled = [scale(word, 2) for word in vector]
        pair_sum = add(vector[i], vector[j])
        turned_difference = shift(subtract(vector[i], vector[j]), 2)
        doubled[i] = add(pair_sum, turned_difference)
        doubled[j] = subtract(pair_sum, turned_difference)
        require(total(doubled) == ZERO, "raw rotation preserves zero sum")
        columns.append((doubled[0], negate(doubled[2])))
    return tuple(zip(*columns))


def raw_trace_control():
    left = raw_numerator_matrix((0, 1))
    right = raw_numerator_matrix((1, 2))
    require(determinant(left) == determinant(right) == scale(RHO, 4),
            "raw L and R have determinant rho")
    multiplied = tuple(tuple(total(multiply(left[i][k], right[k][j]) for k in range(2))
                             for j in range(2)) for i in range(2))
    normalized = tuple(tuple(shift(word, -2) for word in row) for row in multiplied)
    require(determinant(normalized) == integer(16), "normalized raw LR has determinant 1")
    numerator = add(normalized[0][0], normalized[1][1])
    require(numerator == subtract(integer(6), PHI) and any(x % 4 for x in numerator),
            "normalized trace is not integral")
    return numerator[:4], 4


def mirror_control():
    start = integer(2), integer(-2)
    result = []
    for delta in range(5):
        e = 3 * delta % 5
        field = start
        require(shift(ONE, 2 * e) == shift(ONE, delta), "contact exponent identity")
        for _ in range(e):
            a, b, admitted = contact(*field)
            require(admitted and add(a, b) == ZERO
                    and trace_account(a) + trace_account(b) == 16,
                    "exact opposite pair conservation")
            recovered_a, recovered_b, admitted_inverse = contact(a, b, backwards=True)
            require(admitted_inverse and (recovered_a, recovered_b) == field,
                    "exact opposite pair C inverse")
            field = a, b
        require(field == tuple(shift(word, delta) for word in start),
                "exact rotated opposite pair")
        result.append((delta, e, tuple(word[:4] for word in field)))
    return result


def controls():
    common = (integer(2),) * 3
    old = (*common, ONE)
    new = (*common, negate(shift(ONE, 1)))
    old_sum, new_sum = total(old), total(new)
    old_q, new_q = (sum(trace_account(word) for word in row) for row in (old, new))
    require(old_sum != new_sum and old_q == new_q == 26, "single-word clock sum defect")
    numerator, denominator = raw_trace_control()
    return {
        "single_word_clock": (old_sum[:4], new_sum[:4], old_q, new_q),
        "mirror_contacts": mirror_control(),
        "raw_trace_numerator": numerator,
        "raw_trace_denominator": denominator,
    }


def run():
    return {"write": write_panel(), "select": select_panel(), "controls": controls()}
