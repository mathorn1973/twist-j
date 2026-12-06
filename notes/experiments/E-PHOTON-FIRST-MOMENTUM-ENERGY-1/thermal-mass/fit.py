"""Train only on cold/hot, four fixed target bands, then freeze integer certificates."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','VECLIB_MAXIMUM_THREADS','MKL_NUM_THREADS'):os.environ[key]='1'
from pathlib import Path
import sys,json,math,warnings
strict="--inelastic" in sys.argv[2:]
import numpy as np
from scipy.optimize import linprog,OptimizeWarning
from decimal import Decimal,ROUND_CEILING
from fractions import Fraction as F
from math import comb
project=Path(os.environ['JOINED_STUDY']);sys.path.insert(0,str(project));from analyze import error
raw=Path(sys.argv[1])
def moments(start):
    j=json.loads((raw/f'L8-T8-{start}.json').read_text())
    return (np.array([j['native0'][f'C{i}'] for i in range(5)])+np.array([j['native1'][f'C{i}'] for i in range(5)]))/2
m=np.stack([moments(s) for s in ('cold','hot')],axis=1)
ave=m.mean(axis=(1,2));ratio=ave/ave[0]
err=np.array([error(m[k]-ratio[k]*m[0])/ave[0] for k in range(5)])
def stress(v):
    anchor=0. if strict else .5
    n=np.einsum('d,dab->ab',v,m)-anchor*m[0]
    sig=n.mean()-3*error(n);den=ave[0]+(3 if sig>=0 else -3)*error(m[0])
    return anchor+sig/den
def kernel(r):return np.array([(r**d+r**(8-d))/(1+r**8) for d in range(5)]).T
def bernstein(coef,l,r):
    # Transform power polynomial on [l,r] to degree-eight Bernstein coefficients.
    width=r-l
    proxy=[width**k*sum(coef[i]*comb(i,k)*l**(i-k) for i in range(k,9)) for k in range(9)]
    return [sum(proxy[j]*F(comb(i,j),comb(8,j)) for j in range(i+1)) for i in range(9)]
def upper(v,depth,best):
    if max(v)<=best or depth==0:return max(best,max(v)) if depth==0 else best
    layers=[v]
    for n in range(8):layers.append([(a+b)/2 for a,b in zip(layers[-1],layers[-1][1:])])
    return upper([x[0] for x in layers],depth-1,upper([x[-1] for x in layers[::-1]],depth-1,best))
def repair(v,y):
    u=list(map(int,np.rint(v*1000000)));q=[F(x,1000000) for x in u]
    def nom(cut):
        a=[F(0)]*9
        for i,x in enumerate(q):a[i]+=x;a[8-i]+=x
        a[0]-=cut;a[8]-=cut
        return a
    extra=max(upper(bernstein(nom(0),F(0),y),10,F(0)),upper(bernstein(nom(1),y,F(1)),10,F(0)))
    u[0]-=math.ceil(extra*1000000)+1
    return u
targets=['0.77870'] if strict else ['0.77870','0.88000','0.97505','1.092848']
out={}
for e in targets:
    yint=int(((-Decimal(e)).exp()*1000000).to_integral_value(rounding=ROUND_CEILING));y=F(yint,1000000)
    r=np.unique(np.r_[np.linspace(0,float(y),513),np.linspace(float(y),1,513)])
    A=kernel(r);rhs=(r>float(y)).astype(float)
    if strict:rhs[-1]=0.
    constraints=np.vstack([np.c_[A,np.zeros_like(A)],np.c_[np.eye(5),-np.eye(5)],np.c_[-np.eye(5),-np.eye(5)]])
    b=np.r_[rhs,np.zeros(10)];best=None
    for B in (2,5,10,20,50,100,250,500):
        for alpha in (0,1,3,6):
            with warnings.catch_warnings():
                warnings.simplefilter('ignore',OptimizeWarning)
                lp=linprog(np.r_[-ratio,alpha*err],A_ub=constraints,b_ub=b,bounds=[(-B,B)]*5+[(0,B)]*5,
                           method='highs',options={'threads':1})
            if not lp.success:raise ArithmeticError(lp.message)
            u=lp.x[:5];s=stress(u)
            if strict and np.max(A@u)<.05:continue
            if best is None or s>best[0]:best=(s,u.copy(),B,alpha)
    coeff=repair(best[1],y)
    if strict:coeff[0]-=max(0,sum(coeff))+1
    out[e]={'y_million':yint,'coef_million':coeff,'train_fraction':float(stress(np.array(coeff)/1e6)),'B':best[2],'alpha':best[3]}
print(json.dumps(out,indent=2))
