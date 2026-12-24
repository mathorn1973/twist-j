# SPDX-License-Identifier: Apache-2.0
"""Independent five-coefficient panel for the completed H3 handoff."""

from hashlib import sha256
from itertools import product
import json

import blind_core as ring


Z, I, J = ring.ZERO, ring.ONE, ring.J
TWO = ring.integer(2)
PHI = ring.negate(ring.add(ring.shift(I, 2), ring.shift(I, 3)))
THETA = ring.norm(J)
RHO = ring.shift(I, 2)
W = ring.subtract(I, RHO)
EMPTY = ring.EMPTY_CELL
HOST_SIZE = (2, 4)
KEYS = tuple(product(range(2), range(5), range(5)))
ORACLE = (
    (0, 1, 0, 0), (1, 2, 1, 1), (0, 3, 1, 1),
    (1, 4, 2, 2), (0, 0, 2, 2), (1, 0, 3, 2),
)
BLOCK_COUNTS = ((34, 14, 11, 24, 0, 0), (23, 25, 4, 22, 1, 1))
EXPECTED_ACCOUNT = (Z, ring.scale(J, 2), ring.add(ring.integer(8), ring.scale(THETA, 4)), 28)
COLUMN_H = ring.add(ring.integer(4), ring.scale(THETA, 2))


def digest(value):
    content = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return sha256(content.encode("ascii")).hexdigest()


def wire_account(account):
    return (*map(ring.four_coefficients, account[:3]), account[3])


def wire_current(current):
    dc, dh, dq = current
    return ring.four_coefficients(dc), ring.four_coefficients(dh), dq


def stock(d0, d1, e, busy=False):
    a0, a1 = ring.negate(d0), ring.negate(d1)
    corr = ring.shift(J, 2 * e)
    partner = (d1, a1, J, ring.negate(corr))
    if busy:
        partner = (ring.by_j_unit(d1), ring.by_j_unit(a1), I, ring.negate(I))
    return (
        (a0, d0, Z, Z), (d0, a0, J, corr), EMPTY, EMPTY,
        (a1, d1, Z, Z), partner, EMPTY, EMPTY,
    )


def native_oracle(key, tick):
    b, k, l = key
    lap, stage = divmod(tick + 3 * b, 6)
    p, e, u, v = ORACLE[stage]
    d0 = ring.shift(I, k + 2 * (3 * lap + u - 2 * b))
    d1 = ring.shift(I, l + 2 * (2 * lap + v - 2 * b))
    busy = stage == 4
    field = stock(d0, d1, e, busy)
    tag = {4: 1, 5: 2}.get(stage, 0)
    post_c = field
    if tag:
        post_c = stock(d0, d1, e, not busy)
    return (p, field), post_c, (0,) * 5 + (tag, 0, 0)


