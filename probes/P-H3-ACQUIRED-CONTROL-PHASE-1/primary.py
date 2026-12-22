# SPDX-License-Identifier: Apache-2.0
"""Exact four-coefficient H3 panel for the acquired material-phase control."""

from functools import lru_cache
import hashlib
import itertools
import json

import core as h3


ZERO, ONE, RHO, J = h3.ZERO, h3.ONE, h3.RHO, h3.J
TWO = (2, 0, 0, 0)
W = h3.sub(ONE, RHO)
UNITS = tuple(h3.power(h3.j, i) for i in range(5))
ACCOUNT = (ZERO, h3.sub((5, 0, 0, 0), h3.scale(3, RHO)),
           h3.sub((24, 0, 0, 0), h3.PHI), 47)


def initial(key):
    b, k, l = key
    field = h3.blank(2, 4)
    for x, (input_bit, d) in enumerate(zip((b, 1-b), (UNITS[k], UNITS[l]))):
        minus_d = h3.neg(d)
        field[4*x] = (minus_d, d, h3.scale(input_bit, W), ZERO)
        field[4*x+1] = (d, minus_d, TWO, h3.neg(J))
        field[4*x+3][2] = ONE
    return 0, h3.freeze(field)


def read_ready(state, roster):
    if state not in roster:
        return None
    p, field = state
    assert p == 0
    key = ((ZERO, W).index(field[0][2]),
           UNITS.index(field[1][0]), UNITS.index(field[5][0]))
    assert initial(key) == state
    return key


def pulse(e):
    power = h3.power(RHO, e)
    return h3.sub(ONE, power), h3.add(ONE, power)


