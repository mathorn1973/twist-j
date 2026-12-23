#!/usr/bin/env python3
"""Independent product-panel audit in the five-circular-coefficient engine."""

from collections import Counter
from dataclasses import dataclass
from itertools import product

from blind_core import (
    J,
    ONE,
    ZERO,
    Torus,
    accounts,
    add,
    by_j_unit,
    edge_transfer,
    four_field,
    integer,
    negate,
    norm,
    require,
    scale,
    shift,
    subtract,
    trace_account,
)


HOST = Torus(4, 4)
PHI = negate(add(shift(ONE, 2), shift(ONE, 3)))
UNIT_CURRENT = add(integer(2), PHI)
PROFILE = (1, 0, -1, 0)


@dataclass(frozen=True)
class Panel:
    name: str
    m: int
    n: int
    sentinel: int | None
    initial: tuple
    owners: tuple
    totals: tuple
    components: tuple
    counts: tuple


def vertical_source(phase):
    if phase == 0:
        return ZERO, integer(2), ZERO
    rho_power = shift(ONE, 2 * (phase if phase < 5 else phase - 4))
    end = subtract(ONE, rho_power)
    middle = add(ONE, rho_power)
    return (end, middle, ZERO) if phase < 5 else (ZERO, middle, end)


def nine_five_field(c, n, k):
    source = (*vertical_source(n), integer(c))
    unit = shift(integer(2), 2 * k)
    return tuple(
        (ZERO, ZERO, source[y] if x == 0 else ZERO,
         scale(unit, PROFILE[x]) if y == 0 else ZERO)
        for x, y in HOST.sites
    )


def seven_six_field():
    seed = []
    stock_y = by_j_unit(J)
    for x, y in HOST.sites:
        d = ZERO
        if (x + y) % 2:
            d = stock_y if x % 2 else ONE
        clk = add(integer(-2 * PROFILE[x]), shift(integer(2 * PROFILE[y]), 2))
        corr = add(shift(integer(-2 * PROFILE[y]), 2), integer(2 * PROFILE[x]))
        seed.append((d, negate(d), clk, corr))
    return tuple(seed)


def panels():
    for c, admissions, refusals in ((0, 2800, 80), (1, 2750, 130)):
        yield Panel(
            f"NINE_FIVE_C{c}", 9, 5, c, nine_five_field(c, 0, 0),
            ((-1, -1, 0, 1),) * len(HOST.sites),
            (ZERO, integer(2 + c), integer(12 + c * c), 24 + 2 * c * c),
            ((ZERO, integer(2 + c), integer(4 + c * c), 8 + 2 * c * c),
             (ZERO, ZERO, integer(8), 16)),
            (admissions, refusals, 230, 1440, 0, 0),
        )
    owners = []
    for x, y in HOST.sites:
        material = x % 2 if (x + y) % 2 else -1
        owners.append((material, material, x % 2, 1 - y % 2))
    yield Panel(
        "SEVEN_SIX", 7, 6, None, seven_six_field(), tuple(owners),
        (ZERO, ZERO, subtract(integer(176), scale(PHI, 24)), 328),
        ((ZERO, ZERO, integer(72), 144),
         (ZERO, ZERO, subtract(integer(104), scale(PHI, 24)), 184)),
        (1040, 1648, 1040, 1040, 152, 152),
    )


def project(panel, field, block):
    return tuple(
        tuple(word if owner == block else ZERO for word, owner in zip(cell, roles))
        for cell, roles in zip(field, panel.owners)
    )


def check_isolation(panel, tick):
    for edge in tick.edges:
        first_owner = panel.owners[edge.first][edge.rail]
        second_owner = panel.owners[edge.second][edge.rail]
        require(first_owner == second_owner or not edge.admitted,
                (panel.name, "cross-block contact", edge))
    for site, tag in enumerate(tick.branches):
        if tag:
            owners = set(panel.owners[site])
            require(len(owners) == 1 and -1 not in owners,
                    (panel.name, "cross-block B", site))


def check_accounts(panel, field, label):
    require(accounts(field) == panel.totals, (label, "complete account"))
    for block, expected in enumerate(panel.components):
        require(accounts(project(panel, field, block)) == expected,
                (label, "block account", block))
    for cell, roles in zip(field, panel.owners):
        require(all(word == ZERO for word, owner in zip(cell, roles) if owner < 0),
                (label, "unowned stock changed"))


