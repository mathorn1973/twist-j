# SPDX-License-Identifier: Apache-2.0
"""Prospectively fixed two-axis H3 panel. Four-coefficient primary path."""

import hashlib
import json

import core as c

N = 4
PROFILE = (1, 0, -1, 0)
LABELS = ('d1', 'dJ2', 'dI2')
MATERIAL = (c.ONE, c.power(c.J, 2), c.power(c.INVJ, 2))
PERIODS = (14, 12, 12)
TAGS = ((0, 1, 2, 2, 1), (0, 2, 0, 0, 2), (0, 0, 1, 1, 0))
WINDINGS = ((5, -5, 5, -5, 5), (-5, 5, 5, 5, -5),
            (15, 15, -15, 15, 15))
BLACK = tuple(i for i in range(16) if (i//4+i % 4) % 2)


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'),
                      ensure_ascii=True).encode('ascii')


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def prepare(d, k):
    field = c.blank(4, 4)
    r = c.power(c.RHO, k)
    vr = c.mul(c.RHO, r)
    for x in range(4):
        for y in range(4):
            sx, ty = PROFILE[x], PROFILE[y]
            clk = c.add(c.scale(-2*sx, c.ONE), c.scale(2*ty, vr))
            corr = c.add(c.scale(-2*ty, c.RHO), c.scale(2*sx, r))
            field[4*x+y] = (d, c.neg(d), clk, corr)
    return c.freeze(field)


def graph_summary(vertices, edges):
    vertices = sorted(set(vertices))
    adjacent = {v: set() for v in vertices}
    for a, b in edges:
        assert a in adjacent and b in adjacent and a != b
        adjacent[a].add(b)
        adjacent[b].add(a)
    remaining = set(vertices)
    components = []
    while remaining:
        seed = min(remaining)
        stack, component = [seed], set()
        while stack:
            v = stack.pop()
            if v in component:
                continue
            component.add(v)
            stack.extend(sorted(adjacent[v]-component))
        remaining -= component
        count_edges = sum(a in component and b in component for a, b in edges)
        components.append({'vertices': sorted(component), 'edges': count_edges,
                           'cycle_rank': count_edges-len(component)+1})
    return {'vertices': len(vertices), 'edges': len(edges), 'components': components}


def supports(qbond, active):
    spatial, port_edges = [], []
    port_vertices, spatial_vertices = set(), set()
    for idx, value in enumerate(qbond):
        if value == 0:
            continue
        axis, source = divmod(idx, 16)
        x, y = divmod(source, 4)
        target = 4*((x+1) % 4)+y if axis == 0 else 4*x+(y+1) % 4
        spatial.append((source, target))
        spatial_vertices.update((source, target))
        rail = 1 if axis == 0 else 0
        a, b = 2*source+rail, 2*target+rail
        port_edges.append((a, b))
        port_vertices.update((a, b))
    for site in sorted(active):
        a, b = 2*site, 2*site+1
        port_edges.append((a, b))
        port_vertices.update((a, b))
    g = graph_summary(spatial_vertices, spatial)
    pg = graph_summary(port_vertices, port_edges)
    coarse = {'vertices': g['vertices'], 'edges': g['edges'],
              'components': len(g['components']),
              'cycle_rank': sum(x['cycle_rank'] for x in g['components'])}
    assert coarse == {'vertices': 16, 'edges': 32, 'components': 1, 'cycle_rank': 17}
    assert pg['vertices'] == 32 and pg['edges'] == 40
    assert len(pg['components']) == 2
    assert all(len(x['vertices']) == 16 and x['edges'] == 20 and x['cycle_rank'] == 5
               for x in pg['components'])
    assert not any(0 in x['vertices'] and 1 in x['vertices'] for x in pg['components'])
    return coarse, pg


def orbit(material_index, k, p):
    d = MATERIAL[material_index]
    initial = field = prepare(d, k)
    original_bit = p
    original_account = c.account(field)
    expected_h = (c.scale(160, c.ONE),
                  c.sub(c.scale(288, c.ONE), c.scale(96, c.PHI)),
                  c.add(c.scale(192, c.ONE), c.scale(96, c.PHI)))[material_index]
    assert original_account == (c.ZERO, c.ZERO, expected_h, (320, 480, 480)[material_index])
    ready_fields = [prepare(d, e) for e in range(5)]
    ready = [[0, k, p]]
    trace = [[p, initial]]
    steps = []
    qbond, hbond, wordbond = [0]*32, [c.ZERO]*32, [c.ZERO]*32
    counts = [0, 0, 0]
    bcounts = [0, 0, 0]
    active = set()
    for tick in range(1, 17):
        before, before_p = field, p
        result = c.audit_step(field, p, 4, 4)
        field, p = result['b'], result['p']
        assert c.account(field) == original_account
        steps.append(result)
        trace.append([before_p, result['c'], p, field, result['tags']])
        for source, target, rail, dh, dq, admitted in result['flux']:
            counts[0 if admitted else 1] += 1
            changed = before[source][rail] != result['c'][source][rail]
            assert changed == (before[target][rail] != result['c'][target][rail])
            counts[2] += int(changed)
            edge = source+(0 if rail == 3 else 16)
            qbond[edge] += dq
            hbond[edge] = c.add(hbond[edge], dh)
            wordbond[edge] = c.add(wordbond[edge], c.sub(result['c'][target][rail], before[target][rail]))
            if rail < 2:
                assert dq == 0 and dh == c.ZERO and not changed
        for site, tag in enumerate(result['tags']):
            bcounts[tag] += 1
            if tag:
                assert all(a != b for a, b in zip(result['c'][site], field[site]))
                if result['c'][site][2] != field[site][2] and result['c'][site][3] != field[site][3]:
                    active.add(site)
        if field in ready_fields:
            ready.append([tick, ready_fields.index(field), p])
        if field == initial and p == original_bit:
            break
    else:
        raise AssertionError('first-return ceiling16')
    assert tick == PERIODS[material_index]
    assert counts == [320, 32*(tick-10), 160]
    assert bcounts == [160, 32 if material_index == 0 else 16,
                       32 if material_index == 0 else 16]
    assert sorted(active) == list(BLACK)
    clock, phase, bit = 0, k, original_bit
    predicted_ready = [[0, phase, bit]]
    for _ in range(5):
        next_phase = (phase+1) % 5
        tag = TAGS[material_index][next_phase]
        first, second = steps[clock], steps[clock+1]
        assert first['tags'] == (0,)*16
        assert first['b'] not in ready_fields
        assert second['c'] == ready_fields[next_phase]
        assert second['tags'] == tuple(tag if s in BLACK else 0 for s in range(16))
        assert all(f[-1] for f in first['flux']+second['flux'])
        if tag:
            assert second['b'] not in ready_fields
            recovery = steps[clock+2]
            assert all(not f[-1] for f in recovery['flux'])
            assert recovery['c'] == second['b']
            assert recovery['b'] == second['c']
            assert recovery['tags'] == tuple(3-tag if s in BLACK else 0 for s in range(16))
            bit = 1-bit
        clock += 2+bool(tag)
        phase = next_phase
        predicted_ready.append([clock, phase, bit])
    assert ready == predicted_ready
    w = WINDINGS[material_index][k]*(1 if original_bit == 0 else -1)
    expected_wh = c.scale(w//5, c.add(c.scale(2, c.ONE), c.PHI))
    assert qbond == [w]*32 and hbond == [expected_wh]*32
    assert wordbond == [c.ZERO]*32
    # Each complete transverse cut contains four physical bonds.
    for x in range(4):
        assert sum(qbond[4*x+y] for y in range(4)) == 4*w
    for y in range(4):
        assert sum(qbond[16+4*x+y] for x in range(4)) == 4*w
    coarse, ports = supports(qbond, active)
    return {'case': [LABELS[material_index], k, original_bit], 'account': original_account,
            'period': tick, 'ready': ready, 'c_counts': counts, 'b_counts': bcounts,
            'bond_q': qbond, 'bond_h': hbond, 'bond_word': wordbond,
            'active_sites': sorted(active), 'graph': coarse, 'ports': ports,
            'trace_sha256': digest(trace)}


def edge_record(before, result, source, target, rail):
    hit = [f for f in result['flux'] if f[:3] == (source, target, rail)]
    if not hit:
        return None
    assert len(hit) == 1
    _, _, _, dh, dq, admitted = hit[0]
    after = result['c']
    return {'admitted': admitted, 'dq': dq, 'dh': dh,
            'delta': c.sub(after[target][rail], before[target][rail]),
            'source_before': before[source][rail], 'target_before': before[target][rail],
            'source_after': after[source][rail], 'target_after': after[target][rail]}


def finite_run(initial, no_b):
    field, p = initial, 0
    account = c.account(initial)
    trace = [[0, initial]]
    records, stages = [], []
    for _ in range(3):
        before = field
        if no_b:
            post_c, flux = c.transport(before, p, 4, 4)
            undone, _ = c.transport(post_c, p, 4, 4, True)
            assert undone == before
            result = {'c': post_c, 'b': post_c, 'tags': (0,)*16, 'p': 1-p, 'flux': flux}
            assert c.account(post_c) == account
            for source, target, rail, dh, dq, admitted in flux:
                assert dq % 5 == 0 and c.trace(dh) == 2*dq
                assert c.sub(c.h(post_c[source][rail]), c.h(before[source][rail])) == c.neg(dh)
        else:
            result = c.audit_step(before, p, 4, 4)
        assert c.account(result['c']) == c.account(result['b']) == account
        records.append({'b_tags': result['tags'],
                        'edges': [edge_record(before, result, 0, 1, 2),
                                  edge_record(before, result, 0, 4, 3)]})
        trace.append([p, result['c'], result['p'], result['b'], result['tags']])
        stages.append((before, result))
        field, p = result['b'], result['p']
    return records, digest(trace), stages


def selected_axis(stages, rails):
    result = []
    for before, record in stages:
        words = tuple(tuple(tuple(cell[r] for r in rails) for cell in f)
                      for f in (before, record['c'], record['b']))
        currents = tuple(sorted(f for f in record['flux'] if f[2] in rails))
        result.append((words, currents))
    return result


def local_L(field):
    changed = list(field)
    changed[1], tag = c.collision(field[1])
    result = c.freeze(changed)
    assert c.account(result) == c.account(field)
    return result, tag


def local_V(field, inverse=False):
    changed = [list(cell) for cell in field]
    a, b, admitted = c.pair(field[0][2], field[1][2], inverse)
    changed[0][2], changed[1][2] = a, b
    result = c.freeze(changed)
    assert c.account(result) == c.account(field)
    return result, admitted


def local_order(S):
    LS, tag = local_L(S)
    VS, admitted = local_V(S)
    LV, tag_after = local_L(VS)
    VL, admitted_after = local_V(LS)
    assert tag == 2 and tag_after == 0 and admitted and not admitted_after
    delta = c.sub(c.power(c.RHO, 2), c.power(c.RHO, 3))
    assert VL[0][2] == S[0][2]
    assert LV[0][2] == c.sub(S[0][2], delta)
    assert LV != VL
    assert local_L(LS)[0] == S
    assert local_V(VS, True)[0] == S
    assert local_V(local_V(S, True)[0])[0] == S
    Y = LV
    image = local_L(Y)[0]
    image = local_V(image, True)[0]
    image = local_L(image)[0]
    image = local_V(image)[0]
    assert image == VL and image != Y
    for field in (S, LS, VS, LV, VL, Y, image):
        assert local_L(local_L(field)[0])[0] == field
        assert local_V(local_V(field)[0], True)[0] == field
    return {'S': digest(S), 'LV': digest(LV), 'VL': digest(VL), 'Y': digest(Y),
            'commutator': digest(image), 'source_before': S[0][2],
            'source_VL': VL[0][2], 'source_LV': LV[0][2],
            'L_tags': [tag, tag_after], 'V_admitted': [admitted, admitted_after],
            'account': c.account(S)}


def controls():
    base = prepare(MATERIAL[1], 0)
    horizontal = [list(cell) for cell in base]
    vertical = [list(cell) for cell in base]
    for x in range(4):
        horizontal[4*x+1][3] = c.scale(2*PROFILE[x], c.power(c.RHO, 2))
    for y in range(4):
        vertical[4+y][2] = c.scale(2*PROFILE[y], c.power(c.RHO, 3))
    seeds = (base, c.freeze(horizontal), c.freeze(vertical))
    all_native, all_no_b, output = [], [], []
    for name, initial in zip(('base', 'H', 'V'), seeds):
        flags = {
            'same_slot_h': all(c.h(a) == c.h(b) for ca, cb in zip(base, initial) for a, b in zip(ca, cb)),
            'same_slot_q': all(c.q(a) == c.q(b) for ca, cb in zip(base, initial) for a, b in zip(ca, cb)),
            'same_slot_mod2': all(all((a-b) % 2 == 0 for a, b in zip(wa, wb))
                                  for ca, cb in zip(base, initial) for wa, wb in zip(ca, cb)),
            'same_slot_lambda': all((sum(a)-sum(b)) % 5 == 0
                                    for ca, cb in zip(base, initial) for a, b in zip(ca, cb))}
        assert all(flags.values())
        assert c.account(initial) == c.account(base)
        native_records, native_hash, native_stages = finite_run(initial, False)
        no_b_records, no_b_hash, no_b_stages = finite_run(initial, True)
        all_native.append(native_stages)
        all_no_b.append(no_b_stages)
        assert native_records[0]['b_tags'] == (0,)*16
        output.append(dict(case=name, account=c.account(initial), native=native_records,
                           no_b=no_b_records, native_trace_sha256=native_hash,
                           no_b_trace_sha256=no_b_hash, **flags))
    assert all_native[0][1][1]['tags'][1] == all_native[0][1][1]['tags'][4] == 2
    assert all_native[1][1][1]['tags'][1] == all_native[2][1][1]['tags'][4] == 0
    assert all(all_native[i][1][1]['tags'][0] == 0 for i in range(3))
    for other, rails in ((1, (0, 1, 2)), (2, (3,))):
        a, b = all_native[0][1][1]['c'], all_native[other][1][1]['c']
        assert all(ca[r] == cb[r] for ca, cb in zip(a, b) for r in rails)
    for idx, edge_index, gain in ((1, 0, 5), (2, 1, -5)):
        b = output[0]['native'][2]['edges'][edge_index]
        changed = output[idx]['native'][2]['edges'][edge_index]
        assert not b['admitted'] and b['dq'] == 0 and b['dh'] == c.ZERO
        assert changed['admitted'] and changed['dq'] == gain
        assert changed['dh'] == c.scale(gain//5, c.add(c.scale(2, c.ONE), c.PHI))
        assert changed['source_before'] != changed['source_after']
        assert changed['target_before'] != changed['target_after']
        assert output[0]['no_b'][2]['edges'][edge_index]['dq'] == gain
        assert output[idx]['no_b'][2]['edges'][edge_index]['dq'] == gain
    delta = c.sub(c.power(c.RHO, 2), c.power(c.RHO, 3))
    assert output[1]['native'][2]['edges'][0]['delta'] == delta
    agreements = [selected_axis(all_no_b[0], (0, 1, 2)) == selected_axis(all_no_b[1], (0, 1, 2)),
                  selected_axis(all_no_b[0], (3,)) == selected_axis(all_no_b[2], (3,))]
    assert agreements == [True, True]
    return output, agreements, local_order(all_native[0][1][1]['c'])


def audit():
    orbits = [orbit(d, k, p) for d in range(3) for k in range(5) for p in (0, 1)]
    control_records, agreements, order = controls()
    return {'orbits': orbits, 'controls': control_records, 'local_order': order,
            'no_b_axis_agreement': agreements}
