"""Reproduce all material-path, exchange and sign counters in a compact discrete trace."""
from pathlib import Path
import argparse,gzip,json
import numpy as np
from analysis import paths,PLANES,SP,TM,flux_lengths,M
def compress(raw,out,L,t,blocks,batch,count):
    nr=2+count*(1 if L==t else 2);m=M[t]
    with gzip.open(raw,'rt') as f:
        header=f.readline().strip().split('\t')
        wanted=['walker','topvisits','softroundtrips','swap','tries']+[s+p for s in ('g','f','align') for p in PLANES]+['swapsoft'+str(k) for k in range(m)]
        cols=[header.index(k) for k in wanted]
        dat=np.loadtxt(f,usecols=cols,ndmin=2).reshape(blocks,batch,nr,len(cols))
    get=lambda k:dat[...,wanted.index(k)]
    ids=get('walker').astype(np.uint8).reshape(-1,nr)
    top=get('topvisits').astype(np.uint32).reshape(-1,nr)
    nt,nr=ids.shape;nl=nr+m;old=np.zeros(nl,dtype=np.int64);delta=np.zeros_like(top)
    for i,ix in enumerate(ids):
        v=top[i].astype(np.int64)-old[ix]
        if np.any(v<0):raise ValueError('top visit decrease')
        delta[i]=v;old[ix]=top[i]
    g=np.stack([get('g'+p) for p in PLANES],axis=-1).reshape(nt,nr,6)/flux_lengths(L,t)
    align=np.stack([get('align'+p) for p in PLANES],axis=-1).reshape(nt,nr,6)
    low=np.zeros_like(ids);high=np.zeros(ids.shape,dtype=np.uint16)
    for j,ix in enumerate((SP,TM)):
        q=np.abs(g[...,list(ix)]).max(axis=-1)
        low|=((q<=.25).astype(np.uint8)<<j)
        for p in ix:
            v=g[...,p];hit=(np.abs(v)>=.75)&(np.abs(v)==q)&(align[...,p]>=.6)
            for sign in (0,1):high|=((hit&((v>0) if sign==0 else (v<0))).astype(np.uint16)<<(2*p+sign))
    flux=np.stack([get('f'+p)[:,:,[0,-1]] for p in PLANES],axis=-1).astype(np.int16)
    edges=get('swap')[:,-1,1:-1].astype(np.uint32);tries=get('tries')[:,-1,1:-1].astype(np.uint32)
    soft=np.stack([get('swapsoft'+str(j))[:,-1,-1] for j in range(m)],axis=-1).astype(np.uint32)
    rounds=get('softroundtrips')[:,-1,-1].astype(np.uint32)
    np.savez_compressed(out,labels=ids,delta_top=delta,low_flags=low,high_signed=high,flux=flux,
                        window_edges=edges,window_tries=tries,soft_edges=soft,rounds=rounds,meta=np.array([t,nl]))
def check(path,ref,stride):
    r=json.loads(Path(ref).read_text());d=np.load(path,allow_pickle=False);t,nl=d['meta']
    ids=d['labels'];top=np.zeros_like(ids,dtype=np.uint32);curr=np.zeros(nl,dtype=np.uint32);delta=d['delta_top']
    for i,ix in enumerate(ids):
        if len(set(ix))!=len(ix):raise ValueError('duplicated walker')
        curr[ix]+=delta[i]
        top[i]=curr[ix]
    for j,ix in enumerate((SP,TM)):
        low=((d['low_flags']>>j)&1).astype(bool)
        raw=d['high_signed'];plus=np.stack([((raw>>(2*p))&1).astype(bool) for p in ix],axis=-1)
        minus=np.stack([((raw>>(2*p+1))&1).astype(bool) for p in ix],axis=-1)
        q=np.where(low,0.,.5);h=paths(ids,q,plus|minus,top,int(nl))
        if h!=r['paths'][j]:raise ValueError(('path replay',h,r['paths'][j]))
        signs=[[bool(plus[...,p].any()),bool(minus[...,p].any())] for p in range(3)]
        if signs!=r['signed'][j]:raise ValueError('sign replay')
    f=d['flux'];moves=int(np.count_nonzero(np.diff(f.reshape(-1,2,6),axis=0),axis=0).min())
    w=d['window_edges'].sum(axis=0);s=d['soft_edges'].sum(axis=0)
    actual=dict(soft_roundtrips=int(d['rounds'][-1]),fixed_moves=moves,soft_count=int(s.min()),
                soft_rate=float(s.min()/(4*stride*len(ids))),window_count=int(w.min()),
                window_rate=float((w/d['window_tries'].sum(axis=0)).min()))
    for k,v in actual.items():
        if v!=r[k]:raise ValueError((k,v,r[k]))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('raw',type=Path);p.add_argument('reference',type=Path);p.add_argument('compact',type=Path);p.add_argument('--time',type=int,required=True);a=p.parse_args()
    if not a.compact.exists():compress(a.raw,a.compact,8,a.time,64,96,20)
    check(a.compact,a.reference,8);print('PASS full same-walker events, signs, fixed winding and rail counters')
