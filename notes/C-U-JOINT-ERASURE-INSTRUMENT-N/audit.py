#!/usr/bin/env python3
"""#1002. NON-CANONICAL L1 exact audit. A. M. Thorn, Apache-2.0.
All new code; no predecessor imports. Conditional operations are not native U.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

N = 0
ZERO = (Q(0),)*4
ONE = (Q(1), Q(0), Q(0), Q(0))
ROOTS = (ONE, (Q(0),Q(1),Q(0),Q(0)), (Q(0),Q(0),Q(1),Q(0)),
         (Q(0),Q(0),Q(0),Q(1)), (Q(-1),)*4)


def ck(ok, name):
    global N
    N += 1
    if not ok:
        raise AssertionError((name, N))


def ka(a,b):
    return tuple(x+y for x,y in zip(a,b))


def ks(q,a):
    return tuple(q*x for x in a)


def km(a,b):
    c = [Q(0)]*7
    for i,j in product(range(4), repeat=2):
        c[i+j] += a[i]*b[j]
    for i in range(6,3,-1):
        for j in range(4):
            c[i-4+j] -= c[i]
    return tuple(c[:4])


def kj(n):
    return ROOTS[n % 5]


def kc(a):
    return ksum(ks(a[i], kj(-i)) for i in range(4))


def ksum(items):
    out = ZERO
    for a in items:
        out = ka(out,a)
    return out


def kinner(a,b):
    return ksum(km(kc(x),y) for x,y in zip(a,b))


def qmv(A,x):
    return [sum(a*b for a,b in zip(row,x)) for row in A]


def qmm(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def rank(A):
    A = [list(map(Q,row)) for row in A]
    r = 0
    for col in range(len(A[0])):
        p = next((i for i in range(r,len(A)) if A[i][col]),None)
        if p is None:
            continue
        A[r],A[p] = A[p],A[r]
        d = A[r][col]
        A[r] = [x/d for x in A[r]]
        for i in range(r+1,len(A)):
            d = A[i][col]
            A[i] = [x-d*y for x,y in zip(A[i],A[r])]
        r += 1
        if r==len(A):
            break
    return r


def native(g,x):
    a,b,c,d,q,r = x
    choices = ((b,a,d,c,q,r), (-c,-d,-a,-b,-q,-r),
               (2-c,1-d+r,2-a,1-b-r,1-q,-r),
               (2-a,1-b,3-c,4-d,1-q,1-r),
               (2-a,1-b,3-c,4-d,2-q,1-r))
    return tuple(v % 5 for v in choices[g])


def main():
    base = (0,)*6
    eps = 1
    schedule, traces, frames = [], [], []
    for n in range(129):
        z = sum(base)%5
        traces.append(z)
        frames.append([eps,base[5]])
        if n>=3:
            ck(eps == (1 if (n-3)%2==0 else 4), 'all-time sign regression')
            ck(z in (1,4), 'synchronized trace')
        ck(len({(eps*s+base[5])%5 for s in range(5)})==5,'five retained sources')
        if n<128:
            g = (z+2*(n.bit_count()%2))%5
            schedule.append(g)
            base = native(g,base)
            eps = (eps*(1 if g==0 else -1))%5
    ck(schedule[:3]==[0,2,4], 'actual origin-zero shot')
    histories = []
    piston_images = [[set() for _ in range(5)] for _ in range(129)]
    for s,t,a,b in product(range(5),repeat=4):
        x = (t,a,(-t-a-b)%5,b,(-s)%5,s)
        rr = []
        for n in range(129):
            ck(sum(x)%5==traces[n], 'shared trace history')
            ck(x[5]==(frames[n][0]*s+frames[n][1])%5,'source r retention')
            rr.append(str(x[5]))
            piston_images[n][s].add(x[:4])
            if n<128:
                g = (sum(x)+2*(n.bit_count()%2))%5
                ck(g==schedule[n], 'shared generator history')
                x = native(g,x)
        histories.append({'preparation':[s,t,a,b], 'r_history':''.join(rr)})
    ck(all(len(piston_images[n][s])==125 for n in range(129) for s in range(5)),
       'each conditional receiver remains injective')

    Pi = [[Q(i==j)-Q(1,5) for j in range(5)] for i in range(5)]
    U = [[Pi[i][s] for i in range(5)] for s in range(5)]
    H = U[1:]
    P0 = [[Q(5,4)*U[0][i]*U[0][j] for j in range(5)] for i in range(5)]
    P1 = [[Pi[i][j]-P0[i][j] for j in range(5)] for i in range(5)]
    Ps = [P0,P1]
    ck(qmm(P0,P0)==P0 and qmm(P1,P1)==P1, 'repeatable target projectors')
    ck(qmm(P0,P1)==[[0]*5 for _ in range(5)], 'exclusive target branches')
    erasers = [[[ks(Q(1,5),kj(k*(i-j))) for j in range(5)] for i in range(5)]
               for k in range(5)]
    for k,l,i,j in product(range(5),repeat=4):
        val = ksum(km(erasers[k][i][t],erasers[l][t][j]) for t in range(5))
        ck(val==(erasers[k][i][j] if k==l else ZERO), 'spectral projector products')
    for i,j in product(range(5),repeat=2):
        ck(ksum(R[i][j] for R in erasers)==(ONE if i==j else ZERO),'eraser completeness')

    def erase(k,x):
        return [[ks(x[t],erasers[k][i][t]) for t in range(5)] for i in range(5)]
    def correction(k,y):
        return [[km(kj(k*t),y[i][t]) for t in range(5)] for i in range(5)]
    def receiver(P,y):
        return [[ksum(ks(P[t][j],y[i][j]) for j in range(5)) for t in range(5)]
                for i in range(5)]
    def flat(y):
        return [a for row in y for a in row]
    def reduced_outer(y,z):
        return [[ksum(km(y[i][a],kc(z[i][b])) for i in range(5))
                 for b in range(5)] for a in range(5)]

    branches = {}
    recoveries = {}
    for k in range(5):
        for h,x in enumerate(H):
            y = erase(k,x)
            expected = [[ks(x[t]/5,kj(k*(i-t))) for t in range(5)] for i in range(5)]
            ck(y==expected,'actual erasure contraction')
            z = correction(k,y)
            ck(z==[[ks(x[t]/5,kj(k*i)) for t in range(5)] for i in range(5)],'phase correction')
            recoveries[k,h] = z
            ck(kinner(flat(z),flat(z))==ks(sum(a*a for a in x)/5,ONE),'uniform branch norm')
            for o,P in enumerate(Ps):
                w = receiver(P,z)
                px = qmv(P,x)
                ck(w==[[ks(px[t]/5,kj(k*i)) for t in range(5)] for i in range(5)],'instrument branch')
                branches[k,o,h] = w
        for o,P in enumerate(Ps):
            for i,j in product(range(4),repeat=2):
                target = sum(a*b for a,b in zip(H[i],qmv(P,H[j])))/5
                ck(kinner(flat(branches[k,o,i]),flat(branches[k,o,j]))==ks(target,ONE),'effect pullback')

    for i,j in product(range(4),repeat=2):
        no_correct = [reduced_outer(erase(k,H[i]),erase(k,H[j])) for k in range(5)]
        for a,b in product(range(5),repeat=2):
            got = ksum(A[a][b] for A in no_correct)
            ck(got==ks(H[i][a]*H[j][b] if a==b else 0,ONE),'unread phase dephasing')
        for o,P in enumerate(Ps):
            rho = [reduced_outer(branches[k,o,i],branches[k,o,j]) for k in range(5)]
            left,right = qmv(P,H[i]),qmv(P,H[j])
            for a,b in product(range(5),repeat=2):
                ck(ksum(A[a][b] for A in rho)==ks(left[a]*right[b],ONE),'complete post-state on all dyads')
    for o,p in product(range(2),repeat=2):
        ck(qmm(Ps[o],Ps[p])==(Ps[o] if o==p else [[0]*5 for _ in range(5)]), 'ordered repeat test')

    counts = {'zero':0,'supported':0,'zero_low':0,'zero_high':0}
    for v in product(range(-2,3),repeat=4):
        x = [sum(Q(v[i])*H[i][s] for i in range(4)) for s in range(5)]
        m = sum(a*a for a in x)
        w = [sum(a*a for a in qmv(P,x)) for P in Ps]
        ck(w[0]==Q(sum(v)**2,20) and sum(w)==m,'rational QDD comparison')
        if m==0:
            counts['zero'] += 1
            ck(x==[0]*5 and w==[0,0],'ZERO_SUPPORT no division')
            continue
        counts['supported'] += 1
        ck(w[0]>=0 and w[1]>=0 and sum(a/m for a in w)==1,'algebraic weight normalization')
        for o,P in enumerate(Ps):
            if w[o]==0:
                counts['zero_low' if o==0 else 'zero_high'] += 1
                ck(qmv(P,x)==[0]*5,'NO_BRANCH')
            else:
                px = qmv(P,x)
                rho = [[a*b/w[o] for b in px] for a in px]
                ck(qmm(rho,rho)==rho and sum(rho[i][i] for i in range(5))==1,'pure branch state')
    constraints = [[H[i][s]*H[j][s] for s in range(5)] for i,j in product(range(4),repeat=2)]
    ck(rank(constraints)==5, 'diagonal compression injective')
    raw_support = sum(a!=0 for a in U[0])
    erased_support = sum(a!=ZERO for a in flat(erase(0,U[0])))
    ck((raw_support,erased_support)==(5,25),'native support obstruction')
    # Exact receiver map and zero-tag witnesses, not physical trial outcomes.
    witnesses = []
    for v in ((1,1,1,1),(1,0,0,0),(1,-1,0,0),(0,0,0,0)):
        x = [sum(Q(v[i])*H[i][s] for i in range(4)) for s in range(5)]
        m = sum(a*a for a in x)
        ws = [sum(a*a for a in qmv(P,x)) for P in Ps]
        witnesses.append({'v':list(v),'mass':str(m),'weights':[str(w) for w in ws],
                          'normalized':None if m==0 else [str(w/m) for w in ws]})
    common = {'tail_frames':frames,'tail_trace':traces,'tail_generators':schedule,
              'P0':[[str(a) for a in row] for row in P0],
              'P1':[[str(a) for a in row] for row in P1],
              'eraser_coefficients':['1/5']*5,'minimum_rank_one_outcomes':5,
              'diagonal_compression_rank':5,'support_before_after':[raw_support,erased_support],
              'witnesses':witnesses,'regression_counts':counts,'poststate':'P_o rho P_o',
              'native_measurement':'NOT_PROVIDED'}
    Path('COMMON.json').write_text(json.dumps(common,sort_keys=True,indent=2)+'\n')
    Path('DETAILS.json').write_text(json.dumps({'assertions':N,'histories':histories},sort_keys=True,indent=2)+'\n')
    print('NATIVE 625 preparations, 128 ticks: retained source and injective receiver PASS')
    print('ERASURE five C5 spectral branches: exact recovery coefficient 1/5 PASS')
    print('CONDITIONAL QDD ten branches: effects and all post-state dyads PASS')
    print('MINIMAL rank-one outcomes 5; native support boundary 5 -> 25')
    print('EXACT ASSERTIONS',N)
    print('NON-CANONICAL L1; erasure, phase correction, terminal measurement are ADDED')


if __name__=='__main__':
    main()
