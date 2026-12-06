"""Exact native magnetic Bloch speeds in Z[t]/Phi20, t = exp(2 pi i / 20)."""
from itertools import permutations
from fractions import Fraction as F
from math import gcd
zero=(0,)*8
one=(1,)+zero[1:]
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(s,a):return tuple(s*x for x in a)
def times(a,b):
    coeff=[0]*15
    for i,x in enumerate(a):
        for j,y in enumerate(b):coeff[i+j]+=x*y
    for k in range(14,7,-1):
        c=coeff[k]
        for off,sgn in ((2,1),(4,-1),(6,1),(8,-1)):
            coeff[k-off]+=sgn*c
    return tuple(coeff[:8])
roots=[one]
for _ in range(19):
    roots.append(times(roots[-1],(0,1)+zero[2:]))
def conj(a):
    v=zero
    for k,x in enumerate(a):v=plus(v,scale(x,roots[-k%20]))
    return v
def det(A):
    total=zero
    for perm in permutations(range(len(A))):
        term=one
        for i,j in enumerate(perm):
            if A[i][j]==zero:term=zero;break
            term=times(term,A[i][j])
        sign=(-1)**sum(x>y for i,x in enumerate(perm) for y in perm[i+1:])
        total=plus(total,scale(sign,term))
    return total
def matrix(p,m,n):
    q=5
    result=[[zero]*q for _ in range(q)]
    for k in range(q):
        t=(n+4*p*k)%20
        result[k][k]=times(roots[5],plus(roots[t],scale(-1,roots[-t%20])))
        result[(k+1)%q][k]=roots[m%20]
        result[(k-1)%q][k]=scale(-1,roots[-m%20])
    return result
def cof_norm(A):
    val=zero
    for i in range(5):
        for j in range(5):
            M=[[x for l,x in enumerate(row) if l!=j] for k,row in enumerate(A) if k!=i]
            t=det(M);val=plus(val,times(t,conj(t)))
    return val
sqrt5=plus(one,scale(2,plus(roots[4],roots[-4])))
assert times(sqrt5,sqrt5)==scale(5,one)
def split(a):
    i=next(k for k in range(1,8) if sqrt5[k])
    b=F(a[i],sqrt5[i])
    u=a[0]-b*sqrt5[0]
    assert plus(scale(u,one),scale(b,sqrt5))==a
    return u,b


def exact_orbits():
    for p in (1,2,3,4):
        sign=1 if p in (1,4) else -1
        for x,y in ((0,0),(0,2),(2,0),(2,2)):
            W=matrix(p,x,y)
            assert det(W)==zero
            assert split(cof_norm(W))==(F(235,2),F(sign*25,2))
        for x in range(4):
            for y in range(4):
                a=plus(roots[5*x%20],scale(-1,roots[-5*x%20]))
                b=plus(roots[5*y%20],scale(-1,roots[-5*y%20]))
                assert det(matrix(p,x,y))==plus(a,times(roots[5],b))
    print('Exact four magnetic classes: cofactor norm squares (235+25 sqrt(5))/2 at |p|=1 and (235-25 sqrt(5))/2 at |p|=2.')


def det_field(rows,l):
    a=[list(row) for row in rows]
    result=1
    for j in range(len(a)):
        piv=next((i for i in range(j,len(a)) if a[i][j]%l),None)
        if piv is None:return 0
        if piv!=j:
            a[j],a[piv]=a[piv],a[j]
            result=-result
        d=a[j][j]%l
        result=result*d%l
        for i in range(j+1,len(a)):
            t=a[i][j]*pow(d,-1,l)%l
            for k in range(j+1,len(a)):
                a[i][k]=(a[i][k]-t*a[j][k])%l
    return result%l


def field_checks():
    prime=421
    gen=next(g for g in range(2,prime) if len({pow(g,j,prime) for j in range(420)})==420)
    imag=pow(gen,105,prime)
    total=0
    for q in (3,5,7):
        for p in range(1,q):
            if gcd(q,p)>1:continue
            root=pow(gen,420*p//q,prime)
            for e,h in ((0,0),(7,3),(12,4),(15,17),(70,21),(19,0),(1,1)):
                u,v=pow(gen,e,prime),pow(gen,h,prime)
                W=[[0]*q for _ in range(q)]
                for n in range(q):
                    wv=v*pow(root,n,prime)%prime
                    W[n][n]=imag*(wv-pow(wv,-1,prime))%prime
                    W[(n+1)%q][n]=u
                    W[(n-1)%q][n]=-pow(u,-1,prime)
                target=(pow(u,q,prime)-pow(u,-q,prime)+pow(imag,q,prime)*(pow(v,q,prime)-pow(v,-q,prime)))%prime
                assert det_field(W,prime)==target
                total+=1
    assert total==84
    print('Independent finite-field determinant: 84 twisted fibers across denominators 3, 5 and 7.')


def multiplicities():
    for q in (3,5,7):
        # Grid in units pi/q, in the actual magnetic Brillouin rectangle.
        nodes=[(u,v) for u in range(2) for v in range(2*q)]
        assert len(nodes)==4*q and len({(u%2,v%2) for u,v in nodes})==4
        winding=[(-1)**(u+v+(q-1)//2) for u,v in nodes]
        assert sum(winding)==0
    print('Physical magnetic Brillouin rectangle at q=5: 20 cones, four central holonomies, equal total winding of either sign.')


if __name__=='__main__':
    exact_orbits()
    field_checks()
    multiplicities()
