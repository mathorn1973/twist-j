#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Section A. Literal sparse evolution in the basis 1,j,j^2,j^3 of Z[j]."""

import argparse
import csv
from collections import Counter
from functools import lru_cache
from pathlib import Path

ZERO = (0, 0, 0, 0)
ODD_BG = (-1, -1, -1, -1)  # j^4
MM = (-8, -2, -4, -6)
MP = (-6, -4, -2, -8)
PLUS = (-2, 0, -2, 0)  # -2J
MINUS = (0, -2, 0, -2)  # -2jJ
HORIZON = 8192
WINDOW = 1024
SITES = tuple(range(-6, 7, 2))


def background(site):
    return ODD_BG if site % 2 else ZERO


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def multiply(x, y):
    product = [0] * 7
    for i, a in enumerate(x):
        for k, b in enumerate(y):
            product[i + k] += a * b
    for i in range(6, 3, -1):
        for k in range(i - 4, i):
            product[k] -= product[i]
    return tuple(product[:4])


def hermitian(x):
    a, b, c, d = x
    return multiply(x, (a - b, -b, d - b, c - b))


def half_trace(x):
    numerator = 5 * sum(a * a for a in x) - sum(x) ** 2
    if numerator % 2:
        raise ArithmeticError("nonintegral half trace")
    return numerator // 2


def accounts(field):
    total, herm, q = ZERO, ZERO, 0
    for site, value in field.items():
        base = background(site)
        total = add(total, sub(value, base))
        herm = add(herm, sub(hermitian(value), hermitian(base)))
        q += half_trace(value) - half_trace(base)
    if 4 * herm[0] - sum(herm[1:]) != 2 * q:
        raise ArithmeticError("H and Q disagree")
    return total, herm, q


