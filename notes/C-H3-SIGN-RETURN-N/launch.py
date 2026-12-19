#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""First activation and first centre change. NON-CANONICAL, Python 3.10+."""
import argparse
import runpy
from functools import lru_cache
from itertools import count, product
from math import isqrt
from pathlib import Path

import check as law
from check import one, neg, zero, rho, add, sub, q, times, half, even, require
from arrows import gaps, ideals, remainder
from event_codes import ev
from orbit41 import torus


def at_launch(w):
    # The other three inputs at X are 1, -1 and zero, all facing zero.
    inputs = (one, neg(one), w, zero)
    mid = tuple(law.pair(x, zero)[0] for x in inputs)
    return law.collision(mid)[1]


def trials(w):
    limit = q(w)
    m = isqrt(2 * limit)
    pool = {v+(0,):at_launch(v+(0,)) for v in product(range(-m,m+1),repeat=4)
            if q(v) <= limit}
    shell = {x:b for x,b in pool.items() if q(x)==limit}
    require({v for v,b in pool.items() if b} == {law.mul(w,r) for r in law.roots})
    require({b for b in pool.values()}=={0,1})
    print("bounded price, equal price, active",len(pool),len(shell),sum(shell.values()))
    return pool, shell


def safe(code, cases):
    active = {code(x) for x in cases if cases[x]}
    return all(cases[x] or code(x) not in active for x in cases)


def record():
    rows,_ = torus()
    initial = rows[-1][2]
    require(at_launch(initial) == 1)
    u = [sub(half(add(*row[2:])),half(half(initial))) for row in rows]
    m = next(i for i,v in enumerate(u) if v!=u[0])
    require(u[0]==rho and u[m]==law.mul(rho,rho) and min(gaps(u))==m)
    return initial,u,m


def splits(u, length):
    differences = {}
    for a in range(1,length):
        if 2*a==length:
            continue
        x = sub(law.sum_words(u[:a]),law.sum_words(u[a:length]))
        differences[a] = x
    return differences


def survey(w, u, m, shell):
    # Allow every congruence on O respecting translation and J.
    exact = splits(u,m+1)
    prior = set(x for n in range(3,m+1) for x in splits(u,n).values())
    free = set(x for i in range(len(u)) for x in splits(u[i:]+u[:i],m+1).values())
    minima = {}
    winners = []
    tested = 0
    for n in count(2):
        for H in ideals(n):
            tested += 1
            def label(v):
                return remainder(v[:4],H)
            act = safe(label,shell)
            origin = label(w)
            gate = all(even(v) or label(v)!=origin for v in shell)
            cuts = [a for a,x in exact.items() if not any(label(x))]
            early = bool(cuts) or any(not any(label(x)) for x in prior)
            modes = {
                "cut":bool(cuts),
                "B":act,
                "C at actual label":gate,
                "B + direction":act and m in gaps([label(x) for x in u]),
                "B + free start":act and any(not any(label(x)) for x in free),
                "B + earlier end allowed":act and early,
                "B + earlier end + empty control":act and early and origin!=label(zero),
                "C at actual label + cut":gate and bool(cuts),
                "B + cut":act and bool(cuts),
            }
            for title,ok in modes.items():
                if ok:
                    minima.setdefault(title,n)
            if modes["B + cut"]:
                winners.append((n,H,cuts))
        if winners:
            break
    print("tested kernels",tested,"minima",minima,"winners",winners)
    return tested,minima,winners


def all_sizes(w,u,m,pool,shell):
    results = []
    for a,x in splits(u,m+1).items():
        r = 2*a-m
        require(x == sub(times(r,rho),law.mul(rho,rho)))
        require(not even(x) and not at_launch(add(w,x)))
        phi = sum(r**k for k in range(5))
        for n in range(2,phi+1):
            if phi%n:
                continue
            def label(v):
                return ev(v,r**3,n)
            require(label(x)==0)
            if not safe(label,shell):
                require(any(not even(v) and label(v)==label(w) for v in shell))
                continue
            labels = {label(v) for v in shell}
            pairs = {(label(v),even(v)) for v in shell}
            both = len(labels)==len(pairs)
            require(both == (len(labels)==len(shell)))
            results.append((n,a,m+1-a,r,both,safe(label,pool)))
    return sorted(results)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--canon",type=Path)
    args = parser.parse_args()
    if args.canon:
        law.baseline = runpy.run_path(str(args.canon))
    law.pair = lru_cache(None)(law.pair)
    law.collision = lru_cache(None)(law.collision)
    w,u,m = record()
    pool,shell = trials(w)
    tested,minimum,winners = survey(w,u,m,shell)
    census = all_sizes(w,u,m,pool,shell)
    print("size, left, right, rho, transfer too, upper price bound",census)
    (size,H,cuts), = winners
    require(tested==89 and size==census[0][0]==271 and cuts==[m]==[10])
    require(list(minimum.values()) and len(minimum)==9)
    require([minimum[key] for key in ("cut","B","C at actual label","B + direction",
            "B + free start","B + earlier end allowed","B + earlier end + empty control",
            "C at actual label + cut","B + cut")]==[5,121,16,121,121,256,271,271,271])
    require([row[0] for row in census]==[271,341,1111,1555,3641,4681,11111])
    require([row[0] for row in census if row[4]]==[1111,3641,4681,11111])
    require([row[0] for row in census if row[5]]==[4681,11111])
    require(all(ev(v,187,size)==0 for v in H) and len(shell)==210 and len(pool)==1811)
    v = (0,4,3,2,0)
    require(ev(v,16,41)==4 and not shell[v])
    x,y = (-4,-4,-2,-4,0),(2,2,-1,-2,0)
    require(ev(x,187,size)==ev(y,187,size)==149 and even(x) and not even(y))
    require(not shell[x] and not shell[y])
    z = (2,3,1,1,0)
    require(q(z)==13 and ev(z,187,size)==4 and not pool[z])
    print("OK")


if __name__ == "__main__":
    main()
