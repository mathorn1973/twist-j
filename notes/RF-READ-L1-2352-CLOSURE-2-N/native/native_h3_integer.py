"""Independent exact four-coefficient H3 kernel, standard library only."""
from functools import lru_cache

ZERO=(0,0,0,0)
ONE=(1,0,0,0)
j=(0,1,0,0)

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def neg(a):return tuple(-x for x in a)
def sub(a,b):return add(a,neg(b))
def scale(n,a):return tuple(n*x for x in a)

@lru_cache(maxsize=None)
def mul(a,b):
    c=[0]*4
    for r in range(4):
        for s in range(4):
            exponent=(r+s)%5
            coefficient=a[r]*b[s]
            if exponent==4:
                for t in range(4):c[t]-=coefficient
            else:c[exponent]+=coefficient
    return tuple(c)

@lru_cache(maxsize=None)
def power(a,n):
    result=ONE
    for _ in range(n):result=mul(result,a)
    return result

@lru_cache(maxsize=None)
def conjugate(a):
    z=ZERO
    for r,c in enumerate(a):z=add(z,scale(c,power(j,(-r)%5)))
    return z

rho=power(j,2)
J=add(ONE,rho)
I=neg(add(j,rho))
Delta=sub(ONE,rho)
phi=neg(add(power(j,2),power(j,3)))

@lru_cache(maxsize=None)
def h(a):return mul(a,conjugate(a))

def trace(a):return 4*a[0]-sum(a[1:])

@lru_cache(maxsize=None)
def q(a):
    value=trace(h(a))
    assert value%2==0
    return value//2

Theta=h(J)

def even(a):return all(x%2==0 for x in a)
def half(a):
    assert even(a)
    return tuple(x//2 for x in a)

@lru_cache(maxsize=None)
def pair(a,b,inverse=False):
    if not even(sub(a,b)):return a,b,False
    c,d=half(add(a,b)),half(sub(a,b))
    v=mul(power(rho,4) if inverse else rho,d)
    return add(c,v),sub(c,v),True

@lru_cache(maxsize=None)
def B(cell):
    a,b,u,v=cell
    if not even(sub(a,b)) or not even(sub(u,v)):return cell,0
    c,d=half(add(a,b)),half(sub(a,b))
    e,f=half(add(u,v)),half(sub(u,v))
    if d!=ZERO and h(f)==mul(Theta,h(d)):
        d,f,tag=mul(J,d),mul(I,f),1
    elif f!=ZERO and h(d)==mul(Theta,h(f)):
        d,f,tag=mul(I,d),mul(J,f),2
    else:tag=0
    return (add(c,d),sub(c,d),add(e,f),sub(e,f)),tag

def slot(x,y,rail):return 4*(2*x+y)+rail

PAIRS={}
for _p in (0,1):
    edges=[]
    for rail in range(4):
        if rail==3:
            for y in range(2):
                for start in range(_p,_p+4,2):
                    edges.append((slot(start%4,y,rail),slot((start+1)%4,y,rail),rail,start%4,y))
        else:
            for x in range(4):edges.append((slot(x,_p,rail),slot(x,1-_p,rail),rail,x,_p))
    PAIRS[_p]=tuple(edges)

def account(field):
    M=R=H=ZERO;Q=0
    for index,x in enumerate(field):
        if index%4<2:M=add(M,x)
        else:R=add(R,x)
        H=add(H,h(x));Q+=q(x)
    return M,R,H,Q

@lru_cache(maxsize=None)
def certified_pair(a,b):
    u,v,admitted=pair(a,b)
    assert pair(u,v,True)[:2]==(a,b)
    assert add(u,v)==add(a,b)
    assert add(h(u),h(v))==add(h(a),h(b))
    assert q(u)+q(v)==q(a)+q(b)
    assert (sum(u)-sum(a))%5==(sum(v)-sum(b))%5==0
    return u,v,admitted

@lru_cache(maxsize=None)
def certified_B(cell):
    result,tag=B(cell)
    assert B(result)[0]==cell
    assert add(*cell[:2])==add(*result[:2])
    assert add(*cell[2:])==add(*result[2:])
    hs=hr=ZERO
    for x,y in zip(cell,result):hs=add(hs,h(x));hr=add(hr,h(y))
    assert hs==hr and sum(q(x) for x in cell)==sum(q(x) for x in result)
    return result,tag

def step(field,p):
    c=list(field);flux=[]
    for a,b,rail,x,y in PAIRS[p]:
        u,v,admitted=certified_pair(c[a],c[b])
        dq=q(v)-q(c[b]);dh=sub(h(v),h(c[b]));dw=sub(v,c[b])
        flux.append((a,b,rail,x,y,dq,dh,dw,admitted))
        c[a],c[b]=u,v
    result=c.copy();tags=[]
    for site in range(8):
        lo=4*site
        result[lo:lo+4],tag=certified_B(tuple(result[lo:lo+4]));tags.append(tag)
    return tuple(result),1-p,tuple(c),tuple(tags),tuple(flux)

def inverse(field,next_p):
    x=list(field)
    for site in range(8):
        lo=4*site;x[lo:lo+4],_=B(tuple(x[lo:lo+4]))
    p=1-next_p
    for a,b,*_ in PAIRS[p]:x[a],x[b],_=pair(x[a],x[b],True)
    return tuple(x),p
