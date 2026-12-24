# SPDX-License-Identifier: Apache-2.0
"""Exact whole-state H3 operation pairs; no execution before the public pin."""

import core as h3

N = 4
ZERO = h3.ZERO
ONE = h3.ONE


def scalar(n):
    return (n, 0, 0, 0)


def slot_mask(name, which):
    slots = []
    for x in range(N):
        for y in range(N):
            site = N*x+y
            for rail in range(4):
                if name.startswith('NINE_FIVE'):
                    owned = (rail == 2 and x == 0) if which == 'X' else (rail == 3 and y == 0)
                else:
                    if rail < 2:
                        owned = (x+y) % 2 == 1 and x % 2 == (0 if which == 'X' else 1)
                    elif rail == 2:
                        owned = x % 2 == (0 if which == 'X' else 1)
                    else:
                        owned = y % 2 == (1 if which == 'X' else 0)
                if owned:
                    slots.append((site, rail))
    return tuple(slots)


def project(field, slots):
    return tuple(field[site][rail] for site, rail in slots)


def mask_field(field, slots):
    result = h3.blank(N, N)
    for site, rail in slots:
        result[site][rail] = field[site][rail]
    return h3.freeze(result)


def expected_accounts(name):
    if name.startswith('NINE_FIVE'):
        c = int(name[-1])
        whole = (ZERO, scalar(2+c), scalar(12+c*c), 24+2*c*c)
        blocks = ((ZERO, scalar(2+c), scalar(4+c*c), 8+2*c*c),
                  (ZERO, ZERO, scalar(8), 16))
    else:
        whole = (ZERO, ZERO, (176, 0, 24, 24), 328)
        blocks = ((ZERO, ZERO, scalar(72), 144),
                  (ZERO, ZERO, (104, 0, 24, 24), 184))
    return whole, blocks


def check_accounts(field, masks, expected, block_expected):
    assert h3.account(field) == expected, 'complete account'
    for slots, want in zip(masks, block_expected):
        assert h3.account(mask_field(field, slots)) == want, 'block account'
    owned = set(masks[0]) | set(masks[1])
    assert all(field[site][rail] == ZERO for site in range(16)
               for rail in range(4) if (site, rail) not in owned), 'inactive slot'


def source_nine(n):
    if n == 0:
        return (ZERO, scalar(2), ZERO)
    e = n if n <= 4 else n-4
    z = h3.power(h3.RHO, e)
    u, w = h3.sub(ONE, z), h3.add(ONE, z)
    return (u, w, ZERO) if n <= 4 else (ZERO, w, u)


def prepare_nine(c, a=0, b=0):
    field = h3.blank(N, N)
    ys = source_nine((5*a) % 9)+(scalar(c),)
    for y, word in enumerate(ys):
        field[y][2] = word
    z = h3.scale(2, h3.power(h3.RHO, (-b) % 5))
    for x, word in enumerate((z, ZERO, h3.neg(z), ZERO)):
        field[N*x][3] = word
    return h3.freeze(field)


def prepare_seven():
    field = h3.blank(N, N)
    profile = (1, 0, -1, 0)
    j2 = h3.mul(h3.J, h3.J)
    for x in range(N):
        for y in range(N):
            site = N*x+y
            if (x+y) % 2:
                d = ONE if x % 2 == 0 else j2
                field[site][0], field[site][1] = d, h3.neg(d)
            field[site][2] = h3.add(scalar(-2*profile[x]),
                                       h3.scale(2*profile[y], h3.RHO))
            field[site][3] = h3.add(h3.scale(-2*profile[y], h3.RHO),
                                       scalar(2*profile[x]))
    return h3.freeze(field)


def tick(field, p, masks, expected, block_expected):
    check_accounts(field, masks, expected, block_expected)
    result = h3.audit_step(field, p, N, N)
    check_accounts(result['c'], masks, expected, block_expected)
    check_accounts(result['b'], masks, expected, block_expected)
    contacts = []
    for source, target, rail, dh, dq, admitted in result['flux']:
        changed = (field[source][rail] != result['c'][source][rail] or
                   field[target][rail] != result['c'][target][rail])
        contacts.append([rail, source, target, int(admitted), int(changed), dh, dq])
    contacts.sort(key=lambda row: tuple(row[:3]))
    record = [p, result['c'], result['b'], result['tags'], contacts]
    return result['b'], result['p'], record


def replay(field, duration, masks, expected, block_expected):
    start = field
    p = 0
    records = []
    for _ in range(duration):
        field, p, record = tick(field, p, masks, expected, block_expected)
        records.append(record)
    back, back_p = field, p
    for _ in range(duration):
        back, back_p = h3.inverse(back, back_p, N, N)
    assert (back, back_p) == (start, 0), 'complete macro inverse'
    return field, p, records


