# SPDX-License-Identifier: Apache-2.0
"""Complete finite native traces and declared bounded-return outcomes."""

import hashlib
import json

from core import (ZERO, add, account, audit_step, freeze, inverse, scatter, transport)


def packet(value):
    return (json.dumps(value, separators=(',', ':'))+'\n').encode('ascii')


def run_case(case):
    nx, ny = case['nx'], case['ny']
    field, p = case['field'], case['p']
    initial, initial_p = field, p
    initial_account = account(field)
    digest = hashlib.sha256()
    digest.update(packet(['INITIAL', 0, p, field]))
    counts = [0, 0, 0]
    horizontal_q, vertical_q = [0]*nx, [0]*ny
    horizontal_h, vertical_h = [ZERO]*nx, [ZERO]*ny
    admitted_count = changed_count = 0
    returned = None
    for tick in range(1, case['max_ticks']+1):
        data = audit_step(field, p, nx, ny)
        if case['key'].startswith('coupled_') and tick <= 2:
            expected_tag = 1 if '_INVJ_' in case['key'] else 2
            occupied_parity = 0 if case['key'].endswith('_FORWARD') else 1
            expected = tuple(expected_tag if tick == 2 and y == 0 and x % 2 == occupied_parity
                             else 0 for x in range(nx) for y in range(ny))
            assert data['tags'] == expected, ('coupled initial branches', case['key'], tick)
        digest.update(packet(['C', tick, p, data['c']]))
        digest.update(packet(['B', tick, data['p'], data['b']]))
        for tag in data['tags']:
            counts[tag] += 1
        for source, target, rail, dh, dq, admitted in data['flux']:
            x, y = divmod(source, ny)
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
    assert account(field) == initial_account
    return {'nx': nx, 'ny': ny, 'initial_bit': initial_p,
            'max_ticks': case['max_ticks'], 'initial_account': initial_account,
            'executed_ticks': tick, 'return_tick': returned,
            'trajectory_sha256': digest.hexdigest(),
            'endpoint_sha256': hashlib.sha256(packet([field, p])).hexdigest(),
            'branch_counts': counts, 'horizontal_q_cuts': horizontal_q,
            'vertical_q_cuts': vertical_q, 'horizontal_h_cuts': horizontal_h,
            'vertical_h_cuts': vertical_h, 'admitted_C_pairs': admitted_count,
            'changed_C_pairs': changed_count}


def coupled_controls(case):
    """Two named counterfactual laws; neither is an accepted native trajectory."""
    nx, ny = case['nx'], case['ny']
    initial, p0 = case['field'], case['p']
    outputs = {}
    for label, horizon in (('NO_B', 10), ('NO_C', 2)):
        field, p = initial, p0
        account0 = account(field)
        states = [(field, p)]
        horizontal_q = [0]*nx
        for _ in range(horizon):
            if label == 'NO_B':
                out, flux = transport(field, p, nx, ny)
                for source, target, rail, dh, dq, admitted in flux:
                    if rail == 3:
                        horizontal_q[source//ny] += dq
            else:
                out, _ = scatter(field)
            field, p = out, 1-p
            assert account(field) == account0
            states.append((field, p))
        assert states[-1] == states[0] and len(set(states[:-1])) == horizon
        outputs[label] = {'complete_period': horizon, 'horizontal_q_cuts': horizontal_q}
    return outputs


def audit(cases):
    certificates = {}
    coupling = {}
    for case in cases:
        key = case['key']
        cert = run_case(case)
        certificates[key] = cert
        if key.startswith('coupled_'):
            assert cert['initial_account'][3] == 64
            coupling[key] = {
                'outcome': 'CLOSED' if cert['return_tick'] is not None else 'BOUNDED_NO_RETURN',
                'coupled_nonzero_circulation': bool(cert['return_tick'] is not None
                    and cert['horizontal_q_cuts'][-1] != 0
                    and cert['branch_counts'][1] and cert['branch_counts'][2]),
                'counterfactual_controls': coupled_controls(case)}
    return certificates, coupling
