"""Native finite-angle, geometric and scalar vacuum checks on four distinct controls."""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt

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



H = [x * Q(1,2) for x in W]
ZERO = five(0)
ONE = five(1)


def div5(a,b):
    """Division in the real cyclotomic field, including conditional weights."""
    b = five(b)
    return a * Five(b.a, -b.b) * (1/(b.a*b.a-5*b.b*b.b))


def shifted(x,i,s,period):
    y=list(x)
    y[i]=(y[i]+s)%period[i]
    return tuple(y)


def boundary(f,period):
    x,i,j=f
    return {(x,i):1,(shifted(x,i,1,period),j):1,
            (shifted(x,j,1,period),i):-1,(x,j):-1}


def carrier(period,anchor,i,j):
    """Time has index zero. Mark using neighboring spatial plaquettes."""
    faces=[(x,a,b) for x in product(*(range(n) for n in period))
           for a,b in combinations(range(4),2)]
    loops=Counter(boundary((anchor,i,j),period))
    loops.subtract(boundary((shifted(anchor,i,-1,period),i,j),period))
    assert sorted(abs(s) for s in loops.values())==[1]*6+[2]
    e0=dict(loops)
    e1={(shifted(x,0,1,period),d):s for (x,d),s in e0.items()}
    star=next(k for k,v in e0.items() if abs(v)==2)
    star1=(shifted(star[0],0,1,period),star[1])
    middle=(star[0],0,star[1])
    adjacency={f:boundary(f,period) for f in faces}
    both=[f for f,v in adjacency.items() if v.keys()&e0.keys() and v.keys()&e1.keys()]
    expected={(x,0,d) for x,d in e0}
    assert set(both)==expected and {f for f,v in adjacency.items() if star in v and star1 in v}=={middle}
    nuisance=[f for f,v in adjacency.items() if f!=middle and (star in v or star1 in v)]
    assert len(nuisance)==10
    for e in (e0,e1):
        all_touch=[f for f,v in adjacency.items() if e.keys()&v.keys() and f not in expected]
        assert 1<=len(all_touch)<=29
    return adjacency,e0,e1,star,star1,middle,nuisance


def local_controls():
    checks=classes=0
    for case,(period,i,j) in enumerate([((4,3,3,3),1,2),((6,4,3,3),1,3),((4,3,4,5),2,3)]):
        anchor=tuple(n-1 for n in period)
        adj,e0,e1,z0,z1,middle,nuisance=carrier(period,anchor,i,j)
        checks+=len(adj)
        links=set().union(*[v.keys() for v in adj.values()])
        coeff=e0[z0]
        base={key:(sum((n+2)*x*x for n,x in enumerate(key[0]))+3*key[1]+key[0][0]*key[0][2]+case)%5
              for key in links}
        base[z0]=base[z1]=0
        movable=next(k for k in e1 if k!=z1)
        remote=next(f for f,v in adj.items() if z0 not in v and z1 not in v)
        def read(v,A):
            return sum(s*A[k] for k,s in v.items())%5
        signs=set()
        for extra in range(5):
            exterior=dict(base)
            exterior[movable]=(exterior[movable]+extra)%5
            d=read(adj[middle],exterior)
            q0=read(e0,exterior)
            q1=read(e1,exterior)
            target=[middle,*nuisance,remote]
            state=[[ZERO for _ in range(5)] for _ in target]
            partition=ZERO
            residual=C[(q1-q0-coeff*d)%5].interval()
            signs.add(residual.lo>0)
            for a,b in product(range(5),repeat=2):
                A=dict(exterior); A[z0]=a; A[z1]=b
                angles=[read(adj[f],A) for f in target]
                collar=ONE
                for jangle in angles[1:11]: collar*=H[jangle]
                native=collar*H[angles[0]]*Q(1,25)
                partition+=native
                observable=div5(C[read(e0,A)]*C[read(e1,A)],collar)
                for hist,angle in zip(state,angles):
                    hist[angle]+=native*observable
            assert partition.interval().lo>0
            for n,hist in enumerate(state):
                predicted=[H[r]*C[(q1-q0+coeff*(r-d))%5]*Q(1,10) if n==0 else ZERO for r in range(5)]
                assert hist==predicted and sum(hist,ZERO)==ZERO
                assert [div5(x,partition) for x in hist]==[div5(y,partition) for y in predicted]
                classes+=len(hist)
        assert signs=={True,False}
    return checks,classes


