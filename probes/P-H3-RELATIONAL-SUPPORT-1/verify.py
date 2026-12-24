# SPDX-License-Identifier: Apache-2.0
"""Frozen native causal-support panel and cellular-completion controls."""

import hashlib
import json
from pathlib import Path
import sys
import traceback

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SOURCE_HASHES = {
    "COMPARISON.md": "193da461bc51360648634f2141855ac3f3d981c1e527b94076b561752580125d",
    "OWN-ASSESSMENT.md": "1585acaaf56a798825dddb7d0413ac5f063da6de310c317a664fddac8f1a6ad5",
    "PREREG-TWO-AXIS.md": "53dd95df0afe7bde0926d8c36a0edd6ec158146f0044b2480afef558be8e7327",
    "PREREG.md": "9001f5558f8e95102f059df7d970bab89e413595fa8f8ed1933500225582d978",
    "PROOF-BRIDGE.md": "e8eaaea5e92acdd8064a1433570fd1da0ec8625439e229b78ac89318c1d79446",
    "PROOF-TWO-AXIS.md": "a6582d5de17723b5f0a84f29efec91d4a9a346bf4f9c0bb59f2f30795d8abf15",
    "SOURCES.md": "886fc1ccba2d390c20b1fd9d938380563ab26627cd51b1798dc7eb6046d477c6",
    "blind_core.py": "30618c4d5bb0f34eb59c6553a6f47cb9ccbb83c88e5d3d8b8345282d8c74953a",
    "blind_two_axis.py": "49e7a2168d8065d272908c8c2b072c6fc70c9a0c3d863f2f5110fb310d373b39",
    "core.py": "72e6bda7a614db95d0e8e6af749be5f2ce0625bec7ab08b6f3c76fb76d095199",
    "graph_topology.py": "8f7b8c9f860213cca81b9365df54223e7a10e3944b041dae2ba6f5f00ee229c9",
    "native.py": "6229c2a8521f56d3fdb62b1042912831b02d12478193361d320f42ead9165833"
}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=True)


def digest(value):
    return hashlib.sha256(canonical(value).encode('ascii')).hexdigest()


def attempt(function):
    try:
        return {'accepted': True, 'value': function()}
    except Exception as error:
        where = traceback.extract_tb(error.__traceback__)[-1]
        return {'accepted': False, 'error_type': type(error).__name__,
                'error': str(error), 'source_file': Path(where.filename).name,
                'source_line': where.lineno, 'predicate': where.line}


def first_difference(a, b, path='root'):
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        if len(a) != len(b):
            return {'path': path+'.length', 'primary': len(a), 'independent': len(b)}
        for i, (x, y) in enumerate(zip(a, b)):
            if canonical(x) != canonical(y):
                return first_difference(x, y, path+'['+str(i)+']')
    elif isinstance(a, dict) and isinstance(b, dict):
        if sorted(a) != sorted(b):
            return {'path': path+'.keys', 'primary': sorted(a), 'independent': sorted(b)}
        for key in sorted(a):
            if canonical(a[key]) != canonical(b[key]):
                return first_difference(a[key], b[key], path+'.'+key)
    return {'path': path, 'primary': a, 'independent': b}


def main():
    if not SOURCE_HASHES:
        raise RuntimeError('No frozen source inventory')
    for name, wanted in SOURCE_HASHES.items():
        if hashlib.sha256((HERE/name).read_bytes()).hexdigest() != wanted:
            raise RuntimeError('Frozen source hash mismatch: '+name)
    import native
    import blind_two_axis
    import graph_topology
    primary = attempt(native.audit)
    independent = attempt(blind_two_axis.audit)
    chains = attempt(graph_topology.audit)
    compare = {'accepted': False, 'status': 'UNAVAILABLE'}
    ports = {'accepted': False, 'status': 'UNAVAILABLE'}
    seams = {'accepted': False, 'status': 'UNAVAILABLE'}
    if primary['accepted'] and independent['accepted']:
        a, b = primary['value'], independent['value']
        equal = canonical(a) == canonical(b)
        compare = {'accepted': equal, 'status': 'EQUAL' if equal else 'MISMATCH',
                   'primary_sha256': digest(a), 'independent_sha256': digest(b),
                   'orbits': 30, 'control_launches': 3, 'control_laws': 2}
        if not equal:
            compare['first_difference'] = first_difference(a, b)
    if primary['accepted']:
        initial = primary['value']['orbits'][0]
        ports = attempt(lambda: graph_topology.audit_ports(
            initial['active_sites'],
            [i for i in range(16) if initial['bond_q'][i]],
            [i for i in range(16) if initial['bond_q'][i+16]]))
    if primary['accepted'] and chains['accepted']:
        def verify_seams():
            cells = chains['value']
            values = []
            for record in primary['value']['orbits']:
                chain = record['bond_q']
                assert all(graph_topology.dot(row, chain) == 0 for row in cells['boundary_one'])
                winding = [graph_topology.dot(cells[key], chain) for key in ('seam_x', 'seam_y')]
                assert winding == [4*chain[0], 4*chain[0]] and all(winding)
                values.append({'case': record['case'], 'homology_coordinates': winding})
            return values
        seams = attempt(verify_seams)
    ok = all(x['accepted'] for x in (primary, independent, chains, compare, ports, seams))
    # Full primary certificates are retained; equal alternate certificates
    # are committed by their digest, with their independent source public.
    independent_record = independent
    if independent['accepted']:
        independent_record = {'accepted': True, 'sha256': digest(independent['value']),
                              'orbits': len(independent['value']['orbits']),
                              'controls': len(independent['value']['controls']),
                              'local_order': independent['value']['local_order']}
    payload = {
        'probe': 'P-H3-RELATIONAL-SUPPORT-1',
        'status': 'NON-CANONICAL candidate; L1 arithmetic and declared mathematical readings',
        'outcome': 'PASS' if ok else 'REJECTED_COMPONENT_OR_MISMATCH',
        'source_hashes': SOURCE_HASHES, 'primary': primary,
        'independent': independent_record, 'independent_comparison': compare,
        'integer_chains': chains, 'live_port_graph_auxiliary': ports,
        'native_cycle_seam_pairings': seams,
        'independence': 'fresh panel implementations frozen before output; reused independent arithmetic engines; same-session opposition; external acceptance pending'}
    print(canonical(payload))
    print('P-H3-RELATIONAL-SUPPORT-1 EXACT AUDIT COMPLETE')


if __name__ == '__main__':
    main()
