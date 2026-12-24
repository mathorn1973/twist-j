#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NON-CANONICAL #2145: one frozen common original-start radiation drain.

No scientific run is permitted before the coordinator releases the joint pin.
Compound encoding: (field, matching_bit, source_material_reserve,
                    outgoing_initial_radiation, ordered_donor_reserves).
Every component is an ordered tuple. Reserves are inert under native ticks.
"""
from collections import Counter, defaultdict
from copy import deepcopy
from functools import lru_cache
from itertools import product
from pathlib import Path
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
PINS = {
    'PREREG.md': '74095619f7e2a4872c782820e04c2f372a5ba540f77d8ea4945b956ddbf35f38',
    'REPORTING.md': 'ac04c54abaf0206b9e36db77d2cae4ce4c170b6e0fe35d49bd69f0145ee00192',
    'model.py': '7b2f12553efe075e97a3814e68b6402690d1f66c389e1a6c45694aeccd91365d',
}


def require(condition, message):
    if not condition:
        raise RuntimeError('STOP: ' + message)


for pinned_path, pinned_sha in PINS.items():
    require(hashlib.sha256((HERE / pinned_path).read_bytes()).hexdigest() == pinned_sha,
            'scientific input custody: ' + pinned_path)

import model as M

H = M.H
Z, O, J, JI, ETA, R = M.Z, M.O, M.J, M.JI, M.ETA, M.R
add, sub, mul, sc, neg = M.add, M.sub, M.mul, M.sc, M.neg
F_A, F_B = (3, 2, 1, 1), (-3, -5, -4, 0)
DSTAR, D0 = mul(J, F_B), mul(JI, ETA)
ALL25 = tuple(product(range(5), repeat=2))
ALL50 = tuple(product(range(5), range(5), range(2)))
MAT = tuple(i for i in range(192) if i % 4 < 2)
BANK = tuple(M.ix(4, y, r) for y, r in product(range(6), (0, 1)))
ARCH = tuple(M.ix(x, y, r) for x, y, r in product((5, 7), range(6), (0, 1)))
SOURCE_ALL = tuple(M.ix(0, y, r) for y, r in product(range(6), (0, 1)))
SOURCE_SWAP = tuple(M.ix(0, y, r) for y, r in product(range(0, 6, 2), (0, 1)))
COUNTS = Counter()


def emit(name, value):
    print(name, json.dumps(value, separators=(',', ':'), ensure_ascii=True,
                           sort_keys=True), flush=True)


@lru_cache(maxsize=1024)
def account(field):
    return M.account(field)


@lru_cache(maxsize=4096)
def checked_step(field, bit):
    # Cache equality includes all 192 slots and the matching bit, never a reader.
    return M.advance(field, bit + 1, account(field))


def advance(field, tick):
    COUNTS['logical_tick_requests'] += 1
    return checked_step(field, (tick - 1) % 2)


def state(field, source, radiation, donors=()):
    return (field, tuple(source), tuple(radiation), tuple(tuple(d) for d in donors))


def with_field(st, field):
    return state(field, st[1], st[2], st[3])


def total(st):
    return M.total_account(st[0], st[1] + sum(st[3], ()), st[2])


def compound(st, bit):
    return (st[0], bit, st[1], st[2], st[3])


def stock_account(material=(), radiation=()):
    return M.total_account((), tuple(material), tuple(radiation))


def audit_final(st, expected):
    require(total(st) == expected, 'complete compound account at executed final cut')
    COUNTS['compound_final_checks'] += 1


def swap(field, indices, incoming):
    require(len(indices) == len(incoming) and len(set(indices)) == len(indices),
            'ordered whole-slot swap shape')
    outgoing = tuple(field[i] for i in indices)
    out = list(field)
    for i, z in zip(indices, incoming):
        out[i] = z
    out = tuple(out)
    reverse = list(out)
    for i, z in zip(indices, outgoing):
        reverse[i] = z
    require(tuple(reverse) == field and tuple(out[i] for i in indices) == tuple(incoming),
            'two-sided whole-slot swap inverse')
    COUNTS['boundary_swap_inverses'] += 1
    return out, outgoing


def context(key, tick, stage, phase='second'):
    return dict(input=list(key), phase=phase, stage=stage,
                tick=tick, absolute_tick=tick if phase == 'first' else 114 + tick)


def coordinate(i):
    x, rem = divmod(i, 24)
    y, rail = divmod(rem, 4)
    return (x, y, rail)


def difference(actual, expected, clause, ctx, indices=None, port=None):
    if indices is None:
        if actual == expected:
            return None
        return dict(ctx, clause=clause, expected=expected, actual=actual,
                    **({} if port is None else {'coordinate': port}))
    for i in indices:
        if actual[i] != expected[i]:
            return dict(ctx, clause=clause, raw_index=i, coordinate=coordinate(i),
                        expected=expected[i], actual=actual[i])
    return None


def retain_first(losses, name, witness):
    if witness is not None and losses.get(name) is None:
        losses[name] = witness


def reference(data, key):
    return data['second'][int(key[0] == 1), key[1]]


def original_failure(mid, full, events, ref, key, tick, phase):
    # REPORTING.md: post-C material, full material, then completed B events.
    absolute = tick if phase == 'first' else 114 + tick
    COUNTS['original_matching_bit_comparisons'] += 1
    require((tick - 1) % 2 == (absolute - 1) % 2,
            'candidate and absolute reference matching bits')
    for stage, field, expected in (('post-C', mid, ref[1][tick]),
                                   ('full', full, ref[0][tick])):
        failed = difference(field, expected, 'original_material',
                            context(key, tick, stage, phase), MAT)
        if failed:
            return failed
    return difference(events, ref[2][tick], 'original_B_events',
                      context(key, tick, 'full', phase))


def memory_failure(field, expected, key, tick, stage):
    ctx = context(key, tick, stage)
    return (difference(field, expected, 'bank_reference', ctx, BANK)
            or difference(field, expected, 'archive_reference', ctx, ARCH))


def waiting_manifest():
    return {M.ix(3, 3, 3): neg(F_A), M.ix(4, 3, 2): F_A,
            M.ix(4, 3, 3): neg(F_A), M.ix(4, 4, 2): F_A}


def parameters():
    tag, m, k, v = 1, 1, 0, O
    w = mul(mul(ETA, ETA), v)
    b = sub(neg(DSTAR), sc(8, v))
    K = J
    ft = mul(K, D0)
    g = add(add(b, sc(2, w)), sc(2, ft))
    cplus = add(add(b, sc(2, w)), ft)
    rplus = sub(cplus, D0)
    u = O
    drain = add(rplus, sc(2, u))
    return dict(tag=tag, m=m, k=k, v=v, w=w, b=b, K=K, ft=ft, g=g,
                cplus=cplus, rplus=rplus, u=u, D=drain)


def manifest(par):
    values = waiting_manifest()
    values[M.ix(6, 3, 2)] = par['g']
    for x in (5, 6):
        values[M.ix(x, 3, 3)] = par['b']
    for x in (0, 7):
        values[M.ix(x, 3, 3)] = par['D']
    require(len(values) == 9, 'frozen nine-slot support size')
    return tuple(sorted(values.items()))


def local_pretest(par):
    negative = (D0, neg(D0), par['g'], par['b'])
    positive = (D0, neg(D0), par['g'], add(par['b'], sc(2, par['w'])))
    nout, ntag = H.collision(negative)
    pout, ptag = H.collision(positive)
    for before, after in ((negative, nout), (positive, pout)):
        back, _ = H.collision(after)
        require(back == before, 'local discriminator B inverse')
        require(M.account(before) == M.account(after), 'local discriminator full account')
        COUNTS['local_B_account_inverse_checks'] += 1
    center = add(add(par['b'], sc(2, par['w'])), par['ft'])
    expected_positive = (par['ft'], neg(par['ft']), add(center, D0), sub(center, D0))
    clauses = (
        ('negative_tag', ntag, 0), ('negative_cell', nout, negative),
        ('positive_tag', ptag, par['tag']),
        ('positive_cell', pout, expected_positive),
        ('positive_radiation_difference', sub(pout[2], pout[3]), sc(2, D0)),
    )
    failures = [dict(clause=n, actual=a, expected=e) for n, a, e in clauses if a != e]
    return dict(parameters=par, fminus=add(par['ft'], par['w']),
                negative=dict(before=negative, after=nout, tag=ntag),
                positive=dict(before=positive, after=pout, tag=ptag),
                failures=failures, passes=not failures)


def conditional_drain_audit(par):
    """Exact identities under supplied pair/CLK hypotheses, not a trajectory."""
    rows = []
    for a in (0, 1):
        before = (par['rplus'] if a else par['b'], par['D'])
        after = H.transport_pair(*before, False)
        require(H.transport_pair(*after, True) == before,
                'conditional horizontal C inverse')
        pair_before = stock_account(radiation=before)
        pair_after = stock_account(radiation=after)
        require(pair_before == pair_after, 'conditional C radiation pair account')
        material = par['ft'] if a else D0
        clk = add(par['cplus'], D0) if a else par['g']
        cell_before = (material, neg(material), clk, after[0])
        cell_after, tag = H.collision(cell_before)
        require(H.collision(cell_after)[0] == cell_before,
                'conditional post-drain B inverse')
        require(M.account(cell_before) == M.account(cell_after),
                'conditional post-drain B account')
        rows.append(dict(a=a, before=before, after=after,
                         difference=sub(*before), admitted=H.even(sub(*before)),
                         pair_account_before=pair_before, pair_account_after=pair_after,
                         cell_before=cell_before, cell_after=cell_after, B_tag=tag))
    clauses = (
        ('absolute225_bit', (225 - 1) % 2, 0),
        ('positive_difference', sub(par['rplus'], par['D']), sc(-2, O)),
        ('positive_CORR_after_C', rows[1]['after'][0], add(par['rplus'], ETA)),
        ('negative_pair_refused', rows[0]['after'], rows[0]['before']),
        ('negative_difference_parity', tuple(z % 2 for z in sub(par['D'], par['b'])),
         tuple(z % 2 for z in sub(par['ft'], D0))),
        ('negative_difference_odd', H.even(sub(par['D'], par['b'])), False),
        ('positive_radiation_difference', sub(rows[1]['cell_before'][2], rows[1]['cell_before'][3]),
         sub(sc(2, D0), ETA)),
        ('positive_radiation_odd', H.even(sub(sc(2, D0), ETA)), False),
        ('negative_B_idle', rows[0]['B_tag'], 0),
        ('positive_B_idle', rows[1]['B_tag'], 0),
        ('negative_cell_unchanged', rows[0]['cell_after'], rows[0]['cell_before']),
        ('positive_cell_unchanged', rows[1]['cell_after'], rows[1]['cell_before']),
    )
    checks = [dict(clause=name, actual=actual, expected=expected, passes=actual == expected)
              for name, actual, expected in clauses]
    return dict(passes=all(row['passes'] for row in checks), identities=checks, contacts=rows,
                scope='conditional pair and unchanged-CLK identity audit; no full-field survival claim')


class DrainMotion:
    """First movement of the two supplied D slots at actual executed cuts."""

    def __init__(self, keys, drain):
        self.drain = drain
        self.records = {key: dict(input=key, source_identity=key[:2],
                                 inherited_through_relative=None,
                                 inherited_checked_cuts=0, own_checked_cuts=0,
                                 first_motion={'CORR0': None, 'CORR7': None},
                                 last_checked_cut=None) for key in keys}

    def observe(self, key, field, tick, stage, phase):
        rec = self.records[key]
        ctx = context(key, tick, stage, phase)
        ctx['relative_tick'] = ctx['absolute_tick'] - 114
        ctx['source_identity'] = key[:2]
        rec['last_checked_cut'] = ctx
        rec['own_checked_cuts'] += 1
        for name, x in (('CORR0', 0), ('CORR7', 7)):
            i = M.ix(x, 3, 3)
            if rec['first_motion'][name] is None and field[i] != self.drain:
                rec['first_motion'][name] = dict(ctx, raw_index=i, coordinate=coordinate(i),
                                               expected=self.drain, actual=field[i], inherited=False)

    def snapshot(self):
        return deepcopy(self)

    def fork_controls(self):
        result = DrainMotion(ALL50, self.drain)
        for key in ALL50:
            inherited = deepcopy(self.records[key[:2]])
            require(inherited['last_checked_cut']['absolute_tick'] == 221,
                    'control motion inherits exactly actual full107')
            require(inherited['last_checked_cut']['stage'] == 'full',
                    'control motion inherits completed full107')
            inherited['input'] = key
            inherited['source_identity'] = key[:2]
            inherited['inherited_through_relative'] = 107
            inherited['inherited_checked_cuts'] = inherited['own_checked_cuts']
            inherited['own_checked_cuts'] = 0
            inherited['last_checked_cut']['input'] = list(key)
            for witness in inherited['first_motion'].values():
                if witness is not None:
                    witness['input'] = list(key)
                    witness['inherited'] = True
            result.records[key] = inherited
        return result

    def report(self):
        return dict(D=self.drain,
                    interpretation='null first motion means none through last_checked_cut only',
                    histories=[self.records[key] for key in sorted(self.records)])


def prepare_family(data, supplied):
    indices = tuple(i for i, _ in supplied)
    incoming = tuple(z for _, z in supplied)
    states, baseline = {}, {}
    for key in ALL25:
        p, q = key
        original, source = data['starts'][p], M.source_reserve(q)
        full, outgoing = swap(original, indices, incoming)
        st = state(full, source, outgoing)
        expected = M.total_account(original, source, incoming)
        require(total(st) == expected, 'initial full compound radiation swap')
        require(all(full[i] == original[i] for i in MAT), 'radiation-only preparation')
        states[key], baseline[key] = st, expected
        COUNTS['initial_compound_swaps'] += 1
    require(len(set(baseline.values())) == 1, 'one common complete initial account')
    return states, baseline


def source_exchange(st, p, q):
    require(st[1] == M.source_reserve(q), 'prescribed incoming source retained until exchange')
    before = total(st)
    field, outgoing = swap(st[0], SOURCE_SWAP, st[1])
    out = state(field, outgoing, st[2], st[3])
    require(total(out) == before, 'complete source exchange account')
    COUNTS['actual_source_swaps'] += 1
    return out


def family_summary(states, bit):
    keys = sorted(states)
    fields = [states[k][0] for k in keys]
    compounds = [compound(states[k], bit) for k in keys]
    grouped = defaultdict(list)
    for k in keys:
        grouped[account(states[k][0])].append(k)
    return dict(inputs=keys, cases=len(keys), distinct_fields=len(set(fields)),
                distinct_compounds=len(set(compounds)),
                ordered_field_sha256=M.digest(fields),
                ordered_compound_sha256=M.digest(compounds),
                active_account_classes=[dict(account=a, inputs=ks) for a, ks in sorted(grouped.items())])


def add_events(groups, phase, tick, key, events, columns=None):
    for event in events:
        if columns is None or event[0] in columns:
            groups[(phase, tick, event)].append(key)


def event_report(groups):
    return [dict(phase=phase, tick=t, absolute_tick=t if phase == 'first' else 114 + t,
                 event=event, inputs=keys, count=len(keys))
            for (phase, t, event), keys in sorted(groups.items())]


def screen(data, prepared, baseline, motion, early=True, collect_events=True):
    first, at107 = {}, {}
    losses = dict(original_work=None, source_boundary=None, bank_archive=None)
    first_ticks, second_ticks = [], []
    swaps = 0
    first_failure = None
    events_seen = defaultdict(list)

    def remember(name, witness):
        nonlocal first_failure
        retain_first(losses, name, witness)
        if witness is not None and first_failure is None:
            first_failure = witness

    def finish():
        first_done = len(first_ticks) == 5 and all(t == 114 for _, t in first_ticks)
        original_done = first_done and len(second_ticks) == 25 and all(t >= 89 for _, t in second_ticks)
        memory_done = len(second_ticks) == 25 and all(t == 107 for _, t in second_ticks)
        gates = {}
        for name, done, started in (('original_work', original_done, bool(first_ticks)),
                                    ('source_boundary', swaps == 25, swaps > 0),
                                    ('bank_archive', memory_done, bool(second_ticks))):
            gates[name] = ('FAIL' if losses[name] is not None else 'PASS' if done
                           else 'INCOMPLETE' if started else 'NOT_RUN')
        passed = all(v == 'PASS' for v in gates.values())
        report = dict(passes=passed, gates=gates, first_failure=first_failure,
                      component_first_failures=losses,
                      coverage=dict(first_inputs_last_full_tick=first_ticks,
                                    second_inputs_last_full_tick=second_ticks,
                                    source_swaps=swaps),
                      first_witness_order='input-first; post-C material, full material, B tuple')
        if at107:
            report['full107'] = family_summary(at107, 1)
        if collect_events:
            report['prefix_receiver_archive_B'] = event_report(events_seen)
        return report, at107

    for p in range(5):
        require(all(prepared[p, q][0] == prepared[p, 0][0] for q in range(5)),
                'first-prefix sharing requires literal full field and common bit zero')
        field = prepared[p, 0][0]
        for tick in range(1, 115):
            mid, field, events = advance(field, tick)
            for q in range(5):
                motion.observe((p, q), mid, tick, 'post-C', 'first')
                motion.observe((p, q), field, tick, 'full', 'first')
            failed = original_failure(mid, field, events, data['first'][p], (p,), tick, 'first')
            remember('original_work', failed)
            if collect_events:
                for q in range(5):
                    add_events(events_seen, 'first', tick, (p, q), events, (5, 6, 7))
            if failed and early:
                first_ticks.append((p, tick))
                audit_final(with_field(prepared[p, 0], field), baseline[p, 0])
                return finish()
        first_ticks.append((p, 114))
        first[p] = field
        audit_final(with_field(prepared[p, 0], field), baseline[p, 0])

    for key in ALL25:
        p, q = key
        st = with_field(prepared[key], first[p])
        before = difference(st[0], data['first'][p][0][114], 'source_material_before',
                            context(key, 114, 'full-before-exchange', 'first'), SOURCE_ALL)
        out = source_exchange(st, p, q)
        swaps += 1
        motion.observe(key, out[0], 0, 'full-after-exchange', 'second')
        outgoing = difference(out[1], M.source_reserve(p), 'outgoing_source_inventory_p',
                              context(key, 0, 'full-after-exchange'))
        after = difference(out[0], data['loaded25'][key], 'source_material_after',
                           context(key, 0, 'full-after-exchange'), SOURCE_ALL)
        failed = before or outgoing or after
        remember('source_boundary', failed)
        audit_final(out, baseline[key])
        if failed and early:
            return finish()
        st = out
        ref = reference(data, key)
        for tick in range(1, 108):
            mid, full, events = advance(st[0], tick)
            motion.observe(key, mid, tick, 'post-C', 'second')
            motion.observe(key, full, tick, 'full', 'second')
            st = with_field(st, full)
            if tick <= 89:
                failed = original_failure(mid, full, events, ref, key, tick, 'second')
                remember('original_work', failed)
            else:
                failed = (memory_failure(mid, ref[1][tick], key, tick, 'post-C')
                          or memory_failure(full, ref[0][tick], key, tick, 'full'))
                remember('bank_archive', failed)
            if tick == 89:
                memory = memory_failure(full, ref[0][tick], key, tick, 'full')
                remember('bank_archive', memory)
                failed = failed or memory
            if collect_events:
                add_events(events_seen, 'second', tick, key, events, (5, 6, 7))
            if tick == 107:
                at107[key] = st
            if failed and early:
                second_ticks.append((key, tick))
                audit_final(st, baseline[key])
                return finish()
        second_ticks.append((key, 107))
        audit_final(st, baseline[key])
    return finish()


def donor_bit(key):
    return key[2] if len(key) == 3 else int(key[1] == 1)


def grouped_cells(records):
    out = []
    for (tick, stage), values in sorted(records.items(), key=lambda x: (x[0][0], x[0][1] == 'full')):
        groups = defaultdict(list)
        for key, cell in values:
            groups[cell].append(key)
        out.append(dict(tick=tick, stage=stage,
                        cells=[dict(value=value, inputs=keys) for value, keys in sorted(groups.items())]))
    return out


def contacts(data, starts, par, donor_post_c, motion):
    names = ('ready_cell', 'bank108', 'read108', 'buffer109', 'receiver110', 'archive_reference')
    first_losses = {name: None for name in names}
    complete, per_input, records = {}, [], defaultdict(list)
    all_events = defaultdict(list)
    planned = sorted(starts)
    phase = 'control' if planned and len(planned[0]) == 3 else 'second'
    require(tuple(planned) == (ALL50 if phase == 'control' else ALL25),
            'complete frozen contact input domain')
    required = set(names)
    for key in planned:
        st = starts[key]
        expected_total = total(st)
        losses = {name: None for name in names}
        a = donor_bit(key)

        def check(name, actual, expected, tick, stage, clause, indices=None, port=None):
            retain_first(losses, name, difference(actual, expected, clause,
                         context(key, tick, stage, phase), indices, port))

        def inspect(field, tick, stage):
            records[tick, stage].append((key, M.cell(field, 6, 3)))
            if tick > 107:
                motion.observe(key, field, tick, stage, phase)
            if tick < 110 or stage == 'post-C':
                check('ready_cell', M.cell(field, 6, 3)[:2], (D0, neg(D0)),
                      tick, stage, 'receiver_ready_material', port=(6, 3, 'material'))
            check('archive_reference', field, reference(data, key)[0 if stage == 'full' else 1][tick],
                  tick, stage, 'old_archive_same_cut', ARCH)

        inspect(st[0], 107, 'full')
        for tick in range(108, 111):
            mid, full, events = advance(st[0], tick)
            inspect(mid, tick, 'post-C')
            inspect(full, tick, 'full')
            add_events(all_events, phase, tick, key, events)
            if tick == 108:
                expected_bank = donor_post_c[a] if len(key) == 3 else reference(data, key)[1][108]
                check('bank108', mid, expected_bank, tick, 'post-C', 'transported_bank', BANK)
                check('read108', M.cell(mid, 4, 3)[2:], (F_A, neg(F_A)), tick,
                      'post-C', 'incident_waiting_probe', port=(4, 3, 'radiation'))
                check('read108', M.tag_at(events, 3, 4), a, tick, 'full', 'bank_B_tag', port=(4, 3))
                output = DSTAR if a else F_A
                check('read108', M.cell(full, 4, 3)[2:], (output, neg(output)), tick,
                      'full', 'bank_emitted_radiation', port=(4, 3, 'radiation'))
                check('buffer109', full[M.ix(5, 3, 3)], par['b'], tick, 'full',
                      'buffer_before_transfer', port=(5, 3, 3))
            if tick == 109:
                expected = add(par['b'], sc(4 * a, mul(ETA, par['v'])))
                check('buffer109', mid[M.ix(5, 3, 3)], expected, tick, 'post-C',
                      'buffer_CORR_arrival', port=(5, 3, 3))
                check('buffer109', M.tag_at(events, 3, 5), 0, tick, 'full',
                      'buffer_B_idle', port=(5, 3))
                check('buffer109', full[M.ix(5, 3, 3)], expected, tick, 'full',
                      'buffer_CORR_emission', port=(5, 3, 3))
                check('receiver110', full[M.ix(6, 3, 3)], par['b'], tick, 'full',
                      'receiver_CORR_before_arrival', port=(6, 3, 3))
            if tick == 110:
                expected_corr = add(par['b'], sc(2 * a, par['w']))
                check('receiver110', mid[M.ix(6, 3, 2)], par['g'], tick, 'post-C',
                      'receiver_CLK_at_contact', port=(6, 3, 2))
                check('receiver110', mid[M.ix(6, 3, 3)], expected_corr, tick, 'post-C',
                      'receiver_CORR_at_contact', port=(6, 3, 3))
                check('receiver110', M.tag_at(events, 3, 6), par['tag'] if a else 0,
                      tick, 'full', 'receiver_B_tag', port=(6, 3))
                d = par['ft'] if a else D0
                check('receiver110', M.cell(full, 6, 3)[:2], (d, neg(d)), tick, 'full',
                      'receiver_written_material', port=(6, 3, 'material'))
            st = with_field(st, full)
        audit_final(st, expected_total)
        complete[key] = st
        for name in names:
            retain_first(first_losses, name, losses[name])
        failed = any(losses[n] is not None for n in required)
        witnessed = [(rank, losses[name]) for rank, name in enumerate(names) if losses[name] is not None]
        first_witness = (min(witnessed, key=lambda pair:
                            (pair[1]['tick'], pair[1]['stage'] == 'full', pair[0]))[1]
                         if witnessed else None)
        per_input.append(dict(input=key, passes=not failed, first_failures=losses,
                              first_failure=first_witness))
    all_done = len(complete) == len(planned)
    components = {}
    for name in names:
        components[name] = dict(status=('NOT_REQUIRED' if name not in required else
            'FAIL' if first_losses[name] is not None else 'PASS' if all_done else 'INCOMPLETE'),
            first_failure=first_losses[name])
    first_bad = next((row for row in per_input if not row['passes']), None)
    report = dict(diagnostic_only=False,
                  passes=all_done and not any(first_losses[n] for n in required),
                  components=components, computed_inputs=list(complete),
                  not_run_inputs=[k for k in planned if k not in complete],
                  first_failing_input=None if first_bad is None else first_bad['input'],
                  first_failure=None if first_bad is None else first_bad['first_failure'],
                  first_input_component_failures=None if first_bad is None else first_bad['first_failures'],
                  contact_witness_order=dict(inputs='lexicographic', cuts='tick, post-C then full',
                                             component_tie_order=names),
                  input_report_encoding='every planned input completed through110, including after any contact failure',
                  input_reports=per_input, receiver_cells=grouped_cells(records),
                  intervening_B_events=event_report(all_events),
                  full107=family_summary(starts, 1), full110=family_summary(complete, 0))
    return report, complete


def crossed(data, actual107):
    donors = tuple(M.material(reference(data, key)[0][107]) for key in ((0, 0), (0, 1)))
    states, accounts = {}, {}
    for p, q, a in ALL50:
        old = actual107[p, q]
        supplied = state(old[0], old[1], old[2], donors)
        before = total(supplied)
        field, outgoing = swap(old[0], BANK, donors[a])
        reserves = list(donors)
        reserves[a] = outgoing
        new = state(field, old[1], old[2], reserves)
        require(total(new) == before, 'crossed donor complete account')
        require(all(new[0][i] == old[0][i] for i in range(192) if i not in BANK),
                'controlled donor changes only bank material')
        states[p, q, a], accounts[p, q, a] = new, before
        COUNTS['controlled_donor_swaps'] += 1
    return states, dict(donor_stock=donors,
                        incoming_donor_account=stock_account(donors[0] + donors[1]),
                        complete_accounts=sorted(set(accounts.values())))


def local_feature(field):
    return M.cell(field, 6, 3)[:2]


def sum_feature(field):
    return H.ring_sum(field[M.ix(6, y, 0)] for y in range(6))


def classify_failure(values, classify, expected_labels, tick, stage, feature):
    keys = sorted(values)
    buckets = defaultdict(list)
    for key in keys:
        buckets[classify(key)].append((key, values[key]))
    require(set(buckets) == set(expected_labels), 'complete declared class-label domain')
    counts = [(label, len({v for _, v in rows})) for label, rows in sorted(buckets.items())]
    split = None
    for label, rows in sorted(buckets.items()):
        for key, value in rows[1:]:
            if value != rows[0][1]:
                split = dict(label=label, inputs=(rows[0][0], key), values=(rows[0][1], value))
                break
        if split is not None:
            break
    collision = None
    for i, key in enumerate(keys):
        for other in keys[i + 1:]:
            if classify(key) != classify(other) and values[key] == values[other]:
                collision = dict(inputs=(key, other), labels=(classify(key), classify(other)),
                                 value=values[key])
                break
        if collision is not None:
            break
    if split is None and collision is None:
        return None
    return dict(tick=tick, absolute_tick=114 + tick, stage=stage, feature=feature,
                kind=[s for s, witness in (('SPLIT', split), ('COLLISION', collision)) if witness],
                class_cardinalities=counts, split=split, collision=collision)


def literal_failure(values, reference_values, tick, stage, feature):
    for key in sorted(values):
        if values[key] != reference_values[key]:
            return dict(context(key, tick, stage, 'control' if len(key) == 3 else 'second'),
                        feature=feature, expected=reference_values[key], actual=values[key])
    return None


def feature_table(fields):
    return {name: {key: fn(field) for key, field in fields.items()}
            for name, fn in (('local', local_feature), ('sum', sum_feature), ('old', M.old_record))}


def feature_groups(values, classify):
    groups = defaultdict(list)
    for key in sorted(values):
        groups[(classify(key), values[key])].append(key)
    return [dict(label=label, value=value, inputs=keys)
            for (label, value), keys in sorted(groups.items())]


def drain_record(key, start, mid, full, events, par):
    field = start[0]
    a = donor_bit(key)
    phase = 'control' if len(key) == 3 else 'second'
    receiver = tuple(M.ix(6, 3, rail) for rail in range(4))
    neighbor = M.ix(7, 3, 3)
    before_pair = (field[receiver[3]], field[neighbor])
    after_pair = (mid[receiver[3]], mid[neighbor])
    pair_before = stock_account(radiation=before_pair)
    pair_after = stock_account(radiation=after_pair)
    require(pair_before == pair_after, 'actual horizontal C111 radiation pair account')
    require(after_pair == H.transport_pair(*before_pair, False),
            'actual C111 horizontal pair equals unchanged native transport')
    require(H.transport_pair(*after_pair, True) == before_pair,
            'actual horizontal C111 pair inverse')
    COUNTS['drain_pair_account_inverse_checks'] += 1
    complete_accounts = dict(full110=total(start),
                             post_C111=total(with_field(start, mid)),
                             full111=total(with_field(start, full)))
    require(len(set(complete_accounts.values())) == 1, 'DRAIN111 complete compound accounts')
    checks, first_failure = [], None

    def check(clause, actual, expected, tick, stage, raw_index=None):
        nonlocal first_failure
        port = (6, 3) if raw_index is None else coordinate(raw_index)
        witness = difference(actual, expected, clause, context(key, tick, stage, phase), port=port)
        if witness is not None and raw_index is not None:
            witness['raw_index'] = raw_index
        if first_failure is None and witness is not None:
            first_failure = witness
        checks.append(dict(clause=clause, passes=witness is None, expected=expected,
                           actual=actual, raw_index=raw_index, coordinate=port,
                           tick=tick, absolute_tick=114 + tick, stage=stage))

    # REPORTING.md fixes this order within each lexicographically ordered input.
    check('drain_neighbor_at_full110', field[neighbor], par['D'], 110, 'full', neighbor)
    for i in receiver[:2]:
        check('drain_post_C111_material_unchanged', mid[i], field[i], 111, 'post-C', i)
    check('drain_post_C111_CLK_unchanged', mid[receiver[2]], field[receiver[2]],
          111, 'post-C', receiver[2])
    expected_corr = add(par['rplus'], ETA) if a else par['b']
    check('drain_post_C111_CORR', mid[receiver[3]], expected_corr,
          111, 'post-C', receiver[3])
    tag = M.tag_at(events, 3, 6)
    check('drain_B111_idle', tag, 0, 111, 'full')
    for i in receiver[:2]:
        check('drain_full111_material_unchanged', full[i], field[i], 111, 'full', i)
    return dict(input=key, a=a, passes=first_failure is None, checks=checks,
                first_failure=first_failure,
                horizontal_pair=dict(coordinates=((6, 3, 3), (7, 3, 3)),
                                     full110=before_pair, post_C111=after_pair,
                                     difference=sub(*before_pair),
                                     admitted=H.even(sub(*before_pair)),
                                     account_before=pair_before, account_after=pair_after),
                vertical_full110=dict(row2=M.cell(field, 6, 2), row3=M.cell(field, 6, 3)),
                receiver_cells=dict(full110=M.cell(field, 6, 3),
                                    post_C111=M.cell(mid, 6, 3), full111=M.cell(full, 6, 3)),
                B111_tag=tag, B111_events=events,
                active_accounts=dict(full110=account(field), post_C111=account(mid),
                                     full111=account(full)),
                complete_accounts=complete_accounts)


def retention(starts, par):
    require(len(starts) in (25, 50), 'retention only on complete family')
    require(tuple(sorted(starts)) == (ALL25 if len(starts) == 25 else ALL50),
            'complete frozen retention input domain')
    states = dict(starts)
    base_accounts = {key: total(st) for key, st in starts.items()}
    baseline = feature_table({key: st[0] for key, st in starts.items()})
    names = ('local_literal', 'local_classes', 'local_joint', 'sum_literal',
             'sum_classes', 'sum_joint', 'old_literal', 'old_classes',
             'first_receiver_B', 'first_archive_B')
    losses = {name: None for name in names}
    events_seen = defaultdict(list)
    drain_records, full111 = [], None
    phase = 'control' if len(next(iter(starts))) == 3 else 'second'
    old = lambda key: int(key[0] == 1)
    joint = lambda key: (old(key), donor_bit(key))

    def inspect(fields, tick, stage):
        values = feature_table(fields)
        for feature in ('local', 'sum', 'old'):
            retain_first(losses, feature + '_literal',
                         literal_failure(values[feature], baseline[feature], tick, stage, feature))
        retain_first(losses, 'old_classes', classify_failure(
            values['old'], old, (0, 1), tick, stage, 'old'))
        for feature in ('local', 'sum'):
            retain_first(losses, feature + '_classes', classify_failure(
                values[feature], donor_bit, (0, 1), tick, stage, feature))
            joint_values = {key: (values['old'][key], values[feature][key]) for key in fields}
            retain_first(losses, feature + '_joint', classify_failure(
                joint_values, joint, tuple(product(range(2), repeat=2)), tick, stage, feature + '_joint'))
        COUNTS['complete_family_feature_cuts'] += 1
        return values

    initial = inspect({key: st[0] for key, st in states.items()}, 110, 'full')
    for tick in range(111, 143):
        mids, fulls = {}, {}
        for key in sorted(states):
            mid, full, events = advance(states[key][0], tick)
            if tick == 111:
                drain_records.append(drain_record(key, starts[key], mid, full, events, par))
            mids[key], fulls[key] = mid, full
            states[key] = with_field(states[key], full)
            for event in events:
                if event[0] == 6:
                    retain_first(losses, 'first_receiver_B',
                                 dict(context(key, tick, 'full', phase), event=event))
                if event[0] in (5, 7):
                    retain_first(losses, 'first_archive_B',
                                 dict(context(key, tick, 'full', phase), event=event))
            add_events(events_seen, phase, tick, key, events, (5, 6, 7))
        if tick == 111:
            full111 = family_summary(states, 1)
        inspect(mids, tick, 'post-C')
        final = inspect(fulls, tick, 'full')
    for key, st in states.items():
        audit_final(st, base_accounts[key])
    gates = {feature: all(losses[x] is None for x in
             (feature + '_literal', feature + '_classes', feature + '_joint', 'old_classes'))
             for feature in ('local', 'sum')}
    summaries = {}
    for cut, values in ((110, initial), (142, final)):
        summaries[str(cut)] = {feature: feature_groups(values[feature], old if feature == 'old' else donor_bit)
                               for feature in ('local', 'sum', 'old')}
    drain_first = next((row['first_failure'] for row in drain_records if not row['passes']), None)
    require(len(drain_records) == len(starts), 'DRAIN111 complete family coverage')
    return dict(gates=gates, first_losses=losses,
                full110_checked=True, subsequent_ticks=32, subsequent_cuts=64,
                DRAIN111=dict(passes=drain_first is None, first_failure=drain_first,
                              witness_order='input-first; REPORTING.md clause order',
                              computed_inputs=[row['input'] for row in drain_records],
                              input_reports=drain_records),
                receiver_archive_B_events=event_report(events_seen),
                feature_groups=summaries, full111=full111, full142=family_summary(states, 0),
                final_complete_accounts=sorted({total(st) for st in states.values()}))


def stock_manifest(supplied, par):
    values = tuple(z for _, z in supplied)
    stated_account = (Z, add(add(sc(2, par['b']), par['g']), sc(2, par['D'])),
                      H.ring_sum((sc(4, H.h(F_A)), sc(2, H.h(par['b'])),
                                  H.h(par['g']), sc(2, H.h(par['D'])))),
                      4 * M.q(F_A) + 2 * M.q(par['b']) + M.q(par['g']) + 2 * M.q(par['D']))
    incoming_account = stock_account(radiation=values)
    require(incoming_account == stated_account, 'nine-slot stated complete stock account')
    return dict(radiation_slots=len(supplied), material_slots=0,
                incoming=[dict(raw_index=i, coordinate=coordinate(i), value=z) for i, z in supplied],
                incoming_account=incoming_account, stated_account=stated_account)


def initial_report(states, baseline):
    outgoing = defaultdict(list)
    for key, st in states.items():
        outgoing[st[2]].append(key)
    return dict(full0=family_summary(states, 0),
                complete_accounts=sorted(set(baseline.values())),
                outgoing_radiation=[dict(values=stock, account=stock_account(radiation=stock), inputs=keys)
                                    for stock, keys in sorted(outgoing.items())])


def donor_midpoints(data):
    results = []
    for key in ((0, 0), (0, 1)):
        donor = M.material(reference(data, key)[0][107])
        artificial = [Z] * 192
        for i, z in zip(BANK, donor):
            artificial[i] = z
        transported = H.transport(tuple(artificial), 6, 1)
        require(M.material(transported) == M.material(reference(data, key)[1][108]),
                'selected donor C108 depends only on that column material')
        results.append(transported)
    return tuple(results)


def main():
    sys.stdout.reconfigure(newline='\n')
    emit('CONTRACT', dict(status='NON-CANONICAL candidate-C finite computation; claim #2145',
         candidate='C-H3-COMMON-START-DRAIN-N',
         prereg_commit='220fe5d83fc75c8f1abbe1d8675a94f0d0f55884',
         reporting_commit='77a58cb0be0168a0a6229110d5822fc963e2a65d', input_sha256=PINS,
         primary_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         native_sha256=M.NATIVE_SHA, initial_bit=0,
         actual_inputs=ALL25, controlled_inputs=ALL50,
         compound_encoding='[field,bit,source_material,outgoing_initial_radiation,ordered_donor_reserves]',
         field_encoding='192 four-integer ring elements, raw-index order, ASCII compact JSON',
         common_preparation=True, original_source_boundary_absolute=114,
         source_reserves=[dict(root=q, incoming=M.source_reserve(q),
                              account=stock_account(M.source_reserve(q))) for q in range(5)]))
    par = parameters()
    require(DSTAR == (1, -1, -3, -1) and D0 == (-1, -2, -2, 0)
            and par['ft'] == (1, 0, -1, 0), 'declared exact ring constants')
    supplied = manifest(par)
    pretest = local_pretest(par)
    emit('LOCAL_PRETEST', pretest)
    gate_names = ('LOCAL_DISCRIMINATOR', 'ORIGINAL_WORK', 'SOURCE_BOUNDARY', 'BANK_ARCHIVE107',
                  'SCREEN', 'ACTUAL_WRITE', 'CROSSED_WRITE',
                  'DRAIN111_ACTUAL', 'DRAIN111_CONTROL', 'DRAIN111',
                  'LOCAL32', 'SUM32', 'DRAIN111_AND_LOCAL32', 'DRAIN111_AND_SUM32')
    gates = {name: 'NOT_RUN' for name in gate_names}
    gates['LOCAL_DISCRIMINATOR'] = 'PASS' if pretest['passes'] else 'FAIL'
    label = dict(support='TAIL_PLUS_D0_D7', receiver_tag=1, m=1, k=0, u=1)
    report = dict(label=label, stock=stock_manifest(supplied, par), gates=gates)
    prefix_audit = {}
    if pretest['passes']:
        emit('CONDITIONAL_DRAIN_AUDIT', conditional_drain_audit(par))
        data = M.prefix()
        M.print_prefix(data)
        prefix_audit = dict(M.AUDIT)
        emit('REFERENCE_AUDIT', prefix_audit)
        donor_post_c = donor_midpoints(data)
        prepared, baseline = prepare_family(data, supplied)
        motion = DrainMotion(ALL25, par['D'])
        for key in ALL25:
            motion.observe(key, prepared[key][0], 0, 'full', 'first')
        report['initial'] = initial_report(prepared, baseline)
        screen_report, actual107 = screen(data, prepared, baseline, motion)
        report['screen'] = screen_report
        for target, source in (('ORIGINAL_WORK', 'original_work'),
                               ('SOURCE_BOUNDARY', 'source_boundary'),
                               ('BANK_ARCHIVE107', 'bank_archive')):
            gates[target] = screen_report['gates'][source]
        gates['SCREEN'] = 'PASS' if screen_report['passes'] else 'FAIL'
        if screen_report['passes']:
            motion_at107 = motion.snapshot()
            actual_report, actual110 = contacts(data, actual107, par, donor_post_c, motion)
            report['actual_contacts'] = actual_report
            gates['ACTUAL_WRITE'] = 'PASS' if actual_report['passes'] else 'FAIL'
            if actual_report['passes']:
                control107, control_stock = crossed(data, actual107)
                control_motion = motion_at107.fork_controls()
                report['controlled_stock'] = control_stock
                control_report, control110 = contacts(data, control107, par, donor_post_c, control_motion)
                report['controlled_contacts'] = control_report
                report['controlled_first_motion'] = control_motion.report()
                gates['CROSSED_WRITE'] = 'PASS' if control_report['passes'] else 'FAIL'
                if control_report['passes']:
                    # DRAIN111 is observed inside the complete, unshortened horizon.
                    actual_hold = retention(actual110, par)
                    control_hold = retention(control110, par)
                    report['retention'] = dict(ACTUAL=actual_hold, CONTROL=control_hold)
                    for name, held in (('DRAIN111_ACTUAL', actual_hold), ('DRAIN111_CONTROL', control_hold)):
                        gates[name] = 'PASS' if held['DRAIN111']['passes'] else 'FAIL'
                    drain_passes = actual_hold['DRAIN111']['passes'] and control_hold['DRAIN111']['passes']
                    gates['DRAIN111'] = 'PASS' if drain_passes else 'FAIL'
                    report['drain_combined_first_failure'] = (actual_hold['DRAIN111']['first_failure']
                                                               or control_hold['DRAIN111']['first_failure'])
                    for name, feature in (('LOCAL32', 'local'), ('SUM32', 'sum')):
                        retained = actual_hold['gates'][feature] and control_hold['gates'][feature]
                        gates[name] = 'PASS' if retained else 'FAIL'
                        gates['DRAIN111_AND_' + name] = 'PASS' if drain_passes and retained else 'FAIL'
        report['actual_first_motion'] = motion.report()
    emit('CANDIDATE', report)
    cache = checked_step.cache_info()
    emit('COMPLETE', dict(status='candidate-C; finite fixed family only',
         labels=1, local_pretests=1, label=label, gates=gates,
         native_audit=dict(M.AUDIT), reference_audit=prefix_audit, own_audit=dict(COUNTS),
         literal_field_bit_cache=dict(hits=cache.hits, misses=cache.misses,
                                     maximum=cache.maxsize, current=cache.currsize),
         scope='no native-U identity, autonomous loader/reset, unlimited reuse or promotion'))


if __name__ == '__main__':
    main()
