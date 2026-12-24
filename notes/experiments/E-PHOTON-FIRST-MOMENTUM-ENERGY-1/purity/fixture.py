"""Exact partial-swap purities for native L x 1 x 1 spatial Z5 geometry."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter, defaultdict
import sys


def ring(L,T):
    states=list(product((0,1,-1),repeat=L)); N=len(states)
    W=Counter()
    for k in states:
        W[tuple((k[i-1]-k[i])%5 for i in range(L))]+=2**k.count(0)
    K=[[2**b.count(0)*W[tuple((x-y)%5 for x,y in zip(a,b))] for b in states] for a in states]
    def mul(a,b):
        return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
    M=[[int(i==j) for j in range(N)] for i in range(N)]; p=K; t=T
    while t:
        if t%2:M=mul(M,p)
        t//=2
        if t:p=mul(p,p)
    Z=sum(M[i][i] for i in range(N)); purity=[]
    for cut in range(L+1):
        U=defaultdict(int)
        for i,a in enumerate(states):
            for j,b in enumerate(states):
                if a[cut:]==b[cut:]: U[a[:cut],b[:cut]]+=M[i][j]
        purity.append(Q(sum(v*U.get((b,a),0) for (a,b),v in U.items()),Z*Z))
    sectors=Counter()
    for i,a in enumerate(states): sectors[sum(a)%5]+=M[i][i]
    return purity,Q(sum(v*v for v in sectors.values()),Z*Z)


def value(L,T):
    part,cent=ring(L,T)
    z=2**(L*T); cx=Q(z*z+2,(z+2)**2)
    # Native seam order y links, then z links, then x links.
    seq=part + [part[-1]*v for v in part[1:]] + [part[-1]**2*cx]*L
    global_center=cx*cent**2
    assert seq[0]==1 and all(0<x<=1 for x in seq)
    assert seq[-1]<=global_center
    if L==1:assert seq[-1]==global_center
    return seq,global_center



def soft_reference(j, intervals):
    from math import comb
    n=3
    p,_=ring(3,3)
    u=Q(j*j,j*j+(intervals-j)**2)
    one_spin=sum(comb(n,k)*u**k*(1-u)**(n-k)*p[k] for k in range(n+1))
    x=2**9
    center=Q(x*x+2,(x+2)**2)
    return one_spin**2*((1-u)**n+(1-(1-u)**n)*center)
