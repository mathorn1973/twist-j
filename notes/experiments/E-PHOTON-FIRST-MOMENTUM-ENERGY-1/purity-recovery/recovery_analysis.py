"""Retain time and between-node covariance of the physical replica exchange."""
import argparse
import json
import math
import signal
import sys
from pathlib import Path
from recovery_run import PARAMS
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"purity"))
from analysis import guard, logistic, bridge, split_rhat, np
from fixture import soft_reference


def uncertainty(scores):
    # Every independently generated ladder contributes one full-path series.
    # Opposite contributions at adjacent nodes are aligned in Monte Carlo time.
    path=scores.sum(axis=0)
    c,n=path.shape
    out=[np.std(path.mean(axis=1),ddof=1)/np.sqrt(c)]
    for b in [4,8,16,32,64,128,256,512,1024]:
        if n%b or n//b<4: continue
        batches=path.reshape(c,n//b,b).mean(axis=2)
        out.append(np.sqrt(np.var(batches,axis=1,ddof=1).sum()/(n//b))/c)
    return float(max(out))


def infer(logs):
    nodes,chains,n,_=logs.shape
    scores=np.zeros((nodes,chains,n)); ds=[];se=[];overlaps=[]
    for j in range(nodes-1):
        d,over,f,b=bridge(logs[j,:,:,0],logs[j+1,:,:,1])
        ds.append(float(d));overlaps.append(over)
        scores[j]+=f;scores[j+1]+=b
        se.append(uncertainty(np.stack((f,b))))
    return dict(logP=sum(ds),SE=uncertainty(scores),edge=ds,edge_SE=se,min_overlap=min(overlaps))


def read(target,raw):
    _,N,starts,_,blocks,width=PARAMS[target]
    n=blocks*width//4
    logs=np.empty((N+1,starts,n,2));ends={};nodes={}
    rmax=1;min_moves=10**9; min_accept=1; min_events=10**9
    for j in range(N+1):
        a=np.stack([np.loadtxt(raw/target/f"ladder-{c:02}"/f"node-{j:02}-start-{c}.txt",skiprows=1)
                    for c in range(starts)])
        assert a.shape==(starts,n,31) and np.all(np.isfinite(a))
        assert np.all(a[:,:,0]==np.repeat(np.arange(blocks),width//4))
        logs[j]=a[:,:,1:3]
        if j in (0,N): ends[j]=a[:,:,29].astype(int)
        if j<N:
            cnt=np.sum(a[:,:,30]>=0,axis=1);succ=np.sum(a[:,:,30]==1,axis=1)
            assert (cnt==n//2).all()
            min_accept=min(min_accept,float(np.min(succ/cnt)))
            min_events=min(min_events,int(min(succ)))
        if target=="control":continue
        w,f=a[:,:,5:17],a[:,:,17:29]
        sq=f*f
        norms=np.stack([sq[:,:,idx].sum(axis=2) for idx in (
            [0,1,3],[2,4,5],[6,7,9],[8,10,11])],axis=2)
        groups=[a[:,:,1:5],w,w*w,f,sq,norms,norms.sum(axis=2,keepdims=True)]
        rh=split_rhat(np.concatenate(groups,axis=2));rmax=max(rmax,rh)
        moves=None
        if j in (0,N//2,N):
            moves=int(np.min(np.count_nonzero(np.diff(w,axis=1),axis=1)))
            min_moves=min(min_moves,moves)
        nodes[j]=dict(rhat=rh,min_moves=moves)
    trips=[]
    for c in range(starts):
        labels={};ntrip=0
        for i in range(n):
            for side in (0,N):
                walker=ends[side][c,i]
                if walker not in labels:labels[walker]=[side]
                elif labels[walker][-1]!=side:
                    labels[walker].append(side)
                    ntrip+=int(len(labels[walker])%2==1)
        trips.append(ntrip)
    pooled=infer(logs)
    half=[infer(logs[:,:starts//2]),infer(logs[:,starts//2:])]
    z=abs(half[0]['logP']-half[1]['logP'])/math.hypot(half[0]['SE'],half[1]['SE'])
    physical=all(x['logP']<=3*x['SE'] for x in [pooled,*half])
    accepted=(min(x['min_overlap'] for x in [pooled,*half])>=.08
              and min_events>=16 and min_accept>=.05 and min(trips)>=1 and z<=3 and physical)
    out=dict(target=target,pooled=pooled,cohorts=half,agreement_z=z,physical=bool(physical),
             min_swap_acceptance=min_accept,min_edge_accepts=min_events,round_trips=trips)
    if target=="control":
        exact=[soft_reference(j,N) for j in range(N+1)]
        edge=[math.log(float(a/b)) for a,b in zip(exact[1:],exact[:-1])]
        edges_ok=all(abs(d-e)<=.012+5*s for d,e,s in zip(pooled["edge"],edge,pooled["edge_SE"]))
        sum_ok=abs(pooled["logP"]-math.log(float(exact[-1])))<=.012+5*pooled["SE"]
        accepted=accepted and edges_ok and sum_ok
        out.update(exact=str(exact[-1]),all_edges=bool(edges_ok),total=bool(sum_ok))
    else:
        accepted=accepted and rmax<=1.10 and min_moves>=8
        out.update(nodes=nodes,max_rhat=rmax,min_moves=min_moves)
    lo=math.exp(pooled['logP']-3*pooled['SE'])
    out.update(accepted=bool(accepted),qualifies=bool(accepted and lo>.5),lower_P=lo,
               P=math.exp(pooled['logP']))
    return out

if __name__=="__main__":
    arg=argparse.ArgumentParser()
    arg.add_argument("target",choices=PARAMS)
    arg.add_argument("root",type=Path)
    args=arg.parse_args()
    signal.signal(signal.SIGALRM,guard);signal.setitimer(signal.ITIMER_REAL,.5,.5)
    print(json.dumps(read(args.target,args.root),indent=2,allow_nan=False))
