# SPDX-License-Identifier: Apache-2.0
"""Independent two-axis H3 audit from the frozen mathematical preparation."""

from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
import json

from blind_core import (
    J, ONE, ZERO, Tick, Torus, accounts, add, by_j_unit,
    by_j_unit_inverse, collide, contact, four_coefficients, four_field,
    integer, negate, norm, scale, shift, subtract, total, trace_account,
)


HOST = Torus(4, 4)
PROFILE = (1, 0, -1, 0)
RHO = shift(ONE, 2)
D = subtract(ONE, RHO)
EDGE_NORM = norm(D)
DELTA = subtract(shift(ONE, 4), shift(ONE, 6))
STOCK = {"ONE": ONE, "J2": by_j_unit(J),
         "INVJ2": by_j_unit_inverse(by_j_unit_inverse(ONE))}
TAGS = {"ONE": (0, 1, 2, 2, 1), "J2": (0, 2, 0, 0, 2),
        "INVJ2": (0, 0, 1, 1, 0)}
WINDINGS = {"ONE": (5, -5, 5, -5, 5), "J2": (-5, 5, 5, 5, -5),
            "INVJ2": (15, 15, -15, 15, 15)}
BLACK = frozenset(i for i, (x, y) in enumerate(HOST.sites) if (x + y) % 2)
AXES = ("x", "y")
LABELS = (("d1", "ONE"), ("dJ2", "J2"), ("dI2", "INVJ2"))


@dataclass(frozen=True)
class Motion:
    source: int
    target: int
    rail: int
    admitted: bool
    linear: tuple
    hermitian: tuple
    scalar: int
    changed: bool

    @property
    def axis(self):
        return "x" if self.rail == 3 else "y"


@dataclass(frozen=True)
class Stage:
    old: tuple
    parity: int
    tick: Tick
    currents: tuple


def stock_expected(label):
    amount = add(integer(128), scale(norm(STOCK[label]), 32))
    return ZERO, ZERO, amount, 320 if label == "ONE" else 480


def seed(label, phase, variant=None):
    material = STOCK[label]
    cells = []
    for x, y in HOST.sites:
        x_phase = phase + 2 * (variant == "H" and y == 1)
        y_phase = phase + 1 + 2 * (variant == "V" and x == 1)
        clk = add(integer(-2 * PROFILE[x]), scale(shift(ONE, 2 * y_phase), 2 * PROFILE[y]))
        corr = add(scale(RHO, -2 * PROFILE[y]), scale(shift(ONE, 2 * x_phase), 2 * PROFILE[x]))
        cells.append((material, negate(material), clk, corr))
    return tuple(cells)


def mixed_field(label, phase, parity):
    j_r = shift(J, 2 * phase)
    d_r = scale(shift(D, 2 * phase), (-1) ** parity)
    mixed = (j_r, d_r, negate(j_r), negate(d_r))
    material = STOCK[label]
    return tuple((material, negate(material),
                  add(integer(-2 * PROFILE[x]), shift(mixed[y], 2)),
                  add(scale(RHO, -2 * PROFILE[y]), mixed[x]))
                 for x, y in HOST.sites)


