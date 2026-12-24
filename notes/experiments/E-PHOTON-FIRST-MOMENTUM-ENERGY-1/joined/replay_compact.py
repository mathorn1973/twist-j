"""Replay the published joined quartet from its four compact companions and block JSON files."""
import argparse,json
from pathlib import Path
from drive import STARTS
from compact import check
from path_replay import check as check_paths
from analysis import assess
p=argparse.ArgumentParser();p.add_argument('directory',type=Path);p.add_argument('T',type=int,choices=[8,16,32]);a=p.parse_args()
rows=[]
for name in STARTS:
    stem=a.directory/f'L8-T{a.T}-{name}'
    rowfile=stem.with_suffix('.json');r=json.loads(rowfile.read_text())
    check(stem.with_suffix('.npz'),rowfile)
    check_paths(stem.with_suffix('.paths.npz'),rowfile,8);rows.append(r)
got=assess(rows,a.T);expected=json.loads((a.directory/f'T{a.T}.json').read_text())
def clean(v):
    import math
    if isinstance(v,dict):return {k:clean(x) for k,x in v.items()}
    if isinstance(v,list):return [clean(x) for x in v]
    return None if isinstance(v,float) and not math.isfinite(v) else v
def same(actual, reference):
    import math
    if isinstance(reference, dict):
        return isinstance(actual, dict) and reference.keys() == actual.keys() and all(
            same(actual[k], reference[k]) for k in reference)
    if isinstance(reference, list):
        return isinstance(actual, list) and len(actual) == len(reference) and all(
            same(x, y) for x, y in zip(actual, reference))
    if isinstance(reference, float):
        return isinstance(actual, (float, int)) and math.isclose(
            actual, reference, rel_tol=2e-14, abs_tol=2e-15)
    return type(actual) == type(reference) and actual == reference

# libm and reduction order may change the last few bits of a derived real.
# Labels, counts, trajectory paths and the computed verdict are exact.
if not same(clean(got), expected):
    raise ValueError('Quartet replay changed')
print('PASS 4 independent full/half tail refits, discrete walker trajectories and full quartet mixing and spectral summary:',got['gate'])
