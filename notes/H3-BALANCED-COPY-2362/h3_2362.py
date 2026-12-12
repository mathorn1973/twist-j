# SPDX-License-Identifier: Apache-2.0
"""NON-CANONICAL L1. Python 3.10+, no dependencies."""
from itertools import product, combinations
from functools import cache
from math import gcd
if not __debug__:
    raise RuntimeError("Run without -O")

# Five cyclic coefficients in powers of rho=j^2, normalized by their minimum.
def norm(a):
    m=min(a)
    return tuple(i-m for i in a)
@cache
def add(a,b): return norm([x+y for x,y in zip(a,b)])
@cache
def sub(a,b): return norm([x-y for x,y in zip(a,b)])
@cache
def mul(a,b):
    return norm([sum(a[k]*b[i-k] for k in range(5)) for i in range(5)])
@cache
def h(a): return mul(a,a[:1]+a[:0:-1])
def tr2(a):
    n=5*a[0]-sum(a)
    assert n%2==0
    return n//2
@cache
def q(a): return tr2(h(a))
Z=(0,)*5
I,R,R2,R3,R4=[tuple(int(i==k) for i in range(5)) for k in range(5)]
W,J,D= sub(I,R),add(I,R),add(I,I)
N=sub(Z,D)
JI=sub(Z,add(R,R3))
assert mul(J,JI)==I
def half(a):
    if any(x%2 for x in a): return None
    return tuple(x//2 for x in a)
@cache
def C(a,b,r=R):
    d=half(sub(a,b))
    if d is None: return a,b
    change=sub(mul(r,d),d)
    return add(a,change),sub(b,change)
def orbit(start,p=0):
    a=start
    out=[]
    while True:
        out.append(a)
        b=list(a)
        for i in (p,p+2):
            k=(i+1)%4
            b[i],b[k]=C(a[i],a[k])
        a=tuple(b)
        p^=1
        if a==start and len(out)%2==0: return out

@cache
def B(cell):
    a,b,c,e=cell
    d,f=half(sub(a,b)),half(sub(c,e))
    if d is None or f is None: return cell,0
    if d!=Z and h(f)==mul(h(J),h(d)): m,n,k=J,JI,1
    elif f!=Z and h(d)==mul(h(J),h(f)): m,n,k=JI,J,2
    else: return cell,0
    x,y=sub(mul(m,d),d),sub(mul(n,f),f)
    return (add(a,x),sub(b,x),add(c,y),sub(e,y)),k

def scatter(s):
    cells=[B(s[i:i+4]) for i in range(0,32,4)]
    assert all(tag==0 for _,tag in cells)
    return sum((c for c,_ in cells),())

def transport(s,p,r):
    z=list(s)
    seen=set()
    for i in range(32):
        site,k=divmod(i,4)
        x,y=divmod(site,4)
        if (x if k==3 else y)%2!=p: continue
        j=i+(16 if x==0 else -16) if k==3 else i+(4 if y<3 else -12)
        seen.update((i,j))
        z[i],z[j]=C(s[i],s[j],r)
    assert len(seen)==32
    return tuple(z)

def total(xs):
    t=Z
    for x in xs: t=add(t,x)
    return t
def accounts(s):
    H=total(map(h,s))
    return total(s[0::4]+s[1::4]),total(s[2::4]+s[3::4]),H,tr2(H)
def col(s,x): return s[16*x+2:16*x+16:4]
def layout(i,a,b,r,v=Z):return (r,v,a,b) if i==1 else (r,a,v,b)
M=sub(Z,add(R,R))
L=sub(Z,add(I,R4))
cases=[
 (1,D,N,10,58,290,50,37,[]),
 (1,D,L,18,26,234,54,27,[]),
 (2,M,add(R,R2),16,34,272,16,27,[256]),
 (2,D,D,10,16,80,25,37,[40])]
def audit(i,a,b,l0,l1,T,t0,Q,resets):
    paths=[orbit(layout(i,a,b,r)) for r in (Z,W)]
    assert list(map(len,paths))==[l0,l1]
    for bit in (0,1):
        s=tuple(v for x in (0,1) for w in paths[x^bit][0] for v in (Z,Z,w,Z))
        ac=accounts(s)
        assert ac[0]==Z and ac[3]==Q
        if b==N: assert ac==(Z,W,add((16,0,0,0,0),h(W)),37)
        def check(z):
            assert accounts(z)==ac
            assert all(w==Z for k,w in enumerate(z) if k%4!=2)
            assert all(sum(w)%5==sum(v)%5 for w,v in zip(z,start))
            for x in (0,1):
                assert total(col(z,x))==total(col(start,x))
                assert total(map(h,col(z,x)))==total(map(h,col(start,x)))
        start=s
        seen=set()
        copies=[];ready=[];reads=[]
        for t in range(T):
            p=t%2
            assert (s,p) not in seen
            seen.add((s,p))
            z,o=col(s,bit),col(s,1-bit)
            assert (z,o)==(paths[0][t%l0],paths[1][t%l1])
            if (z[i],o[i])==(Z,W):
                reads.append(t)
                if (z[0],o[0])==(Z,W): copies.append(t)
                if z==layout(i,a,b,Z) and o==layout(i,a,b,Z,W): ready.append(t)
            if t==t0:
                assert z==layout(i,a,b,Z)
                assert o==layout(i,sub(a,W),b,W,W)
            if a==b==D and t==65:
                assert z==(Z,D,Z,D) and o==(W,D,W,J)
            if a==b==D and t==66:
                assert z[1:3]==(J,W) and o[1:3]==(D,W)
            if b==N and t==55:
                u,v=sub(I,R3),add(I,R3)
                assert (z[1:3],o[1:3])==((sub(Z,u),v),(u,v))
            if b==N and t==56:
                assert (z[2],o[2])==(add(R,R3),add(I,R4))
            mid=transport(s,p,R)
            end=scatter(mid)
            check(mid); check(end)
            assert scatter(end)==mid and transport(mid,p,R4)==s
            s=end
        assert s==start and T%2==0 and copies[0]==t0 and ready==resets
        if b==N: assert reads==[50,51]
        print('Q',Q,'bit',bit,'period',T,'copies',copies,'transfer',ready)

def search():
    # 2q >= 5*range^2/2. For q<=16 the range is at most 3.
    pool=[a for a in product(range(4),repeat=5) if min(a)==0 and q(a)<=16]
    for a in pool:
        assert 2*q(a)==sum((x-y)**2 for x,y in combinations(a,2))
    for i in (1,2):
        hits=[]; relay=[]; continuous=[]; count=0
        for a,b in product(pool,repeat=2):
            cost=q(a)+q(b)
            if cost>16: continue
            for p in (0,1):
                count+=1
                A=orbit(layout(i,a,b,W),p)
                for t,c in enumerate(A):
                    if c[0]!=W or c[i]!=W: continue
                    E=orbit(layout(i,a,b,Z),p)
                    for u,d in enumerate(E):
                        if d[0]!=Z or d[i]!=Z or (t-u)%gcd(len(A),len(E)): continue
                        n=next(k for k in range(t,len(A)*len(E),len(A)) if k%len(E)==u)
                        hits.append((cost,n,p))
                        k=i+(1 if i%2==(n+p)%2 else -1)
                        if c[k]==d[k] and C(W,c[k])[1]!=C(Z,d[k])[1]:
                            relay.append((cost,n,p))
                        for j in range(1,len(A)+1):
                            f,g=A[(t+j)%len(A)],E[(u+j)%len(E)]
                            if f[i]!=W or g[i]!=Z: break
                            if f==layout(i,a,b,Z,W) and g==E[0]:
                                continuous.append((cost,n,p,j))
                                break
        assert count==80522 and min(hits)[0]==11 and min(relay)[0]==16
        assert min(hits)==((11,53,1) if i==1 else (11,16,0))
        assert min(n for cost,n,p in hits if cost==11 and p==0)==(54 if i==1 else 16)
        assert not continuous
        print('target',i,'tested',count,'hits',len(hits),'min',min(hits),
              'relay',len(relay),min(relay),'continuous',len(continuous))
if __name__=='__main__':
    for case in cases: audit(*case)
    search()
    import sys
    if len(sys.argv)>1:
        import hashlib, types
        v=sys.modules[__name__]
        blob=open(sys.argv[1],"rb").read()
        assert hashlib.sha256(blob).hexdigest()=="4553945d3bf32574ffd55de917859497e9644394f506aaf01ff9492adb8eeedd"
        u=types.ModuleType("upstream")
        sys.modules["upstream"]=u
        exec(compile(blob,sys.argv[1],"exec"),u.__dict__)
        u.NX=2
        def convert(a):
         b=[a[i] for i in (0,3,1,4,2)]
         return tuple(x-b[4] for x in b[:4])
        for i,a,b,l0,l1,T,*_ in v.cases:
         for bit in (0,1):
          s=tuple(w for x in (0,1) for y in v.layout(i,a,b,(v.Z,v.W)[x^bit]) for w in (v.Z,v.Z,y,v.Z))
          for t in range(T):
           f=tuple(map(convert,s))
           m=u.transport(f,4,t%2)
           n,e=u.collide(m,4)
           g=v.transport(s,t%2,v.R)
           assert m==tuple(map(convert,g))
           s=v.scatter(g)
           assert n==tuple(map(convert,s)) and not e and u.transport(u.collide(n,4)[0],4,t%2,True)==f
         print(T,'ok')
    print('PASS')
