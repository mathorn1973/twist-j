#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Frozen removal controls for the Section A passive hit arms. Fixed origin reader."""

import argparse
from collections import Counter
import csv
from pathlib import Path

from line_search import HORIZON, MINUS, MM, MP, PLUS, WINDOW, ZERO, accounts, advance, clock


def origin_history(n0, initial, letters):
    field = initial
    values = [field.get(0, ZERO)]
    before = accounts(field)
    for t in range(1, HORIZON + 1):
        field = advance(field, letters[n0 + t])
        values.append(field.get(0, ZERO))
    if accounts(field) != before:
        raise ArithmeticError("control launch and endpoint accounts differ")
    return values


def named_word(value):
    if value == MM:
        return "MM"
    if value == MP:
        return "MP"
    return ",".join(map(str, value))


def run(inventory, output):
    letters = [None] + [clock(n) for n in range(1, HORIZON + 17)]
    totals = Counter()
    first_window = HORIZON - WINDOW + 1
    with inventory.open(encoding="ascii", newline="") as inp, output.open("w", encoding="ascii", newline="") as out:
        reader = csv.DictReader(inp, delimiter="\t")
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(("n0", "near", "far", "near_word", "both_window_word",
                         "near_only_end", "far_only_end", "receiver_only_end",
                         "first_diff_without_far", "last_diff_without_far", "total_diff_without_far",
                         "window_diff_without_far", "window_diff_without_near", "window_diff_without_both",
                         "near_only_cuts_differing_from_end", "far_only_cuts_differing_from_end"))
        for case in reader:
            witness_sites = case["MP_MM_witness_sites"], case["MM_MP_witness_sites"]
            if witness_sites == (".", "."):
                continue
            if witness_sites not in (("0", "."), (".", "0")):
                raise ValueError("unexpected exposed witness sites")
            n0, near, far = (int(case[key]) for key in ("n0", "near", "far"))
            totals["pairs"] += 1
            affected_arms = 0
            transient_arms = 0
            for label, near_word, far_word in (("+", PLUS, MINUS), ("-", MINUS, PLUS)):
                both = origin_history(n0, {0: MM, near: near_word, far: far_word}, letters)
                just_near = origin_history(n0, {0: MM, near: near_word}, letters)
                just_far = origin_history(n0, {0: MM, far: far_word}, letters)
                idle = origin_history(n0, {0: MM}, letters)
                target = MP if (witness_sites[0] == "0") == (label == "+") else MM
                if any(value != target for value in both[first_window:]):
                    raise ArithmeticError("original window does not reproduce the Section A finding")
                if any(value != MM for value in idle):
                    raise ArithmeticError("undriven receiver has changed")
                changed = [i for i, (x, y) in enumerate(zip(both, just_near)) if x != y]
                window_diffs = [sum(x != y for x, y in zip(both[first_window:], control[first_window:]))
                                for control in (just_near, just_far, idle)]
                affected_arms += bool(window_diffs[0])
                transient_arms += bool(changed) and not bool(window_diffs[0])
                totals["arms"] += 1
                totals["different_ever_after_deleting_far"] += bool(changed)
                totals["different_in_window_after_deleting_near"] += bool(window_diffs[1])
                totals["different_in_window_after_deleting_both"] += bool(window_diffs[2])
                if changed:
                    totals["earliest_change"] = min(totals.get("earliest_change", changed[0]), changed[0])
                writer.writerow((n0, near, far, label, named_word(target), named_word(just_near[-1]),
                                 named_word(just_far[-1]), named_word(idle[-1]),
                                 changed[0] if changed else ".", changed[-1] if changed else ".",
                                 len(changed), *window_diffs,
                                 sum(x != just_near[-1] for x in just_near[first_window:]),
                                 sum(x != just_far[-1] for x in just_far[first_window:])))
            totals["affected_arms"] += affected_arms
            totals["affected_pairs"] += bool(affected_arms)
            totals["transient_only_arms"] += transient_arms
            totals["pairs_with_both_arms_changed_in_window"] += affected_arms == 2
    if (totals["pairs"], totals["arms"]) != (11, 22):
        raise AssertionError("incomplete original-window inventory")
    print("comparison_pairs", totals["pairs"])
    print("original_arms", totals["arms"])
    print("cut_range", first_window, HORIZON)
    print("different_at_any_cut_after_deleting_far_arms", totals["different_ever_after_deleting_far"])
    print("different_only_before_window_after_deleting_far_arms", totals["transient_only_arms"])
    print("different_in_window_after_deleting_far_arms", totals["affected_arms"])
    print("different_in_window_after_deleting_far_pairs", totals["affected_pairs"])
    print("different_in_both_arms_in_window_after_deleting_far_pairs", totals["pairs_with_both_arms_changed_in_window"])
    print("different_in_window_after_deleting_near_arms", totals["different_in_window_after_deleting_near"])
    print("different_in_window_after_deleting_both_arms", totals["different_in_window_after_deleting_both"])
    print("earliest_relative_cut_affected_by_deleting_far", totals.get("earliest_change", "."))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    run(args.inventory, args.output)
