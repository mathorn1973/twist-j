"""Reconstruct the flux mixture and adjudicate the prespecified window diagnostics."""
import argparse
import csv
import gzip
import hashlib
import json
import math
import os
from pathlib import Path
import sys

for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[name]='1'
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from analyze import PLANES, STARTS, bound, error, rhat

SP=(0,1,3)
TM=(2,4,5)

def quantized_log(q,center,stiffness):
    val=-np.minimum(stiffness*(np.minimum(q,2.)-center)**2,900.)
    whole=np.floor(val)
    return (whole*np.log(2.)+np.log(np.floor(1024*np.exp2(val-whole)+.5)/1024.))

def bennett(a,b):
    # Each sample set contains equally many draws from the corresponding rung.
    def sigmoid(x):
        return 1/(1+np.exp(np.clip(-x,-700,700)))
    lo=min(a.min(),b.min())-30
    hi=max(a.max(),b.max())+30
    for _ in range(60):
        m=(lo+hi)/2
        if sigmoid(a-m).mean()>sigmoid(m-b).mean(): lo=m
        else: hi=m
    v=(lo+hi)/2
    return float(v),float(sigmoid(a-v).mean())

def analyze_chain(path,t,*,blocks=64,batch=64,perunit=18,count=20,stiffness=640):
    with gzip.open(path,'rt') as fh:
        fields=fh.readline().strip().split('\t')
        raw=np.loadtxt(fh,ndmin=2)
    nr=1+count*(1 if t==8 else 2)
    if raw.shape!=(blocks*batch*nr,len(fields)) or not np.isfinite(raw).all():
        raise ValueError('Incomplete or nonfinite data')
    x=raw.reshape(blocks,batch,nr,-1)
    col=lambda key:x[:,:,:,fields.index(key)]
    if not (np.all(col('block')==np.arange(blocks)[:,None,None]) and
            np.all(col('sample')==np.arange(batch)[None,:,None]) and
            np.all(col('rung')==np.arange(nr)[None,None,:])):
        raise ValueError('Unexpected row ordering')
    g=np.stack([col('g'+p)/(8*8 if p.endswith('3') else 8*t) for p in PLANES],axis=-1)
    aligned=np.stack([col('align'+p) for p in PLANES],axis=-1)
    classes=[np.abs(g[:,:,:,list(ids)]).max(axis=-1) for ids in (SP,TM)]
    walkers=col('walker').astype(int).reshape(-1,nr)
    if not np.all(np.sort(walkers,axis=1)==np.arange(nr)):
        raise ValueError('Walker identities are not a permutation')
    trip_counts=[];signed_coverage=[];returned=[]
    for k,ids in enumerate((SP,TM)):
        part=g[:,:,:,list(ids)].reshape(-1,nr,3)
        signs=aligned[:,:,:,list(ids)].reshape(-1,nr,3)
        ns=np.abs(part);q=ns.max(axis=-1)
        hi=(ns>=.75)&(signs>=.60)&(ns==q[:,:,None])
        low=q<=.25
        cov=[(bool((hi[:,:,j]&(part[:,:,j]>0)).any()),bool((hi[:,:,j]&(part[:,:,j]<0)).any())) for j in range(3)]
        stage=np.zeros(nr,dtype=int)
        stage0=np.zeros(nr,dtype=int)
        trips=anchored=0
        for pos in range(len(walkers)):
            idx=walkers[pos];at_low=idx[low[pos]];at_high=idx[hi[pos].any(axis=1)]
            trips+=int(np.count_nonzero(stage[at_low]==2))
            stage[at_low]=1
            stage[at_high]=np.where(stage[at_high]==1,2,stage[at_high])
            # Physical-rung low -> any properly aligned high -> physical-rung low.
            w=idx[0]
            if low[pos,0]:anchored+=int(stage0[w]==2);stage0[w]=1
            stage0[at_high]=np.where(stage0[at_high]==1,2,stage0[at_high])
        trip_counts.append(trips);signed_coverage.append(cov);returned.append(anchored)
    swaps=col('swap')[:,-1,1:].sum(axis=0);attempts=col('tries')[:,-1,1:].sum(axis=0)
    if (attempts<=0).any() or (swaps>attempts).any():raise ValueError('Invalid exchanges')
    qs=np.rint(classes[0]*8*t).astype(int)
    qt=np.rint(classes[1]*64).astype(int)
    pairs,idx=np.unique(np.stack([qs.ravel(),qt.ravel()],axis=1),axis=0,return_inverse=True)
    idx=idx.reshape(qs.shape)
    logbias=np.zeros((len(pairs),nr))
    logz=np.zeros(nr);overlaps=[]
    for j in range(1,nr):
        n=(j-1)%count+1;parent=0 if n==1 else j-1
        q=np.maximum(pairs[:,0],pairs[:,1])/64 if t==8 else pairs[:,0]/(8*t) if j<=count else pairs[:,1]/64
        logbias[:,j]=quantized_log(q,n/perunit,stiffness)
        d=logbias[:,j]-logbias[:,parent]
        delta,ov=bennett(d[idx[:,:,parent]].ravel(),d[idx[:,:,j]].ravel())
        logz[j]=logz[parent]+delta;overlaps.append(ov)
    logmixture=(logbias-logz[None,:])
    maximum=logmixture.max(axis=1)
    w=(np.exp(-maximum)/np.exp(logmixture-maximum[:,None]).sum(axis=1))[idx]
    if not np.isfinite(w).all() or np.any(w<=0):raise ValueError('Nonpositive mixture weights')
    direct={}; strata={};native_min_moves=10**9
    def record(key,v):
        direct[key]=v[:,:,0].mean(axis=1)
        strata[key]=(w*v).sum(axis=(1,2))/w.sum(axis=(1,2))
    record('plaquette',col('plaq'))
    for j in range(4):record('poly'+str(j),col('poly'+str(j)))
    for j,p in enumerate(PLANES):
        record('wind'+p,col('w'+p));record('flux'+p,col('f'+p));record('global'+p,g[:,:,:,j]);record('global_sq'+p,g[:,:,:,j]**2)
        native_min_moves=min(native_min_moves,int(np.count_nonzero(np.diff(col('f'+p)[:,:,0].ravel()))))
    record('global_norm2',(g*g).sum(axis=-1))
    for c in 'CXB':
        for j in range(5):record(c+str(j),col(c+str(j)))
    # Normalize each chain's full estimate as a ratio of totals. Per-block estimates are
    # kept with their weights for identical pooled-moment central values and blocking.
    bw=w.sum(axis=(1,2));ratio=bw/bw.mean()
    for k in strata:strata[k]=(strata[k]-np.average(strata[k],weights=bw))*ratio+np.average(strata[k],weights=bw)
    class_p=[float(w[q>=.75].sum()/w.sum()) for q in classes]
    class_low=[float(w[q<=.25].sum()/w.sum()) for q in classes]
    core=lambda d:{k:list(map(float,v)) for k,v in d.items()}
    row=dict(time=t,rate_min=float(np.min(swaps/attempts)),accept_min=int(swaps.min()),overlap_min=float(min(overlaps)),
             trips=trip_counts,anchored=returned,signed=signed_coverage,fixed_moves_min=native_min_moves,
             tail=class_p,low=class_low,ess=float(w.sum()**2/(w.size*np.sum(w*w))),logZ=list(map(float,logz)),
             direct=core(direct),stratified=core(strata))
    return row