def physical_bonds():
    bonds = []
    for rail in range(4):
        for x in range(N):
            for y in range(N):
                source = N*x+y
                target = N*((x+1) % N)+y if rail == 3 else N*x+(y+1) % N
                bonds.append((rail, source, target))
    return tuple(sorted(bonds))


def summarize(name, records):
    totals = {key: [ZERO, 0] for key in physical_bonds()}
    counts = [0]*6
    for old_p, post_c, post_b, tags, contacts in records:
        assert old_p in (0, 1) and len(contacts) == 32 and len(tags) == 16
        for rail, source, target, admitted, changed, dh, dq in contacts:
            counts[0 if admitted else 1] += 1
            counts[2] += changed
            value = totals[(rail, source, target)]
            value[0] = h3.add(value[0], dh)
            value[1] += dq
            if name == 'SEVEN_SIX' and rail < 2:
                assert not admitted and not changed, 'matter contact refusal'
        for site, tag in enumerate(tags):
            counts[3+tag] += 1
            if name == 'SEVEN_SIX' and tag:
                x, y = divmod(site, N)
                assert (x+y) % 2 == 1, 'white B activity'
    expected_counts = {'NINE_FIVE_C0': [2800, 80, 230, 1440, 0, 0],
                       'NINE_FIVE_C1': [2750, 130, 230, 1440, 0, 0],
                       'SEVEN_SIX': [1040, 1648, 1040, 1040, 152, 152]}
    assert counts == expected_counts[name], ('event counts', name, counts)
    omega = h3.add(scalar(2), h3.PHI)
    currents = []
    for (rail, source, target), (dh, dq) in sorted(totals.items()):
        x, y = divmod(source, N)
        if name.startswith('NINE_FIVE'):
            factor = 45 if rail == 3 and y == 0 else 0
        elif rail < 2:
            factor = 0
        else:
            belongs_x = x % 2 == 0 if rail == 2 else y % 2 == 1
            factor = 6 if belongs_x else -7
        assert dh == h3.scale(factor, omega) and dq == 5*factor, (
            'integrated current', name, rail, source, target, dh, dq)
        currents.append([rail, source, target, dh, dq])
    if name == 'SEVEN_SIX':
        horizontal = sum(row[4] for row in currents
                         if row[0] == 3 and row[1]//N == N-1)
        vertical = sum(row[4] for row in currents
                       if row[0] == 2 and row[1] % N == N-1)
        assert (horizontal, vertical) == (-10, -10), 'full seam currents'
    divergence = [0]*16
    for rail, source, target, dh, dq in currents:
        divergence[source] -= dq
        divergence[target] += dq
    assert divergence == [0]*16, 'period current continuity'
    return counts, currents


def product_ready(name, orbit, masks, a, b):
    if name.startswith('NINE_FIVE'):
        return prepare_nine(int(name[-1]), a, b)
    field = h3.blank(N, N)
    for index, slots in zip((2*((-a) % 7), 2*b), masks):
        for site, rail in slots:
            field[site][rail] = orbit[index][site][rail]
    return h3.freeze(field)


def check_component_isolation(rows, traces, masks, m, n):
    # The complete ready products are covered. Two-step closure propagates
    # these literal post-C/post-B equalities to all subsequent native time.
    for which, slots in enumerate(masks):
        groups = {}
        for a in range(m):
            for b in range(n):
                key = a if which == 0 else b
                fields = [rows[(a, b)]]
                for record in traces[(a, b)][0][:2]:
                    fields.extend((record[1], record[2]))
                value = tuple(project(field, slots) for field in fields)
                if key in groups:
                    assert groups[key] == value, 'cross-block dependence'
                else:
                    groups[key] = value


def panel(name):
    m, n = (9, 5) if name.startswith('NINE_FIVE') else (7, 6)
    lengths, period = (2*n, 2*m), 2*m*n
    masks = (slot_mask(name, 'X'), slot_mask(name, 'Y'))
    assert not (set(masks[0]) & set(masks[1])), 'overlapping ownership'
    expected, block_expected = expected_accounts(name)
    initial = prepare_nine(int(name[-1])) if name.startswith('NINE_FIVE') else prepare_seven()
    field, p = initial, 0
    orbit, records = [initial], []
    for t in range(period):
        field, p, record = tick(field, p, masks, expected, block_expected)
        records.append(record)
        if t+1 < period:
            assert (field, p) != (initial, 0), 'early complete return'
        orbit.append(field)
    assert (field, p) == (initial, 0), 'predicted complete period'
    index = {(t % 2, field): t for t, field in enumerate(orbit[:-1])}
    assert len(index) == period, 'nonprimitive full orbit'
    counts, currents = summarize(name, records)

    ready_fields, ready, actions, first_returns = {}, [], [], []
    traces = {}
    for a in range(m):
        for b in range(n):
            ready_field = product_ready(name, orbit, masks, a, b)
            ready_fields[(a, b)] = ready_field
            assert (0, ready_field) in index, 'prepared product outside orbit'
            ready.append([a, b, index[(0, ready_field)]])
    assert len(set(ready_fields.values())) == m*n, 'noninjective product'
    assert set(ready_fields.values()) == set(orbit[0:period:2]), 'ready orbit equality'
    assert ready_fields[(0, 0)] == initial, 'ready origin'

    for a in range(m):
        for b in range(n):
            ready_field = ready_fields[(a, b)]
            output_a, p_a, trace_a = replay(ready_field, lengths[0], masks, expected, block_expected)
            output_b, p_b, trace_b = replay(ready_field, lengths[1], masks, expected, block_expected)
            assert p_a == p_b == 0, 'macro bit restoration'
            assert output_a == ready_fields[((a+1) % m, b)], 'A native action'
            assert output_b == ready_fields[(a, (b+1) % n)], 'B native action'
            assert project(output_a, masks[1]) == project(ready_field, masks[1]), 'A complementary reset'
            assert project(output_b, masks[0]) == project(ready_field, masks[0]), 'B complementary reset'
            assert project(output_a, masks[0]) != project(ready_field, masks[0]), 'A nontriviality'
            assert project(output_b, masks[1]) != project(ready_field, masks[1]), 'B nontriviality'
            short, long = sorted((trace_a, trace_b), key=len)
            assert short == long[:len(short)], 'common fine native prefix'
            first = []
            for slots in masks:
                before = project(ready_field, slots)
                returns = [t for t, row in enumerate(long, 1)
                           if t % 2 == 0 and project(row[2], slots) == before]
                assert returns, 'absent complementary return'
                first.append(returns[0])
            assert first == [2*m, 2*n], ('first block returns', name, a, b, first)
            first_returns.append([a, b]+first)
            actions.append([a, b, (a+1) % m, b, a, (b+1) % n])
            if name.startswith('NINE_FIVE'):
                two_target = ((a+2) % m, (b-1) % n)
            else:
                two_target = ((a-1) % m, (b+1) % n)
            assert trace_a[1][2] == ready_fields[two_target], 'two-tick closure'
            traces[(a, b)] = (trace_a, trace_b)

    check_component_isolation(ready_fields, traces, masks, m, n)
    for a in range(m):
        for b in range(n):
            ab = traces[(a, b)][0]+traces[((a+1) % m, b)][1]
            ba = traces[(a, b)][1]+traces[(a, (b+1) % n)][0]
            assert ab == ba and ab, 'whole fine commutation history'
            assert ready_fields[((a+1) % m, b)] != ready_fields[(a, (b+1) % n)], 'distinct macro corners'
            round_a, round_b = [], []
            for i in range(m):
                round_a += traces[((a+i) % m, b)][0]
            for i in range(n):
                round_b += traces[(a, (b+i) % n)][1]
            assert round_a == round_b and len(round_a) == period, 'equal full-round histories'
            assert round_a != [] and round_a[-1][2] == ready_fields[(a, b)], 'nonempty round control'
            t = index[(0, ready_fields[(a, b)])]
            assert round_a == records[t:]+records[:t], 'literal chronology refinement'
    return {'name': name, 'dimensions': [m, n], 'lengths': list(lengths),
            'period': period, 'initial': initial, 'accounts': expected,
            'ticks': records, 'ready': ready, 'actions': actions,
            'first_returns': first_returns, 'counts': counts,
            'currents': currents}


def run():
    panels = [panel(name) for name in ('NINE_FIVE_C0', 'NINE_FIVE_C1', 'SEVEN_SIX')]
    zero, one = panels[:2]
    differences = 0
    assert zero['currents'] == one['currents'], 'barrier-current control'
    for z, o in zip(zero['ticks'], one['ticks']):
        assert z[0] == o[0] and z[3] == o[3], 'barrier-bit/tag control'
        for field_z, field_o in zip(z[1:3], o[1:3]):
            for site in range(16):
                for rail in range(4):
                    want = ONE if (site, rail) == (3, 2) else ZERO
                    assert h3.sub(field_o[site][rail], field_z[site][rail]) == want, 'barrier whole-field control'
        for row_z, row_o in zip(z[4], o[4]):
            assert row_z[:3] == row_o[:3] and row_z[4:] == row_o[4:], 'barrier event/current control'
            differences += row_z[3] != row_o[3]
    assert differences == 50, ('barrier admission control', differences)
    return panels
