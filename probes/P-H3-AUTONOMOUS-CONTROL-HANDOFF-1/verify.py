#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Frozen native autonomous phase control and independently checked packets."""

import hashlib
import importlib
import json
from pathlib import Path
import traceback


ROOT = Path(__file__).resolve().parent
FROZEN = {
    'PANEL-SCHEMA.md': '39ec9a0906abe5ff839f7cd8166be39cea43430f902866a6b391356418d72d85',
    'PREREG.md': '6e2ff1892eb402b382f03dfc5cc7dc414857a89298902e07423df9cb9f5f6b38',
    'PROOF-NATIVE.md': 'b85c705f89934ad07490a12b8646f99df79962b74b37eb25eab756b63c66d364',
    'PROOF-RELATIONS.md': '2e1c188054ba713acf2118918b097619724344ce90db1f88731cd629e40c7dde',
    'SOURCES.md': '32b8b1634a1f7a642c1b24c767bec0523fa3bf964c4552de661d7814ce30d85c',
    'blind_core.py': '30618c4d5bb0f34eb59c6553a6f47cb9ccbb83c88e5d3d8b8345282d8c74953a',
    'break.py': '2182851d43fe2eea1ec28e25e622da31f3495699c601b0cb1b98e9ffee85fc33',
    'core.py': '72e6bda7a614db95d0e8e6af749be5f2ce0625bec7ab08b6f3c76fb76d095199',
    'primary.py': '866d3df08b0dcf1b2bed3093a59f30751e625872ee913a308727547ee432b453',
    'relations.py': 'b124078d4b272a0e0ed3337ee7281f2360d7e7df7a97f8702e30b5485336fbae',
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
    result = {key: packet[key] for key in ('causality', 'alphabet')}
    for kind in ('native', 'no_b'):
        result[kind] = []
        for entry in packet[kind]:
            item = {key: value for key, value in entry.items()
                    if key not in ('states', 'history')}
            item['initial'] = entry['states'][0]
            item['cut3'] = entry['states'][3]
            item['final'] = entry['states'][-1]
            result[kind].append(item)
    return result


def main():
    if not __debug__:
        raise RuntimeError('exact audit requires enabled assertions')
    if len(FROZEN) != 10:
        raise RuntimeError('incomplete source custody manifest')
    for name, wanted in sorted(FROZEN.items()):
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != wanted:
            raise RuntimeError('source custody mismatch: '+name)
    report = {'probe': 'P-H3-AUTONOMOUS-CONTROL-HANDOFF-1',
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
        'native phase control alternates two data translations every3 ticks; '
        'full Q28 stock, first ready3, least full period30, '
        'all50 inputs, zero quadratic energy currents, '
        'nonzero marked additive circulation, causal native-path comparison, '
        'NO_B control, alphabet norm-transfer obstruction, '
        'actual cyclic order10 and commuting projected order25; '
        'no inferred spatial face or higher-layer field')
    print(encoded(report).decode('ascii'))
    print('RESULT '+report['verdict']+
          ' P-H3-AUTONOMOUS-CONTROL-HANDOFF-1 NON-CANONICAL L1')


if __name__ == '__main__':
    main()
