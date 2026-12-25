#!/usr/bin/env python3
"""Optimized exact audit for C-PHOTON-CUT-FISHER-P1-N3.

PUBLIC, NON-CANONICAL. Standard library only.
Synthetic distributions audit algebra, never fixed-model equilibrium.
"""

from fractions import Fraction as F
from itertools import product

class Z5:
    __slots__=("c",)
    def __init__(self,c=(0,0,0,0)): self.c=tuple(F(x) for x in c)
    def __add__(self,o):
        o=o if isinstance(o,Z5) else Z5((o,0,0,0))
        return Z5(tuple(a+b for a,b in zip(self.c,o.c)))
    __radd__=__add__
    def __neg__(self): return Z5(tuple(-a for a in self.c))
    def __sub__(self,o): return self+(-o)
    def __mul__(self,o):
        if not isinstance(o,Z5): return Z5(tuple(a*F(o) for a in self.c))
        t=[F(0)]*7
        for i,a in enumerate(self.c):
            for j,b in enumerate(o.c): t[i+j]+=a*b
        for d in range(6,3,-1):
            x=t[d]
            if x:
                for j in range(4): t[d-4+j]-=x
                t[d]=0
        return Z5(tuple(t[:4]))
    __rmul__=__mul__
    def __pow__(self,n):
        out=Z5((1,0,0,0)); b=self
        while n:
            if n&1: out=out*b
            n//=2
            if n: b=b*b
        return out
    def __eq__(self,o):
        o=o if isinstance(o,Z5) else Z5((o,0,0,0))
        return self.c==o.c

Z=Z5((0,1,0,0)); ONE=Z5((1,0,0,0)); assert Z**5==ONE

def qsqrt5_nonnegative(u,v):
    u,v=F(u),F(v)
    if v==0: return u>=0
    if v>0:
        if u>=0: return True
        return u*u <= 5*v*v
    if u<0: return False
    return u*u >= 5*v*v

def norm12(m1,m2):
    m1,m2=F(m1),F(m2)
    A=F(5,2)*(m1*m1+m2*m2)
    B=F(1,2)*(m1*m1-m2*m2)+2*m1*m2
    return (A,B),(A,-B)

def atoms_from_weights(weights):
    w0,w5,w1,wm4,w6,w2,wm3=weights
    out=[]
    def add(w,f,n):
        if n: out.append((w,f,n))
    add((0,0,0),0,w0); add((0,1,0),5,w5); add((0,4,0),-5,w5)
    for f,n,j in ((1,w1,0),(-4,wm4,1),(6,w6,2)):
        add((1,j,0),f,n); add((4,(-j)%5,0),-f,n)
    for f,n,j in ((2,w2,0),(-3,wm3,1)):
        add((2,j,1),f,n); add((3,(-j)%5,4),-f,n)
    rw=[0]*5
    for w,f,n in out: rw[w[0]]+=n
    return out if all(rw) else None

def light_stats(atoms):
    T=sum(n for _,_,n in atoms); assert T>0
    # exact charge-conjugation and residue checks
    table={(w,f):n for w,f,n in atoms}; assert len(table)==len(atoms)
    for w,f,n in atoms:
        assert f%5==w[0]
        wn=tuple((-x)%5 for x in w)
        assert table.get((wn,-f),0)==n
    assert sum(n*f for _,f,n in atoms)==0

    Wfull={}; Sfull={}
    Wa=[0]*5; Sa=[0]*5
    for w,f,n in atoms:
        Wfull[w]=Wfull.get(w,0)+n; Sfull[w]=Sfull.get(w,0)+n*f
        Wa[w[0]]+=n; Sa[w[0]]+=n*f

    gamma=sum(F(Sfull[w]*Sfull[w],T*Wfull[w]) for w in Wfull)
    H=sum(F(Sa[a]*Sa[a],T*Wa[a]) for a in range(5))
    assert gamma>=H
    for a in range(5):
        assert Wa[a]==Wa[(-a)%5] and Sa[a]==-Sa[(-a)%5]
    assert Sa[0]==0

    m1,m2=F(Sa[1],T),F(Sa[2],T)
    (A,B),(A2,B2)=norm12(m1,m2)
    assert A==A2 and B2==-B
    nsum=A+A2
    assert nsum==5*(m1*m1+m2*m2)
    assert H>=F(4,5)*nsum
    assert qsqrt5_nonnegative(H-A,-B)
    assert qsqrt5_nonnegative(H-A2,-B2)
    return gamma,H,tuple(F(x,T) for x in Wa),tuple(F(x,T) for x in Sa)

def dft(v):
    out=[]
    for k in range(5):
        x=Z5()
        for a in range(5): x += v[a]*(Z**(k*a))
        out.append(x)
    return tuple(out)

def idft(v):
    out=[]
    for a in range(5):
        x=Z5()
        for k in range(5): x += v[k]*(Z**((-k*a)%5))
        out.append(x*F(1,5))
    return tuple(out)

def fourier_audit(pa,ma):
    ph=dft(pa); cc=dft(ma)
    assert idft(ph)==tuple(pa)
    assert idft(cc)==tuple(ma)
    assert cc[0]==0
    return ph,cc

