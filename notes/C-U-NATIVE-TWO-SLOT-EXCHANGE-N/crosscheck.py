#!/usr/bin/env python3
"""#994: independently assembled matrix audit, not blind confirmation.
A. M. Thorn. Apache-2.0. Standard library only. NON-CANONICAL L1.
"""
from itertools import product
from pathlib import Path
import json

CHECKS = 0


def ck(ok, label):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise AssertionError('%s at %d' % (label,CHECKS))


def mm(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col))%5 for col in zip(*b)) for row in a)


def main():
    N=6
    eye=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
    neg=lambda m:tuple(tuple(-x%5 for x in row) for row in m)
    swap=tuple(tuple(int(j==[2,3,0,1][i]) for j in range(4)) for i in range(4))
    group={eye}
    while True:
        new=group|{mm(g,h) for g in group for h in (neg(eye),neg(swap))}
        if new==group:
            break
        group=new
    ck(group=={eye,neg(eye),swap,neg(swap)},'four-element piston algebra')
    mats=[]
    offsets=[(0,0,0,0,0,0),(0,0,0,0,0,0),(2,1,2,1,1,0),
             (2,1,3,4,1,1),(2,1,3,4,2,1)]
    for g in range(5):
        perm=([1,0,3,2,4,5] if g==0 else [2,3,0,1,4,5] if g in (1,2) else list(range(N)))
        matrix=[[0]*N for _ in range(N)]
        for i,j in enumerate(perm):
            matrix[i][j]=1 if g==0 else -1
        if g==2:
            matrix[1][5]+=1
            matrix[3][5]-=1
        mats.append(tuple(tuple(x%5 for x in row) for row in matrix))
    def apply(g,x):
        return tuple((sum(a*b for a,b in zip(row,x))+c)%5 for row,c in zip(mats[g],offsets[g]))
    def native(t,x):
        return apply((sum(x)+2*t)%5,x)
    center=tuple(3*c%5 for c in offsets[3][:4])
    ck(center==(1,3,4,2),'algebraic center')
    for g in (1,3,4):
        ck(apply(g,center+(0,0))[:4]==center,'common center consistency')
        linear=tuple(row[:4] for row in mats[g][:4])
        ck(linear==(neg(swap) if g==1 else neg(eye)),'centered piston matrix')
    def pack(z,u,v,r):
        p=tuple((c+x)%5 for c,x in zip(center,u+v))
        return p+((z-sum(p)-r)%5,r)
    def raw_pair(x):
        p=tuple((a-c)%5 for a,c in zip(x[:4],center))
        return p[:2],p[2:]
    def message(w):
        if w==(0,0):
            return 0
        den=sum(w)%5
        if den not in (1,4):
            raise ValueError('outside declared code')
        return 1+(w[0]*(1 if den==1 else 4))%5
    def labels(x):
        return tuple(message(w) for w in raw_pair(x))
    enc=[(0,0)]+[(s,1-s if s<=1 else (1-s)%5) for s in range(5)]
    code=sorted(set(enc)|{tuple(-x%5 for x in w) for w in enc})
    ck(len(code)==11,'code size')
    full_sync=0
    for x in product(range(5),repeat=6):
        z=sum(x)%5
        if z not in (1,4):
            continue
        full_sync+=1
        u,v=raw_pair(x)
        for t in (0,1):
            e=int(z==1)^t
            y=native(t,x)
            before=u+v
            expected_matrix=neg(swap) if e else neg(eye)
            expected_p=tuple(sum(a*b for a,b in zip(row,before))%5 for row in expected_matrix)
            pu,pv=raw_pair(y)
            ck(pu+pv==expected_p,'full state centered matrix action')
            ck(sum(y)%5==4-3*t and y[5]==(1-e-x[5])%5,'native bus action')
    carrier=0
    for z,u,v,r in product((1,4),code,code,range(5)):
        x=pack(z,u,v,r)
        before=labels(x)
        for t in (0,1):
            after=labels(native(t,x))
            e=int(z==1)^t
            ck(after==(before[::-1] if e else before),'full code exchange')
            ck((after[::-1] if t else after)==(before[::-1] if z==1 else before),
               'packet labeling invariant')
        carrier+=1
    ck(carrier==1210,'full code carrier')
    dep=[]
    for z,t,direction,held in product((1,4),(0,1),(0,1),range(6)):
        sources=[]
        results=[]
        for s in range(5):
            a,b=(s+1,held) if direction==0 else (held,s+1)
            x=pack(z,enc[a],enc[b],0)
            sources.append(x)
            results.append(labels(native(t,x))[1-direction])
        fixed=(2,3,4,5) if direction==0 else (0,1,4,5)
        ck(len({tuple(x[k] for k in fixed) for x in sources})==1,'fixed raw receiver and bus')
        e=int(z==1)^t
        ck(results==(list(range(1,6)) if e else [held]*5),'independent message transmission')
        dep.append([z,t,direction,held,len(set(results))])
    raw=[]
    for s in range(5):
        x=tuple(a%5 for a in (1+s,4-s,4,2,0,0))
        y=native(0,x)
        ck(labels(y)==(0,s+1),'literal message transfer')
        raw.append({'s':s,'input':x,'output':y})
    words=0
    for length in range(9):
        for word in product((0,1),repeat=length):
            for eta in (0,1):
                p=eye
                phase=eta
                for t in word:
                    e=phase^t
                    p=mm(neg(swap) if e else neg(eye),p)
                    phase=t
                expected=swap if length and eta^word[-1] else eye
                if length%2:
                    expected=neg(expected)
                ck(p==expected,'word matrix endpoint')
                words+=1
    common={'center':list(center),'sync_states':full_sync,'code_states':carrier,
            'local_sign_classes':len({min(w,tuple(-a%5 for a in w))
                                      for w in product(range(5),repeat=2)}),
            'code_labels':len({message(w) for w in code}),
            'phase_table':[[z,t,int(z==1)^t,4-3*t] for z,t in product((1,4),(0,1))],
            'raw_transfer':raw,'dependency_rows':dep}
    Path('CROSSCHECK_COMMON.json').write_text(json.dumps(common,sort_keys=True,indent=2)+'\n')
    out={'common':common,'piston_algebra_size':len(group),'matrix_word_cases':words,'checks':CHECKS}
    Path('CROSSCHECK.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
    print('AFFINE MATRIX reconstruction: full synchronized states',full_sync)
    print('CODE carrier',carrier,'PURE PISTON ALGEBRA',len(group))
    print('COMPLETE matrix-word cases',words)
    print('FIXED-RAW-RECEIVER bidirectional transfer; packet labels unchanged')
    print('EXACT ASSERTIONS',CHECKS)
    print('NON-CANONICAL; same-session cross-check, not blind confirmation')


if __name__=='__main__':
    main()
