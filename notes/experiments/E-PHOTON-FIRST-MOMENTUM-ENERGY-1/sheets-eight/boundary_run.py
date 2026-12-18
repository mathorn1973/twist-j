"""Sample or replay the fixed orientation-labelled aperture replica ladder."""
import argparse
import csv
import json
import math
import os
from pathlib import Path
import subprocess
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from analyze import BLOCKS, PLANES, STARTS, bound, load_chains, rhat

INTERVALS = {8: 24}
PARTS = 8
WARM = 8192
BATCH = 2048


def report(root, t):
    c = load_chains(root, 8, t)
    if not all(np.all(np.isfinite(x)) for x in c.values()):
        raise ValueError('Nonfinite measurement')
    for d in range(t // 2 + 1):
        if not np.allclose(c[f'C{d}'], sum(c[f'pol{k}_{d}'] for k in range(6))/6, atol=2e-13, rtol=2e-13):
            raise ValueError('Polarization sum disagrees with native sine')
    if not np.allclose(c['global_norm2'], sum(c['global_sq'+p] for p in PLANES), atol=2e-13, rtol=2e-13):
        raise ValueError('Coherent norm disagrees')
    for p in PLANES:
        if np.any(c['global_sq'+p]+1e-12 < c['global'+p]**2) or np.any(c['wind'+p]+1e-12 < c['global_sq'+p]):
            raise ValueError('Flux variance identity failed')
    keys = ['plaquette', *(f'poly{i}' for i in range(4)), 'global_norm2',
            *(k+p for k in ('wind', 'flux', 'global', 'global_sq') for p in PLANES),
            *(f'{k}{d}' for k in 'CXB' for d in range(5))]
    ranks = {k: rhat(c[k]) for k in keys}
    fail = [k for k in ranks if not ranks[k] <= 1.10]
    pol_ranks = {k: rhat(v) for k, v in c.items() if k.startswith('pol') and '_' in k}
    totals = lambda k: c[k].sum(axis=1).astype(int)
    low = min(int((c['global_sq'+p] < .25).sum(axis=1).min()) for p in ('01','03'))
    moves = min(int(totals('moves'+p).min()) for p in PLANES)
    swaps = min(float(totals('swap'+str(j)).min()/(PARTS/2*BATCH*BLOCKS)) for j in range(INTERVALS[t]))
    if low < 2: fail.append('seeded-sector')
    if moves < 8: fail.append('fixed-plane-changes')
    if swaps < .05: fail.append('bridge')
    motion = {k:totals(k).tolist() for k in ('roundtrips','changed','return_spatial_up','return_spatial_down','radial_up','radial_down','spatial_up','spatial_down','spatial_samples','nonzero_samples','strong_high_samples','strong_low_samples','strong_high_segments','strong_low_segments','strong_up','strong_down','strong_tour_up','strong_tour_down')}
    for k,minimum in [('roundtrips',20),('strong_low_samples',8)]:
        if min(motion[k]) < minimum: fail.append(k)
    if min(totals('open_core_high'))<16:fail.append('open-bulk-flux')
    if np.any(c['labels'][:,-1]<2):fail.append('returned-identities')
    upward=np.array(motion['strong_tour_up']);downward=np.array(motion['strong_tour_down'])
    bidir=c['walker_labels_bidir'][:,-1].astype(int);tour_bidir=c['tour_labels_bidir'][:,-1].astype(int)
    rare_fail=[]
    if np.count_nonzero(upward)<2:rare_fail.append('strong-physical-entry-independent-starts')
    if np.count_nonzero(downward)<2:rare_fail.append('strong-physical-exit-independent-starts')
    if not bidir.any():rare_fail.append('same-physical-walker-both-directions')
    if not upward.any() or not downward.any():rare_fail.append('physical-full-tour-both-directions')
    if np.count_nonzero(totals('strong_high_segments'))<2: rare_fail.append('strong-physical-exposure-independent-starts')
    for i,start in enumerate(STARTS):
        log=root/f'L8-T{t}-{start}-journeys.tsv'
        with log.open() as stream:events=[{k:int(v) for k,v in row.items()} for row in csv.DictReader(stream,delimiter='\t')]
        seen_up=set();seen_down=set();counts=[0,0];last=-1
        for e in events:
            segment,walker,frm,to=(e[k] for k in ('segment','walker','departure','return'))
            if not (WARM*PARTS<=segment<(WARM+BLOCKS*BATCH)*PARTS and segment>last and 0<=walker<=INTERVALS[t] and {frm,to}=={0,1}):
                raise ValueError('Invalid physical journey witness')
            last=segment;counts[frm]+=1;(seen_up if frm==0 else seen_down).add(walker)
        if counts!=[int(upward[i]),int(downward[i])] or len(seen_up&seen_down)!=tour_bidir[i]:
            raise ValueError('Physical journey identity disagrees with block evidence')
    ok=not fail and not rare_fail
    result=dict(L=8,T=t,decision='PASS' if ok else 'STOP_MIXING',bulk_gate='PASS' if not fail else 'FAIL',
                strong_sector_gate='PASS' if not rare_fail else 'UNRESOLVED',bulk_failures=fail,strong_sector_failures=rare_fail,
                rank_rhat=ranks,polarization_rhat=pol_ranks,local_flux_changes=moves,seeded_zero_blocks=low,
                min_exchange_acceptance=swaps,transport=motion,walker_bidir=bidir.tolist(),full_tour_bidir=tour_bidir.tolist(),
                strong_high_sweep_fraction=(totals('strong_high_samples')/(BLOCKS*BATCH)).tolist(),
                strong_high_segment_fraction=(totals('strong_high_segments')/(PARTS*BLOCKS*BATCH)).tolist())
    if ok:
        result['native_periodic_trace']=[float(x) if math.isfinite(x) else None for x in bound(c,8,t)]
    return result


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=['run','analyze']);p.add_argument('root',type=Path)
    p.add_argument('T',choices=tuple(INTERVALS),type=int);p.add_argument('--binary',type=Path);p.add_argument('--index',type=int,choices=range(4));a=p.parse_args()
    if a.mode=='analyze': print(json.dumps(report(a.root,a.T),indent=2,allow_nan=False)); return
    if a.binary is None or a.index is None: p.error('run needs --binary and --index')
    start=STARTS[a.index];a.root.mkdir(parents=True,exist_ok=True)
    path=a.root/f'L8-T{a.T}-{start}.tsv';partial=path.with_suffix('.part')
    if path.exists():raise FileExistsError(path)
    seed=5723104311+2659*a.T+19997*a.index
    args=[a.binary.resolve(),8,a.T,INTERVALS[a.T],PARTS,start,seed,WARM,BLOCKS,BATCH,28]
    witnesses=a.root/f'L8-T{a.T}-{start}-journeys.tsv';wip=witnesses.with_suffix('.part')
    if witnesses.exists():raise FileExistsError(witnesses)
    with partial.open('x') as out,wip.open('x') as log:
        log.write('segment\twalker\tdeparture\treturn\n');log.flush()
        subprocess.run(list(map(str,args)),stdout=out,stderr=log,check=True)
    with partial.open() as f:
        if [int(r['block']) for r in csv.DictReader(f,delimiter='\t')] != list(range(BLOCKS)):raise ValueError('Partial chain')
    os.rename(wip,witnesses);os.rename(partial,path)


if __name__=='__main__':main()
