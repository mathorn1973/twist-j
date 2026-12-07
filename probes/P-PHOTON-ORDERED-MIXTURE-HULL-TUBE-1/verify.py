"""Exact audits of the Gaussian mixture region and its native 23-flux crossover."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt
import os
import resource
import sys


def guard():
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        rss *= 1024
    if rss > 256*1024**2:
        os._exit(137)


def theta_test():
    deg, radix = 1800, 2**48
    modulus = radix**(deg+1)
    theta = [0,0,0]
    for n in range(-isqrt(deg),isqrt(deg)+1):
        if n%5 < 3:
            theta[n%5] += radix**(n*n)
    a,b,c = theta
    left = a*(pow(b,5,modulus)+pow(c,5,modulus))+(a*b*c)**2
    right = pow(a,4,modulus)*b*c+2*(b*c)**3
    assert 6*85**6 < radix and (left-right)%modulus == 0


def homo(a,b,c):
    return a*(b**5+c**5)-a**4*b*c+a*a*b*b*c*c-2*b**3*c**3


# Polynomials in two variables, represented by exponent pairs.
P = {(5,0):1, (0,5):1, (1,1):-1, (2,2):1, (3,3):-2}


def diff(p, axis):
    return {(i-(axis==0),j-(axis==1)):v*(i,j)[axis]
            for (i,j),v in p.items() if (i,j)[axis]}


def pmul(p,q):
    out = Counter()
    for (i,j),a in p.items():
        for (k,l),b in q.items():
            out[i+k,j+l] += a*b
    return dict(out)


def curvature():
    du,dv = diff(P,0),diff(P,1)
    k = Counter()
    for sign,terms in ((1,(diff(du,0),dv,dv)), (-2,(diff(du,1),du,dv)),
                       (1,(diff(dv,1),du,du))):
        for ex,c in pmul(pmul(terms[0],terms[1]),terms[2]).items():
            k[ex] += sign*c
    return {ex:c for ex,c in k.items() if c}


def specialize(poly, u):
    ans = [0]*(1+max(j for i,j in poly))
    for (i,j),c in poly.items():
        ans[j] += c*u**i
    return ans


def determinant(mat):
    a = [r[:] for r in mat]
    sign, prev = 1, 1
    for j in range(len(a)-1):
        if a[j][j] == 0:
            candidates = [i for i in range(j+1,len(a)) if a[i][j]]
            if not candidates:
                return 0
            k = candidates[0]
            a[j],a[k] = a[k],a[j]
            sign *= -1
        pivot = a[j][j]
        for k in range(j+1,len(a)):
            for l in range(j+1,len(a)):
                n = pivot*a[k][l]-a[k][j]*a[j][l]
                a[k][l],rem = divmod(n,prev)
                assert rem == 0
        prev = pivot
    return sign*a[-1][-1]


def resultant(p,g):
    # For monic p, the determinant of multiplication by g in Z[v]/p.
    assert len(p)==6 and p[-1]==1
    cols = []
    for i in range(5):
        row = [0]*i+g
        for j in range(len(row)-1,4,-1):
            top = row[j]
            for k in range(5):
                row[j-5+k] -= top*p[k]
        cols.append((row+[0]*5)[:5])
    return determinant(cols)


def sylvester(p,g):
    # Shifted descending coefficients of p come before the rows of g.
    m,n=len(p)-1,len(g)-1
    matrix=[]
    for coefficients,count in ((p,n),(g,m)):
        for j in range(count):
            matrix.append([0]*j+list(reversed(coefficients))+[0]*(count-j-1))
    return determinant(matrix)


def ring_mul(x,y):
    # theta^2=1-theta, theta=(sqrt(5)-1)/2
    a,b=x
    c,d=y
    return a*c+b*d, a*d+b*c-b*d


def ring_pow(x,n):
    out=(1,0)
    while n:
        if n%2:
            out=ring_mul(out,x)
        x=ring_mul(x,x)
        n//=2
    return out


def ring_sum(xs):
    a,b=0,0
    for x,y in xs:
        a+=x
        b+=y
    return a,b


def ring_scale(k,x):
    return k*x[0],k*x[1]


def exceptional(poly):
    # u=theta/2, v=-(1+theta)/2; clear the power of 2 before evaluating.
    d=max(i+j for i,j in poly)
    return ring_sum(ring_scale(c*2**(d-i-j),ring_mul(ring_pow((0,1),i),
                    ring_pow((-1,-1),j))) for (i,j),c in poly.items())


def curve_test():
    assert sylvester([-3,1],[1,0,0,1])==28
    k=curvature()
    assert max(max(i,j) for i,j in k) <= 15
    for u in range(2,153):  # degree bound 5*15+15*5=150
        f=specialize(P,u)
        d=-u**5*(u**5-1)**2*(3456*u**10-837*u**5+256)
        r=(248832*u**10*(u**5-1)**10*(4*u*u+2*u-1)*
           (16*u**4-24*u**3+16*u*u-4*u+1)*(16*u**4+16*u**3+16*u*u+6*u+1))
        assert resultant(f,specialize(diff(P,1),u))==d
        g=specialize(k,u)
        assert resultant(f,g)==sylvester(f,g)==r
        if u==2:
            assert r==221341588225306836811096522752
        assert sum((2*u-1)**j for j in range(5)) == 16*u**4-24*u**3+16*u*u-4*u+1
        assert homo(1,u,u)==-u*u*(1-u)**2*(2*u*u+2*u+1)
        assert homo(1,u,1)==(1-u)**2*(u**3+2*u*u+u+1)
    assert 837**2 < 4*3456*256
    assert exceptional(P)==exceptional(k)==(0,0)


def fourier_test():
    # The affine transformation is checked on a grid exceeding degree six.
    for x,y in product(range(7),repeat=2):
        a,b,c=(1+2*x+2*y,0),(1-y,x-y),(1-x,y-x)
        terms=[]
        for sign,(i,j,k) in ((1,(1,5,0)),(1,(1,0,5)),(-1,(4,1,1)),
                             (1,(2,2,2)),(-2,(0,3,3))):
            terms.append(ring_scale(sign,ring_mul(ring_pow(a,i),
                         ring_mul(ring_pow(b,j),ring_pow(c,k)))))
        assert ring_sum(terms)==(125*homo(1,x,y),0)


def build_kernel():
    edges=[(p,p^(1<<i)) for p in range(4) for i in (0,1)]
    kernel=Counter()
    for j in product((-1,0,1),repeat=8):
        divergence=[0]*4
        for flux,(x,y) in zip(j,edges):
            divergence[x]-=flux
            divergence[y]+=flux
        kernel[tuple(x%5 for x in divergence)] += 2**j.count(0)
    assert sum(kernel.values())==4**8
    return kernel


def mmul(a,b):
    cols=list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col)) for col in cols] for row in a]


def sector_traces():
    kernel=build_kernel()
    all_states=list(product((-1,0,1),repeat=4))
    data=[]
    for h in range(5):
        states=[p for p in all_states if sum(p)%5==h]
        t=[[2**s.count(0)*kernel[tuple((x-y)%5 for x,y in zip(p,s))]
            for s in states] for p in states]
        assert all(w>0 for row in t for w in row)
        tr={0:len(t)}
        m=t
        for n in range(1,17):
            tr[n]=sum(m[i][i] for i in range(len(m)))
            if n<16:
                m=mmul(m,t)
        m=mmul(m,m)
        tr[32]=sum(m[i][i] for i in range(len(m)))
        data.append(tr)
        guard()
    assert sum(t[0] for t in data)==81 and data[1]==data[4] and data[2]==data[3]
    return data


def native_control(tr):
    # Four moving bonds at one 23 seam. All twenty remaining bonds stay native.
    hist=[Counter() for q in range(3)]
    classes=(0,1,2,2,1)
    for rest in product(range(5),repeat=7):
        a=(0,)+rest
        counts=[0,0,0]
        moving=[]
        for i,val in enumerate(a):
            for axis in (0,1,2):
                new=(a[i^(1<<axis)]-val)%5
                if axis==2 and i<4:
                    moving.append(new)
                else:
                    counts[classes[new]]+=1
        for q in range(3):
            c=counts.copy()
            for bond in moving:
                c[classes[(bond+q)%5]]+=1
            hist[q][tuple(c)]+=1
    z=[]
    for counts in hist:
        assert sum(counts.values())==5**7
        z.append(ring_sum(ring_scale(n*4**h0,ring_mul(ring_pow((2,1),h1),
                     ring_pow((1,-1),h2))) for (h0,h1,h2),n in counts.items()))
    a,b,c=[t[2] for t in tr[:3]]
    denom=a+2*b+2*c
    for q,num in ((1,(a-c,b-c)),(2,(a-b,c-b))):
        assert ring_scale(denom,z[q])==ring_mul(z[0],num)
    guard()


def tube_test(tr):
    for n in range(1,17):
        a,b,c=[t[n] for t in tr[:3]]
        assert a>b>c>0
        witness=homo(a,b,c)
        assert (witness>0 if n<=3 else witness<0)
    scale=10**6
    m0=tr[0][32]
    for i,lo,hi in ((1,816895,816896),(2,447121,447122)):
        s,b=tr[i][32],tr[i][16]
        assert lo**32*b*b*m0 < scale**32*s*s
        assert hi**32*m0*m0 > scale**32*s*tr[0][16]**2
    for t in tr[:3]:
        assert 0 <= Q(t[8]**2,t[16])-1 < Q(1,1000)
    err=1+Q(1,10**6)
    hi1,lo1,hi2,lo2=[Q(k,scale) for k in (816896,816895,447122,447121)]
    assert hi1**16*err<Q(1,8) and (lo1/hi2)**16/err>1
    assert lo2>hi1**4 and (lo2/hi1**4)**16/err**4>Q(101,100)
    x,k=Q(1,8),Q(101,100)
    assert 1-k+x**5*k**2+x**15*k**5<0 and k*x**3<1


def main():
    theta_test()
    curve_test()
    print("Gaussian boundary: theta sextic, ordered norm and Sylvester determinants, theta identity and negative exceptional root pass.")
    fourier_test()
    print("Native five-state Fourier transform multiplies the homogeneous sextic by exactly 125.")
    tr=sector_traces()
    native_control(tr)
    print("All 78125 physical spin configurations after the common-shift quotient reproduce both n=2 ratios.")
    tube_test(tr)
    print("Positive mixtures for the 23 stack: excluded at n=1,2,3; two finite stiffnesses suffice at every n>=4.")
    print("Exact n=1..16 trace signs and the uniform positive-spectrum remainder bound agree.")


if __name__=="__main__":
    main()
