"""Validate frozen rational inequalities and evaluate untouched-stream estimator."""
import os,sys,json,math
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='1'
from pathlib import Path
import numpy as np
from fractions import Fraction as F
from math import comb
project=Path(os.environ['JOINED_STUDY']);sys.path.insert(0,str(project));from analyze import error
data=Path(sys.argv[1]);ck=json.loads(Path(sys.argv[2]).read_text())
def leaves_below(v,n):
    if max(v)<=0:return True
    if n==0:return False
    level=v;left=[];right=[]
    while len(level)>1:
        left.append(level[0]);right.append(level[-1]);level=[(a+b)/2 for a,b in zip(level,level[1:])]
    return leaves_below(left+level,n-1) and leaves_below(level+right[::-1],n-1)
def certify(a,r,cut,l,h):
    # Bernstein coefficients of N(r)-cut*(1+r^8) after r=l+(h-l)t.
    c=[F(0)]*9
    for k,z in enumerate(a):c[k]+=z;c[8-k]+=z
    c[0]-=cut;c[8]-=cut
    d=[(h-l)**k*sum(c[i]*comb(i,k)*l**(i-k) for i in range(k,9)) for k in range(9)]
    bs=[sum(F(comb(i,j),comb(8,j))*d[j] for j in range(i+1)) for i in range(9)]
    if not leaves_below(bs,16):raise ValueError('rational feasibility')
def eval_case(labels,v,stratified=False):
    a=[]
    for label in labels:
        z=json.loads((data/f'L8-T8-{label}.json').read_text())
        a.append(np.array([z['stratified'][f'C{i}'] for i in range(5)]) if stratified else (np.array([z['native0'][f'C{i}'] for i in range(5)])+np.array([z['native1'][f'C{i}'] for i in range(5)]))/2)
    x=np.stack(a,axis=1);num=np.einsum('d,dab->ab',v,x)-.5*x[0]
    sigma=error(num);y=num.mean()-3*sigma;den=x[0].mean()+(3 if y>=0 else -3)*error(x[0])
    return dict(fraction=float(.5+y/den),median_stress=float(y),standard_error=float(sigma))
for e,par in ck.items():
    y=F(par['y_million'],1000000);v=[F(f,1000000) for f in par['coef_million']]
    # Bound exp(-E) rigorously from above via its alternating Taylor remainder, E <= 1.1.
    E=F(e);upper=sum((-E)**n/math.factorial(n) for n in range(19))
    assert upper<y
    certify(v,y,0,F(0),y);certify(v,y,1,y,F(1))
    results=[eval_case(labels,list(map(float,v))) for labels in [('winding01','winding03'),('cold','hot','winding01','winding03')]]
    print(e,par['y_million'],par['coef_million'],'heldout',results[0],'all',results[1], 'heldout_stratified',eval_case(('winding01','winding03'),list(map(float,v)),True))
