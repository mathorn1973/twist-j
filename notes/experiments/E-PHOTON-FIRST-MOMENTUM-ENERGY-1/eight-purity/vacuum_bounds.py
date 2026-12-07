"""Conditional finite-volume vacuum energy and native weight from admitted traces."""
import argparse
import json
import math
from pathlib import Path


def spectra(summary,long_data):
    if not summary['qualifies']:
        return {'qualified':False,'reason':'full physical purity lower or ensemble gate failed'}
    p=summary['pooled']['lower_P'];b=(1+math.sqrt(2*p-1))/2;R=(1-b)/b
    # Purity upper from a 12-dimensional signed axial transverse multiplet.
    low,high=0.,1.
    for _ in range(60):
        mid=(low+high)/2
        if (1+12*mid**2)/(1+12*mid)**2>p:low=mid
        else:high=mid
    maxr=high**(1/32)
    def pairs(name):
        return [summary['conditional'][name]['C'+str(d)] for d in range(5)]
    short=pairs('0'); medium=pairs('1')
    datasets=[(64,medium,[(1,short)])]
    if long_data is not None:
        if not long_data['qualified'] or long_data['L']!=8 or long_data['T']!=128:raise ValueError('Long T128 not qualified')
        datasets.append((128,long_data['pairs_C0_C4'],[(1,short),(2,medium)]))
    result={}
    for T,observed,references in datasets:
        k=T//32
        U=[z+3*e for z,e in observed]
        L=[]
        for d,(z,e) in enumerate(observed):
            # Use the tighter of two valid positive contamination ceilings.
            contam=min(R**(k-j)*(1+R**j)*(ref[d][0]+3*ref[d][1]) for j,ref in references)
            L.append(max(0.,z-3*e-contam))
        rat=max((L[j]/U[i])**(1/(j-i)) for j in range(1,5) for i in range(j) if U[i]>0)
        edge=None if rat<=0 else -math.log(rat)
        fractions={}
        for name,h in [('0.90',math.exp(-.9)),('1.00',math.exp(-1)),('log3',1/3),
                       ('1.13',math.exp(-1.13)),('1.22',math.exp(-1.22)),('log4',.25)]:
            if h>=maxr:fractions[name]=0;continue
            # r^d-h^(d-i)r^i is nonpositive below h and reaches its
            # maximum on [h,maxr] at maxr. Includes any contact at lag zero.
            fractions[name]=max([0.]+[(L[j]-h**(j-i)*U[i])/(U[0]*maxr**i*(maxr**(j-i)-h**(j-i)))
                                     for j in range(1,5) for i in range(j)])
        result[str(T)]={'scaled_lower':L,'scaled_upper':U,'visible_edge_upper':edge,'fractions_lower':fractions}
    return {'qualified':True,'P_lower':p,'R':R,'g_sector_lower':-math.log(maxr),'spectra':result}


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('summary',type=Path);ap.add_argument('--long',type=Path)
    a=ap.parse_args();print(json.dumps(spectra(json.loads(a.summary.read_text()),json.loads(a.long.read_text()) if a.long else None),indent=2,allow_nan=False))
