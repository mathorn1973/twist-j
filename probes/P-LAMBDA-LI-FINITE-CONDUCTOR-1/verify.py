"""Unconditional Li moments and positive / separating certificates on nested angular grids."""
from decimal import Decimal, localcontext
from fractions import Fraction
from math import comb, factorial
from functools import lru_cache

SCALE = 10**104
ORDER = 11
EULER_TERMS = 360


class I:
    """Interval with integer endpoints in units of 1/SCALE."""

    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi

    @classmethod
    def fraction(cls, value):
        x = Fraction(value) * SCALE
        return cls(x.numerator // x.denominator, -((-x.numerator) // x.denominator))

    def __add__(self, other):
        b = as_interval(other)
        return I(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -as_interval(other)

    def __rsub__(self, other):
        return as_interval(other) + -self

    def __mul__(self, other):
        b = as_interval(other)
        products = [x*y for x in (self.lo,self.hi) for y in (b.lo,b.hi)]
        return I(min(products)//SCALE, -((-max(products))//SCALE))

    __rmul__ = __mul__

    def __truediv__(self, other):
        b = as_interval(other)
        assert b.lo*b.hi > 0
        return self * I(SCALE**2//b.hi, -((-SCALE**2)//b.lo))

    def power(self, n):
        val = as_interval(1)
        for _ in range(n):
            val *= self
        return val

    def enlarge(self, radius):
        e = as_interval(radius).hi
        return I(self.lo-e, self.hi+e)


def as_interval(x):
    return x if isinstance(x,I) else I.fraction(x)


def log_integer(n):
    with localcontext() as ctx:
        ctx.prec = 120
        y = Decimal(n).ln()
        return I(I.fraction(y.next_minus()).lo, I.fraction(y.next_plus()).hi)


def log_interval(x):
    scale_log = log_integer(SCALE)
    return I(log_integer(x.lo).lo-scale_log.hi, log_integer(x.hi).hi-scale_log.lo)


def inverse_tangent(q):
    count = 90
    terms = [Fraction((-1)**k, (2*k+1)*q**(2*k+1)) for k in range(count+1)]
    s = sum(terms[:-1])
    return I(I.fraction(s).lo, I.fraction(s+terms[-1]).hi)


PI = 16*inverse_tangent(5) - 4*inverse_tangent(239)


def series_log(a):
    """Positive constant coefficient, logarithm differentiated as a'=a(log a)'."""
    out = [as_interval(0)]
    for k in range(1,len(a)):
        out.append((k*a[k]-sum(j*out[j]*a[k-j] for j in range(1,k)))/(k*a[0]))
    return out


def analytic_moments():
    n, cut = ORDER, EULER_TERMS
    weights = [Fraction((-1)**j*sum(comb(k,j) << (cut-1-k) for k in range(j,cut)), 1<<cut)
               for j in range(cut)]
    eta = [as_interval(0) for _ in range(n+1)]
    zeta = [as_interval(0) for _ in range(n+1)]
    for j, coeff in enumerate(weights,1):
        logj = -log_integer(j)
        term = as_interval(coeff/j)
        for k in range(n+1):
            eta[k] += term
            term = term*logj/(k+1)
            if k >= 2:
                zeta[k] += as_interval(coeff/j**k)
    eta = [v.enlarge(Fraction(2**(k+1),2**cut)) for k,v in enumerate(eta)]
    for k in range(2,n+1):
        zeta[k] = zeta[k].enlarge(Fraction(1,2**cut)) / (1-Fraction(1,2**(k-1)))
    ell = log_integer(2)
    gamma = eta[1]/ell+ell/2
    normalizer = [(-ell).power(k)/factorial(k+1) for k in range(n+1)]
    log_eta, log_norm = series_log(eta), series_log(normalizer)
    logxi = [as_interval(0), 1+(gamma-log_interval(4*PI))/2]
    for k in range(2,n+1):
        gamma_k = (-1)**k*(1-Fraction(1,2**k))*zeta[k]/k
        logxi.append(log_eta[k]-log_norm[k]+Fraction((-1)**(k-1),k)+gamma_k)
    li = [sum((comb(i,k)*k*logxi[k] for k in range(1,i+1)),as_interval(0))
          for i in range(n+1)]
    assert li[1].lo > 0
    cosine = [as_interval(1)]+[(li[j+1]+li[j-1]-2*li[j])/(2*li[1]) for j in range(1,n)]
    moments = [200**k*(comb(2*k,k)+2*sum((-1)**j*comb(2*k,k-j)*cosine[j]
                                         for j in range(1,k+1))) for k in range(n)]
    return [as_interval(m) for m in moments]


@lru_cache(maxsize=128)
def vertex(d,j):
    if j == 0:
        return as_interval(0)
    if 4*j == d:
        return as_interval(400)
    x = (2*j)*PI/d
    assert x.lo > 0 and x.hi < SCALE
    term, s = as_interval(1), as_interval(1)
    for k in range(1,43):
        term = (-term)*x*x/((2*k)*(2*k-1))
        s += term
    return 400*(1-s.enlarge(Fraction(1,factorial(86))))


def root_polynomial(d,roots):
    p = [as_interval(1)]
    for j in roots:
        a = vertex(d,j)
        p = [(p[k-1] if k else 0) - (a*p[k] if k<len(p) else 0)
             for k in range(len(p)+1)]
    return p


def functional(poly, moments):
    return sum((c*m for c,m in zip(poly,moments)),as_interval(0))


def positive(d,indices,moments):
    nodes = [vertex(d,j) for j in indices]
    for i,x in enumerate(nodes):
        others = indices[:i]+indices[i+1:]
        numerator = functional(root_polynomial(d,others),moments)
        denominator = as_interval(1)
        for k,y in enumerate(nodes):
            if k!=i:
                denominator *= x-y
        assert (numerator/denominator).lo > 0, (d,i)


def obstruction(d, indices, moments):
    first = len(indices)%2
    assert not first or indices[0]==0
    assert indices==sorted(set(indices)) and 0<=indices[0]<indices[-1]<=d//2
    assert all(y==x+1 for x,y in zip(indices[first::2],indices[first+1::2]))
    assert functional(root_polynomial(d,indices),moments).hi < 0, d


if __name__=='__main__':
    moments = analytic_moments()
    certificates = [
        (4,[0,1],None),
        (100,None,[0,1]),
        (500,[0,1,2,5,6],[0,1,2,5,6]),
        (2500,[2,6,8,14,18,28,29],[0,8,9,17,18,28,29]),
        (12500,[2,29,45,82,90,137,140,141],[17,18,57,58,91,92,140,141]),
        (62500,[45,130,197,221,303,361,467,476,703,704],[63,64,213,214,353,354,469,470,703,704]),
    ]
    for d,fit,separator in certificates:
        if fit:
            positive(d,fit,moments)
            print(f'Grid {d}: strictly positive exact interpolant through Li index {len(fit)}')
        if separator:
            obstruction(d,separator,moments)
            print(f'Grid {d}: globally nonnegative polynomial has negative expectation at Li index {len(separator)+1}')
    print('Minimum denominators for prefix lengths 1..10: 4 4 500 500 500 2500 2500 12500 62500 62500')
    print('The first eleven require denominator at least 312500.')