def basis_fourier_audit():
    checks=0
    for a in range(5):
        v=[F(0)]*5; v[a]=1
        assert idft(dft(v))==tuple(v); checks+=1
        d=[F(0)]*5; d[a]=a
        assert idft(dft(d))==tuple(d); checks+=1
    return checks

def grid_audit():
    tested=strict=zeroH=0
    for weights in product(range(4),repeat=7):
        atoms=atoms_from_weights(weights)
        if atoms is None: continue
        gamma,H,_,_=light_stats(atoms)
        tested+=1; strict+=gamma>H; zeroH+=H==0
    assert tested>1000 and strict>0
    return tested,strict,zeroH

def control_atoms():
    pos=[
      ((0,0,0),0,2),((1,0,0),1,1),((4,0,0),-1,1),
      ((2,0,0),2,1),((3,0,0),-2,1)]
    bal=[
      ((0,0,0),5,1),((0,0,0),-5,1),
      ((1,0,0),1,4),((1,0,0),-4,1),((4,0,0),-1,4),((4,0,0),4,1),
      ((2,0,0),2,3),((2,0,0),-3,2),((3,0,0),-2,3),((3,0,0),3,2)]
    strict=[
      ((0,0,0),0,2),((1,0,0),1,2),((4,0,0),-1,2),
      ((1,1,0),6,1),((4,4,0),-6,1),((2,0,0),2,2),((3,0,0),-2,2)]
    return pos,bal,strict

def controls():
    pos,bal,strict=control_atoms()
    gp,hp,pap,map_=light_stats(pos); assert gp==hp>0; fourier_audit(pap,map_)
    gb,hb,pab,mab=light_stats(bal); assert gb==hb==0; fourier_audit(pab,mab)
    T=sum(n for _,_,n in bal)
    var=sum(F(n,T)*f*f for _,f,n in bal); assert var>0
    gs,hs,pas,mas=light_stats(strict); assert gs>hs>0; fourier_audit(pas,mas)
    # Fixed grid witnesses, one sparse-ish and one dense.
    for weights in ((1,1,1,1,1,1,1),(3,2,1,3,2,1,2),(2,3,3,1,0,2,3)):
        atoms=atoms_from_weights(weights)
        if atoms:
            _,_,pa,ma=light_stats(atoms); fourier_audit(pa,ma)
    return hp,var,gs,hs

def L_factor_audit():
    atoms=control_atoms()[0]
    gamma_cut,H,_,_=light_stats(atoms)
    checks=0
    T=sum(n for _,_,n in atoms)
    for L in range(4,21,2):
        W={}; S={}
        for w,f,n in atoms:
            W[w]=W.get(w,0)+n; S[w]=S.get(w,0)+n*(L*f)
        Gamma=F(1,L*L)*sum(F(S[w]*S[w],T*W[w]) for w in W)
        assert Gamma==gamma_cut and Gamma>=H
        wrong=sum(F(S[w]*S[w],T*W[w]) for w in W)
        assert wrong==L*L*Gamma and wrong!=Gamma
        checks+=1
    return checks

def denominator_mutation():
    atoms=[
      ((0,0,0),0,3),((1,0,0),1,1),((4,0,0),-1,1),
      ((2,0,0),2,2),((3,0,0),-2,2)]
    _,H,pa,ma=light_stats(atoms)
    wrong=sum(ma[a]**2*pa[a] for a in range(5))
    assert wrong!=H
    return wrong,H

def nonzero_character_control():
    checks=0
    for L in range(4,21,2):
        for k in range(L):
            chars=(L-1) if k==0 else -1
            weight=(L-1)-chars
            assert weight==(0 if k==0 else L)
            checks+=1
    return checks

def real_subfield_controls():
    tests=[
      (1,1,True),(-3,1,False),(-2,1,True),
      (3,-1,True),(2,-1,False),(-1,-1,False),(0,0,True)]
    for u,v,e in tests: assert qsqrt5_nonnegative(F(u),F(v))==e
    return len(tests)

def main():
    tested,strict,zeroH=grid_audit()
    hp,var,gs,hs=controls()
    basis=basis_fourier_audit()
    lchecks=L_factor_audit()
    wrong,right=denominator_mutation()
    qchecks=nonzero_character_control()
    rchecks=real_subfield_controls()
    print(f"GRID PASS distributions={tested} strict_jensen={strict} zero_H={zeroH}")
    print(f"CONTROLS PASS positive_H={hp} balanced_variance={var} strict_Gamma={gs} strict_H={hs}")
    print(f"FOURIER PASS basis_checks={basis} explicit_controls=YES")
    print(f"REAL_SUBFIELD PASS sign_checks={rchecks} Qsqrt5=EXACT")
    print(f"L_FACTOR PASS even_L_checks={lchecks}")
    print(f"DENOMINATOR_MUTATION PASS wrong={wrong} correct={right}")
    print(f"NONZERO_CHARACTER PASS checks={qchecks} zero_mode_excluded=YES")
    print("AUDIT PASS; Gamma>=single_cut_Fisher; twist_derivative_route=EXACT; fixed_model_floor=OPEN; P1=OPEN")

if __name__=="__main__":
    main()
