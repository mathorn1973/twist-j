"""Read each joined stream, reconstruct its physical mixture and check material walker returns."""
from pathlib import Path
import argparse,gzip,hashlib,json,os,sys
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):os.environ[key]='1'
import numpy as np
from drive import BLOCKS,BATCH,STRIDE,M,STARTS
base=Path(os.environ.get('JOINED_STUDY',str(Path(__file__).resolve().parent.parent)))
sys.path[:0]=[str(base),str(base/'eight')]
from analyze import PLANES,bound,error,rhat
SP=(0,1,3)
TM=(2,4,5)
def quantized_log(q,center,stiffness):
    power=-np.minimum(stiffness*(np.minimum(q,2.)-center)**2,900.)
    whole=np.floor(power)
    return whole*np.log(2.)+np.log(np.floor(1024*np.exp2(power-whole)+.5)/1024.)
def bennett(left,right):
    low=min(left.min(),right.min())-30
    high=max(left.max(),right.max())+30
    def sigmoid(v):return 1/(1+np.exp(np.clip(-v,-700,700)))
    for _ in range(60):
        middle=(low+high)/2
        if sigmoid(left-middle).mean()>sigmoid(middle-right).mean():low=middle
        else:high=middle
    center=(low+high)/2
    return float(center),float(sigmoid(left-center).mean())

def flux_lengths(L,t):
    return np.array([L*L if p.endswith('3') else L*t for p in PLANES])
def obs_dict(col,g):
    d={'plaquette':col('plaq'),'global_norm2':(g*g).sum(axis=-1)}
    for a in range(4):d['poly'+str(a)]=col('poly'+str(a))
    for i,p in enumerate(PLANES):
        d.update({'wind'+p:col('w'+p),'flux'+p:col('f'+p),'global'+p:g[...,i],'global_sq'+p:g[...,i]**2})
    d.update({c+str(i):col(c+str(i)) for c in 'CXB' for i in range(5)})
    return d

def mixture(classes,L,t,perunit,count,stiffness):
    qs,qt=classes;nr=qs.shape[-1]
    pairs,idx=np.unique(np.stack([np.rint(qs*L*t).ravel(),np.rint(qt*L*L).ravel()],axis=1).astype(int),axis=0,return_inverse=True)
    idx=idx.reshape(qs.shape)
    bias=np.zeros((len(pairs),nr));logz=np.zeros(nr);overlaps=[]
    for j in range(1,nr-1):
        n=(j-1)%count+1;parent=0 if n==1 else j-1
        q=np.maximum(pairs[:,0],pairs[:,1])/(L*L) if t==L else pairs[:,0]/(L*t) if j<=count else pairs[:,1]/(L*L)
        bias[:,j]=quantized_log(q,n/perunit,stiffness)
        delta=bias[:,j]-bias[:,parent]
        v,ov=bennett(delta[idx[:,:,parent]].ravel(),delta[idx[:,:,j]].ravel())
        logz[j]=logz[parent]+v;overlaps.append(ov)
    # The last rung is a second native component, sampled equally often; its normalized density is identical.
    logmix=bias-logz[None,:];m=logmix.max(axis=1)
    w=(np.exp(-m)/np.exp(logmix-m[:,None]).sum(axis=1))[idx]
    if not np.isfinite(w).all() or np.any(w<=0):raise ValueError('mixture')
    return w,logz,overlaps

def paths(ids,q,high,vis,nlabel):
    n,nr=ids.shape
    low=q<=.25;hi=high.any(axis=-1)
    general=np.zeros(nlabel,dtype=int);anchored=general.copy()
    full=general.copy();top0=np.zeros(nlabel,dtype=int);done=np.zeros(nlabel,dtype=int)
    last_native=np.full(nlabel,-1);trips=arc=up=down=0
    for o in range(n):
        idx=ids[o];lowids=idx[low[o]];highids=idx[hi[o]]
        trips+=np.count_nonzero(general[lowids]==2);general[lowids]=1
        general[highids]=np.where(general[highids]==1,2,general[highids])
        for a in (0,nr-1):
            z=idx[a]
            if low[o,a]:
                arc+=int(anchored[z]==2);anchored[z]=1
                if full[z]==2 and vis[o,a]>top0[z]:done[z]+=1;full[z]=0
                if not full[z]:full[z]=1;top0[z]=vis[o,a]
                down+=int(last_native[z]==1);last_native[z]=0
            elif hi[o,a]:
                up+=int(last_native[z]==0);last_native[z]=1
        anchored[highids]=np.where(anchored[highids]==1,2,anchored[highids])
        hids=idx[1:-1][hi[o,1:-1]];full[hids]=np.where(full[hids]==1,2,full[hids])
    return dict(any=int(trips),anchored=int(arc),joined=int(done.sum()),joined_labels=int((done>0).sum()),
                physical_high=int(hi[:,[0,-1]].sum()),physical_up=int(up),physical_down=int(down))

