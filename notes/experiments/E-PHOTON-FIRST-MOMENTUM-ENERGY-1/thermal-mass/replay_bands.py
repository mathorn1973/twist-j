"""Replay the five previously frozen witnesses; optional H28 original physical transfer trace."""
import argparse,csv,json,math,os,sys
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
import numpy as np
from pathlib import Path
from fractions import Fraction as F
from math import comb
from refit import verify,summarize
p=argparse.ArgumentParser();p.add_argument('study',type=Path);p.add_argument('files',type=Path);p.add_argument('--refit-raw-statistics',action='store_true');p.add_argument('--h28',type=Path);a=p.parse_args()
sys.path.insert(0,str(a.study));from analyze import error,STARTS
def nonpositive(v,n=14):
    if max(v)<=0:return True
    if not n:return False
    tmp=v;left=[];right=[]
    while len(tmp)>1:
        left.append(tmp[0]);right.append(tmp[-1]);tmp=[(i+j)/2 for i,j in zip(tmp[:-1],tmp[1:])]
    return nonpositive(left+tmp,n-1) and nonpositive(tmp+right[::-1],n-1)
def validate(e,q,inelastic):
    y=F(q['y_million'],10**6);f=[F(x,10**6) for x in q['coef_million']]
    assert y>sum((-F(e))**i/math.factorial(i) for i in range(19))
    if inelastic:assert sum(f)<=0
    for lower,upper,cut in ((F(0),y,0),(y,F(1),1)):
        co=[F(0)]*9
        for i,v in enumerate(f):co[i]+=v;co[8-i]+=v
        co[0]-=cut;co[8]-=cut
        pw=[(upper-lower)**i*sum(comb(k,i)*co[k]*lower**(k-i) for k in range(i,9)) for i in range(9)]
        bez=[sum(F(comb(k,i),comb(8,i))*pw[i] for i in range(k+1)) for k in range(9)]
        assert nonpositive(bez)
def direct(arr,q,anchor):
    c0=arr[0];v=np.array(q)/1e6;y=np.einsum('d,dab->ab',v,arr)-anchor*c0
    sig=y.mean()-3*error(y);dev=error(c0)
    return float(anchor+sig/(c0.mean()+(3 if sig>=0 else -3)*dev))
rows={}
for name,starts in [('long',STARTS),('joined',('winding01','winding03'))]:
    rows[name]=[]
    for s in starts:
        f=a.files/'summary'/f'{name}-{s}';r=json.loads(f.with_suffix('.json').read_text())
        if a.refit_raw_statistics:
            with np.load(f.with_suffix('.npz'),allow_pickle=False) as z:calc=summarize(z['H'],z['S'],name=='joined')
            assert np.allclose(calc['full'],r['full'],rtol=1e-13,atol=1e-15)
            for k in (1,2,4,8,16):assert np.allclose(calc['delete'][k],r['delete'][str(k)],rtol=1e-13,atol=1e-15)
        rows[name].append(r)
rows['pooled']=rows['long']+rows['joined']
if a.h28:
    sys.path.insert(0,str(a.study/'sheets-eight'));from boundary_run import report
    gate=report(a.h28,8);print('H28 full quartet',gate['decision'],'qualified =',('native_periodic_trace' in gate))
    fields=[]
    for s in STARTS:
        with (a.h28/f'L8-T8-{s}.tsv').open() as f:recs=list(csv.DictReader(f,delimiter='\t'))
        assert [int(r['block']) for r in recs]==list(range(64))
        fields.append([[float(r[f'C{i}']) for r in recs] for i in range(5)])
    fields=np.stack(fields,axis=1)
for filename,extra in [('CERTIFICATES.json',False),('STRICT.json',True)]:
    for e,q in json.loads((a.files/filename).read_text()).items():
        pos=extra or e!='0.77870';anchor=0. if extra else .5
        validate(e,q,pos);out={k:round(verify(rs,q['coef_million'],anchor)['fraction'],8) for k,rs in rows.items()}
        if a.h28:out['H28_direct']=round(direct(fields,q['coef_million'],anchor),8)
        print(e,'positive' if pos else 'including_elastic',out)
