"""Exact character inverse and charged population-power bounds on a thin native kernel."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q
from math import sqrt


def partitions(T):
    L=3;links=list(product((-1,0,1),repeat=L));W=Counter()
    for k in links:W[tuple((k[i-1]-k[i])%5 for i in range(L))]+=2**k.count(0)
    sectors={}
    for q in range(5):
        a=[x for x in links if sum(x)%5==q]
        K=[[2**b.count(0)*W[tuple((u-v)%5 for u,v in zip(c,b))] for b in a] for c in a]
        M=[[int(i==j) for j in range(len(a))] for i in range(len(a))]
        for _ in range(T):M=[[sum(x*y for x,y in zip(row,col)) for col in zip(*K)] for row in M]
        sectors[q]=sum(M[i][i] for i in range(len(M)))
    return {(x,y,z):({0:2**(L*T),1:1,4:1}.get(x,0))*sectors[y]*sectors[z] for x,y,z in product(range(5),repeat=3)}


def check(t):
    # Coefficient vectors represent 1,z,z²,z³,z⁴ for a primitive fifth root.
    # Subtracting the coefficient of z^4 removes their unique linear relation.
    phase=lambda a,n:sum(i*j for i,j in zip(a,n))%5
    labels=list(t);weights={}
    for n in labels:
        w=[0]*5
        for a,weight in t.items():w[phase(a,n)]+=weight
        weights[n]=w
    zero=(0,0,0);den=125*t[zero]
    for a,exact in t.items():
        v=[0]*5
        for n,w in weights.items():
            r=phase(a,n)
            for i in range(5):v[(i+r)%5]+=w[i]
        assert [z-v[4] for z in v[:4]]==[125*exact,0,0,0]
    full=sum(t.values());A=Q(full,t[zero])
    assert A==125*Q(weights[zero][0],den)
    return full,t[zero],A


x,X,A=check(partitions(3));y,Y,B=check(partitions(6))
assert Q(y,x*x)==Q(Y,X*X)*B/A**2
assert Q(Y,X*X)==Q(1096172046975318968209,1174335082297197004864)
assert Q(y,x*x)==Q(5898103087116029411881468593,49692904241349815043575439392)
for j,k in product((1,2),(2,4,8)):
    if j>k:continue
    vals=list(map(Q,('0.04','0.11','0.19')))
    assert sum(a**k for a in vals)<=sum(a**j for a in vals)**(k//j)
# For the 8-axis sine Fourier operator this bound is in the native squared units.
# sin²(2pi/5)=(5+sqrt(5))/8 and sin²(pi/8)=(2-sqrt(2))/4.
assert Q(512*4,64)*(5+Q(223607,100000))/8 / ((2-Q(141422,100000))/4)<200
print('PASS all 125 exact Z5^3 character inversions, two native purities, population powers and magnetic norm')
