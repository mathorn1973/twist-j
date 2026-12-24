#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# NON-CANONICAL · L1 · exploratory check with prior result exposure.
"""Select the two counts from actual row equalities, with failure controls."""
import argparse
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path
import runpy

import check as law
from check import (zero, one, rho, add, sub, mul, neg, times, half, require)
from one_run import basic, full
from orbit41 import dot
from event_codes import norm, sigma, ev
from events import histories


def power(x,n):
    v = one
    for _ in range(n):
        v = mul(v,x)
    return v


def divide(a,b):
    """Exact divisibility in the integral basis, via product of conjugates."""
    n = norm(b)
    require(n>0)
    c = b
    u = one
    for _ in range(3):
        c = sigma(c)
        u = mul(u,c)
    require(mul(b,u)==times(n,one))
    prod = mul(a,u)
    if any(x%n for x in prod):
        return None
    q = tuple(x//n for x in prod)
    require(mul(b,q)==a)
    return q


def signature(history):
    return tuple(history[i]==history[l] for i in range(len(history)) for l in range(i))


def possibilities(signatures):
    # Each bit is a choice on an actually occurring equality pattern.
    active = sorted(set(signatures))
    out = {}
    for subset in product((False,True),repeat=len(active)):
        table = dict(zip(active,subset))
        counted = tuple(i+1 for i,s in enumerate(signatures) if table[s])
        if counted:
            out[counted] = table
    return out


def inputs(nx,ny,p):
    steps = full(basic(36),nx,ny,p,82)
    local = tuple(g[0] for g,_,_ in steps)
    require(len(local)==82 and local[:41]==local[41:])
    current = []
    for g,tag,_ in steps[:41]:
        x = half(add(*g[0][2:]))
        y = half(dot(g[d][2] for d in {1,ny-1,2,ny-2}))
        require(add(x,y)==times(2,one) and bool(tag)==(y!=zero))
        current.append((y,x,half(sub(x,y))))
    firsts = [i for i,r in enumerate(current) if r!=current[i-1]]
    output = []
    for i,(a,b) in enumerate(zip(firsts,firsts[1:])):
        outside,centre,u = current[a]
        require(current[a:b]==[current[a]]*(b-a))
        require(current[b][2]==mul(u,rho))
        rules = []
        for length in (1,2,3):
            pats = [signature(tuple(local[t-k] for k in reversed(range(length)))) for t in range(a,b)]
            choices = possibilities(pats)
            rules.append(tuple(sorted(choices)))
        output.append((outside,centre,u,current[b][2],tuple(rules)))
    require(len(output)==4 and current[-1]==(zero,times(2,one),one))
    return tuple(output)


def phi(m):
    return sum(m**e for e in range(5))


def admitted(block,n,counts):
    outside,centre,u,v,_ = block
    both = []
    for factor in outside,centre:
        delta = sub(one,power(factor,n))
        require(norm(delta)>0)
        both.append([m for m in counts if norm(delta)>1 and
                     divide(sub(times(m,u),v),delta) is not None])
    return both


def solve(blocks):
    lens = [len(block[-1][0][0]) for block in blocks]
    require(len(set(lens))==1 and lens[0]>0)
    size = lens[0]
    for block in blocks:
        require(block[-1]==blocks[0][-1])
    counts = [[len(word) for word in options] for options in blocks[0][-1]]
    require([sorted(c) for c in counts]==[[10],[10],[2,8,10]])
    print("occurrences at lengths 1, 2, 3",counts)
    print("subsets at length three",blocks[0][-1][-1])
    # Lower bounds on both conjugate lengths of 1-rho.
    require(5-2*Fraction(7,6)**2>0 and (5-2*Fraction(7,6)**2)**2 > 5)
    require(0 < 2*Fraction(19,10)**2-5 and (2*Fraction(19,10)**2-5)**2<5)
    limit = 1
    while ((Fraction(7,6)**limit-1)*(Fraction(19,10)**limit-1))**2 <= phi(size):
        limit += 1
    print("first excluded tail exponent",limit)
    require(limit==7)
    solutions = [[],[],[]]
    free = []
    for n in range(1,limit):
        controls = []
        for k,block in enumerate(blocks,1):
            a,b = admitted(block,n,range(1,size+1))
            controls.append((a,b))
            for m,l in product(a,b):
                result = n,k,m,l
                free.append(result)
                for i,vals in enumerate(counts):
                    if m in vals and l in vals:
                        solutions[i].append(result)
        sizes = [norm(sub(one,power(g,n))) for g in blocks[0][:2]]
        print("n, quotient sizes, possible counts",n,sizes,controls)
    require(solutions==[[],[],[(3,4,10,8)]])
    require(free==[(2,1,2,9),(2,2,8,3),(2,3,4,4),(3,4,10,8)])
    require(admitted(blocks[1],2,[8])[0]==[8] and admitted(blocks[1],3,[2])[1]==[2])
    print("joint solutions for the three lengths",solutions)
    return solutions[-1][0]


def order(a,p):
    return next(i for i in range(1,p) if pow(a,i,p)==1)


def consequences(blocks,solution):
    n,k,m,l = solution
    outside,centre,u,v,_ = blocks[k-1]
    g = tuple(mul(u,sub(one,power(x,n))) for x in (outside,centre))
    require(all(norm(z)>1 for z in g))
    # Repeated application of the same admitted pair transport.
    out = g
    for _ in range(k):
        out = law.pair(*out)
    require(out==(one,sub(neg(one),times(6,power(u,3)))))
    require(out[1]!=law.reduce5(law.bar(out[1])))
    a = sub(one,power(outside,n))
    b = sub(one,power(centre,n))
    f = divide(sub(times(m,one),rho),a)
    h = divide(sub(times(l,one),rho),b)
    require(f==(3,1,3,2,0) and h==(3,1,-3,-2,0))
    require([norm(x) for x in (a,f,b,h)]==[271,41,31,151])
    print("selected defects and complementary factors",[(x,norm(x)) for x in (a,f,b,h)])
    for i,block in enumerate(blocks,1):
        x,y,z,_,_ = block
        pair0 = mul(z,sub(one,power(x,3))),mul(z,sub(one,power(y,3)))
        tmp = pair0
        for _ in range(i):
            tmp = law.pair(*tmp)
        require(tmp==(one,sub(neg(one),times(6,power(z,3)))))
        require((norm(pair0[0]),norm(pair0[1]))==(norm(a),norm(b)))
    print("restored unit and orientation in each of the four pair calculations")
    # Extra erasure allows a common order of 30 already in the first block.
    require(order(1-8,31)==order(1+2,31)==30)
    require(8**5%31==2**5%31==1)
    require(norm(sub(one,power(blocks[0][0],30)))>31)
    require(norm(sub(one,power(blocks[0][1],30)))>31)


def memory(solution):
    _,_,m,l = solution
    samples,_ = histories(False)
    raw = {}
    for i,seq in enumerate(samples):
        for w,c,t,_ in seq:
            if not t:
                continue
            g = 0 if c==zero else 1 if i<10 else -1
            v = half(add(w,c))
            x = sum(k*a for k,a in enumerate(v))%5
            s = g if x in (1,4) else -g
            require(raw.setdefault((w,c),(s,g))==(s,g))
    require(len(raw)==60)
    for length,prime in ((l,31),(l,151),(m,41),(m,271)):
        r = pow(length,3,prime)
        require(pow(r,2,prime)==length and pow(r,5,prime)==1)
        good = [set() for _ in range(4)]
        for a,b in [(1,i) for i in range(prime)]+[(0,1)]:
            com = [{} for _ in range(4)]
            for (w,c),(s,g) in raw.items():
                code = (a*ev(w,r,prime)+b*ev(c,r,prime))%prime
                for d,y in zip(com,(s,s*g,g,(w,c))):
                    d.setdefault(code,set()).add(y)
            for out,d in zip(good,com):
                if all(len(y)==1 for y in d.values()):
                    out.add((a,b))
        if prime in (31,41):
            require(good[0]=={(0,1)} and not good[2])
        if prime in (151,271):
            require((1,length**2%prime) in good[3])
        sizes = tuple(map(len,good))
        require(sizes=={31:(1,0,0,0),151:(90,80,74,72),
                        41:(1,2,0,0),271:(205,195,188,186)}[prime])
        print("count, prime, j, directions for S, Delta H, Omega, exact",length,prime,r,sizes)


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--canon",type=Path)
    args = cli.parse_args()
    if args.canon:
        law.baseline = runpy.run_path(str(args.canon))
    law.pair = lru_cache(maxsize=None)(law.pair)
    law.collision = lru_cache(maxsize=None)(law.collision)
    cases = {inputs(nx,ny,p) for nx,ny,p in product((2,4),(4,6,8),range(2))}
    blocks, = cases
    solution = solve(blocks)
    consequences(blocks,solution)
    memory(solution)
    print("OK")


if __name__=="__main__":
    main()