@lru_cache(maxsize=16384)
def contact(x, y):
    difference = sub(x, y)
    if any(a % 2 for a in difference):
        return x, y
    a, b, c, d = (v // 2 for v in difference)
    # (rho-1)(x-y)/2 in the declared basis, rho=j^2.
    delta = (d - c - a, -c - b, a - 2 * c, b - c - d)
    return add(x, delta), sub(y, delta)


@lru_cache(maxsize=16384)
def inverse_contact(x, y):
    difference = sub(x, y)
    if any(a % 2 for a in difference):
        return x, y
    # rho^(-1)=j^3; on the active domain the old relative half-difference
    # is rho^(-1) times the new one. Refused pairs are fixed.
    half = tuple(a // 2 for a in difference)
    delta = multiply((-1, 0, 0, 1), half)
    return add(x, delta), sub(y, delta)


def advance(field, parity, pair_rule=contact):
    # Unlisted inputs are exactly background. A background-only pair refuses.
    # All matched edges are disjoint, so build the next support from scratch.
    anchors = {i - ((i - parity) % 2) for i in field}
    new = {}
    left_bg = background(parity)
    right_bg = background(parity + 1)
    for left in anchors:
        right = left + 1
        x, y = pair_rule(field.get(left, left_bg), field.get(right, right_bg))
        if x != left_bg:
            new[left] = x
        if y != right_bg:
            new[right] = y
    return new


def clock(n):
    valuation = (n & -n).bit_length() - 1
    return int(valuation % 2 == 0)


def held_values(n0, field, letters):
    before = accounts(field)
    for t in range(1, HORIZON + 1):
        field = advance(field, letters[n0 + t])
        if t == HORIZON - WINDOW + 1:
            held = {i: field.get(i, ZERO) for i in SITES}
        elif t > HORIZON - WINDOW + 1:
            held = {i: value for i, value in held.items() if field.get(i, ZERO) == value}
    if accounts(field) != before:
        raise ArithmeticError("launch/endpoint excess accounts differ")
    return held, field


def sites_reading(held, word):
    return {i for i, value in held.items() if value == word}


def encode(sites):
    return ",".join(str(i) for i in sorted(sites)) or "."


def first_encounter(n0, moving, target, letters):
    # At the pre-step boundary, one matched edge must join the support of
    # each independently evolved component. Record all such simultaneous edges.
    for t in range(1, HORIZON + 1):
        if moving.keys() & target.keys():
            return None, "OVERLAP", []
        parity = letters[n0 + t]
        edges = []
        for i in sorted(moving):
            other = i + (1 if i % 2 == parity else -1)
            if other not in target:
                continue
            left, right = sorted((i, other))
            before = ((moving[i], target[other]) if i == left else (target[other], moving[i]))
            edges.append((i, other, contact(*before) != before, target[other]))
        if edges:
            return t, "ENCOUNTER", edges
        moving = advance(moving, parity)
        target = advance(target, parity)
    return None, "NONE", []


def edge_text(edges):
    return ";".join(f"{moving}>{target}:{int(acts)}" for moving, target, acts, word in edges) or "."


def target_text(edges):
    return ";".join(",".join(map(str, word)) for moving, target, acts, word in edges) or "."


def order_check(n0, near, far, near_word, far_word, letters):
    t1, first, edges1 = first_encounter(n0, {near: near_word}, {0: MM}, letters)
    t2, second, edges2 = first_encounter(n0, {far: far_word}, {near: near_word, 0: MM}, letters)
    # Any affirmative row also exposes the contacted target coordinates and
    # raw words. The first encounter has to be on the declared receiver.
    local = any(-2 <= j <= 2 for i, j, acts, word in edges2)
    ordered = first == second == "ENCOUNTER" and t1 < t2 and local
    row = [first, t1 or ".", edge_text(edges1), second, t2 or ".",
           edge_text(edges2), target_text(edges2), int(ordered)]
    return ordered, row


def rewind(n0, field, initial, letters):
    for t in range(HORIZON, 0, -1):
        field = advance(field, letters[n0 + t], inverse_contact)
    if field != initial:
        raise ArithmeticError("inverse fails to restore complete sparse field")


def run(table_path, order_path):
    letters = [None] + [clock(n) for n in range(1, HORIZON + 17)]
    counts = Counter()
    common_accounts = None
    with (table_path.open("w", encoding="ascii", newline="") as handle,
          order_path.open("w", encoding="ascii", newline="") as order_handle):
        orders = csv.writer(order_handle, delimiter="\t", lineterminator="\n")
        orders.writerow(("n0", "near", "far", "near_word", "near_vs_receiver_status",
                         "near_tick_relative", "near_edge_moving_to_target_acts",
                         "far_vs_near_receiver_status", "far_tick_relative",
                         "far_edge_moving_to_target_acts", "far_target_word", "order_pass"))
        table = csv.writer(handle, delimiter="\t", lineterminator="\n")
        table.writerow(("n0", "near", "far", "plus_near_MP", "plus_near_MM",
                        "minus_near_MP", "minus_near_MM",
                        "MP_MM_witness_sites", "MM_MP_witness_sites"))
        for n0 in range(1, 17):
            for near in (-3, -5, -9):
                for far in (-15, -25, -41):
                    pos = {0: MM, near: PLUS, far: MINUS}
                    neg = {0: MM, near: MINUS, far: PLUS}
                    value = accounts(pos)
                    if value != accounts(neg) or (common_accounts and common_accounts != value):
                        raise ArithmeticError("unequal preparatory accounts")
                    common_accounts = value
                    if any(pos.get(i, background(i)) != neg.get(i, background(i))
                           for i in range(-2, 3)):
                        raise ArithmeticError("unequal local receiver preparation")
                    a, end_pos = held_values(n0, pos, letters)
                    b, end_neg = held_values(n0, neg, letters)
                    ap, am = sites_reading(a, MP), sites_reading(a, MM)
                    bp, bm = sites_reading(b, MP), sites_reading(b, MM)
                    forward, reverse = ap & bm, am & bp
                    table.writerow((n0, near, far, *map(encode, (ap, am, bp, bm, forward, reverse))))
                    if forward or reverse:
                        outcomes = []
                        for label, nw, fw, endpoint, start in (
                                ("+", PLUS, MINUS, end_pos, pos), ("-", MINUS, PLUS, end_neg, neg)):
                            ordered, row = order_check(n0, near, far, nw, fw, letters)
                            orders.writerow((n0, near, far, label, *row))
                            outcomes.append(ordered)
                            rewind(n0, endpoint, start, letters)
                            counts["full_witness_rewinds"] += 1
                        counts["order_qualified_pairs"] += all(outcomes)
                    counts["pairs"] += 1
                    counts["histories_holding_MP"] += bool(ap) + bool(bp)
                    counts["histories_holding_MM"] += bool(am) + bool(bm)
                    counts["passive_hit_sites"] += len(forward | reverse)
                    counts["passive_hit_pairs"] += bool(forward | reverse)
    pairs = counts["pairs"]
    print("comparison_pairs", pairs)
    print("individual_histories", 2 * pairs)
    print("clock_ticks_per_history", HORIZON)
    print("raw_full_field_ticks", 2 * HORIZON * pairs)
    print("poststep_hold_boundaries_relative", HORIZON - WINDOW + 1, HORIZON)
    print("fixed_even_sites", *SITES)
    print("pair_site_comparisons", len(SITES) * pairs)
    for key in ("histories_holding_MP", "histories_holding_MM", "passive_hit_sites", "passive_hit_pairs"):
        print(key, counts[key])
    print("launch_and_endpoint_accounts_all_histories", common_accounts)
    print("order_qualified_pairs", counts["order_qualified_pairs"])
    print("full_witness_rewinds", counts["full_witness_rewinds"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path, help="write the full frozen comparison inventory to TSV")
    parser.add_argument("orders", type=Path, help="write the first-encounter controls at passive hits")
    args = parser.parse_args()
    run(args.table, args.orders)
