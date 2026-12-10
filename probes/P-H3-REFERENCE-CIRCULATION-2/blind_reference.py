#!/usr/bin/env python3
"""Independent exact reference-circulation comparison, frozen before execution."""

from hashlib import sha256
import json

from blind_core import (
    Case, J, J_INVERSE, ONE, ZERO, Tick, Torus, accounts, accumulate, add,
    by_j_unit, by_j_unit_inverse, collide, contact, edge_transfer, four_coefficients,
    four_field, integer, negate, norm, packet, require, scale, shift,
)


MAXIMUM = 64
PERIODS = {"ONE": 14, "J2": 12, "INVJ2": 12}
FIRST_BRANCH = {
    "ONE": (0, 1, 2, 2, 1),
    "J2": (0, 2, 0, 0, 2),
    "INVJ2": (0, 0, 1, 1, 0),
}
PHI = negate(add(shift(ONE, 2), shift(ONE, 3)))
CURRENT_H = add(integer(2), PHI)


def reference_field(host, material, phase):
    reference = (integer(-2), ZERO, integer(2), ZERO)
    peak = scale(shift(ONE, 2 * phase), 2)
    circulating = (peak, ZERO, negate(peak), ZERO)
    return tuple((material, negate(material), reference[x], circulating[x] if y == 0 else ZERO)
                 for x, y in host.sites)


def roster():
    host = Torus(4, 2)
    materials = (("ONE", ONE), ("J2", by_j_unit(J)), ("INVJ2", by_j_unit_inverse(J_INVERSE)))
    for label, material in materials:
        for phase in range(5):
            for bit in (0, 1):
                key = f"ref_{label}_k{phase}_p{bit}"
                case = Case(key, host, reference_field(host, material, phase), bit, MAXIMUM)
                yield case, label, material, phase


def alternate_tick(host, field, bit, mode):
    if mode == "NO_B":
        transported, edges = host.transport(field, bit, record=True)
        return Tick(transported, transported, 1 - bit, (0,) * len(field), edges)
    if mode == "NO_C":
        final, branches = zip(*(collide(cell) for cell in field))
        return Tick(field, final, 1 - bit, branches, ())
    return host.advance(field, bit, record=True)


def run(case, mode):
    host = case.host
    field, bit = case.initial, case.bit
    total_account = accounts(field)
    trace = sha256(packet(["INITIAL", 0, bit, four_field(field)]))
    cuts = [[0] * host.nx, [0] * host.ny, [ZERO] * host.nx, [ZERO] * host.ny]
    branch_counts = [0, 0, 0]
    admitted = 0
    changed = 0
    returned = None
    steps = []
    for elapsed in range(1, case.maximum + 1):
        tick = alternate_tick(host, field, bit, mode)
        label = case.key, mode, elapsed
        require(accounts(tick.post_c) == accounts(tick.field) == total_account,
                (label, "both stage accounts"))
        if mode == "NATIVE":
            require(host.retreat(tick.field, tick.parity) == (field, bit, tick.post_c),
                    (label, "complete native inverse with its intermediate cut"))
        delta, admissions, changes = edge_transfer(host, field, tick, case.key, elapsed)
        cuts = accumulate(cuts, delta)
        admitted += admissions
        changed += changes
        for tag in tick.branches:
            branch_counts[tag] += 1
        trace.update(packet(["C", elapsed, bit, four_field(tick.post_c)]))
        trace.update(packet(["B", elapsed, tick.parity, four_field(tick.field)]))
        steps.append((field, bit, tick, delta))
        field, bit = tick.field, tick.parity
        if (field, bit) == (case.initial, case.bit):
            returned = elapsed
            require(all(len(set(axis)) == 1 for axis in cuts), (label, "parallel full cut totals"))
            break

    descriptor = {
        "nx": host.nx,
        "ny": host.ny,
        "initial_bit": case.bit,
        "max_ticks": case.maximum,
        "initial_account": [*(four_coefficients(word) for word in total_account[:3]), total_account[3]],
        "executed_ticks": elapsed,
        "return_tick": returned,
        "trajectory_sha256": trace.hexdigest(),
        "endpoint_sha256": sha256(packet([four_field(field), bit])).hexdigest(),
        "branch_counts": branch_counts,
        "horizontal_q_cuts": cuts[0],
        "vertical_q_cuts": cuts[1],
        "horizontal_h_cuts": [four_coefficients(word) for word in cuts[2]],
        "vertical_h_cuts": [four_coefficients(word) for word in cuts[3]],
        "admitted_C_pairs": admitted,
        "changed_C_pairs": changed,
    }
    return descriptor, steps


