#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# NON-CANONICAL · L1 · exploratory check with prior result exposure.
"""Two different minimum memories for signs of one comparison. Python 3.10+."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import gcd
from pathlib import Path
import argparse
import runpy

import check as law
from check import (require, add, sub, half, mul, times, one, zero, rho, I, J,
                   roots, K, L, power_j)
from event_codes import ev, norm, sweep, split, inert, decode
from events import histories
from observer import ell
from local import fourth
from orbit41 import torus, dot
from seed import trace


def chi(a):
    return (0,1,-1,-1,1)[a%5]


def compare(v,f):
    q0,r0 = fourth(ell(v))
    q1,r1 = fourth(ell(f))
    return q1*r0+r1*q0, r1*q0-q1*r0


def sample(all_starts):
    values = {}
    phases = roots if all_starts else (one,)
    total = 0
    for G,a,b in product((J,I),phases,roots):
        src = times(2,mul(G,a)),times(-2,mul(G,a)),times(4,b),zero
        for bit in range(2) if all_starts else (0,):
            cuts = []
            records = trace(src,p=bit,cuts=cuts)
            last = ref = None
            for t,((clk,tag,delta,old),(_,row,_)) in enumerate(zip(records,cuts)):
                require(bool(tag)==(t<8))
                if not tag:
                    continue
                w,c = row[2:]
                pair = w,c
                before = old,sub(c,delta)
                v,f = half(add(w,c)),half(sub(w,c))
                require(v!=zero and w==clk)
                if t%2==0:
                    require(before == (times(2,v),zero))
                    ref = half(sub(*before))
                    g = G
                else:
                    require(before==last)
                    g = one
                require(ref==v and f==mul(g,v))
                S,omega = compare(ref,f)
                require(omega=={J:1,I:-1,one:0}[g] and S==chi(ell(c))==chi(ell(v))*omega)
                require(values.setdefault(pair,(v,f,S,omega))==(v,f,S,omega))
                last = pair
            total += 1
    require(len(values)==60 and total==(400 if all_starts else 20))
    require(Counter(x[3] for x in values.values())=={0:20,1:20,-1:20})
    require({x[0] for x in values.values()}=={mul(b,u) for b,u in product(roots,(K,L))})
    x,y = (add(K,L),sub(K,L)),(times(2,L),zero)
    require(values[x][1]==values[y][1] and all(values[x][i]!=values[y][i] for i in (2,3)))
    print("pre-opening references verified across",total,"starts, active pairs",len(values))
    return values


def size_from_blocks():
    rows,_ = torus()
    seq = tuple(half(add(*row[2:])) for row in rows)
    firsts = [i for i in range(len(seq)) if seq[i-1]!=seq[i]]
    runs = [seq[i:k] for i,k in zip(firsts,firsts[1:]+[len(seq)])]
    full = [s for s in runs if len(s)>1]
    base, = {len(s) for s in full}
    ds = []
    for i,s in enumerate(full):
        delta = sub(dot(sub(x,one) for x in s),sub(runs[i+1][0],one))
        ds.append(delta)
    m = sub(times(base,one),rho)
    require(len(ds)==4 and all(u==mul(m,power_j(2*(i+1))) for i,u in enumerate(ds)))
    n = norm(m)
    require(n==sum(base**k for k in range(5)) and n%len(seq)==0)
    sizes = len(seq),n//len(seq)
    require(all(all(p%a for a in range(2,p) if a*a<=p) for p in sizes))
    require(gcd(n,norm(sub(one,rho)))==1)
    print("block length, size, two primes",base,n,sizes)
    return base,sizes


def unmarked(data):
    for ix in (2,3):
        labels = {pair:row[ix] for pair,row in data.items()}
        found = {}
        for n in (11,16,31,41):
            options = inert(labels,2) if n==16 else split(labels,n)
            found[n] = sweep(labels,options,{11:48,16:17,31:128,41:168}[n])
        require(not found[11])
        if ix==2:
            require(len(found[16])==16)
            require(decode(labels.values(),[tuple(a%2 for a in c[:4]) for w,c in data]) is not None)
        else:
            require(not found[16] and not found[31] and set(found[41])=={(10,1,8),(18,1,20)})
            # Any nonzero image at index 25 has just this first digit.
            for a,b in [(1,i) for i in range(5)]+[(0,1)]:
                require(decode(labels.values(),[(a*ell(w)+b*ell(c))%5 for w,c in data]) is None)
        print("without block equality",("S","Omega")[ix-2],[(n,len(v)) for n,v in found.items()])


def joint(data):
    # Delta H = S * Omega. Asking for S and Delta H determines Omega.
    hsteps = {pair:s*o for pair,(_,_,s,o) in data.items()}
    both = {pair:(s,s*o) for pair,(_,_,s,o) in data.items()}
    require(len(set(both.values()))==5)
    for pair, (v,f,s,o) in data.items():
        pre = int(ell(v)%5 in (2,3))
        post = int(ell(f)%5 in (2,3))
        require(post-pre==hsteps[pair] and s*(post-pre)==o)
    for a,b in [(1,i) for i in range(5)]+[(0,1)]:
        require(decode(hsteps.values(),[(a*ell(w)+b*ell(c))%5 for w,c in data]) is None)
    for n,num in [(11,48),(16,17),(31,128),(41,168),(61,248)]:
        options = list(inert(data,2) if n==16 else split(data,n))
        H = sweep(hsteps,options,num)
        J0 = sweep(both,options,num)
        full = sweep({pair:pair for pair in data},options,num)
        require(set(full)==set(J0))
        require((len(H),len(J0))=={41:(10,0),61:(36,14)}.get(n,(0,0)))
        if n==61:
            require((9,1,6) in full)
        if n==41:
            require({k for k in H if k[0]==16}=={(16,1,18),(16,1,35)})
    print("Delta H, five joint answers, full pair: unmarked minima 41, 61, 61")


def directions(data,base,primes):
    for p in primes:
        r = pow(base,3,p)
        require(pow(r,2,p)==base%p and pow(r,5,p)==1 and r!=1)
        ready = {k:[] for k in ("S","Omega","DeltaH","both","exact","B1","B2","zero")}
        for a,b in [(1,i) for i in range(p)]+[(0,1)]:
            code = [(a*ev(w,r,p)+b*ev(c,r,p))%p for w,c in data]
            for k in ready:
                labels = [{"S":s,"Omega":o,"DeltaH":s*o,"both":(s,s*o),"exact":pair,
                           "B1":o==-1,"B2":o==1,"zero":o==0}[k]
                          for pair,(_,_,s,o) in data.items()]
                lut = decode(labels,code)
                if lut is not None:
                    ready[k].append((a,b,len(lut)))
        if p==primes[0]:
            require(ready["S"]==[(0,1,31)] and not ready["Omega"])
            require(ready["DeltaH"]==[(1,18,40),(1,35,40)])
            require(all(len(ready[k])==3 for k in ("B1","B2","zero")))
            # Multiplying the difference by I or J permutes two cosets.
            mu = {ev(x,r,p) for x in roots}
            J0 = ev(J,r,p)
            require(len(mu)==10 and len({J0*x%p for x in mu}|mu)==20)
            require((1+ev(I,r,p))%p in mu and (1+J0)%p in {J0*x%p for x in mu})
        else:
            require((1,base*base%p,60) in ready["exact"])
            require(len(ready["Omega"])==188 and len(ready["exact"])==186)
            require(ready["both"]==ready["exact"])
        print("marked j",r,"mod",p,"all successful directions",{k:len(v) for k,v in ready.items()})


def balanced(data):
    for initial in (-1,1):
        rows = {pair:o for pair,(v,f,s,o) in data.items() if chi(ell(v))==initial}
        require(len(rows)==30 and all(data[p][2]==initial*o for p,o in rows.items()))
        # On words of the same starting type a centre-blind code can suffice.
        a = [sub(w,c) for w,c in rows]
        for r in (2,4,8,16):
            require(pow(r,5,31)==1)
            require({ev(x,r,31) for x in a}==set(range(1,31)))
        for r in (3,4,5,9):
            require(decode(rows.values(),[ev(x,r,11) for x in a]) is None)
        require(all(all(b%2==0 for b in x) for x in a))
        require(decode(rows.values(),[ell(x) for x in a]) is None)
        require(decode(rows.values(),[ev(c,16,41) for w,c in rows]) is not None)
    print("one known initial type: S=+/-Omega, centre-blind index 31")


def translations(data):
    # At index 41 normalize the centre coefficient to +1.
    # Each cross-label pair forbids one affine equation for the other four
    # coefficients. The last two coordinates are represented by a bit set.
    p = 41
    forbidden = set()
    for (v,f,_,s),(u,g,_,t) in combinations(data.values(),2):
        if s==t:
            continue
        a,b,c,d = (e%p for e in sub(f,g)[:4])
        rhs = ev(sub(u,v),16,p)
        forbidden.add((a,b,c,d,rhs))
    @lru_cache(maxsize=None)
    def masks(c,d):
        m = [0]*p
        for u,v in product(range(p),repeat=2):
            m[(c*u+d*v)%p] |= 1<<(p*u+v)
        return m
    rows = [(a,b,rhs,masks(c,d)) for a,b,c,d,rhs in sorted(forbidden)]
    full = (1<<(p*p))-1
    for x,y in product(range(p),repeat=2):
        used = 0
        for a,b,rhs,mask in rows:
            used |= mask[(rhs-a*x-b*y)%p]
            if used==full:
                break
        require(used==full)
    enc = [((ev(v,16,p)-f[0]+f[1]-2*f[2])%p, f[0]%3) for v,f,_,_ in data.values()]
    require(len(set(enc))==len(data))
    print("arbitrary additive maps at 41 excluded",p**4,"product witness",3*p)


def other_inputs(base,primes):
    runs,_ = histories(False)
    ordered = {}
    for seq in runs:
        for i,(w,c,tag,d) in enumerate(seq):
            require(ordered.setdefault((seq[i-1][0],w),(tag,d))==(tag,d))
    require(len(ordered)==271)
    details = []
    for p in (*primes,primes[0]*primes[1]):
        groups = {}
        for (w,c),response in ordered.items():
            r = base**3%p
            k = (ev(w,r,p)+base**2*ev(c,r,p))%p
            groups.setdefault(k,set()).add(response)
        details.append((len(groups),sum(len(a)>1 for a in groups.values())))
    require(details==[(41,31),(131,40),(141,30)])
    print("same code on successive CLK pairs: occupied and ambiguous",details)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--all",action="store_true",help="both matching bits and every signed phase")
    parser.add_argument("--canon",type=Path)
    args = parser.parse_args()
    if args.canon:
        law.baseline = runpy.run_path(str(args.canon))
    law.pair = lru_cache(maxsize=None)(law.pair)
    law.collision = lru_cache(maxsize=None)(law.collision)
    data = sample(args.all)
    base,primes = size_from_blocks()
    unmarked(data)
    directions(data,base,primes)
    joint(data)
    balanced(data)
    translations(data)
    other_inputs(base,primes)
    print("OK")


if __name__ == "__main__":
    main()
