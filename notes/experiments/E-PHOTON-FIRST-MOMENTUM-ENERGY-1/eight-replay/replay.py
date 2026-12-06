"""Replay admitted finite-temperature estimates and all readiness gates from compact projections."""
import argparse
import csv
import gzip
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import shutil
import tempfile
import numpy as np

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def module(path,alias):
    spec=importlib.util.spec_from_file_location(alias,path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


def err(a):
    c,n=a.shape
    e=[a.mean(axis=1).std(ddof=1)/math.sqrt(c)]
    for w in (1,2,4,8,16,32,64,128,256,512,1024):
        if n%w or n//w<4:continue
        b=a.reshape(c,n//w,w).mean(axis=2)
        e.append(math.sqrt(b.var(axis=1,ddof=1).sum()/(n//w))/c)
    return max(e)


def close(x,y):
    return math.isclose(float(x),float(y),rel_tol=2e-9,abs_tol=3e-12)


def compare(a,b):
    for k,v in a.items():
        if not close(v,b[k]):raise ValueError((k,v,b[k]))


def cohort(a,K):
    f=a.mean();se=err(a);p=f/(1-f)/K;lo=max(0.,f-3*se)
    return dict(fraction=f,SE_fraction=se,P=p,logP=math.log(p),SE_logP=se/(f*(1-f)),lower_P=lo/(1-lo)/K)


def stats(path):
    with gzip.open(path,'rt',encoding='ascii') as f:
        r=csv.DictReader(f,delimiter='\t');return {z['gate']:(int(z['n']),[[int(z['selected_'+s]),float(z['mean_'+s]),float(z['var_'+s])] for s in ('a','b')]) for z in r}


def rhat(key,rows):
    n=rows[0][0];assert all(row[0]==n for row in rows)
    z=np.array([part for _,halves in rows for part in halves])
    if key.startswith('end-'):
        # Original diagnostic uses I_z*(O-mu)/p_z; the common factor cancels in Rhat.
        k,m,v=z.T;mu=np.dot(k,m)/k.sum()
        mean=k*(m-mu)/n
        v=(np.maximum(0,k-1)*v+k*(m-mu)**2-n*mean**2)/(n-1)
    else:
        assert np.all(z[:,0]==n)
        mean=z[:,1];v=z[:,2]
    within=v.mean();between=mean.var(ddof=1)
    return 1. if within==0 and between==0 else (1e20 if within<=0 else float(np.sqrt((n-1)/n+between/within)))


def replay(base,experiment,ensemble,out,primary=None):
    expected={f'start-{i}-{s}' for i in range(8) for s in ('endpoint.tsv.gz','gate-stats.tsv.gz','ledger.json')}|{'summary.json'}
    recorded={}
    for line in (base/'SHA256SUMS').read_text().splitlines():
        h,name=line.split('  ');recorded[name]=h
    assert set(recorded)==expected
    for name,h in recorded.items():assert sha(base/name)==h
    summary=json.loads((base/'summary.json').read_text());target=summary['target']
    if ensemble=='neutral':assert summary['ensemble']=='center-neutral'
    else:assert 'ensemble' not in summary
    allrows=[];diag=[];meta=[]
    for i in range(8):
        led=json.loads((base/f'start-{i}-ledger.json').read_text())
        assert (led['ensemble'],led['target'],led['start'])==(ensemble,target,i)
        for name,info in led['public'].items():assert sha(base/name)==info['sha256'] and (base/name).stat().st_size==info['bytes']
        for name,info in led['primary'].items():
            assert len(info['sha256'])==64 and info['bytes']>0
            if primary is not None:
                path=primary/target/f'start-{i}'/name
                assert sha(path)==info['sha256'] and path.stat().st_size==info['bytes']
        source=base/f'start-{i}-endpoint.tsv.gz'
        with gzip.open(source,'rt',encoding='ascii') as f:names=f.readline().split()
        a=np.loadtxt(source,skiprows=1,ndmin=2)
        assert a.shape[0]==led['endpoint_rows'] and np.isfinite(a).all() and np.array_equal(a[:,0],np.arange(0,led['last_epoch']+1,int(a[1,0])))
        allrows.append(a);diag.append(stats(base/f'start-{i}-gate-stats.tsv.gz'));meta.append(led)
    assert all(d.keys()==diag[0].keys() for d in diag)
    D=np.stack(allrows);col=lambda k:D[:,:,names.index(k)]
    flag=col('sewn').astype(bool)
    K=8 if ensemble=='full' and target=='control' else 1
    overall=cohort(flag,K);coh=[cohort(z,K) for z in (flag[:4],flag[4:])]
    compare(overall,summary['pooled'])
    for x,y in zip(coh,summary['cohorts']):compare(x,y)
    zscore=abs(coh[0]['logP']-coh[1]['logP'])/max(1e-100,math.hypot(coh[0]['SE_logP'],coh[1]['SE_logP']))
    physical=all(x['logP']<=3*x['SE_logP'] for x in [overall,*coh])
    assert close(zscore,summary['cohort_z']) and physical==summary['physical']
    rh={key:rhat(key,[d[key] for d in diag]) for key in diag[0]}
    rmax=max(rh.values())
    assert close(rmax,summary['rhat']['value']) and close(rh[summary['rhat']['key']],rmax)
    edge=min(min(k['exchange_counts'])/(k['last_epoch']//2+1) for k in meta)
    trips=[]
    for c in range(8):
        last={};changes={}
        for left,right in zip(col('walker0')[c],col('walker1')[c]):
            for side,walker in enumerate((left,right)):
                if walker in last and last[walker]!=side:changes[walker]=changes.get(walker,0)+1
                last[walker]=side
        trips.append(sum(n//2 for n in changes.values()))
    assert trips==summary['full_round_trips'] and list(col('trips')[:,-1].astype(int))==summary['half_trips']
    moves=10**20;tmoves=10**20;states=10**20;min_count=10**20;recomputed=0
    for bit in (0,1):
        sel=(flag==bit);frac=sel.mean();min_count=min(min_count,int(sel.sum(axis=1).min()))
        if target=='cube8':
            def check_number(key,a):
                nonlocal recomputed
                m=float(a[sel].mean());e=err(sel*(a-m)/frac)
                ref=summary['conditional'][str(bit)][key]
                if not close(m,ref[0]) or not close(e,ref[1]):raise ValueError(('conditional',bit,key,m,e,*ref))
                recomputed+=1
            for key in (s+str(d) for s in 'CXB' for d in range(5)):check_number(key,col(key))
            if ensemble=='neutral':
                y=math.exp(-2*math.asinh(math.sin(math.pi/8)))
                check_number('native_variance',col('C3')-2*y*col('C2')+y*y*col('C1'))
                for label in ('0.75','0.77870','0.80','0.85','0.90','0.95','1.00','log3','1.13','1.22','log4'):
                    h=1/3 if label=='log3' else .25 if label=='log4' else math.exp(-float(label))
                    check_number('G'+label,col('C3')-h*h*col('C1'))
                    for tag in ('0.85','0.90','0.95'):
                        a=float(tag);check_number('H'+label+'_'+tag,(col('C3')-2*a*h*col('C2')+(a*h)**2*col('C1'))/(1-a*a))
        for i in range(12):
            for c in range(8):moves=min(moves,np.count_nonzero(np.diff(col('plane'+str(i))[c,sel[c]])))
        if ensemble=='neutral':
            for i in range(3 if bit else 6):
                a=(col('twist'+str(i))+col('twist'+str(i+3)))%5 if bit else col('twist'+str(i))
                for c in range(8):
                    v=a[c,sel[c]];tmoves=min(tmoves,np.count_nonzero(np.diff(v)));states=min(states,len(np.unique(v)))
    assert close(edge,summary['min_edge_acceptance']) and moves==summary['min_conditional_plane_changes'] and min_count==summary['min_topology_count']
    if ensemble=='neutral':assert tmoves==summary['min_twist_changes'] and states==summary['min_distinct_twists']
    common=min(trips)>=4 and edge>=.15 and min_count>=64 and zscore<=3 and physical
    if target=='control':
        exact=1096172046975318968209/1174335082297197004864 if ensemble=='neutral' else 5898103087116029411881468593/49692904241349815043575439392
        accepted=common and abs(overall['logP']-math.log(exact))<=.015+5*overall['SE_logP']
    else:
        assert all(k['global_norm2_consistent'] and k['all_plane_and_coherent_Jensen_checked'] for k in meta)
        accepted=common and rmax<=1.10 and moves>=8 and overall['lower_P']<1 and (ensemble=='full' or (tmoves>=8 and states>=3))
    assert bool(accepted)==summary['accepted'] and bool(accepted and overall['lower_P']>.5)==summary['qualifies']
    res={'ensemble':ensemble,'gate':bool(accepted),'qualifies':summary['qualifies'],'replayed_rhats':len(rh),'max_rhat':rmax,
         'native_estimates_checked':recomputed,'full_round_trips':trips,'pooled':overall}
    if target=='cube8' and out:
        out.mkdir(exist_ok=True,parents=True)
        # Actual selected columns, exactly as printed by the sampler. There are no fabricated high lags.
        with tempfile.TemporaryDirectory() as tmp:
            raw=Path(tmp)
            for i in range(8):
                dst=raw/'cube8'/f'start-{i}';dst.mkdir(parents=True)
                with gzip.open(base/f'start-{i}-endpoint.tsv.gz','rb') as src,(dst/'endpoint.tsv').open('wb') as f:shutil.copyfileobj(src,f)
            if ensemble=='neutral':
                vb=module(experiment/'neutral-eight/vacuum_bounds.py','vb');v=vb.infer(summary)
            else:
                vb=module(experiment/'eight-purity/vacuum_bounds.py','vb');v=vb.spectra(summary,None)
            (out/'vacuum.json').write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
            filt=module(experiment/'eight-filters/edge_filters.py','filt')
            (out/'edge-filters.json').write_text(json.dumps(filt.run(ensemble,summary,raw),indent=2,allow_nan=False)+'\n')
            if ensemble=='neutral':
                ch=module(experiment/'center-transform/characters.py','chars')
                (out/'center-transform.json').write_text(json.dumps(ch.run(summary,raw),indent=2,allow_nan=False)+'\n')
    return res


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('ensemble',choices=('full','neutral'));p.add_argument('data',type=Path)
    p.add_argument('--experiment',type=Path,default=Path(__file__).resolve().parent.parent);p.add_argument('--out',type=Path);p.add_argument('--raw-check',type=Path)
    a=p.parse_args();print(json.dumps(replay(a.data,a.experiment,a.ensemble,a.out,a.raw_check),indent=2,allow_nan=False))