def finite_four_slice():
    """Normalized Haar on all seven links of the open spatial carrier."""
    states=list(product(range(5),repeat=2))
    local=defaultdict(Counter)
    for links in product(range(5),repeat=7):
        q=links[0]
        u=(q+sum(links[1:4]))%5
        v=(-q+sum(links[4:]))%5
        local[q,u,v][(sum(j in (1,4) for j in links),sum(j in (2,3) for j in links))]+=1
    powers={}
    for a in range(8):
        for b in range(8-a):
            value=ONE
            for x in [H[1]]*a+[H[2]]*b:value*=x
            powers[a,b]=value
    kernels={key:sum((n*powers[p] for p,n in counts.items()),ZERO)*Q(1,5**5)
             for key,counts in local.items()}
    def conv(f,g):
        return [sum((f[y]*g[(j-y)%5] for y in range(5)),ZERO)*Q(1,5) for j in range(5)]
    triple=conv(H,conv(H,H))
    assert all(kernels[q,u,v]==H[q]*triple[(u-q)%5]*triple[(v+q)%5]*Q(1,5)
               for q in range(5) for u,v in states)
    K={(u,v):sum(kernels[q,u,v] for q in range(5)) for u,v in states}
    def diff(x,y): return ((y[0]-x[0])%5,(y[1]-x[1])%5)
    site=[H[u]*H[v] for u,v in states]
    char=[C[(u-v)%5] for u,v in states]
    T=[[site[i]*K[diff(x,y)]*Q(1,25) for y in states] for i,x in enumerate(states)]
    T2=[[sum((a*b for a,b in zip(row,col)),ZERO) for col in zip(*T)] for row in T]
    z=sum((T2[i][j]*T2[j][i] for i,j in product(range(25),repeat=2)),ZERO)
    assert z.interval().lo>0
    outside=sum((T[i][j]*site[j] for i,j in product(range(25),repeat=2)),ZERO)*Q(1,25)
    readings=[]
    for q in range(5):
        raw=sum((char[i]*char[j]*kernels[(q,*diff(x,y))] for i,x in enumerate(states)
                 for j,y in enumerate(states)),ZERO)*Q(1,625)
        expected=H[q]*C[(2*q)%5]*Q(1,10*4**6)
        assert raw==expected
        readings.append(div5(raw*outside,z))
    wilson=sum((a*(ONE-b) for a,b in zip(readings,C)),ZERO)
    assert wilson.interval().hi<0 and 8*wilson+5*readings[0]==ZERO and sum(readings,ZERO)==ZERO
    print('G03 native four-slice partition',bin9(z.interval()),'Wilson response',bin9(wilson.interval()),
          'in 1e-9 bins; angle kernels',len(kernels))


def compact_mixing():
    c=[x.interval() for x in C]
    w=[1+x for x in c]
    born=[-log_bounds(x) for x in w]
    wilson=[1-x for x in c]
    def detect(g):
        return sum(w[j]*c[(2*j)%5]*g[j] for j in range(5))/10
    a=detect(born)/detect(wilson)
    compensated=[x-a*y for x,y in zip(born,wilson)]
    assert detect(compensated).overlaps(0) and detect([x*x for x in compensated]).lo>0
    alpha,beta,xi,cv,ce=transfer()
    clocks=[(0,u,v) for u,v in product(range(5),repeat=2)]
    d=[tuple((x[(i+1)%3]-x[i])%5 for i in range(3)) for x in clocks]
    site=[w[p]*w[q]*w[r] for p,q,r in d]
    def field(g,h):
        return [sum(t*g[j] for t,j in zip(h,triple)) for triple in d]
    def dot(left,right):
        return sum(s*x*y for s,x,y in zip(site,left,right))
    total=field(c,(1,1,1))
    vac=[1+2*cv*x for x in total]
    other=[1+2*ce*x for x in total]
    normv=dot(vac,vac)
    def centered(g,h):
        f=field(g,h)
        m=dot([x*y for x,y in zip(f,vac)],vac)/normv
        return [(x-m)*y for x,y in zip(f,vac)]
    # Quotient by constant spin shifts, retaining the correct Haar factor 1/125.
    kinetic=[[sum(w[(y[0]-x[0]+t)%5]*w[(y[1]-x[1]+t)%5]*w[(y[2]-x[2]+t)%5]
                  for t in range(5))/125 for y in clocks] for x in clocks]
    def one_step(v):
        return [sum(k*s*y for k,s,y in zip(row,site,v)) for row in kinetic]
    for index,(h,space,lam) in enumerate([((1,1,1),[other],beta),
                            ((-3,1,2),[field(c,(2,-1,-1)),field(c,(0,1,-1))],xi)]):
        b= centered(born,h); u=centered(wilson,h); g=centered(compensated,h)
        scales=(dot(b,b)*dot(u,u)).root()
        def pole(x,y):
            return sum(dot(x,v)*dot(y,v)/dot(v,v) for v in space)
        full=dot(b,u); prop=pole(b,u); contact=full-prop
        assert (dot(b,one_step(u))/lam).overlaps(prop)
        assert (dot(g,g)-(dot(b,b)+a*a*dot(u,u)-2*a*full)).overlaps(0)
        assert not contact.overlaps(0) and not prop.overlaps(0)
        frac=pole(g,g)/dot(g,g)
        expected=(808728318,808728319) if index==0 else (543816310,543816311)
        assert bin9(frac)==expected
        print('G04 k',index,'mixed total/pole/contact and compensated fraction in 1e-9 bins:',
              *(bin9(x) for x in (full/scales,prop/scales,contact/scales,frac)))
    print('G04 local null ratio and positive second transform in 1e-9 bins:',bin9(a),bin9(detect([x*x for x in compensated])))


if __name__=='__main__':
    counts=local_controls()
    print('G01 periodic spacetime faces checked:',counts[0])
    print('G02 native two-link conditional angle checks:',counts[1])
    finite_four_slice()
    compact_mixing()
