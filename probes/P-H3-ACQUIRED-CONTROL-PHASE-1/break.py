"""Same-session blind audit of the acquired-control phase carrier."""

from hashlib import sha256
import json

from blind_core import (
    J, ONE, ZERO, Torus, accounts, add, by_j_unit, by_j_unit_inverse,
    collide, contact, four_coefficients, four_field, half, integer, negate,
    norm, require, scale, shift, subtract, total, trace_account,
)


HOST = Torus(2, 4)
CLK, CORR = 2, 3
TWO = integer(2)
RHO = shift(ONE, 2)
W = subtract(ONE, RHO)
PHI = negate(add(RHO, shift(ONE, 3)))
THETA = subtract(TWO, PHI)
EXPECTED_ACCOUNT = (ZERO, subtract(integer(5), scale(RHO, 3)), subtract(integer(24), PHI), 47)
READY_LABELS = tuple((b, k, l) for b in (0, 1) for k in range(5) for l in range(5))
UNIT_PHASES = tuple(shift(ONE, i) for i in range(5))
REFS, RECEIVERS = (1, 5), (0, 4)


def ready(key):
    b, k, l = key
    field = []
    for r, d in zip((scale(W, b), scale(W, 1 - b)), (UNIT_PHASES[k], UNIT_PHASES[l])):
        field.extend(((negate(d), d, r, ZERO), (d, negate(d), TWO, negate(J)),
                      (ZERO, ZERO, ZERO, ZERO), (ZERO, ZERO, ONE, ZERO)))
    return 0, tuple(field)


def read_ready(state, roster):
    if state not in roster:
        return None
    p, field = state
    bit, remainder = divmod(trace_account(field[0][CLK]), 5)
    label = bit, UNIT_PHASES.index(field[1][0]), UNIT_PHASES.index(field[5][0])
    require(p == 0 and remainder == 0 and ready(label) == state, "complete ready reader")
    return label


def digest(value):
    wire = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return sha256(wire.encode("ascii")).hexdigest()


def wire_account(account):
    return (*map(four_coefficients, account[:3]), account[3])


def wire_contacts(contacts):
    return [(*edge[:5], four_coefficients(edge[5]), edge[6]) for edge in contacts]


