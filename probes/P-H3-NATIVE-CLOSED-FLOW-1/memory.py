"""Finite exact native guarded-contact recurrence and clock-order controls."""
from core import (ONE, RHO, ZERO, account, add, audit_step, blank, freeze,
                  neg, power, q, scale)

NX = 4
NY = 2
CORR = 3
PHASE_WORDS = tuple(power(RHO, k) for k in range(5))
PHASE_TRIPLES = (tuple((k, k, 0) for k in range(5)) +
                 tuple((0, k, k) for k in range(1, 5)))
EXPECTED_EVEN = (1, 2, 3, 4, 0, 5, 6, 7, 8)
EXPECTED_ODD = (5, 1, 2, 3, 4, 6, 7, 8, 0)


def make_field(rows):
    field = blank(NX, NY)
    for y, row in enumerate(rows):
        for x, word in enumerate(row):
            field[x * NY + y][CORR] = word
    return freeze(field)


def corr_row(field, y):
    return tuple(field[x * NY + y][CORR] for x in range(NX))


def memory_words(offset, triple):
    i, k, ell = triple
    base = scale(offset, ONE)
    return (add(base, PHASE_WORDS[i]), add(base, neg(PHASE_WORDS[k])),
            add(base, PHASE_WORDS[ell]), base)


def physical_permutations(offset):
    words = [memory_words(offset, triple) for triple in PHASE_TRIPLES]
    fields = [make_field([row]) for row in words]
    assert len(set(fields)) == 9
    permutations = []
    for bit, expected in enumerate((EXPECTED_EVEN, EXPECTED_ODD)):
        images = []
        for field in fields:
            step = audit_step(field, bit, NX, NY)
            assert step['p'] == 1 - bit and not any(step['tags'])
            assert step['b'] == step['c']
            images.append(fields.index(step['b']))
        assert tuple(images) == expected
        permutations.append(tuple(images))
    return words, fields, permutations


def compose(left, right):
    return tuple(left[i] for i in right)


def invert(perm):
    return tuple(perm.index(i) for i in range(len(perm)))


def cycles(perm):
    todo = set(range(len(perm)))
    components = []
    while todo:
        i = min(todo)
        component = []
        while i in todo:
            todo.remove(i)
            component.append(i)
            i = perm[i]
        assert i == component[0]
        components.append(component)
    return components


def orbit(initial, initial_bit, expected_period, predicted_account):
    field, bit = initial, initial_bit
    assert account(field) == predicted_account
    states = []
    seen = set()
    winding = [[0] * NX for _ in range(NY)]
    cuts = [(field, bit)]
    for _ in range(expected_period):
        assert (field, bit) not in seen
        states.append((field, bit))
        seen.add((field, bit))
        change = audit_step(field, bit, NX, NY)
        assert not any(change['tags']) and change['c'] == change['b']
        assert change['p'] == 1 - bit
        for src, dst, rail, _, transfer, _ in change['flux']:
            if rail != CORR:
                assert transfer == 0
                continue
            x, y = divmod(src, NY)
            assert dst == ((x + 1) % NX) * NY + y
            assert transfer == q(change['c'][dst][CORR]) - q(field[dst][CORR])
            winding[y][x] += transfer
        field, bit = change['b'], change['p']
        cuts.append((field, bit))
    assert (field, bit) == (initial, initial_bit)
    return states, cuts, winding


def memory_control(offset):
    words, fields, (even, odd) = physical_permutations(offset)
    two_ticks = (compose(odd, even), compose(even, odd))
    assert [len(cycles(perm)[0]) for perm in two_ticks] == [9, 9]
    commutator = compose(compose(even, odd), compose(invert(even), invert(odd)))
    assert cycles(commutator) == [[0, 1, 5], [2], [3], [4], [6], [7], [8]]
    # The commutator is an analytical word on field labels. The actual
    # native schedule alternates even and odd with a retained bit.
    total = ((ZERO, ONE, scale(3, ONE), 6) if offset == 0 else
             (ZERO, scale(5, ONE), scale(9, ONE), 18))
    transcripts = []
    for p in (0, 1):
        states, cuts, winding = orbit(fields[0], p, 18, total)
        assert set(states) == {(f, b) for f in fields for b in (0, 1)}
        assert winding == [[0] * NX for _ in range(NY)]
        labels = [[fields.index(f), b] for f, b in cuts]
        assert labels[2][0] == (1, 5)[p]
        destination = (1 + p) * NY
        first_transfer = (q(cuts[1][0][destination][CORR]) -
                          q(cuts[0][0][destination][CORR]))
        assert first_transfer == (0 if offset == 0 else (5, -5)[p])
        if offset == 0:
            assert all(tuple(q(z) for z in corr_row(f, 0)) == (2, 2, 2, 0)
                       for f, _ in cuts)
        assert labels[0] == labels[-1]
        assert len({tuple(labels[t]) for t in (0, 6, 12)}) == 3
        transcripts.append(labels)
    return {
        'offset':offset, 'complete_account':total, 'primitive_period_each_initial_bit':18,
        'physical_corr_rows_in_label_order':words, 'field_and_bit_both_runs':transcripts,
        'stage_permutations':[even, odd], 'native_two_tick_permutations':two_ticks,
        'analytical_commutator_cycles':cycles(commutator),
        'two_tick_field_ids_for_initial_bit_0_1':[1, 5],
        'whole_period_directed_scalar_transfers_per_bond':[0,0,0,0],
    }


def joint_control():
    winding_row = tuple(scale(k, ONE) for k in (2, 0, -2, 0))
    memory_row = memory_words(1, PHASE_TRIPLES[0])
    field = make_field([winding_row, memory_row])
    totals = (ZERO, scale(5, ONE), scale(17, ONE), 34)
    states, _, winding = orbit(field, 0, 90, totals)
    assert winding == [[225] * NX, [0] * NX]
    for y, expected in enumerate((10, 18)):
        local = [(corr_row(f, y), bit) for f, bit in states]
        assert len(set(local)) == expected
        assert all(local[k] == local[(k + expected) % 90] for k in range(90))
        assert all(local[0] != local[k] for k in range(1, expected))
    powers = [tuple((i + step) % 90 for i in range(90)) for step in (45, 30, 18)]
    periods = [sorted(set(map(len, cycles(perm)))) for perm in powers]
    assert periods == [[2], [3], [5]]
    assert all(compose(a, b) == compose(b, a) for a in powers for b in powers)
    return {
        'primitive_field_and_bit_period':90, 'component_periods_with_shared_bit':[10,18],
        'complete_account':totals, 'integrated_Q_flux_in_positive_x':winding,
        'native_strides':[45,30,18], 'orders_on_one_orbit':[2,3,5],
        'stride_powers_commute':True,
    }


def audit():
    return {
        'offset_controls':[memory_control(offset) for offset in (0, 1)],
        'joint':joint_control(),
    }
