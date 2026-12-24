"""Prospective contact-free edge tests and individual native-strength bounds."""
import argparse
import json
import math
from pathlib import Path
import numpy as np

CUTS=(('0.75',.75),('0.77870',.77870),('0.80',.80),('0.85',.85),('0.90',.90),('0.95',.95),
      ('1.00',1.),('log3',math.log(3)),('1.13',1.13),('1.22',1.22),('log4',math.log(4)))
TUNING=(.80,.85,.90,.95)


def error(a):
    c,n=a.shape
    scores=[a.mean(axis=1).std(ddof=1)/math.sqrt(c)]
    for w in (1,2,4,8,16,32,64,128,256,512,1024):
        if n%w or n//w<4:continue
        z=a.reshape(c,n//w,w).mean(axis=2)
        scores.append(math.sqrt(z.var(axis=1,ddof=1).sum()/(n//w))/c)
    return max(scores)


class Moments:
    def __init__(self,raw,flag):
        self.raw=raw;self.selected=flag;self.p=flag.mean()
        assert self.p>0 and raw.shape[:2]==flag.shape and raw.shape[2]==5

    def bounds(self,coef):
        v=self.raw@coef
        m=v[self.selected].mean()
        e=3*error((v-m)*self.selected/self.p)
        return float(m-e),float(m+e)


def load_native(raw):
    rows=[];flags=[]
    for i in range(8):
        f=raw/'cube8'/f'start-{i}'/'endpoint.tsv'
        with f.open() as stream:names=stream.readline().split()
        ix=[names.index('sewn')]+[names.index('C'+str(d)) for d in range(5)]
        a=np.loadtxt(f,skiprows=1,usecols=ix)
        assert np.isfinite(a).all() and np.isin(a[:,0],[0,1]).all()
        flags.append(a[:,0].astype(bool));rows.append(a[:,1:])
    data=np.stack(rows);f=np.stack(flags)
    return Moments(data,~f),Moments(data,f)


def power(i):
    a=np.zeros(5);a[i]=1
    return a


def analyze(s,observed,short,k,more,p):
    R=(1-math.sqrt(2*p-1))/(1+math.sqrt(2*p-1))
    lo,hi=0.,1.
    for _ in range(64):
        mid=(lo+hi)/2
        if (1+12*mid**2)/(1+12*mid)**2>p:lo=mid
        else:hi=mid
    budget=hi+1e-13
    b=budget**(1/s)+1e-13
    before=[(1,short)]+more
    def contamination(H):
        return min(R**(k-j)*(1+R**j)*past.bounds(H)[1] for j,past in before)
    U=[observed.bounds(power(i))[1] for i in range(5)]
    L=[max(0.,observed.bounds(power(i))[0]-contamination(power(i))) for i in range(5)]
    m_s=0.
    for i in range(4):
        for j in range(i+1,5):
            if L[j]>0 and min(U[0],U[i])>0:
                log_lower=(s-i)/(j-i)*math.log(L[j])-(s-j)/(j-i)*math.log(U[i])-math.log(U[0])
                m_s=max(m_s,math.exp(log_lower))
    y=math.exp(-2*math.asinh(math.sin(math.pi/8)))
    qp=observed.bounds(power(3)-2*y*power(2)+y*y*power(1))[1]
    if min(U)<=0 or qp<0:raise ValueError('An adverse upper positive-moment bound is nonpositive')
    cuts={}
    for label,e in CUTS:
        h=1/3 if label=='log3' else (.25 if label=='log4' else math.exp(-e))
        cum=0.;cert=None
        if h<b:
            for i,j in ((2,1),(3,1),(1,2),(2,2)):
                G=power(i+j)-h**j*power(i)
                Glo=observed.bounds(G)[0]
                for a in TUNING:
                    n=i-1 if j==1 else i
                    norm=4*a*(1-a) if j==1 else 1-a*a
                    H=(power(n+2)-2*a*h*power(n+1)+(a*h)**2*power(n))/norm
                    if min(z.bounds(H)[1] for _,z in before)<0:raise ValueError('Negative upper positive majorant')
                    lower=(Glo-contamination(H))/(U[0]*b**i*(b**j-h**j))
                    if lower>cum:cum,cert=lower,[i,j,a]
        rank=math.floor(budget/(h**s)+1e-9)
        leak=h**s
        if 0<h<y and L[0]>0:leak=min(leak,h**(s-1)*qp/(L[0]*(y-h)**2))
        bright=max(0.,cum/rank if rank else 0.,(m_s-leak)/budget)
        if rank==0 and (cum>1e-9 or bright>1e-9):raise ValueError('Inconsistent window/rank bounds')
        if cum>1+1e-8 or bright>1+1e-8:raise ValueError('Inconsistent fraction stress')
        cuts[label]={'equal_time_weight_lower':cum,'filter':cert,'distinct_rank_upper':rank,
                     'single_line_weight_lower':bright,'single_line_absolute_lower':bright*L[0]}
    return {'source_T':k*s,'sum_r_s_upper':budget,'normalized_moment_s_lower':m_s,'windows':cuts}


def run(which,summary,raw,long=None):
    if which=='neutral':
        assert summary.get('ensemble')=='center-neutral'
    else:assert 'ensemble' not in summary
    assert summary['target']=='cube8'
    if not summary['qualifies']:return {'qualified':False,'reason':'parent purity or sampling gate failed'}
    p=summary['pooled']['lower_P'];assert .5<p<1
    s=16 if which=='neutral' else 32
    a,b=load_native(raw)
    out={'qualified':True,'ensemble':which,'base':analyze(s,b,a,2,[],p)}
    if long:
        assert which=='full' and long['qualified'] and long['ensemble']=='full' and (long['L'],long['T'])==(8,128)
        blocks=np.asarray(long['chain_blocks_C0_to_C4'])
        assert blocks.ndim==3 and blocks.shape[0]>=4 and blocks.shape[1]>=16 and blocks.shape[2]==5
        assert np.isfinite(blocks).all() and len(long['source_sha256'])==64
        true=Moments(blocks,np.ones(blocks.shape[:2],bool))
        out['external_T128']=analyze(s,true,a,4,[(2,b)],p)
        out['external_sha256']=long['source_sha256']
    return out


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('ensemble',choices=('full','neutral'))
    ap.add_argument('summary',type=Path);ap.add_argument('raw',type=Path);ap.add_argument('--long',type=Path)
    a=ap.parse_args();print(json.dumps(run(a.ensemble,json.loads(a.summary.read_text()),a.raw,json.loads(a.long.read_text()) if a.long else None),indent=2,allow_nan=False))
