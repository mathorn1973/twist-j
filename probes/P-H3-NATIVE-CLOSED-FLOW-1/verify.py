# SPDX-License-Identifier: Apache-2.0
"""Frozen exact native-flow audit; scientific rejection is retained."""

import hashlib
import json
from pathlib import Path
import sys
import traceback

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SOURCE_HASHES = {
    "BREAK-NATIVE.md": "14d40a04b44df97a37c82d1d889cda0e2018db99c012bdaf305266884095d1db",
    "COMPARISON.md": "d19792f2ab4283d5ffa7d52de1358e74b0f3fe30b85cce556935cc78ecc9f61f",
    "PREREG-FLOW.md": "a116a67c5257ea4099ee9a06e16accabd63be9b3b2d7f9f48385e9686f5c2392",
    "PREREG-MEMORY.md": "2c4c804bc622fe0e5c79db46413cc80fd1fcbbbf6a71f98d11583548851bf58a",
    "PREREG-PHASE.md": "c0a9f6f904e8b40733f334b3c113811859880dcc8d7aa131d85653c7eef17fef",
    "PREREG.md": "8b13dc46513dca73c54f1bc5d2eeb82fbd4f9e904c906b96dc1508890869a650",
    "PROOF-FLOW.md": "39deff1187e8516e3eb2e6a7cf2086d002e282f6cb2f76cab4563d0b5f85cc79",
    "PROOF-MEMORY.md": "b613238f72611484b0ac76475503403dd3d35ee4294420648eefe27198826451",
    "PROOF-PHASE.md": "eeb10992e3af6f7b58ae1caeeaa861a9b10e60d22e9fad6be627638c9696148e",
    "SOURCES.md": "c1c7770d63202f843dd52a1f268454cc145ef5cdbe2fefa0d19ad0e1da73c431",
    "break_native.py": "30618c4d5bb0f34eb59c6553a6f47cb9ccbb83c88e5d3d8b8345282d8c74953a",
    "cases.py": "3b7be0e7fcb675e00cc63925bee058d5efeb4f756d5fc540ed68f5014e2b8566",
    "certificates.py": "dc705a6defbe65155c8c1d1c75c2b360031493e656e88b9f4ab491c76bd1bf76",
    "core.py": "72e6bda7a614db95d0e8e6af749be5f2ce0625bec7ab08b6f3c76fb76d095199",
    "flow.py": "5ecc93d65a71e88e4f8db746bee67ee57f169aa5bfe6992ecd474364c07d2112",
    "memory.py": "430252920dce34b02f954e11b19090ded843af5c0760632074ce5b4880f393c9",
    "phase.py": "ad729a4de45bc14b9501ca35a6d22237e6a67049da09f43b389546eb3ae86040"
}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'))


def attempt(function):
    try:
        return {'accepted': True, 'value': function()}
    except AssertionError as error:
        where = traceback.extract_tb(error.__traceback__)[-1]
        return {'accepted': False, 'assertion': str(error),
                'source_file': Path(where.filename).name,
                'source_line': where.lineno, 'predicate': where.line}


def main():
    for name, expected in SOURCE_HASHES.items():
        actual = hashlib.sha256((HERE/name).read_bytes()).hexdigest()
        if actual != expected:
            raise RuntimeError('Frozen source hash mismatch: '+name)
    import flow
    import phase
    import memory
    import cases
    import certificates
    # The independent source was frozen without its author's reading any
    # primary Python implementation or any computed output.
    import break_native

    flow_result = attempt(flow.audit)
    phase_result = attempt(phase.audit)
    memory_result = attempt(memory.audit)
    primary = attempt(lambda: certificates.audit(cases.roster()))
    independent = attempt(break_native.audit)
    comparison = {'accepted': False, 'status': 'UNAVAILABLE'}
    if primary['accepted'] and independent['accepted']:
        left, right = primary['value'][0], independent['value']
        same = canonical(left) == canonical(right)
        comparison = {'accepted': same,
                      'primary_sha256': hashlib.sha256(canonical(left).encode()).hexdigest(),
                      'independent_sha256': hashlib.sha256(canonical(right).encode()).hexdigest(),
                      'case_count': len(left), 'status': 'EQUAL' if same else 'MISMATCH'}
        if not same:
            for key in sorted(set(left) | set(right)):
                if canonical(left.get(key)) != canonical(right.get(key)):
                    comparison['first_mismatch'] = {'key': key, 'primary': left.get(key),
                                                    'independent': right.get(key)}
                    break
    accepted = all(x['accepted'] for x in
                   (flow_result, phase_result, memory_result, primary, independent, comparison))
    payload = {
        'probe': 'P-H3-NATIVE-CLOSED-FLOW-1',
        'status': 'NON-CANONICAL candidate; L1 arithmetic dynamics only',
        'outcome': 'PASS' if accepted else 'REJECTED_COMPONENT_OR_MISMATCH',
        'source_hashes': SOURCE_HASHES,
        'flow': flow_result, 'phase': phase_result, 'memory': memory_result,
        'native_certificates_and_coupling': primary,
        'independent_native_certificates': independent,
        'comparison': comparison,
        'independence': 'separately written same-session implementation; external acceptance pending',
    }
    print(canonical(payload))
    print('P-H3-NATIVE-CLOSED-FLOW-1 EXACT AUDIT COMPLETE')


if __name__ == '__main__':
    main()
