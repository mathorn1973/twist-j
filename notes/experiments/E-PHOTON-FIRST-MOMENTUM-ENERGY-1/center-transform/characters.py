"""Recover full-trace charge population bounds from projected-center twist labels."""
import argparse
import json
import math
from itertools import product
from pathlib import Path
import numpy as np


def uncertainty(a):
    c,n=a.shape
    errs=[a.mean(axis=1).std(ddof=1)/math.sqrt(c)]
    for w in (1,2,4,8,16,32,64,128,256,512,1024):
        if n%w or n//w<4:continue
        b=a.reshape(c,n//w,w).mean(axis=2)
        errs.append(math.sqrt(b.var(axis=1,ddof=1).sum()/(n//w))/c)
    return max(errs)


def rhat(a):
    c,n=a.shape;b=a.reshape(2*c,n//2)
    v=b.var(axis=1,ddof=1).mean();between=b.mean(axis=1).var(ddof=1)
    if v==0:return 1. if between==0 else 1.e20
    return math.sqrt((n//2-1)/(n//2)+between/v)


def bracket(a,mask):
    p=mask.mean();m=a[mask].mean()
    scores=mask*(a-m)/p;se=uncertainty(scores)
    return [float(m),float(se),float(m-3*se),float(m+3*se),float(rhat(scores))]


def charge_orbits():
    out={}
    for a in product(range(5),repeat=3):
        key=''.join(str(z) for z in sorted(min(e,5-e) for e in a))
        if key!='000':out.setdefault(key,[]).append(a)
    assert len(out)==9 and sum(map(len,out.values()))==124
    return out


def run(summary,raw):
    if summary.get('ensemble')!='center-neutral' or summary['target']!='cube8':
        raise ValueError('This transform requires the independently projected L8 lane')
    if not summary['qualifies']:return {'qualified':False,'reason':'projected parent gate failed'}
    p=summary['pooled']['lower_P'];assert .5<p<1
    R=(1-math.sqrt(2*p-1))/(1+math.sqrt(2*p-1))
    flags=[];tw=[]
    for j in range(8):
        file=raw/'cube8'/f'start-{j}'/'endpoint.tsv'
        with file.open() as f:names=f.readline().split()
        data=np.loadtxt(file,usecols=[names.index('sewn')]+[names.index('twist'+str(k)) for k in range(6)],skiprows=1)
        assert np.array_equal(data,data.astype(int)) and np.isin(data[:,0],[0,1]).all() and np.isin(data[:,1:],np.arange(5)).all()
        flags.append(data[:,0]);tw.append(data[:,1:].reshape(-1,2,3))
    flags=np.stack(flags).astype(bool);tw=np.stack(tw).astype(int)
    orbits=charge_orbits();lset={};Ah={};stats={};worst=1.;ok=True
    for j in (1,2):
        arr=[tw[:,:,k] for k in (0,1)] if j==1 else [tw.sum(axis=2)%5]
        mask=~flags if j==1 else flags
        def evaluate(fun):return sum(fun(v) for v in arr)/len(arr)
        zeros=evaluate(lambda v:np.all(v==0,axis=2).astype(float))
        abc=bracket(125*zeros,mask)
        count=[float(np.sum(zeros[i,mask[i]])*len(arr)) for i in range(8)]
        # Each independent stream must contribute observed untwisted closures.
        ok &= min(count)>=3 and abc[3]>=1 and abc[2]<=125
        worst=max(worst,abc[4]);part={};uppers={}
        for key,star in orbits.items():
            def ch(v):
                y=np.zeros(v.shape[:2]);co=np.cos(2*np.pi*np.arange(5)/5)
                for a in star:y+=co[(v@np.array(a))%5]
                return y/len(star)
            b=bracket(evaluate(ch),mask);part[key]=b
            worst=max(worst,b[4]);ok &= b[3]>=0 and b[2]<=1
            uppers[key]=min(1.,b[3])
        summed=1+sum(len(orbits[k])*v for k,v in uppers.items())
        Ah[j]=min(abc[3],summed)
        # Positive charge traces also bound the total trace in one sector individually.
        lset[j]={k:(1+R**j)*min(u,(Ah[j]-1)/len(orbits[k])) for k,u in uppers.items()}
        stats[str(16*j)]={'A':abc,'zero_counts':count,'A_upper':Ah[j],'classes':part}
    if worst>1.10 or not ok:
        return {'qualified':False,'reason':'charge-transform stress or mixing gate failed','max_Rhat':worst,'traces':stats}
    def exc_sum(exponent):
        # Given sum_i in a of r_i^(16*j) lower powers, sum r_i^k <= (sum r_i^(16*j))^(k/(16*j)).
        assert exponent>=32
        return R**(exponent/16)+sum(len(orbits[a])*min(lset[j][a]**(exponent/(16*j)) for j in (1,2)) for a in orbits)
    max96=max([R**6]+[min(lset[j][a]**(6/j) for j in (1,2)) for a in orbits])
    Z32=min((1+R**2)*Ah[2],1+exc_sum(32))
    gamma=max96*Z32
    # Absolute forward-source remainder for projected-pair Monte Carlo or any independent physical T128.
    errs=[200*exc_sum(128-d) for d in range(5)]
    return {'qualified':True,'max_Rhat':worst,'traces':stats,'full_P16_lower':p*max(1.,stats['32']['A'][2])/Ah[1]**2,
            'full_p0_32_lower':1/Z32,'full_p0_128_lower':1/(1+exc_sum(128)),
            'full_gamma_T32_T128_upper':gamma,'absolute_thermal_errors_T128_lag0_to_4':errs,
            'source':'center-neutral twist law; no unprojected measurements used'}


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('summary',type=Path);ap.add_argument('raw',type=Path)
    a=ap.parse_args();print(json.dumps(run(json.loads(a.summary.read_text()),a.raw),indent=2,allow_nan=False))
