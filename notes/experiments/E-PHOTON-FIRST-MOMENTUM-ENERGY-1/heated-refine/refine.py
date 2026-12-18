"""Tighten same-carrier vacuum contamination with a witnessed axial transverse star."""
import importlib.util
import json
import math
from pathlib import Path
import sys

M=12
S=8
ROUNDS=12
EPS=2e-12


def up(x):
    return x+EPS*(1+abs(x))


def down(x):
    return max(0.,x-EPS*(1+abs(x)))


def population(p):
    b=(1+math.sqrt(2*p-1))/2 if p>.5 else p
    return up((1-b)/b)


def single(p,R,d):
    if p<=.5:
        return min(1.,up(R/d))
    return min(1.,up((1-p)/(d*p+math.sqrt(d*((d+1)*p-1)))))


def outside(p,R,a,d):
    """Upper t for a disjoint d-fold level given a witnessed 12-fold t>=a."""
    mass=R-M*a
    if mass < -EPS:raise ValueError('Witness exceeds total nonvacuum mass')
    hi=min(1.,up(max(0.,mass)/d))
    if p<=.5 or hi==0:return hi
    def f(h):
        return (1+M*a*a+d*h*h)/(1+M*a+d*h)**2
    if f(0)<p-EPS:raise ValueError('Witness contradicts the purity')
    if f(hi)>=p:return hi
    lo=0.
    for _ in range(64):
        t=(lo+hi)/2
        if f(t)>=p:lo=t
        else:hi=t
    return min(1.,up(hi))


def improve(p,a):
    R=population(p);cap=single(p,R,M);second=single(p,R,2*M)
    naive=up(min(1.,R)*(1+R))
    if a<=0:
        return dict(gamma=naive,budget=R,excited_single_cap=min(1.,R),second_star_cap=second)
    outside1=outside(p,R,a,1)
    s2=min(second,outside(p,R,a,M))
    total=R if p<=.5 else min(R,up(max(M*cap,M*a+outside1)))
    maxone=min(1.,up(max(cap,outside1)))
    return dict(gamma=min(naive,up(maxone*(1+total)/(1+M*a*a))),
                budget=total,excited_single_cap=maxone,second_star_cap=s2)


def load(lib):
    spec=importlib.util.spec_from_file_location('edge_filters',lib)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m


def evidence(raw,filters):
    short,long=filters.load_native(raw);poly=filters.power
    lower=[long.bounds(poly(i))[0] for i in range(5)]
    upper=[long.bounds(poly(i))[1] for i in range(5)]
    before=[short.bounds(poly(i))[1] for i in range(5)]
    groups=[]
    for name,e in filters.CUTS:
        h=1/3 if name=='log3' else .25 if name=='log4' else math.exp(-e)
        fixed=[]
        for i,j in ((2,1),(3,1),(1,2),(2,2)):
            g=long.bounds(poly(i+j)-h**j*poly(i))[0]
            for a in filters.TUNING:
                n=i-1 if j==1 else i
                norm=4*a*(1-a) if j==1 else 1-a*a
                hmax=short.bounds((poly(n+2)-2*a*h*poly(n+1)+(a*h)**2*poly(n))/norm)[1]
                if hmax<0:raise ValueError('Negative upper envelope for a positive short-circle filter')
                fixed.append((i,j,a,g,hmax))
        groups.append((name,e,h,fixed))
    if min(upper)<=0 or min(before)<0:raise ValueError('Invalid positive-moment upper envelope')
    return lower,upper,before,groups


def visible(p,evid,gamma):
    lower,upper,before,groups=evid
    scaled=[down(max(0.,x-gamma*y)) for x,y in zip(lower,before)]
    rcap=min(1.,up(single(p,population(p),M)**(1/S)))
    r=max([0.]+[down((scaled[j]/upper[i])**(1/(j-i))) for j in range(1,5) for i in range(j)])
    windows={}
    for name,e,h,fixed in groups:
        weight=0.;winner=None
        if h<rcap:
            for i,j,a,g,hmax in fixed:
                lower_score=down(g-gamma*hmax)
                v=down(lower_score/(upper[0]*rcap**i*(rcap**j-h**j)))
                if v>weight:weight,winner=v,[i,j,a]
            if weight>0:
                r=max(r,down(h))
        if weight>1+EPS:raise ValueError('Native signed weight exceeds one')
        windows[name]=dict(energy=e,weight_lower=weight,absolute_lower=down(weight*scaled[0]),filter=winner)
    if r>rcap+EPS:raise ValueError('Native visible witness contradicts the transverse sector floor')
    return down(r**S),windows,scaled


def run(summary,raw,library):
    if summary.get('ensemble')!='center-neutral-heated-s8' or summary['target']!='cube8':
        raise ValueError('Expected the frozen heated 8-cube measure')
    p=summary['pooled']['lower_P'] if summary['accepted'] else 0
    if not summary['accepted'] or p<=0:
        return {'qualified':False,'reason':'mixing gate or positive-purity requirement failed'}
    if not 0<p<1:raise ValueError('Invalid purity')
    data=evidence(raw,load(library));a=0.;steps=[]
    def floor(q):return max(0.,-math.log(q)/S-EPS)
    for step in range(ROUNDS+1):
        bounds=improve(p,a)
        witness,windows,scaled=visible(p,data,bounds['gamma'])
        if witness+EPS<a:raise ValueError('New witness weakened under a tighter remainder')
        steps.append(dict(witness_prior=a,witness_after=witness,**bounds))
        a=max(a,witness)
    last=improve(p,a);second=last['second_star_cap']
    edge=None if a<=0 else up(-math.log(a)/S)
    second_floor=floor(second) if second>0 else None
    inside=[v for v in windows.values() if second_floor is not None and v['energy']<second_floor]
    # Any line above the upper bound on the second ratio must be the lowest.
    # Use the already enclosed marginal monomials; a moving cutoff adds no fit.
    b1=min(1.,up(single(p,population(p),M)**(1/S)))
    b2=min(1.,up(second**(1/S)))
    isolated=0.;pair=None
    if b2<b1:
        for j in range(1,5):
            for i in range(j):
                n=j-i
                excess=down(scaled[j]-b2**n*data[1][i])
                f=down(excess/(data[1][0]*b1**i*(b1**n-b2**n)))
                if f>isolated:isolated,pair=f,[i,j]
    if isolated>1+EPS:raise ValueError('Isolated lowest weight exceeds one')
    return dict(qualified=True,purity_lower=p,assumed_marginal_envelopes=True,
                visible_upper=edge,sector_floor=floor(single(p,population(p),M)),
                second_transverse_floor=second_floor,
                first_visible_is_lowest=bool(edge is not None and second_floor is not None and edge<second_floor),
                isolated_monomial_fraction=isolated,isolated_lag_pair=pair,
                lowest_fraction_lower=max([isolated]+[v['weight_lower'] for v in inside]),
                lowest_absolute_lower=max([down(isolated*scaled[0])]+[v['absolute_lower'] for v in inside]),
                witness_meets_six_cube_floor=bool(edge is not None and edge<.77870),
                iterations=steps,final_population_bounds=last,windows=windows,scaled_moment_lower=scaled)


if __name__=='__main__':
    s,raw,lib=sys.argv[1:]
    print(json.dumps(run(json.loads(Path(s).read_text()),Path(raw),Path(lib)),indent=2,allow_nan=False))
