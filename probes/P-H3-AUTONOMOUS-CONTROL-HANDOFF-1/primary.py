# SPDX-License-Identifier: Apache-2.0
"""Exact four-coefficient panel for the declared H3 handoff carrier."""

from hashlib import sha256
from itertools import product
import json

import core as h3


Z, I, J, R = h3.ZERO, h3.ONE, h3.J, h3.RHO
W = h3.sub(I, R)
U = tuple(h3.power(h3.j, i) for i in range(5))
P = tuple(h3.power(R, i) for i in range(5))
TH = h3.THETA
column_h = h3.add(h3.scale(4, I), h3.scale(2, TH))
total_account = (Z, h3.scale(2, J), h3.scale(2, column_h), 28)
stages = ((1, 0, 0), (2, 1, 1), (3, 1, 1),
          (4, 2, 2), (0, 2, 2), (0, 3, 2))
blocks = ((34, 14, 11, 24, 0, 0), (23, 25, 4, 22, 1, 1))


def digest(data):
    raw = json.dumps(data, sort_keys=True, separators=(',', ':'), ensure_ascii=True)
    return sha256(raw.encode('ascii')).hexdigest()


def arrange(e, a, b, busy=False):
    c = h3.mul(J, P[e])
    empty = (Z, Z, Z, Z)
    last = (b, h3.neg(b), J, h3.neg(c))
    if busy:
        assert e == 0
        jb = h3.mul(J, b)
        last = (jb, h3.neg(jb), I, h3.neg(I))
    return ((h3.neg(a), a, Z, Z), (a, h3.neg(a), J, c), empty, empty,
            (h3.neg(b), b, Z, Z), last, empty, empty)


def prepared(key):
    b, k, l = key
    return b, arrange(1+3*b, U[k], U[l])


def predicted(key, tick, native, post_c=False):
    b, k, l = key
    p = (tick+b) % 2
    if native:
        m, r = divmod(tick+3*b, 6)
        e, x, y = stages[r]
        x += 3*m-2*b
        y += 2*m-2*b
        busy = r == (5 if post_c else 4)
    else:
        e = (1+3*b+tick) % 5
        x = y = (tick+1-b)//2
        busy = False
    return p, arrange(e, h3.mul(U[k], P[x % 5]), h3.mul(U[l], P[y % 5]), busy)


def reader(state, roster):
    if state not in roster:
        return None
    p, field = state
    control = h3.mul(J, P[1+3*p])
    assert (field[1][3], field[5][3]) == (control, h3.neg(control))
    return p, U.index(field[1][0]), U.index(field[5][0])


def audit_cut(field):
    assert len(field) == 8 and all(len(c) == 4 for c in field)
    assert all(len(w) == 4 and all(type(t) is int for t in w)
               for c in field for w in c)
    assert h3.account(field) == total_account
    for start in (0, 4):
        m, _, h, q = h3.account(field[start:start+4])
        assert (m, h, q) == (Z, column_h, 14)


def guard(cell):
    matter = h3.sub(cell[0], cell[1])
    rad = h3.sub(cell[2], cell[3])
    if not (h3.even(matter) and h3.even(rad)):
        return 0
    d, f = h3.half(matter), h3.half(rad)
    if d != Z and h3.h(f) == h3.mul(TH, h3.h(d)):
        return 1
    if f != Z and h3.h(d) == h3.mul(TH, h3.h(f)):
        return 2
    return 0


def inspect_pair(a, b, u, v, admitted):
    assert admitted == h3.even(h3.sub(a, b))
    assert h3.pair(u, v, True) == (a, b, admitted)
    assert h3.add(a, b) == h3.add(u, v)
    assert h3.add(h3.h(a), h3.h(b)) == h3.add(h3.h(u), h3.h(v))
    dc = h3.sub(v, b)
    dh = h3.sub(h3.h(v), h3.h(b))
    dq = h3.q(v)-h3.q(b)
    assert h3.sub(a, u) == dc and sum(dc) % 5 == 0
    assert h3.sub(h3.h(a), h3.h(u)) == dh and h3.q(a)-h3.q(u) == dq
    return dc, dh, dq


def inspect_tick(state, native, expected_tag):
    p, before = state
    if native:
        result = h3.audit_step(before, p, 2, 4)
        after_c, after_b = result['c'], result['b']
        tags, flux = result['tags'], result['flux']
        assert tags == tuple(expected_tag if site == 5 else 0 for site in range(8))
        for c, b, tag in zip(after_c, after_b, tags):
            assert guard(c) == tag and h3.account((c,)) == h3.account((b,))
            assert h3.collision(b) == (c, 3-tag if tag else 0)
        after = after_b
    else:
        after_c, flux = h3.transport(before, p, 2, 4)
        after_b = tags = None
        after = after_c
    assert h3.transport(after_c, p, 2, 4, True)[0] == before
    contacts = []
    for s, t, rail, dh, dq, admitted in flux:
        a, b = before[s][rail], before[t][rail]
        u, v = after_c[s][rail], after_c[t][rail]
        dc, checked_h, checked_q = inspect_pair(a, b, u, v, admitted)
        assert (dh, dq) == (checked_h, checked_q) == (Z, 0)
        contacts.append((rail, s, t, int(admitted), int(a != u), dc, dh, dq))
    assert len(contacts) == 16
    audit_cut(after_c)
    audit_cut(after)
    return (1-p, after), (p, after_c, after_b, tags, sorted(contacts))


