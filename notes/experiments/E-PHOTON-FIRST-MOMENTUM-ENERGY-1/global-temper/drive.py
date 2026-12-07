"""Execute and analyze frozen 8³ full-coupling ladders. One compute process only."""
import argparse
import csv
import json
import math
import os
from pathlib import Path
import subprocess
import sys
import numpy as np

# Installed as a subdirectory of E-PHOTON-FIRST-MOMENTUM-ENERGY-1.
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from analyze import BLOCKS, PLANES, STARTS, bound, load_chains, rhat

INTERVALS={8:24,16:32,32:48}
WARM=4096
BATCH=128
STRIDE=2
TOP=40
PARTS=8

def report(root,T):
    c=load_chains(root,8,T)
    if not all(np.all(np.isfinite(x)) for x in c.values()):
        raise ValueError("nonfinite input")
    if not np.allclose(c['global_norm2'],sum(c['global_sq'+p] for p in PLANES),rtol=1e-13,atol=1e-13):
        raise ValueError("inconsistent norm")
    for p in PLANES:
        if np.any(c['global_sq'+p]+1e-12<c['global'+p]**2) or np.any(c['wind'+p]+1e-12<c['global_sq'+p]):
            raise ValueError("winding Jensen identities")
    if np.any(c['spatial_low']+c['spatial_high']>BATCH):
        raise ValueError("inconsistent spatial endpoints")
    keys=['plaquette',*(f'poly{i}' for i in range(4)),'global_norm2','hot_plaquette','hot_occup2',
          *(k+p for k in ('wind','flux','global','global_sq') for p in PLANES),
          *(f'{s}{d}' for s in ('C','X','B') for d in range(5))]
    rh={key:float(rhat(c[key])) for key in keys}
    fail=[k for k,v in rh.items() if not np.isfinite(v) or v>1.10]
    totals=lambda k:np.rint(c[k].sum(axis=1)).astype(int)
    def gate(k,val,minimum):
        if np.any(np.asarray(val)<minimum):fail.append(k)
    moves=min(int(totals('moves'+p).min()) for p in PLANES)
    gate('fixed-plane',moves,8)
    low_blocks=min(int((c['global_sq'+p]<.25).sum(axis=1).min()) for p in ('01','03'))
    gate('seeded-plane-release',low_blocks,2)
    m=INTERVALS[T]
    rates=[totals('swap'+str(j))/totals('try'+str(j)) for j in range(m)]
    min_swap=float(np.min(rates))
    gate('swap-fraction',min_swap,.05)
    gate('swap-count',min(int(totals('swap'+str(j)).min()) for j in range(m)),16)
    for k,v in [('roundtrips',4),('trips_changed',1),('enter_zero',4),('exit_zero',4),
                ('spatial_low',8),('spatial_high',8),('spatial_up',2),('spatial_down',2)]:
        gate(k,totals(k),v)
    strong=totals('spatial_trip_up')+totals('spatial_trip_down')
    gate('spatial-walker-changed',strong,1)
    gate('spatial-walker-direction-up',totals('spatial_trip_up').sum(),1)
    gate('spatial-walker-direction-down',totals('spatial_trip_down').sum(),1)
    if np.any(c['labels_returned'][:,-1]<1):fail.append('distinct-returned-label')
    motion={k:totals(k).tolist() for k in ('roundtrips','trips_changed','trips_zero_to_nonzero',
        'trips_nonzero_to_zero','enter_zero','exit_zero','spatial_low','spatial_high','spatial_up','spatial_down',
        'spatial_trip_up','spatial_trip_down')}
    energy=bound(c,8,T)
    vals=[float(x) if math.isfinite(x) else None for x in energy]
    return dict(L=8,T=T,status='STOP_MIXING' if fail else 'PASS',failed=fail,
                Rhat=rh,min_fixed_moves=moves,min_low_blocks=low_blocks,min_edge_swap=min_swap,
                returned_labels=c['labels_returned'][:,-1].astype(int).tolist(),transport=motion,
                # Only passing groups can be interpreted as thermal measurements.
                native_thermal=dict(central_edge=vals[0],adverse_edge=vals[1],
                                    fraction_v1_5=vals[2],fraction_v2=vals[3]))

def run(args):
    t=args.T;i=args.index
    if t==32 and report(args.root,16)['status']!='PASS':
        raise ValueError('T32 requires a qualifying T16')
    args.root.mkdir(exist_ok=True,parents=True)
    dest=args.root/f'L8-T{t}-{STARTS[i]}.tsv'
    partial=dest.with_suffix('.partial')
    if dest.exists():raise FileExistsError(dest)
    seed=3081206701+35771*t+199*i
    cmd=[args.binary.resolve(),8,t,STARTS[i],seed,WARM,BLOCKS,BATCH,STRIDE,INTERVALS[t],TOP,PARTS]
    with partial.open('x') as f:
        subprocess.run(list(map(str,cmd)),stdout=f,check=True)
    with partial.open() as f:
        blocks=[int(r['block']) for r in csv.DictReader(f,delimiter='\t')]
    if blocks!=list(range(BLOCKS)):raise ValueError('incomplete blocks')
    os.rename(partial,dest)
    print(dest,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='action',required=True)
    for cmd in ('run','analyze'):
        s=sub.add_parser(cmd);s.add_argument('root',type=Path);s.add_argument('T',type=int,choices=INTERVALS)
        if cmd=='run':
            s.add_argument('index',type=int,choices=range(4))
            s.add_argument('binary',type=Path)
    a=p.parse_args()
    if a.action=='run':run(a)
    else:print(json.dumps(report(a.root,a.T),indent=2,allow_nan=False))
