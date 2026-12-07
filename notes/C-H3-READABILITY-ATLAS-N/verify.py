#!/usr/bin/env python3
"""Exact pair-mask atlas on the pinned H3 material reader."""
import sys
sys.dont_write_bytecode=True
import hashlib
import importlib.util
from pathlib import Path
from itertools import product, combinations
from functools import cache
from math import comb

ROOT=Path(__file__).resolve().parents[2]
source=ROOT/"probes/P-H3-P7-QUINTIC-MATERIAL-READER-1/verify.py"
assert hashlib.sha256(source.read_bytes()).hexdigest()=="3e72d9e8a8b832b16cad3d1b2c2d4d137d858911a13fd91b8fd35fcb1379606c"
spec=importlib.util.spec_from_file_location("source_reader",source)
p=importlib.util.module_from_spec(spec);sys.modules[spec.name]=p;spec.loader.exec_module(p)
h=p.h
H=cache(h.h)
Q=cache(h.scalar_account)
FAMILIES=("W","M","H","HM","Q","HS")
HEADER="Q\tcut\tread\tN\tbase1\tbase2\tglobal_classes\tglobal_mark\tglobal_literal\tglobal1\tglobal2\treceiver_classes\treceiver_mark\treceiver_literal\treceiver1\treceiver2\tmark_counts\tliteral_counts\tmax1\tmax2\tmin_mark\twitness"

def dim(rows,n):
    basis={}
    for row in rows:
        a=[x%5 for x in row[:n]]
        for i in range(n):
            if not a[i]:continue
            if i in basis:
                b=basis[i];z=a[i]
                a=[(x-z*y)%5 for x,y in zip(a,b)]
            else:
                z=pow(a[i],3,5)
                basis[i]=[x*z%5 for x in a]
                break
    return len(basis)

def features(start):
    u=tuple(x%5 for x in h.sub(start[4],p.PHI))
    return u+tuple((u[i]*u[j])%5 for i in range(4) for j in range(i,4))

def reading(words,family):
    if family=="W":return words
    if family=="M":return words[:2]
    norms=tuple(H(w) for w in words)
    if family=="H":return norms
    if family=="HM":return norms[:2]
    if family=="Q":return tuple(Q(a) for a in norms)
    assert family=="HS"
    return h.ring_sum(norms)

def run():
    print(HEADER)
    stock=p.receiver()
    for budget,stocks in ((10,(p.ONE,)),(192,p.STOCKS[1:]),(262,(h.scale(8,p.ONE),))):
        keys=list(product(stocks,range(5),(False,True)))
        starts=[p.prepare(stock,b,n,s) for b,n,s in keys]
        marks=[p.phase(f) for f in starts]
        assert marks==[p.MARKS[n] for b,n,s in keys]
        assert len(set(starts))==len(starts)
        assert all(p.ledger(f).q==82523+budget for f in starts)
        hs=[]
        for f in starts:
            cuts=[f]
            for s in p.walk(f,1,20):cuts.extend((s.pre_b,s.full))
            hs.append(cuts)
        N=len(starts);fs=list(map(features,starts))
        pairs=list(combinations(range(N),2))
        diffs=[tuple((a-b)%5 for a,b in zip(fs[i],fs[j])) for i,j in pairs]
        mask_all=(1<<len(pairs))-1
        mask_mark=sum(1<<k for k,(i,j) in enumerate(pairs) if marks[i]!=marks[j])
        bases=(dim(diffs,4),dim(diffs,14))
        @cache
        def score(mask):
            missing=mask_all^mask
            rows=[];nonfirst=set()
            while missing:
                b=missing & -missing;k=b.bit_length()-1;missing^=b
                rows.append(diffs[k]);nonfirst.add(pairs[k][1])
            return N-len(nonfirst),int(mask&mask_mark==mask_mark),int(mask==mask_all),bases[0]-dim(rows,4),bases[1]-dim(rows,14)
        for ci,fields in enumerate(zip(*hs)):
            cut="0" if ci==0 else ("C" if ci%2 else "B")+str((ci+1)//2)
            for fam in FAMILIES:
                masks=[]
                for cell in range(48):
                    v=[reading(f[4*cell:4*cell+4],fam) for f in fields]
                    masks.append(sum(1<<k for k,(i,j) in enumerate(pairs) if v[i]!=v[j]))
                glob=0
                for m in masks:glob|=m
                g=score(glob);r=score(masks[39])
                if fam=="W":assert g[2]==1
                if cut=="B16" and fam=="M":assert r[1]==int(budget!=262)
                mc=[];lc=[];m1=[];m2=[];best=None
                for width in (1,2,3):
                    counts={}
                    for ix in combinations(range(48),width):
                        m=0
                        for i in ix:m|=masks[i]
                        counts[m]=counts.get(m,0)+1
                        if best is None and m&mask_mark==mask_mark:best=ix
                    assert sum(counts.values())==comb(48,width)
                    stats=[(score(m),n) for m,n in counts.items()]
                    mc.append(sum(s[1]*n for s,n in stats))
                    lc.append(sum(s[2]*n for s,n in stats))
                    m1.append(max(s[3] for s,n in stats));m2.append(max(s[4] for s,n in stats))
                minimum=str(len(best)) if best else (">3" if g[1] else "NONE")
                print("\t".join(map(str,(budget,cut,fam,N,*bases,*g,*r,",".join(map(str,mc)),",".join(map(str,lc)),",".join(map(str,m1)),",".join(map(str,m2)),minimum,",".join(map(str,best or ()))))))

if __name__=="__main__":run()