def assess(rows,t):
    failures=[]
    native={k:np.array([s['direct'][k] for s in rows]) for k in rows[0]['direct']}
    strat={k:np.array([s['stratified'][k] for s in rows]) for k in rows[0]['stratified']}
    rh={k:float(rhat(v)) for k,v in native.items()}
    fails=[k for k,v in rh.items() if not v<=1.10]
    for i,r in enumerate(rows):
        conditions={'exchange':r['rate_min']>=.05 and r['accept_min']>=16,
                    'walker-crossings':min(r['trips'])>=4,
                    'dominant-magnetic':sum(any(x) for x in r['signed'][0])>=2,
                    'fixed-plane':r['fixed_moves_min']>=8,'importance-ESS':r['ess']>=.02}
        failures.extend(f'{i}/{k}' for k,v in conditions.items() if not v)
    for j in range(3):
        for a in range(2):
            if not any(r['signed'][0][j][a] for r in rows):failures.append(f'magnetic-sign-{j}-{a}')
    tails=np.array([s['tail'][0] for s in rows]);spread=math.inf
    if np.all(tails>0):
        spread=math.exp(np.abs(np.log(tails)-np.log(tails).mean()).max())
    if spread>3:failures.append('sector-probability-spread')
    for k in ('C0','C1','C2','C3','C4'):
        d=native[k]-strat[k]
        if abs(d.mean())>.0005+4*error(d):failures.append('moment-'+k)
    failures.extend('rhat-'+k for k in fails)
    return dict(time=t,gate='STOP_MIXING' if failures else 'PASS',failures=failures,worst_rhat=max(rh,key=rh.get),max_rhat=max(rh.values()),
                spatial_high= tails.tolist(),max_factor=spread,thermal_diagnostic_direct=list(bound(native,8,t)),
                thermal_diagnostic_stratified=list(bound(strat,8,t)))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('output',type=Path);p.add_argument('time',type=int,choices=[8,16]);a=p.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    results=[]
    for name in STARTS:
        raw=a.input/f'L8-T{a.time}-{name}.tsv.gz';out=a.output/f'L8-T{a.time}-{name}.json'
        if raw.is_file():
            r=analyze_chain(raw,a.time)
            digest=hashlib.sha256()
            with raw.open('rb') as source:
                for part in iter(lambda:source.read(1024*1024),b''):digest.update(part)
            r['compressed_sha256']=digest.hexdigest();out.write_text(json.dumps(r,separators=(',',':'))+'\n')
        elif out.is_file():r=json.loads(out.read_text())
        else:continue
        results.append(r)
    if len(results)==4:print(json.dumps(assess(results,a.time),indent=2))