def ready_step(key):
    b, k, l = key
    return 1-b, (k+(2 if b else 4)) % 5, (l+(0 if b else 4)) % 5


def currents(history):
    flow = [[Z, Z, 0] for _ in range(32)]
    for record in history:
        for rail, s, _, _, _, dc, dh, dq in record[4]:
            row = flow[8*rail+s]
            row[:] = h3.add(row[0], dc), h3.add(row[1], dh), row[2]+dq
    return flow


def census(history, native):
    counts = [0]*(6 if native else 3)
    for record in history:
        for _, _, _, admitted, changed, *_ in record[4]:
            counts[1-admitted] += 1
            counts[2] += changed
        if native:
            for tag in record[3]:
                counts[3+tag] += 1
    return counts


def trajectory(key, roster, native):
    b, k, l = key
    state = prepared(key)
    states, history, hits = [state], [], []
    audit_cut(state[1])
    assert sum(w != Z for c in state[1] for w in c) == 12
    assert reader(state, roster) == key
    period = 30 if native else 10
    for n in range(1, period+1):
        r = (n+3*b) % 6
        tag = {4: 1, 5: 2}.get(r, 0)
        state, record = inspect_tick(state, native, tag)
        assert state == predicted(key, n, native), (key, n, 'full')
        assert record[1] == predicted(key, n, native, True)[1], (key, n, 'C')
        states.append(state)
        history.append(record)
        read = reader(state, roster)
        if read is not None:
            hits.append((n, *read))
    assert states.index(states[0], 1) == period
    flow = currents(history)
    for i, row in enumerate(flow):
        word = h3.scale(-5, W) if native and i in (25, 29) else Z
        assert row == [word, Z, 0]
    entry = dict(key=key, account=h3.account(states[0][1]), states=states,
                 history=history, history_sha256=digest(history),
                 counts=census(history, native), ready_hits=hits,
                 least_period=period, currents=flow)
    if native:
        expect = key
        expected_hits = []
        for n in range(3, 31, 3):
            expect = ready_step(expect)
            expected_hits.append((n, *expect))
        assert hits == expected_hits
        counts = [census(history[i:i+3], True) for i in range(0, 30, 3)]
        assert all(tuple(c) == blocks[(b+i) % 2] for i, c in enumerate(counts))
        assert entry['counts'] == [285, 195, 75, 230, 5, 5]
        for offset in range(25):
            lap = currents(history[offset:offset+6])
            assert (lap[25][0], lap[29][0]) == (h3.neg(W),)*2
        laps = [currents(history[i:i+6]) for i in range(0, 30, 6)]
        entry.update(output_key=reader(states[3], roster), block_counts=counts,
                     corr_laps=[(lap[25][0], lap[29][0]) for lap in laps])
    else:
        first = (7, 0, (k+1) % 5, (l+1) % 5) if b else (3, *ready_step(key))
        assert hits == [first, (10, *key)]
        assert reader(states[3], roster) == (None if b else ready_step(key))
        entry['first_ready'] = hits[0]
    return entry


def covariance(base, run):
    _, k, l = run['key']

    def compare(field, other):
        for i, (c, d) in enumerate(zip(field, other)):
            factor = U[k if i < 4 else l]
            assert d == (h3.mul(c[0], factor), h3.mul(c[1], factor), c[2], c[3])
    for (p, field), (q, other) in zip(base['states'], run['states']):
        assert p == q
        compare(field, other)
    for a, b in zip(base['history'], run['history']):
        compare(a[1], b[1])
        assert a[3] == b[3]


