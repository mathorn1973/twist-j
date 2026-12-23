# SPDX-License-Identifier: Apache-2.0
"""Frozen exact reference-selected native circulation audit."""

import hashlib
import json
from pathlib import Path
import sys
import traceback

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SOURCE_HASHES = {
    "BREAK-REFERENCE.md": "11b7b822af6132420d47ee9ee329cf5c507c088f95a7056ba928b1c3a8f0691e",
    "COMPARISON.md": "8712043a8f6db2d1f0b843508d2f4426ecf34a83167c08a3fefab883aa4041f0",
    "PREREG-REFERENCE.md": "dcb395440e18ce8c90ff21a7c5f9c093c8b3a15303dd7588a1e884b9c17fb6ba",
    "PREREG.md": "59d83c56ba995e8a3ff4bb8762a43a7602ff064e8dde7db89ff15d4691ad5860",
    "PROOF-REFERENCE.md": "fec4a4f3fcccdf4cb58071524384c5ed5429050e3dbc4a7c210d614a8cb3bb2c",
    "REFERENCE-REVIEW.md": "4da6cf237cfd3c00bb640540b2c715658948ef5c8539901fb4227f5375e2ab88",
    "SOURCES.md": "77a2a09597065342fcae525bd08dd5dd0bb80c3e9921dc079dfe7f1db552188f",
    "blind_core.py": "30618c4d5bb0f34eb59c6553a6f47cb9ccbb83c88e5d3d8b8345282d8c74953a",
    "blind_reference.py": "c577b28e812eb0edd0cf82a2686df05a196a0cd0e598972c1a3670f3a5649a4f",
    "core.py": "72e6bda7a614db95d0e8e6af749be5f2ce0625bec7ab08b6f3c76fb76d095199",
    "reference.py": "87cc00a0cb4e472cda0885597f117ffd781b9b9585631f73b3eebb6c391019c6"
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


def compare(left, right, count):
    a, b = canonical(left), canonical(right)
    result = {'accepted': a == b, 'descriptor_count': count,
              'status': 'EQUAL' if a == b else 'MISMATCH',
              'primary_sha256': hashlib.sha256(a.encode()).hexdigest(),
              'independent_sha256': hashlib.sha256(b.encode()).hexdigest()}
    if a != b:
        for key in sorted(set(left) | set(right)):
            if canonical(left.get(key)) != canonical(right.get(key)):
                result['first_mismatch'] = {'key': key, 'primary': left.get(key),
                                            'independent': right.get(key)}
                break
    return result


def main():
    for name, expected in SOURCE_HASHES.items():
        if hashlib.sha256((HERE/name).read_bytes()).hexdigest() != expected:
            raise RuntimeError('Frozen source hash mismatch: '+name)
    import reference
    import blind_reference
    primary = attempt(reference.audit)
    independent = attempt(blind_reference.audit)
    independent_controls = attempt(blind_reference.controls)
    native_compare = {'accepted': False, 'status': 'UNAVAILABLE'}
    controls_compare = {'accepted': False, 'status': 'UNAVAILABLE'}
    if primary['accepted'] and independent['accepted']:
        native_compare = compare(primary['value'][0], independent['value'], 30)
    if primary['accepted'] and independent_controls['accepted']:
        controls_compare = compare(primary['value'][1], independent_controls['value'], 60)
    ok = all(x['accepted'] for x in
             (primary, independent, independent_controls, native_compare, controls_compare))
    payload = {
        'probe': 'P-H3-REFERENCE-CIRCULATION-1',
        'status': 'NON-CANONICAL candidate; L1 arithmetic dynamics only',
        'outcome': 'PASS' if ok else 'REJECTED_COMPONENT_OR_MISMATCH',
        'source_hashes': SOURCE_HASHES,
        'primary': primary, 'independent': independent,
        'independent_controls': independent_controls,
        'native_comparison': native_compare, 'control_comparison': controls_compare,
        'independence': 'separate same-session native code and new checks; external acceptance pending'}
    print(canonical(payload))
    print('P-H3-REFERENCE-CIRCULATION-1 EXACT AUDIT COMPLETE')


if __name__ == '__main__':
    main()