def cut_prediction(high, t):
    """CLK, pulse and phase count from the two fixed column schedules."""
    if high:
        cycles, v = divmod(t, 10)
        rotations = 4 * cycles + sum(i <= v for i in (1, 5, 7, 9))
        if v < 2:
            clock = W, TWO, ZERO, ONE
        elif v < 4:
            clock = W, (ONE if v == 2 else J), W, ONE
        else:
            power = shift(ONE, 2 * (v // 2))
            clock = W, add(ONE, power), subtract(ONE, power), ONE
        return clock, v == 2, rotations

    cycles, phase = divmod(t, 18)
    rotations = 8 * cycles + sum(i <= phase for i in (1, 3, 5, 7, 9, 13, 15, 17))
    reflected, u = divmod(phase, 9)
    if u == 0:
        clock = ZERO, TWO, ZERO, ONE
    elif u < 3:
        clock = W, (ONE if u == 1 else J), ZERO, ONE
    else:
        power = shift(ONE, 2 * ((u + 1) // 2))
        clock = subtract(ONE, power), add(ONE, power), ZERO, ONE
    if reflected:
        clock = clock[2], clock[1], clock[0], clock[3]
    return clock, u == 1, rotations


def predicted_cut(key, t):
    b, k, l = key
    field, tags = [], []
    for high, phase in zip((b, 1 - b), (k, l)):
        clk, busy, rotations = cut_prediction(high, t)
        was_busy = t > 0 and cut_prediction(high, t - 1)[1]
        a = shift(ONE, phase + 2 * rotations)
        partner = by_j_unit(a) if busy else a
        field.extend(((negate(a), a, clk[0], ZERO),
                      (partner, negate(partner), clk[1], negate(ONE if busy else J)),
                      (ZERO, ZERO, clk[2], ZERO), (ZERO, ZERO, clk[3], ZERO)))
        tags.extend((0, int(busy) + 2 * int(was_busy), 0, 0))
    return (t % 2, tuple(field)), tuple(tags)


def column_sums(field):
    return tuple((total(word for cell in field[i:i + 4] for word in cell[:2]),
                  total(word for cell in field[i:i + 4] for word in cell[2:]))
                 for i in (0, 4))


def audit_cut(field, columns, label):
    require(len(field) == 8 and all(len(cell) == 4 for cell in field), (label, "field shape"))
    require(all(len(word) == 5 and word[-1] == 0 and
                all(type(value) is int for value in word) for cell in field for word in cell),
            (label, "canonical integral words"))
    require(accounts(field) == EXPECTED_ACCOUNT, (label, "complete account"))
    require(column_sums(field) == columns, (label, "column sums"))


def audit_links(before, post_c, edges, p, currents, label):
    links = []
    for edge in edges:
        rail, source, target = edge.rail, edge.first, edge.second
        old = before[source][rail], before[target][rail]
        new = post_c[source][rail], post_c[target][rail]
        admitted = all(x % 2 == 0 for x in subtract(*old))
        require(edge.admitted == admitted and (edge.first_before, edge.first_after) == (old[0], new[0]),
                (label, rail, source, "logged guard and endpoint"))
        require(contact(*old) == (*new, admitted) and
                contact(*new, backwards=True) == (*old, admitted), (label, rail, source, "C inverse"))
        require(add(*old) == add(*new), (label, rail, source, "C pair sum"))
        require(all((sum(b) - sum(a)) % 5 == 0 for a, b in zip(old, new)),
                (label, rail, source, "C endpoint residues"))
        dh = subtract(norm(new[1]), norm(old[1]))
        dq = trace_account(new[1]) - trace_account(old[1])
        require(subtract(norm(old[0]), norm(new[0])) == dh and
                trace_account(old[0]) - trace_account(new[0]) == dq,
                (label, rail, source, "C current balance"))
        if rail == CORR:
            require(new == old, (label, source, "fixed CORR contact"))
        slot = 8 * rail + source
        h, q = currents[slot]
        currents[slot] = add(h, dh), q + dq
        links.append((rail, source, target, int(admitted), int(old != new), dh, dq))
    links.sort(key=lambda edge: edge[:3])
    require(len(links) == 16 and tuple(edge[:3] for edge in links) == tuple(sorted(HOST.matchings[p])),
            (label, "complete oriented matching"))
    return links


def audit_scatter(post_c, post_b, tags, label):
    require(len(tags) == 8, (label, "B tag shape"))
    for i, (before, after, actual) in enumerate(zip(post_c, post_b, tags)):
        material = subtract(before[0], before[1])
        radiation = subtract(before[CLK], before[CORR])
        expected = 0
        if all(value % 2 == 0 for value in (*material, *radiation)):
            d, f = half(material), half(radiation)
            forward = d != ZERO and norm(f) == norm(by_j_unit(d))
            backward = f != ZERO and norm(d) == norm(by_j_unit(f))
            require(not (forward and backward), (label, i, "reciprocal guards are disjoint"))
            expected = int(forward) + 2 * int(backward)
        require(actual == expected, (label, i, "B guard"))
        require(accounts((before,)) == accounts((after,)), (label, i, "B site account"))
        if actual == 0:
            require(after == before, (label, i, "B0 identity"))
        else:
            material_step, radiation_step = ((by_j_unit, by_j_unit_inverse) if actual == 1
                                              else (by_j_unit_inverse, by_j_unit))
            require(subtract(after[0], after[1]) == material_step(material) and
                    subtract(after[CLK], after[CORR]) == radiation_step(radiation),
                    (label, i, "B reciprocal scaling"))
        require(collide(after) == (before, 3 - actual if actual else 0), (label, i, "B local inverse"))


def shift_material(field, k, l):
    return tuple((shift(cell[0], k if i < 4 else l), shift(cell[1], k if i < 4 else l),
                  cell[CLK], cell[CORR]) for i, cell in enumerate(field))


def trace_block(key, roster, native, base):
    b, k, l = key
    initial = ready(key)
    initial_cols = column_sums(initial[1])
    expected_cols = tuple((ZERO, subtract(add(integer(3), r), J))
                          for r in (scale(W, b), scale(W, 1 - b)))
    require(initial_cols == expected_cols, (key, "launch column accounts"))
    audit_cut(initial[1], initial_cols, (key, 0))
    require(sum(word != ZERO for cell in initial[1] for word in cell) == 15, (key, "launch stock"))
    if native:
        require(predicted_cut(key, 0)[0] == initial, (key, "initial prediction"))
    if base is not None:
        require(shift_material(ready((b, 0, 0))[1], k, l) == initial[1], (key, "initial covariance"))

    states, records, wire_records = [initial], [], []
    currents = [(ZERO, 0)] * 32
    event_counts = [0] * (6 if native else 3)
    for tick in range(1, 91):
        label = key, tick, ("native" if native else "NO_B")
        p, before = states[-1]
        if native:
            result = HOST.advance(before, p, record=True)
            post_c, after, tags, edges = result.post_c, result.field, result.branches, result.edges
            next_p = result.parity
            audit_scatter(post_c, after, tags, label)
            require(HOST.retreat(after, next_p) == (before, p, post_c), (label, "complete native inverse"))
            require(((next_p, after), tags) == predicted_cut(key, tick), (label, "literal native schedule"))
            if base is not None:
                base_p, base_c, base_b, base_tags, _ = base[tick - 1]
                require(p == base_p and tags == base_tags and post_c == shift_material(base_c, k, l) and
                        after == shift_material(base_b, k, l), (label, "independent phase covariance"))
        else:
            post_c, edges = HOST.transport(before, p, record=True)
            next_p, after, tags = 1 - p, post_c, None

        recovered, _ = HOST.transport(post_c, p, backwards=True)
        require(next_p == 1 - p and recovered == before, (label, "matching flip and C inverse"))
        require(HOST.transport(recovered, p)[0] == post_c, (label, "forward C after inverse"))
        audit_cut(post_c, initial_cols, (label, "post-C"))
        audit_cut(after, initial_cols, (label, "full"))
        contacts = audit_links(before, post_c, edges, p, currents, label)
        admitted = sum(edge[3] for edge in contacts)
        changed = sum(edge[4] for edge in contacts)
        counts = (admitted, 16 - admitted, changed)
        if native:
            counts += tuple(tags.count(i) for i in range(3))
        event_counts = [a + b for a, b in zip(event_counts, counts)]
        states.append((next_p, after))
        records.append((p, post_c, after, tags, contacts))
        wire_records.append((p, four_field(post_c), four_field(after) if native else None, tags,
                             wire_contacts(contacts)))

    require(currents == [(ZERO, 0)] * 32, (key, native, "every oriented bond integrates to zero"))
    report = {
        "key": key,
        "account": wire_account(accounts(initial[1])),
        "counts": event_counts,
        "history_sha256": digest(wire_records),
        "currents": [(four_coefficients(h), q) for h, q in currents],
    }
    if native:
        output = b, (k + 2 * b) % 5, (l + 2 * (1 - b)) % 5
        hits = [(i, *read_ready(state, roster)) for i, state in enumerate(states) if i and state in roster]
        require(hits == [(90, *output)], (key, "first ready and output map"))
        require(event_counts == [770, 670, 247, 682, 19, 19], (key, "complete native census"))
        report.update({
            "states": [(p, four_field(field)) for p, field in states],
            "ready_hits": hits,
            "output_key": read_ready(states[-1], roster),
            "post_c1": four_field(records[0][1]),
            "post_c3": four_field(records[2][1]),
            "first_tags": [record[3] for record in records[:3]],
            "c3_contacts": wire_contacts(records[2][-1]),
        })
    else:
        require(states[-1] == initial, (key, "NO_B identity at 90"))
        report["endpoint"] = states[-1][0], four_field(states[-1][1])
    return report, states, records


def paired_controls(k, l, traces):
    left, right = (traces[b, k, l] for b in (0, 1))
    left_states, left_records = left
    right_states, right_records = right
    a, b = left_records[0][1], right_records[0][1]
    differences = [(i, rail) for i, (u, v) in enumerate(zip(a, b))
                   for rail, (left_word, right_word) in enumerate(zip(u, v)) if left_word != right_word]
    require(differences == [(i, CLK) for i in REFS], (k, l, "post-C1 complete difference"))

    reference_words = [tuple(field[i][CLK] for i in REFS) for field in (a, b)]
    first_tags = [tuple(records[0][3][i] for i in REFS) for records in (left_records, right_records)]
    require(reference_words == [(J, TWO), (TWO, J)] and first_tags == [(1, 0), (0, 1)],
            (k, l, "acquired reference and B1"))
    left_field, right_field = left_states[2][1], right_states[2][1]
    common = tuple(left_field[i] for i in RECEIVERS)
    require(common == tuple(right_field[i] for i in RECEIVERS) and left_states[2][0] == right_states[2][0] == 0,
            (k, l, "same complete receiver cells and matching"))

    site_account = ZERO, ZERO, add(TWO, scale(THETA, 2)), 10
    flags, receiver_after = [], []
    for bit, (states, records) in enumerate((left, right)):
        field = states[2][1]
        post_c3, links = records[2][1], records[2][-1]
        admitted, result = [], []
        for x, phase in enumerate((k, l)):
            source, partner = RECEIVERS[x], REFS[x]
            normal = shift(ONE, phase + 2)
            allow = (bit, 1 - bit)[x] == 0
            paid = (normal, negate(normal), J, negate(J))
            if not allow:
                scaled = by_j_unit(normal)
                paid = scaled, negate(scaled), ONE, negate(ONE)
            require(field[source] == (negate(normal), normal, W, ZERO), (k, l, bit, x, "C3 receiver"))
            require(field[partner] == paid and accounts((paid,)) == site_account,
                    (k, l, bit, x, "C3 paid reference site"))
            material_edges = [edge for edge in links if edge[:3] in ((0, source, partner), (1, source, partner))]
            require(len(material_edges) == 2 and all(edge[3] == edge[4] == int(allow) for edge in material_edges),
                    (k, l, bit, x, "C3 native material contacts"))
            outcome = negate(shift(normal, 2) if allow else normal)
            require(post_c3[source][:2] == (outcome, negate(outcome)), (k, l, bit, x, "C3 written phase"))
            admitted.append(material_edges[0][3])
            result.append(four_coefficients(post_c3[source][0]))
        flags.append(admitted)
        receiver_after.append(result)

    return {
        "phases": (k, l),
        "post_c1_difference_slots": differences,
        "references": [tuple(map(four_coefficients, row)) for row in reference_words],
        "b1_tags": first_tags,
        "receivers_before_c3": four_field(common),
        "reference_site_account": wire_account(site_account),
        "admitted_c3": flags,
        "receiving_material_after_c3": receiver_after,
    }


def isolated_control():
    j_inverse = by_j_unit_inverse(ONE)
    theta, theta_inverse = norm(J), norm(j_inverse)
    product = total(scale(shift(theta, i), coefficient) for i, coefficient in enumerate(theta_inverse))
    require(by_j_unit(j_inverse) == ONE and theta == THETA and product == ONE, "unit norm inverse")
    gaps = J, ONE
    final_gaps = by_j_unit_inverse(gaps[0]), by_j_unit(gaps[1])
    start_norms = tuple(map(norm, gaps))
    final_norms = tuple(map(norm, final_gaps))
    conserved = add(ONE, theta)
    require(gaps == final_gaps[::-1] and start_norms == (theta, ONE) and final_norms == (ONE, theta),
            "unequal-norm material swap")
    require(add(*start_norms) == conserved == add(*final_norms), "unequal-norm conserved sum")
    return {
        "theta": four_coefficients(theta),
        "theta_inverse": four_coefficients(theta_inverse),
        "initial_norms": tuple(map(four_coefficients, start_norms)),
        "exponents": (-1, 1),
        "final_norms": tuple(map(four_coefficients, final_norms)),
        "total_norm": four_coefficients(conserved),
    }


def run():
    roster = {ready(key) for key in READY_LABELS}
    require(len(roster) == 50 and all(read_ready(ready(key), roster) == key for key in READY_LABELS),
            "50 complete prepared inputs")
    traces, bases = {}, {}
    native_runs, no_b_runs = [], []
    for key in READY_LABELS:
        b, k, l = key
        native_report, states, records = trace_block(key, roster, True, bases.get(b))
        if k == l == 0:
            bases[b] = records
        traces[key] = states[:3], records[:3]
        no_b_report, _, _ = trace_block(key, roster, False, None)
        native_runs.append(native_report)
        no_b_runs.append(no_b_report)
    return {
        "native": native_runs,
        "no_b": no_b_runs,
        "causality": [paired_controls(k, l, traces) for k in range(5) for l in range(5)],
        "isolated_control": isolated_control(),
    }