def evolve(field, parity, no_b):
    if no_b:
        post_c, edges = HOST.transport(field, parity, record=True)
        tick = Tick(post_c, post_c, 1 - parity, (0,) * len(field), edges)
        assert HOST.transport(post_c, parity, backwards=True)[0] == field
    else:
        tick = HOST.advance(field, parity, record=True)
        assert HOST.retreat(tick.field, tick.parity) == (field, parity, tick.post_c)
    assert tick.parity == 1 - parity
    assert accounts(field) == accounts(tick.post_c) == accounts(tick.field)

    motions = []
    h_delta = [ZERO] * len(field)
    q_delta = [0] * len(field)
    matching = set()
    for edge in tick.edges:
        rail, source, target = edge.rail, edge.first, edge.second
        key = rail, source, target
        assert key not in matching
        matching.add(key)
        before_source, before_target = field[source][rail], field[target][rail]
        after_source, after_target = tick.post_c[source][rail], tick.post_c[target][rail]
        assert (edge.first_before, edge.first_after) == (before_source, after_source)
        assert edge.admitted == all(x % 2 == 0 for x in subtract(before_source, before_target))
        delta = subtract(after_target, before_target)
        h = subtract(norm(after_target), norm(before_target))
        q = trace_account(after_target) - trace_account(before_target)
        assert subtract(before_source, after_source) == delta
        assert subtract(norm(before_source), norm(after_source)) == h
        assert trace_account(before_source) - trace_account(after_source) == q
        assert q % 5 == 0 and 5 * h[0] - sum(h) == 2 * q
        changed = before_source != after_source or before_target != after_target
        assert edge.admitted or not changed
        motions.append(Motion(source, target, rail, edge.admitted, delta, h, q, changed))
        h_delta[source] = subtract(h_delta[source], h)
        h_delta[target] = add(h_delta[target], h)
        q_delta[source] -= q
        q_delta[target] += q
    assert matching == set(HOST.matchings[parity])
    for site, (a, c, b) in enumerate(zip(field, tick.post_c, tick.field, strict=True)):
        assert subtract(total(map(norm, c)), total(map(norm, a))) == h_delta[site]
        assert total(map(norm, c)) == total(map(norm, b))
        assert sum(map(trace_account, b)) - sum(map(trace_account, a)) == q_delta[site]
    return Stage(field, parity, tick, tuple(motions))


def ready_phase(field, family):
    return next((k for k, ready in enumerate(family) if ready == field), None)


def check_blocks(history, label, phase, parity):
    family = tuple(seed(label, k) for k in range(5))
    ready = family[phase]
    clock = 0
    blocks = []
    for _ in range(5):
        following = (phase + 1) % 5
        active = TAGS[label][following]
        first, second = history[clock:clock + 2]
        assert (first.old, first.parity) == (ready, parity)
        assert first.tick.post_c == mixed_field(label, phase, parity)
        assert first.tick.post_c == first.tick.field
        assert first.tick.branches == (0,) * len(ready)
        assert ready_phase(first.tick.field, family) is None
        assert second.old == first.tick.field and second.parity == 1 - parity
        assert second.tick.post_c == family[following]
        assert second.tick.branches == tuple(active if i in BLACK else 0 for i in range(len(ready)))
        for stage in (first, second):
            assert len(stage.currents) == 32 and all(e.admitted for e in stage.currents)
            assert sum(e.changed for e in stage.currents) == 16
            assert all(e.changed == (e.rail >= 2) for e in stage.currents)
        wait_changes = []
        if active:
            wait = history[clock + 2]
            assert ready_phase(second.tick.field, family) is None
            assert wait.old == second.tick.field and wait.parity == parity
            assert wait.tick.post_c == wait.old and wait.tick.field == family[following]
            assert wait.tick.branches == tuple(3 - active if i in BLACK else 0 for i in range(len(ready)))
            changed = {(i, rail) for i in range(len(ready)) for rail in range(4)
                       if second.tick.field[i][rail] != second.tick.post_c[i][rail]}
            assert changed == {(i, rail) for i in BLACK for rail in range(4)}
            assert all(any(value % 2 for value in subtract(second.tick.field[i][rail],
                                                            second.tick.post_c[i][rail]))
                       for i, rail in changed)
            assert len(wait.currents) == 32
            for edge in wait.currents:
                assert (edge.source, edge.rail) in changed or (edge.target, edge.rail) in changed
                assert not edge.admitted and not edge.changed
                assert (edge.linear, edge.hermitian, edge.scalar) == (ZERO, ZERO, 0)
            wait_changes = sorted(changed)
            assert wait.tick.parity == 1 - parity
        else:
            assert second.tick.field == family[following] and second.tick.parity == parity
        length = 2 + bool(active)
        blocks.append({"from_phase": phase, "to_phase": following, "initial_bit": parity,
                       "start_tick": clock, "end_tick": clock + length,
                       "first_B_tag_at_black_sites": active,
                       "changed_slots": wait_changes})
        ready, phase = family[following], following
        clock += length
        parity ^= bool(active)
    assert clock == len(history)
    return blocks


