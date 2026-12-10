# SPDX-License-Identifier: Apache-2.0
"""Four-coefficient native record-transfer panel. Importing does not run it."""

import hashlib
import json

import core as h3


ZERO, ONE, RHO, J = h3.ZERO, h3.ONE, h3.RHO, h3.J
TWO = (2, 0, 0, 0)
W = h3.sub(ONE, RHO)
CLK = 2


def ready(bit, side):
    field = h3.blank(2, 4)
    for x, payload in enumerate((h3.scale(bit, W), h3.scale(1-bit, W))):
        field[4*x+2*side][CLK] = payload
        field[4*x+1][CLK] = TWO
        field[4*x+3][CLK] = ONE
    return side, h3.freeze(field)


def read_ready(state, roster):
    if state not in roster:
        return None
    p, field = state
    quotient, remainder = divmod(h3.q(field[2*p][CLK]), 5)
    assert remainder == 0 and quotient in (0, 1)
    assert ready(quotient, p) == state
    return [quotient, p]


def column_at(payload, cut):
    if cut == 0:
        return payload, TWO, ZERO, ONE
    if cut == 1:
        return W, J if payload == ZERO else TWO, ZERO, ONE
    exponent = (cut+1)//2
    rotation = h3.power(RHO, exponent)
    return h3.sub(ONE, rotation), h3.add(ONE, rotation), payload, ONE


def predicted_state(bit, initial_side, tick):
    section, cut = divmod(tick, 9)
    side = (initial_side+section) % 2
    field = h3.blank(2, 4)
    for x, value in enumerate((bit, 1-bit)):
        column = column_at(h3.scale(value, W), cut)
        for y, word in enumerate(column):
            physical_y = (2-y) % 4 if side else y
            field[4*x+physical_y][CLK] = word
    return (initial_side+tick) % 2, h3.freeze(field)


def residues(field):
    return tuple(tuple(sum(word) % 5 for word in cell) for cell in field)


def column_sums(field):
    totals = [ZERO, ZERO]
    for index, cell in enumerate(field):
        x = index//4
        totals[x] = h3.add(totals[x], cell[CLK])
    return totals


def contact_table(before, result):
    contacts = []
    for source, target, rail, dh, dq, admitted in result['flux']:
        old = before[source][rail], before[target][rail]
        new = result['c'][source][rail], result['c'][target][rail]
        assert admitted == h3.even(h3.sub(*old))
        assert h3.pair(*new, backwards=True) == (*old, admitted)
        assert h3.sub(h3.h(new[1]), h3.h(old[1])) == dh
        assert h3.q(new[1])-h3.q(old[1]) == dq
        contacts.append([rail, source, target, int(admitted), int(new != old), dh, dq])
    contacts.sort(key=lambda row: row[:3])
    for rail in range(4):
        endpoints = [slot for row in contacts if row[0] == rail for slot in row[1:3]]
        assert sorted(endpoints) == list(range(8))
    return contacts


def flux_zero():
    return [[ZERO, 0] for _ in range(8)]


def collect_currents(bonds, contacts, used):
    for rail, source, target, _, changed, dh, dq in contacts:
        if rail != CLK:
            assert not changed and dh == ZERO and dq == 0
            continue
        x, y = divmod(source, 4)
        assert target == 4*x+(y+1) % 4
        bonds[source][0] = h3.add(bonds[source][0], dh)
        bonds[source][1] += dq
        if changed:
            used.add((x, y))


def expected_currents(bit, side):
    bonds = flux_zero()
    direction = 1-2*side
    for x, value in enumerate((bit, 1-bit)):
        payload = h3.scale(value, W)
        for y in (0, 1):
            bonds[4*x+y] = [h3.scale(direction, h3.h(payload)), direction*h3.q(payload)]
    return bonds


