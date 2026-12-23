"""Finite conditional and independent true-transfer audits. No third-party modules."""

from fractions import Fraction as Q
from itertools import product, combinations_with_replacement
from collections import Counter


def algebra(d):
    class Number:
        __slots__ = ('a', 'b')
        def __init__(self, a=0, b=0):
            if isinstance(a, Number):
                self.a, self.b = a.a, a.b
            else:
                self.a, self.b = Q(a), Q(b)
        def __add__(x, y):
            y=Number(y)
            return Number(x.a+y.a, x.b+y.b)
        __radd__=__add__
        def __neg__(x):
            return Number(-x.a,-x.b)
        def __sub__(x,y):
            return x+(-Number(y))
        def __rsub__(x,y):
            return Number(y)+(-x)
        def __mul__(x,y):
            y=Number(y)
            return Number(x.a*y.a+d*x.b*y.b,x.a*y.b+x.b*y.a)
        __rmul__=__mul__
        def __truediv__(x,y):
            y=Number(y)
            conj=Number(y.a,-y.b)
            num=x*conj
            den=(y*conj).a
            return Number(num.a/den,num.b/den)
        def __rtruediv__(x,y):
            return Number(y)/x
        def __pow__(x,n):
            assert n>=0
            if n==0:
                return Number(1)
            y=x**(n//2)
            return y*y*x if n%2 else y*y
        def sign(x):
            if x.a*x.b>=0:
                return int(x.a+x.b>0)-int(x.a+x.b<0)
            a=x.a*x.a
            b=d*x.b*x.b
            return (int(x.a>0)-int(x.a<0))*(int(a>b)-int(a<b))
        def __lt__(x,y):
            return (x-y).sign()<0
        def __gt__(x,y):
            return (x-y).sign()>0
        def __eq__(x,y):
            return (x-y).sign()==0
    return Number


F=algebra(5)
cosine=[F(1),F(Q(-1,4),Q(1,4)),F(Q(-1,4),Q(-1,4)),
        F(Q(-1,4),Q(-1,4)),F(Q(-1,4),Q(1,4))]
w=[1+x for x in cosine]


def conditional_limits():
    largest=[F(0),F(0)]
    count=0
    for offsets in combinations_with_replacement(range(5),4):
        count+=1
        masses=[]
        for s in range(5):
            value=F(1)
            for a in offsets:
                value*=w[(a+s)%5]
            masses.append(value)
        total=sum(masses)
        for t in (1,2):
            z=sum(masses[i]*masses[j]*cosine[t*(i-j)%5]
                  for i in range(5) for j in range(5))/total**2
            largest[t-1]=max(largest[t-1],z)
    assert count==70
    a,b=Q(886,1000),Q(817,1000)
    assert largest[0]<a*a and largest[1]<b*b
    lower=(1-b**4)/(2*(1+a**4))
    assert lower>Q(4,25) and lower**2/128>Q(1,5000)


def periodic_fixture(d,anchor,axes,seed):
    def plus(u,i):
        v=list(u)
        v[i]=(v[i]+1)%d[i]
        return tuple(v)
    def face(u,i,j):
        return {(u,i):1,(plus(u,i),j):1,(plus(u,j),i):-1,(u,j):-1}
    def link(e):
        x,i=e
        return (seed*(1+i)+sum((a+2)*(b+i+1)*x[a]*x[b]
                  for a in range(4) for b in range(a,4)))%5
    i,j=axes
    target=(anchor,i,j)
    measured=list(face(*target))
    omitted={(u,axis,3) for u,axis in measured}
    assert len(omitted)==4
    active=[]
    for u in product(*(range(v) for v in d)):
        for a in range(4):
            for b in range(a+1,4):
                name=(u,a,b)
                f=face(*name)
                overlap=[(k,f[e]) for k,e in enumerate(measured) if e in f]
                if not overlap or name in omitted:
                    continue
                ext=sum(v*link(e) for e,v in f.items() if e not in measured)%5
                active.append((name,overlap,ext))
    assert len(active)==17
    remaining=[z for z in active if z[0]!=target]
    assert all(len(ov)==1 for _,ov,_ in remaining)
    assert Counter(ov[0][0] for _,ov,_ in remaining)==Counter({k:4 for k in range(4)})
    central=next(z for z in active if z[0]==target)
    marg=[[] for _ in measured]
    for k in range(4):
        for s in range(5):
            v=F(1)
            for _,ov,ext in remaining:
                if ov[0][0]==k:
                    v*=w[(ext+ov[0][1]*s)%5]
            marg[k].append(v)
    unnormalized=F(0)
    denominator=F(0)
    for assigned in product(range(5),repeat=4):
        flux=sum(sg*assigned[k] for k,sg in central[1])%5
        a=w[flux]
        for k,r in enumerate(assigned):
            a*=marg[k][r]
        denominator+=a
        unnormalized+=a*(1-cosine[flux])
    assert unnormalized/denominator>Q(4,25)


def matrix_product(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def trprod(a,b):
    return sum(a[i][j]*b[j][i] for i in range(len(a)) for j in range(len(a)))


def apply_sources():
    # Physical 2 x 1 x 1 native spatial torus, XY flux difference. W=w^2.
    # All thermal spectators cancel; this audit is independent of the cubic lower bound.
    G=algebra(89)
    e=(0,1,-1)
    def conv(a,b):
        return [sum(a[i]*b[(s-i)%5] for i in range(5)) for s in range(5)]
    def compressed(coeff,mult):
        return [[mult*coeff[(i-j)%5]*(4 if j==0 else 1) for j in e] for i in e]
    f=[2,1,0,0,1]
    a=[0,1,0,0,-1]
    m=compressed(conv(f,f),1)
    j=compressed(conv(f,a),2)
    h=compressed(conv(a,a),4)
    alpha=G(Q(31,2),Q(3,2))
    other=G(Q(31,2),Q(-3,2))
    identity=[[int(i==j) for j in e] for i in e]
    even=[[Q(int(i==j)+int(i==-j),2) for j in e] for i in e]
    odd=[[identity[i][l]-even[i][l] for l in range(3)] for i in range(3)]
    p=matrix_product(even,[[m[i][l]-other*identity[i][l] for l in range(3)] for i in range(3)])
    p=[[z/(alpha-other) for z in row] for row in p]
    assert matrix_product(p,p)==p
    assert matrix_product(m,p)==[[alpha*z for z in row] for row in p]
    assert matrix_product(m,odd)==[[5*z for z in row] for row in odd]
    r=5/alpha
    c0=-trprod(h,p)/(2*alpha)
    strength=-trprod(matrix_product(j,matrix_product(odd,j)),p)/(2*alpha*5)
    assert 0<strength<c0<1
    assert c0+2*strength*r/(1-r)<1
    power=identity
    for d in range(1,27):
        direct=-trprod(matrix_product(j,matrix_product(power,j)),p)/(2*alpha**(d+1))
        if d in (5,11,26):
            assert direct==strength*r**d and 0<direct<Q(1,2*d)
        power=matrix_product(power,m)
    for N in (3,7,14):
        fejer=c0+2*sum(Q(N-d,N)*strength*r**d for d in range(1,N))
        assert c0<fejer<c0+2*strength*r/(1-r)
    assert Q(1,20000)<r<Q(19999,20001)


def main():
    conditional_limits()
    for d,p,a,s in [
        ((3,4,5,7),(2,3,4,6),(0,1),37),
        ((5,3,4,3),(4,2,3,0),(1,2),91),
        ((4,5,3,4),(1,4,2,3),(0,2),53)]:
        periodic_fixture(d,p,a,s)
    apply_sources()
    c=Q(1,5000)
    a,b=Q(1,20000),Q(19999,20001)
    assert (1-b)/(1+b)==a and c-2*a==Q(1,10000)
    assert (c-3*a)/(1-a)==Q(1,19999)
    print('Four-link deleted physical block: 70 profiles, modulus bounds 886/1000 and 817/1000.')
    print('Three wrapped microscopic environments: sixteen single-link factors; conditional loss > 4/25.')
    print('Independent two-site score transfer: positive propagating and contact weights; three long lags pass.')
    print('C1 > 1/5000; band [1/20000,19999/20001] has mean > 1/10000; bin threshold fraction > 1/19999.')


if __name__=='__main__':
    main()
