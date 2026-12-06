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
if clean(got)!=expected:raise ValueError('quartet replay changed')
print('PASS 4 independent full/half tail refits, discrete walker trajectories and full quartet mixing and spectral summary:',got['gate'])