def one_run(bit, side, roster, used):
    initial = ready(bit, side)
    p, field = initial
    account = h3.account(field)
    assert account == (ZERO, h3.sub((7, 0, 0, 0), RHO),
                       h3.add((12, 0, 0, 0), h3.PHI), 25)
    assert sum(word != ZERO for cell in field for word in cell) == 5
    initial_residues = residues(field)
    sums = column_sums(field)
    assert sums == [h3.add((3, 0, 0, 0), h3.scale(v, W)) for v in (bit, 1-bit)]
    states = [initial]
    assert initial == predicted_state(bit, side, 0)
    counts, records = [], []
    currents = [flux_zero(), flux_zero()]
    for tick in range(1, 19):
        result = h3.audit_step(field, p, 2, 4)
        contacts = contact_table(field, result)
        tags = result['tags']
        assert tags == (0,)*8
        after = result['p'], result['b']
        predicted = predicted_state(bit, side, tick)
        assert after == predicted and result['c'] == predicted[1]
        for cut in (result['c'], result['b']):
            assert h3.account(cut) == account
            assert residues(cut) == initial_residues
            assert column_sums(cut) == sums
            assert all(len(word) == 4 and all(type(v) is int for v in word)
                       for cell in cut for word in cell)
        assert h3.transport(result['c'], p, 2, 4, backwards=True)[0] == field
        records.append([p, result['c'], result['b'], tags, contacts])
        admitted = sum(row[3] for row in contacts)
        changed = sum(row[4] for row in contacts)
        counts.append([admitted, len(contacts)-admitted, changed,
                       tags.count(0), tags.count(1), tags.count(2)])
        collect_currents(currents[(tick-1)//9], contacts, used)
        states.append(after)
        p, field = after
    for half in range(2):
        portion = counts[9*half:9*half+9]
        assert [sum(col) for col in zip(*portion)] == [118, 26, 10, 72, 0, 0]
        assert currents[half] == expected_currents(bit, side ^ half)
    for (dh, dq), (second_h, second_q) in zip(*currents):
        assert h3.add(dh, second_h) == ZERO and dq+second_q == 0
    readbacks = [read_ready(state, roster) for state in states]
    ready_hits = [[tick, *reading] for tick, reading in enumerate(readbacks)
                  if tick and reading is not None]
    assert ready_hits == [[9, bit, 1-side], [18, bit, side]]
    period = states[1:].index(initial)+1
    assert period == 18 and len(set(states)) == 18
    wire = json.dumps(records, sort_keys=True, separators=(',', ':'), ensure_ascii=True)
    entry = {
        'key': [bit, side], 'account': account, 'states': states, 'counts': counts,
        'history_sha256': hashlib.sha256(wire.encode('ascii')).hexdigest(),
        'ready_hits': ready_hits, 'period': period, 'half_currents': currents,
        'readbacks': readbacks,
    }
    return entry, records[1][-1]


def differing_words(a, b):
    pa, fa = a
    pb, fb = b
    assert pa == pb
    return [(i, rail) for i in range(8) for rail in range(4)
            if fa[i][rail] != fb[i][rail]]


def paired_read(side, runs, tick_two_contacts):
    rec = [1, 5]
    dst = [2*(1-side), 4+2*(1-side)]
    src = [2*side, 4+2*side]
    paths = [runs[(bit, side)]['states'] for bit in (0, 1)]
    assert differing_words(paths[0][1], paths[1][1]) == [(i, CLK) for i in rec]
    assert differing_words(paths[0][2], paths[1][2]) == [(i, CLK) for i in dst]
    refs, recipients, admitted, gains = [], [], [], []
    for bit, path in enumerate(paths):
        _, initial = path[0]
        p, first = path[1]
        _, second = path[2]
        assert all(initial[i][CLK] == TWO for i in rec)
        assert all(first[i][CLK] == W for i in src)
        assert all(first[i][CLK] == ZERO and initial[i][CLK] == ZERO for i in dst)
        assert all(second[i][CLK] == J for i in rec)
        refs.append([first[i][CLK] for i in rec])
        recipients.append([second[i][CLK] for i in dst])
        assert recipients[-1] == [initial[i][CLK] for i in src]
        flags = []
        for reference, target in zip(rec, dst):
            matching = [row for row in tick_two_contacts[(bit, side)]
                        if row[0] == CLK and {row[1], row[2]} == {reference, target}]
            assert len(matching) == 1
            flags.append(matching[0][3])
        admitted.append(flags)
        gains.append([h3.q(second[i][CLK])-h3.q(first[i][CLK]) for i in dst])
        swapped = [list(cell) for cell in first]
        swapped[1][CLK], swapped[5][CLK] = first[5][CLK], first[1][CLK]
        assert (p, h3.freeze(swapped)) == paths[1-bit][1]
    assert refs == [[J, TWO], [TWO, J]]
    assert recipients == [[ZERO, W], [W, ZERO]]
    assert admitted == [[0, 1], [1, 0]] and gains == [[0, 5], [5, 0]]
    return {'side': side, 'record_slots': rec, 'recipient_slots': dst,
            'references': refs, 'recipients': recipients, 'admitted': admitted,
            'recipient_q_gain': gains, 'reference_swap_equals_other_state': True}


def copy_delta(run):
    p, field = run['states'][0]
    comparison = [list(cell) for cell in field]
    for x in range(2):
        source, target = 4*x+2*p, 4*x+2*(1-p)
        assert field[target][CLK] == ZERO
        comparison[target][CLK] = field[source][CLK]
    before = run['account']
    after = h3.account(comparison)
    delta = [h3.sub(after[k], before[k]) for k in range(3)] + [after[3]-before[3]]
    assert delta == [ZERO, W, h3.add(TWO, h3.PHI), 5]
    return [run['key'], *delta]


def run():
    keys = [(b, s) for b in (0, 1) for s in (0, 1)]
    roster = {ready(*key) for key in keys}
    assert len(roster) == 4
    used, runs, tick_two_contacts = set(), {}, {}
    for key in keys:
        runs[key], tick_two_contacts[key] = one_run(*key, roster, used)
    causality = [paired_read(s, runs, tick_two_contacts) for s in (0, 1)]
    lambda_residues = [sum(word) % 5 for word in (TWO, J, h3.neg(J))]
    assert lambda_residues == [2, 2, 3]
    assert sorted(used) == [(0, 0), (0, 1), (1, 0), (1, 1)]
    return {'runs': [runs[key] for key in keys], 'causality': causality,
            'controls': {'reference_lambda_residues': lambda_residues,
                         'copy_deltas': [copy_delta(runs[key]) for key in keys],
                         'used_clk_bonds': sorted(used)}}
