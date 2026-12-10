#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Frozen complete native record/transfer audit, exact integers only."""

import hashlib
import importlib
import json
from pathlib import Path
import traceback


ROOT = Path(__file__).resolve().parent
FROZEN = {'PANEL-SCHEMA.md': 'aec37505503d59960c4276cd9c38ad40af2d4a4f899db5b93c37cac052191f42',
 'PREREG.md': '1750b0bac0b78e07b7b853835cddfeab963628c406aa284cff4c5b3dd4b30f18',
 'PROOF-NATIVE.md': '783387ff115025b8d596506af3f024e166919b7a15199848babcf673a92d1310',
 'PROOF-RELATIONS.md': '869967cdf6f3bc9bd4fee15059bb5da3f907df2fa2eeb4508ceaa18f3bbb4dad',
 'SOURCES.md': '5294d75c918254d69d584b0b3c08d047f8eafa824c782b46c80f2b02127de856',
 'blind_core.py': '30618c4d5bb0f34eb59c6553a6f47cb9ccbb83c88e5d3d8b8345282d8c74953a',
 'break.py': '2046f51bbdf45ccc51d9e4536556641ed34bd895e673f5307a4a801124994c5a',
 'core.py': '72e6bda7a614db95d0e8e6af749be5f2ce0625bec7ab08b6f3c76fb76d095199',
 'primary.py': '9ff141aa3fd836cc8292ef845022c0cd4bc3180c3c11f3caddb4486f16c3d21a',
 'relations.py': '05f6a24ee1803871cea142af7f33ecb413d0d0d386b5c502d56b39c1b2bd756f'}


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
    return None if a == b else [path, a, b]


def main():
    if not __debug__:
        raise RuntimeError('exact audit requires enabled assertions')
    if not FROZEN:
        raise RuntimeError('missing frozen source inventory')
    for name, wanted in sorted(FROZEN.items()):
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest() != wanted:
            raise RuntimeError('source custody mismatch: '+name)
    report = {'probe': 'P-H3-REGENERATIVE-RECORD-TRANSFER-1',
              'status': 'NON-CANONICAL', 'layer': 'L1', 'rejections': []}

    def checked(label, function):
        try:
            return function()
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
        report['native_packet'] = left
    elif right is not None:
        report['alternate_native_packet'] = right
    report['verdict'] = 'REJECT' if report['rejections'] else 'PASS'
    report['scope'] = (
        'acquired native reference controls the next native contact; '
        'complete nine-tick ready return with a transferred retained bit; '
        'one return involution, zero full-period bond currents, no inferred faces')
    print(encoded(report).decode('ascii'))
    print('RESULT '+report['verdict']+
          ' P-H3-REGENERATIVE-RECORD-TRANSFER-1 NON-CANONICAL L1')


if __name__ == '__main__':
    main()
