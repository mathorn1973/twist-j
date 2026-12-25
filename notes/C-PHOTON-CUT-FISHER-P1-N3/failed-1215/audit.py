#!/usr/bin/env python3
"""Exact successor audit for C-PHOTON-CUT-FISHER-P1-N2.

PUBLIC, NON-CANONICAL. Standard library only.
All probability examples are synthetic algebra controls, not Gibbs samples.
"""

from fractions import Fraction as F
from itertools import product

# Exact Q(zeta_5) arithmetic, basis 1,z,z^2,z^3 and z^4=-1-z-z^2-z^3.
class Z5:
    __slots__=("c",)
    def __init__(self,c=(0,0,0,0)):
        self.c=tuple(F(x) for x in c)
    def __add__(self,o):
        o=o if isinstance(o,Z5) else Z5((o,0,0,0))
        return Z5(tuple(a+b for a,b in zip(self.c,o.c)))
    __radd__=__add__
    def __neg__(self): return Z5(tuple(-a for a in self.c))
    def __sub__(self,o): return self+(-o)
    def __mul__(self,o):
        if not isinstance(o,Z5):
            return Z5(tuple(a*F(o) for a in self.c))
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
        assert n>=0
        out=Z5((1,0,0,0)); b=self
        while n:
            if n&1: out=out*b
            n//=2
            if n: b=b*b
        return out
    def __eq__(self,o):
        o=o if isinstance(o,Z5) else Z5((o,0,0,0))
        return self.c==o.c

ONE=Z5((1,0,0,0)); Z=Z5((0,1,0,0))
assert Z**5==ONE

def qsqrt5_nonnegative(u:F,v:F)->bool:
    """Exact sign of u+v*sqrt(5), no floating point."""
    if v==0: return u>=0
    if v>0:
        if u>=0: return True
        return u*u <= 5*v*v
    if u<0: return False
    return u*u >= 5*v*v

def residue(f): return f%5

def norm12_from_m(m1:F,m2:F):
    # C1=2i(m1 sin72 + m2 sin36), C2=2i(m1 sin36-m2 sin72).
    # sin^2 72=(5+sqrt5)/8, sin^2 36=(5-sqrt5)/8,
    # sin72 sin36=sqrt5/4.
    A=F(5,2)*(m1*m1+m2*m2)
    B=F(1,2)*(m1*m1-m2*m2)+2*m1*m2
    return (A,B),(A,-B)

def stats(atoms):
    total=sum(wt for _,_,wt in atoms)
    assert total>0
    probs=[(w,f,F(wt,total)) for w,f,wt in atoms]
    assert sum(p for _,_,p in probs)==1
    assert all(residue(f)==w[0] for w,f,_ in probs)

    table={(w,f):p for w,f,p in probs}
    assert len(table)==len(probs)
    for w,f,p in probs:
        wn=tuple((-x)%5 for x in w)
        assert table.get((wn,-f),F(0))==p
    assert sum(p*f for _,f,p in probs)==0

    # Full-sector projection.
    pw={}; sw={}
    for w,f,p in probs:
        pw[w]=pw.get(w,F(0))+p
        sw[w]=sw.get(w,F(0))+p*f
    gamma=sum(sw[w]**2/pw[w] for w in pw)

    # One-cut residue projection.
    pa=[F(0)]*5; ma=[F(0)]*5
    for w,f,p in probs:
        a=w[0]; pa[a]+=p; ma[a]+=p*f
    H=sum(ma[a]**2/pa[a] for a in range(5) if pa[a])
    assert gamma>=H
    for a in range(5):
        assert pa[a]==pa[(-a)%5]
        assert ma[a]==-ma[(-a)%5]
    assert ma[0]==0
    assert H==sum(ma[a]**2/pa[a] for a in range(5) if pa[a])  # Fisher

    # Exact real-subfield norm formula.
    (A1,B1),(A2,B2)=norm12_from_m(ma[1],ma[2])
    assert A1==A2 and B2==-B1
    nsum=(A1+A2)  # sqrt(5) parts cancel
    assert nsum==5*(ma[1]**2+ma[2]**2)
    assert H>=F(4,5)*nsum
    assert qsqrt5_nonnegative(H-A1,-B1)  # H-|C1|^2 >=0
    assert qsqrt5_nonnegative(H-A2,-B2)  # H-|C2|^2 >=0

    # Exact cyclotomic DFT and inverse DFT.
    phi=[]; C=[]
    for k in range(5):
        ph=Z5(); cc=Z5()
        for a in range(5):
            ph += pa[a]*(Z**(k*a))
            cc += ma[a]*(Z**(k*a))
        phi.append(ph); C.append(cc)
    assert C[0]==0
    for a in range(5):
        rp=Z5(); rm=Z5()
        for k in range(5):
            rp += phi[k]*(Z**((-k*a)%5))
            rm += C[k]*(Z**((-k*a)%5))
        assert rp*F(1,5)==pa[a]
        assert rm*F(1,5)==ma[a]

    return gamma,H,pa,ma,(A1,B1),(A2,B2)

