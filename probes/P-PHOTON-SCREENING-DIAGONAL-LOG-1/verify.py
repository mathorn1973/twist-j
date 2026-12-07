"""Exact finite audits of the quantitative conditional screening theorem."""
from fractions import Fraction
from itertools import combinations, product


class Gaussian(tuple):
    """Minimal integer pair for the anchored four-period Hodge symbol."""
    def __new__(cls, re=0, im=0):
        return tuple.__new__(cls, (re, im))

    def __add__(self, other):
        return Gaussian(self[0]+other[0], self[1]+other[1])

    def __mul__(self, other):
        a,b = self
        c,d = other
        return Gaussian(a*c-b*d, a*d+b*c)

    def scaled(self, k):
        return Gaussian(k*self[0], k*self[1])

    def conjugate(self):
        return Gaussian(self[0], -self[1])


def exact_hodge_carrier():
    pairs = tuple(combinations(range(4), 2))
    symbols = [Gaussian(), Gaussian(-1,1), Gaussian(-2), Gaussian(-1,-1)]
    aggregate = [Fraction() for _ in pairs]
    count = 0
    for k in product(range(4), repeat=4):
        if not any(k):
            continue
        a = [symbols[i] for i in k]
        lam = sum(x*x+y*y for x,y in a)
        deriv = [[a[i].scaled(int(u==j)) + a[j].scaled(-int(u==i))
                  for u in range(4)] for i,j in pairs]
        w = [[sum((x*y.conjugate() for x,y in zip(left,right)), Gaussian())
              for right in deriv] for left in deriv]
        assert sum(w[i][i][0] for i in range(6)) == 3*lam
        for i,j in product(range(6), repeat=2):
            w2 = sum((w[i][v]*w[v][j] for v in range(6)), Gaussian())
            assert w2 == w[i][j].scaled(lam)
        for sign in (-1,1):
            # In units 12*lam, d=2/3 and t=sign/6.
            sx = [[Gaussian((4-sign)*lam*int(i==j)) + w[i][j].scaled(2*sign)
                   for j in range(6)] for i in range(6)]
            contrast = Gaussian()
            for i,j in product(range(6), repeat=2):
                aq = Gaussian(lam*int(i==j)) + w[i][j].scaled(-2)
                contrast = contrast + aq*sx[j][i]
            assert contrast == Gaussian(-6*sign*lam**2)
            axial = [sum((1-2*int(v in pair))*sx[i][i][0]
                         for i,pair in enumerate(pairs)) for v in range(4)]
            assert sum(axial)==0
            if sum(bool(x) for x in k)==1:
                v = next(i for i,x in enumerate(k) if x)
                assert axial[v] == -6*sign*lam
        for i in range(6):
            aggregate[i] += Fraction(w[i][i][0],lam)
        count += 1
    assert aggregate == [Fraction(count,2)]*6
    print(f'anchored 4D symbol: {count} momenta, both signed traces and six mean diagonals exact')


