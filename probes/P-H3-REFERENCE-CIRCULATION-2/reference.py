# SPDX-License-Identifier: Apache-2.0
"""Literal native and altered-law certificates plus prospective block checks."""

import hashlib
import json

from core import (ZERO, ONE, RHO, J, INVJ, PHI, add, sub, neg, scale, mul,
                  power, h, q, blank, freeze, account, audit_step, transport,
                  scatter, site_h, site_q)

NX, NY = 4, 2
ACTIVE = {'ONE': (1, 2, 3, 4), 'J2': (1, 4), 'INVJ2': (2, 3)}
MATERIAL = {'ONE': ONE, 'J2': mul(J, J), 'INVJ2': mul(INVJ, INVJ)}
CONTACT_H = add(scale(2, ONE), PHI)


def packet(value):
    return (json.dumps(value, separators=(',', ':'))+'\n').encode('ascii')


def seed(label, k):
    field = blank(NX, NY)
    d = MATERIAL[label]
    value = scale(2, power(RHO, k))
    for x in range(NX):
        for y in range(NY):
            cell = field[x*NY+y]
            cell[0], cell[1] = d, neg(d)
            cell[2] = scale(-2 if x == 0 else 2 if x == 2 else 0, ONE)
    field[0][3], field[2*NY][3] = value, neg(value)
    return freeze(field)


def roster():
    return [{'key': f'ref_{label}_k{k}_p{p}', 'label': label, 'k': k,
             'p': p, 'nx': NX, 'ny': NY, 'field': seed(label, k),
             'max_ticks': 64}
            for label in ('ONE', 'J2', 'INVJ2')
            for k in range(5) for p in (0, 1)]


def evolve(field, p, mode):
    if mode == 'NATIVE':
        return audit_step(field, p, NX, NY)
    if mode == 'NO_B':
        c, flux = transport(field, p, NX, NY)
        assert transport(c, p, NX, NY, True)[0] == field
        b, tags = c, (0,)*len(field)
    else:
        assert mode == 'NO_C'
        c, flux = field, ()
        b, tags = scatter(field)
        assert scatter(b)[0] == field
    assert account(field) == account(c) == account(b)
    assert site_h(c) == site_h(b)
    dh_total = [ZERO]*len(field)
    dq_total = [0]*len(field)
    for source, target, rail, dh, dq, admitted in flux:
        assert sub(h(c[source][rail]), h(field[source][rail])) == neg(dh)
        assert sub(h(c[target][rail]), h(field[target][rail])) == dh
        assert q(c[target][rail])-q(field[target][rail]) == dq
        assert dq % 5 == 0
        if not admitted:
            assert dh == ZERO and dq == 0
        dh_total[source] = sub(dh_total[source], dh)
        dh_total[target] = add(dh_total[target], dh)
        dq_total[source] -= dq
        dq_total[target] += dq
    assert tuple(sub(v, u) for u, v in zip(site_h(field), site_h(b))) == tuple(dh_total)
    assert tuple(v-u for u, v in zip(site_q(field), site_q(b))) == tuple(dq_total)
    return {'c': c, 'b': b, 'p': 1-p, 'tags': tags, 'flux': flux}


def run_case(case, mode):
    field, p = case['field'], case['p']
    initial, initial_p = field, p
    ac = account(field)
    assert ac[3] > 0
    digest = hashlib.sha256(packet(['INITIAL', 0, p, field]))
    counts = [0, 0, 0]
    horizontal_q, vertical_q = [0]*NX, [0]*NY
    horizontal_h, vertical_h = [ZERO]*NX, [ZERO]*NY
    admitted_count = changed_count = 0
    returned = None
    history = []
    for tick in range(1, case['max_ticks']+1):
        data = evolve(field, p, mode)
        history.append((field, p, data))
        digest.update(packet(['C', tick, p, data['c']]))
        digest.update(packet(['B', tick, data['p'], data['b']]))
        for tag in data['tags']:
            counts[tag] += 1
        for source, target, rail, dh, dq, admitted in data['flux']:
            x, y = divmod(source, NY)
            admitted_count += int(admitted)
            changed_count += int(field[source][rail] != data['c'][source][rail]
                                 or field[target][rail] != data['c'][target][rail])
            if rail == 3:
                horizontal_q[x] += dq
                horizontal_h[x] = add(horizontal_h[x], dh)
            else:
                vertical_q[y] += dq
                vertical_h[y] = add(vertical_h[y], dh)
        field, p = data['b'], data['p']
        if (field, p) == (initial, initial_p):
            returned = tick
            break
    if returned is not None:
        assert len(set(horizontal_q)) == len(set(vertical_q)) == 1
        assert len(set(horizontal_h)) == len(set(vertical_h)) == 1
    assert account(field) == ac
    descriptor = {
        'nx': NX, 'ny': NY, 'initial_bit': initial_p,
        'max_ticks': case['max_ticks'], 'initial_account': ac,
        'executed_ticks': tick, 'return_tick': returned,
        'trajectory_sha256': digest.hexdigest(),
        'endpoint_sha256': hashlib.sha256(packet([field, p])).hexdigest(),
        'branch_counts': counts, 'horizontal_q_cuts': horizontal_q,
        'vertical_q_cuts': vertical_q, 'horizontal_h_cuts': horizontal_h,
        'vertical_h_cuts': vertical_h, 'admitted_C_pairs': admitted_count,
        'changed_C_pairs': changed_count}
    return descriptor, history


