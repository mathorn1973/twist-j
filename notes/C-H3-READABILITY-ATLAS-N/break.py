#!/usr/bin/env python3
"""Same-session alternative: explicit partitions and row elimination."""
import sys
sys.dont_write_bytecode = True
import importlib.util
from pathlib import Path
from itertools import combinations_with_replacement, combinations, product
from collections import Counter
from math import comb
from functools import cache
import hashlib

ROOT=Path(__file__).resolve().parents[2]
src=ROOT/"probes/P-H3-P7-QUINTIC-MATERIAL-READER-1/verify.py"
assert hashlib.sha256(src.read_bytes()).hexdigest()=="3e72d9e8a8b832b16cad3d1b2c2d4d137d858911a13fd91b8fd35fcb1379606c"
spec=importlib.util.spec_from_file_location("frozen_source",src)
p=importlib.util.module_from_spec(spec);sys.modules[spec.name]=p;spec.loader.exec_module(p)
h=p.h
norm=cache(h.h)
q=cache(h.scalar_account)
families=("W","M","H","HM","Q","HS")
header="Q\tcut\tread\tN\tbase1\tbase2\tglobal_classes\tglobal_mark\tglobal_literal\tglobal1\tglobal2\treceiver_classes\treceiver_mark\treceiver_literal\treceiver1\treceiver2\tmark_counts\tliteral_counts\tmax1\tmax2\tmin_mark\twitness"

def labels(vals):
    lookup={}
    return tuple(lookup.setdefault(v,len(lookup)) for v in vals)

def meet(parts):
    return labels(zip(*parts))

def rank(rows,dim):
    mat=[list(r[:dim]) for r in rows]
    lead=0
    for col in range(dim):
        pivot=next((i for i in range(lead,len(mat)) if mat[i][col]%5),None)
        if pivot is None:continue
        mat[lead],mat[pivot]=mat[pivot],mat[lead]
        factor=pow(mat[lead][col]%5,-1,5)
        mat[lead]=[(x*factor)%5 for x in mat[lead]]
        for k in range(lead+1,len(mat)):
            c=mat[k][col]%5
            if c:mat[k]=[(x-c*y)%5 for x,y in zip(mat[k],mat[lead])]
        lead+=1
        if lead==len(mat):break
    return lead

def feats(f):
    v=tuple((a-b)%5 for a,b in zip(f[4],p.PHI))
    return v+tuple(v[i]*v[j]%5 for i in range(4) for j in range(i,4))

def observe(f,i,name):
    w=f[4*i:4*i+4]
    if name=="W":return w
    if name=="M":return w[:2]
    ns=tuple(norm(x) for x in w)
    if name=="H":return ns
    if name=="HM":return ns[:2]
    if name=="Q":return tuple(q(x) for x in ns)
    return h.ring_sum(ns)

def run():
    print(header)
    stock=p.receiver()
    for budget,stocks in ((10,(p.ONE,)),(192,p.STOCKS[1:]),(262,(h.scale(8,p.ONE),))):
        starts=[p.prepare(stock,b,n,s) for b,n,s in product(stocks,range(5),(False,True))]
        marks=tuple(p.phase(f) for f in starts)
        assert marks==tuple(p.MARKS[n] for b,n,s in product(stocks,range(5),(False,True)))
        assert len(set(starts))==len(starts)
        histories=[]
        for start in starts:
            f=start;hist=[f];ledger=p.ledger(f)
            assert ledger.q==82523+budget
            for t in range(1,21):
                c=h.transport(f,6,(t-1)%2)
                f,ev=h.collide(c,6)
                assert p.ledger(c)==p.ledger(f)==ledger
                hist.extend([c,f])
            for t in range(20,0,-1):
                c,ev=h.collide(f,6)
                assert c==hist[2*t-1]
                f=h.transport(c,6,(t-1)%2,backward=True)
                assert f==hist[2*t-2]
            assert f==start
            histories.append(hist)
        F=tuple(map(feats,starts))
        def differences(part):
            first={};rows=[]
            for j,k in enumerate(part):
                i=first.setdefault(k,j)
                if i!=j:rows.append(tuple((a-b)%5 for a,b in zip(F[j],F[i])))
            return rows
        allrows=differences((0,)*len(F))
        bases=(rank(allrows,4),rank(allrows,14))
        for ci,fields in enumerate(zip(*histories)):
            cut="0" if ci==0 else ("C" if ci%2 else "B")+str((ci+1)//2)
            for name in families:
                cells=tuple(labels(observe(f,i,name) for f in fields) for i in range(48))
                @cache
                def score(part):
                    d={};ok=True
                    for k,m in zip(part,marks):
                        if k in d and d[k]!=m:ok=False
                        d[k]=m
                    rows=differences(part)
                    return len(d),int(ok),int(len(d)==len(F)),bases[0]-rank(rows,4),bases[1]-rank(rows,14)
                g=score(meet(cells));r=score(cells[39])
                if name=="W":assert g[2]==1
                if cut=="B16" and name=="M":assert r[1]==int(budget!=262)
                types={}
                for i,x in enumerate(cells):types.setdefault(x,[]).append(i)
                keys=tuple(types);mc=[];lc=[];m1=[];m2=[];best=None
                for width in (1,2,3):
                    marks_n=lit_n=lin=quad=total=0
                    for ids in combinations_with_replacement(range(len(keys)),width):
                        mult=Counter(ids);weight=1
                        for j,k in mult.items():weight*=comb(len(types[keys[j]]),k)
                        if not weight:continue
                        total+=weight
                        v=score(meet(tuple(keys[j] for j in mult)))
                        marks_n+=weight*v[1];lit_n+=weight*v[2]
                        lin=max(lin,v[3]);quad=max(quad,v[4])
                        if v[1]:
                            cand=tuple(sorted(i for j,k in mult.items() for i in types[keys[j]][:k]))
                            if best is None or (len(cand),cand)<(len(best),best):best=cand
                    assert total==comb(48,width)
                    mc.append(marks_n);lc.append(lit_n);m1.append(lin);m2.append(quad)
                minimum=str(len(best)) if best else (">3" if g[1] else "NONE")
                print("\t".join(map(str,(budget,cut,name,len(F),*bases,*g,*r,",".join(map(str,mc)),",".join(map(str,lc)),",".join(map(str,m1)),",".join(map(str,m2)),minimum,",".join(map(str,best or ()))))))

if __name__=="__main__":run()