def causal(runs, k, l):
    akey, bkey = (1, k, l), (0, (k-1) % 5, (l+1) % 5)
    origins = ((akey, 0), (bkey, 5))
    source, first, second = [], [], []
    for key, n in origins:
        run = runs[key]
        source.append(run['states'][n])
        first.append(run['history'][n])
        second.append(run['history'][n+1])
    (p, left), (q, right) = source
    assert p == q == 1
    diffs = [(i, s) for i in range(8) for s in range(4) if left[i][s] != right[i][s]]
    assert diffs == [(1, 3), (5, 3)]
    controls = [(p, *field[1][2:], *field[5][2:]) for p, field in source]
    tail = h3.mul(J, P[4])
    assert controls == [(1, J, tail, J, h3.neg(tail)), (1, J, J, J, h3.neg(J))]
    receivers = [first[0][2][i] for i in (0, 4)]
    assert receivers == [first[1][2][i] for i in (0, 4)]
    assert receivers == [(h3.neg(d), d, Z, Z) for d in (U[k], U[l])]
    tags = [record[3] for record in first]
    assert tags == [tuple(int(i == 5) for i in range(8)), (0,)*8]
    opposite = [record[2][5] for record in first]
    d, jd = U[l], h3.mul(J, U[l])
    assert opposite == [(jd, h3.neg(jd), I, h3.neg(I)), (d, h3.neg(d), J, h3.neg(h3.mul(J, R)))]
    accounts = [h3.account((cell,)) for cell in opposite]
    H = h3.add(h3.scale(2, I), h3.scale(2, TH))
    assert accounts == [(Z, Z, H, 10), (Z, h3.mul(J, W), H, 10)]
    decisions = []
    for record in second:
        columns = []
        for s in (0, 4):
            flags = [c[3] for c in record[4] if c[0] in (0, 1) and c[1:3] == (s, s+1)]
            assert len(flags) == 2 and flags[0] == flags[1]
            columns.append(flags[0])
        decisions.append(columns)
    assert decisions == [[1, 0], [1, 1]]
    after = [[record[1][s][0] for s in (0, 4)] for record in second]
    x = h3.neg(h3.mul(R, U[k]))
    assert after == [[x, h3.neg(d)], [x, h3.neg(h3.mul(R, d))]]
    return dict(phases=(k, l), origins=origins, input_difference_slots=diffs,
                initial_controls=controls, receivers_before_second=receivers,
                first_tags=tags, opposite_cells=opposite, opposite_accounts=accounts,
                second_material_admitted=decisions, after_second_receiver_r0=after)


def alphabet():
    words = {Z}
    for size, phase in product((h3.INVJ, I, J), U):
        a = h3.mul(size, phase)
        words.update((a, h3.neg(a)))
    members = sorted(words)
    residues = [sum((v % 2) << i for i, v in enumerate(a)) for a in members]
    assert len(members) == 31 and residues.count(0) == 1
    assert all(residues.count(i) == 2 for i in range(1, 16))
    rows = []
    counts = [0]*4
    for a, b in product(members, repeat=2):
        u, v, allowed = h3.pair(a, b)
        dc, dh, dq = inspect_pair(a, b, u, v, allowed)
        assert allowed == (a == b or a == h3.neg(b)) and (dh, dq) == (Z, 0)
        changed = u != a
        assert changed == (a != Z and a == h3.neg(b))
        rows.append((a, b, u, v, int(allowed), int(changed), h3.neg(dc), h3.neg(dh), -dq))
        counts[int(not allowed)] += 1
        counts[2] += int(a == b)
        counts[3] += int(changed)
    assert counts == [61, 900, 31, 30]
    two = h3.scale(2, I)
    low = (Z, h3.sub(two, R), h3.sub(h3.scale(11, I), h3.PHI), 21)
    high = (Z, h3.sub(h3.scale(3, I), h3.scale(2, R)), h3.scale(13, I), 26)
    for d, (r, account) in product(U, ((Z, low), (W, high))):
        assert h3.account(((h3.neg(d), d, r, Z), (d, h3.neg(d), two, h3.neg(J)),
                           (Z, Z, Z, Z), (Z, Z, I, Z))) == account
    gain = (h3.sub(high[1], low[1]), h3.sub(high[2], low[2]), high[3]-low[3])
    assert gain == (W, h3.add(two, h3.PHI), 5)
    u, v, admitted = h3.pair(Z, two)
    assert admitted and (u, v) == (W, J)
    dc, dh, dq = inspect_pair(Z, two, u, v, admitted)
    assert (h3.neg(dc), h3.neg(dh), -dq) == gain and two not in words
    return dict(members=members, residue_codes=residues, census=counts,
                pairs_sha256=digest(rows), old_low=low, old_high=high, required_gain=gain,
                feasible=dict(input=(Z, two), output=(u, v), left_gain=gain,
                              input_membership=(Z in words, two in words)))


def run():
    keys = list(product(range(2), range(5), range(5)))
    roster = {prepared(key) for key in keys}
    assert len(roster) == 50
    native = {key: trajectory(key, roster, True) for key in keys}
    for key in keys:
        covariance(native[(key[0], 0, 0)], native[key])
    return dict(native=list(native.values()), no_b=[trajectory(key, roster, False) for key in keys],
                causality=[causal(native, k, l) for k, l in product(range(5), repeat=2)],
                alphabet=alphabet())
