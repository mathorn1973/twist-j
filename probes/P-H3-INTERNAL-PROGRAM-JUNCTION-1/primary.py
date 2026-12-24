# SPDX-License-Identifier: Apache-2.0
"""NON-CANONICAL L1 panel, independently authored from PANEL-SCHEMA.md.

No panel runs automatically at import.  ``run`` is called only after the
complete prospective source has been pinned publicly.
"""

import hashlib
import json
from fractions import Fraction

import core as h3


NX, NY = 2, 4
CLK, CORR = 2, 3
W = h3.sub(h3.ONE, h3.RHO)
REF = {"A": h3.scale(2, h3.ONE), "B": h3.neg(h3.J)}
WRITE_ACCOUNT = (h3.ZERO, h3.scale(4, W),
                 h3.sub(h3.scale(20, h3.ONE), h3.scale(2, h3.PHI)), 38)
SELECT_ACCOUNT = (h3.ZERO, h3.scale(4, h3.ONE), h3.scale(36, h3.ONE), 72)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True).encode("ascii")


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def sum_words(words):
    total = h3.ZERO
    for word in words:
        total = h3.add(total, word)
    return total


def literal_state(field, p):
    return p, h3.freeze(field)


def residues(field):
    return tuple(tuple(sum(word) % 5 for word in cell) for cell in field)


def column_sums(field):
    return tuple(sum_words(field[4*x+y][CLK] for y in range(4))
                 for x in range(2))


def row_sums(field):
    return tuple(h3.add(field[y][CORR], field[4+y][CORR])
                 for y in range(4))


def matching_keys(p):
    keys = []
    for rail in range(4):
        if rail == CORR:
            for y in range(4):
                keys.append((rail, 4*p+y, 4*(1-p)+y))
        else:
            for x in range(2):
                for offset in (0, 2):
                    keys.append((rail, 4*x+(p+offset) % 4,
                                 4*x+(p+offset+1) % 4))
    return sorted(keys)


def audited_tick(field, p, account, initial_residues,
                 fixed_columns=None, fixed_rows=None):
    """Retain the entire C/B trace and audit each accounted native cut."""
    field = h3.freeze(field)
    assert h3.account(field) == account
    assert residues(field) == initial_residues
    assert all(cell[0] == cell[1] == h3.ZERO for cell in field)
    result = h3.audit_step(field, p, NX, NY)
    assert result["p"] == 1-p
    assert len(result["flux"]) == 16
    assert len(result["tags"]) == 8
    assert result["tags"] == (0,)*8
    assert result["b"] == result["c"]
    for cut in (field, result["c"], result["b"]):
        assert len(cut) == 8 and all(len(cell) == 4 for cell in cut)
        assert all(len(word) == 4 and
                   all(isinstance(coefficient, int) for coefficient in word)
                   for cell in cut for word in cell)
        assert h3.account(cut) == account
        assert residues(cut) == initial_residues
        assert all(cell[0] == cell[1] == h3.ZERO for cell in cut)
        if fixed_columns is not None:
            assert column_sums(cut) == fixed_columns
        if fixed_rows is not None:
            assert row_sums(cut) == fixed_rows
    undone_c, _ = h3.transport(result["c"], p, NX, NY, backwards=True)
    assert undone_c == field
    assert h3.inverse(result["b"], result["p"], NX, NY) == (field, p)

    contacts = []
    for source, target, rail, dh, dq, admitted in result["flux"]:
        before = (field[source][rail], field[target][rail])
        after = (result["c"][source][rail], result["c"][target][rail])
        changed = before != after
        assert admitted == h3.even(h3.sub(*before))
        assert not changed or admitted
        assert h3.pair(*before) == (*after, admitted)
        assert h3.pair(*after, backwards=True) == (*before, admitted)
        assert h3.add(*before) == h3.add(*after)
        assert sum_words(h3.h(word) for word in before) == \
            sum_words(h3.h(word) for word in after)
        assert dh == h3.sub(h3.h(after[1]), h3.h(before[1]))
        assert dq == h3.q(after[1])-h3.q(before[1])
        assert h3.trace(dh) == 2*dq and dq % 5 == 0
        assert sum(before[0]) % 5 == sum(after[0]) % 5
        assert sum(before[1]) % 5 == sum(after[1]) % 5
        contacts.append([rail, source, target, int(admitted), int(changed),
                         dh, dq])
    contacts.sort(key=lambda event: tuple(event[:3]))
    assert [tuple(event[:3]) for event in contacts] == matching_keys(p)
    admitted_count = sum(event[3] for event in contacts)
    counts = [admitted_count, 16-admitted_count,
              sum(event[4] for event in contacts)]
    counts.extend(result["tags"].count(tag) for tag in (0, 1, 2))
    record = [p, result["c"], result["b"], result["tags"], contacts]
    return result["b"], result["p"], record, counts


