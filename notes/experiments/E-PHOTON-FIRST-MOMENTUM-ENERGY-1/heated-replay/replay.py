"""Recover the exact original streams, evaluate the frozen gates and compare all fields."""
import argparse
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
from archive import digest,unpack


def compare(a,b,path='result'):
    if isinstance(a,(dict,list)):
        if type(a)!=type(b) or (set(a)!=set(b) if isinstance(a,dict) else len(a)!=len(b)):
            raise ValueError(f'Keys or length changed at {path}')
        for key in (a if isinstance(a,dict) else range(len(a))):
            compare(a[key],b[key],f'{path}.{key}')
    elif isinstance(a,float) and isinstance(b,(float,int)):
        if not math.isclose(a,b,rel_tol=3e-10,abs_tol=2e-12):
            raise ValueError(f'Numerical mismatch at {path}')
    elif type(a)!=type(b) or a!=b:
        raise ValueError(f'Decision mismatch at {path}')


def replay(package,experiment,out):
    ledger=json.loads((package/'ledger.json').read_text());target=ledger['target']
    if (ledger['format']!=1 or ledger['source_commit']!='a5b1527fafce1fcf2393eae3952a52757893e721'
        or ledger.get('refinement_commit')!='834d7b2f711c4d1197aeaeff085a099fd2313f25'
        or set(ledger['streams'])!={f'start-{i}' for i in range(8)} or target not in ('control','cube8')):
        raise ValueError('Invalid archive descriptor')
    if digest(package/'summary.json')!=ledger['summary_sha256']:raise ValueError('Native summary hash mismatch')
    expected=json.loads((package/'summary.json').read_text())
    model=experiment/'heated-eight'
    with tempfile.TemporaryDirectory() as tmp:
        raw=Path(tmp)
        for start,record in sorted(ledger['streams'].items()):
            unpack(package/(start+'.xz'),record,raw/target/start)
        def run(*args):
            return json.loads(subprocess.check_output([sys.executable,*args],text=True))
        result=run(model/'analysis.py',target,raw)
        compare(result,expected)
        print(f"{target}: restored all 24 raw files byte for byte, matched {len(result.get('rhat_fields',{}))} Rhat fields, accepted={result['accepted']}, qualifies={result['qualifies']}")
        if out is not None:
            out.mkdir(parents=True,exist_ok=True)
            def save(name,d):
                (out/(name+'.json')).write_text(json.dumps(d,sort_keys=True,indent=2,allow_nan=False)+'\n')
            save('summary',result)
            if target=='cube8':
                s=out/'summary.json'
                save('vacuum',run(model/'vacuum_bounds.py',s))
                lib=experiment/'eight-filters'/'edge_filters.py'
                save('line-weights',run(model/'line_weights.py',s,raw,lib))
                save('refinement',run(experiment/'heated-refine'/'refine.py',s,raw,lib))


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('package',type=Path)
    p.add_argument('experiment',type=Path);p.add_argument('--out',type=Path)
    a=p.parse_args();replay(a.package,a.experiment,a.out)
