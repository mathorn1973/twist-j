#!/usr/bin/env python3
"""#1001, exact NON-CANONICAL L1 audit. A. M. Thorn, Apache-2.0.
No predecessor imports. Run in a directory for its deterministic output files.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

CHECKS = 0


def ck(ok, label):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise AssertionError(f'{label}: assertion {CHECKS}')


def mod(v):
    return tuple(x % 5 for x in v)


def gen(g, x):
    a,b,c,d,q,r = x
    if g == 0:
        return b,a,d,c,q,r
    if g == 1:
        return mod((-c,-d,-a,-b,-q,-r))
    if g == 2:
        return mod((2-c,1-d+r,2-a,1-b-r,1-q,-r))
    if g == 3:
        return mod((2-a,1-b,3-c,4-d,1-q,1-r))
    return mod((2-a,1-b,3-c,4-d,2-q,1-r))


def word(x):
    return gen(4,gen(2,gen(0,x)))


def shot(x):
    letters = []
    for t in (0,1,1):
        g = (sum(x)+2*t) % 5
        letters.append(g)
        x = gen(g,x)
    return x,letters


def pack(s,t,a,b):
    return mod((t,a,-t-a-b,b,-s,s))


def read(y):
    return mod((y[5]-1,y[3]-3,y[2]-1,y[0]))


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def scale(c,x):
    return tuple(c*a for a in x)


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def tensor(x,y):
    return tuple(a*b for a in x for b in y)


def total(vectors, dimension):
    out = (Q(0),)*dimension
    for v in vectors:
        out = add(out,v)
    return out


def rank(A):
    A = [list(map(Q,row)) for row in A]
    r = 0
    for j in range(len(A[0])):
        pivot = next((i for i in range(r,len(A)) if A[i][j]),None)
        if pivot is None:
            continue
        A[r],A[pivot] = A[pivot],A[r]
        p = A[r][j]
        A[r] = [x/p for x in A[r]]
        for i in range(r+1,len(A)):
            p = A[i][j]
            A[i] = [x-p*y for x,y in zip(A[i],A[r])]
        r += 1
        if r == len(A):
            break
    return r


ONE = (Q(1),Q(0),Q(0),Q(0))
JROOT = (Q(0),Q(1),Q(0),Q(0))
ZERO = (Q(0),)*4


def kmul(x,y):
    a = [Q(0)]*7
    for i,j in product(range(4),repeat=2):
        a[i+j] += x[i]*y[j]
    for n in range(6,3,-1):
        p = a[n]
        a[n] = 0
        for k in range(4):
            a[n-4+k] -= p
    return tuple(a[:4])


def kpow(x,n):
    a = ONE
    for _ in range(n):
        a = kmul(a,x)
    return a


def gal(x,a):
    return total((scale(c,kpow(JROOT,(a*i)%5)) for i,c in enumerate(x)),4)


def tr(x):
    return 4*x[0]-sum(x[1:])


def inner(x,y):
    return tr(kmul(x,gal(y,4)))/5


def xi(x,y):
    return tuple(kmul(x,gal(y,a)) for a in range(1,5))


def main():
    x0_count = 0
    for x in product(range(5),repeat=6):
        a,b,c,d,q,r = x
        ck(word(x)==mod((d,c-r,b+1,a+r+3,q+1,r+1)),'global affine word')
        if sum(x)%5 == 0:
            y,w = shot(x)
            ck(w==[0,2,4] and y==word(x),'actual X0 shot')
            x0_count += 1
    ck(x0_count==3125,'trace-zero count')
    images = set()
    perm = [None]*25
    witnesses = []
    for s,t,a,b in product(range(5),repeat=4):
        x = pack(s,t,a,b)
        y,w = shot(x)
        ck(read(y)==(s,(t+s)%5,a,b),'full local factor')
        ck(y==mod((b,-t-a-b-s,a+1,t+s+3,1-s,1+s)),'rectangle endpoint')
        images.add(y)
        if a==b==0:
            so,to,_,_ = read(y)
            perm[5*s+t] = 5*so+to
            if t==0:
                witnesses.append({'s':s,'input':x,'output':y})
    ck(len(images)==625 and len(set(perm))==25,'rectangular bijections')

    E = [tuple(Q(i==s) for i in range(5)) for s in range(5)]
    c = (Q(1,5),)*5
    U = [add(e,scale(-1,c)) for e in E]
    diag = [tensor(e,e) for e in E]
    mean = scale(Q(1,5),total(diag,25))
    Gamma = [add(d,scale(-1,mean)) for d in diag]
    R = total((tensor(u,u) for u in U),25)
    T = [add(tensor(u,u),scale(Q(-1,5),R)) for u in U]
    sectors = [[tensor(c,u) for u in U],[tensor(u,c) for u in U],T]
    ck(total(Gamma,25)==(Q(0),)*25,'centered input relation')
    ck(dot(R,R)==4,'uncorrected copy obstruction')
    for s in range(5):
        ck(total((v[s] for v in sectors),25)==Gamma[s],'full sector reconstruction')
    for s,t in product(range(5),repeat=2):
        g = dot(U[s],U[t])
        ck(dot(Gamma[s],Gamma[t])==g,'joint isometry')
        for k,ratio in enumerate((Q(1,5),Q(1,5),Q(3,5))):
            ck(dot(sectors[k][s],sectors[k][t])==ratio*g,'sector Gram')
        for k,l in ((0,1),(0,2),(1,2)):
            ck(dot(sectors[k][s],sectors[l][t])==0,'sector orthogonality')
    for v in product(range(-2,3),repeat=4):
        x = total((scale(a,U[i+1]) for i,a in enumerate(v)),5)
        gx = total((scale(a,Gamma[i+1]) for i,a in enumerate(v)),25)
        tx = total((scale(a,T[i+1]) for i,a in enumerate(v)),25)
        ck(dot(gx,gx)==dot(x,x) and dot(tx,tx)==Q(3,5)*dot(x,x),'balanced norm regression')

    B = [tuple(Q(i==s) for i in range(4)) for s in range(4)]
    columns = [xi(x,y) for x in B for y in B]
    X = [list(col) for col in zip(*(tuple(c for a in col for c in a) for col in columns))]
    ck(rank(X)==16,'Xi full rank')
    for i,j,k,l in product(range(4),repeat=4):
        a,b = columns[4*i+j],columns[4*k+l]
        ck(sum(inner(a[t],b[t]) for t in range(4))/5==inner(B[i],B[k])*inner(B[j],B[l]),'Xi metric')
        cp = xi(kmul(B[i],B[k]),kmul(B[j],B[l]))
        ck(cp==tuple(kmul(a[t],b[t]) for t in range(4)),'Xi algebra multiplication')
    roots = [kpow(JROOT,s) for s in range(5)]
    XR = tuple(total((xi(u,u)[a] for u in roots),4) for a in range(4))
    ck(XR==(ZERO,ZERO,ZERO,scale(5,ONE)),'Xi invariant relation')
    for s in range(5):
        corr = tuple(add(xi(roots[s],roots[s])[a],scale(Q(-1,5),XR[a])) for a in range(4))
        ck(corr==(gal(roots[s],2),gal(roots[s],3),gal(roots[s],4),ZERO),'three correlation components')
    for s,k,t in product(range(5),repeat=3):
        ck(kpow(JROOT,(k*(t-s))%5)==kmul(kpow(JROOT,(-k*s)%5),kpow(JROOT,(k*t)%5)),'Fourier controlled phase')

    # Every detector matrix unit, pulled back through the actual blank-ready map.
    for a,b,i,j in product(range(5),repeat=4):
        ri,ci = divmod(perm[5*i],5)
        rj,cj = divmod(perm[5*j],5)
        value = Q(ri==rj and ci==a and cj==b)
        ck(value==Q(i==j and a==b and i==a),'passive effect matrix units')
    gram = [[dot(U[i],U[j]) for j in range(5)] for i in range(5)]
    coeffs = (Q(5,4),Q(0),Q(0),Q(0),Q(0))
    for i,j in product(range(5),repeat=2):
        induced = sum(gram[i][s]*coeffs[s]*gram[s][j] for s in range(5))
        target = Q(5,4)*gram[i][0]*gram[0][j]
        ck(induced==target,'unique forbidden effect witness')
    ck(coeffs[0]>1,'passive coefficient obstruction')
    # A basis pointer leaks local-source augmentation. A uniform pointer does not.
    readiness = []
    for b in (E[0],c):
        invariant = b==b[-1:]+b[:-1]
        norms = []
        for x in U:
            out = [Q(0)]*25
            for s,t in product(range(5),repeat=2):
                out[perm[5*s+t]] += x[s]*b[t]
            sums = [sum(out[5*s+t] for s in range(5)) for t in range(5)]
            norms.append(dot(sums,sums))
            ck(all(a==0 for a in sums)==invariant,'ready augmentation condition')
        readiness.append([invariant,[str(a) for a in norms]])
    common = {'active_permutation':perm,'rectangle_states':len(images),'X0_states':x0_count,
              'sector_ratios':['1/5','1/5','3/5'],'relation_norm_squared':'4',
              'Xi_matrix':[[str(a) for a in row] for row in X],
              'sharp_effect_coefficients':[str(a) for a in coeffs],
              'ready_invariant_dimension':1,'raw_witnesses':witnesses}
    Path('COMMON.json').write_text(json.dumps(common,sort_keys=True,indent=2)+'\n')
    Path('DETAILS.json').write_text(json.dumps({'checks':CHECKS,'readiness':readiness},sort_keys=True,indent=2)+'\n')
    print('NATIVE rectangle 625: (s,t,alpha,beta) -> (s,t+s,alpha,beta)')
    print('COHERENT centered joint isometry: sector Grams 1/5,1/5,3/5')
    print('CYCLOTOMIC tensor: Xi rank 16; three conjugates and one zero')
    print('PASSIVE sharp effect unavailable; invariant ready has no signal')
    print('EXACT ASSERTIONS',CHECKS)
    print('NON-CANONICAL L1; physical amplitude preparation and apparatus NOT PROVIDED')


if __name__=='__main__':
    main()
