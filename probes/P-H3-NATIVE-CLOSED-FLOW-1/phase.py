# SPDX-License-Identifier: Apache-2.0
"""Prospective full native guarded phase cycles; all preparations explicit."""

import hashlib
import json

from core import (ZERO, ONE, RHO, J, INVJ, PHI, add, sub, neg, scale, mul,
                  power, half, blank, freeze, account, audit_step)


def field_from_gaps(nx, ny, dp, dm, fp, fm):
    field = blank(nx, ny)
    for x in range(nx):
        for y in range(ny):
            d, f = (dp, fp) if (x+y) % 2 == 0 else (dm, fm)
            field[x*ny+y] = [d, neg(d), f, neg(f)]
    return freeze(field)


def reduced(field, ny):
    return field[0][0], field[ny][0], field[0][2], field[ny][2]


def ready(field, ny):
    dp, dm, fp, fm = reduced(field, ny)
    return dp == dm == ONE and add(fp, fm) == scale(2, ONE)


def ready_field(nx, ny, k):
    mark = power(RHO, k % 5)
    return field_from_gaps(nx, ny, ONE, ONE, add(ONE, mark), sub(ONE, mark))


def active_field(nx, ny, e):
    mark = power(RHO, e % 5)
    dp = {0: ONE, 1: J, 2: INVJ, 3: INVJ, 4: J}[e]
    fp = {0: scale(2, ONE), 1: ONE, 2: neg(power((0, 1, 0, 0), 3)),
          3: neg(power((0, 1, 0, 0), 4)),
          4: power((0, 1, 0, 0), 3)}[e]
    return field_from_gaps(nx, ny, dp, ONE, fp, sub(ONE, mark))


def rotate_radiation(field, unit):
    return tuple((r0, r2, mul(unit, clk), mul(unit, corr))
                 for r0, r2, clk, corr in field)


def digest_states(states):
    digest = hashlib.sha256()
    for field, p in states:
        digest.update((json.dumps([field, p], separators=(',', ':'))+'\n').encode())
    return digest.hexdigest()


