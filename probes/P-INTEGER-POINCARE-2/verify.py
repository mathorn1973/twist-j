#!/usr/bin/env python3
"""Pinned exact audit of a supplied 2I cell quotient and its boundaries."""
import sys
sys.dont_write_bytecode = True

import contextlib
import hashlib
import io
import json
from math import gcd
from pathlib import Path

# Populated once from the accepted prospective source bytes before pinning.
SOURCE_SHA256 = {'BREAK-GEOMETRY.md': '5a6dbf8d9b629c16e392f24b0b3435174b50ed215936138d80cd6ab2c3af4847', 'BREAK-MAXWELL.md': 'f636e7a128388d67594d18310278058ffa98313ec98e6f17e4512ba391e1b74f', 'BREAK-NATIVE.md': '251dba49ba897f37a206479ba4b60491d346f5d7cf38fb5a388ad79e2906ad0c', 'PREREG-A.md': '25e1adaff53f76d761e517b07288714c09588d9ce820f8934da195ee19b6f2e1', 'PREREG-B.md': '6daeece88b7ae94262f8097bb0f50cbbfc25d0734c6f93906b6580ad527f2ab1', 'PREREG-C.md': 'db331ba5f4af62ea19c3827443aa72b702dc2dfd264b4f5b79422f4d1cea09cb', 'PREREG-D.md': '942f798ec832fbbb4ef57650cf1a1960dd6d80092ce35e0aa7e8fc0f9ea7709c', 'PREREG.md': '9048e7bdc5d6cc8bd9669f8c91e53d936367923a60246e8d8380d3bda040fd70', 'PROOF-A.md': '8577547107ab432dc99272e4562e260230d74c80a8f397bba568ac0e88efb3ea', 'PROOF-B.md': '8ae123527cdeba3308fce74627c571af928848e974c7a002b9d0fe7770535e15', 'PROOF-C.md': '57e92938f0fd72c5602eec400fe283addd982f345e7984173595a0914a94ac51', 'SOURCE-AUDIT.md': '0af85d00723730b5cc453e0a5d3a0581566c63eaf89cd56941797555c68f54e1', 'break_geometry.py': 'f46b49ecc52d34efff2a0412834d5eee5a388f09538d4dd912c4ace34dc6f702', 'break_maxwell.py': 'ad78d1c2b3fc146b780498900733f9a1834505405a63b5a8af05a71b2695613b', 'break_native.py': '42e019f29ce7b46cf9aeefc0490b9b7db29b4c03b487572accc98c730380e6ee', 'geometry.py': '84ad5c4b94b55d53b0185f1e3bc92ba7917e5ba5d32dcbdcce8e8ab8b105dacd', 'maxwell.py': '0ac6d03a89fe21ea27cbad5c89fdb2b7adf4868401f96916594c9eea3d064d6c', 'native.py': '572bbc747a3fcc7040c226cfc1dec9ccff5c82ce591bc08d8196deefd8668ace', 'phase.py': '7482d4f5870acf01173c7e3d95a7450b973ebaec61b293a5c81411b97af0f165'}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), default=str)


def primitive(poly):
    assert all(int(x) == x for x in poly)
    values = list(map(int, poly))
    divisor = 0
    for x in values:
        divisor = gcd(divisor, abs(x))
    assert divisor
    values = [x // divisor for x in values]
    return values if values[-1] > 0 else [-x for x in values]


def main():
    here = Path(__file__).resolve().parent
    for name, digest in SOURCE_SHA256.items():
        assert hashlib.sha256((here / name).read_bytes()).hexdigest() == digest, name
    from geometry import build_geometry
    import maxwell
    import phase
    import native
    import break_geometry
    import break_maxwell
    import break_native

    geometric = build_geometry()
    points = break_geometry.build_vertices()
    cells = break_geometry.build_complex(points)
    left, flag_actions = break_geometry.action_permutations(points)
    break_geometry.check_flag_orbit(flag_actions, cells[3])
    transcript = io.StringIO()
    with contextlib.redirect_stdout(transcript):
        break_geometry.check_quotient(cells, left)
    orbits = [break_geometry.cell_orbits(level, left) for level in cells]
    independent_boundaries = [
        break_geometry.boundary(high[0], low[1], len(low[0]))
        for low, high in zip(orbits, orbits[1:])
    ]
    independent = dict(zip(('D1', 'D2', 'D3'), independent_boundaries))
    assert list(map(len, cells)) == geometric['cover_f']
    assert [len(x[0]) for x in orbits] == geometric['quotient_f']
    modal = maxwell.audit(geometric)
    modal_break = break_maxwell.audit(geometric)
    modal_other_basis = break_maxwell.audit(independent)
    assert list(modal['curl_square_characteristic_ascending']) == list(modal_break['characteristic_ascending'])
    assert modal_break['characteristic_ascending'] == modal_other_basis['characteristic_ascending']
    assert primitive(modal['cayley_oscillatory_polynomial_ascending']) == modal_break['cayley_primitive_ascending']
    assert modal_break['cayley_primitive_ascending'] == modal_other_basis['cayley_primitive_ascending']
    assert list(modal['dynamic_periodic_orders']) == modal_break['surviving_orders']
    assert list(modal['harmonic_dimensions']) == modal_break['harmonic_dimensions']
    modal['constrained_nonzero_all_tick_integral_states_exist'] = modal.pop('nonzero_all_tick_integral_states_exist')
    modal['scope'] = 'D1 e=0 and D3^T b=0; unit cochain masses; midpoint h=1'
    phase_output = io.StringIO()
    with contextlib.redirect_stdout(phase_output):
        phase.main()
    native_result = native.audit_native()
    native_break = break_native.audit()
    assert native_result['recurrent_order'] == native_break['recurrent_order']
    assert native_result['recurrent_orders'] == {str(k): v for k, v in native_break['recurrent_element_order_histogram'].items()}
    regular = native.audit_regular(geometric)
    payload = {
        'geometry': geometric,
        'geometry_sha256': hashlib.sha256(canonical(geometric).encode()).hexdigest(),
        'geometry_countercheck': transcript.getvalue(),
        'independent_quaternion_boundaries': independent,
        'maxwell': modal,
        'maxwell_countercheck': modal_break,
        'phase_controls': phase_output.getvalue(),
        'native_controls': native_result,
        'native_countercheck': native_break,
        'regular_permutation_model': regular,
        'status': 'NON-CANONICAL candidate; no physical/native promotion',
        'independence': 'separate implementations in one session, external acceptance pending',
    }
    print(canonical(payload))
    print('P-INTEGER-POINCARE-2 EXACT AUDIT COMPLETE')


if __name__ == '__main__':
    main()
