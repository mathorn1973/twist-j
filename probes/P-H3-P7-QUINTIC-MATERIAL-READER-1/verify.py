#!/usr/bin/env python3
"""Exact L1 replay of the fixed-p=7 material reader, its funded swaps and beta=8."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
KERNEL = HERE.parents[1] / "reproduce" / "h3-referenced-record" / "verify.py"
KERNEL_SHA = "4553945d3bf32574ffd55de917859497e9644394f506aaf01ff9492adb8eeedd"
RECEIVER_SHA = "72787e2013eb067a0079d6179917159fa358d00dbb50f10674de68bee254ed50"
ENSEMBLE_SHA = "adf8745041f7758190d3fcce0e3a5dbbc71d273c829a914e26c623fc9edc4c0b"

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
sys.dont_write_bytecode = True
assert hashlib.sha256(KERNEL.read_bytes()).hexdigest() == KERNEL_SHA
spec = importlib.util.spec_from_file_location("h3_referenced_record", KERNEL)
assert spec is not None and spec.loader is not None
h = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = h
spec.loader.exec_module(h)
h.transport_pair = cache(h.transport_pair)
h.collision = cache(h.collision)

Word = tuple[int, int, int, int]
Field = tuple[Word, ...]
ZERO, ONE, J5 = h.ZERO, h.ONE, (0, 1, 0, 0)
PHI = (0, 0, -1, -1)
BETA = h.add(ONE, h.scale(7, J5))
STOCKS = (ONE, BETA, h.conj(BETA))
D = (16, 0, 0, 0)
MARKS = (0, 4, 2, 3, 1)
WORDS = ((8, -8, 0, -8), (16, 8, 8, 0), (16, 0, 8, 8),
         (24, 0, 8, 0), (16, 0, 16, 0))
CODES = ((0, 2, 0, 0), (0, 0, 0, 0), (2, 0, 0, 0),
         (0, 0, 1, 0), (0, 0, 0, 1))
PORTS = ((17, 6, 2), (18, 6, 1), (19, 6, 0), (20, 6, 5))
INCIDENT = (((1, 1, 0, 0), (-15, 1, 8, -8)), ((1, 0, 0, 0), (-9, 20, 20, -8)),
            ((1, 1, 0, 0), (-35, -5, -36, -4)), ((0, 0, 1, 0), (-32, -8, -43, -8)))
TRIGGER = ((2, 1, 1, 1), (6, 1, -1, -1), (2, 8, 9, 7), (6, 10, 13, 7))
CAPTURE = (D, h.scale(-1, D), (39, 9, 43, 6), (7, 9, 11, 6))


def digest(obj):
    return hashlib.sha256(json.dumps(obj, separators=(",", ":")).encode("ascii")).hexdigest()


def signed(word):
    return word, h.scale(-1, word)


def cell(field, x, y):
    start = h.index(6, x, y, 0)
    return field[start:start + 4]


def replace_material(field, x, y, pair):
    start = h.index(6, x, y, 0)
    return field[:start] + pair + field[start + 2:]


def receiver():
    data = (HERE / "receiver.json").read_bytes()
    assert hashlib.sha256(data).hexdigest() == RECEIVER_SHA
    field = [ZERO] * 192
    rows = json.loads(data)
    assert len(rows) == 94
    for x, y, rail, value in rows:
        assert 0 <= x < 8 and 0 <= y < 6 and 0 <= rail < 4
        idx = h.index(6, x, y, rail)
        assert field[idx] == ZERO and len(value) == 4
        assert all(type(c) is int for c in value) and any(value)
        field[idx] = tuple(value)
    assert field[0] == field[4] == ZERO
    return tuple(field)


def prepare(stock, beta, n, swapped):
    deviation = h.mul(beta, h.J_POWERS[2 * n % 5])
    a, b = h.sub(PHI, deviation), h.add(PHI, deviation)
    field = list(stock)
    field[0], field[4] = (b, a) if swapped else (a, b)
    return tuple(field)


def residue(word):
    return tuple(c % 7 for c in word)


def phase(field):
    base = residue(h.mul(field[0], field[4]))
    assert base != ZERO
    result, exponent = ONE, 480
    while exponent:
        if exponent % 2:
            result = residue(h.mul(result, base))
        base = residue(h.mul(base, base))
        exponent //= 2
    return tuple(map(residue, h.J_POWERS)).index(result)


class Ledger(NamedTuple):
    matter: Word
    radiation: Word
    hermitian: Word
    q: int
    columns: tuple[Word, ...]


@cache
def ledger(field):
    columns = tuple(h.ring_sum(field[h.index(6, x, y, r)] for y in range(6) for r in (0, 1))
                    for x in range(8))
    hermitian = h.ring_sum(map(h.h, field))
    return Ledger(h.ring_sum(columns), h.ring_sum(field[2::4] + field[3::4]), hermitian,
                  h.scalar_account(hermitian), columns)


class Step(NamedTuple):
    tick: int
    pre_b: Field
    full: Field
    events: tuple


def walk(start, first, last):
    """Evolve and retreat all 192 words and the matching. Only the matching enters H3."""
    field, bit = start, (first - 1) % 2
    bank = ledger(start)
    history = []
    for tick in range(first, last + 1):
        pre_b = h.transport(field, 6, bit)
        field, events = h.collide(pre_b, 6)
        assert ledger(pre_b) == bank == ledger(field)
        history.append(Step(tick, pre_b, field, events))
        bit = 1 - bit
    for i in reversed(range(len(history))):
        step = history[i]
        assert field == step.full
        bit = 1 - bit
        assert bit == (step.tick - 1) % 2
        pre_b, reverse_events = h.collide(field, 6)
        assert pre_b == step.pre_b
        assert reverse_events == tuple((x, y, 3 - k) for x, y, k in step.events)
        field = h.transport(pre_b, 6, bit, backward=True)
        assert field == (history[i - 1].full if i else start)
    assert (field, bit) == (start, (first - 1) % 2)
    return history


def tag(step, x, y):
    return next((k for a, b, k in step.events if (a, b) == (x, y)), 0)


def observe(history):
    ports = []
    for step, (tick, x, y) in zip(history[-4:], PORTS):
        assert step.tick == tick
        ports.append((tag(step, x, y), cell(step.pre_b, x, y), cell(step.full, x, y)))
    assert len(ports) == 4
    return tuple(ports)


def code(ports):
    return tuple(p[0] for p in ports)


def incident(ports):
    return tuple(p[1][2:] for p in ports)


def input_cone(tick, x, y):
    slots = {h.index(6, x, y, r) for r in range(4)}
    for t in range(tick, 16, -1):
        before_b = {4 * (i // 4) + r for i in slots for r in range(4)}
        slots = set(before_b)
        for i in before_b:
            x, y = divmod(i // 4, 6)
            r = i % 4
            pos = x if r == 3 else y
            offset = 1 if pos % 2 == (t - 1) % 2 else -1
            if r == 3:
                x = (x + offset) % 8
            else:
                y = (y + offset) % 6
            slots.add(h.index(6, x, y, r))
    return slots


def check_write(history, stock_index, n):
    window = (-n) % 5 or 5
    source = [(s.tick, y, k) for s in history for x, y, k in s.events if x == 0]
    start = 2 * window if stock_index == 0 else 2 * window - 1
    rows = (2, 5) if stock_index == 0 else (0, 1)
    assert source[0][0] == start and source[0][1] in rows and source[0][2] == 1
    trigger, capture = 2 * window + 4, 2 * window + 5
    assert tag(history[trigger - 1], 7, 3) == 1
    assert cell(history[trigger - 1].pre_b, 7, 3) == TRIGGER
    assert cell(history[capture - 1].pre_b, 6, 3) == CAPTURE
    assert [(s.tick, y, k) for s in history[:15] for x, y, k in s.events if x == 6] == [(capture, 3, 1)]
    for tick in range(capture, 17):
        angle = h.J_POWERS[2 * (tick // 2 - capture // 2) % 5]
        for row, sign in ((3, 1), (4, -1)):
            word = h.add(D, h.mul(h.scale(8, h.RHO), h.add(ONE, h.scale(sign, angle))))
            assert cell(history[tick - 1].full, 6, row)[:2] == signed(word)
    assert cell(history[15].pre_b, 6, 3)[:2] == signed(WORDS[n])


def check_equal_slot_norms(first, second, swapped, expected):
    slots = (4, 0) if swapped else (0, 4)
    assert all(a == b for i, (a, b) in enumerate(zip(first, second)) if i not in slots)
    for i, (hermitian, absolute) in zip(slots, expected):
        assert h.conj(first[i]) == second[i]
        assert h.h(first[i]) == hermitian == h.h(second[i])
        assert h.mul(hermitian, h.sigma(hermitian, 2)) == h.scale(absolute, ONE)


class Case(NamedTuple):
    stock: int
    n: int
    swapped: bool
    q_source: int
    cut: Field
    ports: tuple


def check_natural(stock):
    keys = list(product(range(3), range(5), (False, True)))
    starts = {key: prepare(stock, STOCKS[key[0]], key[1], key[2]) for key in keys}
    assert len(set(starts.values())) == 30
    assert digest(sorted(starts.values())) == ENSEMBLE_SHA
    histories = {key: walk(field, 1, 20) for key, field in starts.items()}
    cases, receipts, banks = [], [], {}
    for key, field in starts.items():
        group, n, swapped = key
        base = starts[0, n, swapped]
        assert (residue(field[0]), residue(field[4])) == (residue(base[0]), residue(base[4]))
        assert (field[0], field[4]) == (starts[group, n, not swapped][4], starts[group, n, not swapped][0])
        assert phase(field) == MARKS[n]
        q_source = 10 if group == 0 else 192
        bank = ledger(field)
        hermitian = (45638, 0, 8743, 8743) if group == 0 else (45722, 0, 8729, 8729)
        columns = ((29, 26, 67, 51),) + (ZERO,) * 6 + ((18, -18, 24, -30),)
        assert bank == Ledger((47, 8, 91, 21), (-432, 234, -161, -102),
                              hermitian, 82523 + q_source, columns)
        assert banks.setdefault(q_source, bank) == bank
        history = histories[key]
        check_write(history, group, n)
        cut = history[15].full
        assert cell(cut, 6, 3)[:2] == signed(WORDS[n])
        assert cell(cut, 6, 3)[:2] != cell(field, 6, 3)[:2]
        assert tuple(cell(cut, 2, y)[:2] for y in range(5)) == tuple(map(signed, WORDS))
        ports = observe(history)
        assert code(ports) == CODES[n] and incident(ports) == INCIDENT
        cases.append(Case(*key, q_source, cut, ports))
        receipts.append((key, digest(field), digest(cut), digest(history[-1].full), ports))
    for swap in (False, True):
        check_equal_slot_norms(starts[0, 1, swap], starts[0, 4, swap], swap,
                               (((3, 0, -2, -2), 11), (ONE, 1)))
    return cases, banks, digest(receipts)


def check_swaps(cases):
    joint = set().union(*(input_cone(*p) for p in PORTS))
    assert len(joint) == 106
    assert all(h.index(6, 2, y, r) not in joint for y in range(5) for r in (0, 1))
    counts, receipts = Counter(), []
    for host, donor in product(cases, repeat=2):
        if host.q_source != donor.q_source:
            continue
        old = cell(host.cut, 6, 3)[:2]
        donated = cell(donor.cut, 6, 3)[:2]
        bank_row = tuple(cell(host.cut, 2, y)[:2] for y in range(5)).index(donated)
        graft = replace_material(host.cut, 6, 3, donated)
        payment = replace_material(host.cut, 2, bank_row, old)
        funded = replace_material(graft, 2, bank_row, old)
        assert ledger(funded) == ledger(host.cut)
        assert funded[2::4] == host.cut[2::4] and funded[3::4] == host.cut[3::4]
        actual = observe(walk(funded, 17, 20))
        assert actual == donor.ports == observe(walk(graft, 17, 20))
        assert observe(walk(payment, 17, 20)) == host.ports
        assert code(actual) == CODES[donor.n] and incident(actual) == INCIDENT
        counts[host.q_source] += 1
        primary = host.stock == donor.stock == 0 and not host.swapped and not donor.swapped
        binary = host.n in (1, 4) and donor.n in (1, 4)
        counts["primary"] += int(primary)
        counts["binary"] += int(binary)
        counts["primary_binary"] += int(primary and binary)
        receipts.append((host[:3], donor[:3], bank_row, digest(funded), actual))
    assert (counts[10], counts[192], counts["primary"], counts["binary"], counts["primary_binary"]) == (100, 400, 25, 80, 4)
    return counts, digest(receipts)


def check_beta8(stock, blank):
    starts, receipts = {}, []
    common = None
    for n, swapped in product(range(5), (False, True)):
        f = prepare(stock, h.scale(8, ONE), n, swapped)
        ref = prepare(stock, ONE, n, swapped)
        assert (residue(f[0]), residue(f[4])) == (residue(ref[0]), residue(ref[4]))
        history = walk(f, 1, 20)
        ports = observe(history)
        assert phase(f) == MARKS[n]
        assert ledger(f).q == 82785
        if common is None:
            common = ledger(f)
        assert ledger(f) == common
        assert cell(history[15].full, 6, 3)[:2] == blank
        assert code(ports) == (0, 0, 0, 0) and incident(ports) == INCIDENT
        starts[n, swapped] = f
        receipts.append((n, swapped, digest(history[15].full), ports))
    for swap in (False, True):
        check_equal_slot_norms(starts[1, swap], starts[4, swap], swap,
                               (((73, 0, -9, -9), 5905), ((57, 0, 7, 7), 2801)))
        assert (phase(starts[1, swap]), phase(starts[4, swap])) == (4, 1)
    return len(starts), digest(receipts)


def main():
    stock = receiver()
    assert ledger(stock).q == 82523 and len(set(WORDS)) == len(set(CODES)) == 5
    cases, banks, natural_sha = check_natural(stock)
    counts, donor_sha = check_swaps(cases)
    off = walk(stock, 1, 20)
    blank = cell(off[15].full, 6, 3)[:2]
    assert blank == signed(D) and all(not step.events for step in off)
    assert code(observe(off)) == (0, 0, 0, 0) and incident(observe(off)) == INCIDENT
    controls, beta_sha = check_beta8(stock, blank)

    print("Fixed-p=7 H3 material reader | NON-CANONICAL L1 | 8x6 | even first")
    print(f"initial-fields sha256={ENSEMBLE_SHA} natural={len(cases)} inverse=20 ticks")
    print(f"receiver Q={ledger(stock).q} complete Q10={banks[10].q} Q192={banks[192].q}")
    for n, (mark, word, table) in enumerate(zip(MARKS, WORDS, CODES)):
        print(f"n={n} exponent={mark} w={word} B17..20={''.join(map(str, table))} preparations=6")
    print(f"natural field/port receipt sha256={natural_sha}")
    print(f"binary primary={counts['primary_binary']} in-block={counts['binary']} five primary={counts['primary']}")
    print(f"donors Q10={counts[10]} Q192={counts[192]} balanced={counts[10]+counts[192]} "
          "register-only=500 payment-only=500 unchanged-host-RF")
    print(f"full donor port receipt sha256={donor_sha}")
    print("source off blank signed 16, code 0000, zero B events")
    print(f"beta=8 ordered controls={controls} Q=82785 n=1,4 exponents=4,1 same blank and code 0000")
    print(f"beta=8 receipt sha256={beta_sha}")


if __name__ == "__main__":
    main()