def contact_entry(old, tick, edge):
    rail, source, target = edge.rail, edge.first, edge.second
    before, after = old[target][rail], tick.post_c[target][rail]
    gain_h = subtract(norm(after), norm(before))
    gain_q = trace_account(after) - trace_account(before)
    changed = (edge.first_before, before) != (edge.first_after, after)
    return rail, source, target, int(edge.admitted), int(changed), gain_h[:4], gain_q


def physical_bonds():
    for rail in range(4):
        for source, (x, y) in enumerate(HOST.sites):
            target = HOST.index(x + 1, y) if rail == 3 else HOST.index(x, y + 1)
            yield rail, source, target


def check_currents(panel, currents):
    for (rail, source, target), (h, q) in currents.items():
        x, y = HOST.sites[source]
        if panel.sentinel is not None:
            factor = 45 if rail == 3 and y == 0 else 0
        elif rail >= 2:
            factor = 6 if panel.owners[source][rail] == 0 else -7
        else:
            factor = 0
        require((h, q) == (scale(UNIT_CURRENT, factor), 5 * factor),
                (panel.name, "integrated current", rail, source, target))
    if panel.sentinel is None:
        for horizontal, cut_index in product((False, True), range(4)):
            cut = sum(q for (rail, source, _), (_, q) in currents.items()
                      if (rail == 3) == horizontal
                      and HOST.sites[source][0 if horizontal else 1] == cut_index)
            require(cut == -10, (panel.name, "full cut current", horizontal, cut_index))


def build_orbit(panel, period):
    states = [(panel.initial, 0)]
    recorded_ticks = []
    contacts_by_tick = []
    currents = {key: (ZERO, 0) for key in physical_bonds()}
    admissions = 0
    changes = 0
    branch_counts = Counter()
    check_accounts(panel, panel.initial, (panel.name, 0))
    for t in range(period):
        field, bit = states[t]
        tick = HOST.advance(field, bit, record=True)
        label = panel.name, t + 1
        check_accounts(panel, tick.post_c, (label, "post C"))
        check_accounts(panel, tick.field, (label, "post B"))
        check_isolation(panel, tick)
        require(HOST.retreat(tick.field, tick.parity) == (field, bit, tick.post_c),
                (label, "inverse"))
        _, admitted, changed = edge_transfer(HOST, field, tick, panel.name, t + 1)
        admissions += admitted
        changes += changed
        branch_counts.update(tick.branches)
        contacts = sorted(contact_entry(field, tick, edge) for edge in tick.edges)
        require(len(contacts) == 32, (label, "complete contact roster"))
        for rail, source, target, _, _, h, q in contacts:
            old_h, old_q = currents[rail, source, target]
            currents[rail, source, target] = add(old_h, (*h, 0)), old_q + q
        if panel.sentinel is not None:
            for rail, source, _, _, _, h, q in contacts:
                active = rail == 3 and HOST.sites[source][1] == 0
                if active:
                    require((h, q) == (UNIT_CURRENT[:4], 5), (label, "horizontal passage"))
        contacts_by_tick.append((bit, four_field(tick.post_c), four_field(tick.field),
                                 tick.branches, contacts))
        recorded_ticks.append(tick)
        states.append((tick.field, tick.parity))
    require(states[-1] == states[0] and len(set(states[:-1])) == period,
            (panel.name, "least complete period"))
    counts = (admissions, 32 * period - admissions, changes,
              *(branch_counts[tag] for tag in range(3)))
    require(counts == panel.counts, (panel.name, "counts", counts))
    check_currents(panel, currents)
    current_entries = [(*key, h[:4], q) for key, (h, q) in sorted(currents.items())]
    return states[:-1], recorded_ticks, contacts_by_tick, counts, current_entries


def ready_field(panel, states, a, b):
    if panel.sentinel is not None:
        return nine_five_field(panel.sentinel, 5 * a % 9, -b % 5)
    x_words = project(panel, states[2 * (-a % panel.m)][0], 0)
    y_words = project(panel, states[2 * b][0], 1)
    return tuple(tuple(add(x, y) for x, y in zip(x_cell, y_cell))
                 for x_cell, y_cell in zip(x_words, y_words))


def restart_operation(states, recorded_ticks, start, duration):
    period = len(states)
    field, bit = states[start]
    sequence = []
    for offset in range(duration):
        tick_index = (start + offset) % period
        tick = HOST.advance(field, bit, record=True)
        require(tick == recorded_ticks[tick_index], ("independent restart", start, offset))
        sequence.append(tick)
        field, bit = tick.field, tick.parity
    require((field, bit) == states[(start + duration) % period],
            ("restart endpoint", start, duration))
    return sequence


