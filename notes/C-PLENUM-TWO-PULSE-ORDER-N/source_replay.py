#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Replay the passive comparisons and original field holds with the published step."""
import csv
import hashlib
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / 'reproduce/plenum-full-chain-record/verify.py'
SOURCE_BLOB = 'bea7b4aba4623d5970db49abeceabebed70e77ed'
LENGTH = 8192
SITES = range(-6, 7, 2)


def read_published_step():
    data = SOURCE.read_bytes()
    obj = b'blob ' + str(len(data)).encode() + b'\0' + data
    assert hashlib.sha1(obj).hexdigest() == SOURCE_BLOB
    spec = importlib.util.spec_from_file_location('published_contact', SOURCE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_sites(cell):
    return set() if cell == '.' else {int(i) for i in cell.split(',')}


def replay(module, row, near_positive, letters):
    n0, near, far = (int(row[k]) for k in ('n0', 'near', 'far'))
    field = {0: module.MM, near: module.xpacket(near_positive, 0),
             far: module.xpacket(not near_positive, 0)}
    initial = module.accounts(field)
    held = {(i, v) for i in SITES for v in (module.MM, module.MP)}
    for n in range(n0 + 1, n0 + LENGTH + 1):
        field = module.step(field, letters[n])
        if n >= n0 + 7169:
            held = {(i, v) for i, v in held if field.get(i) == v}
    assert module.accounts(field) == initial
    prefix = 'plus_near_' if near_positive else 'minus_near_'
    for key, word in [('MM', module.MM), ('MP', module.MP)]:
        assert {i for i, v in held if v == word} == read_sites(row[prefix + key])
    return field


def main():
    m = read_published_step()
    letters = [None] + [m.letter(i) for i in range(1, 65537)]
    changes = []
    with (HERE / 'LINE-RESULT.tsv').open() as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    for row in rows:
        hit = any(row[key] != '.' for key in ('MP_MM_witness_sites', 'MM_MP_witness_sites'))
        for positive in (True, False):
            field = replay(m, row, positive, letters)
            if not hit:
                continue
            start = int(row['n0']) + LENGTH
            target = field[0]
            for n in range(start + 1, 65537):
                field = m.step(field, letters[n])
                if field.get(0) != target:
                    changes.append(n)
                    break
            else:
                changes.append(None)
    print('published contact source blob', SOURCE_BLOB)
    print('checked paired cases', len(rows), 'histories', 2 * len(rows))
    print('passive-hit arms', len(changes), 'actual later changes', len(changes) - changes.count(None))
    print('first changed absolute boundaries in frozen pair and arm order', *changes)


if __name__ == '__main__':
    main()