def complement(label):
    assert label in REF
    return "B" if label == "A" else "A"


def payload(label):
    assert label in REF
    return W if label == "A" else h3.ZERO


def prepare_write(rbit, first, second):
    assert rbit in (0, 1) and first in REF and second in REF
    r = h3.scale(rbit, W)
    columns = ((r, REF[first], REF[second], REF[second]),
               (REF[complement(first)], REF[complement(second)],
                REF[complement(second)], h3.sub(W, r)))
    field = h3.blank(NX, NY)
    for x, column in enumerate(columns):
        for y, word in enumerate(column):
            field[4*x+y][CLK] = word
    return h3.freeze(field)


def expected_write_end(rbit, first, second):
    """Closed-form terminal table, derived before any scientific run."""
    zero, two, minus_j = h3.ZERO, REF["A"], REF["B"]
    minus_two_rho = h3.scale(-2, h3.RHO)
    rho_j = h3.mul(h3.RHO, h3.J)
    u, v = h3.sub(W, rho_j), h3.add(W, rho_j)
    columns = {
        (0, "A", "A"): ((W, h3.J, two, two),
                         (minus_j, minus_j, minus_two_rho, zero)),
        (0, "A", "B"): ((zero, rho_j, h3.neg(rho_j), minus_two_rho),
                         (minus_two_rho, two, two, zero)),
        (0, "B", "A"): ((W, minus_j, two, h3.J),
                         (h3.J, minus_j, minus_two_rho, W)),
        (0, "B", "B"): ((zero, minus_j, minus_j, minus_j),
                         (two, two, two, W)),
        (1, "A", "A"): ((W, two, two, two),
                         (minus_j, minus_j, minus_j, zero)),
        (1, "A", "B"): ((zero, two, minus_j, minus_two_rho),
                         (minus_two_rho, two, h3.J, zero)),
        (1, "B", "A"): ((W, u, v, h3.J),
                         (h3.J, minus_j, minus_j, W)),
        (1, "B", "B"): ((zero, minus_two_rho, minus_j, minus_j),
                         (two, two, h3.J, W)),
    }[(rbit, first, second)]
    field = h3.blank(NX, NY)
    for x, column in enumerate(columns):
        for y, word in enumerate(column):
            field[4*x+y][CLK] = word
    return h3.freeze(field)


def decode_write(field):
    """Mathematical terminal readback; receives no launch key."""
    observed_second, observed_mirror = field[0][CLK], field[7][CLK]
    assert observed_second in (h3.ZERO, W)
    assert observed_mirror in (h3.ZERO, W)
    second = "A" if observed_second == W else "B"
    first = "A" if observed_mirror == h3.ZERO else "B"
    total = column_sums(field)[0]
    original_r = h3.sub(total, h3.add(REF[first], h3.scale(2, REF[second])))
    assert original_r in (h3.ZERO, W)
    return [int(original_r == W), first, second]