@lru_cache(maxsize=None)
def column_oracle(high, initial_phase, n):
    if high:
        t = n % 10
        busy, recovery = t == 2, t == 3
        exponent = (n+1)//2 - (n+7)//10
        if t < 2:
            clk = (W, TWO, ZERO, ONE)
        elif t < 4:
            clk = (W, ONE if busy else J, W, ONE)
        else:
            left, right = pulse(t//2)
            clk = (W, right, left, ONE)
    else:
        section, t = divmod(n, 9)
        busy, recovery = t == 1, t == 2
        exponent = (n+1)//2 - (n+7)//18
        if t == 0:
            clk = (ZERO, TWO, ZERO, ONE)
        elif t <= 2:
            clk = (W, ONE if busy else J, ZERO, ONE)
        else:
            clk = (*pulse((t+1)//2), ZERO, ONE)
        if section % 2:
            clk = (clk[2], clk[1], clk[0], clk[3])
    a = h3.mul(h3.power(RHO, exponent % 5), UNITS[initial_phase])
    active_a = h3.mul(J, a)
    upper_a = active_a if busy else a
    normal = (a, h3.neg(a), J, h3.neg(J))
    transformed = (active_a, h3.neg(active_a), ONE, h3.neg(ONE))
    post = ((h3.neg(a), a, clk[0], ZERO),
            (upper_a, h3.neg(upper_a), clk[1], h3.neg(ONE if busy else J)),
            (ZERO, ZERO, clk[2], ZERO), (ZERO, ZERO, ONE, ZERO))
    middle = normal if busy else transformed if recovery else post[1]
    post_c = (post[0], middle, post[2], post[3])
    return post, post_c, (0, 1 if busy else 2 if recovery else 0, 0, 0)


def oracle(key, n):
    b, k, l = key
    left = column_oracle(bool(b), k, n)
    right = column_oracle(not b, l, n)
    return tuple(a+c for a, c in zip(left, right))


@lru_cache(maxsize=16384)
def check_word(word):
    assert len(word) == 4 and all(type(a) is int for a in word)


@lru_cache(maxsize=16384)
def residue(word):
    return sum(word) % 5


def audit_field(field, columns):
    assert len(field) == 8
    for x in range(2):
        m = r = ZERO
        for cell in field[4*x:4*x+4]:
            assert len(cell) == 4
            for word in cell:
                check_word(word)
            m = h3.add(m, h3.add(cell[0], cell[1]))
            r = h3.add(r, h3.add(cell[2], cell[3]))
        assert (m, r) == (ZERO, columns[x])
    assert h3.account(field) == ACCOUNT


@lru_cache(maxsize=16384)
def branch(cell):
    matter = h3.sub(cell[0], cell[1])
    radiation = h3.sub(cell[2], cell[3])
    if not (h3.even(matter) and h3.even(radiation)):
        return 0
    d, f = h3.half(matter), h3.half(radiation)
    if d != ZERO and h3.h(f) == h3.mul(h3.THETA, h3.h(d)):
        return 1
    if f != ZERO and h3.h(d) == h3.mul(h3.THETA, h3.h(f)):
        return 2
    return 0


def audit_contacts(before, post_c, flux, p, currents):
    contacts = []
    for source, target, rail, dh, dq, accepted in flux:
        x, y = divmod(source, 4)
        if rail == 3:
            assert x == p and target == 4*(1-x)+y
        else:
            assert y % 2 == p and target == 4*x+(y+1) % 4
        old_pair = before[source][rail], before[target][rail]
        new_pair = post_c[source][rail], post_c[target][rail]
        assert accepted == h3.even(h3.sub(*old_pair))
        assert h3.pair(*new_pair, backwards=True) == (*old_pair, accepted)
        assert h3.pair(*old_pair) == (*new_pair, accepted)
        assert h3.add(*old_pair) == h3.add(*new_pair)
        assert tuple(map(residue, old_pair)) == tuple(map(residue, new_pair))
        changed = old_pair != new_pair
        assert rail != 3 or not changed
        assert h3.sub(h3.h(new_pair[1]), h3.h(old_pair[1])) == dh
        assert h3.sub(h3.h(old_pair[0]), h3.h(new_pair[0])) == dh
        assert h3.q(new_pair[1])-h3.q(old_pair[1]) == dq
        assert h3.q(old_pair[0])-h3.q(new_pair[0]) == dq
        assert h3.trace(dh) == 2*dq
        bond = currents[8*rail+source]
        bond[0] = h3.add(bond[0], dh)
        bond[1] += dq
        contacts.append((rail, source, target, int(accepted), int(changed), dh, dq))
    assert len(contacts) == 16
    assert len({(rail, slot) for rail, src, dst, *_ in contacts for slot in (src, dst)}) == 32
    return sorted(contacts, key=lambda row: row[:3])


def digest(records):
    serialized = json.dumps(records, sort_keys=True, ensure_ascii=True, separators=(',', ':'))
    return hashlib.sha256(serialized.encode('ascii')).hexdigest()


def rotate_field(field, k, l):
    return tuple((h3.mul(UNITS[k if i < 4 else l], cell[0]),
                  h3.mul(UNITS[k if i < 4 else l], cell[1]), cell[2], cell[3])
                 for i, cell in enumerate(field))


def execute(key, roster, native, base_trace=None):
    b, k, l = key
    start = initial(key)
    p, field = start
    columns = [h3.sub(h3.add((3, 0, 0, 0), h3.scale(bit, W)), J) for bit in (b, 1-b)]
    audit_field(field, columns)
    assert sum(word != ZERO for cell in field for word in cell) == 15
    counts = [0]*(6 if native else 3)
    currents = [[ZERO, 0] for _ in range(32)]
    states, records, base_stages = [start], [], []
    if native:
        assert field == oracle(key, 0)[0]
        if base_trace is not None:
            assert field == rotate_field(base_trace[0][0], k, l)
        else:
            assert (k, l) == (0, 0)
            base_stages.append((field, field, (0,)*8))
    for n in range(1, 91):
        if native:
            result = h3.step(field, p, 2, 4)
            post_c, post_b, tags = result['c'], result['b'], result['tags']
            flux, new_p = result['flux'], result['p']
            assert new_p == 1-p
            assert tuple(map(branch, post_c)) == tags
            assert h3.scatter(post_b) == (post_c, tuple(3-t if t else 0 for t in tags))
            assert h3.inverse(post_b, new_p, 2, 4) == (field, p)
            assert (post_b, post_c, tags) == oracle(key, n)
            audit_field(post_b, columns)
            if base_trace is None:
                base_stages.append((post_b, post_c, tags))
            else:
                base_full, base_c, base_tags = base_trace[n]
                assert post_b == rotate_field(base_full, k, l)
                assert post_c == rotate_field(base_c, k, l) and tags == base_tags
            for tag in tags:
                counts[3+tag] += 1
        else:
            post_c, flux = h3.transport(field, p, 2, 4)
            post_b, tags, new_p = None, None, 1-p
        audit_field(post_c, columns)
        assert h3.transport(post_c, p, 2, 4, backwards=True)[0] == field
        contacts = audit_contacts(field, post_c, flux, p, currents)
        admitted = sum(row[3] for row in contacts)
        counts[0] += admitted
        counts[1] += 16-admitted
        counts[2] += sum(row[4] for row in contacts)
        records.append((p, post_c, post_b, tags, contacts))
        field = post_b if native else post_c
        p = new_p
        states.append((p, field))
    assert all(pair == [ZERO, 0] for pair in currents)
    common = {'key': key, 'account': h3.account(start[1]), 'counts': counts,
              'currents': currents, 'history_sha256': digest(records)}
    if not native:
        assert states[-1] == start
        return {**common, 'endpoint': states[-1]}, None
    assert counts == [770, 670, 247, 682, 19, 19]
    hits = []
    for tick in range(1, 91):
        reading = read_ready(states[tick], roster)
        if reading is not None:
            hits.append((tick, *reading))
    output = read_ready(states[-1], roster)
    assert output == (b, (k+2*b) % 5, (l+2*(1-b)) % 5)
    assert hits == [(90, *output)]
    entry = {**common, 'states': states, 'ready_hits': hits, 'output_key': output,
             'post_c1': records[0][1], 'post_c3': records[2][1],
             'first_tags': [row[3] for row in records[:3]], 'c3_contacts': records[2][4]}
    return entry, base_stages


def compare_controls(k, l, runs):
    pair = [runs[(b, k, l)] for b in (0, 1)]
    a, b = [entry['post_c1'] for entry in pair]
    differing = [(i, rail) for i in range(8) for rail in range(4) if a[i][rail] != b[i][rail]]
    assert differing == [(1, 2), (5, 2)]
    references = [[entry['post_c1'][i][2] for i in (1, 5)] for entry in pair]
    tags = [[entry['first_tags'][0][i] for i in (1, 5)] for entry in pair]
    assert references == [[J, TWO], [TWO, J]] and tags == [[1, 0], [0, 1]]
    receivers = [pair[0]['states'][2][1][i] for i in (0, 4)]
    assert receivers == [pair[1]['states'][2][1][i] for i in (0, 4)]
    phase_rotors = [h3.mul(RHO, d) for d in (UNITS[k], UNITS[l])]
    ref_account = (ZERO, ZERO, h3.add(TWO, h3.scale(2, h3.THETA)), 10)
    admitted, outputs = [], []
    for index, entry in enumerate(pair):
        flags, words = [], []
        for x, rotor in enumerate(phase_rotors):
            high = bool(index ^ x)
            receiver, partner = 4*x, 4*x+1
            assert receivers[x][:2] == (h3.neg(rotor), rotor)
            before = entry['states'][2][1][partner]
            expected_partner = h3.mul(J, rotor) if high else rotor
            expected_radiation = (ONE, h3.neg(ONE)) if high else (J, h3.neg(J))
            assert before == (expected_partner, h3.neg(expected_partner), *expected_radiation)
            assert h3.account((before,)) == ref_account
            by_rail = [row for row in entry['c3_contacts'] if row[1:3] == (receiver, partner)]
            assert [row[0] for row in by_rail] == [0, 1, 2]
            assert by_rail[0][3] == by_rail[1][3] == int(not high)
            flags.append(by_rail[0][3])
            actual = entry['post_c3'][receiver][0]
            assert actual == h3.neg(rotor if high else h3.mul(RHO, rotor))
            words.append(actual)
        admitted.append(flags)
        outputs.append(words)
    assert admitted == [[1, 0], [0, 1]]
    return {'phases': (k, l), 'post_c1_difference_slots': differing, 'references': references,
            'b1_tags': tags, 'receivers_before_c3': receivers, 'reference_site_account': ref_account,
            'admitted_c3': admitted, 'receiving_material_after_c3': outputs}


def isolated():
    theta, theta_inverse = h3.h(J), h3.h(h3.INVJ)
    assert theta == h3.sub(TWO, h3.PHI) and h3.mul(theta, theta_inverse) == ONE
    initial_gaps = (J, ONE)
    final_gaps = (h3.mul(h3.INVJ, J), h3.mul(J, ONE))
    initial_norms, final_norms = tuple(map(h3.h, initial_gaps)), tuple(map(h3.h, final_gaps))
    assert initial_norms == (theta, ONE) and final_norms == (ONE, theta)
    total_norm = h3.add(*initial_norms)
    assert total_norm == h3.add(*final_norms)
    return {'theta': theta, 'theta_inverse': theta_inverse, 'initial_norms': initial_norms,
            'exponents': (-1, 1), 'final_norms': final_norms, 'total_norm': total_norm}


def run():
    keys = list(itertools.product(range(2), range(5), range(5)))
    roster = {initial(key) for key in keys}
    assert len(roster) == 50
    native, no_b, bases = {}, [], {}
    for key in keys:
        b, k, l = key
        entry, base_trace = execute(key, roster, True, bases.get(b))
        if (k, l) == (0, 0):
            bases[b] = base_trace
            for full, post_c, _ in base_trace:
                assert full == rotate_field(full, 0, 0)
                assert post_c == rotate_field(post_c, 0, 0)
        native[key] = entry
        comparison, _ = execute(key, roster, False)
        no_b.append(comparison)
    return {'native': list(native.values()), 'no_b': no_b,
            'causality': [compare_controls(k, l, native) for k, l in itertools.product(range(5), repeat=2)],
            'isolated_control': isolated()}
