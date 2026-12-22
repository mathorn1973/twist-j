"""Same-session blind audit of regenerative record transfer at L1."""

from hashlib import sha256
import json

from blind_core import (
    EMPTY_CELL, J, ONE, ZERO, Torus, accounts, add, collide, contact,
    four_coefficients, four_field, integer, negate, norm, require, scale,
    shift, subtract, total, trace_account,
)


HOST = Torus(2, 4)
CLK = 2
TWO = integer(2)
RHO = shift(ONE, 2)
W = subtract(ONE, RHO)
PHI = negate(add(RHO, shift(ONE, 3)))
ACCOUNT = (ZERO, subtract(integer(7), RHO), add(integer(12), PHI), 25)
COPY_DELTA = (ZERO, W, add(TWO, PHI), 5)
LABELS = tuple((b, s) for b in (0, 1) for s in (0, 1))


def placement(b, s, cut):
    """Closed-form prediction in the two labelled columns."""
    words = (scale(W, b), scale(W, 1 - b))
    columns = []
    for r in words:
        if cut == 0:
            column = (r, TWO, ZERO, ONE)
        elif cut == 1:
            column = (W, J if r == ZERO else TWO, ZERO, ONE)
        elif cut == 2:
            column = (W, J, r, ONE)
        elif cut == 9:
            column = (ZERO, TWO, r, ONE)
        else:
            power = shift(ONE, 2 * ((cut + 1) // 2))
            column = (subtract(ONE, power), add(ONE, power), r, ONE)
        columns.extend(column[y] for y in ((2, 1, 0, 3) if s else (0, 1, 2, 3)))
    field = tuple((ZERO, ZERO, word, ZERO) for word in columns)
    return (s + cut) % 2, field


def readiness(state, roster):
    if state not in roster:
        return None
    parity, field = state
    charge = trace_account(field[2 * parity][CLK])
    bit, remainder = divmod(charge, 5)
    label = bit, parity
    require(remainder == 0 and label == roster[state], "literal ready reader")
    return label


def residues(field):
    return tuple(sum(word) % 5 for cell in field for word in cell)


def column_totals(field):
    return tuple(total(cell[rail] for cell in field[4*x:4*x + 4])
                 for x in (0, 1) for rail in range(4))


def audit_cut(field, initial_columns, initial_residues, label):
    require(len(field) == 8 and all(len(cell) == 4 for cell in field), (label, "field shape"))
    require(all(len(word) == 5 and word[-1] == 0 and
                all(type(coefficient) is int for coefficient in word)
                for cell in field for word in cell), (label, "integral words"))
    require(accounts(field) == ACCOUNT, (label, "complete account"))
    require(column_totals(field) == initial_columns, (label, "column sums"))
    require(residues(field) == initial_residues, (label, "marked-slot residues"))


def audit_contacts(before, result, label):
    contacts = []
    for edge in result.edges:
        rail, source, target = edge.rail, edge.first, edge.second
        old_source, old_target = before[source][rail], before[target][rail]
        new_source = result.post_c[source][rail]
        new_target = result.post_c[target][rail]
        even_gap = all(coefficient % 2 == 0 for coefficient in subtract(old_source, old_target))
        require(edge.admitted == even_gap, (label, rail, source, "C guard"))
        require((edge.first_before, edge.first_after) == (old_source, new_source),
                (label, rail, source, "logged source"))
        changed = (new_source, new_target) != (old_source, old_target)
        require(edge.admitted or not changed, (label, rail, source, "refused C"))
        require(contact(new_source, new_target, backwards=True) ==
                (old_source, old_target, edge.admitted), (label, rail, source, "local C inverse"))
        require(add(old_source, old_target) == add(new_source, new_target),
                (label, rail, source, "pair sum"))
        dh = subtract(norm(new_target), norm(old_target))
        dq = trace_account(new_target) - trace_account(old_target)
        require(subtract(norm(old_source), norm(new_source)) == dh and
                trace_account(old_source) - trace_account(new_source) == dq,
                (label, rail, source, "opposite current"))
        contacts.append((rail, source, target, int(edge.admitted), int(changed), dh, dq))
    contacts.sort(key=lambda entry: entry[:3])
    return contacts


def trace_run(key, roster, used_bonds):
    b, s = key
    initial = placement(b, s, 0)
    initial_columns = column_totals(initial[1])
    initial_residues = residues(initial[1])
    audit_cut(initial[1], initial_columns, initial_residues, (key, 0))
    states, records, counts = [initial], [], []
    currents = [[(ZERO, 0) for _ in range(8)] for _ in range(2)]

    for elapsed in range(18):
        label = key, elapsed + 1
        parity, before = states[-1]
        result = HOST.advance(before, parity, record=True)
        after = (result.parity, result.field)
        audit_cut(result.post_c, initial_columns, initial_residues, (label, "C"))
        audit_cut(result.field, initial_columns, initial_residues, (label, "B"))
        require(result.parity == 1 - parity, (label, "matching flip"))
        require(result.branches == (0,) * 8 and result.post_c == result.field, (label, "B0"))
        for i, cell in enumerate(result.field):
            require(collide(cell) == (result.post_c[i], 0), (label, i, "local B inverse"))
        require(HOST.retreat(result.field, result.parity) == (before, parity, result.post_c),
                (label, "complete inverse"))

        half_index, previous_cut = divmod(elapsed, 9)
        orientation = s ^ half_index
        require(after == placement(b, orientation, previous_cut + 1), (label, "closed form"))

        contacts = audit_contacts(before, result, label)
        require(len(contacts) == 16 and
                tuple(edge[:3] for edge in contacts) == tuple(sorted(HOST.matchings[parity])),
                (label, "all oriented contacts"))
        admitted = sum(edge[3] for edge in contacts)
        changed = sum(edge[4] for edge in contacts)
        counts.append((admitted, 16 - admitted, changed,
                       *(result.branches.count(tag) for tag in (0, 1, 2))))
        for rail, source, target, _, changed_edge, dh, dq in contacts:
            if rail != CLK:
                require((dh, dq) == (ZERO, 0) and changed_edge == 0, (label, "quiet rail"))
                continue
            x, y = divmod(source, 4)
            require(target == 4*x + (y + 1) % 4, (label, "CLK orientation"))
            old_h, old_q = currents[half_index][source]
            currents[half_index][source] = add(old_h, dh), old_q + dq
            if changed_edge:
                used_bonds.add((x, y))
        records.append((parity, result.post_c, result.field, result.branches, contacts))
        states.append(after)

    for half_index, sign in enumerate(((-1) ** s, (-1) ** (1 - s))):
        block = counts[9*half_index:9*half_index + 9]
        require(tuple(map(sum, zip(*block))) == (118, 26, 10, 72, 0, 0),
                (key, half_index, "complete branch census"))
        expected = []
        for r in (scale(W, b), scale(W, 1 - b)):
            expected.extend([(scale(norm(r), sign), trace_account(r) * sign)] * 2)
            expected.extend([(ZERO, 0)] * 2)
        require(currents[half_index] == expected, (key, half_index, "bond current"))
    require(all(add(first[0], second[0]) == ZERO and first[1] + second[1] == 0
                for first, second in zip(*currents)), (key, "full-period current"))

    readbacks = [readiness(state, roster) for state in states]
    ready_hits = [(i, *label) for i, label in enumerate(readbacks) if i and label is not None]
    require(ready_hits == [(9, b, 1 - s), (18, b, s)], (key, "first ready return"))
    returns = [i for i, state in enumerate(states) if i and state == initial]
    require(returns == [18], (key, "least full period"))

    history = [(p, four_field(post_c), four_field(post_b), tags,
                [(*edge[:5], four_coefficients(edge[5]), edge[6]) for edge in contacts])
               for p, post_c, post_b, tags, contacts in records]
    history_bytes = json.dumps(history, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    report = {
        "key": key,
        "account": (*map(four_coefficients, ACCOUNT[:3]), ACCOUNT[3]),
        "states": [(p, four_field(field)) for p, field in states],
        "counts": counts,
        "history_sha256": sha256(history_bytes.encode("ascii")).hexdigest(),
        "ready_hits": ready_hits,
        "period": returns[0],
        "half_currents": [[(four_coefficients(h), q) for h, q in half] for half in currents],
        "readbacks": readbacks,
    }
    return report, states, records[1][-1]


def difference_support(first, second):
    require(first[0] == second[0], "paired matching bit")
    return {(i, rail) for i, (a, b) in enumerate(zip(first[1], second[1]))
            for rail, (left, right) in enumerate(zip(a, b)) if left != right}


def causal_comparison(s, traces):
    record_slots = (1, 5)
    recipient_slots = (2 * (1 - s), 4 + 2 * (1 - s))
    source_slots = (2 * s, 4 + 2 * s)
    pre_cuts = [traces[b, s][0][1] for b in (0, 1)]
    post_cuts = [traces[b, s][0][2] for b in (0, 1)]
    require(difference_support(*pre_cuts) == {(i, CLK) for i in record_slots},
            (s, "tick 1 paired difference"))
    require(difference_support(*post_cuts) == {(i, CLK) for i in recipient_slots},
            (s, "tick 2 paired difference"))
    refs, recipients, flags, gains = [], [], [], []
    for b in (0, 1):
        _, before = pre_cuts[b]
        _, after = post_cuts[b]
        native_contacts = traces[b, s][1]
        refs.append(tuple(before[i][CLK] for i in record_slots))
        recipients.append(tuple(after[i][CLK] for i in recipient_slots))
        require(all(before[i][CLK] == ZERO for i in recipient_slots), (s, b, "blank pair"))
        require(all(before[i][CLK] == W for i in source_slots), (s, b, "common source w"))
        require(all(after[i][CLK] == J for i in record_slots), (s, b, "consumed reference"))
        selected = []
        for ref, receiver in zip(record_slots, recipient_slots):
            pair = {ref, receiver}
            matching_edge = [admitted for rail, x, y, admitted, *_ in native_contacts
                             if rail == CLK and {x, y} == pair]
            require(len(matching_edge) == 1, (s, b, pair, "native reference contact"))
            selected.append(matching_edge[0])
        flags.append(tuple(selected))
        gains.append(tuple(trace_account(after[i][CLK]) - trace_account(before[i][CLK])
                           for i in recipient_slots))

    require(refs == [(J, TWO), (TWO, J)] and recipients == [(ZERO, W), (W, ZERO)] and
            flags == [(0, 1), (1, 0)] and gains == [(0, 5), (5, 0)], (s, "record drives guard"))
    exchanges = []
    for first_state, second_state in (pre_cuts, pre_cuts[::-1]):
        p, before = first_state
        swapped = list(before)
        for i, j in zip(record_slots, record_slots[::-1]):
            swapped[i] = (*before[i][:CLK], before[j][CLK], before[i][3])
        exchanges.append((p, tuple(swapped)) == second_state)
    require(all(exchanges), (s, "complete naturally reached reference swap"))

    return {
        "side": s,
        "record_slots": record_slots,
        "recipient_slots": recipient_slots,
        "references": [tuple(map(four_coefficients, row)) for row in refs],
        "recipients": [tuple(map(four_coefficients, row)) for row in recipients],
        "admitted": flags,
        "recipient_q_gain": gains,
        "reference_swap_equals_other_state": all(exchanges),
    }


def controls(roster, used_bonds):
    reference_residues = tuple(sum(word) % 5 for word in (TWO, J, negate(J)))
    require(reference_residues == (2, 2, 3), "reference residue control")
    copies = []
    for (p, before), key in roster.items():
        duplicate = list(before)
        for x in (0, 1):
            source = 4*x + 2*p
            receiver = 4*x + 2*(1 - p)
            require(before[receiver] == EMPTY_CELL, (key, "empty copy recipient"))
            duplicate[receiver] = (ZERO, ZERO, before[source][CLK], ZERO)
        changes = accounts(tuple(duplicate))
        original = accounts(before)
        delta = (*(subtract(a, b) for a, b in zip(changes[:3], original[:3])),
                 changes[3] - original[3])
        require(delta == COPY_DELTA, (key, "clean-copy account cost"))
        copies.append((key, *map(four_coefficients, delta[:3]), delta[3]))

    require(used_bonds == {(0, 0), (0, 1), (1, 0), (1, 1)}, "actual CLK support")
    return {
        "reference_lambda_residues": reference_residues,
        "copy_deltas": copies,
        "used_clk_bonds": sorted(used_bonds),
    }


def run():
    roster = {placement(b, s, 0): (b, s) for b, s in LABELS}
    require(len(roster) == 4 and all(readiness(state, roster) == key for state, key in roster.items()),
            "four distinct complete ready states")
    used_bonds = set()
    runs, traces = [], {}
    for key in LABELS:
        report, states, contacts = trace_run(key, roster, used_bonds)
        runs.append(report)
        traces[key] = states, contacts
    return {
        "runs": runs,
        "causality": [causal_comparison(s, traces) for s in (0, 1)],
        "controls": controls(roster, used_bonds),
    }