def selector_run(nx, ny, k):
    initial = ready_field(nx, ny, k)
    expected_account = (ZERO, ZERO, scale(6*nx*ny, ONE), 12*nx*ny)
    assert account(initial) == expected_account
    field, p = initial, 0
    states = [(field, p)]
    tags_positive, ready_times, marks = [], [0], [power(RHO, k)]
    all_tags, c_cuts = [], []
    q_currents = [0, 0]
    tag_for = {0: 0, 1: 1, 2: 2, 3: 2, 4: 1}
    def advance(expected_c, expected_b, expected_tag):
        nonlocal field, p
        data = audit_step(field, p, nx, ny)
        assert data['c'] == expected_c, ('selector post-C', nx, ny, k, len(states))
        assert data['b'] == expected_b, ('selector post-B', nx, ny, k, len(states))
        assert all(tag == (expected_tag if (s//ny+s % ny) % 2 == 0 else 0)
                   for s, tag in enumerate(data['tags']))
        assert account(data['b']) == expected_account
        for source, target, rail, dh, dq, admitted in data['flux']:
            x, y = divmod(source, ny)
            if rail == 3 and x == nx-1:
                q_currents[0] += dq
            if rail != 3 and y == ny-1:
                q_currents[1] += dq
        field, p = data['b'], data['p']
        tags_positive.append(data['tags'][0])
        all_tags.append(data['tags'])
        c_cuts.append(data['c'])
        states.append((field, p))
        dp, dm, fp, fm = reduced(field, ny)
        assert field == field_from_gaps(nx, ny, dp, dm, fp, fm)
        if ready(field, ny):
            r = sub(fp, dp)
            assert r == half(sub(fp, fm))
            ready_times.append(len(states)-1)
            marks.append(r)
    phase = k
    for _ in range(10):
        e = (phase+1) % 5
        advance(ready_field(nx, ny, e), active_field(nx, ny, e), tag_for[e])
        if e:
            assert not ready(field, ny)
            before = field
            recovery = audit_step(field, p, nx, ny)
            assert all(not record[5] for record in recovery['flux'])
            advance(before, ready_field(nx, ny, e), 3-tag_for[e])
        phase = e
    assert len(states) == 19
    assert states[-1] == states[0]
    assert len(set(states[:-1])) == 18
    assert all(states[n+9][0] == states[n][0] for n in range(10))
    assert all(states[n+9][1] == 1-states[n][1] for n in range(10))
    assert len({state[0] for state in states[:-1]}) == 9
    assert all(marks[n+1] == mul(RHO, marks[n]) for n in range(10))
    assert all(marks[n+3] == mul((0, 1, 0, 0), marks[n]) for n in range(8))
    assert all(reduced(f, ny)[1] != neg(ONE) for f, _ in states)
    assert not any(f == tuple(tuple(neg(v) for v in cell) for cell in initial)
                   for f, _ in states)
    assert q_currents == [0, 0]
    if k == 0:
        assert tags_positive[:9] == [1, 2, 2, 1, 2, 1, 1, 2, 0]
        assert ready_times == [0, 2, 4, 6, 8, 9, 11, 13, 15, 17, 18]
        assert states[3][0][0][2] == neg(power((0, 1, 0, 0), 3))
        assert states[7][0][0][2] == power((0, 1, 0, 0), 3)
        assert marks[3] == (0, 1, 0, 0)
    # A common unit phase of both radiation terms preserves every native tag.
    for rotation in range(5):
        unit = power(RHO, rotation)
        rotated, rp = rotate_radiation(initial, unit), 0
        for n in range(18):
            data = audit_step(rotated, rp, nx, ny)
            assert data['c'] == rotate_radiation(c_cuts[n], unit)
            assert data['b'] == rotate_radiation(states[n+1][0], unit)
            assert data['tags'] == all_tags[n]
            rotated, rp = data['b'], data['p']
        assert rotated == rotate_radiation(initial, unit) and rp == 0
    # Removing the supplied reference is an explicitly differently funded control.
    mark = power(RHO, k)
    empty_reference = field_from_gaps(nx, ny, ONE, ONE, mark, neg(mark))
    z, zp = empty_reference, 0
    assert account(z)[3] == 8*nx*ny
    for n in range(10):
        data = audit_step(z, zp, nx, ny)
        assert not any(data['tags'])
        predicted_mark = mul(power(RHO, n+1), mark)
        assert data['b'] == field_from_gaps(nx, ny, ONE, ONE, predicted_mark, neg(predicted_mark))
        z, zp = data['b'], data['p']
    assert (z, zp) == (empty_reference, 0)
    return {'geometry': [nx, ny], 'initial_phase': k, 'accounts': expected_account,
            'complete_period': 18, 'field_history_period': 9,
            'positive_tags': tags_positive, 'ready_times': ready_times,
            'ready_marks': marks, 'two_port_gaps': [reduced(f, ny) for f, _ in states],
            'full_state_sha256': digest_states(states),
            'integrated_cut_q': q_currents,
            'common_rotation_control': True, 'reference_removal_Q': 8*nx*ny}


def relative_run(nx, ny):
    initial = field_from_gaps(nx, ny, ONE, ONE, J, neg(J))
    field, p = initial, 0
    states = [(field, p)]
    expected_q = 10*nx*ny
    assert account(field)[3] == expected_q
    for n in range(1, 11):
        data = audit_step(field, p, nx, ny)
        prior_d = ONE if n % 2 else J
        post_c_f = mul(power(RHO, n), J if n % 2 else ONE)
        assert data['c'] == field_from_gaps(nx, ny, prior_d, prior_d, post_c_f, neg(post_c_f))
        assert all(dh == ZERO and dq == 0 for _, _, _, dh, dq, _ in data['flux'])
        d = J if n % 2 else ONE
        f = mul(power(RHO, n), ONE if n % 2 else J)
        expected = field_from_gaps(nx, ny, d, d, f, neg(f))
        assert data['b'] == expected
        assert all(tag == (1 if n % 2 else 2) for tag in data['tags'])
        field, p = data['b'], data['p']
        states.append((field, p))
    assert states[-1] == states[0] and len(set(states[:-1])) == 10
    read_at_eight = mul(INVJ, states[8][0][0][2])
    assert read_at_eight == (0, 1, 0, 0)
    return {'geometry': [nx, ny], 'accounts': account(initial), 'complete_period': 10,
            'zero_spatial_current': True, 'relative_phase_tick8': read_at_eight,
            'two_port_gaps': [reduced(f, ny) for f, _ in states],
            'full_state_sha256': digest_states(states)}


def audit():
    return {'selector': [selector_run(nx, ny, k) for nx, ny in ((2, 2), (4, 4))
                         for k in range(5)],
            'relative': [relative_run(nx, ny) for nx, ny in ((2, 2), (4, 4))],
            'scope': 'literal H3 L1; passive fixed ready reading; no Maxwell or deck action'}
