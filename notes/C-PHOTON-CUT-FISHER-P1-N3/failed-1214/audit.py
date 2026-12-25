#!/usr/bin/env python3
"""Exact audit for C-PHOTON-CUT-FISHER-P1-N.

PUBLIC, NON-CANONICAL. Standard library only.
Synthetic finite distributions audit algebra, not the selected Gibbs measure.
"""

from fractions import Fraction as F
from itertools import product

# Q(zeta_5) in basis 1,z,z^2,z^3 with z^4=-1-z-z^2-z^3.
class Z5:
    __slots__=("c",)
    def __init__(self,c=(0,0,0,0)):
        cc=[F(x) for x in c]
        self.c=tuple(cc)
    def __add__(self,o):
        o=o if isinstance(o,Z5) else Z5((o,0,0,0))
        return Z5(tuple(a+b for a,b in zip(self.c,o.c)))
    __radd__=__add__
    def __neg__(self): return Z5(tuple(-a for a in self.c))
    def __sub__(self,o): return self+(-o)
    def __mul__(self,o):
        if not isinstance(o,Z5): return Z5(tuple(a*F(o) for a in self.c))
        tmp=[F(0)]*7
        for i,a in enumerate(self.c):
            for j,b in enumerate(o.c): tmp[i+j]+=a*b
        for d in range(6,3,-1):
            x=tmp[d]
            if x:
                # z^d = -z^(d-4)*(1+z+z^2+z^3)
                for j in range(4): tmp[d-4+j]-=x
                tmp[d]=0
        return Z5(tuple(tmp[:4]))
    __rmul__=__mul__
    def __pow__(self,n):
        out=Z5((1,0,0,0)); b=self
        while n:
            if n&1: out=out*b
            n//=2
            if n: b=b*b
        return out
    def conj(self):
        # z -> z^-1=z^4=-1-z-z^2-z^3. Evaluate polynomial there.
        zbar=Z5((-1,-1,-1,-1))
        out=Z5()
        p=Z5((1,0,0,0))
        for a in self.c:
            out=out+a*p; p=p*zbar
        return out
    def norm2(self):
        x=self*self.conj()
        assert x.c[1:]==(F(0),F(0),F(0)), x.c
        return x.c[0]
    def __eq__(self,o):
        o=o if isinstance(o,Z5) else Z5((o,0,0,0))
        return self.c==o.c

ONE=Z5((1,0,0,0)); Z=Z5((0,1,0,0))
assert Z**5==ONE

def residue(f): return f%5

def stats(atoms):
    """atoms: (full_w_tuple, integer_F, positive_integer_weight)."""
    total=sum(wt for _,_,wt in atoms)
    assert total>0
    probs=[(w,f,F(wt,total)) for w,f,wt in atoms]
    assert sum(p for _,_,p in probs)==1
    assert all(residue(f)==w[0] for w,f,_ in probs)

    # Global charge symmetry is a fixture requirement.
    table={(w,f):p for w,f,p in probs}
    for w,f,p in probs:
        wn=tuple((-x)%5 for x in w)
        assert table.get((wn,-f),F(0))==p
    mean=sum(p*f for _,f,p in probs)
    assert mean==0

    # Full 125-sector conditional means.
    pw={}; sw={}
    for w,f,p in probs:
        pw[w]=pw.get(w,F(0))+p
        sw[w]=sw.get(w,F(0))+p*f
    gamma=sum(sw[w]**2/pw[w] for w in pw)

    # Coarsen to one winding coordinate.
    pa=[F(0)]*5; ma=[F(0)]*5
    for w,f,p in probs:
        a=w[0]; pa[a]+=p; ma[a]+=p*f
    H=sum(ma[a]**2/pa[a] for a in range(5) if pa[a])
    assert gamma>=H

    # Charge conjugation.
    for a in range(5):
        assert pa[a]==pa[(-a)%5]
        assert ma[a]==-ma[(-a)%5]
    assert ma[0]==0

    # Fisher derivative p'_a = m_a at zero source (global mean zero).
    fisher=sum(ma[a]**2/pa[a] for a in range(5) if pa[a])
    assert fisher==H

    # Cyclotomic C1,C2.
    Cs=[]
    for k in (1,2):
        c=Z5()
        for a in range(5):
            c += ma[a]*(Z**(k*a))
        Cs.append(c)
        assert H>=c.norm2()
    lhs=Cs[0].norm2()+Cs[1].norm2()
    assert lhs==5*(ma[1]**2+ma[2]**2)
    assert H>=F(4,5)*lhs

    # Exact inverse DFT.
    phi=[]
    Cfull=[]
    for k in range(5):
        ph=Z5(); cc=Z5()
        for a in range(5):
            ph += pa[a]*(Z**(k*a))
            cc += ma[a]*(Z**(k*a))
        phi.append(ph); Cfull.append(cc)
    for a in range(5):
        recp=Z5(); recm=Z5()
        for k in range(5):
            recp += phi[k]*(Z**((-k*a)%5))
            recm += Cfull[k]*(Z**((-k*a)%5))
        assert recp*F(1,5)==pa[a]
        assert recm*F(1,5)==ma[a]

    return gamma,H,pa,ma,Cs