def write_survey(key, start, roster):
    field, p = start, 0
    start_state = literal_state(start, 0)
    original_residues, columns = residues(start), column_sums(start)
    records, visits, counts = [], [], [0]*6
    first_return = first_outside = None
    for t in range(1, 513):
        field, p, record, one_counts = audited_tick(
            field, p, WRITE_ACCOUNT, original_residues, fixed_columns=columns)
        records.append(record)
        counts = [a+b for a, b in zip(counts, one_counts)]
        now = literal_state(field, p)
        if field[0][CLK] not in (h3.ZERO, W) and first_outside is None:
            first_outside = t
        if now in roster:
            visited_key = roster[now]
            assert visited_key == key
            assert now == start_state
            visits.append([t, list(visited_key)])
        if now == start_state:
            first_return = t
            break
    if key in ((1, "A", "A"), (0, "B", "B")):
        assert first_return == 2 and first_outside is None
        assert visits == [[2, list(key)]]
    return {
        "horizon": 512,
        "ticks": len(records),
        "first_return": first_return,
        "trace_sha256": digest(records),
        "ready_visits": visits,
        "first_payload_outside": first_outside,
        "event_counts": counts,
    }


def write_panel():
    keys = [(r, first, second) for r in (0, 1)
            for first in ("A", "B") for second in ("A", "B")]
    starts = {key: prepare_write(*key) for key in keys}
    roster = {literal_state(field, 0): key for key, field in starts.items()}
    assert len(roster) == 8
    assert h3.q(W) == 5
    assert h3.q(REF["A"]) == 8 and h3.q(REF["B"]) == 3
    assert sum(REF["A"]) % 5 == 2 and sum(REF["B"]) % 5 == 3
    prefix_expected = {
        (0, "A", "A"): [28, 4, 2, 16, 0, 0],
        (0, "A", "B"): [30, 2, 4, 16, 0, 0],
        (0, "B", "A"): [28, 4, 3, 16, 0, 0],
        (0, "B", "B"): [28, 4, 0, 16, 0, 0],
        (1, "A", "A"): [28, 4, 0, 16, 0, 0],
        (1, "A", "B"): [28, 4, 3, 16, 0, 0],
        (1, "B", "A"): [30, 2, 4, 16, 0, 0],
        (1, "B", "B"): [28, 4, 2, 16, 0, 0],
    }
    # Check the inherited two-write table directly, including companions.
    companion = {(0, "A"): h3.J, (0, "B"): REF["B"],
                 (1, "A"): REF["A"], (1, "B"): h3.scale(-2, h3.RHO)}
    for rbit in (0, 1):
        for label in ("A", "B"):
            first, second, _ = h3.pair(h3.scale(rbit, W), REF[label])
            assert first == payload(label)
            assert second == companion[rbit, label]

    output, terminal_states = [], set()
    for key in keys:
        rbit, first, second = key
        start = starts[key]
        assert h3.account(start) == WRITE_ACCOUNT
        original_residues, columns = residues(start), column_sums(start)
        field, p = start, 0
        states, records, counts = [[p, field]], [], [0]*6
        for label in (first, second):
            field, p, record, one_counts = audited_tick(
                field, p, WRITE_ACCOUNT, original_residues, fixed_columns=columns)
            records.append(record)
            counts = [a+b for a, b in zip(counts, one_counts)]
            states.append([p, field])
            assert field[0][CLK] == payload(label)
        assert p == 0 and field == expected_write_end(*key)
        assert states[1][1][7][CLK] == h3.sub(W, payload(second))
        assert field[7][CLK] == h3.sub(W, payload(first))
        assert counts == prefix_expected[key]
        assert decode_write(field) == list(key)
        terminal = literal_state(field, p)
        assert terminal not in terminal_states
        terminal_states.add(terminal)
        seam = roster.get(terminal)
        expected_seam = key if key in ((1, "A", "A"), (0, "B", "B")) else None
        assert seam == expected_seam
        readings = [h3.q(state[1][0][CLK]) for state in states]
        assert readings == [5*rbit, 5*int(first == "A"), 5*int(second == "A")]
        output.append({
            "key": list(key),
            "account": WRITE_ACCOUNT,
            "states": states,
            "prefix_sha256": digest(records),
            "payload_q": readings,
            "decoded": decode_write(field),
            "seam_key": list(seam) if seam is not None else None,
            "survey": write_survey(key, start, roster),
        })
    assert len(terminal_states) == 8
    return output