def check_ready(panel, states, recorded_ticks):
    positions = tuple(product(range(panel.m), range(panel.n)))
    field_chart = {(a, b): ready_field(panel, states, a, b) for a, b in positions}
    even_fields = {field: t for t, (field, bit) in enumerate(states) if bit == 0}
    require(len(even_fields) == len(set(field_chart.values())) == len(positions)
            and set(field_chart.values()) == set(even_fields),
            (panel.name, "Cartesian ready domain"))
    ready = []
    actions = []
    returns = []
    segments = {}
    period = len(states)
    for (a, b), field in field_chart.items():
        t = even_fields[field]
        ready.append((a, b, t))
        component_returns = []
        next_positions = (((a + 1) % panel.m, b), (a, (b + 1) % panel.n))
        lengths = (2 * panel.n, 2 * panel.m)
        components = tuple(project(panel, field, block) for block in (0, 1))
        for block, length in enumerate(reversed(lengths)):
            matches = [d for d in range(1, length + 1)
                       if states[(t + d) % period][1] == 0
                       and project(panel, states[(t + d) % period][0], block)
                       == components[block]]
            require(matches == [length], (panel.name, "first block return", a, b, block))
            require(any(project(panel, states[(t + d) % period][0], block)
                        != components[block] for d in range(1, length)),
                    (panel.name, "complement actually evolves", a, b, block))
            component_returns.append(matches[0])
        for operation, (length, target) in enumerate(zip(lengths, next_positions)):
            segments[(a, b), operation] = restart_operation(states, recorded_ticks, t, length)
            require(states[(t + length) % period] == (field_chart[target], 0),
                    (panel.name, "endpoint action", a, b, operation))
        actions.append((a, b, *next_positions[0], *next_positions[1]))
        returns.append((a, b, *component_returns))
    for a, b in positions:
        x_next, y_next = (a + 1) % panel.m, (b + 1) % panel.n
        require(field_chart[x_next, b] != field_chart[a, y_next],
                (panel.name, "distinct macro cuts", a, b))
        ab = segments[(a, b), 0] + segments[(x_next, b), 1]
        ba = segments[(a, b), 1] + segments[(a, y_next), 0]
        require(ab == ba, (panel.name, "fine commuting histories", a, b))
        a_round = [tick for da in range(panel.m)
                   for tick in segments[((a + da) % panel.m, b), 0]]
        b_round = [tick for db in range(panel.n)
                   for tick in segments[(a, (b + db) % panel.n), 1]]
        start = even_fields[field_chart[a, b]]
        require(len(a_round) == period and a_round == b_round
                and a_round == recorded_ticks[start:] + recorded_ticks[:start],
                (panel.name, "equal rounds and nonempty return", a, b))
    return ready, actions, returns


def descriptor(panel):
    period = 2 * panel.m * panel.n
    states, records, ticks, counts, currents = build_orbit(panel, period)
    ready, actions, returns = check_ready(panel, states, records)
    return {
        "name": panel.name,
        "dimensions": (panel.m, panel.n),
        "lengths": (2 * panel.n, 2 * panel.m),
        "period": period,
        "initial": four_field(states[0][0]),
        "accounts": (*(word[:4] for word in panel.totals[:3]), panel.totals[3]),
        "ticks": ticks,
        "ready": ready,
        "actions": actions,
        "first_returns": returns,
        "counts": counts,
        "currents": currents,
    }


def check_barrier_control(zero, one):
    def without_barrier(field):
        return tuple(tuple(word for rail, word in enumerate(cell)
                           if (site, rail) != (HOST.index(0, 3), 2))
                     for site, cell in enumerate(field))

    differences = 0
    for tick0, tick1 in zip(zero["ticks"], one["ticks"]):
        bit0, c0, b0, tags0, edges0 = tick0
        bit1, c1, b1, tags1, edges1 = tick1
        require((bit0, tags0, without_barrier(c0), without_barrier(b0))
                == (bit1, tags1, without_barrier(c1), without_barrier(b1)),
                "sentinel changes no other primitive word")
        barrier = HOST.index(0, 3)
        for field0, field1 in ((c0, c1), (b0, b1)):
            require(field0[barrier][2] == ZERO[:4] and field1[barrier][2] == ONE[:4],
                    "sentinel stock stays exact")
        for edge0, edge1 in zip(edges0, edges1):
            require((edge0[:3], edge0[4:]) == (edge1[:3], edge1[4:]),
                    "sentinel changes no contact effect")
            differences += edge0[3] != edge1[3]
    require(differences == 50 and zero["currents"] == one["currents"],
            "sentinel admission difference and equal currents")


def run():
    data = [descriptor(panel) for panel in panels()]
    check_barrier_control(data[0], data[1])
    return data
