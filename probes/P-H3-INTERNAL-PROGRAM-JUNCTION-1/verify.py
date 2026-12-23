#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Frozen native instruction and full-record audit, exact integers only."""

import hashlib
import importlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
FROZEN = {'PANEL-SCHEMA.md': '1c4decd1440005cf51b97f2533a24241ec97bc1640e8e5c5d9dc9eb77d3b3821',
 'PREREG.md': 'c46f26c0cf21bd6d784c8e5a9cab31534eb6ce0362111194fbe3d4085ca9f425',
 'PROOF-LIMITS.md': '0bf24f850ced7225e8eb3182492cb360f9de5fe398f53208b2c24b014374a73d',
 'PROOF-NATIVE.md': '3a706ecfc7614e740a9194d5fa243ac90a97609499aecee97ca866f21fd90a24',
 'PROOF-RELATIONS.md': 'b9e21cdb92b8fe470e5580c6d57a608636fe81210891757b3245eb3168e3c81c',
 'SOURCES.md': '2ee511e5fd5e49a8c8455dbf3471d4459f91c495030b9eb320c307767d437155',
 'blind_core.py': '30618c4d5bb0f34eb59c6553a6f47cb9ccbb83c88e5d3d8b8345282d8c74953a',
 'break.py': '62b6db443694f502acab216560055b38d76646114d1f77501942e6986f45ccb0',
 'core.py': '72e6bda7a614db95d0e8e6af749be5f2ce0625bec7ab08b6f3c76fb76d095199',
 'primary.py': '63203e8ac8f8b223d15f8938585b66585c17dd6bb321ae3f90fe9d5b0ce74949',
 'relations.py': 'e532388d1e16948f1f29b296f18c07ef63ced5bae855ebd88fd7b3583ce74d4d'}


def encoded(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'),
                      ensure_ascii=True).encode('ascii')


def digest(value):
    return hashlib.sha256(encoded(value)).hexdigest()


def difference(a, b, path='packet'):
    if isinstance(a, dict) and isinstance(b, dict):
        if sorted(a) != sorted(b):
            return [path, sorted(a), sorted(b)]
        for key in sorted(a):
            found = difference(a[key], b[key], path+'/'+key)
            if found is not None:
                return found
        return None
    if isinstance(a, (tuple, list)) and isinstance(b, (tuple, list)):
        if len(a) != len(b):
            return [path+'/length', len(a), len(b)]
        for i, (left, right) in enumerate(zip(a, b)):
            found = difference(left, right, path+'/'+str(i))
            if found is not None:
                return found
        return None
    return None if a == b else [path, a, b]


def main():
    if not __debug__:
        raise RuntimeError('exact audit requires enabled assertions')
    if not FROZEN:
        raise RuntimeError('missing frozen source inventory')
    for name, wanted in sorted(FROZEN.items()):
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != wanted:
            raise RuntimeError('source custody mismatch: '+name)
    report = {'probe': 'P-H3-INTERNAL-PROGRAM-JUNCTION-1',
              'status': 'NON-CANONICAL', 'layer': 'L1', 'rejections': []}

    def checked(label, function):
        try:
            return function()
        except AssertionError as error:
            report['rejections'].append([label, str(error)])
            return None

    primary = importlib.import_module('primary')
    alternate = importlib.import_module('break')
    relations = importlib.import_module('relations')
    left = checked('primary', primary.run)
    right = checked('alternate', alternate.run)
    report['primary'] = 'PASS' if left is not None else 'REJECT'
    report['alternate'] = 'PASS' if right is not None else 'REJECT'
    if left is not None and right is not None:
        report['primary_packet_sha256'] = digest(left)
        report['alternate_packet_sha256'] = digest(right)
        report['agreement'] = encoded(left) == encoded(right)
        if not report['agreement']:
            report['rejections'].append(['comparison', difference(left, right)])
        left_relations = checked('relations/primary', lambda: relations.run(left['write']))
        right_relations = checked('relations/alternate', lambda: relations.run(right['write']))
        report['relations'] = left_relations
        if left_relations != right_relations:
            report['rejections'].append(['relations-comparison',
                                         difference(left_relations, right_relations)])
    else:
        report['agreement'] = False
    for label, packet in (('primary', left), ('alternate', right)):
        if packet is not None:
            report[label+'_write_summary'] = [
                {key: record[key] for key in
                 ('key', 'account', 'prefix_sha256', 'payload_q', 'decoded',
                  'seam_key', 'survey')} for record in packet['write']]
    if left is not None:
        report['write_complete_states'] = [
            [record['key'], record['states']] for record in left['write']]
        report['select'] = left['select']
        report['controls'] = left['controls']
    report['verdict'] = 'REJECT' if report['rejections'] else 'PASS'
    report['scope'] = ('two actual preloaded native writes with retained full record; '
                       'separate retained parity selector; '
                       'no immediate nontrivial loader reuse or forced spatial faces')
    print(encoded(report).decode('ascii'))
    print('RESULT '+report['verdict']+
          ' P-H3-INTERNAL-PROGRAM-JUNCTION-1 NON-CANONICAL L1')


if __name__ == '__main__':
    main()