def first_tag(label, phase):
    if phase not in ACTIVE[label]:
        return 0
    if label == 'J2':
        return 2
    if label == 'INVJ2':
        return 1
    return 1 if phase in (1, 4) else 2


def block_checks(case, cert, history):
    label, initial_k = case['label'], case['k']
    assert cert['return_tick'] == 10+len(ACTIVE[label]), 'predicted complete period'
    ready_fields = {seed(label, k) for k in range(5)}
    cursor, p, winding = 0, case['p'], 0
    blocks = []
    peaks = (0, 2*NY)
    for block in range(5):
        k = (initial_k+block) % 5
        e = (k+1) % 5
        tag = first_tag(label, e)
        first, second = history[cursor], history[cursor+1]
        assert first[:2] == (seed(label, k), p)
        root = power(RHO, k)
        jr = mul(J, root)
        dr = scale(1 if p == 0 else -1, mul(sub(ONE, RHO), root))
        mixed = [list(cell) for cell in seed(label, k)]
        for x, word in enumerate((jr, dr, neg(jr), neg(dr))):
            mixed[x*NY][3] = word
            assert word != ZERO and any(a % 2 for a in word)
        assert first[2]['c'] == freeze(mixed), 'whole first-C field'
        assert all(edge[5] for edge in first[2]['flux'])
        assert all(edge[5] for edge in second[2]['flux'])
        assert first[2]['tags'] == (0,)*(NX*NY)
        assert first[2]['b'] == first[2]['c']
        assert first[2]['b'] not in ready_fields, 'first-ready timing at first tick'
        assert second[2]['c'] == seed(label, e)
        assert second[2]['tags'] == tuple(tag if i in peaks else 0
                                           for i in range(NX*NY))
        span = 2+bool(tag)
        if tag:
            assert second[2]['b'] not in ready_fields, 'first-ready timing at active second tick'
            before, wait_p, wait = history[cursor+2]
            assert before == second[2]['b'] and wait_p == p
            assert wait['c'] == before
            assert wait['b'] == seed(label, e)
            assert wait['tags'] == tuple(3-tag if i in peaks else 0
                                         for i in range(NX*NY))
            assert all(second[2]['b'][i][3] != second[2]['c'][i][3]
                       for i in peaks)
            changed_slots = {(i, rail) for i in range(NX*NY) for rail in range(4)
                             if second[2]['b'][i][rail] != second[2]['c'][i][rail]}
            assert changed_slots == {(i, rail) for i in peaks for rail in range(4)}
            for edge in wait['flux']:
                source, target, rail = edge[:3]
                should_refuse = ((source, rail) in changed_slots
                                 or (target, rail) in changed_slots)
                assert edge[5] == (not should_refuse), 'exact recovery refusal support'
            row_edges = [edge for edge in wait['flux']
                         if edge[2] == 3 and edge[0] % NY == 0]
            assert len(row_edges) == 2 and all(not edge[5] for edge in row_edges)
            # C at the same next bit before inserting this local B exchange
            # would admit and change precisely these actual carrying bonds.
            without_b, hypothetical = transport(second[2]['c'], wait_p, NX, NY)
            hypothetical = {(x[0], x[1], x[2]): x for x in hypothetical}
            for edge in row_edges:
                source, target, rail = edge[:3]
                other = hypothetical[source, target, rail]
                assert other[5]
                assert without_b[source][rail] != second[2]['c'][source][rail]
                assert without_b[target][rail] != second[2]['c'][target][rail]
            assert sum(not edge[5] for edge in wait['flux']) == 8
        else:
            assert second[2]['b'] == seed(label, e)
        scalar = [0]*NX
        hermitian = [ZERO]*NX
        for _, _, data in history[cursor:cursor+span]:
            for source, target, rail, dh, dq, admitted in data['flux']:
                if rail == 3:
                    if source % NY == 1:
                        assert dh == ZERO and dq == 0
                    scalar[source//NY] += dq
                    hermitian[source//NY] = add(hermitian[source//NY], dh)
                else:
                    assert dh == ZERO and dq == 0
        sign = 1 if p == 0 else -1
        assert scalar == [5*sign]*NX
        assert hermitian == [scale(sign, CONTACT_H)]*NX
        winding += sign
        blocks.append({'from_phase': k, 'to_phase': e, 'initial_bit': p,
                       'start_tick': cursor, 'end_tick': cursor+span,
                       'first_B_tag_at_peaks': tag, 'scalar_cut_current': scalar,
                       'B_changes_carrying_words_and_next_admission': bool(tag)})
        cursor += span
        p ^= bool(tag)
    active = len(ACTIVE[label])
    assert cursor == cert['return_tick'] == 10+active
    assert p == case['p'] and winding != 0
    assert cert['branch_counts'] == [8*(10+active)-4*active, 2*active, 2*active]
    assert cert['admitted_C_pairs'] == 160+8*active
    assert cert['changed_C_pairs'] == 20
    assert cert['horizontal_q_cuts'] == [5*winding]*NX
    assert cert['horizontal_h_cuts'] == [scale(winding, CONTACT_H)]*NX
    assert cert['vertical_q_cuts'] == [0]*NY
    assert cert['vertical_h_cuts'] == [ZERO]*NY
    expected_h = {'ONE': scale(40, ONE),
                  'J2': sub(scale(104, ONE), scale(48, PHI)),
                  'INVJ2': add(scale(56, ONE), scale(48, PHI))}[label]
    assert cert['initial_account'] == (ZERO, ZERO, expected_h, 80 if label == 'ONE' else 160)
    return blocks


def audit():
    native, controls, block_tables = {}, {}, {}
    for case in roster():
        key = case['key']
        cert, history = run_case(case, 'NATIVE')
        native[key] = cert
        block_tables[key] = block_checks(case, cert, history)
        controls[key] = {}
        for mode, period in (('NO_B', 10), ('NO_C', 2)):
            altered, altered_history = run_case(case, mode)
            assert altered['return_tick'] == period
            assert altered['initial_account'] == cert['initial_account']
            sign = 1 if case['p'] == 0 else -1
            multiplier = 5*sign if mode == 'NO_B' else 0
            assert altered['horizontal_q_cuts'] == [5*multiplier]*NX
            assert altered['horizontal_h_cuts'] == [scale(multiplier, CONTACT_H)]*NX
            assert altered['vertical_q_cuts'] == [0]*NY
            assert altered['vertical_h_cuts'] == [ZERO]*NY
            if mode == 'NO_C':
                tag = first_tag(case['label'], case['k'])
                expected = tuple(tag if i in (0, 2*NY) else 0 for i in range(NX*NY))
                assert altered_history[0][2]['tags'] == expected
                assert altered_history[1][2]['tags'] == tuple(3-t if t else 0 for t in expected)
            controls[key][mode] = altered
    left, right = seed('J2', 0), seed('J2', 1)
    assert left != right and account(left) == account(right)
    for a, b in zip(left, right):
        for u, v in zip(a, b):
            assert h(u) == h(v) and q(u) == q(v)
            assert tuple(x % 2 for x in u) == tuple(x % 2 for x in v)
            assert sum(u) % 5 == sum(v) % 5
    lkey, rkey = 'ref_J2_k0_p0', 'ref_J2_k1_p0'
    assert native[lkey]['horizontal_q_cuts'] == [-5]*NX
    assert native[rkey]['horizontal_q_cuts'] == [5]*NX
    assert controls[lkey]['NO_B']['horizontal_q_cuts'] == [25]*NX
    assert controls[rkey]['NO_B']['horizontal_q_cuts'] == [25]*NX
    return native, controls, {
        'blocks': block_tables,
        'equal_slot_norm_parity_residue_phase_pair': [lkey, rkey],
        'same_law_phase_reverses_complete_cycle_current': True,
        'native_phase_pair_period': 12,
        'native_phase_pair_mean_scalar_currents': [[-5, 12], [5, 12]],
        'no_B_mean_scalar_current': [5, 2],
        'scope': 'L1 supplied preparations and torus; native arithmetic current only'}