def packet_duality():
    size,prime = 11,353
    group = tuple(product(range(size), repeat=4))
    omega = next(x for x in range(2,prime) if pow(x,size,prime)==1)
    exc = [pow(omega,n,prime) for n in range(size)]
    steps = [1]+[0]*(size-1)
    for _ in range(5):
        steps = [steps[(x-1)%size]+steps[x]+steps[(x+1)%size] for x in range(size)]
    assert sum(steps)==3**5

    def base(x):
        a,b,c,d = (steps[t] for t in x)
        return a*b*c*d

    def shift(x,mu,by):
        return x[:mu]+((x[mu]+by)%size,)+x[mu+1:]

    def dft(data):
        for axis in range(4):
            data = {x:sum(exc[(-x[axis]*v)%size]*data[x[:axis]+(v,)+x[axis+1:]]
                          for v in range(size))%prime for x in group}
        return data

    mask,observable={},{}
    for x in group:
        lumps=[base(shift(x,i,3))+base(shift(x,i,-3)) for i in range(4)]
        mask[x]=(4*lumps[0]-sum(lumps))%prime
        v=[min(q,(-q)%size)**2 for q in x]
        total=sum(v)
        angular=[(4*b-total)*(1+total)**2 for b in v]
        assert sum(angular)==0
        observable[x]=angular[0]%prime
    mask_hat, data_hat = dft(mask), dft(observable)
    assert mask_hat[(0,0,0,0)] == 0
    for x in group:
        shifts=[exc[(3*q)%size]+exc[(-3*q)%size] for q in x]
        expected=(4*shifts[0]-sum(shifts))%prime
        for q in x:
            expected=expected*pow(1+exc[q]+exc[(-q)%size],5,prime)%prime
        assert mask_hat[x]==expected
    norm=pow(len(group),-1,prime)
    for scale in (1,2,4):
        inv=pow(scale,-1,size)
        spatial=sum(mask[x]*observable[tuple((scale*y)%size for y in x)] for x in group)%prime
        spectral=sum(mask_hat[tuple((-y)%size for y in x)]*
                     data_hat[tuple((inv*y)%size for y in x)] for x in group)*norm%prime
        assert spatial==spectral
    print(f'period-eleven convolution: {len(group)} complete Fourier checks and three rescaled pairings exact')


def tail_constants():
    q=Fraction
    assert q(2*6*80,8)/(1-q(1,2**12)) < 121
    assert q(4,3)+2+2/(1-q(1,2**12)) < 7
    for r in (1,2,13,251,16381):
        assert (2*r+1)**4-(2*r-1)**4==64*r**3+16*r
    for gap in (q(3,8),q(4,257),q(15,4096)):
        eps=gap/512
        assert 192*eps<gap/2
        threshold=12/eps
        ceil_log=next(k for k in range(40) if 2**k>=threshold)
        k_bound=7+2*ceil_log
        for anchor in (q(17,10),q(2),q(29,21)):
            factors=[anchor*q(2)**n for n in range(-36,37)]
            envelope=sum(min(r*r,2,2*(threshold/r)**12) for r in factors)
            assert envelope<k_bound
    print('explicit infinity-norm shell sizes, both dyadic tails and the logarithmic coefficient: PASS')


def cube_pair_pressure():
    # Every tuple of five outward fluxes determines the sixth. Each such flux
    # field is the coboundary of equally many link fields on this contractible cube.
    def mul(x,y):
        a,b=x
        c,d=y
        return (a*c+b*d, a*d+b*c+b*d)
    def plus(x,y):
        return x[0]+y[0],x[1]+y[1]
    def positive(x):
        a,b=x
        u=2*a+b
        if b==0: return u>0
        if u==0: return b>0
        if (b>0)==(u>0): return b>0
        return u*u>5*b*b if u>0 else 5*b*b>u*u
    weights=((8,0),(2,2),(4,-2),(4,-2),(2,2))
    score=((0,0),(1,0),(1,2),(-1,-2),(-1,0))
    z=moment1=moment2=(0,0)
    for first in product(range(5),repeat=5):
        outward=first+((-sum(first))%5,)
        weight=(1,0)
        for n in outward: weight=mul(weight,weights[n])
        # f0,f1 refer to outward top and bottom, opposite orientation.
        pair=mul((-7,4),mul(score[first[0]],score[first[1]]))
        z=plus(z,weight)
        moment1=plus(moment1,mul(weight,pair))
        moment2=plus(moment2,mul(weight,mul(pair,pair)))
    assert mul((33,0),moment1)==z
    assert positive(plus(mul(moment2,z),mul((-1,0),mul(moment1,moment1))))
    print('native free cube: 3125 fields, opposite-face source slope 1/33 and strictly positive curvature')


if __name__=='__main__':
    exact_hodge_carrier()
    packet_duality()
    tail_constants()
    cube_pair_pressure()
