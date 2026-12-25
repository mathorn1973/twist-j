#!/usr/bin/env python3
"""#1002 independent affine/group-ring path. A. M. Thorn, Apache-2.0.
NON-CANONICAL. No import of audit.py or predecessor programs.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

COUNT = 0
Z = (F(0),)*5
O = (F(1),F(0),F(0),F(0),F(0))


def test(value):
    global COUNT
    COUNT += 1
    if not value:
        raise AssertionError(('crosscheck',COUNT))


def canonical(a):
    return tuple(x-a[4] for x in a)


def plus(a,b):
    return canonical([x+y for x,y in zip(a,b)])


def scalar(q,a):
    return tuple(q*x for x in a)


def times(a,b):
    v = [F(0)]*5
    for i,j in product(range(5),repeat=2):
        v[(i+j)%5] += a[i]*b[j]
    return canonical(v)


def star(a):
    return canonical([a[(-i)%5] for i in range(5)])


def root(t):
    return canonical([F(i==t%5) for i in range(5)])


def summation(values):
    out = Z
    for a in values:
        out = plus(out,a)
    return out


def lift(A):
    return [[scalar(v,O) for v in row] for row in A]


def multiply(A,B):
    C = [[Z for _ in B[0]] for _ in A]
    for i in range(len(A)):
        for k in range(len(B)):
            if A[i][k]==Z:
                continue
            for j in range(len(B[0])):
                if B[k][j]!=Z:
                    C[i][j] = plus(C[i][j],times(A[i][k],B[k][j]))
    return C


def adjoint(A):
    return [[star(A[j][i]) for j in range(len(A))] for i in range(len(A[0]))]


def kronecker(A,B):
    return [[times(a,b) for a in ra for b in rb] for ra in A for rb in B]


def unit(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def qm(A,B):
    return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]


def elimination_rank(A):
    rows = [list(map(F,r)) for r in A]
    pivots = []
    for j in range(len(rows[0])):
        p = len(pivots)
        i = next((i for i in range(p,len(rows)) if rows[i][j]),None)
        if i is None:
            continue
        rows[p],rows[i] = rows[i],rows[p]
        d = rows[p][j]
        rows[p] = [a/d for a in rows[p]]
        for i in range(len(rows)):
            if i!=p:
                d = rows[i][j]
                rows[i] = [a-d*b for a,b in zip(rows[i],rows[p])]
        pivots.append(j)
        if len(pivots)==len(rows):
            break
    return len(pivots)


def main():
    affines = []
    offsets = [(0,0,0,0,0,0),(0,0,0,0,0,0),(2,1,2,1,1,0),
               (2,1,3,4,1,1),(2,1,3,4,2,1)]
    for g in range(5):
        A = [[0]*7 for _ in range(7)]
        A[6][6] = 1
        perm = (1,0,3,2,4,5) if g==0 else (2,3,0,1,4,5) if g in (1,2) else tuple(range(6))
        for i,j in enumerate(perm):
            A[i][j] = 1 if g==0 else -1
            A[i][6] = offsets[g][i]
        if g==2:
            A[1][5],A[3][5] = 1,-1
        affines.append(A)
    cumulative = [[int(i==j) for j in range(7)] for i in range(7)]
    matrices,frames,traces,letters = [],[],[],[]
    for n in range(129):
        matrices.append(cumulative)
        frames.append([(cumulative[5][5]-cumulative[5][4])%5,cumulative[5][6]%5])
        z = sum(row[6] for row in cumulative[:6])%5
        traces.append(z)
        if n<128:
            g = (z+2*(bin(n).count('1')%2))%5
            letters.append(g)
            cumulative = [[a%5 for a in row] for row in qm(affines[g],cumulative)]
    for s,t,a,b in product(range(5),repeat=4):
        initial = [t,a,(-t-a-b)%5,b,(-s)%5,s,1]
        state = initial[:]
        for n in range(129):
            expected = [sum(a*b for a,b in zip(row,initial))%5 for row in matrices[n]]
            test(state==expected)
            test(state[5]==(frames[n][0]*s+frames[n][1])%5)
            if n<128:
                g = (sum(state[:6])+2*(bin(n).count('1')%2))%5
                test(g==letters[n])
                state = [sum(a*b for a,b in zip(row,state))%5 for row in affines[g]]

    Id = unit(5)
    Pi = [[Id[i][j]-F(1,5) for j in range(5)] for i in range(5)]
    B = [[Pi[i][j] for j in range(1,5)] for i in range(5)]
    low = [F(4),F(-1),F(-1),F(-1),F(-1)]
    P0 = [[a*b/20 for b in low] for a in low]
    P1 = [[Pi[i][j]-P0[i][j] for j in range(5)] for i in range(5)]
    Ps = [P0,P1]
    W = [[F(i==5*s+s) for s in range(5)] for i in range(25)]
    Gamma = lift(qm(W,B))
    S = [[int(i==(j+1)%5) for j in range(5)] for i in range(5)]
    powers = [Id]
    for _ in range(4):
        powers.append(qm(S,powers[-1]))
    erasers = []
    for k in range(5):
        R = [[summation(scalar(powers[t][i][j]/5,root(k*t)) for t in range(5))
              for j in range(5)] for i in range(5)]
        erasers.append(R)
        test(multiply(R,R)==R and adjoint(R)==R)
        test(sum(R[i][i][0] for i in range(5))==1)
    for i,j in product(range(5),repeat=2):
        test(summation(R[i][j] for R in erasers)==(O if i==j else Z))

    branches = {}
    uncorrected = {}
    for k,R in enumerate(erasers):
        E = multiply(kronecker(R,lift(Id)),Gamma)
        uncorrected[k] = E
        phase = [[root(k*i) if i==j else Z for j in range(5)] for i in range(5)]
        corrected = multiply(kronecker(lift(Id),phase),E)
        wanted = [[scalar(B[t][h]/5,root(k*s)) for h in range(4)]
                  for s in range(5) for t in range(5)]
        test(corrected==wanted)
        for o,P in enumerate(Ps):
            result = multiply(kronecker(lift(Id),lift(P)),corrected)
            branches[k,o] = result
            q = qm(P,B)
            test(result==[[scalar(q[t][h]/5,root(k*s)) for h in range(4)]
                          for s in range(5) for t in range(5)])
            gram = qm(list(map(list,zip(*B))),qm(P,B))
            test(multiply(adjoint(result),result)==lift([[a/5 for a in row] for row in gram]))
    for h,l in product(range(4),repeat=2):
        for i,j in product(range(5),repeat=2):
            raw = summation(times(uncorrected[k][5*s+i][h],star(uncorrected[k][5*s+j][l]))
                            for k in range(5) for s in range(5))
            test(raw==scalar(B[i][h]*B[j][l] if i==j else 0,O))
            for o,P in enumerate(Ps):
                result = summation(times(branches[k,o][5*s+i][h],star(branches[k,o][5*s+j][l]))
                                   for k in range(5) for s in range(5))
                left,right = qm(P,B)[i][h],qm(P,B)[j][l]
                test(result==scalar(left*right,O))
    for o,p in product(range(2),repeat=2):
        test(qm(Ps[o],Ps[p])==(Ps[o] if o==p else [[0]*5 for _ in range(5)]))
    # Independent effect/minimality constraint basis e_i-e_0.
    D = [[F(s==i)-F(s==0) for s in range(5)] for i in range(1,5)]
    rank = elimination_rank([[D[i][s]*D[j][s] for s in range(5)] for i,j in product(range(4),repeat=2)])
    test(rank==5)
    u0 = [[F(a,5)] for a in (4,-1,-1,-1,-1)]
    gx = lift(qm(W,u0))
    ex = multiply(kronecker(erasers[0],lift(Id)),gx)
    support = [sum(r[0]!=Z for r in gx),sum(r[0]!=Z for r in ex)]
    test(support==[5,25])
    counts = {'zero':0,'supported':0,'zero_low':0,'zero_high':0}
    for v in product(range(-2,3),repeat=4):
        s = sum(v)
        mass = sum(a*a for a in v)-F(s*s,5)
        weights = [F(s*s,20),sum(a*a for a in v)-F(s*s,4)]
        test(sum(weights)==mass and min(weights)>=0)
        if mass==0:
            counts['zero'] += 1
        else:
            counts['supported'] += 1
            counts['zero_low'] += int(weights[0]==0)
            counts['zero_high'] += int(weights[1]==0)
    witnesses = []
    for v in ((1,1,1,1),(1,0,0,0),(1,-1,0,0),(0,0,0,0)):
        s = sum(v)
        mass = sum(a*a for a in v)-F(s*s,5)
        weights = [F(s*s,20),sum(a*a for a in v)-F(s*s,4)]
        witnesses.append({'v':list(v),'mass':str(mass),'weights':[str(w) for w in weights],
                          'normalized':None if mass==0 else [str(w/mass) for w in weights]})
    common = {'tail_frames':frames,'tail_trace':traces,'tail_generators':letters,
              'P0':[[str(a) for a in row] for row in P0],
              'P1':[[str(a) for a in row] for row in P1],
              'eraser_coefficients':['1/5']*5,'minimum_rank_one_outcomes':5,
              'diagonal_compression_rank':rank,'support_before_after':support,
              'witnesses':witnesses,'regression_counts':counts,'poststate':'P_o rho P_o',
              'native_measurement':'NOT_PROVIDED'}
    Path('CHECK_COMMON.json').write_text(json.dumps(common,sort_keys=True,indent=2)+'\n')
    Path('CHECK_DETAILS.json').write_text(json.dumps({'assertions':COUNT,'method':'affine matrices and cyclic group ring'},sort_keys=True,indent=2)+'\n')
    print('AFFINE all 625 preparations through 128 ticks PASS')
    print('GROUP-RING spectral erasers and ten Kronecker branches PASS')
    print('DENSITY all 16 dyads: corrected QDD instruments, uncorrected dephasing PASS')
    print('DIAGONAL rank 5; native support 5 -> 25')
    print('EXACT ASSERTIONS',COUNT)
    print('NON-CANONICAL L1; conditional operations, not physical measurement')


if __name__=='__main__':
    main()
