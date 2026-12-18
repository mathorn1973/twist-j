"""Fit each BAR normalization afresh when deleting contiguous blocks; T=8 only."""
import argparse,gzip,json,os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
import numpy as np
from pathlib import Path
def histograms(raw,joined):
    nr,ns=(22,96) if joined else (21,128)
    with gzip.open(raw,'rt') as f:
        head=f.readline().strip().split('\t');keys=['g'+p for p in ('01','02','03','12','13','23')]+['C'+str(i) for i in range(5)]
        x=np.loadtxt(f,usecols=[head.index(s) for s in keys]).reshape(64,ns,nr,-1)
    if not joined:x=x[:,:,1:,:]
    q=np.abs(x[...,:6]).max(axis=-1).astype(int);nr=q.shape[-1];nq=q.max()+1
    H=np.zeros((64,nr,nq),dtype=np.int32);S=np.zeros((64,nq,5))
    for b in range(64):
        for j in range(nr):H[b,j]=np.bincount(q[b,:,j],minlength=nq)
        for k in range(5):S[b,:,k]=np.bincount(q[b].ravel(),weights=x[b,...,6+k].ravel(),minlength=nq)
    return H,S
def estimates(H,S,joined):
    # shape [number of delete-block replicates, rungs, q], with q the maximum over all planes.
    _,nr,nq=H.shape
    Q=np.arange(nq)/64
    L=np.zeros((nr,nq));Z=np.zeros(H.shape[:2])
    bias=lambda c:-np.minimum(640*(np.minimum(Q,2.)-c)**2,900.)
    for j in range(nr):
        if joined and j in (0,nr-1):continue
        v=bias((j if joined else j+1)/18);floor=np.floor(v)
        L[j]=floor*np.log(2.)+np.log(np.floor(1024*np.exp2(v-floor)+.5)/1024.)
        if j==0:continue
        delta=L[j]-L[j-1];l,r=H[:,j-1],H[:,j]
        lo=np.full(len(l),delta.min()-30);hi=np.full(len(l),delta.max()+30)
        for _ in range(60):
            m=(lo+hi)/2;z=np.clip(m[:,None]-delta,-700,700)
            left=(l/(1+np.exp(z))).sum(1)/l.sum(1);right=(r/(1+np.exp(-z))).sum(1)/r.sum(1)
            left_heavy=left>right;lo=np.where(left_heavy,m,lo);hi=np.where(left_heavy,hi,m)
        Z[:,j]=Z[:,j-1]+(lo+hi)/2
    log=L[None,:,:]-Z[:,:,None]
    peak=log.max(axis=1)
    lw=-peak-np.log(np.exp(log-peak[:,None,:]).sum(axis=1))
    w=np.exp(lw-lw.max(axis=1,keepdims=True))
    return np.einsum('rq,rqk->rk',w,S)/(w*H.sum(axis=1)).sum(axis=1)[:,None]
def summarize(H,S,joined):
    full=estimates(H.sum(0,keepdims=True),S.sum(0,keepdims=True),joined)[0]
    out={'full':full.tolist(),'delete':{}}
    for k in (1,2,4,8,16):
        h=H.reshape(64//k,k,*H.shape[1:]).sum(axis=1);s=S.reshape(64//k,k,*S.shape[1:]).sum(axis=1)
        out['delete'][k]=estimates(h.sum(0)-h,s.sum(0)-s,joined).tolist()
    return out
def verify(rows,v,anchor=.5):
    v=np.array(v)/1e6;c=np.zeros(5);c[0]=1.;w=v-anchor*c
    def measure(w):
        x=np.array([np.dot(r['full'],w) for r in rows])
        err=[x.std(ddof=1)/np.sqrt(len(x))]
        for k in (1,2,4,8,16):
            d=np.stack([np.array(r['delete'][str(k)])@w for r in rows])
            b=d.shape[1];err.append(np.sqrt((b-1)/b*((d-d.mean(axis=1,keepdims=True))**2).sum())/len(x))
        return x.mean(),max(err)
    n,ns=measure(w);den,ds=measure(c);signal=n-3*ns
    return dict(fraction=float(anchor+signal/(den+(3 if signal>=0 else -3)*ds)),median_stress=float(signal),se=float(ns),central=float(anchor+n/den))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('raw',type=Path);p.add_argument('output',type=Path);p.add_argument('study',type=Path)
    p.add_argument('scheme',choices=['joined','long']);a=p.parse_args()
    joined=a.scheme=='joined';names=('winding01','winding03') if joined else ('cold','hot','winding01','winding03');rows=[]
    a.output.mkdir(exist_ok=True,parents=True)
    for n in names:
        stem=a.output/f'{a.scheme}-{n}';stats=stem.with_suffix('.npz');result=stem.with_suffix('.json')
        if not stats.exists():
            h,s=histograms(a.raw/f'L8-T8-{n}.tsv.gz',joined);np.savez_compressed(stats,H=h,S=s)
        z=np.load(stats,allow_pickle=False);r=summarize(z['H'],z['S'],joined)
        if joined:reference=json.loads((a.raw/f'L8-T8-{n}.json').read_text())
        else:reference=json.load(gzip.open(a.study/f'eight/results/long-biased/L8-T8-{n}.json.gz','rt'))
        observed=np.array([np.mean(reference['stratified'][f'C{i}']) for i in range(5)])
        if not np.allclose(observed,r['full'],atol=1e-12,rtol=1e-12):raise ValueError('full raw mean mismatch')
        result.write_text(json.dumps(r,separators=(',',':'))+'\n');rows.append(json.loads(result.read_text()))
    cert=json.loads(Path(__file__).with_name('CERTIFICATES.json').read_text())
    for e,c in cert.items():print(a.scheme,e,verify(rows,c['coef_million']))
