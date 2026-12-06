"""Exact moment duals, finite primal enumeration and a native Z5 transfer."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def k(r,n,d):
    return (r**d+r**(n-d))/(1+r**n)


def dk(r,n,d):
    return ((d*r**(d-1)+(n-d)*r**(n-d-1))*(1+r**n)
            -(r**d+r**(n-d))*n*r**(n-1))/(1+r**n)**2


def point(r,n):
    return k(r,n,1),k(r,n,2)


def slope(r,n):
    return dk(r,n,2)/dk(r,n,1)


def mix(points,weights):
    return tuple(sum(w*p[j] for w,p in zip(weights,points)) for j in (0,1))


def cross(u,v):
    return u[0]*v[1]-u[1]*v[0]


def diff(u,v):
    return u[0]-v[0],u[1]-v[1]


def grid_min(grid,n,target,a,b):
    vals=[point(r,n) for r in grid]
    best=None
    for i,j,l in combinations(range(len(grid)),3):
        u,v,w=[vals[z] for z in (i,j,l)]
        den=cross(diff(v,u),diff(w,u))
        assert den>0
        t=cross(diff(target,u),diff(w,u))/den
        s=cross(diff(v,u),diff(target,u))/den
        weights=1-t-s,t,s
        if min(weights)<0:
            continue
        p=sum(x for z,x in zip((i,j,l),weights) if a<grid[z]<b)
        best=p if best is None else min(best,p)
    assert best is not None
    return best


def central(a,b,n):
    A,B=point(a,n),point(b,n)
    sec=(B[1]-A[1])/(B[0]-A[0])
    def gap(q):
        return A[1]+sec*(q[0]-A[0])-q[1]
    lo,hi=a,b
    for _ in range(45):
        mid=(lo+hi)/2
        if slope(mid,n)<sec:
            lo=mid
        else:
            hi=mid
    upper=gap(point(lo,n))+(sec-slope(lo,n))*(k(hi,n,1)-k(lo,n,1))
    assert upper>=gap(point(hi,n))>0
    return (lo+hi)/2,lambda q:gap(q)/upper


def test_moment_geometry(n):
    a,b=F(1,5),F(4,5)
    c,lower=central(a,b,n)
    grid=sorted({F(0),F(1,10),a,F(1,4),c,F(3,4),b,F(9,10),F(1)})
    for end,inside in ((a,F(1,4)),(b,F(3,4))):
        E,Q=point(end,n),point(inside,n)
        g=slope(inside,n)
        def deficit(v):
            return v[1]-Q[1]-g*(v[0]-Q[0])
        other=b if end==a else a
        assert deficit(point(other,n))>=deficit(E)>0
        target=mix((E,Q),(F(3,5),F(2,5)))
        assert 1-deficit(target)/deficit(E)==grid_min(grid,n,target,a,b)==F(2,5)
    target=mix([point(r,n) for r in (a,c,b)],(F(1,4),F(2,5),F(7,20)))
    assert F(2,5)-F(1,10**16)<lower(target)<=grid_min(grid,n,target,a,b)==F(2,5)
    outside=mix([point(r,n) for r in (F(0),F(1))],(F(1,3),F(2,3)))
    assert grid_min(grid,n,outside,a,b)==0


def test_winding(n):
    coeff=(F(1),F(1,2),F(0),F(0),F(1,2))
    states=list(product(range(5),repeat=3))
    lam={q:prod(coeff[i] for i in q) for q in states}
    z=sum(x**n for x in lam.values())
    moments=[F(0)]*3
    inside=F(0)
    for q,w in lam.items():
        for step in (-1,1):
            v=lam[((q[0]+step)%5,q[1],q[2])]
            for d in (0,1,2):
                moments[d]+=w**(n-d)*v**d/(4*z)
            if max(w,v) and F(1,3)<min(w,v)/max(w,v)<F(2,3):
                inside+=w**n/(4*z)
    c0,c1,c2=moments
    assert c0==F(1,2)
    target=(c1/c0,c2/c0)
    exact=inside/c0
    assert exact==F(2**n+1,2**n+2)
    band=(F(1,3),F(2,3))
    _,lower=central(*band,n)
    assert lower(target)<=exact
    if n==16:
        Q=point(F(1,2),n)
        g=slope(F(1,2),n)
        def deficit(v):
            return v[1]-Q[1]-g*(v[0]-Q[0])
        tangent=1-deficit(target)/min(deficit(point(r,n)) for r in band)
        assert F(999,1000)<max(lower(target),tangent)<=exact
    return exact


if __name__=='__main__':
    for time in (4,5,8,16,36):
        test_moment_geometry(time)
    print('Periodic positive-transfer moments: strict three-point orientation and both tangent branches at N=4,5,8,16,36.')
    print('Exact independent primal triples: left/right 2/5, middle 2/5 within 1e-16, contacts/static mixture zero.')
    results=[str(test_winding(n)) for n in (4,8,16)]
    print('Native 125-state spatial winding: actual mass in (1/3,2/3) at N=4,8,16:',*results)
    print('At N=16 the two exact periodic moments alone force more than 999/1000 of equal-time spectral weight into this band.')
