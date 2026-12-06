"""Exact rotated trace, signed carrier, tensor reconstruction and window checks."""
from fractions import Fraction as Q
from itertools import product


def mul(a,b):
    cols=list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col)) for col in cols] for row in a]


def tr(ab):
    return sum(row[i] for i,row in enumerate(ab))


def character(k,x):
    return (-1)**bin(k & x).count('1')


def rotated():
    nstates=8
    ns=range(nstates)
    eigen=[8*x for x in (43,7,5,5,2,2,1,0)]
    A=[[sum(e*character(k,x^y) for k,e in enumerate(eigen))//8 for y in ns] for x in ns]
    B=[[(3*x+5*y+2*x*y)%9-4 for y in ns] for x in ns]
    assert all(abs(B[x][y])<=A[x][y] for x,y in product(ns,repeat=2))
    assert any(B[x][y]!=B[y][x] for x,y in product(ns,repeat=2))
    H=[[character(i,j) for i in ns] for j in ns]
    HBH=mul(mul(H,B),H)  # 8 times the orthonormal-basis representation.
    diag=mul(mul(H,A),H)
    assert all(diag[i][j]==(8*eigen[i] if i==j else 0) for i,j in product(ns,repeat=2))
    powers=[[[int(i==j) for j in ns] for i in ns]]
    for _ in range(11):powers.append(mul(powers[-1],A))
    trials=0
    for L in (5,8,11):
        Z=tr(powers[L]);assert Z==sum(e**L for e in eigen)
        for transpose in (False,True):
            bound=sum(eigen[i]**(L-2)*(HBH[j][i] if transpose else HBH[i][j])**2 for i,j in product(ns,repeat=2))
            assert bound<=64*Z
        for h in (0,3,7):
            shifted=[[B[x^h][y^h] for y in ns] for x in ns]
            for n in range(1,L):
                exact=tr(mul(mul(mul(B,powers[n-1]),shifted),powers[L-n-1]))
                grouped=Q(0);approx=Q(0);reverse_tv=Q(0)
                for i,j in product(ns,repeat=2):
                    if eigen[i]==eigen[j]==0:continue
                    large=max(eigen[i],eigen[j]);t=Q(min(eigen[i],eigen[j]),large)
                    weight=Q(large**(L-2)*HBH[i][j]*HBH[j][i]*character(i^j,h),64)
                    if eigen[i]>=eigen[j]:
                        grouped+=weight*t**(n-1);approx+=weight*t**(n-1)
                    else:
                        grouped+=weight*t**(L-n-1);approx+=weight*t**(L-2);reverse_tv+=abs(weight)
                assert grouped==exact and reverse_tv<=Z
                assert abs(grouped-approx)<=reverse_tv*Q(n-1,L-n)
                trials+=1
    print('rotated nonsymmetric insertions, null and equal energies: %d exact periodic traces'%trials)


def cadd(a,b):return (a[0]+b[0],a[1]+b[1])
def cmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cscale(n,a):return (n*a[0],n*a[1])
def cinv(a):
    d=a[0]**2+a[1]**2
    return (a[0]/d,-a[1]/d)


def abel():
    one=(Q(1),Q(0))
    for phase in ((Q(3,5),Q(4,5)),(Q(-5,13),Q(-12,13))):
        for t,lam in product((Q(0),Q(3,7),Q(1)),(Q(11,13),Q(1))):
            q=cscale(t*lam,phase);den=cadd(one,cscale(-1,q));u=one;partial=(Q(0),Q(0))
            for _ in range(13):partial=cadd(partial,u);u=cmul(u,q)
            total=cadd(partial,cmul(u,cinv(den)))
            assert cmul(cscale(lam,phase),total)==cmul(cscale(lam,phase),cinv(den))
    print('Abel continuation: both signs, finite ratio, contact and constant tail')


def integral_power(k):return Q(2,k+1) if k%2==0 else Q(0)

def legendre():
    # Independently generate P_n from Rodrigues' formula by integer products.
    from math import comb,factorial
    polys=[]
    for n in range(5):
        p={}
        for k in range(n+1):
            if 2*k<n:continue
            p[2*k-n]=Q(comb(n,k)*(-1)**(n-k)*factorial(2*k),2**n*factorial(n)*factorial(2*k-n))
        polys.append(p)
    def moment(p,k):return sum(c*integral_power(n+k) for n,c in p.items())
    def at(p,x):return sum(c*x**n for n,c in p.items())
    for i,j in product(range(5),repeat=2):
        assert sum(c*moment(polys[i],k) for k,c in polys[j].items())==(Q(2,2*i+1) if i==j else 0)
    terms={(0,0,0):9,(2,1,0):1,(1,0,3):-2,(0,4,0):3,(1,2,1):4}
    indices=list(product(range(5),repeat=3));coef={}
    for idx in indices:
        total=Q(0)
        for ex,c in terms.items():
            v=Q(c)
            for n,k in zip(idx,ex):v*=moment(polys[n],k)*Q(2*n+1,2)
            total+=v
        coef[idx]=total
    for x in ((Q(-3,4),Q(1,3),Q(2,7)),(Q(2,3),Q(-4,9),Q(5,8)),(Q(7,6),Q(1,2),Q(5,4))):
        direct=sum(c*x[0]**i*x[1]**j*x[2]**k for (i,j,k),c in terms.items())
        recon=sum(c*at(polys[i],x[0])*at(polys[j],x[1])*at(polys[k],x[2]) for (i,j,k),c in coef.items())
        assert recon==direct
    assert Q(6,5)**3<Q(7,4)
    print('tensor Legendre: 25 orthogonality pairs, 125 normalized coefficients, three points')


def propagation():
    d=Q(1,16)**512/(136*4**32);eps=d/128
    assert 16*eps**2<=d/2 and (d-16*eps**2)/64>=d/128
    prev,cur=1,7
    for n in range(1,22):
        assert cur<=16**n
        prev,cur=cur,14*cur-prev
    for a in (Q(1,8),Q(1,41),eps/3):
        H=128/a;D=1024/a;K=512*D
        for exponent in (1,3,6,9,13):
            for slack in (Q(1),Q(33,32),Q(63)):
                alpha=D*slack/64**exponent
                n=0
                while 64**n<D/alpha:n+=1
                beta=alpha/(4*16**n)
                assert beta**3*K**2>=alpha**5
                assert Q(16,2**16)<=Q(1,4096) and 8*H<=D
    print('seed and neighbor-cell mass: exact rational exponents and Remez amplification')


if __name__=='__main__':
    rotated()
    abel()
    legendre()
    propagation()