def no_b_oracle(key, tick):
    b, k, l = key
    phase_advance = 2 * ((tick + 1 - b) // 2)
    return ((b + tick) % 2, stock(
        ring.shift(I, k + phase_advance),
        ring.shift(I, l + phase_advance),
        (1 + 3 * b + tick) % 5,
    ))


def ready_key(state, roster, unit_labels):
    if state not in roster:
        return None
    b, field = state
    k, l = unit_labels[field[1][0]], unit_labels[field[5][0]]
    corr = ring.shift(J, 2 * (1 + 3 * b))
    assert field[1][2:] == (J, corr) and field[5][2:] == (J, ring.negate(corr))
    return b, k, l


def audit_cut(field, label):
    assert isinstance(field, tuple) and len(field) == 8, (label, "field shape")
    assert all(len(cell) == 4 and len(word) == 5 and word[-1] == 0
               and all(type(value) is int for value in word)
               for cell in field for word in cell), (label, "canonical integers")
    assert ring.accounts(field) == EXPECTED_ACCOUNT, (label, "complete account")
    for start in (0, 4):
        m, _, h, q = ring.accounts(field[start:start + 4])
        assert (m, h, q) == (Z, COLUMN_H, 14), (label, "column account", start)


def gain(before, after):
    return (
        ring.subtract(after, before),
        ring.subtract(ring.norm(after), ring.norm(before)),
        ring.trace_account(after) - ring.trace_account(before),
    )


def audit_contact(before, after, admits, label):
    a, b = before
    left, right = after
    difference = ring.subtract(a, b)
    integral = all(value % 2 == 0 for value in difference)
    assert admits == integral, (label, "C parity")
    if integral:
        gap = ring.half(difference)
        midpoint = ring.half(ring.add(a, b))
        rotated = ring.shift(gap, 2)
        assert after == (ring.add(midpoint, rotated), ring.subtract(midpoint, rotated)), (
            label, "C rotation")
    else:
        assert after == before, (label, "C refusal")
    assert ring.contact(left, right, backwards=True) == (a, b, admits), (label, "C inverse")
    benefit = gain(b, right)
    loss = gain(left, a)
    assert loss == benefit, (label, "C endpoint balance")
    assert sum(benefit[0]) % 5 == 0 and sum(loss[0]) % 5 == 0, (label, "C residue")
    assert benefit[2] % 5 == 0, (label, "C scalar current quantization")
    return int(after != before), benefit


def audit_collision(cell, result, tag, label):
    matter = ring.subtract(cell[0], cell[1])
    radiation = ring.subtract(cell[2], cell[3])
    expected_tag = 0
    expected = cell
    if all(value % 2 == 0 for value in (*matter, *radiation)):
        d, f = ring.half(matter), ring.half(radiation)
        if d != Z and ring.norm(f) == ring.norm(ring.by_j_unit(d)):
            expected_tag = 1
            new_d, new_f = ring.by_j_unit(d), ring.by_j_unit_inverse(f)
        elif f != Z and ring.norm(d) == ring.norm(ring.by_j_unit(f)):
            expected_tag = 2
            new_d, new_f = ring.by_j_unit_inverse(d), ring.by_j_unit(f)
        if expected_tag:
            m = ring.half(ring.add(*cell[:2]))
            r = ring.half(ring.add(*cell[2:]))
            expected = (ring.add(m, new_d), ring.subtract(m, new_d),
                        ring.add(r, new_f), ring.subtract(r, new_f))
    assert (result, tag) == (expected, expected_tag), (label, "B guard or output")
    assert ring.accounts((cell,)) == ring.accounts((result,)), (label, "local B account")
    assert ring.collide(result) == (cell, 3 - tag if tag else 0), (label, "local B inverse")


def contact_records(field, post_c, edges, label):
    records = []
    for edge in sorted(edges, key=lambda x: (x.rail, x.first, x.second)):
        rail, source, target = edge.rail, edge.first, edge.second
        before = field[source][rail], field[target][rail]
        after = post_c[source][rail], post_c[target][rail]
        assert (edge.first_before, edge.first_after) == (before[0], after[0]), (
            label, "contact edge log")
        changed, incoming = audit_contact(before, after, edge.admitted, (label, rail, source))
        assert incoming[1:] == (Z, 0), (label, "zero Hermitian and scalar contact current")
        records.append((rail, source, target, int(edge.admitted), changed, incoming))
    assert len(records) == 16 and len({(r[0], r[1]) for r in records}) == 16, (
        label, "complete matching")
    return tuple(records)


def step(host, state, native, key, elapsed):
    p, field = state
    label = ("native" if native else "NO_B", key, elapsed)
    if native:
        tick = host.advance(field, p, record=True)
        post_c, post_b, tags, edges = tick.post_c, tick.field, tick.branches, tick.edges
        output = tick.parity, post_b
        assert host.retreat(post_b, tick.parity) == (field, p, post_c), (label, "full inverse")
        for site, (old, new, tag) in enumerate(zip(post_c, post_b, tags)):
            audit_collision(old, new, tag, (label, site))
        assert (output, post_c, tags) == native_oracle(key, elapsed), (label, "native oracle")
    else:
        post_c, edges = host.transport(field, p, record=True)
        post_b = tags = None
        output = 1 - p, post_c
        assert output == no_b_oracle(key, elapsed), (label, "NO_B oracle")
    assert output[0] == 1 - p, (label, "matching flip")
    inverse, _ = host.transport(post_c, p, backwards=True)
    assert inverse == field, (label, "full C inverse")
    audit_cut(post_c, (label, "C"))
    audit_cut(output[1], (label, "full"))
    records = contact_records(field, post_c, edges, label)
    return output, (p, post_c, post_b, tags, records)


def wire_history(history):
    return tuple((p, ring.four_field(post_c), None if post_b is None else ring.four_field(post_b),
                  tags, tuple((*contact[:5], *wire_current(contact[5])) for contact in contacts))
                 for p, post_c, post_b, tags, contacts in history)


def count_events(history, native):
    admitted, refused, changed = 0, 0, 0
    branches = [0, 0, 0]
    for _, _, _, tags, contacts in history:
        for _, _, _, admits, changes, _ in contacts:
            admitted += admits
            refused += 1 - admits
            changed += changes
        if native:
            for tag in tags:
                branches[tag] += 1
    return (admitted, refused, changed, *branches) if native else (admitted, refused, changed)


def integrate(history):
    currents = [(Z, Z, 0) for _ in range(32)]
    for _, _, _, _, contacts in history:
        for rail, source, _, _, _, (dc, dh, dq) in contacts:
            index = 8 * rail + source
            a, h, q = currents[index]
            currents[index] = ring.add(a, dc), ring.add(h, dh), q + dq
    return tuple(currents)


def expected_currents(corr):
    return tuple((corr if index in (25, 29) else Z, Z, 0) for index in range(32))


def ready_advance(key):
    b, k, l = key
    return 1 - b, (k + (2 if b else 4)) % 5, (l + (0 if b else 4)) % 5


def run_case(host, key, initial, roster, labels, native):
    b, k, l = key
    duration = 30 if native else 10
    states = [initial]
    history = []
    audit_cut(initial[1], (key, "initial"))
    assert sum(word != Z for cell in initial[1] for word in cell) == 12, (key, "launch stock")
    for tick in range(1, duration + 1):
        output, transition = step(host, states[-1], native, key, tick)
        states.append(output)
        history.append(transition)

    return_tick = next((tick for tick in range(1, duration + 1) if states[tick] == initial), None)
    assert return_tick == duration, (key, native, "first complete return", return_tick)
    hits = [(tick, *labels_at_cut) for tick in range(1, duration + 1)
            if (labels_at_cut := ready_key(states[tick], roster, labels)) is not None]
    counts = count_events(history, native)
    currents = integrate(history)
    serialized = wire_history(history)
    packet = {
        "key": key,
        "account": wire_account(ring.accounts(initial[1])),
        "states": tuple((p, ring.four_field(field)) for p, field in states),
        "history": serialized,
        "history_sha256": digest(serialized),
        "counts": counts,
        "ready_hits": hits,
        "least_period": return_tick,
        "currents": tuple(map(wire_current, currents)),
    }
    if native:
        target = key
        expected_hits = []
        for tick in range(3, duration + 1, 3):
            target = ready_advance(target)
            expected_hits.append((tick, *target))
        assert hits == expected_hits, (key, "native ready chronology", hits)
        assert hits[1][1:] == (b, (k + 1) % 5, (l + 4) % 5), (key, "G squared")
        assert counts == (285, 195, 75, 230, 5, 5), (key, "native counts", counts)
        block_counts = tuple(count_events(history[i:i + 3], True) for i in range(0, duration, 3))
        assert block_counts == tuple(BLOCK_COUNTS[(b + i) % 2] for i in range(10)), (
            key, "native three-tick counts", block_counts)
        assert currents == expected_currents(ring.scale(W, -5)), (key, "native currents", currents)
        laps = []
        for start in range(0, duration, 6):
            lap = integrate(history[start:start + 6])
            assert lap[25] == lap[29] == (ring.negate(W), Z, 0), (key, "native six-tick current", start)
            laps.append(tuple(ring.four_coefficients(lap[index][0]) for index in (25, 29)))
        packet.update(block_counts=block_counts, output_key=hits[0][1:], corr_laps=laps)
    else:
        first = (7, 0, (k + 1) % 5, (l + 1) % 5) if b else (3, *ready_advance(key))
        assert hits == [first, (10, *key)], (key, "NO_B ready chronology", hits)
        assert currents == expected_currents(Z), (key, "NO_B full currents", currents)
        packet["first_ready"] = hits[0]
    return packet, (states, history)


def audit_covariance(traces):
    def phased(field, k, l):
        return tuple((ring.shift(cell[0], (k, l)[site // 4]),
                      ring.shift(cell[1], (k, l)[site // 4]), cell[2], cell[3])
                     for site, cell in enumerate(field))

    for (b, k, l), (states, history) in traces.items():
        base_states, base_history = traces[(b, 0, 0)]
        for tick, ((p, field), (base_bit, base_field)) in enumerate(zip(states, base_states)):
            assert (p, field) == (base_bit, phased(base_field, k, l)), (
                (b, k, l), tick, "full covariance")
        for tick, (step_data, base_step) in enumerate(zip(history, base_history), start=1):
            p, post_c, _, tags, _ = step_data
            assert (p, post_c, tags) == (base_step[0], phased(base_step[1], k, l), base_step[3]), (
                (b, k, l), tick, "C and B-tag covariance")


def material_admissions(contacts):
    entries = {(r, source, target): admits for r, source, target, admits, _, _ in contacts}
    hits = tuple(entries[(0, site, site + 1)] for site in (0, 4))
    assert hits == tuple(entries[(1, site, site + 1)] for site in (0, 4))
    return hits


def causal_records(traces):
    output = []
    for k, l in product(range(5), repeat=2):
        a_key = 1, k, l
        c_key = 0, (k - 1) % 5, (l + 1) % 5
        a_states, a_history = traces[a_key]
        c_states, c_history = traces[c_key]
        a_p, a_start = a_states[0]
        c_p, c_start = c_states[5]
        d0, d1 = ring.shift(I, k), ring.shift(I, l)
        assert (a_p, a_start) == (1, stock(d0, d1, 4))
        assert (c_p, c_start) == (1, stock(d0, d1, 0))
        changed = tuple((site, rail) for site, (a, c) in enumerate(zip(a_start, c_start))
                        for rail, (left, right) in enumerate(zip(a, c)) if left != right)
        assert changed == ((1, 3), (5, 3))
        a_before, c_before = a_states[1][1], c_states[6][1]
        receivers = a_before[0], a_before[4]
        assert receivers == (c_before[0], c_before[4]) == (a_start[0], a_start[4])
        tags = a_history[0][3], c_history[5][3]
        assert tags == ((0,) * 5 + (1, 0, 0), (0,) * 8)
        opposite = a_before[5], c_before[5]
        assert opposite == (stock(d0, d1, 0, True)[5], stock(d0, d1, 1)[5])
        accounts = tuple(ring.accounts((cell,)) for cell in opposite)
        site_h = ring.add(TWO, ring.scale(THETA, 2))
        jw = ring.subtract(J, ring.shift(J, 2))
        assert accounts == ((Z, Z, site_h, 10), (Z, jw, site_h, 10))
        second = a_history[1], c_history[6]
        admissions = tuple(material_admissions(record[4]) for record in second)
        assert admissions == ((1, 0), (1, 1))
        actual = tuple(tuple(record[1][site][0] for site in (0, 4)) for record in second)
        negative_rotor0 = ring.negate(ring.shift(d0, 2))
        assert actual == ((negative_rotor0, ring.negate(d1)),
                          (negative_rotor0, ring.negate(ring.shift(d1, 2))))
        controls = tuple((p, *map(ring.four_coefficients, (*field[1][2:], *field[5][2:])))
                         for p, field in ((a_p, a_start), (c_p, c_start)))
        output.append({
            "phases": (k, l),
            "origins": ((a_key, 0), (c_key, 5)),
            "input_difference_slots": changed,
            "initial_controls": controls,
            "receivers_before_second": ring.four_field(receivers),
            "first_tags": tags,
            "opposite_cells": ring.four_field(opposite),
            "opposite_accounts": tuple(map(wire_account, accounts)),
            "second_material_admitted": admissions,
            "after_second_receiver_r0": tuple(tuple(map(ring.four_coefficients, row))
                                              for row in actual),
        })
    return output


def old_column(d, r):
    negative = ring.negate(d)
    return (negative, d, r, Z), (d, negative, TWO, ring.negate(J)), EMPTY, (Z, Z, I, Z)


def alphabet():
    words = {Z}
    for base, phase in product((ring.J_INVERSE, I, J), range(5)):
        positive = ring.shift(base, phase)
        words.update((positive, ring.negate(positive)))
    members = tuple(sorted(words))
    assert len(members) == 31
    codes = tuple(sum((value % 2) << i for i, value in enumerate(word[:-1])) for word in members)
    fibers = {code: tuple(word for word, c in zip(members, codes) if c == code)
              for code in range(16)}
    assert fibers[0] == (Z,)
    assert all(len(pair) == 2 and pair[0] == ring.negate(pair[1])
               for code, pair in fibers.items() if code)
    census = [0, 0, 0, 0]
    rows = []
    for a, b in product(members, repeat=2):
        left, right, admits = ring.contact(a, b)
        equal = a == b
        antipodal = not equal and a == ring.negate(b)
        changed, _ = audit_contact((a, b), (left, right), admits, ("alphabet", a, b))
        assert admits == (equal or antipodal) and changed == int(antipodal)
        left_gain = gain(a, left)
        assert left_gain[1:] == (Z, 0), ("alphabet Hermitian current", a, b)
        rows.append((*map(ring.four_coefficients, (a, b, left, right)),
                     int(admits), changed, *wire_current(left_gain)))
        for index, condition in enumerate((admits, not admits, equal, antipodal)):
            census[index] += int(condition)
    assert census == [61, 900, 31, 30]
    low = (Z, ring.subtract(TWO, RHO), ring.subtract(ring.integer(11), PHI), 21)
    high = (Z, ring.subtract(ring.integer(3), ring.scale(RHO, 2)), ring.integer(13), 26)
    for k in range(5):
        d = ring.shift(I, k)
        assert ring.accounts(old_column(d, Z)) == low
        assert ring.accounts(old_column(d, W)) == high
    required = ring.subtract(high[1], low[1]), ring.subtract(high[2], low[2]), high[3] - low[3]
    assert required == (W, ring.add(TWO, PHI), 5)
    left, right, admits = ring.contact(Z, TWO)
    audit_contact((Z, TWO), (left, right), admits, ("local feasibility", Z, TWO))
    assert (left, right, admits) == (W, J, True)
    actual_gain = gain(Z, left)
    membership = Z in words, TWO in words
    assert actual_gain == required and membership == (True, False)
    return {
        "members": tuple(map(ring.four_coefficients, members)),
        "residue_codes": codes,
        "census": census,
        "pairs_sha256": digest(rows),
        "old_low": wire_account(low),
        "old_high": wire_account(high),
        "required_gain": wire_current(required),
        "feasible": {
            "input": tuple(map(ring.four_coefficients, (Z, TWO))),
            "output": tuple(map(ring.four_coefficients, (left, right))),
            "left_gain": wire_current(actual_gain),
            "input_membership": membership,
        },
    }


def run():
    host = ring.Torus(*HOST_SIZE)
    starts = {key: no_b_oracle(key, 0) for key in KEYS}
    roster = set(starts.values())
    labels = {ring.shift(I, k): k for k in range(5)}
    assert len(roster) == 50 and len(labels) == 5
    native, no_b, traces = [], [], {}
    for key in KEYS:
        initial = starts[key]
        assert ready_key(initial, roster, labels) == key
        entry, traces[key] = run_case(host, key, initial, roster, labels, True)
        native.append(entry)
        entry, _ = run_case(host, key, initial, roster, labels, False)
        no_b.append(entry)
    audit_covariance(traces)
    return {"native": native, "no_b": no_b, "causality": causal_records(traces),
            "alphabet": alphabet()}