def audit_block(case, label, material, phase, cursor, steps):
    host = case.host
    start, bit, first, first_cuts = steps[cursor]
    require(start == reference_field(host, material, phase), (case.key, "literal ready cut", phase))
    e = (phase + 1) % 5
    desired = reference_field(host, material, e)
    tag = FIRST_BRANCH[label][e]
    _, _, second, second_cuts = steps[cursor + 1]
    require(first.field == first.post_c and not any(first.branches),
            (case.key, phase, "first stage refuses B"))
    require(all(any(entry % 2 for entry in first.post_c[host.index(x, 0)][3]) for x in range(4)),
            (case.key, phase, "first-C circulating words are odd"))
    require(all(first.post_c[site][:3] == start[site][:3] for site in range(len(start))),
            (case.key, phase, "first-C vertical rails fixed"))
    require(second.post_c == desired, (case.key, phase, "two matching C stages advance the phase"))
    expected_tags = tuple(tag if y == 0 and x in (0, 2) else 0 for x, y in host.sites)
    require(second.branches == expected_tags, (case.key, phase, "actual phase selects B at peak sites"))

    orientation = 1 if bit == 0 else -1
    block_cuts = accumulate(first_cuts, second_cuts)
    require(block_cuts == [[5 * orientation] * 4, [0] * 2,
                           [scale(CURRENT_H, orientation)] * 4, [ZERO] * 2],
            (case.key, phase, "scalar and Hermitian current on every block cut"))

    if tag == 0:
        require(second.field == desired and second.parity == bit, (case.key, phase, "quiet block return"))
        return cursor + 2, orientation

    require(second.field != desired, (case.key, phase, "active B leaves the ready carrier"))
    _, _, third, third_cuts = steps[cursor + 2]
    require(third.post_c == second.field and third.field == desired and third.parity == 1 - bit,
            (case.key, phase, "third C fixes and B restores a ready field"))
    require(third_cuts == ([0] * 4, [0] * 2, [ZERO] * 4, [ZERO] * 2),
            (case.key, phase, "the reciprocal tick has zero spatial current"))
    require(third.branches == tuple(3 - item if item else 0 for item in expected_tags),
            (case.key, phase, "reciprocal tags"))
    causal_contacts = 0
    for edge in third.edges:
        x, y = host.sites[edge.first]
        if edge.rail == 3 and y == 0:
            require(not edge.admitted, (case.key, phase, "next carrying bond refuses after B", x))
            a, b = desired[edge.first][3], desired[edge.second][3]
            left, right, admitted = contact(a, b)
            require(admitted and (left, right) != (a, b),
                    (case.key, phase, "same carrying bond would admit and move without B", x))
            causal_contacts += 1
        if edge.rail < 3 and x in (0, 2):
            require(not edge.admitted, (case.key, phase, "altered vertical rail refuses", x, edge.rail))
    require(causal_contacts == 2, (case.key, phase, "both causal horizontal contacts counted"))
    return cursor + 3, orientation


