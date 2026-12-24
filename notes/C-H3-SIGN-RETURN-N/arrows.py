#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# NON-CANONICAL · L1 · exploratory check with prior result exposure.
"""Direction, endpoint observations and first unequal adjacent sums. Python 3.10+."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import count
from math import gcd
from pathlib import Path
import runpy

import check as law
from check import add, sub, half, one, zero, roots, power_j, require
from event_codes import ev
from orbit41 import torus, lengths
from reference import sample


def endpoints(word, lag):
    return {(a, word[(i+lag) % len(word)]) for i,a in enumerate(word)}


def oriented(pairs):
    return all((b,a) not in pairs for a,b in pairs)


def gaps(word):
    return [d for d in range(1,len(word)) if oriented(endpoints(word,d))]


def full_record(word, lag):
    # Records may wrap around more than once.
    windows = {tuple(word[(t+i) % len(word)] for i in range(lag+1))
               for t in range(len(word))}
    return all(w[::-1] not in windows for w in windows)


def playback(rows):
    centres = tuple(half(add(*r[2:])) for r in rows)
    distinct = set(centres)
    require(tuple(sum(x) for x in zip(*distinct)) == tuple(len(distinct)*a for a in one))
    u = tuple(sub(v,one) for v in centres)
    edges = [t for t,z in enumerate(u) if u[t-1]!=z]
    sizes = [v-t for t,v in zip(edges,edges[1:]+[len(u)])]
    require([u[t] for t in edges] == [power_j(2*(k+1)) for k in range(len(edges))])
    m, = set(sizes[:-1])
    require(sizes[-1]==1 and not m%2 and len(set(rows))==2*(len(sizes)-1)+1)
    for t in edges[:-1]:
        require(rows[t:t+m] == rows[t:t+2]*(m//2))
    require(lengths(rows)==(m-1,m) and lengths(u)==(m,m+1))
    require(gaps(rows)==list(range(m-1,len(rows)-m+2)))
    require(gaps(u)==[m,m+1,len(rows)-m-1,len(rows)-m])
    for d in [m-1,m]:
        changes = Counter(sum(u[(t+i)%len(u)]!=u[(t+i+1)%len(u)] for i in range(d))
                          for t in range(len(u)))
        print("lag, boundary counts",d,sorted(changes.items()))
    print("holds",sizes,"phase/direction",lengths(rows),lengths(u),"centre gaps",gaps(u))
    return u


def readout_tests(rows, receiver, u, lag):
    # First counterexample. No extra A/B bit and no material input.
    clk = tuple(ev(row[2],9,11) for row in rows)
    require(len(set(clk))==len(set(rows)) and gaps(clk)==gaps(rows))
    require(ev(law.rho,9,11)==4 and (lag+1)%11!=4)
    print("CLK mod 11",clk[::lag+1],clk[1::lag+1])
    require(len(receiver)==60)
    for p,r,a,b in [(61,-3,2,1),(271,187,1,100)]:
        require(sum(r**i for i in range(5))%p==0)
        def code(pair):
            w,c=pair
            return (a*ev(w,r,p)+b*ev(c,r,p))%p
        seq=tuple(code(row[2:]) for row in rows)
        require(len(set(seq))==len(set(rows)) and gaps(seq)==gaps(rows))
        # One unknown common signed fifth root per history, independent across replays.
        pairs={(x*ev(g,r,p)%p,y*ev(g,r,p)%p) for x,y in endpoints(seq,lag) for g in roots}
        require(oriented(pairs))
        require(len(set(map(code,receiver)))==len(receiver))
        centre=tuple(code((x,x)) for x in u)
        require(len(set(centre))==len(set(u)))
        factors={(centre[i]*pow(centre[i-1],-1,p))%p for i in range(len(u))
                 if u[i]!=u[i-1]}
        require(factors=={r*r%p})
        print("joint code",p,"centre multiplier",factors,"hidden-phase endpoint pairs",len(pairs))
    # Check all projective directions at the unmarked joint minimum.
    p=61
    exact=[]
    for r in range(2,p):
        if pow(r,5,p)!=1:
            continue
        for a,b in [(1,k) for k in range(p)]+[(0,1)]:
            def key(pair):
                return (a*ev(pair[0],r,p)+b*ev(pair[1],r,p))%p
            if len(set(map(key,receiver)))!=len(receiver):
                continue
            seq=tuple(key(row[2:]) for row in rows)
            pairs={(x*ev(g,r,p)%p,y*ev(g,r,p)%p) for x,y in endpoints(seq,lag) for g in roots}
            exact.append((r,a,b,oriented(pairs)))
    require(len(exact)==14 and [v[:3] for v in exact if v[-1]]==[(20,1,27),(58,1,31)])


# Triangular lattice basis in 1,j,j^2,j^3, one row per last nonzero coordinate.
def rotate(v):
    a,b,c,d=v
    return -d,a-d,b-d,c-d


def remainder(v,H):
    x=list(v)
    for i in range(len(H)-1,-1,-1):
        q=x[i]//H[i][i]
        if q:
            for k in range(i+1):
                x[k]-=q*H[i][k]
    return tuple(x)


def solutions(H, target, a):
    """All reduced lower coordinates x with a*x = target modulo H."""
    if not H:
        yield ()
        return
    i=len(H)-1
    d=H[i][i]
    g=gcd(d,a)
    if target[i]%g:
        return
    step=d//g
    x0=(target[i]//g * pow(a//g,-1,step))%step
    for x in range(x0,d,step):
        q=(target[i]-a*x)//d
        smaller=tuple(target[k]-q*H[i][k] for k in range(i))
        for lo in solutions(H[:-1],smaller,a):
            yield lo+(x,)


def ideals(index):
    """All j-stable sublattices at the given index, no primality assumption."""
    def grow(H,n):
        i=len(H)
        if i==4:
            if n==1 and not any(remainder(rotate(H[-1]),H)):
                yield H
            return
        for d in range(1,n+1):
            if n%d or n>d**(4-i) or (i and H[-1][i-1]%d):
                continue
            if i==0:
                yield from grow(((d,0,0,0),),n//d)
            else:
                target=rotate(H[-1])
                for x in solutions(H,target,target[i]//d):
                    yield from grow(H+(x+(d,)+(0,)*(3-i),),n//d)
    yield from grow((),index)


def discrepancies(seq):
    """Group equal differences for speed, keeping every occurrence and cut."""
    @lru_cache(maxsize=None)
    def at(length):
        result={}
        for t in range(len(seq)):
            prefix=[zero]
            for i in range(length):
                prefix.append(add(prefix[-1],seq[(t+i)%len(seq)]))
            for a in range(1,length):
                if 2*a==length:
                    continue
                diff=sub(add(prefix[a],prefix[a]),prefix[-1])
                result.setdefault(diff[:4],[]).append((t,a,length-a))
        return result
    return at


def earliest(H,pool):
    for length in count(3):
        hits=[e for v,positions in pool(length).items() if not any(remainder(v,H))
              for e in positions]
        if hits:
            return length-1,sorted(hits)


def profile(H,word,pool,raw):
    seq=tuple(remainder(x[:4],H) for x in word)
    d,hits=earliest(H,pool)
    witnesses={(seq[t],seq[(t+d)%len(seq)]) for t,_,_ in hits}
    repeats=len(witnesses)>=2
    side=len({a>b for _,a,b in hits})==1
    ends=oriented(endpoints(seq,d))
    tests={
        "centre endpoints":ends and repeats and side,
        "any lag":repeats and side,
        "either order":ends and repeats,
        "one occurrence":ends and side,
        "whole centre record":full_record(seq,d) and repeats and side,
        "full row endpoints":oriented(endpoints(raw,d)) and repeats and side,
    }
    return tests,d,hits


def search(u,raw):
    # No upper bound, target, lag, block, split or orientation in the search.
    pool=discrepancies(u)
    optimum={}
    audit=[]
    for size in count(2):
        for H in ideals(size):
            require(all(not any(remainder(rotate(v),H)) for v in H))
            tests,d,hits=profile(H,u,pool,raw)
            audit.append((size,H,d,hits))
            for key,valid in tests.items():
                if valid and optimum.setdefault(key,(size,[]))[0]==size:
                    optimum[key][1].append((H,d,hits))
        if "centre endpoints" in optimum:
            break
    return optimum,audit

def confirm(optimum,audit,u):
    for key,(size,answers) in sorted(optimum.items()):
        print(key,size,"kernels",len(answers),"lags",sorted({d for _,d,_ in answers}))
    sizes={key:(size,len(out)) for key,(size,out) in optimum.items()}
    require(sizes=={"centre endpoints":(271,2),"any lag":(31,4),
                  "either order":(80,1),"one occurrence":(121,2),
                  "whole centre record":(131,2),"full row endpoints":(121,2)},sizes)
    print("nontrivial lattices",len(audit),"first gaps",sorted(Counter(x[2] for x in audit).items()))
    require(len(audit)==89 and len({H for _,H,_,_ in audit})==len(audit))
    size,winners=optimum["centre endpoints"]
    roots_found=set()
    for H,d,hits in winners:
        r=remainder((0,1,0,0),H)[0]
        roots_found.add(r)
        require(all(ev(x,r,size)==0 for x in H))
        print("j, rho, gap, starts and splits (one-based)",r,r*r%size,d,
              [(t+1,a,b) for t,a,b in hits])
        require(d==10)
        if r*r%size==d:
            require(hits==[(t,d,1) for t in range(0,4*d,d)])
        else:
            require(hits==[(t,1,d) for t in (*range(d-1,3*d,d),4*d)])
    require(roots_found=={100,187})
    # Offset control: repeat on the actual centre, without removing its mean.
    raw=tuple(add(x,one) for x in u)
    pool=discrepancies(raw)
    for H,_,_ in winners:
        gap,hits=earliest(H,pool)
        require(gap==13 and len(hits)==1)


def scaling(u):
    # The reference collision and transport callbacks are also active here.
    from one_run import basic
    from seed import transport
    from event_codes import norm
    from itertools import product
    delta=sub(law.times(max(Counter(u).values()),one),law.rho)
    y=(3,2,1,1,0)
    z=(2,-3,-1,-1,0)
    require(law.mul(y,z)==delta)
    base=(basic(36),)+(law.blank,)*7
    def scaled(v,g):
        return tuple(tuple(law.mul(v,x) for x in r) for r in g)
    residues=[e+(0,) for e in product(range(2),repeat=4) if any(e)]
    extra=[y,z,delta]
    for v,p,r,cost in zip(extra,(41,271,11111),(16,187,1000),(234,594,3816)):
        require(norm(v)==p and ev(v,r,p)==0 and not law.even(v))
        require(18*law.q(v)==cost and all(q*q<4*p or (q*q-4*p)%5
                                         for q in range(1,law.q(v))))
    require(ev(delta,-3,61)==1)
    def mod2(v):
        return tuple(x%2 for x in v[:4])
    pairs=set()
    for v in residues:
        seq=tuple(mod2(law.mul(v,x)) for x in u)
        require(len(set(seq))==5)
        pairs.update(endpoints(seq,min(gaps(u))))
    require(oriented(pairs) and len(pairs)==30)
    for bit in range(2):
        g=base
        copies={v:scaled(v,g) for v in residues+extra}
        for tick in range(2*len(u)):
            p=(tick+bit)%2
            mid=transport(g,2,4,p)
            g,tags=law.collide(mid)
            for v,old in copies.items():
                m=transport(old,2,4,p)
                stage,labels=law.collide(m)
                require(m==scaled(v,mid) and labels==tags and stage==scaled(v,g))
                require((stage==scaled(v,base))==(g==base))
                if v==delta:
                    require(all(ev(x,1000,11111)==0 for row in stage for x in row))
                    require(all(ev(x,-3,61)==ev(w,-3,61) for r,s in zip(stage,g)
                                for x,w in zip(r,s)))
                copies[v]=stage
    print("scaled starts, matchings, ticks, mod-two endpoint pairs",len(copies),2,
          2*len(u),len(pairs))
    print("least blind scaled accounts",*(18*law.q(v) for v in extra))


def relative_phase(rows,u):
    """Raw centre and the ordered product. Remove a factor two only at T."""
    from itertools import product
    from check import mul,bar,even
    centres=tuple(half(add(*row[2:])) for row in rows)
    rot=tuple(power_j(2*k) for k in range(5))
    def red(a,m):
        return tuple(x%m for x in a)
    @lru_cache(maxsize=None)
    def digit(x):
        h=half(x) if even(x) else x
        require(not even(h))
        i,=[k for k,g in enumerate(rot) if even(sub(h,mul(g,bar(h))))]
        return i
    cells=[x+(0,) for x in product(range(4),repeat=4) if any(a%2 for a in x)]
    require(len(cells)==240)
    raw2=set()
    raw4=set()
    win2=set()
    flag=set()
    small=set()
    packed=set()
    marked=set()
    m=max(Counter(u).values())
    for v in cells:
        b=tuple(mul(v,x) for x in centres)
        for t,x in enumerate(b):
            require(even(x)==(u[t]==one))
            require((digit(x)-digit(v))%5==rot.index(u[t]))
            for d in (m-1,m):
                y=b[(t+d)%len(b)]
                w=mul(y,bar(x))
                delta=(digit(y)-digit(x))%5
                require(w!=zero and w==mul(rot[delta],bar(w)))
        low=tuple(red(x,2) for x in b)
        high=tuple(red(x,4) for x in b)
        raw2.update(endpoints(low,m))
        raw4.update(endpoints(high,m))
        win2.update((low+low)[t:t+m+1] for t in range(len(low)))
        small.update(endpoints(tuple(digit(x) for x in b),m))
        signal=tuple((x,not even(mul(v,row[3]))) for x,row in zip(low,rows))
        reduced=tuple((digit(x) if x!=zero else -1,f) for x,f in signal)
        flag.update(endpoints(signal,m-1))
        packed.update(endpoints(reduced,m-1))
        marked.update(reduced)
    require(len(raw2)==90 and len(win2)==615 and not oriented(raw2))
    require(len(win2.intersection(w[::-1] for w in win2))==30)
    require(len(raw4)==1440 and oriented(raw4))
    require(len(small)==10 and oriented(small))
    require(len(flag)==165 and oriented(flag) and len(marked)==11 and oriented(packed))
    require(len({x for x,_ in flag})==31)
    for label in marked:
        a,f=label
        if a<0:
            continue
        # The raw centre advances by rho across T. Its phase advances by rho^2.
        require((label,((a+2)%5,f)) in packed)
        require((((-1,False),label) if f else (label,(-1,False))) in packed)
    print("raw centre residues mod 2 and 4, phase pairs",len(raw2),len(raw4),len(small))
    print("centre residue with CORR flag, before and after compression",
          len({x for x,_ in flag}),len(marked))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--canon",type=Path,help="v121 H3 reference verifier")
    args=parser.parse_args()
    if args.canon:
        law.baseline=runpy.run_path(str(args.canon))
    law.pair=lru_cache(maxsize=None)(law.pair)
    law.collision=lru_cache(maxsize=None)(law.collision)
    rows,_=torus()
    u=playback(rows)
    optimum,audit=search(u,rows)
    confirm(optimum,audit,u)
    readout_tests(rows,sample(True),u,min(gaps(rows)))
    scaling(u)
    relative_phase(rows,u)
    print("OK")


if __name__=="__main__":
    main()
