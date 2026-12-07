"""Build and run the fixed expanding cubic orbit survey, retaining every attempted group."""
import argparse
import csv
import hashlib
import math
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from analyze import PLANES, STARTS, bound, load_chains, rhat, trial_vector

HERE = Path(__file__).resolve().parent
PIN = '21d1906d26c3d390e7bf4805d623174781d52cd6094a1a33c8d3fb627a476024'
OLD = 'int L=positive(argv[1],2,4),T=positive(argv[2],4,128);'
NEW = 'int L=positive(argv[1],2,12),T=positive(argv[2],4,32);'
GROUPS = ((6,12),(6,24),(8,16),(8,32),(10,20),(12,24))
FIELDS = 'L T gate worst max_Rhat min_changes min_zero_blocks min_escape_wound E_central E_adverse frac1.5 frac2 held_A held_B cold hot wound01 wound03 failures'.split()


def build(binary, cxx, flags):
    source = (HERE / 'orbit.cpp').read_bytes()
    if hashlib.sha256(source).hexdigest() != PIN or source.decode().count(OLD) != 1:
        raise ValueError('Only the pinned L=4 source can be extended')
    with tempfile.TemporaryDirectory() as tmp:
        extended = Path(tmp) / 'growing_orbit.cpp'
        extended.write_text(source.decode().replace(OLD, NEW))
        subprocess.run([cxx, '-O3', '-std=c++17', str(extended), '-I'+str(HERE), *flags,
                        '-lgmpxx', '-lgmp', '-o', str(binary)], check=True)


def load_result(root, length, time):
    c=load_chains(root,length,time)
    if not all(np.all(np.isfinite(v)) for v in c.values()):
        raise ValueError('Nonfinite measurement')
    keys=['plaquette',*(f'poly{i}' for i in range(4)),
          *(k+p for k in ('wind','flux','global','global_sq') for p in PLANES),
          'global_norm2',*(f'{s}{i}' for s in ('C','X','B') for i in range(5))]
    if not np.allclose(c['global_norm2'],sum(c['global_sq'+p] for p in PLANES),rtol=1e-13,atol=1e-13):
        raise ValueError('Squared global flux sum mismatch')
    for p in PLANES:
        if np.any(c['global_sq'+p]+1e-12<c['global'+p]**2) or np.any(c['wind'+p]+1e-12<c['global_sq'+p]):
            raise ValueError('Mean-square flux Jensen mismatch')
    rh={k:rhat(c[k]) for k in keys}
    fail=[k for k,x in rh.items() if not x<=1.10]
    moves=min(int(c['moves'+p].sum(axis=1).min()) for p in PLANES)
    if moves<8:
        fail.append('plane-mobility')
    # A started +1 coherent flux must demonstrably relax as an ordered block
    # record. Each chain must have two low-amplitude blocks in both seeded planes.
    low={p:(c['global_sq'+p]<.25).sum(axis=1) for p in ('01','03')}
    low_blocks=min(int(x.min()) for x in low.values())
    seed_exits=min(int(low['01'][2]),int(low['03'][3]))
    if low_blocks<2:
        fail.append('coherent-sector')
    held=[]
    for train,test in (([0,2],[1,3]),([1,3],[0,2])):
        v=trial_vector(c,train)
        held.append(math.nan if v is None else bound({k:x[test] for k,x in c.items()},length,time,v)[1])
    singles=[bound({k:x[[i]] for k,x in c.items()},length,time)[0] for i in range(4)]
    return [length,time,'STOP_MIXING' if fail else 'PASS',max(rh,key=rh.get),max(rh.values()),moves,
            low_blocks,seed_exits,*bound(c,length,time),*held,*singles,','.join(fail) or '-']


def run_group(binary, root, length, time):
    for i,start in enumerate(STARTS):
        final=root / f'L{length}-T{time}-{start}.tsv'
        if final.exists():
            raise FileExistsError(final)
        seed=4705120001+50021*length+2099*time+31*i
        pending=final.with_suffix('.part')
        with pending.open('x') as out:
            subprocess.run([str(binary),str(length),str(time),start,str(seed),'4096','64','256','2'],stdout=out,check=True)
        with pending.open() as stream:
            if [int(r['block']) for r in csv.DictReader(stream,delimiter='\t')]!=list(range(64)):
                raise ValueError('Incomplete blocks')
        os.rename(pending,final)
        print(final.name,flush=True,file=sys.stderr)


def replay(root, binary=None):
    out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
    out.writerow(FIELDS)
    qualified={}
    for length,time in GROUPS:
        if length in (10,12) and not qualified[length-2]:
            out.writerow([length,time,'NOT_STARTED_PREDECESSOR']);qualified[length]=False;continue
        if binary:
            run_group(binary,root,length,time)
        row=load_result(root,length,time);out.writerow(row);sys.stdout.flush()
        if time==2*length:
            qualified[length]=row[2]=='PASS'


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    sub=ap.add_subparsers(dest='cmd',required=True)
    b=sub.add_parser('build')
    b.add_argument('binary',type=Path);b.add_argument('--cxx',default='c++')
    b.add_argument('flags',nargs=argparse.REMAINDER)
    for name in ('run','analyze'):
        p=sub.add_parser(name);p.add_argument('root',type=Path)
        if name=='run':
            p.add_argument('binary',type=Path)
    args=ap.parse_args()
    if args.cmd=='build':
        flags=args.flags
        if flags[:1]==['--']:
            flags=flags[1:]
        build(args.binary,args.cxx,flags)
    elif args.cmd=='run':
        args.root.mkdir(parents=True,exist_ok=True)
        replay(args.root,args.binary.resolve())
    else:
        replay(args.root)
