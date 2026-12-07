"""Positive full-trace replica-sewing gate for data produced by run.py."""
import argparse
import json
import math
import os
from pathlib import Path
import resource
import signal
import sys
for name in ("OPENBLAS_NUM_THREADS","VECLIB_MAXIMUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[name]="1"
import numpy as np
from fixture import soft_reference
from run import PARAMS


def guard(*_):
    if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*(1 if sys.platform=="darwin" else 1024)>1_500_000_000:
        os._exit(137)


def logistic(x):
    return 1/(1+np.exp(-np.clip(x,-300,300)))


def bridge(la,lb):
    l=min(np.min(la),-np.max(lb))-10
    h=max(np.max(la),-np.min(lb))+10
    for _ in range(40):
        m=(h+l)/2
        if logistic(la-m).mean() > logistic(lb+m).mean(): l=m
        else:h=m
    delta=(h+l)/2
    f,b=logistic(la-delta),logistic(lb+delta)
    den=np.mean(f*(1-f))+np.mean(b*(1-b))
    return delta,float(f.mean()),f/den,-b/den


def split_rhat(values):
    c,n,k=values.shape
    a=values.reshape(c*2,n//2,k)
    w=np.var(a,axis=1,ddof=1).mean(axis=0)
    means=a.mean(axis=1)
    diff=(np.max(means,axis=0)-np.min(means,axis=0))
    nz=w>1e-20
    out=np.ones(k)
    out[nz]=np.sqrt((1-2/n)+np.var(means,axis=0,ddof=1)[nz]/w[nz])
    out[(~nz)&(diff>1e-10)]=1e20
    return float(max(out))


def infer(logs):
    nodes,chains,n,cols=logs.shape
    contributions=np.zeros((nodes,chains,n))
    dlist=[];overlap=[];err=[]
    for j in range(nodes-1):
        d,m,f,b=bridge(logs[j,:,:,0],logs[j+1,:,:,1])
        dlist.append(d);overlap.append(m)
        contributions[j]+=f
        contributions[j+1]+=b
        err.append(conservative_se(np.stack([f,b])))
    return dict(logP=float(sum(dlist)),SE=conservative_se(contributions),
                edges=dlist,edge_SE=err,min_overlap=float(min(overlap)))


def conservative_se(influence):
    # Joint score at a node retains the covariance of both incident bridges.
    # Node runs have distinct seeds. Grouping into long time blocks within
    # each seed guards against autocorrelation; complete start deviations
    # use the summed path to include between-start variability.
    nodes,c,n=influence.shape
    between=np.std(influence.mean(axis=2).sum(axis=0),ddof=1)/np.sqrt(c)
    errors=[between]
    for g in (4,8,16,32,64,128,256):
        if n%g or n//g<4: continue
        grouped=influence.reshape(nodes,c,n//g,g).mean(axis=3)
        var=np.var(grouped,axis=2,ddof=1)/(n//g)
        errors.append(np.sqrt(np.sum(var))/c)
    return float(max(errors))


def analyze(target,path):
    _,n,starts,_,blocks,width=PARAMS[target]
    draws=blocks*(width//4)
    logs=np.empty((n+1,starts,draws,2))
    max_rhat=1.0;min_moves=1000000000
    individual={}
    for j in range(n+1):
        sampled=np.stack([np.loadtxt(path/target/f"node-{j:02}-start-{c}.txt",skiprows=1)
                          for c in range(starts)])
        assert sampled.shape==(starts,draws,29) and np.isfinite(sampled).all()
        assert np.all(sampled[:,:,0] == np.repeat(np.arange(blocks),width//4))
        logs[j]=sampled[:,:,1:3]
        if target=="control": continue
        w=sampled[:,:,5:17]
        flux=sampled[:,:,17:29]
        squares=flux*flux
        cubic_norms=np.stack([squares[:,:,idx].sum(axis=2) for idx in (
            [0,1,3],[2,4,5],[6,7,9],[8,10,11])],axis=2)
        full_norm=cubic_norms.sum(axis=2,keepdims=True)
        groups=[sampled[:,:,1:5],w,w*w,flux,squares,cubic_norms,full_norm]
        rh=split_rhat(np.concatenate(groups,axis=2))
        max_rhat=max(max_rhat,rh)
        moves=None
        if j in (0,n//2,n):
            moves=int(np.min(np.count_nonzero(np.diff(w,axis=1),axis=1)))
            min_moves=min(min_moves,moves)
        individual[j]=dict(rhat=rh,min_moves=moves)
    pooled=infer(logs)
    half=[infer(logs[:,s::2]) for s in [0,1]] if target=="control" else [
        infer(logs[:,(0,1,2,5)]),infer(logs[:,(3,4,6,7)])]
    z=abs(half[0]['logP']-half[1]['logP'])/math.hypot(half[0]['SE'],half[1]['SE'])
    physical=all(q['logP']<=3*q['SE'] for q in [pooled,*half])
    accepted=(min(q["min_overlap"] for q in [pooled,*half])>=.08 and z<=3 and physical)
    out=dict(target=target,pooled=pooled,cohorts=half,agreement_z=z,physical=bool(physical))
    if target=="control":
        exact=[soft_reference(j,n) for j in range(n+1)]
        true=[math.log(float(a/b)) for a,b in zip(exact[1:],exact[:-1])]
        all_edges=all(abs(a-b)<=.012+5*e for a,b,e in zip(pooled['edges'],true,pooled['edge_SE']))
        total=abs(pooled['logP']-math.log(float(exact[-1])))<=.012+5*pooled['SE']
        accepted=accepted and all_edges and total
        out.update(all_edges=bool(all_edges),total=bool(total),exact_P=str(exact[-1]))
    else:
        accepted=accepted and max_rhat<=1.10 and min_moves>=8
        out.update(max_rhat=max_rhat,min_moves=min_moves,nodes=individual)
    lower=math.exp(pooled['logP']-3*pooled['SE'])
    out.update(accepted=bool(accepted),lower_P=lower,
               qualifies=bool(accepted and lower>.5),P=math.exp(pooled['logP']))
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument('target',choices=PARAMS);p.add_argument('data',type=Path)
    a=p.parse_args()
    signal.signal(signal.SIGALRM,guard);signal.setitimer(signal.ITIMER_REAL,.3,.3)
    print(json.dumps(analyze(a.target,a.data),indent=2,allow_nan=False))
