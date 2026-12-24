"""Compact independent replay of full and half-window partition ratios, tails and ESS.

The companion per-stream JSON already contains all 64 blocks × all observables
for each native anchor and the positive mixture, and the actual counted paths.
Histograms below suffice to refit every partition ratio including the duplicate
free component and to recompute all tail probabilities without event traces.
"""
from pathlib import Path
import argparse,gzip,json
import numpy as np
from analysis import PLANES,SP,TM,flux_lengths,quantized_log
def emit(raw,out,L,t,nb,ns,nw):
    with gzip.open(raw,'rt') as fh:
        names=fh.readline().strip().split('\t')
        selected=[names.index('g'+p) for p in PLANES]
        x=np.loadtxt(fh,usecols=selected,dtype=int,ndmin=2)
    nr=2+nw*(1 if t==L else 2)
    x=x.reshape(nb,ns,nr,6)
    a,b=np.abs(x[...,list(SP)]).max(axis=-1),np.abs(x[...,list(TM)]).max(axis=-1)
    den=flux_lengths(L,t)
    # Unique pair support across all rungs. Use a sparse per-half joint count and
    # integer marginal histograms by rung, family and half.
    pp,ii=np.unique(np.stack([a.ravel(),b.ravel()],axis=1),axis=0,return_inverse=True)
    ii=ii.reshape(a.shape)
    bins=max(int(a.max()),int(b.max()))+1
    f=np.zeros((2,nr,3,bins),dtype=np.uint32)
    pool=[]
    for h,sl in enumerate((slice(0,nb//2),slice(nb//2,None))):
        vals=(a[sl],b[sl],np.maximum(a[sl],b[sl]))
        for j in range(nr):
            for k,v in enumerate(vals):f[h,j,k]=np.bincount(v[:,:,j].ravel(),minlength=bins)
        pool.append(np.bincount(ii[sl].ravel(),minlength=len(pp)))
    np.savez_compressed(out,margins=f,joint=np.array(pool,dtype=np.uint32),pairs=pp.astype(np.uint16),
                        geometry=np.array([L,t,nb,ns,nw]))
def solve(f,joint,pairs,L,t,nw):
    nr,bins=f.shape[0],f.shape[-1];bias=np.zeros((len(pairs),nr));z=np.zeros(nr);over=[]
    for j in range(1,nr-1):
        n=(j-1)%nw+1;parent=0 if n==1 else j-1
        family=2 if t==L else (0 if j<=nw else 1)
        den=L*L if family in (1,2) else L*t
        bp=lambda q:quantized_log(q,n/18,640)
        ref=lambda q:quantized_log(q,(n-1)/18,640) if n>1 else 0.
        p=(pairs.max(axis=1) if family==2 else pairs[:,family])/den
        bias[:,j]=bp(p)
        q=np.arange(bins)/den;d=bp(q)-ref(q)
        l,r=f[parent,family].astype(float),f[j,family].astype(float)
        selected=(l+r)>0
        dl=d[selected];left=l[selected];right=r[selected]
        lo,hi=dl.min()-30,dl.max()+30
        for _ in range(60):
            m=(lo+hi)/2
            forward=1/(1+np.exp(np.clip(m-dl,-700,700)));reverse=1/(1+np.exp(np.clip(dl-m,-700,700)))
            if np.dot(left,forward)/left.sum()>np.dot(right,reverse)/right.sum():lo=m
            else:hi=m
        delta=(lo+hi)/2;z[j]=z[parent]+delta;over.append(float(np.dot(left,1/(1+np.exp(np.clip(delta-dl,-700,700))))/left.sum()))
    b=bias-z;m=b.max(axis=1);w=np.exp(-m)/np.exp(b-m[:,None]).sum(axis=1)
    normalize=np.dot(joint,w)
    def event(k,den):
        ix=pairs[:,k]>=.75*den;s=np.dot(joint[ix],w[ix]);ss=np.dot(joint[ix],w[ix]*w[ix])
        return float(s/normalize),float(s*s/ss) if ss else 0.
    v=[event(0,L*t),event(1,L*L)]
    return {'tail':[p for p,e in v],'tail_ess':[e for p,e in v],'logz':list(z),'overlap':min(over),
            'ess':float(normalize**2/(joint.sum()*np.dot(joint,w*w)))}
def check(compacted,reference):
    d=np.load(compacted,allow_pickle=False);L,t,nb,ns,nw=map(int,d['geometry'])
    f,j,p=d['margins'],d['joint'],d['pairs']
    full=solve(f.sum(axis=0),j.sum(axis=0),p,L,t,nw)
    parts=[solve(f[k],j[k],p,L,t,nw)['tail'] for k in range(2)]
    full['tail_halves']=parts
    r=json.loads(Path(reference).read_text())
    for k,v in full.items():
        if not np.allclose(v,r[k],rtol=2e-10,atol=1e-14):raise ValueError((k,v,r[k]))
    return full
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('raw',type=Path);p.add_argument('reference',type=Path);p.add_argument('compact',type=Path)
    p.add_argument('--time',type=int,required=True);a=p.parse_args()
    if not a.compact.exists():emit(a.raw,a.compact,8,a.time,64,96,20)
    result=check(a.compact,a.reference);print('PASS half and full tail normalization, logZ, overlap and ESS',result['tail'])
