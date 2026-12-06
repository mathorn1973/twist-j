#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Supplementary item 2: certified synchronous separation on the infinite line."""

import argparse
import csv
from array import array
from collections import deque
from functools import lru_cache
from pathlib import Path
from typing import NamedTuple

from line_search import HORIZON, WINDOW, MINUS, MM, MP, PLUS, advance, clock


CUTS = (16384, 32768, 65536)
BLOCK = 8192


def word(letter):
    letters = (letter,)
    for _ in range(13):
        letters = tuple(bit for seed in letters for bit in (1, 1 - seed))
    assert len(letters) == BLOCK
    return letters


WORDS = (word(0), word(1))


class Limit(Exception):
    pass


class Row(NamedTuple):
    target: tuple
    shift: int
    low: int
    high: int
    low_at_tick: array
    high_at_tick: array


def normalize(field):
    first = min(field)
    anchor = first - first % 2
    return anchor, tuple(sorted((i - anchor, z) for i, z in field.items()))


def components(field):
    runs = []
    previous = None
    for i in sorted(field):
        if previous is None or previous != i - 1:
            runs.append({})
        runs[-1][i] = field[i]
        previous = i
    return runs


@lru_cache(maxsize=None)
def transition(shape, letter):
    field = dict(shape)
    low, high = min(field), max(field)
    if high - low + 1 > 1024:
        raise Limit("SPAN")
    if all(advance(field, bit) == field for bit in (0, 1)):
        return Row(shape, 0, low, high,
                   array("i", [low]) * (BLOCK + 1), array("i", [high]) * (BLOCK + 1))
    lows, highs = array("i", [low]), array("i", [high])
    for bit in WORDS[letter]:
        field = advance(field, bit)
        a, b = min(field), max(field)
        if b - a + 1 > 1024:
            raise Limit("SPAN")
        low = min(low, a)
        high = max(high, b)
        lows.append(a)
        highs.append(b)
    shift, target = normalize(field)
    return Row(target, shift, low, high, lows, highs)


@lru_cache(maxsize=None)
def closed_table(start):
    pending = deque([start])
    known = {start}
    table = {}
    while pending:
        shape = pending.popleft()
        table[shape] = tuple(transition(shape, b) for b in (0, 1))
        for row in table[shape]:
            if row.target not in known:
                known.add(row.target)
                if len(known) > 16:
                    raise Limit("SHAPES")
                pending.append(row.target)
    return table


def pair_gap(left, right):
    left_anchor, left_start, left_table = left
    right_anchor, right_start, right_table = right
    start = (left_start, right_start)
    queue = deque([start])
    seen = {start}
    edges = []
    while queue:
        state = queue.popleft()
        s, t = state
        for lrow, rrow in zip(left_table[s], right_table[t]):
            target = (lrow.target, rrow.target)
            in_sync = min(a - b for a, b in zip(rrow.low_at_tick, lrow.high_at_tick))
            edges.append((state, target, rrow.shift - lrow.shift, in_sync, rrow.low - lrow.high))
            if target not in seen:
                seen.add(target)
                queue.append(target)
    # Distance gives the smallest possible anchor separation at each
    # synchronous shape pair over all aligned block prefixes.
    distance = {start: right_anchor - left_anchor}
    for _ in range(len(seen) - 1):
        changed = False
        for s, t, shift, _, _ in edges:
            if s in distance and (t not in distance or distance[s] + shift < distance[t]):
                distance[t] = distance[s] + shift
                changed = True
        if not changed:
            break
    assert len(distance) == len(seen)
    if any(distance[s] + shift < distance[t] for s, t, shift, _, _ in edges):
        raise Limit("NEGATIVE_CYCLE")
    synchronous = min(distance[s] + interior for s, _, _, interior, _ in edges)
    coarse = min(distance[s] + interior for s, _, _, _, interior in edges)
    assert synchronous >= coarse
    return synchronous, coarse, len(seen)


def certify(field, target, coarse_only):
    parts = components(field)
    origin = next((p for p in parts if p.get(0) == target), None)
    if origin is None or any(advance(origin, b) != origin for b in (0, 1)):
        return "ORIGIN_NOT_STATIONARY", "."
    tables = []
    try:
        for part in parts:
            anchor, start = normalize(part)
            tables.append((anchor, start, closed_table(start)))
        gaps = [pair_gap(left, right) for left, right in zip(tables, tables[1:])]
    except Limit as err:
        return str(err), "."
    bound = 1 if coarse_only else 0
    status = "CERTIFIED" if all(row[bound] >= 2 for row in gaps) else "GAP"
    summary = ("anchors=" + ",".join(str(a) for a, _, _ in tables) +
               " shapes=" + ",".join(str(len(t)) for _, _, t in tables) +
               " product_states=" + ",".join(str(n) for _, _, n in gaps) +
               " same_tick_gap=" + ",".join(str(g) for g, _, _ in gaps) +
               " coarse_gap=" + ",".join(str(g) for _, g, _ in gaps))
    return status, summary


def arm(n0, near, far, label, target, letters, coarse_only):
    nw, fw = (PLUS, MINUS) if label == "+" else (MINUS, PLUS)
    field = {0: MM, near: nw, far: fw}
    first = n0 + HORIZON - WINDOW + 1
    records = []
    for n in range(n0 + 1, CUTS[-1] + 1):
        field = advance(field, letters[n])
        if n >= first and field.get(0) != target:
            records.append(f"{n}:CHANGED")
            return "CHANGED", records
        if n in CUTS:
            status, details = certify(field, target, coarse_only)
            records.append(f"{n}:{status} {details}")
            if status == "CERTIFIED":
                return "CERTIFIED", records
    return "UNRESOLVED", records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coarse-only", action="store_true",
                        help="use the auxiliary full-block extrema instead of the same-tick bound")
    coarse_only = parser.parse_args().coarse_only
    letters = [None] + [clock(n) for n in range(1, CUTS[-1] + 1)]
    for n in range(0, CUTS[-1], BLOCK):
        assert tuple(letters[n + 1:n + BLOCK + 1]) == WORDS[clock(n // BLOCK + 1)]
    pairs = certified_arms = certified_pairs = changed_arms = unresolved_arms = 0
    print("n0", "near", "far", "near_word", "held_origin_word", "absolute_cut:status_and_gap_bounds", sep="\t")
    with Path(__file__).with_name("LINE-RESULT.tsv").open(encoding="ascii") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            fwd = row["MP_MM_witness_sites"]
            rev = row["MM_MP_witness_sites"]
            if fwd == rev == ".":
                continue
            assert (fwd, rev) in (("0", "."), (".", "0"))
            targets = (MP, MM) if fwd == "0" else (MM, MP)
            n0, near, far = (int(row[key]) for key in ("n0", "near", "far"))
            success = []
            for label, target in zip(("+", "-"), targets):
                status, attempts = arm(n0, near, far, label, target, letters, coarse_only)
                success.append(status == "CERTIFIED")
                changed_arms += status == "CHANGED"
                unresolved_arms += status == "UNRESOLVED"
                name = "m_plus" if target == MP else "m_minus"
                print(n0, near, far, label, name, " | ".join(attempts), sep="\t")
            pairs += 1
            certified_arms += sum(success)
            certified_pairs += all(success)
    assert pairs == 11
    mode = "block_extrema" if coarse_only else "same_tick"
    print(f"bound={mode} tested_pairs={pairs} certified_arms={certified_arms}/22 "
          f"changed_arms={changed_arms}/22 unresolved_arms={unresolved_arms}/22 "
          f"certified_pairs={certified_pairs}/11")


if __name__ == "__main__":
    main()