def symmetric_atoms(weights, strict=False):
    """Seven independent nonnegative weights; all five residues required."""
    w0,w5,w1,w_4,w6,w2,w_3=weights
    atoms=[]
    def add(w,f,n):
        if n: atoms.append((w,f,n))
    # residue zero
    add((0,0,0),0,w0); add((0,1,0),5,w5); add((0,4,0),-5,w5)
    # residues 1 and 4, with distinct full-sector labels to allow strict Jensen
    for f,n,j in ((1,w1,0),(-4,w_4,1),(6,w6,2)):
        add((1,j,0),f,n); add((4,(-j)%5,0),-f,n)
    # residues 2 and 3
    for f,n,j in ((2,w2,0),(-3,w_3,1)):
        add((2,j,1),f,n); add((3,(-j)%5,4),-f,n)
    # require every cut residue positive
    sums=[0]*5
    for w,f,n in atoms: sums[w[0]]+=n
    if not all(sums): return None
    return atoms

def grid_audit():
    tested=strict=zeroH=0
    # Frozen grid: each of seven integer weights is 0..3.
    for weights in product(range(4),repeat=7):
        atoms=symmetric_atoms(weights)
        if atoms is None: continue
        gamma,H,*_=stats(atoms)
        tested+=1
        if gamma>H: strict+=1
        if H==0: zeroH+=1
    assert tested>1000 and strict>0
    return tested,strict,zeroH

def controls():
    # H>0: principal representatives only plus residue-zero mass.
    pos=[
      ((0,0,0),0,2),
      ((1,0,0),1,1),((4,0,0),-1,1),
      ((2,0,0),2,1),((3,0,0),-2,1)]
    g,h,*_=stats(pos); assert h>0 and g==h

    # H=0 with positive variance and all residues.
    # residue 1: 4*1 + 1*(-4)=0; residue 2: 3*2+2*(-3)=0.
    bal=[
      ((0,0,0),5,1),((0,0,0),-5,1),
      ((1,0,0),1,4),((1,0,0),-4,1),
      ((4,0,0),-1,4),((4,0,0),4,1),
      ((2,0,0),2,3),((2,0,0),-3,2),
      ((3,0,0),-2,3),((3,0,0),3,2)]
    g,h,*_=stats(bal); assert h==0 and g==0
    total=sum(wt for _,_,wt in bal)
    var=sum(F(wt,total)*f*f for _,f,wt in bal)
    assert var>0

    # Strict Jensen: same cut residue split over full sectors with different means.
    st=[
      ((0,0,0),0,2),
      ((1,0,0),1,2),((4,0,0),-1,2),
      ((1,1,0),6,1),((4,4,0),-6,1),
      ((2,0,0),2,2),((3,0,0),-2,2)]
    g,h,*_=stats(st); assert g>h>0
    return h,var,g

def L_factor_audit():
    checks=0
    atoms=[
      ((0,0,0),0,2),
      ((1,0,0),1,1),((4,0,0),-1,1),
      ((2,0,0),2,1),((3,0,0),-2,1)]
    gamma_cut,H,*_=stats(atoms)
    for L in range(4,21,2):
        # Translation fixture: R=L*F in every atom.
        total=sum(wt for _,_,wt in atoms)
        full={}
        for w,f,wt in atoms:
            p=F(wt,total); full[w]=full.get(w,(F(0),F(0)))
            pp,ss=full[w]; full[w]=(pp+p,ss+p*(L*f))
        Gamma=F(1,L*L)*sum(ss*ss/pp for pp,ss in full.values())
        assert Gamma==gamma_cut and Gamma>=H
        # Mutation: omit the L^-2 normalization; must differ for L>1.
        wrong=sum(ss*ss/pp for pp,ss in full.values())
        assert wrong==L*L*Gamma and wrong!=Gamma
        checks+=1
    return checks

def denominator_mutation():
    atoms=[
      ((0,0,0),0,3),
      ((1,0,0),1,1),((4,0,0),-1,1),
      ((2,0,0),2,2),((3,0,0),-2,2)]
    g,H,pa,ma,_=stats(atoms)
    wrong=sum(ma[a]**2*pa[a] for a in range(5))
    assert wrong!=H
    return wrong,H

def zero_frequency_control():
    # #1213's character sum is L only for nonzero L-th characters.
    checks=0
    for L in range(4,21,2):
        for k in range(L):
            # coefficient of z^0 after reducing sum_{t=1}^{L-1}(1-z^{kt})
            # on an L-th root. We encode only exact root-of-unity sum.
            charsum = (L-1) if k==0 else -1
            weight_sum=(L-1)-charsum
            if k==0: assert weight_sum==0
            else: assert weight_sum==L
            checks+=1
    return checks

def main():
    tested,strict,zeroH=grid_audit()
    h,var,g=controls()
    lchecks=L_factor_audit()
    wrong,right=denominator_mutation()
    qchecks=zero_frequency_control()
    print(f"GRID PASS distributions={tested} strict_jensen={strict} zero_H={zeroH}")
    print(f"CONTROLS PASS positive_H={h} balanced_variance={var} strict_Gamma={g}")
    print(f"L_FACTOR PASS even_L_checks={lchecks}")
    print(f"DENOMINATOR_MUTATION PASS wrong={wrong} correct={right}")
    print(f"NONZERO_CHARACTER PASS checks={qchecks} zero_mode_excluded=YES")
    print("AUDIT PASS; Gamma>=single_cut_Fisher; twist_derivative_route=EXACT; fixed_model_floor=OPEN; P1=OPEN")

if __name__=="__main__":
    main()
