#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NON-CANONICAL. The shortest full return experiment and the two uses of 41."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd
from pathlib import Path
import argparse
import runpy

import check as law
from check import (zero, one, J, I, rho, j, roots, add, sub, neg, mul,
                   times, half, power_j, require)
from events import histories, z, turn, finest
from event_codes import phase_codes, ev, norm, cube, sigma
from one_run import full, basic, w
from local import first


def dot(words):
    out = zero
    for a in words:
        out = add(out,a)
    return out


def read(grid, ny):
    # The rail and the two original phases are fixed in this reading.
    # Distances are unoriented. At length four the second site occurs once.
    y = dot(grid[r][2] for r in {1,ny-1})
    z2 = dot(grid[r][2] for r in {2,ny-2})
    d = half(sub(*grid[0][:2]))
    D = half(sub(y,z2))
    f = mul(d,D)
    return (add(D,f),sub(D,f)), D, d


def torus():
    all_rows = set()
    for nx,ny,p in product((2,4),(4,6,8),range(2)):
        steps = full(basic(36),nx,ny,p,82)
        cuts = []
        for t,(g,tag,_) in enumerate(steps):
            pair,D,d = read(g,ny)
            a = half(add(*g[0][2:]))
            k = t%41//10+1
            if k == 5:
                require(not tag and pair==(zero,zero) and a==times(2,one))
            else:
                l = (t%41%10+1)//2
                require(tag and D==mul(sub(one,power_j(2*k)),power_j(2*l)))
                gain = J if k in (1,4) else I
                require(d==(gain if not (t%41)%2 else one) and a==w(k))
            cuts.append((g[0],pair))
        require(len(cuts)==82 and cuts[:41]==cuts[41:])
        all_rows.add(tuple(cuts[:41]))
    require(len(all_rows)==1)
    sequence, = all_rows
    return list(zip(*sequence))


def factors(s,n):
    return [(s+s)[t:t+n] for t in range(len(s))]


def lengths(s):
    positions = direction = None
    for n in range(1,len(s)+1):
        words = set(factors(s,n))
        if positions is None and len(words)==len(s):
            positions = n
        if direction is None and all(v[::-1] not in words for v in words):
            direction = n
    return positions, direction


def clocks(local):
    require(len(set(local))==9)
    material = tuple(first(cell[0]) for cell in local)
    harmony = tuple(a in (2,3) for a in material)
    for line,expected in [(local,(9,10)), (material,(20,None)), (harmony,(40,None))]:
        require(lengths(line)==expected)
        n = expected[0]
        require(finest([factors(line,n-1)])[1]==1 and finest([factors(line,n)])[1]==41)
    print("known launch: site 9/10, material 20/no direction, harmony 40/no direction")
    rows = [tuple(tuple(mul(a,x) for x in r[:2])+tuple(mul(b,x) for x in r[2:])
                  for r in local) for a,b in product(roots,repeat=2)]
    for n in (9,10,11):
        paths = [factors(path,n) for path in rows]
        windows = {v for s in paths for v in s}
        require(all(v[::-1] not in windows for v in windows)==(n>=10))
        if n==10:
            require(any(paths[i][0]==paths[k][30] for i in range(10) for k in range(10)))
            _,_,labels = finest(paths)
            require(all(len({labels[i,t] for t in range(41)})==1 for i in range(100)))
        if n==11:
            require(len(windows)==4100)
    print("unknown signed phases: direction 10, launch and local time 11")


def projection(pairs):
    samples,_ = histories(False)
    live = {(a,b):z(a,b) for path in samples for a,b,t,_ in path if t}
    codes = phase_codes(live)
    train = pairs[:-1]
    require(len(set(train))==40 and set(train)<set(live) and pairs[-1]==(zero,zero))
    phases = [live[r] for r in train]
    moves = []
    for i,x in enumerate(phases):
        y = phases[(i+1)%40]
        require(turn(x)==y or turn(y)==x)
        moves.append(1 if turn(x)==y else -1)
    require(moves==([1,-1]*4+[1,1])*4)
    endpoints = tuple(r for i,r in enumerate(train) if i%10 in (0,9))
    target = tuple((a,b) for a,b,t,_ in samples[0] if t)
    require(tuple(map(live.get,endpoints))==tuple(map(live.get,target)))
    require(all(endpoints!=tuple((a,b) for a,b,t,_ in seq if t) for seq in samples))
    print("40 of 60 active pairs, coarse quarter turns",Counter(moves))
    forward = []
    adjacent = []
    for (r,a,b),labels in codes.items():
        seq = [(ev(v,r,41)*a+ev(e,r,41)*b)%41 for v,e in pairs]
        require(sorted(seq)==list(range(41)) and seq[-1]==0)
        require(all(labels[v]==ph for v,ph in zip(seq,phases)))
        for k in range(4):
            x = 10*k
            for e in range(1,5):
                gain = 1-pow(r,e,41)
                if seq[x]*gain%41==seq[x+9]:
                    forward.append((r,k+1,e))
                if seq[x]*gain%41==seq[x+1]:
                    adjacent.append((r,k+1,e))
    require(sorted(forward)==[(10,1,4),(10,4,4)] and not adjacent)
    print("complete block difference test",sorted(forward),"adjacent",adjacent)


def block_test(local):
    # Count the holds of one centre from the actual site.
    centres = [half(add(*r[2:])) for r in local]
    starts = [i for i,a in enumerate(centres) if a!=centres[i-1]]
    holds = [centres[s:t] for s,t in zip(starts,starts[1:]+[len(local)])]
    m, = {len(seq) for seq in holds[:-1]}
    require(len(holds)==5 and len(holds[-1])==1 and m==10)
    require(dot(centres[t] for t in starts)==times(5,one))
    u = [sub(seq[0],one) for seq in holds]
    require(all(mul(rho,x)==y for x,y in zip(u,u[1:]+u[:1])))
    delta = sub(times(m,one),rho)
    for i in range(4):
        require(sub(dot(sub(a,one) for a in holds[i]),u[i+1])==mul(delta,u[i]))
    size = norm(delta)
    period = len(local)
    require(size == sum(m**e for e in range(5)) and size%period==0)
    rest = size//period
    r = m**3%size
    require(ev(rho,r,size)==m and pow(m,5,size)==1)
    require(gcd(size,norm(sub(one,rho)))==1)
    require(gcd(period,sum((m//2)**e for e in range(5)))==1)
    print("block length, period, quotient, kernel",m,period,size,rest)
    print("j at full precision and in the two factors",r,r%period,r%rest)
    Jb = add(one,mul(rho,rho))
    Lb = sub(one,mul(rho,cube(rho)))
    A = sub(mul(Lb,sub(times(3,one),Jb)),times(2,one))
    B = sub(one,cube(Lb))
    require(mul(A,B)==mul(Jb,delta) and norm(A)==period and norm(B)==rest)
    require((ev(cube(Lb),r,period),ev(cube(Lb),r,rest))==(2,1))
    require((period,rest)==(41,271))
    require(sigma(sub(times(m,one),j))==delta)
    require(ev(sub(times(m,one),j),r,period)!=0)
    print("conjugate cube split and idle obstruction: OK")


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--canon",type=Path,help="v121 H3 verifier")
    args = cli.parse_args()
    if args.canon:
        law.baseline = runpy.run_path(str(args.canon))
    law.pair = lru_cache(maxsize=None)(law.pair)
    law.collision = lru_cache(maxsize=None)(law.collision)
    local,pairs = torus()
    clocks(local)
    projection(pairs)
    block_test(local)
    print("OK")


if __name__=="__main__":
    main()
