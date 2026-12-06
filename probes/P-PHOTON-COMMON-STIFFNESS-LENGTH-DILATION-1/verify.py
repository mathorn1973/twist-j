"""Audit the cross-length bound and physical 01 fluxes in exact arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import factorial, prod
import os
import resource
import sys


def guard():
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform!="darwin":
        rss*=1024
    if rss>256*1024**2:
        os._exit(137)


@lru_cache(maxsize=256)
def partial_theta(x):
    vals=[sum(x**(n*n) for n in range(-19,20) if n%10==j) for j in (0,2,3,5)]
    return vals,2*x**400/(1-x**40)


def normalized_bound():
    # Analytic low- and high-temperature endpoints.
    assert sum(Q(9,5)**k/factorial(k) for k in range(9))>6
    h=Q(1,6)
    tail=h/(1-h**3)
    zmin=(1-2*tail)/(1+2*tail)
    assert 2/(1+zmin)<Q(71,50)
    assert sum(Q(1,factorial(k)) for k in range(5))>Q(8,3)
    assert Q(3,8)/(1-Q(3,8)**8)<Q(21,50)
    # Disjoint rational splits cover [4/5,24/25] with shared endpoints.
    stack=[(Q(4,5),Q(24,25),0)]
    total=Q(0)
    while stack:
        left,right,depth=stack.pop()
        lo,_=partial_theta(left)
        hi,err=partial_theta(right)
        upper=(1+(hi[2]+err)/lo[1])/(1+lo[3]/(hi[0]+err))
        if upper<Q(71,50):
            total+=right-left
        else:
            assert depth<14
            m=(left+right)/2
            stack.extend(((left,m,depth+1),(m,right,depth+1)))
    assert total==Q(24,25)-Q(4,5)
    guard()


def tau(x):
    return (2,1,0,0,1)[x%5]


# Cyclotomic polynomial coefficients at 1,zeta,zeta^2,zeta^3.
CZERO=(0,0,0,0)


def cmul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    p0=a*e+c*h+d*g
    p1=a*f+b*e+d*h
    p2=a*g+b*f+c*e
    p3=a*h+b*g+c*f+d*e
    p4=b*h+c*g+d*f
    return (p0-p4,p1-p4,p2-p4,p3-p4)


def cmatmul(a,b):
    out=[[CZERO]*len(a) for _ in a]
    for i,row in enumerate(a):
        for k,r in enumerate(row):
            if r==CZERO:
                continue
            for j,s in enumerate(b[k]):
                if s!=CZERO:
                    p=cmul(r,s)
                    out[i][j]=tuple(z+w for z,w in zip(out[i][j],p))
    return out


def matmul(a,b):
    cols=list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col)) for col in cols] for row in a]


def blocks(holonomy):
    states=[]
    for rest in product(range(5),repeat=3):
        v=(0,)+rest
        d=prod(tau(v[p^(1<<i)]-v[p]+int(bool(p&(1<<i)))*holonomy[i])
               for i,p in product(range(2),range(4)))
        if d:
            states.append((v,d))
    a,b=[],[]
    for v,_ in states:
        row0,row1=[],[]
        for w,d in states:
            counts=[d*prod(tau(k+w[i]-v[i]) for i in range(4)) for k in range(5)]
            row0.append(sum(counts))
            row1.append(tuple(counts[i]-counts[4] for i in range(4)))
        a.append(row0)
        b.append(row1)
    return a,b


def transfer():
    wanted=set(range(1,17))|{4*i for i in range(1,17)}
    tr={n:[0,[0]*4] for n in wanted}
    dim=0
    for h in product(range(5),repeat=2):
        a,b=blocks(h)
        dim+=len(a)
        mn,mc=a,b
        for n in range(1,max(wanted)+1):
            if n in wanted:
                tr[n][0]+=sum(mn[i][i] for i in range(len(mn)))
                for i in range(len(mc)):
                    for k,v in enumerate(mc[i][i]):
                        tr[n][1][k]+=v
            if n<max(wanted):
                mn,mc=matmul(mn,a),cmatmul(mc,b)
        guard()
    assert dim==115
    out={}
    for n,(s,p) in tr.items():
        assert p[1]==0 and p[2]==p[3]
        a,b=p[0]-p[2],-p[2]
        # Real ring basis 1,theta, theta=(sqrt(5)-1)/2.
        out[n]=((s,0),(a,b),(a-b,-b))
    return out


def original_current_control(tr):
    # The positively oriented 3D cubical complex on (2,2,2).
    planes=[(i,j) for i in range(3) for j in range(i+1,3)]
    boundary=[[0]*24 for _ in range(24)]
    for x in range(8):
        for pi,(i,j) in enumerate(planes):
            col=3*x+pi
            for where,axis,sign0 in ((x,i,1),(x^(1<<i),j,1),
                                     (x^(1<<j),i,-1),(x,j,-1)):
                boundary[3*where+axis][col]+=sign0
    row=0
    pivots=[]
    for col in range(24):
        i=next((k for k in range(row,24) if boundary[k][col]%5),None)
        if i is None:
            continue
        boundary[row],boundary[i]=boundary[i],boundary[row]
        a=pow(boundary[row][col],-1,5)
        boundary[row]=[v*a%5 for v in boundary[row]]
        for k in range(24):
            if k!=row and boundary[k][col]%5:
                a=boundary[k][col]
                boundary[k]=[(u-a*v)%5 for u,v in zip(boundary[k],boundary[row])]
        pivots.append(col)
        row+=1
    free=[j for j in range(24) if j not in pivots]
    assert len(free)==10
    coeff=[[(k,v[j]) for k,j in enumerate(free) if v[j]] for v in boundary[:row]]
    hist=Counter()
    for vals in product((0,1,4),repeat=10):
        currents=[0]*24
        for col,val in zip(free,vals):
            currents[col]=val
        for col,terms in zip(pivots,coeff):
            value=-sum(vals[k]*c for k,c in terms)%5
            if value in (2,3):
                break
            currents[col]=value
        else:
            residue=(currents[0]+currents[12])%5
            hist[residue]+=2**currents.count(0)
    assert hist[1]==hist[4] and hist[2]==hist[3]
    assert tr[2]==((sum(hist.values()),0),
                   (hist[0]-hist[2],hist[1]-hist[2]),(hist[0]-hist[1],hist[2]-hist[1]))


def qmul(x,y):
    a,b=x
    c,d=y
    return a*c+b*d,a*d+b*c-b*d


def scale(k,x):
    return k*x[0],k*x[1]


def minus(x,y):
    return x[0]-y[0],x[1]-y[1]


def sign(x):
    a,b=x
    t=2*a-b
    if t==0:
        return (b>0)-(b<0)
    if b==0 or (t>0)==(b>0):
        return (t>0)-(t<0)
    d=t*t-5*b*b
    return ((t>0)-(t<0))*((d>0)-(d<0))


def native_witnesses(tr):
    for n in range(1,17):
        num=qmul(tr[n][2],tr[4*n][0])
        den=qmul(tr[n][0],tr[4*n][1])
        assert sign(den)>0
        assert sign(minus(num,scale(2,den)))==(1 if n>=8 else -1)
        if n==8:
            assert sign(minus(scale(100000,num),scale(202055,den)))>0
            assert sign(minus(scale(202056,den),scale(100000,num)))>0
        if n==5:
            assert sign(minus(scale(10000,num),scale(15222,den)))>0
            assert sign(minus(scale(15223,den),scale(10000,num)))>0
    for c,threshold in ((Q(202055,200000),Q(1022,100000)),(Q(15222,14200),Q(693,10000))):
        x=c-1
        assert x-x*x/2>threshold


def spectral_test(tr):
    m0=tr[32][0][0]
    b0=tr[16][0][0]
    assert tr[32][0][1]==tr[16][0][1]==0
    den=10**6
    for k,lo,hi in ((1,905002,905003),(2,732625,732626)):
        s,b=tr[32][k],tr[16][k]
        lhs=scale(den**32,qmul(s,s))
        rhs=scale(lo**32*m0,qmul(b,b))
        assert sign(minus(lhs,rhs))>0
        lhs=(hi**32*m0*m0,0)
        rhs=scale(den**32*b0*b0,s)
        assert sign(minus(lhs,rhs))>0
    for i in range(3):
        a,b=tr[16][i],tr[32][i]
        assert sign(minus(qmul(a,a),b))>=0
        assert sign(minus(scale(1001,b),scale(1000,qmul(a,a))))>0
    lower=Q(732625,den)/Q(905003,den)**4
    assert lower>1 and lower**16/Q(1001,1000)**2>2


def main():
    normalized_bound()
    print("All common normalized laws obey the 1.42 bound; rational middle intervals and analytic tails pass.")
    tr=transfer()
    original_current_control(tr)
    print("The 01 transfer keeps 25 holonomies and agrees with independent primal currents at n=2.")
    native_witnesses(tr)
    print("R2(5)/R1(20) is in (1.5222,1.5223); R2(8)/R1(32) is in (2.02055,2.02056).")
    spectral_test(tr)
    print("R2(n)/R1(4n) exceeds two for every n>=8; the 8/32 log discrepancy exceeds 0.01022.")
    print("Native positive spectral radii separate r2 from r1^4 and hence separate the two extensive tensions.")


if __name__=="__main__":
    main()