def summarize(path,L,t,blocks=BLOCKS,batch=BATCH,stride=STRIDE,intervals=None,count=20,perunit=18,stiffness=640):
    with gzip.open(path,'rt') as fh:
        names=fh.readline().strip().split('\t');raw=np.loadtxt(fh,ndmin=2)
    nr=2+count*(1 if L==t else 2);m=M[t] if intervals is None else intervals
    if raw.shape!=(blocks*batch*nr,len(names)) or not np.isfinite(raw).all():raise ValueError('shape or finite')
    data=raw.reshape(blocks,batch,nr,-1);col=lambda k:data[...,names.index(k)]
    for key,values in [('block',np.arange(blocks)[:,None,None]),('sample',np.arange(batch)[None,:,None]),('rung',np.arange(nr)[None,None,:])]:
        if not np.all(col(key)==values):raise ValueError(key)
    ids=col('walker').astype(int).reshape(-1,nr);nlabel=nr+m
    if np.any(ids<0) or np.any(ids>=nlabel) or np.any(np.diff(np.sort(ids,axis=1),axis=1)==0):raise ValueError('repeated or out-of-range walker')
    v=col('topvisits').reshape(-1,nr).astype(int);last=np.zeros(nlabel,dtype=int)
    for i,z in enumerate(ids):
        if np.any(v[i]<last[z]):raise ValueError('nonmonotone hottest returns')
        last[z]=v[i]
    g=np.stack([col('g'+p) for p in PLANES],axis=-1)/flux_lengths(L,t)
    align=np.stack([col('align'+p) for p in PLANES],axis=-1)
    classes=[np.abs(g[...,list(ix)]).max(axis=-1) for ix in (SP,TM)]
    witness=[];signs=[]
    for q,indices in zip(classes,(SP,TM)):
        part=g[...,list(indices)].reshape(-1,nr,3);aligned=align[...,list(indices)].reshape(-1,nr,3)
        h=(np.abs(part)>=.75)&(aligned>=.6)&(np.abs(part)==q.reshape(-1,nr,1))
        witness.append(paths(ids,q.reshape(-1,nr),h,v,nlabel))
        signs.append([[bool((h[...,k]&(part[...,k]>0)).any()),bool((h[...,k]&(part[...,k]<0)).any())] for k in range(3)])
    w,z,overlaps=mixture(classes,L,t,perunit,count,stiffness)
    tails=[float(w[q>=.75].sum()/w.sum()) for q in classes]
    def ess(weights):
        return float(weights.sum()**2/(weights*weights).sum()) if weights.size else 0.
    tailess=[ess(w[q>=.75]) for q in classes];halves=[]
    for sl in (slice(0,blocks//2),slice(blocks//2,None)):
        qs=[q[sl] for q in classes];ww=mixture(qs,L,t,perunit,count,stiffness)[0]
        halves.append([float(ww[q>=.75].sum()/ww.sum()) for q in qs])
    obs=obs_dict(col,g);free0={};free1={};strat={}
    bw=w.sum(axis=(1,2))
    for k,y in obs.items():
        free0[k]=list(y[:,:,0].mean(axis=1));free1[k]=list(y[:,:,-1].mean(axis=1))
        weighted=(w*y).sum(axis=(1,2))/bw
        center=np.average(weighted,weights=bw);strat[k]=list(center+(weighted-center)*bw/bw.mean())
    moves=min(np.count_nonzero(np.diff(col('f'+p)[:,:,j].ravel())) for p in PLANES for j in (0,-1))
    wa=col('swap')[:,-1,1:-1].sum(axis=0);wt=col('tries')[:,-1,1:-1].sum(axis=0)
    sa=np.array([col('swapsoft'+str(i))[:,-1,-1].sum() for i in range(m)]);st=blocks*batch*stride*4
    softrt=col('softroundtrips')[:,:,-1].ravel()
    if np.any(wt!=blocks*batch*stride) or np.any(wa>wt) or np.any(sa>st) or np.any(np.diff(softrt)<0):raise ValueError('counter audit')
    return dict(soft_roundtrips=int(softrt[-1]),soft_rate=float(np.min(sa/st)),soft_count=int(sa.min()),
                window_rate=float(np.min(wa/wt)),window_count=int(wa.min()),overlap=float(min(overlaps)),
                all_overlap=overlaps,fixed_moves=int(moves),paths=witness,signed=signs,
                ess=ess(w)/w.size,tail=tails,tail_ess=tailess,tail_halves=halves,logz=list(z),
                native0=free0,native1=free1,stratified=strat)

def assess(rows,t):
    fail=[];stored={};rh={};keys=rows[0]['native0'].keys()
    for typ in ('native0','native1','stratified'):
        stored[typ]={k:np.array([r[typ][k] for r in rows]) for k in keys}
    for a in ('native0','native1'):
        rh[a]={k:float(rhat(x)) for k,x in stored[a].items()}
        fail.extend(a+'/'+k for k,v in rh[a].items() if not np.isfinite(v) or v>1.1)
    direct={k:(stored['native0'][k]+stored['native1'][k])/2 for k in keys}
    for k in ('C0','C1','C2','C3','C4'):
        for target,delta in [('anchors',stored['native0'][k]-stored['native1'][k]),('mixture',direct[k]-stored['stratified'][k])]:
            if abs(delta.mean())>.0005+4*error(delta):fail.append(target+'/'+k)
    spread=[]
    for g in (0,1):
        p=np.array([r['tail'][g] for r in rows])
        spread.append(float(np.exp(np.abs(np.log(p)-np.log(p).mean()).max())) if np.all(p>0) else float('inf'))
        if spread[-1]>3:fail.append('tail-spread/'+str(g))
    for i,r in enumerate(rows):
        ok=dict(window=r['window_rate']>=.05 and r['window_count']>=16,soft=r['soft_rate']>=.05 and r['soft_count']>=16,
                overlap=r['overlap']>=.05,soft_excursions=r['soft_roundtrips']>=4,plane=r['fixed_moves']>=8,ESS=r['ess']>=.02,
                two_directions=sum(any(v) for v in r['signed'][0])>=2)
        for j,h in enumerate(r['paths']):
            ok['paths'+str(j)]=h['any']>=4 and h['anchored']>=1 and h['joined']>=1
            ok['tailESS'+str(j)]=r['tail_ess'][j]>=100
            ok['tail-half'+str(j)]=all(r['tail'][j]/4<=x[j]<=4*r['tail'][j] for x in r['tail_halves'])
        fail.extend(str(i)+'/'+k for k,v in ok.items() if not v)
    for a in range(3):
        for sign in range(2):
            if not any(r['signed'][0][a][sign] for r in rows):fail.append('magnetic-sign-'+str(a)+'-'+str(sign))
    return dict(gate='STOP_MIXING' if fail else 'PASS',time=t,failed=fail,max_rhat={a:max(rh[a].values()) for a in rh},
                tail_spread=spread,tail=[r['tail'] for r in rows],paths=[r['paths'] for r in rows],
                diagnostic_thermal_direct=list(bound(direct,8,t)),diagnostic_thermal_stratified=list(bound(stored['stratified'],8,t)))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('output',type=Path);p.add_argument('time',type=int,choices=M);a=p.parse_args()
    rows=[]
    for name in STARTS:
        f=a.output/f'L8-T{a.time}-{name}.tsv.gz';res=f.with_suffix('').with_suffix('.json')
        if f.exists():
            digest=hashlib.sha256()
            with f.open('rb') as inp:
                for chunk in iter(lambda:inp.read(1048576),b''):digest.update(chunk)
            if res.exists():
                r=json.loads(res.read_text())
                if r['sha256']!=digest.hexdigest():raise ValueError('changed raw input')
            else:
                r=summarize(f,8,a.time);r['sha256']=digest.hexdigest();res.write_text(json.dumps(r,allow_nan=False)+'\n')
            rows.append(r)
    if len(rows)==4:
        result=assess(rows,a.time);out=a.output/f'T{a.time}.json'
        def finite(x):
            if isinstance(x,dict):return {k:finite(v) for k,v in x.items()}
            if isinstance(x,list):return [finite(v) for v in x]
            return None if isinstance(x,float) and not np.isfinite(x) else x
        result=finite(result)
        out.write_text(json.dumps(result,indent=2)+'\n');print(result['gate'],result['failed'])
