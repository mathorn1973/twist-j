"""Held-out finite-temperature cumulative low-band cross-spectral weight."""
import argparse
import csv
import math
from pathlib import Path
import sys

import numpy as np


def run(path, data, groups, out, purity=None):
    sys.path.insert(0, str(path))
    from analyze import error, h, load_chains, trial_vector

    out.writerow('L T train cut_speed wx wy raw_D1cross stressed_D1cross normalized_lower critical_purity vacuum_D1_lower'.split())
    for l,t in groups:
        c=load_chains(data,l,t)
        for label,train,test in [('A',[0,2],[1,3]),('B',[1,3],[0,2])]:
            w=trial_vector(c,train)
            if w is None:
                for v in (1.5,2.0):out.writerow([l,t,label,v,*(['NA']*7)])
                continue
            # Resolve arbitrary eigenvector sign deterministically.
            if w[np.argmax(abs(w))]<0:w=-w
            a,b=w
            cn,xn,bn=[[c[f'{s}{i}'][test]-c[f'{s}{i+1}'][test] for i in (1,2)] for s in ('C','X','B')]
            ww=[a*a*z+2*a*b*x+b*b*y for z,x,y in zip(cn,xn,bn)]
            cross=a*cn[0]+b*xn[0]
            for speed in (1.5,2.0):
                hc=h(t,2*math.asinh(speed*math.sin(math.pi/l))); h0=h(t,0)
                high=[]
                for moments in (cn,ww):
                    d1,d2=moments
                    high.append((h0*d1-d2)/(h0-hc))
                def lower(k):
                    upper=[min(v.mean()+k*error(v),m[0].mean()+k*error(m[0])) for v,m in zip(high,(cn,ww))]
                    if min(upper)<0:return math.nan
                    return max(0.,abs(cross.mean())-k*error(cross)-math.sqrt(math.prod(upper)))
                denom=math.sqrt(math.prod(v.mean()+3*error(v) for v in (cn[0],ww[0])))
                threshold=vacuum=math.nan
                if l==4 and t%16==0 and t>16 and lower(3)>0:
                    # Use the same held-out start indices for the short trace;
                    # the trial vector remains trained solely on the long training starts.
                    short=load_chains(data,l,16)
                    ss=short['C1'][test]
                    ws=(a*a*ss+2*a*b*short['X1'][test]+b*b*short['B1'][test])
                    upper=lambda v:v.mean()+3*error(v)
                    sh=math.sqrt(upper(ss)*upper(ws))
                    def residual(P):
                        b0=(1+math.sqrt(2*P-1))/2
                        return lower(3)-((1-b0)/b0)**(t//16-1)/b0*sh
                    lo,hi=.5,1.
                    for _ in range(55):
                        mid=(lo+hi)/2
                        if residual(mid)>0:hi=mid
                        else:lo=mid
                    threshold=hi
                    if purity is not None and .5<purity<=1:vacuum=max(0.,residual(purity))
                out.writerow([l,t,label,speed,a,b,lower(0),lower(3),lower(3)/denom,threshold,vacuum])


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('experiment',type=Path)
    ap.add_argument('data',type=Path)
    ap.add_argument('groups',nargs='+',help='L,T; caller supplies only qualified finite-temperature groups')
    ap.add_argument('--purity',type=float,help='independent qualified lower bound for Z32/Z16² on L=4')
    a=ap.parse_args()
    run(a.experiment,a.data,[tuple(map(int,s.split(','))) for s in a.groups],
        csv.writer(sys.stdout,delimiter='\t',lineterminator='\n'),a.purity)
