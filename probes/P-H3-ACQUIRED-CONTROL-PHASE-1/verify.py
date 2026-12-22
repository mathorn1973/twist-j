#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Frozen acquired phase control, complete apparatus and exact relations."""

import hashlib
import importlib
import json
from pathlib import Path
import traceback


ROOT = Path(__file__).resolve().parent
FROZEN = {
    'PANEL-SCHEMA.md': 'd8207c0ba987b0aa193c5ee76f5037a275af698a968028494435bcefe9520ce5',
    'PREREG.md': '5d1c3e39fb1ca2ca86184a324ef93c68f66e7b57a5ef9d989ca21147b296d4bb',
    'PROOF-NATIVE.md': 'dd81b3ab2988a313438d7f2b9adf8877a0ad348dc0404204085bd21d642e1f74',
    'PROOF-RELATIONS.md': '9818b678fa100a9392ff82511df8e1525a11bb0947ef568b25b82ece1bdda1b2',
    'SOURCES.md': '5147444f8f770781a2a6447787490c9017866bd7189dc43b47d2d5134e270dd3',
    'blind_core.py': '30618c4d5bb0f34eb59c6553a6f47cb9ccbb83c88e5d3d8b8345282d8c74953a',
    'break.py': '5a024e485c4e311d76593f18c8e23b14eabab75911970e745408389f7dd2f183',
    'core.py': '72e6bda7a614db95d0e8e6af749be5f2ce0625bec7ab08b6f3c76fb76d095199',
    'primary.py': 'e0c8807a4e407c8398422f2a5094e6e9401888efe669dec9a00b1c5f61e13ed7',
    'relations.py': 'e0a9000a0300103b9f65295309a11de5184b2de0982fe29456bea3cbaad5cb00',
}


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
        for index, (left, right) in enumerate(zip(a, b)):
            found = difference(left, right, path+'/'+str(index))
            if found is not None:
                return found
        return None
    return None if encoded(a) == encoded(b) else [path, a, b]


def compact(packet):
    omitted = {'states', 'post_c1', 'post_c3', 'first_tags', 'c3_contacts'}
    summaries = []
    for entry in packet['native']:
        item = {key: value for key, value in entry.items() if key not in omitted}
        item['initial'] = entry['states'][0]
        item['final'] = entry['states'][-1]
        summaries.append(item)
    return {'native': summaries, 'no_b': packet['no_b'],
            'causality': packet['causality'],
            'isolated_control': packet['isolated_control']}


def main():
    if not __debug__:
        raise RuntimeError('exact audit requires enabled assertions')
    for name, wanted in sorted(FROZEN.items()):
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != wanted:
            raise RuntimeError('source custody mismatch: '+name)
    report = {'probe': 'P-H3-ACQUIRED-CONTROL-PHASE-1',
              'status': 'NON-CANONICAL', 'layer': 'L1', 'rejections': []}

    def checked(label, function):
        try:
            value = function()
            if value is None:
                raise RuntimeError('missing panel result: '+label)
            return value
        except AssertionError as error:
            frame = traceback.extract_tb(error.__traceback__)[-1]
            report['rejections'].append(
                [label, str(error), Path(frame.filename).name,
                 frame.lineno, frame.line])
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
        left_relations = checked('relations/primary', lambda: relations.run(left))
        right_relations = checked('relations/alternate', lambda: relations.run(right))
        report['relations'] = left_relations
        if encoded(left_relations) != encoded(right_relations):
            report['rejections'].append(
                ['relations-comparison', difference(left_relations, right_relations)])
    else:
        report['agreement'] = False
    if left is not None:
        report['native_packet'] = compact(left)
    elif right is not None:
        report['alternate_native_packet'] = compact(right)
    report['verdict'] = 'REJECT' if report['rejections'] else 'PASS'
    report['scope'] = (
        'acquired native reference selects one of two independent material phases; '
        'first complete apparatus ready return90, least full period450; '
        'one order5 native return, projected commuting data actions, '
        'zero integrated90 bond currents, NO_B identity, no inferred spatial faces')
    print(encoded(report).decode('ascii'))
    print('RESULT '+report['verdict']+
          ' P-H3-ACQUIRED-CONTROL-PHASE-1 NON-CANONICAL L1')


if __name__ == '__main__':
    main()
