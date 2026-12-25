#!/usr/bin/env python3
"""#1001 independent matrix path, NOT blind confirmation. Apache-2.0.
A. M. Thorn. No imports from the other audit or its predecessors.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

N = 0


def check(ok):
    global N
    N += 1
    if not ok:
        raise AssertionError(f'matrix assertion {N}')


def identity(n):
    return [[F(i==j) for j in range(n)] for i in range(n)]


def transpose(A):
    return [list(r) for r in zip(*A)]


def mul(A,B):
    return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]


def matvec(A,v):
    return [sum(a*b for a,b in zip(r,v)) for r in A]


def kron(A,B):
    return [[a*b for a in rowA for b in rowB] for rowA in A for rowB in B]


def subtract(A,B):
    return [[a-b for a,b in zip(r,s)] for r,s in zip(A,B)]


def times(t,A):
    return [[t*a for a in r] for r in A]


def reduced(A):
    A = [list(map(F,r)) for r in A]
    pivots = []
    for j in range(len(A[0])):
        n = len(pivots)
        p = next((i for i in range(n,len(A)) if A[i][j]),None)
        if p is None:
            continue
        A[n],A[p] = A[p],A[n]
        t = A[n][j]
        A[n] = [x/t for x in A[n]]
        for i in range(len(A)):
            if i!=n:
                t = A[i][j]
                A[i] = [x-t*y for x,y in zip(A[i],A[n])]
        pivots.append(j)
        if len(pivots)==len(A):
            break
    return A,pivots


def main():
    # Homogeneous affine matrices constructed without coordinate step functions.
    maps = []
    offsets = [(0,0,0,0,0,0),(0,0,0,0,0,0),(2,1,2,1,1,0),
               (2,1,3,4,1,1),(2,1,3,4,2,1)]
    for g in range(5):
        A = [[0]*7 for _ in range(7)]
        A[6][6] = 1
        permutation = (1,0,3,2,4,5) if g==0 else (2,3,0,1,4,5) if g in (1,2) else range(6)
        for i,j in enumerate(permutation):
            A[i][j] = 1 if g==0 else -1
            A[i][6] = offsets[g][i]
        if g==2:
            A[1][5] = 1
            A[3][5] = -1
        maps.append(A)
    full = mul(maps[4],mul(maps[2],maps[0]))
    def actual(x):
        y = list(x)+[1]
        for bit in (0,1,1):
            g = (sum(y[:6])+2*bit)%5
            y = [a%5 for a in matvec(maps[g],y)]
        return tuple(y[:6])
    def compose(x):
        return tuple(a%5 for a in matvec(full,list(x)+[1])[:6])
    n0 = 0
    for five in product(range(5),repeat=5):
        x = five+((-sum(five))%5,)
        check(actual(x)==compose(x))
        n0 += 1
    permutations = [None]*25
    seen = set()
    raw = []
    for s,t,a,b in product(range(5),repeat=4):
        x = (t,a,(-t-a-b)%5,b,(-s)%5,s)
        y = actual(x)
        recovered = ((y[5]-1)%5,(y[3]-3)%5,(y[2]-1)%5,y[0])
        check(recovered==(s,(t+s)%5,a,b))
        seen.add(y)
        if a==b==0:
            permutations[5*s+t]=5*recovered[0]+recovered[1]
            if t==0:
                raw.append({'s':s,'input':x,'output':y})
    check(len(seen)==625 and sorted(permutations)==list(range(25)))
    C = [[F(permutations[j]==i) for j in range(25)] for i in range(25)]
    check(mul(transpose(C),C)==identity(25))
    W = [[row[5*j] for j in range(5)] for row in C]
    M = [[F(1,5)]*5 for _ in range(5)]
    P = subtract(identity(5),M)
    Gamma = mul(W,P)
    check(mul(transpose(Gamma),Gamma)==P)
    projectors = [kron(M,P),kron(P,M),kron(P,P)]
    images = [mul(K,Gamma) for K in projectors]
    for i,ratio in enumerate((F(1,5),F(1,5),F(3,5))):
        check(mul(transpose(images[i]),images[i])==times(ratio,P))
        for j in range(i):
            check(mul(transpose(images[i]),images[j])==[[0]*5 for _ in range(5)])
    check([[sum(A[i][j] for A in images) for j in range(5)] for i in range(25)]==Gamma)
    check(mul(kron(M,M),Gamma)==[[0]*5 for _ in range(25)])
    R = matvec(mul(kron(P,P),W),[1]*5)
    check(sum(a*a for a in R)==4)

    # Native generated matrices supply the full local-source augmentation constraint.
    constraint = []
    for source in range(1,5):
        for out_t in range(5):
            constraint.append([sum(C[5*out_s+out_t][5*source+j]-C[5*out_s+out_t][j]
                                   for out_s in range(5)) for j in range(5)])
    rr,piv = reduced(constraint)
    check(len(piv)==4)
    check(matvec(constraint,[1]*5)==[0]*20)

    # Companion powers, with traces obtained from the multiplication matrices.
    J = [[0,0,0,-1],[1,0,0,-1],[0,1,0,-1],[0,0,1,-1]]
    powers = [identity(4)]
    for _ in range(5):
        powers.append(mul(J,powers[-1]))
    check(powers[5]==identity(4))
    traces = [sum(A[i][i] for i in range(4)) for A in powers[:5]]
    check(traces==[4,-1,-1,-1,-1])
    Kgram = [[traces[(i-j)%5]/5 for j in range(4)] for i in range(4)]
    X = [[powers[(i+a*j)%5][r][0] for i in range(4) for j in range(4)]
         for a in range(1,5) for r in range(4)]
    check(len(reduced(X)[1])==16)
    target_gram = times(F(1,5),kron(identity(4),Kgram))
    check(mul(transpose(X),mul(target_gram,X))==kron(Kgram,Kgram))
    roots = [[A[r][0] for r in range(4)] for A in powers[:5]]
    tensors = [[a*b for a in x for b in x] for x in roots]
    Rk = [sum(t[i] for t in tensors) for i in range(16)]
    check(matvec(X,Rk)==[0]*12+[5,0,0,0])
    corr = [[t[i]-Rk[i]/5 for i in range(16)] for t in tensors]
    for s in range(5):
        wanted = sum((roots[(a*s)%5] for a in (2,3,4)),[])+[0]*4
        check(matvec(X,corr[s])==wanted)

    # Independently solve all rational sharp-effect coefficient equations in Q4.
    B = [[P[i][j] for j in range(1,5)] for i in range(5)]
    equations = [[B[s][i]*B[s][j] for s in range(5)]+[F(1,20)]
                 for i in range(4) for j in range(4)]
    solved,pivots = reduced(equations)
    check(pivots==list(range(5)))
    solution = [solved[i][-1] for i in range(5)]
    check(solution==[F(5,4),0,0,0,0])
    for row in equations:
        check(sum(a*b for a,b in zip(row[:5],solution))==row[5])
    common = {'active_permutation':permutations,'rectangle_states':len(seen),'X0_states':n0,
              'sector_ratios':['1/5','1/5','3/5'],'relation_norm_squared':'4',
              'Xi_matrix':[[str(a) for a in r] for r in X],
              'sharp_effect_coefficients':[str(a) for a in solution],
              'ready_invariant_dimension':5-len(piv),'raw_witnesses':raw}
    Path('CHECK_COMMON.json').write_text(json.dumps(common,sort_keys=True,indent=2)+'\n')
    Path('CHECK_DETAILS.json').write_text(json.dumps({'checks':N,'constraint_rank':len(piv),
                                                    'effect_pivots':pivots},sort_keys=True,indent=2)+'\n')
    print('AFFINE native shot and 625-state Cartesian factor PASS')
    print('KRONECKER centered sectors: 1/5,1/5,3/5; exact reconstruction')
    print('CYCLOTOMIC companion tensor metric PASS; Xi rank16')
    print('READY constraint rank4; sharp detector coefficients 5/4,0,0,0,0')
    print('EXACT ASSERTIONS',N)
    print('NON-CANONICAL L1; same-session matrix cross-check only')


if __name__=='__main__':
    main()