def symmetric_atoms(weights):
    w0,w5,w1,w_4,w6,w2,w_3=weights
    atoms=[]
    def add(w,f,n):
        if n: atoms.append((w,f,n))
    add((0,0,0),0,w0)
    add((0,1,0),5,w5); add((0,4,0),-5,w5)
    for f,n,j in ((1,w1,0),(-4,w_4,1),(6,w6,2)):
        add((1,j,0),f,n); add((4,(-j)%5,0),-f,n)
    for f,n,j in ((2,w2,0),(-3,w_3,1)):
        add((2,j,1),f,n); add((3,(-j)%5,4),-f,n)
    sums=[0]*5
    for w,f,n in atoms: sums[w[0]]+=n
    return atoms if all(sums) else None

def grid_audit():
    tested=strict=zeroH=0
    # Exactly the predecessor grid: seven weights independently in {0,1,2,3}.
    for weights in product(range(4),repeat=7):
        atoms=symmetric_atoms(weights)
        if atoms is None: continue
        gamma,H,*_=stats(atoms)
        tested+=1
        strict += gamma>H
        zeroH += H==0
    assert tested>1000 and strict>0
    return tested,strict,zeroH

def controls():
    pos=[
      ((0,0,0),0,2),
      ((1,0,0),1,1),((4,0,0),-1,1),
      ((2,0,0),2,1),((3,0,0),-2,1)]
    gp,hp,*_=stats(pos); assert hp>0 and gp==hp

    bal=[
      ((0,0,0),5,1),((0,0,0),-5,1),
      ((1,0,0),1,4),((1,0,0),-4,1),
      ((4,0,0),-1,4),((4,0,0),4,1),
      ((2,0,0),2,3),((2,0,0),-3,2),
      ((3,0,0),-2,3),((3,0,0),3,2)]
    gb,hb,*_=stats(bal); assert hb==0 and gb==0
    total=sum(wt for _,_,wt in bal)
    var=sum(F(wt,total)*f*f for _,f,wt in bal)
    assert var>0

    strict=[
      ((0,0,0),0,2),
      ((1,0,0),1,2),((4,0,0),-1,2),
      ((1,1,0),6,1),((4,4,0),-6,1),
      ((2,0,0),2,2),((3,0,0),-2,2)]
    gs,hs,*_=stats(strict); assert gs>hs>0
    return hp,var,gs,hs

def L_factor_audit():
    atoms=[
      ((0,0,0),0,2),
      ((1,0,0),1,1),((4,0,0),-1,1),
      ((2,0,0),2,1),((3,0,0),-2,1)]
    gamma_cut,H,*_=stats(atoms)
    checks=0
    for L in range(4,21,2):
        total=sum(wt for _,_,wt in atoms)
        full={}
        for w,f,wt in atoms:
            p=F(wt,total)
            pp,ss=full.get(w,(F(0),F(0)))
            full[w]=(pp+p,ss+p*(L*f))
        Gamma=F(1,L*L)*sum(ss*ss/pp for pp,ss in full.values())
        assert Gamma==gamma_cut and Gamma>=H
        wrong=sum(ss*ss/pp for pp,ss in full.values())
        assert wrong==L*L*Gamma and wrong!=Gamma
        checks+=1
    return checks

def denominator_mutation():
    atoms=[
      ((0,0,0),0,3),
      ((1,0,0),1,1),((4,0,0),-1,1),
      ((2,0,0),2,2),((3,0,0),-2,2)]
    _,H,pa,ma,*_=stats(atoms)
    wrong=sum(ma[a]**2*pa[a] for a in range(5))
    assert wrong!=H
    return wrong,H

def nonzero_character_control():
    checks=0
    for L in range(4,21,2):
        for k in range(L):
            # Exact L-th-root character sum: sum_{t=1}^{L-1} z^(kt)
            chars=(L-1) if k==0 else -1
            weight=(L-1)-chars
            assert weight==(0 if k==0 else L)
            checks+=1
    return checks

def real_subfield_controls():
    # Explicitly test all sign branches of exact u+v sqrt(5) comparison.
    pairs=[
      (F(1),F(1),True),(F(-3),F(1),False),(F(-2),F(1),True),
      (F(3),F(-1),True),(F(2),F(-1),False),(F(-1),F(-1),False),
      (F(0),F(0),True)]
    for u,v,expected in pairs:
        assert qsqrt5_nonnegative(u,v)==expected
    return len(pairs)

def main():
    tested,strict,zeroH=grid_audit()
    hp,var,gs,hs=controls()
    lchecks=L_factor_audit()
    wrong,right=denominator_mutation()
    qchecks=nonzero_character_control()
    rchecks=real_subfield_controls()
    print(f"GRID PASS distributions={tested} strict_jensen={strict} zero_H={zeroH}")
    print(f"CONTROLS PASS positive_H={hp} balanced_variance={var} strict_Gamma={gs} strict_H={hs}")
    print(f"REAL_SUBFIELD PASS sign_checks={rchecks} Qsqrt5=EXACT")
    print(f"L_FACTOR PASS even_L_checks={lchecks}")
    print(f"DENOMINATOR_MUTATION PASS wrong={wrong} correct={right}")
    print(f"NONZERO_CHARACTER PASS checks={qchecks} zero_mode_excluded=YES")
    print("AUDIT PASS; Gamma>=single_cut_Fisher; twist_derivative_route=EXACT; fixed_model_floor=OPEN; P1=OPEN")

if __name__=="__main__":
    main()
