#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Standalone alternate for C-H3-COMMON-START-DRAIN-N, claim2145.

NON-CANONICAL / NO AUTHORITY. Exact cyclic-five engine adapted from the
published alternate at b87bc1747f597e26a8c19767594e9b0e946df83b. The author
read the frozen new specification and the prior alternate, but neither the
new primary nor its output before this alternate source freeze. This is a
same-session alternate implementation, not independent external review.
Do not execute until BOTH scientific sources and inputs are publicly pinned
and the coordinator explicitly releases execution.
"""

from collections import Counter
from functools import cache, lru_cache
from itertools import product
import hashlib
import json
from pathlib import Path


Z = (0, 0, 0, 0, 0)
O = (1, 0, 0, 0, 0)
NY = 6
NX = 8


def norm5(a):
    return tuple(x - a[4] for x in a)


def ring(a):
    if isinstance(a, int):
        return (a, 0, 0, 0, 0)
    return tuple(a) + (0,)


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b))


def minus(a, b):
    return tuple(x - y for x, y in zip(a, b))


def times(n, a):
    return tuple(n * x for x in a)


@lru_cache(maxsize=200000)
def multiply(a, b):
    out = [0] * 5
    for i in range(5):
        for k in range(5):
            out[(i + k) % 5] += a[i] * b[k]
    return norm5(out)


def rotate(a, k):
    return norm5(tuple(a[(i - k) % 5] for i in range(5)))


def star(a):
    return norm5(tuple(a[-i % 5] for i in range(5)))


@cache
def herm(a):
    return multiply(a, star(a))


@cache
def q(a):
    numerator = 5 * sum(x * x for x in a) - sum(a) ** 2
    assert numerator % 2 == 0
    return numerator // 2


def total(aa):
    out = Z
    for a in aa:
        out = plus(out, a)
    return out


def is_even(a):
    return all(x % 2 == 0 for x in a)


def half(a):
    assert is_even(a)
    return tuple(x // 2 for x in a)


ROOTS = tuple(rotate(O, k) for k in range(5))
RHO, RI = ROOTS[2], ROOTS[3]
J = plus(O, RHO)
JI = ring((0, -1, -1, 0))
ETA = minus(O, RHO)
HJ = herm(J)
DELTA = multiply(ETA, RHO)


@lru_cache(maxsize=200000)
def cp(a, b, inverse=False):
    delta = minus(a, b)
    if not is_even(delta):
        return a, b
    d = half(delta)
    center = plus(b, d)
    moved = rotate(d, 3 if inverse else 2)
    return plus(center, moved), minus(center, moved)


@lru_cache(maxsize=200000)
def bp(cell):
    a, b, g, r = cell
    ab, gr = minus(a, b), minus(g, r)
    if not is_even(ab) or not is_even(gr):
        return cell, 0
    d, f = half(ab), half(gr)
    if d != Z and herm(f) == multiply(HJ, herm(d)):
        next_d, next_f, tag = multiply(J, d), multiply(JI, f), 1
    elif f != Z and herm(d) == multiply(HJ, herm(f)):
        next_d, next_f, tag = multiply(JI, d), multiply(J, f), 2
    else:
        return cell, 0
    md, rf = plus(b, d), plus(r, f)
    return (plus(md, next_d), minus(md, next_d),
            plus(rf, next_f), minus(rf, next_f)), tag


def site(x, y):
    return x * NY + y


def transport(field, bit, inverse=False):
    out = [list(c) for c in field]
    for x in range(NX):
        for y in range(bit, NY, 2):
            i, k = site(x, y), site(x, (y + 1) % NY)
            for rail in (0, 1, 2):
                out[i][rail], out[k][rail] = cp(field[i][rail], field[k][rail], inverse)
    for x in range(bit, NX, 2):
        for y in range(NY):
            i, k = site(x, y), site((x + 1) % NX, y)
            out[i][3], out[k][3] = cp(field[i][3], field[k][3], inverse)
    return tuple(tuple(c) for c in out)


def collide(field):
    states, events = [], []
    for n, c in enumerate(field):
        z, tag = bp(c)
        states.append(z)
        if tag:
            events.append((*divmod(n, NY), tag))
    return tuple(states), tuple(events)


def accounts(field):
    material = total(z for c in field for z in c[:2])
    radiation = total(z for c in field for z in c[2:])
    h = total(herm(z) for c in field for z in c)
    scalar = sum(q(z) for c in field for z in c)
    assert 4 * h[0] - sum(h[1:]) == 2 * scalar
    return material, radiation, h, scalar


def step(field, bit, budget):
    middle = transport(field, bit)
    after, events = collide(middle)
    assert accounts(middle) == accounts(after) == budget
    undone, _ = collide(after)
    assert undone == middle
    assert transport(undone, bit, True) == field
    assert transport(transport(field, bit, True), bit) == field
    # Also start with the current full state: invert its previous tick,
    # whose matching is 1-bit, then apply that tick forward again.
    previous_middle, _ = collide(field)
    previous = transport(previous_middle, 1 - bit, True)
    assert accounts(previous_middle) == accounts(previous) == budget
    assert collide(transport(previous, 1 - bit))[0] == field
    AUDIT["full_inverse_composition_pairs"] += 1
    return middle, after, events


# Literal initial vectors for the older selected apparatus. Both material
# rails are retained, with opposite values. These are not new search results.
C5D = tuple(map(ring, ((33, 15, 24, 33), (-27, -12, -9, -21),
    (-18, -15, -12, -15), (-30, 9, -24, -9), (-21, 6, -27, -3), (9, 15, -6, 21))))
C5G = tuple(map(ring, ((-21, -8, 5, -36), (3, 28, -19, 30)))) * 3
C7D = tuple(map(ring, ((4, 12, 9, 0), (18, 13, 14, 10), (12, -5, 14, 4),
    (10, 8, 15, 2), (6, 4, 9, -4), (12, 8, 9, 6))))
C7G = (ring((15, 10, 47, 3)),) * 6


def original_first(p):
    m = minus(times(2, O), RHO)
    gs = times(2, multiply(J, m))
    a = times(-3, ETA)
    b = plus(plus(multiply(m, RHO), multiply(J, a)), times(12, J))
    stock = (Z, Z, Z, b, b, b, plus(multiply(m, RHO), times(2, a)))
    field = []
    for x, y in product(range(NX), range(NY)):
        d = (ROOTS[p] if y % 2 == 0 else times(3, ROOTS[1])) if x == 0 else JI if x == 6 else Z
        g = gs if x == 0 else ring((6, -2, 12, 1)) if x == 6 else Z
        r = (Z if x == 0 else stock[x - 1]) if y % 2 == 0 else gs
        cell = tuple(multiply(ETA, z) for z in (d, times(-1, d), g, r))
        if x in (5, 7):
            dd, gg = (C5D, C5G) if x == 5 else (C7D, C7G)
            cell = dd[y], times(-1, dd[y]), gg[y], cell[3]
        field.append(cell)
    return tuple(field)


def exchange(field, old_p, fresh_q):
    new = list(field)
    incoming, outgoing = [], []
    old = multiply(ETA, ROOTS[old_p])
    fresh = multiply(ETA, ROOTS[fresh_q])
    for y in range(0, NY, 2):
        i = site(0, y)
        assert field[i][:2] == (old, times(-1, old))
        outgoing.append((*field[i][:2], Z, Z))
        incoming.append((fresh, times(-1, fresh), Z, Z))
        new[i] = (fresh, times(-1, fresh), *field[i][2:])
    result = tuple(new)
    assert accounts(result) == accounts(field)
    assert accounts(field + tuple(incoming)) == accounts(result + tuple(outgoing))
    return result


def column(field, x):
    return field[site(x, 0):site(x, 0) + NY]


AUDIT = Counter()

KEYS = tuple(product(range(2), range(5)))
ACTUAL = tuple(product(range(5), repeat=2))


def short(z):
    return z[:4]


def emit(kind, value):
    print(kind, json.dumps(value, separators=(",", ":"), sort_keys=True), flush=True)


def encoded(field):
    return tuple(short(z) for cell in field for z in cell)


def field_digest(field):
    return hashlib.sha256(json.dumps(encoded(field), separators=(",", ":"), ensure_ascii=True).encode()).hexdigest()


def fields_digest(fields):
    return hashlib.sha256(json.dumps(tuple(encoded(f) for f in fields), separators=(",", ":"), ensure_ascii=True).encode()).hexdigest()


def sum_accounts(*aa):
    return tuple(total(a[i] for a in aa) for i in range(3)) + (sum(a[3] for a in aa),)


def stock_account(material=(), radiation=()):
    zz = material + radiation
    return total(material), total(radiation), total(herm(z) for z in zz), sum(q(z) for z in zz)


def initial(p):
    out = list(original_first(p))
    u, v = (1, -1, -3, 0, -3, 0), (1, -1, 3, 0, -3, 0)
    c, g = ring((-1, 4, 7, 3)), ring((31, 18, 27, 14))
    for y in range(NY):
        i = site(4, y)
        assert out[i][:3] == (Z, Z, Z)
        out[i] = ring(u[y]), plus(ring(3 * v[y]), c), g, out[i][3]
    return tuple(out)


def source_swap(field, p, q0):
    old = tuple(z for y in range(0, NY, 2) for z in field[site(0, y)][:2])
    new = exchange(field, p, q0)
    assert exchange(new, q0, p) == field
    incoming = tuple(z for y in range(0, NY, 2) for z in new[site(0, y)][:2])
    assert stock_account(material=old) == stock_account(material=incoming)
    assert stock_account(material=old)[0] == Z and stock_account(material=old)[3] == 30
    AUDIT["source_swaps"] += 1
    return new, old


def bank(field):
    return tuple(z for cell in column(field, 4) for z in cell[:2])


def old_record(field):
    return tuple(z for x in (5, 7) for cell in column(field, x) for z in cell[:2])


def class_failure(fields, projection, label):
    by_label, by_value = {}, {}
    for key, field in fields.items():
        lab, value = label(key), projection(field)
        if lab in by_label and by_label[lab][1] != value:
            return ("split", key, by_label[lab][0])
        if value in by_value and by_value[value][1] != lab:
            return ("collision", key, by_value[value][0])
        by_label[lab] = (key, value)
        by_value[value] = (key, lab)
    return None


def positions(rails, columns=range(NX)):
    return tuple((x, y, r) for x in columns for y in range(NY) for r in rails)


MAT = positions((0, 1))
RAD = positions((2, 3))
OLD = positions((0, 1), (5, 7))
BANK = positions((0, 1), (4,))
SOURCE = positions((0, 1), (0,))
SIX = tuple((0, y, r) for y in (0, 2, 4) for r in (0, 1))


def pick(field, pp):
    return tuple(field[site(x, y)][r] for x, y, r in pp)


def replace(field, pp, incoming, kind):
    assert kind in ("M", "R") and len(pp) == len(incoming)
    assert len(set(pp)) == len(pp)
    assert all((r < 2) == (kind == "M") for _, _, r in pp)
    outgoing = pick(field, pp)
    out = [list(c) for c in field]
    for (x, y, r), z in zip(pp, incoming):
        out[site(x, y)][r] = z
    out = tuple(tuple(c) for c in out)
    undo = [list(c) for c in out]
    for (x, y, r), z in zip(pp, outgoing):
        undo[site(x, y)][r] = z
    assert tuple(tuple(c) for c in undo) == field
    assert pick(out, pp) == incoming
    before_stock = stock_account(material=incoming) if kind == "M" else stock_account(radiation=incoming)
    after_stock = stock_account(material=outgoing) if kind == "M" else stock_account(radiation=outgoing)
    assert sum_accounts(accounts(field), before_stock) == sum_accounts(accounts(out), after_stock)
    AUDIT["typed_swaps"] += 1
    return out, outgoing


def source_stock(exponent):
    z = multiply(ETA, ROOTS[exponent])
    return (z, times(-1, z)) * 3


FA = ring((3, 2, 1, 1))
FB = ring((-3, -5, -4, 0))
DSTAR = ring((1, -1, -3, -1))
D0 = multiply(JI, ETA)
CONTROL = tuple(product(range(5), range(5), range(2)))
WAITING = {(3, 3, 3): times(-1, FA), (4, 3, 2): FA,
           (4, 3, 3): times(-1, FA), (4, 4, 2): FA}
STAGES = ((1, "post-C"), (0, "full"))


def digest_json(value):
    return hashlib.sha256(json.dumps(value, separators=(",", ":"), ensure_ascii=True).encode("ascii")).hexdigest()


def value_encoding(value):
    if isinstance(value, tuple):
        if len(value) == 5 and all(isinstance(x, int) for x in value):
            assert value[4] == 0
            return short(value)
        return tuple(value_encoding(x) for x in value)
    return value


def account_encoding(a):
    return tuple(short(z) for z in a[:3]) + (a[3],)


def clear_caches():
    for function in (multiply, herm, q, cp, bp):
        function.cache_clear()


def trace(field, bit=0):
    AUDIT["trace_starts"] += 1
    return {"full": [field], "mid": [None], "events": [None],
            "bit": bit, "budget": accounts(field)}


def ensure(h, n):
    while len(h["full"]) <= n:
        t = len(h["full"])
        middle, after, events = step(h["full"][-1], (h["bit"] + t - 1) % 2, h["budget"])
        h["full"].append(after)
        h["mid"].append(middle)
        h["events"].append(events)
        AUDIT["executed_ticks"] += 1
        AUDIT["executed_postC_full_cuts"] += 2
    return h


def at(h, t, stage=0):
    return h["mid" if stage else "full"][t]


def reserve_accounts(reserves):
    return sum_accounts(*(stock_account(material=values) if kind == "M" else
                          stock_account(radiation=values) for _, kind, values in reserves))


def compound(field, bit, reserves):
    return (encoded(field), bit, tuple((name, kind, tuple(short(z) for z in values))
                                     for name, kind, values in reserves))


def check_compound(record, t):
    field = at(record["h"], t - record["offset"])
    assert sum_accounts(accounts(field), reserve_accounts(record["reserves"])) == record["budget"]
    AUDIT["compound_checks"] += 1


def reference():
    first, second, starts, source = {}, {}, {}, {}
    expected = (ring((-12, 24, 42, 18)), ring((762, 588, 792, 429)),
                ring((54044, 0, 17904, 17904)), 90184)
    for p in range(5):
        f = initial(p)
        assert accounts(f) == expected
        first[p] = ensure(trace(f), 114)
    pool = {}
    for p, q0 in ACTUAL:
        f, source[p, q0] = source_swap(at(first[p], 114), p, q0)
        starts[p, q0] = f
        if f not in pool:
            pool[f] = ensure(trace(f), 121)
        assert pool[f]["full"][0] == f and pool[f]["bit"] == 0
        second[p, q0] = pool[f]
    assert len(pool) == 10
    assert len({(starts[k], source[k]) for k in ACTUAL}) == 25
    for p, q0 in ACTUAL:
        assert starts[p, q0] == starts[int(p == 1), q0]
    fingerprint = fields_digest(at(second[k], 121) for k in KEYS)
    assert fingerprint == "fde15d156a9879098a6a93b3a3fe75b25b11f6c13f637eeb1f568e918a602060"
    emit("BREAK BASIS", {"reference121": fingerprint, "field_replays": len(pool),
                         "ordered_inputs": len(ACTUAL), "accounts": account_encoding(expected)})
    return {"first": first, "second": second}


def stock():
    values = dict(WAITING)
    v, K, tag = O, J, 1
    w = multiply(ETA, ETA)
    b = minus(times(-1, DSTAR), times(8, O))
    ft = multiply(J, D0)
    g = plus(plus(b, times(2, w)), times(2, ft))
    cplus = plus(plus(b, times(2, w)), ft)
    rplus = minus(cplus, D0)
    drain = plus(rplus, times(2, O))
    values[6, 3, 2] = g
    values[5, 3, 3] = values[6, 3, 3] = b
    values[0, 3, 3] = values[7, 3, 3] = drain
    support = tuple(sorted(values))
    incoming = tuple(values[pos] for pos in support)
    assert len(support) == 9
    assert tuple(4 * site(x, y) + r for x, y, r in support) == (15, 87, 110, 111, 114, 135, 158, 159, 183)
    assert all(pos[2] in (2, 3) for pos in support)
    parameters = {"tag": tag, "v": v, "w": w, "b": b, "K": K,
                  "ft": ft, "g": g, "cplus": cplus, "rplus": rplus,
                  "u": O, "D": drain}
    return support, incoming, parameters


def local_pretest(parameters):
    tag, w, b, K, ft, g = (parameters[k] for k in ("tag", "w", "b", "K", "ft", "g"))
    negative = (D0, times(-1, D0), g, b)
    positive = (D0, times(-1, D0), g, plus(b, times(2, w)))
    no, nt = bp(negative)
    po, pt = bp(positive)
    assert bp(no)[0] == negative and bp(po)[0] == positive
    assert accounts((negative,)) == accounts((no,))
    assert accounts((positive,)) == accounts((po,))
    AUDIT["distinct_local_pretests"] += 1
    c = plus(plus(b, times(2, w)), ft)
    expected_positive = (multiply(K, D0), times(-1, multiply(K, D0)), plus(c, D0), minus(c, D0))
    passed = nt == 0 and no == negative and pt == tag and po == expected_positive
    return {"pass": passed, "negative_tag": nt, "positive_tag": pt,
            "fminus": short(plus(ft, w)), "negative_in": value_encoding(negative),
            "negative_out": value_encoding(no), "positive_in": value_encoding(positive),
            "positive_out": value_encoding(po), "positive_expected": value_encoding(expected_positive)}


def assembly(p, support, incoming):
    base = initial(p)
    field, outgoing = replace(base, support, incoming, "R")
    assert pick(field, MAT) == pick(base, MAT)
    reserves = (("initial-radiation-out", "R", outgoing),)
    before = sum_accounts(accounts(base), stock_account(radiation=incoming), stock_account(material=source_stock(0)))
    for q0 in range(5):
        assert stock_account(material=source_stock(q0)) == stock_account(material=source_stock(0))
        assert sum_accounts(accounts(field), reserve_accounts(reserves), stock_account(material=source_stock(q0))) == before
    AUDIT["initial_assemblies"] += 1
    return field, reserves, before


def mismatch(field, target, coordinates, key, absolute, stage, clause):
    for x, y, rail in coordinates:
        got, expected = field[site(x, y)][rail], target[site(x, y)][rail]
        if got != expected:
            return {"input": key, "absolute": absolute, "relative": absolute - 114,
                    "stage": stage, "clause": clause, "raw_index": 4 * site(x, y) + rail,
                    "coordinate": (x, y, rail), "got": short(got), "expected": short(expected)}
    return None


def prefix_failure(h, ref, t, key, first=False):
    absolute = t if first else 114 + t
    if first or t <= 89:
        coords, clause = MAT, "original material"
    else:
        coords, clause = BANK + OLD, "bank and old archive"
    for stage, name in STAGES:
        bad = mismatch(at(h, t, stage), at(ref, t, stage), coords, key, absolute, name, clause)
        if bad is not None:
            return bad
    if (first or t <= 89) and h["events"][t] != ref["events"][t]:
        return {"input": key, "absolute": absolute, "relative": absolute - 114,
                "stage": "full", "clause": "ordered B events",
                "got": h["events"][t], "expected": ref["events"][t]}
    return None


def source_boundary(h, radiation_reserve, budget, key, ref):
    p, q0 = key
    before = at(h, 114)
    field, outgoing = replace(before, SIX, source_stock(q0), "M")
    reserves = radiation_reserve + (("source-out", "M", outgoing),)
    assert sum_accounts(accounts(field), reserve_accounts(reserves)) == budget
    bad = mismatch(before, at(ref["first"][p], 114), SOURCE, key, 114, "before-SWAP", "source material")
    if bad is None:
        bad = mismatch(field, at(ref["second"][key], 0), SOURCE, key, 114, "after-SWAP", "source material")
    if bad is None and outgoing != source_stock(p):
        bad = {"input": key, "absolute": 114, "relative": 0, "stage": "SWAP",
               "clause": "exact outgoing source", "got": value_encoding(outgoing),
               "expected": value_encoding(source_stock(p))}
    assert pick(field, SIX) == source_stock(q0)
    AUDIT["candidate_source_boundaries"] += 1
    return field, reserves, bad


def screen(support, incoming, ref):
    first, setup, records, pool = {}, {}, {}, {}
    result = {"pass": False, "failure": None, "first_inputs_complete": [], "second_inputs_complete": [],
              "original_second_inputs_complete": [], "initial_accounts": [], "stopped_input": None}
    common_budget = None
    for p in range(5):
        field, reserves, budget = assembly(p, support, incoming)
        if common_budget is None:
            common_budget = budget
        assert budget == common_budget
        setup[p] = (reserves, budget)
        result["initial_accounts"].append((p, account_encoding(accounts(field)), account_encoding(budget)))
        h = first[p] = trace(field)
        for t in range(1, 115):
            ensure(h, t)
            bad = prefix_failure(h, ref["first"][p], t, (p,), first=True)
            assert sum_accounts(accounts(at(h, t)), reserve_accounts(reserves), stock_account(material=source_stock(0))) == budget
            if bad is not None:
                finals = tuple((q0, final_summary(at(h, t), t % 2,
                    reserves + (("source-in", "M", source_stock(q0)),), budget)) for q0 in range(5))
                result.update(failure=bad, stopped_input=(p,), reached_absolute=t, executed_final=finals)
                return result, records, first
        result["first_inputs_complete"].append(p)
    for key in ACTUAL:
        p, q0 = key
        field, reserves, bad = source_boundary(first[p], *setup[p], key, ref)
        if field not in pool:
            pool[field] = trace(field)
        h = pool[field]
        assert at(h, 0) == field and h["bit"] == 0
        record = {"h": h, "offset": 0, "reserves": reserves, "budget": setup[p][1],
                  "checked_through": 0}
        records[key] = record
        if bad is not None:
            result.update(failure=bad, stopped_input=key, reached_absolute=114,
                          executed_final=final_summary(field, 0, reserves, setup[p][1]))
            return result, records, first
        for t in range(1, 108):
            ensure(h, t)
            record["checked_through"] = t
            bad = prefix_failure(h, ref["second"][key], t, key)
            if bad is not None:
                check_compound(record, t)
                result.update(failure=bad, stopped_input=key, reached_absolute=114 + t,
                              executed_final=final_summary(at(h, t), t % 2, reserves, setup[p][1]))
                return result, records, first
            if t == 89:
                result["original_second_inputs_complete"].append(key)
        check_compound(record, 107)
        records[key] = record
        result["second_inputs_complete"].append(key)
    result.update({"pass": True, "field_replays": len(pool), "compound_account": account_encoding(common_budget)})
    return result, records, first


def record_field(record, relative, stage=0):
    return at(record["h"], relative - record["offset"], stage)


def extend_record(record, relative):
    ensure(record["h"], relative - record["offset"])
    record["checked_through"] = max(record.get("checked_through", record["offset"]), relative)


def event_tag(record, relative, x, y):
    i = relative - record["offset"]
    return next((tag for xx, yy, tag in record["h"]["events"][i] if (xx, yy) == (x, y)), 0)


def event_list(record, first, last, columns=range(NX)):
    return tuple((t, x, y, tag) for t in range(first, last + 1)
                 for x, y, tag in record["h"]["events"][t - record["offset"]] if x in columns)


def contact_check(record, key, family, ref, parameters):
    """Component order is READY, BANK108, READ108, BUFFER109, RECEIVER110, OLD.

    Each component retains its own first literal failure, without imposing
    one global priority on distinct component failures.
    """
    a = key[2] if family == "crossed" else int(key[1] == 1)
    names = ("READY", "BANK108", "READ108", "BUFFER109", "RECEIVER110", "OLD")
    failures = {name: None for name in names}

    def check(name, got, expected, t, stage, clause):
        if got != expected and failures[name] is None:
            failures[name] = {"input": key, "absolute": 114 + t, "relative": t,
                              "stage": stage, "clause": clause,
                              "got": value_encoding(got), "expected": value_encoding(expected)}

    def cell(t, stage=0, x=6, y=3):
        return record_field(record, t, stage)[site(x, y)]

    base_key = (0, a) if family == "crossed" else key[:2]
    expected_bank = bank(at(ref["second"][base_key], 108, 1))
    check("BANK108", bank(record_field(record, 108, 1)), expected_bank, 108, "post-C", "transported donor bank")
    check("READ108", cell(108, 1, 4, 3)[:2], expected_bank[6:8], 108, "post-C", "transported target material")
    check("READ108", cell(108, 1, 4, 3)[2:], (FA, times(-1, FA)), 108, "post-C", "waiting probe")
    check("READ108", event_tag(record, 108, 4, 3), a, 108, "full", "bank tag")
    fout = DSTAR if a else FA
    check("READ108", cell(108, 0, 4, 3)[2:], (fout, times(-1, fout)), 108, "full", "emitted reader radiation")
    if parameters is not None:
        b, w, v, ft, g, K, tag = (parameters[k] for k in ("b", "w", "v", "ft", "g", "K", "tag"))
        for t, stage in ((107, 0), (108, 1), (108, 0), (109, 1), (109, 0), (110, 1)):
            check("READY", cell(t, stage)[:2], (D0, times(-1, D0)), t,
                  "post-C" if stage else "full", "common natural-worker ready cell")
        check("BUFFER109", cell(108, 0, 5, 3)[3], b, 108, "full", "buffer ready CORR")
        r5 = plus(b, times(4, multiply(ETA, v))) if a else b
        check("BUFFER109", cell(109, 1, 5, 3)[3], r5, 109, "post-C", "arriving buffer CORR")
        check("BUFFER109", event_tag(record, 109, 5, 3), 0, 109, "full", "buffer idle")
        check("BUFFER109", cell(109, 0, 5, 3)[3], r5, 109, "full", "emitted buffer CORR")
        check("BUFFER109", cell(109)[3], b, 109, "full", "receiver waiting CORR")
        r6 = plus(b, times(2, w)) if a else b
        expected_input = (D0, times(-1, D0), g, r6)
        check("RECEIVER110", cell(110, 1), expected_input, 110, "post-C", "receiver arrival")
        check("RECEIVER110", event_tag(record, 110, 6, 3), tag if a else 0, 110, "full", "receiver tag")
        if a:
            d = multiply(K, D0)
            c = plus(plus(b, times(2, w)), ft)
            expected_output = (d, times(-1, d), plus(c, D0), minus(c, D0))
        else:
            expected_output = expected_input
        check("RECEIVER110", cell(110), expected_output, 110, "full", "receiver material and radiation write")
    for t in range(107, 111):
        for stage, name in (((0, "full"),) if t == 107 else STAGES):
            check("OLD", old_record(record_field(record, t, stage)),
                  old_record(at(ref["second"][key[:2]], t, stage)), t, name, "time-matched old archive")
    cells = tuple((t, name, value_encoding(cell(t, stage)))
                  for t in range(107, 111) for stage, name in (((0, "full"),) if t == 107 else STAGES))
    return {"pass": all(value is None for value in failures.values()),
            "components": {name: {"pass": bad is None, "failure": bad} for name, bad in failures.items()},
            "receiver_cells": cells, "all_B_108_110": event_list(record, 108, 110)}


def actual_contacts(records, ref, parameters):
    checked, outputs = {}, []
    for key in ACTUAL:
        r = records[key]
        extend_record(r, 110)
        result = contact_check(r, key, "actual", ref, parameters)
        check_compound(r, 110)
        checked[key] = r
        outputs.append({"input": key, **result})
    first_bad = next((row["input"] for row in outputs if not row["pass"]), None)
    return {"pass": first_bad is None, "checked": len(checked), "not_run": (),
            "first_failing_input": first_bad, "inputs": outputs}, checked


def crossed_contacts(actual, ref, parameters):
    donors = bank(at(ref["second"][0, 0], 107)), bank(at(ref["second"][0, 1], 107))
    pool, checked, outputs, common = {}, {}, [], None
    for key in CONTROL:
        p, q0, a = key
        prior = actual[p, q0]
        prior_field = record_field(prior, 107)
        before = sum_accounts(prior["budget"], stock_account(material=donors[0] + donors[1]))
        field, displaced = replace(prior_field, BANK, donors[a], "M")
        assert all(field[site(x, y)][rail] == prior_field[site(x, y)][rail]
                   for x, y, rail in positions((0, 1, 2, 3)) if (x, rail) not in ((4, 0), (4, 1)))
        retained = list(donors)
        retained[a] = displaced
        reserves = prior["reserves"] + tuple(("donor" + str(i), "M", retained[i]) for i in range(2))
        assert sum_accounts(accounts(field), reserve_accounts(reserves)) == before
        if common is None:
            common = before
        assert before == common
        if field not in pool:
            pool[field] = trace(field, bit=1)
        h = pool[field]
        assert at(h, 0) == field and h["bit"] == 1
        r = {"h": h, "offset": 107, "reserves": reserves, "budget": before}
        extend_record(r, 110)
        result = contact_check(r, key, "crossed", ref, parameters)
        check_compound(r, 110)
        checked[key] = r
        outputs.append({"input": key, **result})
        AUDIT["crossed_boundaries"] += 1
    first_bad = next((row["input"] for row in outputs if not row["pass"]), None)
    return {"pass": first_bad is None, "checked": len(checked), "not_run": (),
            "first_failing_input": first_bad, "inputs": outputs,
            "field_replays": len(pool), "compound_account": account_encoding(common)}, checked


def local_pair(field):
    return field[site(6, 3)][:2]


def s6(field):
    return total(cell[0] for cell in column(field, 6))


def class_witness(fields, projection, label, t, stage):
    bad = class_failure(fields, projection, label)
    if bad is None:
        return None
    kind, key, other = bad
    return {"relative": t, "absolute": 114 + t, "stage": stage, "kind": kind,
            "input": key, "other_input": other, "label": label(key), "other_label": label(other),
            "value": value_encoding(projection(fields[key])), "other_value": value_encoding(projection(fields[other]))}


def literal_witness(fields, baseline, projection, t, stage):
    for key, field in fields.items():
        a, b = projection(field), projection(baseline[key])
        if a != b:
            return {"relative": t, "absolute": 114 + t, "stage": stage, "input": key,
                    "value": value_encoding(a), "full110": value_encoding(b)}
    return None


def retention(records, family):
    for record in records.values():
        extend_record(record, 142)
        check_compound(record, 142)
    features = {"LOCAL": local_pair, "SUM": s6}
    failures = {name: {gate: None for gate in ("literal", "two_donor", "four_joint")} for name in features}
    failures["old_literal"] = failures["two_old"] = None
    fresh = (lambda key: key[2]) if family == "crossed" else (lambda key: int(key[1] == 1))
    old = lambda key: int(key[0] == 1)
    joint = lambda key: (old(key), fresh(key))
    baseline = {key: record_field(record, 110) for key, record in records.items()}
    for t in range(110, 143):
        for stage, stage_name in (((0, "full"),) if t == 110 else STAGES):
            fields = {key: record_field(record, t, stage) for key, record in records.items()}
            if failures["old_literal"] is None:
                failures["old_literal"] = literal_witness(fields, baseline, old_record, t, stage_name)
            if failures["two_old"] is None:
                failures["two_old"] = class_witness(fields, old_record, old, t, stage_name)
            for name, projection in features.items():
                ff = failures[name]
                if ff["literal"] is None:
                    ff["literal"] = literal_witness(fields, baseline, projection, t, stage_name)
                if ff["two_donor"] is None:
                    ff["two_donor"] = class_witness(fields, projection, fresh, t, stage_name)
                if ff["four_joint"] is None:
                    both = lambda field, projection=projection: (old_record(field), projection(field))
                    ff["four_joint"] = class_witness(fields, both, joint, t, stage_name)
    return {"failures": failures, "cuts": 65,
            "LOCAL": failures["two_old"] is None and all(v is None for v in failures["LOCAL"].values()),
            "SUM": failures["two_old"] is None and all(v is None for v in failures["SUM"].values())}


def state_summary(records, t, domain):
    fields = tuple(record_field(record, t) for record in records.values())
    states = tuple(compound(field, t % 2, record["reserves"])
                   for field, record in zip(fields, records.values()))
    active, compound_accounts = {}, {}
    for key, record in records.items():
        active.setdefault(accounts(record_field(record, t)), []).append(key)
        compound_accounts.setdefault(record["budget"], []).append(key)
    return {"relative": t, "inputs": tuple(records), "complete_domain": tuple(records) == domain,
            "fields_sha256": fields_digest(fields), "compounds_sha256": digest_json(states),
            "distinct_fields": len(set(fields)), "distinct_compounds": len(set(states)),
            "active_accounts": tuple({"account": account_encoding(a), "inputs": kk} for a, kk in active.items()),
            "compound_accounts": tuple({"account": account_encoding(a), "inputs": kk} for a, kk in compound_accounts.items())}


def event_summary(records, first, last, columns=(5, 6, 7)):
    grouped, first_receiver = {}, None
    for key, record in records.items():
        events = event_list(record, first, last, columns)
        grouped.setdefault(events, []).append(key)
    for t in range(first, last + 1):
        for key, record in records.items():
            events = event_list(record, t, t, (6,))
            if events and first_receiver is None:
                first_receiver = {"input": key, "relative": t, "events": events}
    profiles = []
    for events, keys in grouped.items():
        counts = Counter((x, tag) for _, x, _, tag in events)
        profiles.append({"inputs": keys, "all_events": events,
                         "counts": tuple((x, tag, n) for (x, tag), n in sorted(counts.items()))})
    return {"relative_interval": (first, last), "first_receiver_B": first_receiver, "profiles": profiles}


def stock_summary(support, incoming):
    return {"count": len(support), "manifest": tuple((4 * site(x, y) + r, (x, y, r), short(z))
                                                       for (x, y, r), z in zip(support, incoming)),
            "account": account_encoding(stock_account(radiation=incoming))}


def final_summary(field, bit, reserves, budget):
    active = accounts(field)
    assert sum_accounts(active, reserve_accounts(reserves)) == budget
    return {"field_sha256": field_digest(field), "compound_sha256": digest_json(compound(field, bit, reserves)),
            "bit": bit, "active_account": account_encoding(active), "compound_account": account_encoding(budget)}


def initial_summary(first, support, incoming):
    inputs, fields, states = [], [], []
    common = None
    for p, h in first.items():
        for q0 in range(5):
            key = p, q0
            field = at(h, 0)
            reserves = (("initial-radiation-out", "R", pick(initial(p), support)),
                        ("source-in", "M", source_stock(q0)))
            budget = sum_accounts(accounts(initial(p)), stock_account(radiation=incoming),
                                  stock_account(material=source_stock(q0)))
            assert sum_accounts(accounts(field), reserve_accounts(reserves)) == budget
            if common is None:
                common = budget
            assert budget == common
            inputs.append(key)
            fields.append(field)
            states.append(compound(field, 0, reserves))
    return {"inputs": inputs, "complete_domain": tuple(inputs) == ACTUAL,
            "fields_sha256": fields_digest(fields), "compounds_sha256": digest_json(states),
            "compound_account": account_encoding(common)}


def compact_contact_observations(rows):
    """Lossless output-only encoding of the fixed contact-row structure.

    `inputs` preserves row order. For each component, absence from
    failed_inputs means pass, and absence from failure_witnesses means
    failure=None. Each input belongs to exactly one receiver-cell profile
    and one intervening-B profile. Overall row pass/fail is retained
    separately. The computation and gate consumers keep their original rows.
    """
    inputs = tuple(row["input"] for row in rows)
    names = tuple(rows[0]["components"]) if rows else ()
    components = {}
    for name in names:
        failed = tuple(row["input"] for row in rows if not row["components"][name]["pass"])
        witnesses = tuple({"input": row["input"], "failure": row["components"][name]["failure"]}
                          for row in rows if row["components"][name]["failure"] is not None)
        components[name] = {"checked": len(rows), "passed": len(rows) - len(failed),
                            "failed_inputs": failed, "failure_witnesses": witnesses}
    cells, events = {}, {}
    for row in rows:
        cells.setdefault(row["receiver_cells"], []).append(row["input"])
        events.setdefault(row["all_B_108_110"], []).append(row["input"])
    return {"encoding": "lossless contact profiles v1", "inputs": inputs,
            "passed_inputs": tuple(row["input"] for row in rows if row["pass"]),
            "failed_inputs": tuple(row["input"] for row in rows if not row["pass"]),
            "components": components,
            "receiver_cell_profiles": tuple({"inputs": keys, "receiver_cells": profile}
                                              for profile, keys in cells.items()),
            "intervening_B_profiles": tuple({"inputs": keys, "all_B_108_110": profile}
                                              for profile, keys in events.items())}


def compact_candidate_output(result):
    out = dict(result)
    for family in ("actual_contacts", "crossed_contacts"):
        if family in result:
            report = result[family]
            out[family] = {key: value for key, value in report.items() if key != "inputs"}
            out[family]["contact_observations"] = compact_contact_observations(report["inputs"])
    return out


def conditional_drain_audit(parameters):
    """Local identities with supplied material/CLK, not an actual history."""
    b, ft, cplus, rplus, drain = (parameters[k] for k in ("b", "ft", "cplus", "rplus", "D"))
    assert D0 == ring((-1, -2, -2, 0))
    assert ft == ring((1, 0, -1, 0))
    assert parameters["w"] == ring((0, -1, -3, -1))
    assert rplus == ring((-7, 1, -2, -1))
    assert drain == ring((-5, 1, -2, -1))
    positive_before = (rplus, drain)
    positive_after = cp(*positive_before)
    negative_before = (b, drain)
    negative_after = cp(*negative_before)
    assert positive_after == (plus(rplus, ETA), minus(drain, ETA))
    assert negative_after == negative_before
    assert is_even(minus(rplus, drain))
    assert not is_even(minus(b, drain))
    clk = plus(cplus, D0)
    difference = minus(clk, positive_after[0])
    assert difference == minus(times(2, D0), ETA)
    assert not is_even(difference)
    positive_cell = (ft, times(-1, ft), clk, positive_after[0])
    assert bp(positive_cell) == (positive_cell, 0)
    negative_cell = (D0, times(-1, D0), parameters["g"], negative_after[0])
    assert bp(negative_cell) == (negative_cell, 0)
    for before, after in ((positive_before, positive_after), (negative_before, negative_after)):
        assert stock_account(radiation=before) == stock_account(radiation=after)
    return {"status": "conditional candidate-T identity audit only",
            "hypothesis": "supplied full110 cell; CORR7=D; receiver material and CLK unchanged at C111",
            "positive_pair_before": value_encoding(positive_before),
            "positive_pair_after": value_encoding(positive_after),
            "negative_pair_before": value_encoding(negative_before),
            "negative_pair_after": value_encoding(negative_after),
            "positive_radiation_difference": short(difference),
            "positive_B_tag": 0, "negative_B_tag": 0,
            "actual_full_field_prerequisites": "not inferred"}


def scan_drain_motion(cuts, drain, inherited=None):
    """Read only already computed cuts. Never extend a trajectory here."""
    first = {str(x): (inherited[str(x)] if inherited else None) for x in (0, 7)}
    last = None
    count = 0
    for absolute, stage, field in cuts:
        last = {"absolute": absolute, "relative": absolute - 114, "stage": stage}
        count += 1
        for x in (0, 7):
            value = field[site(x, 3)][3]
            if value != drain and first[str(x)] is None:
                first[str(x)] = {**last, "coordinate": (x, 3, 3),
                                 "raw_index": 4 * site(x, 3) + 3,
                                 "expected": short(drain), "got": short(value)}
    return {"first_motion": first, "last_checked": last, "cuts_checked_in_this_scan": count,
            "disposition": {str(x): ("MOVED" if first[str(x)] is not None else "NO_MOVEMENT_OBSERVED")
                            for x in (0, 7)}}


def actual_drain_motion(first, records, drain, upper=110):
    reports = []
    for p, h in first.items():
        prefix = [(0, "full", at(h, 0))]
        for absolute in range(1, len(h["full"])):
            prefix.extend((absolute, name, at(h, absolute, stage)) for stage, name in STAGES)
        for q0 in range(5):
            key = p, q0
            cuts = list(prefix)
            if key in records:
                r = records[key]
                reached = min(upper, r["checked_through"])
                cuts.append((114, "after-source-SWAP", record_field(r, 0)))
                for t in range(1, reached + 1):
                    cuts.extend((114 + t, name, record_field(r, t, stage)) for stage, name in STAGES)
            reports.append({"input": key, "source_identity": {"p": p, "q": q0},
                            "first_phase_shared_p": p,
                            "source_boundary_executed": key in records,
                            **scan_drain_motion(cuts, drain)})
    return reports


def crossed_drain_motion(first, actual, crossed, drain):
    inherited = {tuple(row["input"]): row for row in actual_drain_motion(first, actual, drain, 107)}
    reports = []
    for key, r in crossed.items():
        p, q0, a = key
        before = inherited[p, q0]
        cuts = [(221, "after-bank-SWAP", record_field(r, 107))]
        reached = min(110, r["checked_through"])
        for t in range(108, reached + 1):
            cuts.extend((114 + t, name, record_field(r, t, stage)) for stage, name in STAGES)
        reports.append({"input": key, "source_identity": {"p": p, "q": q0},
                        "inherited_actual_input": (p, q0), "branch_relative": 107, "bank_donor": a,
                        "inherited_first_motion": before["first_motion"],
                        "inherited_last_checked": before["last_checked"],
                        **scan_drain_motion(cuts, drain, before["first_motion"])})
    return reports


def reserve_inventory(records):
    return tuple({"input": key,
                  "reserves": tuple({"role": name, "type": kind, "values": value_encoding(values),
                                      "account": account_encoding(stock_account(material=values) if kind == "M"
                                                                  else stock_account(radiation=values))}
                                     for name, kind, values in record["reserves"]),
                  "compound_account": account_encoding(record["budget"])}
                 for key, record in records.items())


def drain_check(records, family, parameters):
    results = []
    drain, rplus, b = (parameters[k] for k in ("D", "rplus", "b"))
    for key, record in records.items():
        extend_record(record, 111)
        check_compound(record, 111)
        a = key[2] if family == "crossed" else int(key[1] == 1)
        full110 = record_field(record, 110)
        mid111 = record_field(record, 111, 1)
        full111 = record_field(record, 111)
        cell110, cellmid, cell111 = (field[site(6, 3)] for field in (full110, mid111, full111))
        pair_before = tuple(full110[site(x, 3)][3] for x in (6, 7))
        pair_after = tuple(mid111[site(x, 3)][3] for x in (6, 7))
        admission = is_even(minus(*pair_before))
        assert pair_after == cp(*pair_before)
        before_account = stock_account(radiation=pair_before)
        after_account = stock_account(radiation=pair_after)
        assert before_account == after_account
        AUDIT["drain_pair_account_checks"] += 1
        booleans, first_failure = {}, None

        def check(name, got, expected, relative, stage, coordinate=None):
            nonlocal first_failure
            passed = got == expected
            booleans[name] = passed
            if not passed and first_failure is None:
                first_failure = {"input": key, "absolute": 114 + relative, "relative": relative,
                                 "stage": stage, "clause": name,
                                 "got": value_encoding(got), "expected": value_encoding(expected)}
                if coordinate is not None:
                    x, y, rail = coordinate
                    first_failure.update(coordinate=coordinate, raw_index=4 * site(x, y) + rail)

        check("D7_FULL110", pair_before[1], drain, 110, "full", (7, 3, 3))
        for rail in (0, 1):
            check("POSTC111_MATERIAL_R" + str(rail), cellmid[rail], cell110[rail], 111, "post-C", (6, 3, rail))
        check("POSTC111_CLK", cellmid[2], cell110[2], 111, "post-C", (6, 3, 2))
        check("POSTC111_CORR", cellmid[3], plus(rplus, ETA) if a else b, 111, "post-C", (6, 3, 3))
        btag = event_tag(record, 111, 6, 3)
        check("B111_IDLE", btag, 0, 111, "full")
        for rail in (0, 1):
            check("FULL111_MATERIAL_R" + str(rail), cell111[rail], cell110[rail], 111, "full", (6, 3, rail))
        results.append({"input": key, "a": a, "pass": all(booleans.values()), "clauses": booleans,
                        "first_failure": first_failure,
                        "corr_pair_full110": value_encoding(pair_before),
                        "corr_pair_postC111": value_encoding(pair_after),
                        "pair_difference": short(minus(*pair_before)), "pair_admitted": admission,
                        "pair_account_before": account_encoding(before_account),
                        "pair_account_after": account_encoding(after_account),
                        "receiver_full110": value_encoding(cell110),
                        "receiver_postC111": value_encoding(cellmid),
                        "receiver_full111": value_encoding(cell111), "receiver_B111": btag,
                        "vertical_full110": value_encoding(tuple(full110[site(6, y)] for y in (2, 3))),
                        "receiver_archive_B111": event_list(record, 111, 111, (5, 6, 7))})
    first_failure = next((row["first_failure"] for row in results if row["first_failure"] is not None), None)
    return {"pass": first_failure is None, "family": family, "checked": len(results),
            "first_failure": first_failure, "inputs": results}


GATE_NAMES = ("LOCAL_PRETEST", "ORIGINAL_WORK", "BANK_ARCHIVE107", "READ108", "BUFFER109",
              "RECEIVER110", "ACTUAL_WRITE", "CROSSED_WRITE", "DRAIN111_ACTUAL",
              "DRAIN111_CROSSED", "DRAIN111", "LOCAL32", "SUM32", "DRAIN_LOCAL32", "DRAIN_SUM32")


def summarize_contact_gate(report, name, total_count):
    values = [r["components"][name]["pass"] for r in report["inputs"]]
    if not all(values):
        return "FAIL"
    return "PASS" if report["checked"] == total_count else "NOT_COMPLETED"


def one_candidate(ref, support, incoming, parameters, pretest):
    gates = {name: "NOT_RUN" for name in GATE_NAMES}
    gates["LOCAL_PRETEST"] = "PASS" if pretest["pass"] else "FAIL"
    result = {"candidate": "C-H3-COMMON-START-DRAIN-N", "preparation": "TAIL1,1,0 plus D0,D7 with u=1",
              "stock": stock_summary(support, incoming),
              "incoming_source_stocks": tuple({"q": q0, "values": value_encoding(source_stock(q0)),
                                                 "account": account_encoding(stock_account(material=source_stock(q0)))}
                                                for q0 in range(5)),
              "parameters": {name: value_encoding(value) for name, value in parameters.items()},
              "local_pretest": pretest, "gates": gates}
    if not pretest["pass"]:
        return result
    screened, records, first = screen(support, incoming, ref)
    result["screen"] = screened
    result["initial_states"] = initial_summary(first, support, incoming)
    result["drain_motion_actual"] = actual_drain_motion(first, records, parameters["D"])
    result["actual_retained_reserves"] = reserve_inventory(records)
    if not screened["pass"]:
        bad = screened["failure"]
        if bad["absolute"] <= 203:
            gates["ORIGINAL_WORK"] = "FAIL"
            gates["BANK_ARCHIVE107"] = "NOT_COMPLETED" if screened["second_inputs_complete"] else "NOT_RUN"
        else:
            gates["ORIGINAL_WORK"] = "PASS" if len(screened["original_second_inputs_complete"]) == 25 else "NOT_COMPLETED"
            gates["BANK_ARCHIVE107"] = "FAIL"
        return result
    gates["ORIGINAL_WORK"] = gates["BANK_ARCHIVE107"] = "PASS"
    result["actual107"] = state_summary(records, 107, ACTUAL)
    actual_report, actual = actual_contacts(records, ref, parameters)
    assert actual_report["checked"] == 25 and tuple(actual) == ACTUAL
    result["actual_contacts"] = actual_report
    result["actual110"] = state_summary(actual, 110, ACTUAL)
    result["drain_motion_actual"] = actual_drain_motion(first, actual, parameters["D"])
    for gate in ("READ108", "BUFFER109", "RECEIVER110"):
        gates[gate] = summarize_contact_gate(actual_report, gate, 25)
    gates["ACTUAL_WRITE"] = "PASS" if actual_report["pass"] else "FAIL"
    if not actual_report["pass"]:
        return result
    crossed_report, crossed = crossed_contacts(actual, ref, parameters)
    assert crossed_report["checked"] == 50 and tuple(crossed) == CONTROL
    result["crossed_contacts"] = crossed_report
    result["crossed107"] = state_summary(crossed, 107, CONTROL)
    result["crossed110"] = state_summary(crossed, 110, CONTROL)
    result["drain_motion_crossed"] = crossed_drain_motion(first, actual, crossed, parameters["D"])
    result["crossed_retained_reserves"] = reserve_inventory(crossed)
    result["incoming_donor_stocks"] = tuple(
        {"a": a, "source_input": (0, a), "values": value_encoding(bank(at(ref["second"][0, a], 107))),
         "account": account_encoding(stock_account(material=bank(at(ref["second"][0, a], 107))))}
        for a in (0, 1))
    gates["CROSSED_WRITE"] = "PASS" if crossed_report["pass"] else "FAIL"
    if not crossed_report["pass"]:
        return result
    da = drain_check(actual, "actual", parameters)
    dc = drain_check(crossed, "crossed", parameters)
    result["drain111"] = {"actual": da, "crossed": dc}
    gates["DRAIN111_ACTUAL"] = "PASS" if da["pass"] else "FAIL"
    gates["DRAIN111_CROSSED"] = "PASS" if dc["pass"] else "FAIL"
    drain_pass = da["pass"] and dc["pass"]
    gates["DRAIN111"] = "PASS" if drain_pass else "FAIL"
    first_bad_family = "actual" if da["first_failure"] is not None else "crossed" if dc["first_failure"] is not None else None
    result["drain111"]["combined_first_failure"] = (
        {"family": first_bad_family, **result["drain111"][first_bad_family]["first_failure"]}
        if first_bad_family is not None else None)
    result["actual111"] = state_summary(actual, 111, ACTUAL)
    result["crossed111"] = state_summary(crossed, 111, CONTROL)
    # A failed drain or retention feature never truncates this fixed horizon.
    ra, rc = retention(actual, "actual"), retention(crossed, "crossed")
    result["retention"] = {"actual": ra, "crossed": rc}
    local_pass, sum_pass = ra["LOCAL"] and rc["LOCAL"], ra["SUM"] and rc["SUM"]
    gates["LOCAL32"] = "PASS" if local_pass else "FAIL"
    gates["SUM32"] = "PASS" if sum_pass else "FAIL"
    gates["DRAIN_LOCAL32"] = "PASS" if drain_pass and local_pass else "FAIL"
    gates["DRAIN_SUM32"] = "PASS" if drain_pass and sum_pass else "FAIL"
    result["actual142"] = state_summary(actual, 142, ACTUAL)
    result["crossed142"] = state_summary(crossed, 142, CONTROL)
    result["retention_B"] = {"actual": event_summary(actual, 111, 142),
                              "crossed": event_summary(crossed, 111, 142)}
    return result


def main():
    base = Path(__file__).resolve().parent
    expected = {
        "PREREG.md": "74095619f7e2a4872c782820e04c2f372a5ba540f77d8ea4945b956ddbf35f38",
        "REPORTING.md": "ac04c54abaf0206b9e36db77d2cae4ce4c170b6e0fe35d49bd69f0145ee00192",
        "model.py": "7b2f12553efe075e97a3814e68b6402690d1f66c389e1a6c45694aeccd91365d",
    }
    for name, digest in expected.items():
        assert hashlib.sha256((base / name).read_bytes()).hexdigest() == digest, name
    law = base.parent.parent / "reproduce/h3-referenced-record/verify.py"
    assert hashlib.sha256(law.read_bytes()).hexdigest() == "4553945d3bf32574ffd55de917859497e9644394f506aaf01ff9492adb8eeedd"
    emit("BREAK CUSTODY", {"inputs": expected, "source": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                           "status": "NON-CANONICAL / NO AUTHORITY",
                           "prior_source": "published alternate b87bc1747f597e26a8c19767594e9b0e946df83b",
                           "authorship": "standalone same-session alternate; no new primary read before freeze",
                           "compound_encoding": "field192,next-bit,ordered(role,type,canonical-values); input order separately declared"})
    support, incoming, parameters = stock()
    pretest = local_pretest(parameters)
    emit("BREAK CONDITIONAL_DRAIN", conditional_drain_audit(parameters) if pretest["pass"]
         else {"status": "NOT_RUN", "reason": "local discriminator failed"})
    ref = reference() if pretest["pass"] else None
    result = one_candidate(ref, support, incoming, parameters, pretest)
    result["audit"] = dict(AUDIT)
    emit("BREAK CANDIDATE", compact_candidate_output(result))
    emit("BREAK GATES", result["gates"])
    emit("BREAK AUDIT", dict(AUDIT))
    print("BREAK COMPLETED: one frozen preparation; scientific gate verdicts recorded separately", flush=True)


if __name__ == "__main__":
    main()

