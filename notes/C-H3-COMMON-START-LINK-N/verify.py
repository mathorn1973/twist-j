#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NON-CANONICAL #2143: frozen common original-start radiation family.

No scientific run is permitted before the coordinator releases the joint pin.
Compound encoding: (field, matching_bit, source_material_reserve,
                    outgoing_initial_radiation, ordered_donor_reserves).
Every component is an ordered tuple. Reserves are inert under native ticks.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
PINS = {
    'PREREG.md': 'c9132e9841924150bf89cd3885a3b1b82e614439afa3f4d979777711345e7a43',
    'CLARIFICATION.md': 'df69c62a633811b4532db7f3f6be8e777cf6bde87c647db6eeb08cdfb0a8c1b8',
    'REPORTING.md': '2d2f3adf3f1c49dfa7ca10d0bfda0ab35165a82e864e09daaca385c0feb3faf2',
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


def parameters(tag, m, k):
    v = sc(m, M.P[k])
    w = mul(mul(ETA, ETA), v)
    b = sub(neg(DSTAR), sc(8, v))
    K = J if tag == 1 else JI
    ft = mul(K, D0)
    g = add(add(b, sc(2, w)), sc(2, ft))
    return dict(tag=tag, m=m, k=k, v=v, w=w, b=b, K=K, ft=ft, g=g)


def manifest(support, par):
    values = waiting_manifest()
    if par is not None:
        values[M.ix(6, 3, 2)] = par['g']
        columns = (5, 6) if support == 'TAIL' else (0, 1, 2, 5, 6, 7)
        for x in columns:
            values[M.ix(x, 3, 3)] = par['b']
        require(len(values) == (7 if support == 'TAIL' else 11), 'frozen support size')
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


def valuation_audit(data):
    # O/(eta)=F5 via j->1; 2 and J are units there. If a,b in eta*O,
    # every admitted half-difference stays in eta*O, so C moves each slot
    # by eta^2*O. Antisymmetric rails have zero B center; B multiplies by
    # J or Jinv. Thus nonzero residue of r0/eta is preserved up to a unit.
    require(mul(J, JI) == O and (2 * 3) % 5 == 1, 'valuation unit identities')
    eta2 = mul(ETA, ETA)
    inverse_eta = H.inverse(ETA)
    inverse_eta2 = H.inverse(eta2)
    require(mul(ETA, inverse_eta) == O and mul(eta2, inverse_eta2) == O,
            'exact ideal division witnesses')
    residues = []
    for p, field in enumerate(data['starts']):
        values = []
        for y in range(6):
            r0, r2 = M.cell(field, 6, y)[:2]
            quotient = mul(r0, inverse_eta)
            require(r2 == neg(r0) and all(Fraction(z).denominator == 1 for z in quotient),
                    'initial antisymmetric eta-divisible worker')
            quotient = tuple(int(z) for z in quotient)
            residue = sum(quotient) % 5
            require(residue != 0, 'initial worker valuation exactly one')
            values.append(dict(row=y, r0=r0, eta_quotient=quotient, residue_mod_eta=residue))
        residues.append(dict(p=p, slots=values))
    excluded = []
    for m, k in product(range(1, 9), range(5)):
        target = neg(mul(J, mul(eta2, sc(m, M.P[k]))))
        quotient = mul(target, inverse_eta2)
        require(target != Z and all(Fraction(z).denominator == 1 for z in quotient),
                'old receiver in eta squared ideal')
        excluded.append(dict(m=m, k=k, target=target,
                             eta2_quotient=tuple(int(z) for z in quotient)))
    return dict(status='conditional_invariant_audit', initial=residues,
                J_mod_eta=sum(J) % 5, Jinv_mod_eta=sum(JI) % 5,
                old_receiver_excluded=excluded,
                scope='exact identity and initial-ideal audit; induction is the analytical proof')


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


def screen(data, prepared, baseline, early=True, collect_events=False):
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


def contacts(data, starts, par, donor_post_c, diagnostic=False):
    names = ('ready_cell', 'bank108', 'read108', 'buffer109', 'receiver110', 'archive_reference')
    first_losses = {name: None for name in names}
    complete, per_input, records = {}, [], defaultdict(list)
    all_events = defaultdict(list)
    planned = sorted(starts)
    phase = 'control' if planned and len(planned[0]) == 3 else 'second'
    required = set(names) if not diagnostic else {'bank108', 'read108', 'archive_reference'}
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
            if not diagnostic and (tick < 110 or stage == 'post-C'):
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
                if not diagnostic:
                    check('buffer109', full[M.ix(5, 3, 3)], par['b'], tick, 'full',
                          'buffer_before_transfer', port=(5, 3, 3))
            if tick == 109 and not diagnostic:
                expected = add(par['b'], sc(4 * a, mul(ETA, par['v'])))
                check('buffer109', mid[M.ix(5, 3, 3)], expected, tick, 'post-C',
                      'buffer_CORR_arrival', port=(5, 3, 3))
                check('buffer109', M.tag_at(events, 3, 5), 0, tick, 'full',
                      'buffer_B_idle', port=(5, 3))
                check('buffer109', full[M.ix(5, 3, 3)], expected, tick, 'full',
                      'buffer_CORR_emission', port=(5, 3, 3))
                check('receiver110', full[M.ix(6, 3, 3)], par['b'], tick, 'full',
                      'receiver_CORR_before_arrival', port=(6, 3, 3))
            if tick == 110 and not diagnostic:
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
        if failed:
            per_input.append(dict(input=key, passes=not failed, first_failures=losses))
        if failed and not diagnostic:
            break
    all_done = len(complete) == len(planned)
    components = {}
    for name in names:
        components[name] = dict(status=('NOT_REQUIRED' if name not in required else
            'FAIL' if first_losses[name] is not None else 'PASS' if all_done else 'INCOMPLETE'),
            first_failure=first_losses[name])
    report = dict(diagnostic_only=diagnostic,
                  passes=all_done and not any(first_losses[n] for n in required),
                  components=components, computed_inputs=list(complete),
                  not_run_inputs=[k for k in planned if k not in complete],
                  input_report_encoding='failed inputs only; every other computed input passed required components',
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


def retention(starts):
    require(len(starts) in (25, 50), 'retention only on complete family')
    states = dict(starts)
    base_accounts = {key: total(st) for key, st in starts.items()}
    baseline = feature_table({key: st[0] for key, st in starts.items()})
    names = ('local_literal', 'local_classes', 'local_joint', 'sum_literal',
             'sum_classes', 'sum_joint', 'old_literal', 'old_classes',
             'first_receiver_B', 'first_archive_B')
    losses = {name: None for name in names}
    events_seen = defaultdict(list)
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
    return dict(gates=gates, first_losses=losses,
                full110_checked=True, subsequent_ticks=32, subsequent_cuts=64,
                receiver_archive_B_events=event_report(events_seen),
                feature_groups=summaries, full142=family_summary(states, 0))


def stock_manifest(supplied):
    values = tuple(z for _, z in supplied)
    return dict(radiation_slots=len(supplied), material_slots=0,
                incoming=[dict(raw_index=i, coordinate=coordinate(i), value=z) for i, z in supplied],
                incoming_account=stock_account(radiation=values))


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
    emit('CONTRACT', dict(status='NON-CANONICAL candidate-C finite computation; claim #2143',
         prereg_commit='7f5a4b26a5816d0372149f42dcb539e76aab79a5',
         reporting_commit='5032d1f4838091dd702bc17a2f5b9f609be9f3f0', input_sha256=PINS,
         primary_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         native_sha256=M.NATIVE_SHA, initial_bit=0,
         actual_inputs=ALL25, controlled_inputs=ALL50,
         compound_encoding='[field,bit,source_material,outgoing_initial_radiation,ordered_donor_reserves]',
         field_encoding='192 four-integer ring elements, raw-index order, ASCII compact JSON',
         common_preparation=True, original_source_boundary_absolute=114,
         source_reserves=[dict(root=q, incoming=M.source_reserve(q),
                              account=stock_account(M.source_reserve(q))) for q in range(5)]))
    data = M.prefix()
    M.print_prefix(data)
    prefix_audit = dict(M.AUDIT)
    emit('REFERENCE_AUDIT', prefix_audit)
    emit('VALUATION_AUDIT', valuation_audit(data))
    donor_post_c = donor_midpoints(data)
    pretests = {}
    for tag, m, k in product((1, 2), range(1, 9), range(5)):
        pretests[tag, m, k] = local_pretest(parameters(tag, m, k))
        emit('LOCAL_PRETEST', dict(label=(tag, m, k), **pretests[tag, m, k]))
    gate_names = ('LOCAL_DISCRIMINATOR', 'ORIGINAL_WORK', 'SOURCE_BOUNDARY', 'BANK_ARCHIVE107',
                  'SCREEN', 'ACTUAL_WRITE', 'CROSSED_WRITE', 'LOCAL32', 'SUM32')
    census = {name: [] for name in gate_names}
    verdicts = []
    for support, tag, m, k in product(('TAIL', 'RING'), (1, 2), range(1, 9), range(5)):
        label = (support, tag, m, k)
        pretest = pretests[tag, m, k]
        par = pretest['parameters']
        supplied = manifest(support, par)
        gates = {name: 'NOT_RUN' for name in gate_names}
        gates['LOCAL_DISCRIMINATOR'] = 'PASS' if pretest['passes'] else 'FAIL'
        report = dict(label=label, local_pretest=(tag, m, k), stock=stock_manifest(supplied), gates=gates)
        if pretest['passes']:
            prepared, baseline = prepare_family(data, supplied)
            report['initial'] = initial_report(prepared, baseline)
            screen_report, actual107 = screen(data, prepared, baseline)
            report['screen'] = screen_report
            for target, source in (('ORIGINAL_WORK', 'original_work'),
                                   ('SOURCE_BOUNDARY', 'source_boundary'),
                                   ('BANK_ARCHIVE107', 'bank_archive')):
                gates[target] = screen_report['gates'][source]
            gates['SCREEN'] = 'PASS' if screen_report['passes'] else 'FAIL'
            if screen_report['passes']:
                actual_report, actual110 = contacts(data, actual107, par, donor_post_c)
                report['actual_contacts'] = actual_report
                gates['ACTUAL_WRITE'] = 'PASS' if actual_report['passes'] else 'FAIL'
                if actual_report['passes']:
                    control107, control_stock = crossed(data, actual107)
                    report['controlled_stock'] = control_stock
                    control_report, control110 = contacts(data, control107, par, donor_post_c)
                    report['controlled_contacts'] = control_report
                    gates['CROSSED_WRITE'] = 'PASS' if control_report['passes'] else 'FAIL'
                    if control_report['passes']:
                        actual_hold, control_hold = retention(actual110), retention(control110)
                        report['retention'] = dict(ACTUAL=actual_hold, CONTROL=control_hold)
                        for name, feature in (('LOCAL32', 'local'), ('SUM32', 'sum')):
                            gates[name] = ('PASS' if actual_hold['gates'][feature]
                                           and control_hold['gates'][feature] else 'FAIL')
        for name in gate_names:
            if gates[name] == 'PASS':
                census[name].append(label)
        verdicts.append(dict(label=label, gates=dict(gates)))
        emit('CANDIDATE', report)
    emit('CENSUS', {name: dict(count=len(labels), first=labels[0] if labels else None, labels=labels)
                    for name, labels in census.items()})

    # A_ONLY is not in the candidate family and never enters its selections.
    supplied = manifest('A_ONLY', None)
    prepared, baseline = prepare_family(data, supplied)
    original, actual107 = screen(data, prepared, baseline, early=False, collect_events=True)
    observed, actual110 = contacts(data, actual107, None, donor_post_c, diagnostic=True)
    held = retention(actual110)
    emit('A_ONLY', dict(diagnostic_only=True, no_new_receiver_target=True,
         stock=stock_manifest(supplied), initial=initial_report(prepared, baseline),
         original_screen=original, read_and_cell_observations=observed,
         retention_diagnostics=held, eligible_for_candidate_selection=False))
    cache = checked_step.cache_info()
    emit('COMPLETE', dict(status='candidate-C; finite fixed family only',
         labels=160, local_pretests=80, verdicts=verdicts,
         native_audit=dict(M.AUDIT), reference_audit=prefix_audit, own_audit=dict(COUNTS),
         literal_field_bit_cache=dict(hits=cache.hits, misses=cache.misses,
                                     maximum=cache.maxsize, current=cache.currsize),
         scope='no native-U identity, autonomous loader/reset, unlimited reuse or promotion'))


if __name__ == '__main__':
    main()
