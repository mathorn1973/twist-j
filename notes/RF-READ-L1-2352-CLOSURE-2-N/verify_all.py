#!/usr/bin/env python3
"""Reproduce the exact NON-CANONICAL evidence bundle without network access."""
from pathlib import Path
from hashlib import sha256
import argparse
import os
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parent
JOBS=(
 ('native/verify_prepared_receiver.py','native/prepared-results.json'),
 ('native/verify_reduced_return.py','native/reduced-results.json'),
 ('independent/independent_receiver.py','independent/independent-receiver-results.json'),
 ('independent/compare_receiver.py','independent/COMPARISON.json'),
 ('obstruction/verify_obstruction2.py','obstruction/RESULTS.json'),
 ('control/verify_control.py','control/RESULTS.json'),
 ('control/scan_receiver.py','control/RECEIVER-SCAN.json'),
 ('control/verify_initial_bit.py','control/INITIAL-BIT-RESULTS.json'),
 ('control/verify_initial_bit_return.py','control/INITIAL-BIT-RETURN-RESULTS.json'),
)


def manifest():
    expected={}
    for line in (ROOT/'SHA256SUMS').read_text().splitlines():
        digest,name=line.split('  ',1)
        path=ROOT/name
        assert path.is_file() and not path.is_symlink(),name
        assert sha256(path.read_bytes()).hexdigest()==digest,name
        expected[name]=digest
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
            if p.is_file() and p.name!='SHA256SUMS' and '__pycache__' not in p.parts}
    # Nested manifests are themselves covered; only this aggregate is omitted.
    actual.update(p.relative_to(ROOT).as_posix() for p in ROOT.rglob('SHA256SUMS') if p!=ROOT/'SHA256SUMS')
    assert set(expected)==actual,{'missing':sorted(actual-set(expected)),'extra':sorted(set(expected)-actual)}
    return len(expected)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--search',action='store_true',help='also rerun both bounded, negative extension searches')
    args=ap.parse_args()
    count=manifest()
    print('MANIFEST PASS',count,flush=True)
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'}
    for script,result in JOBS:
        run=subprocess.run([sys.executable,'-B',str(ROOT/script)],cwd=ROOT,
                           stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=env)
        assert run.returncode==0,(script,'exit',run.returncode,run.stderr.decode(errors='replace'))
        assert run.stderr==b'',(script,'nonempty stderr',run.stderr.decode(errors='replace'))
        expected=(ROOT/result).read_bytes()
        assert run.stdout==expected,(script,'output mismatch',sha256(run.stdout).hexdigest(),sha256(expected).hexdigest())
        print('REPLAY PASS',script,sha256(run.stdout).hexdigest(),flush=True)
    if args.search:
        with tempfile.TemporaryDirectory(prefix='rf-read-search-') as name:
            work=Path(name)
            for fn in ('source_core.py','search_vertical.py','search_active_receiver.py'):
                shutil.copyfile(ROOT/'search'/fn,work/fn)
            for command,result in [
                (['search_vertical.py','--horizon','420','--alphabet','all'],'vertical-search-all.json'),
                (['search_active_receiver.py'],'active-receiver-search.json')]:
                run=subprocess.run([sys.executable,'-B',*command],cwd=work,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=env)
                assert run.returncode==0 and run.stderr==b'',(command,run.returncode,run.stderr.decode(errors='replace'))
                assert (work/result).read_bytes()==(ROOT/'search'/result).read_bytes(),result
                print('SEARCH PASS',result,sha256((work/result).read_bytes()).hexdigest(),flush=True)
    assert manifest()==count
    print('ALL PASS',len(JOBS),'exact replays; RF-READ-L1 remains OPEN',flush=True)


if __name__=='__main__': main()