def axis_bonds():
    return tuple((axis, HOST.index(x, y),
                  HOST.index(x + (axis == "x"), y + (axis == "y")))
                 for axis in AXES for x, y in HOST.sites)


def current_summary(history):
    bonds = axis_bonds()
    counts = {(axis, source): [0, ZERO, ZERO] for axis, source, _ in bonds}
    branches = Counter()
    admissions = changes = 0
    exchange_sites = set()
    for stage in history:
        branches.update(stage.tick.branches)
        for site, (c, b) in enumerate(zip(stage.tick.post_c, stage.tick.field, strict=True)):
            if c[2] != b[2] and c[3] != b[3]:
                assert stage.tick.branches[site] != 0
                exchange_sites.add(site)
        for edge in stage.currents:
            admissions += edge.admitted
            changes += edge.changed
            values = counts[edge.axis, edge.source]
            values[0] += edge.scalar
            values[1] = add(values[1], edge.hermitian)
            values[2] = add(values[2], edge.linear)
    scalar = [counts[axis, source][0] for axis, source, _ in bonds]
    ring = [counts[axis, source][1] for axis, source, _ in bonds]
    linear = [counts[axis, source][2] for axis, source, _ in bonds]
    cuts_q, cuts_h = {}, {}
    for axis, coordinate in (("x", 0), ("y", 1)):
        cuts_q[axis] = [sum(counts[axis, source][0] for source, site in enumerate(HOST.sites)
                            if site[coordinate] == cut) for cut in range(4)]
        cuts_h[axis] = [total(counts[axis, source][1] for source, site in enumerate(HOST.sites)
                              if site[coordinate] == cut) for cut in range(4)]
    return scalar, ring, linear, cuts_q, cuts_h, branches, admissions, changes, exchange_sites


def graph_components(vertices, edges):
    neighbors = {vertex: set() for vertex in vertices}
    for left, right in edges:
        neighbors[left].add(right)
        neighbors[right].add(left)
    remaining = set(vertices)
    components = []
    while remaining:
        pending = [min(remaining)]
        visited = set(pending)
        while pending:
            vertex = pending.pop()
            unseen = neighbors[vertex] - visited
            pending.extend(sorted(unseen))
            visited.update(unseen)
        remaining.difference_update(visited)
        n_edges = sum(left in visited and right in visited for left, right in edges)
        components.append((tuple(sorted(visited)), n_edges))
    return components


def graph_audit(bond_scalars, exchange_sites):
    bonds = axis_bonds()
    carrying = [bond for bond, q in zip(bonds, bond_scalars, strict=True) if q]
    coarse_edges = [(source, target) for _, source, target in carrying]
    coarse = graph_components(tuple(range(16)), coarse_edges)
    assert [(len(vertices), edges) for vertices, edges in coarse] == [(16, 32)]
    assert exchange_sites == BLACK
    port_edges = [(2 * source + (axis == "x"), 2 * target + (axis == "x"))
                  for axis, source, target in carrying]
    port_edges.extend((2 * i, 2 * i + 1) for i in sorted(exchange_sites))
    ports = graph_components(tuple(range(32)), port_edges)
    assert [(len(vertices), edges) for vertices, edges in ports] == [(16, 20), (16, 20)]
    assert next(vertices for vertices, _ in ports if 0 in vertices) != next(
        vertices for vertices, _ in ports if 1 in vertices)
    loop_x = [(HOST.index(x, 0), HOST.index(x + 1, 0)) for x in range(4)]
    loop_y = [(HOST.index(0, y), HOST.index(0, y + 1)) for y in range(4)]
    if bond_scalars[0] < 0:
        loop_x = reverse_path(loop_x)
        loop_y = reverse_path(loop_y)
    word = loop_x + loop_y + reverse_path(loop_x) + reverse_path(loop_y)
    edge_set = {tuple(sorted(edge)) for edge in coarse_edges}
    assert all(tuple(sorted(edge)) in edge_set for edge in word)
    for left, right in zip(word, word[1:] + word[:1], strict=True):
        assert left[1] == right[0] and left != right[::-1]
    site_count = len(coarse[0][0])
    site_edges = coarse[0][1]
    graph = {"vertices": site_count, "edges": site_edges,
             "components": len(coarse), "cycle_rank": site_edges - site_count + 1}
    port_graph = {"vertices": sum(len(v) for v, _ in ports),
                  "edges": sum(e for _, e in ports),
                  "components": [{"vertices": v, "edges": e, "cycle_rank": e - len(v) + 1}
                                 for v, e in ports]}
    return graph, port_graph