def native_audit(case, label, material, initial_phase, descriptor, steps):
    require(descriptor["return_tick"] == PERIODS[label], (case.key, "least complete period"))
    account = (ZERO, ZERO, add(integer(24), scale(norm(material), 16)), 80 if label == "ONE" else 160)
    require(accounts(case.initial) == account, (case.key, "complete preparation accounts"))
    cursor = 0
    winding_factor = 0
    for offset in range(5):
        cursor, orientation = audit_block(case, label, material, (initial_phase + offset) % 5, cursor, steps)
        winding_factor += orientation
    require(cursor == len(steps) == PERIODS[label], (case.key, "five first-ready blocks"))
    expected_pairs = 8 if label == "ONE" else 4
    require(descriptor["branch_counts"][1:] == [expected_pairs, expected_pairs],
            (case.key, "active reciprocal branch counts"))
    require(descriptor["horizontal_q_cuts"] == [5 * winding_factor] * 4
            and descriptor["horizontal_h_cuts"] == [four_coefficients(scale(CURRENT_H, winding_factor))] * 4
            and descriptor["vertical_q_cuts"] == [0] * 2
            and descriptor["vertical_h_cuts"] == [four_coefficients(ZERO)] * 2,
            (case.key, "five block winding"))


def control_audit(case, label, phase, mode, descriptor, steps):
    if mode == "NO_B":
        orientation = 1 if case.bit == 0 else -1
        require(descriptor["return_tick"] == 10 and descriptor["branch_counts"][1:] == [0, 0],
                (case.key, mode, "least control return"))
        require(descriptor["horizontal_q_cuts"] == [25 * orientation] * 4
                and descriptor["horizontal_h_cuts"] == [four_coefficients(scale(CURRENT_H, 5 * orientation))] * 4
                and descriptor["vertical_q_cuts"] == [0] * 2
                and descriptor["vertical_h_cuts"] == [four_coefficients(ZERO)] * 2,
                (case.key, mode, "unaltered direction and complete control winding"))
    else:
        require(descriptor["return_tick"] == 2 and descriptor["admitted_C_pairs"] == 0
                and descriptor["changed_C_pairs"] == 0,
                (case.key, mode, "two-tick parity return with C removed"))
        require(not any(descriptor["horizontal_q_cuts"] + descriptor["vertical_q_cuts"])
                and not any(any(word) for word in descriptor["horizontal_h_cuts"] + descriptor["vertical_h_cuts"]),
                (case.key, mode, "no spatial current without C"))
        require((steps[0][2].field != case.initial) == bool(FIRST_BRANCH[label][phase]),
                (case.key, mode, "initial-phase branch distinguishes active and quiet odd cuts"))


def audit():
    descriptors = {}
    for case, label, material, phase in roster():
        descriptor, steps = run(case, "NATIVE")
        native_audit(case, label, material, phase, descriptor, steps)
        descriptors[case.key] = descriptor
    require(len(descriptors) == 30, "exact native roster")
    require(descriptors["ref_J2_k0_p0"]["horizontal_q_cuts"] == [-5] * 4
            and descriptors["ref_J2_k1_p0"]["horizontal_q_cuts"] == [5] * 4,
            "same-bit opposite completed winding by changing only phase")
    phase_zero, phase_one = reference_field(Torus(4, 2), by_j_unit(J), 0), reference_field(Torus(4, 2), by_j_unit(J), 1)
    require(accounts(phase_zero) == accounts(phase_one), "same-bit phase pair complete accounts")
    require(all(norm(a) == norm(b) and sum(a) % 5 == sum(b) % 5
                for zero_cell, one_cell in zip(phase_zero, phase_one) for a, b in zip(zero_cell, one_cell)),
            "same-bit phase pair pointwise norm and ramified residue")
    return descriptors


def controls():
    descriptors = {}
    for case, label, _, phase in roster():
        descriptors[case.key] = {}
        for mode in ("NO_B", "NO_C"):
            descriptor, steps = run(case, mode)
            control_audit(case, label, phase, mode, descriptor, steps)
            descriptors[case.key][mode] = descriptor
    require(len(descriptors) == 30 and sum(map(len, descriptors.values())) == 60, "exact control roster")
    return descriptors


if __name__ == "__main__":
    print(json.dumps({"native": audit(), "controls": controls()}, sort_keys=True, separators=(",", ":")))