def prepare_select(c, k, ell):
    assert c in (0, 1) and 0 <= k < 5 and 0 <= ell < 5
    field = h3.blank(NX, NY)
    for y0, selector, phase in ((0, c, k), (2, 1-c, ell)):
        d = h3.scale(2, h3.power(h3.RHO, 2*phase))
        if selector:
            pairs = ((d, h3.neg(d)),
                     (h3.add(d, h3.ONE), h3.add(h3.neg(d), h3.ONE)))
        else:
            pairs = ((d, h3.add(h3.neg(d), h3.ONE)),
                     (h3.add(d, h3.ONE), h3.neg(d)))
        for offset, pair in enumerate(pairs):
            field[y0+offset][CORR], field[4+y0+offset][CORR] = pair
    return h3.freeze(field)


def select_panel():
    output, initial_states = [], set()
    for c in (0, 1):
        for k in range(5):
            for ell in range(5):
                key = [c, k, ell]
                start = prepare_select(c, k, ell)
                assert h3.account(start) == SELECT_ACCOUNT
                start_state = literal_state(start, 0)
                assert start_state not in initial_states
                initial_states.add(start_state)
                rows, original_residues = row_sums(start), residues(start)
                active = (h3.ZERO, h3.scale(2, h3.ONE))
                idle = (h3.ONE, h3.ONE)
                assert rows == (active+idle if c else idle+active)
                field, p = start, 0
                records, counts = [], [0]*6
                end_key = [c, (k+c) % 5, (ell+1-c) % 5]
                for t in range(1, 11):
                    field, p, record, one_counts = audited_tick(
                        field, p, SELECT_ACCOUNT, original_residues,
                        fixed_rows=rows)
                    records.append(record)
                    counts = [a+b for a, b in zip(counts, one_counts)]
                    assert one_counts == [14, 2, 2, 8, 0, 0]
                    assert p == t % 2
                    if t % 2 == 0:
                        expected = prepare_select(c, (k+(t//2)*c) % 5,
                                                  (ell+(t//2)*(1-c)) % 5)
                        assert field == expected
                    if t == 2:
                        assert field == prepare_select(*end_key)
                    if t < 10:
                        assert literal_state(field, p) != start_state
                assert literal_state(field, p) == start_state
                assert counts == [140, 20, 20, 80, 0, 0]
                output.append({
                    "key": key,
                    "account": SELECT_ACCOUNT,
                    "end_key": end_key,
                    "period": 10,
                    "trace_sha256": digest(records),
                    "event_counts": counts,
                    "row_sums": rows,
                })
    assert len(initial_states) == 50
    return output


def rational_trace_certificate():
    """Derive both restricted raw-contact matrices in Q(j), using Fraction."""
    def word(*coefficients):
        assert len(coefficients) == 4
        return tuple(Fraction(value) for value in coefficients)

    def add(a, b):
        return tuple(x+y for x, y in zip(a, b))

    def neg(a):
        return tuple(-x for x in a)

    def subtract(a, b):
        return add(a, neg(b))

    def multiply(a, b):
        coefficients = [Fraction(0) for _ in range(7)]
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                coefficients[i+j] += x*y
        for degree in range(6, 3, -1):
            leading = coefficients[degree]
            for lower in range(degree-4, degree):
                coefficients[lower] -= leading
            coefficients[degree] = Fraction(0)
        return tuple(coefficients[:4])

    def divide(a, divisor):
        return tuple(value/divisor for value in a)

    zero, one = word(0, 0, 0, 0), word(1, 0, 0, 0)
    rho, rho_inverse = word(0, 0, 1, 0), word(0, 0, 0, 1)
    assert multiply(rho, rho_inverse) == one

    def raw_contact(vector, left, right):
        vector = list(vector)
        center = divide(add(vector[left], vector[right]), 2)
        gap = divide(subtract(vector[left], vector[right]), 2)
        rotated = multiply(rho, gap)
        vector[left], vector[right] = add(center, rotated), subtract(center, rotated)
        return tuple(vector)

    basis = ((one, neg(one), zero), (zero, one, neg(one)))

    def restricted(left, right):
        columns = []
        for vector in basis:
            image = raw_contact(vector, left, right)
            assert add(add(image[0], image[1]), image[2]) == zero
            coordinate = (image[0], neg(image[2]))
            assert image == (coordinate[0], subtract(coordinate[1], coordinate[0]),
                             neg(coordinate[1]))
            columns.append(coordinate)
        return tuple(tuple(columns[column][row] for column in range(2))
                     for row in range(2))

    def determinant(matrix):
        return subtract(multiply(matrix[0][0], matrix[1][1]),
                        multiply(matrix[0][1], matrix[1][0]))

    def matrix_product(a, b):
        return tuple(tuple(add(multiply(a[row][0], b[0][column]),
                               multiply(a[row][1], b[1][column]))
                           for column in range(2)) for row in range(2))

    left, right = restricted(0, 1), restricted(1, 2)
    beta = divide(subtract(one, rho), 2)
    assert left == ((rho, beta), (zero, one))
    assert right == ((one, zero), (beta, rho))
    assert determinant(left) == determinant(right) == rho
    product = matrix_product(left, right)
    normalized = tuple(tuple(multiply(rho_inverse, entry) for entry in row)
                       for row in product)
    assert determinant(normalized) == one
    trace = add(normalized[0][0], normalized[1][1])
    expected = divide(add(word(6, 0, 0, 0), add(rho, rho_inverse)), 4)
    assert trace == expected
    assert any(value.denominator != 1 for value in trace)
    scaled = tuple(value*4 for value in trace)
    assert all(value.denominator == 1 for value in scaled)
    numerator = [int(value) for value in scaled]
    assert numerator == [6, 0, 1, 1]
    return numerator, 4


def controls():
    two = REF["A"]
    old_words = (two, two, two, h3.ONE)
    new_words = (two, two, two, h3.neg(h3.j))
    old_sum, new_sum = sum_words(old_words), sum_words(new_words)
    old_q, new_q = (sum(h3.q(word) for word in words)
                    for words in (old_words, new_words))
    assert old_sum != new_sum and old_q == new_q == 26
    mirrors = []
    for delta in range(5):
        exponent = (3*delta) % 5
        pair = (two, h3.neg(two))
        assert sum_words(pair) == h3.ZERO
        assert sum(h3.q(word) for word in pair) == 16
        assert h3.power(h3.RHO, exponent) == h3.power(h3.j, delta)
        for _ in range(exponent):
            before = pair
            a, b, admitted = h3.pair(*pair)
            assert admitted
            pair = (a, b)
            assert h3.pair(*pair, backwards=True) == (*before, True)
            assert sum_words(pair) == h3.ZERO
            assert sum(h3.q(word) for word in pair) == 16
        expected = h3.mul(h3.power(h3.j, delta), two)
        assert pair == (expected, h3.neg(expected))
        mirrors.append([delta, exponent, pair])
    numerator, denominator = rational_trace_certificate()
    return {
        "single_word_clock": [old_sum, new_sum, old_q, new_q],
        "mirror_contacts": mirrors,
        "raw_trace_numerator": numerator,
        "raw_trace_denominator": denominator,
    }


def run():
    return {"write": write_panel(), "select": select_panel(), "controls": controls()}
