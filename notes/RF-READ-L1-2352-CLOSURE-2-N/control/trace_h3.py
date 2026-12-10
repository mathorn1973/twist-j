"""Exact trace-coordinate H3 engine, independently authored for RF-READ.

Each ring word is (5c_i-sum(c)) in the rho basis, i in Z/5.
Only integer arithmetic. This is the author's previous five-coordinate
representation, generalized here to arbitrary even rectangular tori.
"""
from functools import lru_cache

ZERO=(0,0,0,0,0)
ONE=(4,-1,-1,-1,-1)

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sc(n,a): return tuple(n*x for x in a)
def sub(a,b): return add(a,sc(-1,b))
def neg(a): return sc(-1,a)
def root(k): return tuple(4 if i==k%5 else -1 for i in range(5))
def even(a): return all(x%2==0 for x in a)

def div(a,n):
    assert all(x%n==0 for x in a)
    b=tuple(x//n for x in a)
    assert sum(b)==0 and len({x%5 for x in b})==1
    return b

@lru_cache(maxsize=None)
def mul(a,b):
    return div(tuple(sum(a[i]*b[(k-i)%5] for i in range(5)) for k in range(5)),5)

def conj(a): return tuple(a[-i%5] for i in range(5))

@lru_cache(maxsize=None)
def h(a): return mul(a,conj(a))

@lru_cache(maxsize=None)
def q(a):
    z=sum(x*x for x in a)
    assert z%10==0
    return z//10

RHO=root(1)
j=root(3)
J=add(ONE,RHO)
I=neg(add(root(1),root(3)))
THETA=h(J)
PHI=neg(add(root(1),root(4)))
W=sub(ONE,RHO)

def jp(k): return root(3*k)
def blank(nx,ny): return [[ZERO for _ in range(4)] for _ in range(nx*ny)]
def freeze(f): return tuple(tuple(c) for c in f)
def sumw(ws):
    z=ZERO
    for w in ws: z=add(z,w)
    return z

@lru_cache(maxsize=None)
def pair(a,b,back=False):
    if not even(sub(a,b)): return a,b,False
    center,gap=div(add(a,b),2),div(sub(a,b),2)
    turned=tuple(gap[(i+(1 if back else -1))%5] for i in range(5))
    aa,bb=add(center,turned),sub(center,turned)
    assert add(a,b)==add(aa,bb)
    assert add(h(a),h(b))==add(h(aa),h(bb))
    return aa,bb,True

@lru_cache(maxsize=None)
def scatter(cell):
    a,b,c,e=cell
    if not even(sub(a,b)) or not even(sub(c,e)): return cell,0
    dm,dr=div(sub(a,b),2),div(sub(c,e),2)
    cm,cr=div(add(a,b),2),div(add(c,e),2)
    if dm!=ZERO and h(dr)==mul(THETA,h(dm)):
        dm,dr,tag=mul(J,dm),mul(I,dr),1
    elif dr!=ZERO and h(dm)==mul(THETA,h(dr)):
        dm,dr,tag=mul(I,dm),mul(J,dr),2
    else: tag=0
    return (add(cm,dm),sub(cm,dm),add(cr,dr),sub(cr,dr)),tag

def edges(p,nx,ny):
    assert nx%2==ny%2==0
    for rail in range(4):
        if rail==3:
            for y in range(ny):
                for z in range(nx//2):
                    x=(p+2*z)%nx
                    yield x*ny+y,((x+1)%nx)*ny+y,rail
        else:
            for x in range(nx):
                for z in range(ny//2):
                    y=(p+2*z)%ny
                    yield x*ny+y,x*ny+(y+1)%ny,rail

def transport(field,p,nx,ny,back=False):
    out=[list(c) for c in field];flags=[];flow=[]
    for a,b,rail in edges(p,nx,ny):
        u,v,accepted=pair(field[a][rail],field[b][rail],back)
        out[a][rail],out[b][rail]=u,v
        flags.append(accepted)
        flow.append((a,b,rail,sub(v,field[b][rail]),sub(h(v),h(field[b][rail])),q(v)-q(field[b][rail])))
    return freeze(out),tuple(flags),tuple(flow)

def accounts(field):
    return (sumw(add(c[0],c[1]) for c in field),
            sumw(add(c[2],c[3]) for c in field),
            sumw(h(w) for c in field for w in c),
            sum(q(w) for c in field for w in c))

@lru_cache(maxsize=None)
def step(field,p,nx=2,ny=4):
    mid,flags,flow=transport(field,p,nx,ny)
    pairs=tuple(scatter(c) for c in mid)
    out,tags=tuple(x[0] for x in pairs),tuple(x[1] for x in pairs)
    assert accounts(field)==accounts(mid)==accounts(out)
    for before,after,tag in zip(mid,out,tags):
        assert scatter(after)==(before,3-tag if tag else 0)
    assert transport(mid,p,nx,ny,True)[0]==field
    return out,1-p,mid,tags,flags,flow

def rotate_columns(field,phases,ny=4):
    return tuple(tuple(mul(jp(phases[i//ny]),w) if rail<2 else w for rail,w in enumerate(c))
                 for i,c in enumerate(field))

def residue(w):
    c=tuple((w[i]-w[4])//5 for i in range(4))
    return sum(c)%5

def radiation(field): return tuple(c[2:] for c in field)