def reverse_path(path):
    return [(target, source) for source, target in reversed(path)]


def canonical_digest(value):
    encoded = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode("ascii")
    return sha256(encoded).hexdigest()


def rendered_account(account):
    matter, radiation, hermitian, scalar = account
    return four_coefficients(matter), four_coefficients(radiation), four_coefficients(hermitian), scalar


def trace_digest(initial, parity, history):
    records = [(parity, four_field(initial))]
    for stage in history:
        tick = stage.tick
        records.append((stage.parity, four_field(tick.post_c), tick.parity,
                        four_field(tick.field), tick.branches))
    return canonical_digest(records)


def one_orbit(label, material, phase, parity):
    first = seed(material, phase)
    ac = accounts(first)
    assert ac == stock_expected(material)
    field, p = first, parity
    history = []
    ready_family = tuple(seed(material, k) for k in range(5))
    ready_trace = [(0, phase, parity)]
    for elapsed in range(1, 17):
        stage = evolve(field, p, False)
        history.append(stage)
        field, p = stage.tick.field, stage.tick.parity
        k = ready_phase(field, ready_family)
        if k is not None:
            ready_trace.append((elapsed, k, p))
        if (field, p) == (first, parity):
            break
    active_count = sum(bool(t) for t in TAGS[material])
    assert (field, p) == (first, parity) and elapsed == 10 + active_count
    assert len({(stage.old, stage.parity) for stage in history}) == elapsed
    blocks = check_blocks(history, material, phase, parity)
    expected_ready = [(0, phase, parity)]
    for block in blocks:
        updated_bit = block["initial_bit"] ^ bool(block["first_B_tag_at_black_sites"])
        expected_ready.append((block["end_tick"], block["to_phase"], updated_bit))
    assert ready_trace == expected_ready

    scalar, ring, linear, cuts_q, cuts_h, branch, admits, changes, sites = current_summary(history)
    refused = 32 * elapsed - admits
    winding = WINDINGS[material][phase] * (-1) ** parity
    expected_ring = scale(EDGE_NORM, winding // 5)
    assert scalar == [winding] * 32
    assert ring == [expected_ring] * 32 and linear == [ZERO] * 32
    assert all(cuts_q[axis] == [4 * winding] * 4 for axis in AXES)
    assert all(cuts_h[axis] == [scale(expected_ring, 4)] * 4 for axis in AXES)
    assert (admits, refused, changes) == (320, 32 * active_count, 160)
    counted_branches = [branch[tag] for tag in range(3)]
    assert counted_branches == [160, 8 * active_count, 8 * active_count]
    graph, ports = graph_audit(scalar, sites)
    return {"case": (label, phase, parity), "account": rendered_account(ac),
            "period": elapsed, "ready": ready_trace, "c_counts": (admits, refused, changes),
            "b_counts": counted_branches, "bond_q": scalar,
            "bond_h": list(map(four_coefficients, ring)),
            "bond_word": list(map(four_coefficients, linear)), "active_sites": sorted(sites),
            "graph": graph, "ports": ports, "trace_sha256": trace_digest(first, parity, history)}


def first_three(field, no_b):
    result = []
    p = 0
    for _ in range(3):
        stage = evolve(field, p, no_b)
        result.append(stage)
        field, p = stage.tick.field, stage.tick.parity
    return result


def locate(stage, source, target, rail):
    return next((edge for edge in stage.currents
                 if (edge.source, edge.target, edge.rail) == (source, target, rail)), None)


def edge_record(stage, source, target, rail):
    edge = locate(stage, source, target, rail)
    if edge is None:
        return None
    c = stage.tick.post_c
    old = stage.old
    return {"admitted": edge.admitted, "dq": edge.scalar,
            "dh": four_coefficients(edge.hermitian), "delta": four_coefficients(edge.linear),
            "source_before": four_coefficients(old[source][rail]),
            "target_before": four_coefficients(old[target][rail]),
            "source_after": four_coefficients(c[source][rail]),
            "target_after": four_coefficients(c[target][rail])}


def trace_controls(history):
    return [{"b_tags": stage.tick.branches,
             "edges": [edge_record(stage, 0, 1, 2), edge_record(stage, 0, 4, 3)]}
            for stage in history]


def axis_words(field, axis):
    return tuple(cell[3:] if axis == "x" else cell[:3] for cell in field)


def axis_agreement(left, right, axis):
    for a, b in zip(left, right, strict=True):
        assert axis_words(a.old, axis) == axis_words(b.old, axis)
        assert axis_words(a.tick.post_c, axis) == axis_words(b.tick.post_c, axis)
        assert axis_words(a.tick.field, axis) == axis_words(b.tick.field, axis)
        assert tuple(e for e in a.currents if e.axis == axis) == tuple(e for e in b.currents if e.axis == axis)
    return True


def check_control_witnesses(native, no_b):
    base, h_case, v_case = native["base"], native["H"], native["V"]
    for history in native.values():
        assert history[0].tick.branches == (0,) * 16
    witnesses = ((h_case, "H", "y", 1, 2, EDGE_NORM, 5),
                 (v_case, "V", "x", 4, 3, negate(EDGE_NORM), -5))
    agreements = []
    for control, name, axis, target, rail, delta_h, delta_q in witnesses:
        assert axis_words(base[1].tick.post_c, axis) == axis_words(control[1].tick.post_c, axis)
        assert base[1].tick.branches[target] == 2 and control[1].tick.branches[target] == 0
        assert base[1].tick.branches[0] == control[1].tick.branches[0] == 0
        original = locate(base[2], 0, target, rail)
        altered = locate(control[2], 0, target, rail)
        assert original is not None and altered is not None
        assert not original.admitted and not original.changed
        assert (original.linear, original.hermitian, original.scalar) == (ZERO, ZERO, 0)
        assert altered.admitted and altered.changed and altered.linear != ZERO
        assert altered.hermitian == delta_h and altered.scalar == delta_q
        assert control[2].old[0][rail] != control[2].tick.post_c[0][rail]
        assert control[2].old[target][rail] != control[2].tick.post_c[target][rail]
        if name == "H":
            assert altered.linear == DELTA
        agreements.append(axis_agreement(no_b["base"], no_b[name], axis))
        counterfactual = locate(no_b[name][2], 0, target, rail)
        assert counterfactual is not None and counterfactual.admitted and counterfactual.scalar == delta_q
    return agreements


def controls():
    base = seed("J2", 0)
    key_variant = (("base", None), ("H", "H"), ("V", "V"))
    native, no_b, records = {}, {}, []
    initial_account = accounts(base)
    for name, variant in key_variant:
        field = seed("J2", 0, variant)
        assert accounts(field) == initial_account == stock_expected("J2")
        word_pairs = [(u, v) for a, b in zip(base, field, strict=True)
                      for u, v in zip(a, b, strict=True)]
        changed = {(i, j) for i, (a, b) in enumerate(zip(base, field, strict=True))
                   for j, (u, v) in enumerate(zip(a, b, strict=True)) if u != v}
        wanted = {"base": set(), "H": {(1, 3), (9, 3)}, "V": {(4, 2), (6, 2)}}
        assert changed == wanted[name]
        funding = {"same_slot_h": all(norm(u) == norm(v) for u, v in word_pairs),
                   "same_slot_q": all(trace_account(u) == trace_account(v) for u, v in word_pairs),
                   "same_slot_mod2": all(all(a % 2 == b % 2 for a, b in zip(u, v, strict=True))
                                         for u, v in word_pairs),
                   "same_slot_lambda": all(sum(u) % 5 == sum(v) % 5 for u, v in word_pairs)}
        assert all(funding.values())
        native[name] = first_three(field, False)
        no_b[name] = first_three(field, True)
        records.append({"case": name, "account": rendered_account(initial_account), **funding,
                        "native": trace_controls(native[name]), "no_b": trace_controls(no_b[name]),
                        "native_trace_sha256": trace_digest(field, 0, native[name]),
                        "no_b_trace_sha256": trace_digest(field, 0, no_b[name])})
    agreements = check_control_witnesses(native, no_b)
    return records, agreements, native["base"][1].tick.post_c


def apply_site_collision(field):
    cell, tag = collide(field[1])
    result = field[:1] + (cell,) + field[2:]
    assert accounts((field[1],)) == accounts((cell,))
    assert accounts(field) == accounts(result)
    undone, reciprocal = collide(cell)
    assert undone == field[1] and reciprocal == (3 - tag if tag else 0)
    return result, tag


def apply_vertical_contact(field, backwards=False):
    a, b = field[0][2], field[1][2]
    left, right, admitted = contact(a, b, backwards)
    out = list(field)
    out[0] = field[0][:2] + (left,) + field[0][3:]
    out[1] = field[1][:2] + (right,) + field[1][3:]
    result = tuple(out)
    assert add(a, b) == add(left, right)
    assert add(norm(a), norm(b)) == add(norm(left), norm(right))
    assert trace_account(a) + trace_account(b) == trace_account(left) + trace_account(right)
    assert contact(left, right, not backwards) == (a, b, admitted)
    assert accounts(field) == accounts(result)
    return result, admitted


def local_order(field):
    l_s, l_tag = apply_site_collision(field)
    v_s, v_admitted = apply_vertical_contact(field)
    lv, l_after_tag = apply_site_collision(v_s)
    vl, v_after_admitted = apply_vertical_contact(l_s)
    assert (l_tag, l_after_tag) == (2, 0)
    assert v_admitted and not v_after_admitted
    assert lv == v_s and vl == l_s and lv != vl
    assert subtract(lv[1][2], field[1][2]) == DELTA
    assert subtract(field[0][2], lv[0][2]) == DELTA
    assert vl[0][2] == field[0][2]
    start = lv
    undo_l, _ = apply_site_collision(start)
    undo_v, _ = apply_vertical_contact(undo_l, backwards=True)
    assert undo_l == v_s and undo_v == field
    forward_l, _ = apply_site_collision(undo_v)
    commutator, _ = apply_vertical_contact(forward_l)
    assert commutator == vl and commutator != start
    return {"S": canonical_digest(four_field(field)), "LV": canonical_digest(four_field(lv)),
            "VL": canonical_digest(four_field(vl)), "Y": canonical_digest(four_field(start)),
            "commutator": canonical_digest(four_field(commutator)),
            "source_before": four_coefficients(field[0][2]),
            "source_VL": four_coefficients(vl[0][2]), "source_LV": four_coefficients(lv[0][2]),
            "L_tags": (l_tag, l_after_tag), "V_admitted": (v_admitted, v_after_admitted),
            "account": rendered_account(accounts(field))}


def audit():
    all_orbits = [one_orbit(label, material, k, p) for label, material in LABELS
                  for k in range(5) for p in (0, 1)]
    controls_result, comparisons, reached_field = controls()
    return {"orbits": all_orbits, "controls": controls_result,
            "local_order": local_order(reached_field), "no_b_axis_agreement": comparisons}
