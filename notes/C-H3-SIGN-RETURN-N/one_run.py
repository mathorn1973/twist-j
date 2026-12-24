#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# NON-CANONICAL · L1 · exploratory check with prior result exposure.
"""Two histories of one material pair in one run of H3. Python 3.10+."""
import argparse
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from math import isqrt
from pathlib import Path
import runpy

import check as law
from check import (zero, one, roots, J, I, T, blank, add, sub, neg, mul,
                   power_j, h, q, times, even, half, require)
from local import first
from seed import transport


def pulses(axis, t):
    return t % 5 if axis == 2 else ((t-1) % 9//2+1) % 5


@lru_cache(maxsize=None)
def w(k):
    return add(one, power_j(2*k))


@lru_cache(maxsize=None)
def arrival(a, k):
    return mul(w(k), half(a)) if even(a) else a


@lru_cache(maxsize=None)
def words(bound):
    r = isqrt(2*bound)
    result = [a+(0,) for a in product(range(-r, r+1), repeat=4) if q(a+(0,)) <= bound]
    return tuple(sorted(result, key=q))


@lru_cache(maxsize=None)
def representative(a):
    return all(a >= mul(a, p) for p in roots)


def pairs(bound):
    # Signed phases act separately on the two pairs.
    pool = words(bound)
    for a in pool:
        if not representative(a):
            continue
        for b in pool:
            cost = q(a)+q(b)
            if cost > bound:
                break
            if cost < 4 or (a == zero and not representative(b)):
                continue
            if any(z != zero and even(z) and even(half(z)) for z in (a, b)):
                continue
            if first(a) == first(b):
                continue
            if not even(a) and not even(b) and not even(sub(a,b)):
                continue
            yield cost, a, b


def halves(pairs0, k, l):
    out = defaultdict(list)
    for cost, a, b in pairs0:
        d = sub(arrival(a, k), arrival(b, l))
        if even(d) and d != zero:
            out[h(half(d))].append((cost, a, b))
    return out


def candidates(limit):
    raw = list(pairs(limit-4))
    require(len(raw) == {20:556, 36:8312}[limit])
    print("input pairs up to signed phase", len(raw))
    @lru_cache(maxsize=None)
    def index(k, l):
        return halves(raw, k, l)
    @lru_cache(maxsize=None)
    def match(k, l):
        rows = set()
        rad = index(k,l)
        for hd, data in index(k,k).items():
            for hh in (mul(T, hd), mul(h(I), hd)):
                for cm, a, b in data:
                    for cf, c, e in rad.get(hh, ()):
                        if cm+cf <= limit:
                            rows.add((a,b,c,e))
        return rows
    for nx,ny in product((2,4), repeat=2):
        ks = {(pulses(ny,t),pulses(nx,t)) for t in range(1,46)}
        rows = set().union(*(match(k,l) for k,l in ks))
        yield nx,ny,rows




def tests(records):
    """Cuts 1 through period, including the launch again with its incoming B."""
    masks, flank = {}, {}
    for t,(x,hit) in enumerate(records):
        if not hit or (first(x[0])-first(x[1]))%5 not in (2,3):
            continue
        # At a real post-state, B1 and B2 give opposite previous balanced signs.
        key = x[:2]
        masks[key] = masks.get(key,0) | hit
        if records[t-1][0] == records[(t+1)%len(records)][0]:
            require(hit+records[(t+1)%len(records)][1] == 3)
            flank[key] = flank.get(key,0) | hit
    return 3 in masks.values(), 3 in flank.values()


class Wider(Exception):
    pass


@lru_cache(maxsize=None)
def contact(a, b):
    c,e = law.pair(a,b)
    if e != zero and even(e):
        raise Wider
    return c,e


def star(src, nx, ny):
    # x and y store partners in the coming and the other matching.
    # On a length-two axis only x is used for the corresponding rails.
    a,b,c,e = src
    x = y = blank
    records = []
    first_active = 0
    for t in range(1,10001):
        a,j = contact(a,x[0])
        b,k = contact(b,x[1])
        c,l = contact(c,x[2])
        e,m = contact(e,x[3])
        z = j,k,l,m
        if nx == ny == 2:
            x = z
        elif nx == ny == 4:
            x,y = y,z
        elif nx == 2:
            x,y = (y[0],y[1],y[2],m),z
        else:
            x,y = (j,k,l,y[3]),z
        current, tag = law.collision((a,b,c,e))
        a,b,c,e = current
        if tag and not first_active:
            first_active = t
        records.append((current,tag))
        if t%2==0 and current == src:
            require(0 < first_active <= 45 and x == blank)
            if nx == 4:
                require(y[3]==zero)
            if ny == 4:
                require(y[:3]==blank[:3])
            return records,first_active
    raise ArithmeticError("no return verified",src,nx,ny)


def full(src,nx,ny,p,horizon):
    start = (src,)+(blank,)*(nx*ny-1)
    g = start
    ledger = law.accounts(g)
    steps = []
    for t in range(1,horizon+1):
        bit = (p+t-1)%2
        mid = transport(g,nx,ny,bit)
        out,tags = law.collide(mid)
        require(law.accounts(mid)==ledger==law.accounts(out))
        require(law.collide(out)[0]==mid and transport(mid,nx,ny,bit,True)==g)
        steps.append((out,tags[0],mid[0]==g[0]))
        if not t%2 and out==start:
            return steps
        g = out
    raise ArithmeticError("no full return",src,nx,ny)


def rare(src,nx,ny):
    require(sum(map(q,src))==36 and nx!=ny)
    for axis,p in product((4,6),range(2)):
        mx = axis if nx==4 else nx
        my = axis if ny==4 else ny
        data = full(src,mx,my,p,242)
        require(len(data)==242)
        for g,_,_ in data:
            for i,cell in enumerate(g):
                if cell == blank:
                    continue
                a,b = divmod(i,my)
                require(min(a,mx-a)+min(b,my-b)<=2)
        require(not tests([(g[0],h0) for g,h0,_ in data])[1])


def lower(limit):
    counts = {(2,2):(170290,846820,34,5), (2,4):(184087,2888360,562,45),
              (4,2):(184087,2097024,210,45), (4,4):(170290,2192164,210,9)}
    for nx,ny,rows in candidates(limit):
        steps = longest = first_max = 0
        cheapest, extras = [], []
        for row in rows:
            try:
                records,start = star(row,nx,ny)
            except Wider:
                rare(row,nx,ny)
                extras.append(row)
                continue
            steps += len(records)
            longest = max(longest,len(records))
            first_max = max(first_max,start)
            low, high = tests(records)
            require(not high,nx,ny,row)
            if low and sum(map(q,row)) <= 20:
                cheapest.append(row)
        a = max(roots)
        require(cheapest == [(a,neg(a),times(2,a),times(-2,a))])
        result = len(rows),steps,longest,first_max
        if limit==36:
            require(result==counts[nx,ny] and len(extras)==int(nx!=ny))
        print("axes",nx,ny,"candidates, steps, max period, first contact",result,
              "wider",len(extras),"minimum rows",len(cheapest),flush=True)


def basic(q0,rail=2):
    if q0==20:
        return one,neg(one),times(2,one),times(-2,one)
    require(q0==36)
    out = list(blank)
    j0 = 2 if rail<2 else 0
    out[j0],out[j0+1],out[rail] = one,neg(one),times(4,one)
    return tuple(out)


def examples():
    for nx,ny,p in product((2,4,6), (2,4,6), range(2)):
        for rail in [-1,0,1,2,3]:
            src = basic(20) if rail<0 else basic(36,rail)
            long = rail>=0 and (nx if rail==3 else ny)>2
            n = 41 if long else 9
            data = full(src,nx,ny,p,2*n)
            records = [(g[0],tag) for g,tag,_ in data]
            require(len(records)==2*n and records[:n]==records[n:])
            require(tests(records)==(rail<0 or rail>=2, long and rail>=2))
            if rail in (0,1):
                continue
            for t in range(1,n+1):
                row,tag = records[t-1]
                if t==n:
                    require(row==src and not tag)
                    continue
                k,i = divmod(t-1,10 if long else 2)
                k += 1
                gain = J if k in (1,4) else I
                unit = mul(w(k),I if gain==J else J)
                require(unit in roots)
                opening = i%2==0
                d = gain if opening else one
                f = unit if opening else w(k)
                if rail<0:
                    rad = f,neg(f)
                else:
                    rad = add(w(k),f),sub(w(k),f)
                    if rail==3:
                        rad = rad[::-1]
                require(row==(d,neg(d),*rad))
                require(tag==(1 if (gain==J)==opening else 2))
                if long and i in (1,3,5,7):
                    require(data[t-1][2] and data[t][2])
                    require(records[t-2][0]==records[t][0])
    print("both signs at 20 and full returns at 36, all four rails and two matchings: OK")


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--all",action="store_true",help="entire lower bound and equality scan")
    cli.add_argument("--canon",type=Path,help="v121 H3 verifier")
    args = cli.parse_args()
    if args.canon:
        law.baseline = runpy.run_path(str(args.canon))
    law.pair = lru_cache(maxsize=None)(law.pair)
    law.collision = lru_cache(maxsize=None)(law.collision)
    examples()
    lower(36 if args.all else 20)
    print("OK")


if __name__ == "__main__":
    main()
