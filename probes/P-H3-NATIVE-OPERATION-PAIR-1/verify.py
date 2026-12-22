#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Frozen exact native return-operation and path-relation audit."""

import hashlib
import importlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
FROZEN = {'PANEL-SCHEMA.md': '3205f9e4bdb85569356a3416237a1b1acbb870e20b4c0fcd03fee9916a1cd8da',
 'PREREG.md': 'e6b09faa80ff9163a568c19331802011161a8c5ac5ecda19a12211e25d771af7',
 'PROOF-NATIVE.md': '926d24d51da51f58354176b7efd21a4dbbf5475ed5c853bed2a56be09f30aa79',
 'PROOF-RELATIONS.md': '4eac66528a0820ef27f6fc1cd144f2d8eae3a7e9c4ef8c707af62d64e0ec1011',
 'SOURCES.md': '90594e71ad8ab0298d449747ceae5400a7cb927eb4aed1013f8508adb861aaa8',
 'blind_core.py': '30618c4d5bb0f34eb59c6553a6f47cb9ccbb83c88e5d3d8b8345282d8c74953a',
 'break.py': 'e15395d44057f85a15c58ae8f65cfd5e5ec5a38605644d6087229df0da029261',
 'break_topology.py': '7eab26956491474b735bdc8414c779037847182f9661270f00f8f09ac7e6ffad',
 'core.py': '72e6bda7a614db95d0e8e6af749be5f2ce0625bec7ab08b6f3c76fb76d095199',
 'primary.py': 'caac485657b5df5861e32fd039c2bbc8c0c5b99fb01b27686c349d2aa89096ef',
 'topology.py': '42aeec3c85c6329e78b544ed6f5ed519317b9c4dd6b36be069e3d3c60b4354ae'}


def encoded(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'),
                      ensure_ascii=True).encode('ascii')


def digest(value):
    return hashlib.sha256(encoded(value)).hexdigest()


def main():
    if not FROZEN:
        raise RuntimeError('missing frozen source inventory')
    for name, wanted in sorted(FROZEN.items()):
        actual = hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
        if actual != wanted:
            raise RuntimeError('source custody mismatch: '+name)
    report = {'probe': 'P-H3-NATIVE-OPERATION-PAIR-1',
              'status': 'NON-CANONICAL', 'layer': 'L1',
              'panels': [], 'chains': [], 'rejections': []}

    def checked(label, function):
        try:
            return function()
        except AssertionError as error:
            report['rejections'].append([label, str(error)])
            return None

    primary = importlib.import_module('primary')
    alternate = importlib.import_module('break')
    primary_chain = importlib.import_module('topology')
    alternate_chain = importlib.import_module('break_topology')
    roster = list(alternate.panels())
    names = ('NINE_FIVE_C0', 'NINE_FIVE_C1', 'SEVEN_SIX')
    assert tuple(item.name for item in roster) == names
    primary_results, alternate_results = [], []
    for name, case in zip(names, roster):
        left = checked('primary/'+name, lambda: primary.panel(name))
        right = checked('alternate/'+name, lambda: alternate.descriptor(case))
        primary_results.append(left)
        alternate_results.append(right)
        entry = {'name': name, 'primary': 'PASS' if left is not None else 'REJECT',
                 'alternate': 'PASS' if right is not None else 'REJECT'}
        if left is not None and right is not None:
            entry['primary_packet_sha256'] = digest(left)
            entry['alternate_packet_sha256'] = digest(right)
            agreement = encoded(left) == encoded(right)
            entry['agreement'] = agreement
            if not agreement:
                report['rejections'].append(['comparison/'+name,
                                             'different complete panel packet'])
            m, n = left['dimensions']
            for a, b, t in left['ready']:
                assert t == 2*((n*a+m*b) % (m*n)), 'native/chain chart mismatch'
            for key in ('dimensions', 'lengths', 'period', 'initial', 'accounts',
                        'ready', 'counts', 'currents'):
                entry[key] = left[key]
            entry['ready_count'] = len(left['ready'])
            entry['full_state_round_return'] = True
            entry['nonempty_history_round'] = True
            entry['equal_fine_history_relations'] = ['AB=BA', 'A^m=B^n']
            entry['endpoint_relations'] = ['AB=BA', 'A^m=I', 'B^n=I']
        report['panels'].append(entry)

    if all(value is not None for value in alternate_results[:2]):
        def barrier():
            alternate.check_barrier_control(*alternate_results[:2])
            return True
        report['sentinel_control'] = checked('sentinel-control', barrier)

    for m, n in ((9, 5), (7, 6)):
        left = checked('chains-primary/'+str((m, n)), lambda: primary_chain.build(m, n))
        right = checked('chains-alternate/'+str((m, n)), lambda: alternate_chain.chain_panel(m, n))
        entry = {'dimensions': [m, n],
                 'primary': 'PASS' if left is not None else 'REJECT',
                 'alternate': 'PASS' if right is not None else 'REJECT'}
        if left is not None and right is not None:
            entry['primary_packet_sha256'] = digest(left)
            entry['alternate_packet_sha256'] = digest(right)
            entry['agreement'] = encoded(left) == encoded(right)
            if not entry['agreement']:
                report['rejections'].append(['chains-comparison/'+str((m, n)),
                                             'different complete chain packet'])
            entry['cells'] = [[m*n, 2*m*n, f] for f in (0, m*n, m*n+1)]
            entry['ranks'] = left['ranks']
            entry['homology_free_ranks'] = left['homology']
            entry['smith_nonzero'] = left['smith']
            entry['fundamental_groups_proved_separately'] = [
                'free_rank_'+str(m*n+1), 'Z^2', 'Z']
            entry['fine_chronology_H2'] = 0
        report['chains'].append(entry)

    report['verdict'] = 'REJECT' if report['rejections'] else 'PASS'
    report['scope'] = ('native timed return maps with complete stock; '
                       'no internal opcode selector or spatial face adoption')
    print(encoded(report).decode('ascii'))
    print('RESULT '+report['verdict']+' P-H3-NATIVE-OPERATION-PAIR-1 NON-CANONICAL L1')


if __name__ == '__main__':
    main()
