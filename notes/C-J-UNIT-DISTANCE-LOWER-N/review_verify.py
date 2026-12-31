#!/usr/bin/env python3
"""Separate-agent exact review; no imports from the original verifier.
Complete enumeration uses K=Q(phi)+Q(phi)j, phi^2=phi+1,
j^2=(phi-1)j-1. A second ring path uses cyclic convolution.
No floats or third-party dependencies. NON-CANONICAL.
"""
import csv
import hashlib
import itertools
import json
from math import isqrt
from pathlib import Path

def qm(x,y):
    a,b=x; c,d=y
    return a*c+b*d, a*d+b*c+b*d

def qa(x,y):
    return x[0]+y[0],x[1]+y[1]

def qs(x,y):
    return x[0]-y[0],x[1]-y[1]

def square_roots(T):
    u,v=T
    nt=u*u+u*v-v*v; tr=2*u+v
    if nt<0 or tr<0:
        return ()
    nn=isqrt(nt)
    if nn*nn!=nt:
        return ()
    out=set()
    for s in {nn,-nn}:
        w2=tr+2*s; d5=tr-2*s
        if w2<0 or d5<0 or d5%5:
            continue
        d2=d5//5; w=isqrt(w2); d=isqrt(d2)
        if w*w!=w2 or d*d!=d2:
            continue
        for ww,dd in itertools.product({w,-w},{d,-d}):
            if (ww-dd)%2==0:
                C=((ww-dd)//2,dd)
                if qm(C,C)==T:
                    out.add(C)
    return out

def complete_norm(n):
    # x=A+Bj, B=(x-conj(x))/(j-conj(j)); |sigma(x)|=sqrt(n).
    # Both denominator moduli exceed 1: their squares are phi+2,3-phi.
    # Thus |sigma(B)|<2sqrt(n), whence |b0|<2sqrt(n) and
    # |b1|<4sqrt(n)/sqrt(5)<2sqrt(n). A looser integer bound follows.
    Bmax=2*(isqrt(n)+1)
    out=set()
    for b0 in range(-Bmax,Bmax+1):
        for b1 in range(-Bmax,Bmax+1):
            B=(b0,b1)
            T=qs((4*n,0),qm((2,1),qm(B,B)))
            # (2A+(phi-1)B)^2+(phi+2)B^2=4n.
            for C in square_roots(T):
                twoA=qs(C,qm((-1,1),B))
                if any(a%2 for a in twoA):
                    continue
                A=tuple(a//2 for a in twoA)
                assert qa(qa(qm(A,A),qm((-1,1),qm(A,B))),qm(B,B))==(n,0)
                out.add((A[0]+b1,b0+b1,b1-A[1],-A[1]))
    return out

def canon(x):
    return tuple(v-x[4] for v in x[:4])+(0,)

def cm(x,y):
    z=[0]*5
    for a in range(5):
        for b in range(5):
            z[(a+b)%5]+=x[a]*y[b]
    return canon(z)

def cc(x):
    return canon(tuple(x[(-i)%5] for i in range(5)))

def cn(x):
    return cm(x,cc(x))

def cs(x,k):
    return canon(tuple(x[(pow(k,-1,5)*i)%5] for i in range(5)))

def in_window(x,R,D):
    z=cn(x)
    assert z[1]==0 and z[2]==z[3]
    s,t=z[0],-z[2]; A=2*(R*D)**2-2*s-t
    return A>=0 and A*A>=5*t*t

def complete_window(R,D):
    b=8*R*D//5
    return {x+(0,) for x in itertools.product(range(-b,b+1),repeat=4)
            if in_window(x+(0,),R,D)}

def eta_check():
    eta=(1,0,0,0,0)
    parts={(1,0,0,0,0)}
    local=[]
    for p,pi in [(11,(2,1,0,0,0)),(31,(2,-1,0,0,0))]:
        # Choosing one factor from each conjugate pair produces v with v*cv=p.
        sig=cs(pi,2)
        eta_p=cm(pi,sig)
        assert cn(eta_p)==(p,0,0,0,0)
        choices={cm(a,b) for a in (pi,cc(pi)) for b in (sig,cc(sig))}
        assert len(choices)==4
        assert all(cn(v)==(p,0,0,0,0) for v in choices)
        parts={cm(a,b) for a in parts for b in choices}
        eta=cm(eta,eta_p)
        local.append({'p':p,'eta_p':eta_p})
    roots=[]
    for i in range(5):
        for s in (-1,1):
            v=[0]*5; v[i]=s; roots.append(canon(v))
    nums={cm(v,r) for v in parts for r in roots}
    assert len(nums)==160 and cn(eta)==(341,0,0,0,0)
    assert all(cn(v)==(341,0,0,0,0) for v in nums)
    # v/eta has rational denominator341, numerator v*conj(eta).
    scaled={cm(v,cc(eta))[:4] for v in nums}
    complete={v+(0,) for v in complete_norm(341)}
    assert complete==nums
    return {'eta':eta,'eta_norm':341,'local':local,'directions':len(nums),
            'complete_norm341_enumeration_agrees':True},scaled

def main():
    results={}
    U341=None
    for D in (1,2,5,11,31,121,341):
        U=complete_norm(D*D)
        assert all(cn(x+(0,))==(D*D,0,0,0,0) for x in U)
        results[str(D)]=len(U)
        assert len(U)=={1:10,2:10,5:10,11:90,31:90,121:250,341:810}[D]
        if D==341:
            U341=U
            with Path(__file__).with_name('DIRECTIONS341.csv').open(newline='') as f:
                csv_set={tuple(int(row['a'+str(i)]) for i in range(4))
                         for row in csv.DictReader(f)}
            assert U==csv_set
            corners=list(itertools.product((-255,255),repeat=4))
            assert all(in_window(tuple(a+b for a,b in zip(x,u))+(0,),4,D)
                       for x in corners for u in U)
    eta,eta_scaled=eta_check()
    assert eta_scaled<=U341
    W3=complete_window(3,1); W4=complete_window(4,1)
    U={x+(0,) for x in complete_norm(1)}
    inner_degrees=[sum(tuple(a+b for a,b in zip(x,u)) in W4 for u in U) for x in W3]
    assert all(d==10 for d in inner_degrees)
    edges=0
    for x,y in itertools.combinations(W4,2):
        diff=tuple(a-b for a,b in zip(x,y))
        edges+=cn(diff)==(1,0,0,0,0)
    assert (len(W3),len(W4),edges)==(301,891,3140)
    result={'status':'PASS','complete_unit_counts':results,
            'U341_equals_supplied_CSV':True,'corner_checks_341':12960,
            'W3_D1':len(W3),'W4_D1':len(W4),'edges_D1':edges,
            'edge_lower_bound_341':405*511**4,'algebraic_denominator':eta,
            'method':'complete real-quadratic norm enumeration; separate cyclic convolution',
            'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=='__main__':
    main()
