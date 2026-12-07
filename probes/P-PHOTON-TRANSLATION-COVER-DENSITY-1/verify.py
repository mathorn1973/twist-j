"""Finite-volume check in the exact real fifth-cyclotomic ring Z[phi]."""
from itertools import product
from math import isqrt


class Ring:
    def __init__(self, p):
        self.p = p

    def v(self, a, b=0):
        return (a % self.p, b % self.p) if self.p else (a,b)

    def add(self, x, y):
        return self.v(x[0]+y[0],x[1]+y[1])

    def mul(self, x, y):
        a,b = x
        c,d = y
        return self.v(a*c+b*d, a*d+b*c+b*d)

    def power(self, x, n):
        out = self.v(1)
        while n:
            if n % 2:
                out = self.mul(out,x)
            x = self.mul(x,x)
            n //= 2
        return out

    def conjugate(self, x):
        return self.v(x[0]+x[1],-x[1])

    def weight(self, j):
        return [self.v(4),self.v(1,1),self.v(2,-1),
                self.v(2,-1),self.v(1,1)][j % 5]

    def cosine_pair(self, j):
        return self.add(self.weight(j),self.v(-2))


def homogeneous(z):
    a,b,c = z
    return a*(b**5+c**5)-a**4*b*c+a*a*b*b*c*c-2*b**3*c**3


def scalar_h(R,z0,z1,z2):
    # z0 rational and z1,z2 conjugate; use Newton sums for the fifth power.
    assert z0[1] == 0 and R.conjugate(z1)==z2
    s,t = R.add(z1,z2), R.mul(z1,z2)
    assert s[1] == t[1] == 0
    a,s,t = z0[0],s[0],t[0]
    value = a*(s**5-5*t*s**3+5*t*t*s)-a**4*t+a*a*t*t-2*t**3
    return R.v(value)[0]


def theta_control():
    N = 1800
    base = 1 << 56
    modulus = 1 << (56*(N+1))
    # One packed integer for each series. Bound every signed coefficient
    # by the total number of six-tuples before cancellations.
    assert 6*(2*isqrt(N)+1)**6 < base//2
    theta=[sum(1 << (56*n*n) for n in range(-isqrt(N),isqrt(N)+1)
               if n%5==j) for j in (0,1,2)]
    assert homogeneous(theta) % modulus == 0


def cochain(m, s, q):
    L=m*s
    qsmall=q*pow(s*s,-1,5)%5
    def fluxdiff(x,y):
        return (qsmall*(x%m==0 and y%m==0)-q*(x==0 and y==0)) % 5
    # Integrate the row sums into a0, then the residual with zero row sum into a1.
    along_y=[0]
    for y in range(L):
        along_y.append((along_y[-1]-sum(fluxdiff(x,y) for x in range(L)))%5)
    assert along_y[-1]==0
    for y in range(L):
        slope=(along_y[y+1]-along_y[y])%5
        a1=0
        for x in range(L):
            newer=(a1+fluxdiff(x,y)+(slope if x==0 else 0))%5
            curl=(newer-a1-(slope if x==0 else 0))%5
            assert curl==fluxdiff(x,y)
            a1=newer
        assert a1==0


def ribbon_spin_sum(R,m,charge,repeat):
    # A true 4-D base with sizes (m,1,1,1). Compact spatial links are
    # three independent spins per slice. The seam twists only the first.
    traces=[]
    local=[R.power(R.weight(i),repeat) for i in range(5)]
    for q in (0,charge):
        acc=R.v(0)
        for word in product(range(5), repeat=m):
            w=R.v(1)
            for i in range(m):
                f=word[(i+1)%m]-word[i]+(q if i==m-1 else 0)
                w=R.mul(w,local[f%5])
            acc=R.add(acc,w)
        traces.append(acc)
    factor=R.mul(R.v(5**m),R.power(local[0],3*m))
    return R.mul(factor,R.mul(R.power(traces[0],2),traces[1]))


def cylinder_closed(R,m,q):
    # The nonzero one-spin electric eigenvalues are 10,5,5.
    charged=R.add(R.v(10**m),R.mul(R.v(5**m),R.cosine_pair(q)))
    trace0=10**m+2*5**m
    return R.mul(R.v(5**m*4**(3*m)*trace0**2),charged)


def fixed_dual_check(p,e):
    R=Ring(p)
    L=p**e
    V=L**4
    for q in range(5):
        t=q*pow(L*L,-1,5)%5
        primal=R.mul(R.v(5**4),R.power(R.mul(R.v(4**5),R.weight(t)),V))
        two=pow(2,V,p)
        # Six constant co-closed plaquette currents survive translation grouping.
        # Enumerate their orientations with the real character, paired with its conjugate.
        dual=R.v(0)
        for current in product((-1,0,1), repeat=6):
            coeff=pow(two,current.count(0),p)*pow(2,-1,p)
            term=R.mul(R.v(coeff),R.cosine_pair(q*L*L*current[0]))
            dual=R.add(dual,term)
        dual=R.mul(R.v(pow(5,4*V,p)),dual)
        assert dual==primal


def main():
    theta_control()
    print('G1 normalized Gaussian sextic, all coefficients through degree 1800: PASS')
    base=Ring(0)
    z=[cylinder_closed(base,1,j) for j in range(3)]
    integer=scalar_h(base,*z)
    assert integer*2048==125*z[0][0]**6
    for m in range(1,5):
        for j in range(5):
            assert ribbon_spin_sum(base,m,j,1)==cylinder_closed(base,m,j)
    for m,s in ((1,3),(2,3),(3,3),(5,3),(2,7),(4,9),(5,11),(2,27)):
        for q in range(5):
            cochain(m,s,q)
    print('G2 standard flux and pulled-back stack differ by an exact cochain: 40 instances')
    checks=0
    for p in (3,7,11,13,19):
        R=Ring(p)
        for e in (1,2):
            fixed_dual_check(p,e)
            for m in range(1,5):
                covered=[]
                for j in range(3):
                    smallcharge=j*pow(p**(2*e),-1,5)%5
                    value=ribbon_spin_sum(R,m,smallcharge,p**(4*e))
                    assert value==R.power(cylinder_closed(R,m,smallcharge),p**(4*e))
                    covered.append(value)
                h=scalar_h(R,*covered)
                smaller=scalar_h(base,*[cylinder_closed(base,m,j) for j in range(3)])
                assert h==smaller%p
                checks+=1
    print('G3 primal versus dual invariant fields on ten cubic covers, 50 flux comparisons: PASS')
    print(f'G4 full compact-spin sums, independent Fourier traces and integral cover congruences: {checks}')
    print('The analytic counting conclusion is restricted to fixed prime-factor count.')


if __name__=='__main__':
    main()
