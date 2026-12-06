"""Prospective finite arithmetic for the scalar action vacuum probe."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import permutations, product
from math import isqrt


def shell():
    corners = ((5,10,16),(6,10,16),(6,11,16),(5,11,16))
    def face(points):
        return frozenset(tuple(sorted((a,b))) for a,b in zip(points,points[1:]+points[:1]))
    symmetry = list(product(permutations(range(3)),product((-1,1),repeat=3)))
    def transform(x, g):
        order, sign = g
        return tuple(sign[i]*x[order[i]] for i in range(3))
    orbit={face(tuple(transform(x,g) for x in corners)) for g in symmetry}
    assert len(orbit)==48
    for g in symmetry:
        assert {frozenset(tuple(sorted((transform(a,g),transform(b,g)))) for a,b in f) for f in orbit}==orbit
    edges=set(); pos=neg=0
    for tap in product((0,1),repeat=3):
        shift=tuple(i*n for i,n in zip(tap,(71,75,79)))
        for f in orbit:
            new={tuple(tuple(x[i]+shift[i] for i in range(3)) for x in e) for e in f}
            assert edges.isdisjoint(new)
            edges.update(new)
            if sum(tap)%2: neg+=1
            else: pos+=1
    assert pos==neg==192 and len(edges)==1536
    return len(orbit), pos+neg, len(edges)


S=10**48

@dataclass(frozen=True)
class Iv:
    lo: int
    hi: int

    def __add__(self,b):
        b=iv(b)
        return Iv(self.lo+b.lo,self.hi+b.hi)
    def __neg__(self):
        return Iv(-self.hi,-self.lo)
    def __sub__(self,b):
        return self+(-iv(b))
    def __rsub__(self,b):
        return iv(b)+(-self)
    def __mul__(self,b):
        b=iv(b)
        x=[i*j for i in (self.lo,self.hi) for j in (b.lo,b.hi)]
        return Iv(min(x)//S,-((-max(x))//S))
    def __truediv__(self,b):
        b=iv(b)
        assert b.lo>0 or b.hi<0
        return self*Iv(S*S//b.hi,-((-S*S)//b.lo))
    def __rtruediv__(self,b):
        return iv(b)/self
    def root(self):
        assert self.lo>=0
        return Iv(isqrt(self.lo*S),isqrt(self.hi*S)+1)
    def overlaps(self,b):
        b=iv(b)
        return self.lo<=b.hi and b.lo<=self.hi
    __radd__=__add__
    __rmul__=__mul__


def iv(v):
    if isinstance(v,Iv):return v
    q=Q(v)*S
    return Iv(q.__floor__(),q.__ceil__())


def log_bounds(x):
    z=(iv(x)-1)/(iv(x)+1)
    assert max(abs(z.lo),abs(z.hi))<7*S//10
    z2=z*z
    term=z
    out=iv(0)
    for j in range(175):
        out+=term/(2*j+1)
        term*=z2
    # Absolute remainder <= 2 (.7)^351/[351(1-.7^2)] < 10^-48.
    assert Q(2,351)*Q(7,10)**351/(1-Q(49,100)) < Q(1,S)
    return 2*out+Iv(-1,1)


def bin9(x):
    scale=10**9
    n=x.lo*scale//S
    assert n*S<x.lo*scale<=x.hi*scale<(n+1)*S
    return n,n+1


@dataclass(frozen=True)
class Five:
    """Exact a+b sqrt(5)."""
    a: Q
    b: Q=Q(0)
    def __add__(self,o):
        o=five(o)
        return Five(self.a+o.a,self.b+o.b)
    def __neg__(self):
        return Five(-self.a,-self.b)
    def __sub__(self,o):
        return self+(-five(o))
    def __mul__(self,o):
        o=five(o)
        return Five(self.a*o.a+5*self.b*o.b,self.a*o.b+self.b*o.a)
    def interval(self):
        return iv(self.a)+iv(self.b)*iv(5).root()
    __radd__=__add__
    __rmul__=__mul__


def five(x):
    return x if isinstance(x,Five) else Five(Q(x))


C=[five(1),Five(Q(-1,4),Q(1,4)),Five(Q(-1,4),Q(-1,4))]
C += [C[2],C[1]]
W=[1+t for t in C]


def logarithmic_gate():
    profiles=list(product(range(5),repeat=3))
    k=[five(1)]+[five(0)]*4
    for _ in range(4):
        k=[sum(k[y]*W[(x-y)%5] for y in range(5))*Q(1,5) for x in range(5)]
    assert k==[Q(1,5)*(1+Q(1,8)*c) for c in C]
    logw=[log_bounds(x.interval()) for x in W]
    count=0
    for t in (Q(2,3),Q(1),Q(11,7)):
        pred={p:(1+16*C[p[2]])-t*(1+16*C[p[0]])*(1+16*C[p[1]]) for p in profiles}
        for axis in range(3):
            old=pred
            pred={p:sum(k[(p[axis]-h)%5]*old[p[:axis]+(h,)+p[axis+1:]] for h in range(5)) for p in profiles}
        lam=log_bounds(t)
        for i,j,l in profiles:
            want=W[l]-t*W[i]*W[j]
            assert pred[i,j,l]==want
            diff=logw[l]-logw[i]-logw[j]-lam
            if want==five(0):
                assert diff.overlaps(0)
            else:
                q=diff*want.interval()-iv(Q(1,48**3))*diff*diff
                assert q.lo>0
            count+=1
    return count


def transfer():
    states=[a for a in product((-1,0,1),repeat=3) if sum(a)==0]
    zero=states.index((0,0,0))
    w=Counter()
    for faces in product((-1,0,1),repeat=3):
        e=tuple((faces[(i-1)%3]-faces[i])%5 for i in range(3))
        w[e]+=Q(1,2**sum(x!=0 for x in faces))
    matrix=[[Q(1,2**sum(x!=0 for x in a))*w[tuple((i-j)%5 for i,j in zip(a,b))]
             for b in states] for a in states]
    def apply(vec):
        return [sum(x*y for x,y in zip(row,vec)) for row in matrix]
    unit=[int(i==zero) for i in range(7)]
    uniform=[1-u for u in unit]
    a,b=apply(unit),apply(uniform)
    off=next(i for i in range(7) if i!=zero)
    p,q,r,s=a[zero],b[zero],a[off],b[off]
    assert all(i==zero or (a[i]==r and b[i]==s) for i in range(7))
    radical=iv((p-s)**2+4*q*r).root()
    alpha=(p+s+radical)/2
    beta=(p+s-radical)/2
    def vector(weights):
        out=[0]*7
        for j,t in enumerate(weights):
            v=[0,0,0];v[j]=-1;v[(j+1)%3]=1
            for sign in (-1,1):
                out[states.index(tuple(sign*x for x in v))]=t
        return out
    xi=None
    for h in ((2,-1,-1),(0,1,-1)):
        v=vector(h);mv=apply(v)
        index=next(i for i in range(7) if v[i])
        lam=mv[index]/v[index]
        assert all(x==lam*y for x,y in zip(mv,v))
        if xi is not None:assert xi==lam
        xi=lam
    assert len(states)==7 and (len(states)+1)//2==4 and all(x.lo>0 for x in (beta,iv(xi)))
    return alpha,beta,iv(xi),(alpha-p)/q,(beta-p)/q


def atom_controls():
    alpha,beta,xi,c0,c1=transfer()
    r0,r1=beta/alpha,xi/alpha
    diff=r1+1/r1-r0-1/r0-3
    assert not diff.overlaps(0)
    print('G03 positive scalar ratios in 1e-9 bins:',bin9(r0),bin9(r1),
          '; unit-speed massive difference', 'positive' if diff.lo>0 else 'negative')
    c=[x.interval() for x in C]
    w=[x.interval() for x in W]
    actions=[[-log_bounds(x) for x in w],[1-x for x in c]]
    states=[(0,a,b) for a,b in product(range(5),repeat=2)]
    labels=[tuple((x[(j+1)%3]-x[j])%5 for j in range(3)) for x in states]
    weights=[w[a]*w[b]*w[d] for a,b,d in labels]
    def bond(values,h):
        return [sum(h[j]*values[q[j]] for j in range(3)) for q in labels]
    def dot(x,y):
        return sum(z*a*b for z,a,b in zip(weights,x,y))
    h0=(1,1,1); h1=(2,-1,-1); h2=(0,1,-1)
    total=bond(c,h0)
    vac=[1+2*c0*x for x in total]
    other=[1+2*c1*x for x in total]
    eigen1=[bond(c,h1),bond(c,h2)]
    assert dot(vac,other).overlaps(0) and dot(*eigen1).overlaps(0)
    fractions=[]
    for f in actions:
        for h in (h0,h1):
            source=bond(f,h)
            z=dot(vac,vac)
            mean=dot([a*b for a,b in zip(source,vac)],vac)/z
            if h==h1:assert mean.overlaps(0)
            response=[(x-mean)*y for x,y in zip(source,vac)]
            norm=dot(response,response)
            basis=[other] if h==h0 else eigen1
            component=sum(dot(response,v)*dot(response,v)/dot(v,v) for v in basis)
            if h==h1:assert dot(response,eigen1[1]).overlaps(0)
            fraction=component/norm
            assert 0<fraction.lo<=fraction.hi<S
            fractions.append(bin9(fraction))
    return fractions


if __name__=='__main__':
    print('G01 cubic scalar images, packet faces, distinct links:',*shell())
    print('G02 exact inverse and logarithmic separation inputs:',logarithmic_gate())
    values=atom_controls()
    print('G04 propagating shares in 1e-9 bins (Born k0,k1; Wilson k0,k1):',*values)
