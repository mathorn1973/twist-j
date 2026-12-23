"""Exact acceptance checks for the fixed-convention isovector kernel."""
from fractions import Fraction as Q
from itertools import permutations
from math import comb, isqrt


def multiply(p, q):
    result = [Q(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            result[i + j] += a * b
    return result


def coefficient_check():
    order = 23
    root = [Q(1)]
    for n in range(1, order + 1):
        cross = sum(root[i] * root[n - i] for i in range(1, n))
        root.append((Q(n == 1) - cross) / 2)
    # Angular moments of a uniform 4D direction from beta integration.
    moments = [Q(1)]
    for n in range(1, order + 2):
        moments.append(moments[-1] * Q(2 * n - 1, 2 * n + 2))
    kernel = [(-1)**n * (moments[n] + 2*moments[n+1]) for n in range(order+1)]
    denominator = [root[0] + 1] + root[1:]
    comparison = multiply(multiply(denominator, denominator), kernel)
    assert comparison[:order+1] == [2 * (root[0] + 2)] + [2*x for x in root[1:]]
    assert all(moments[n] == Q(comb(2*n, n), (n+1)*4**n) for n in range(order+2))
    # Tensor trace and the temporal contraction on rational unit four-vectors.
    # The radial integration contributes pi^2*x dx and the Fu prefactor
    # contributes alpha/(2*pi^2) in the electromagnetic mass response.
    for r in range(1, 16):
        chart = (Q(r, 11), Q(4, 7), Q(-r, 13))
        norm = sum(v*v for v in chart)
        q = [(1-norm)/(1+norm)] + [2*v/(1+norm) for v in chart]
        projector = [[q[i]*q[j]-int(i==j) for j in range(4)] for i in range(4)]
        assert all(sum(q[i]*projector[i][j] for i in range(4))==0 for j in range(4))
        trace = sum(projector[i][i] for i in range(4))
        assert trace/2==Q(-3,2)
        assert -trace + 2*projector[0][0] == 1+2*q[0]**2
    assert kernel[0] == Q(3,2)
    return order+1


def polynomial_witness():
    nodes = [(Q(1), 2), (Q(2,3), 4), (Q(1,5), 2), (Q(3,7), 2)]
    poly = [0, 1]
    for node, multiplicity in nodes:
        for _ in range(multiplicity):
            poly = multiply(poly, [-node, 1])
    for node, multiplicity in nodes:
        jet = poly[:]
        for _ in range(multiplicity):
            assert sum(c * node**j for j, c in enumerate(jet)) == 0
            jet = [j*c for j, c in enumerate(jet) if j]
        assert sum(c * node**j for j, c in enumerate(jet)) != 0
    # x=(u+1)^2-1, E=exp(-u). Integrate monomials of the exponential.
    mass = sum(c*(Q(4,j*j)+Q(12,j**3)+Q(12,j**4))
               for j,c in enumerate(poly) if j)
    # A separate beta transform: after retaining (1-E)^2, only integer
    # derivatives of B(j,3) through order three are required.
    rest = [0,1]
    for node,multiplicity in nodes[1:]:
        for _ in range(multiplicity):
            rest = multiply(rest, [-node,1])
    second = 0
    for j,c in enumerate(rest):
        if not c:
            continue
        base = Q(2,j*(j+1)*(j+2))
        h,k,l = [sum(Q(1,(j+i)**power) for i in range(3)) for power in (1,2,3)]
        second += c*base*(4*h+6*(h*h+k)+2*(h**3+3*h*k+2*l))
    assert mass == second and mass>0
    return mass


def root_interval(rational):
    unit = 10**48
    n = isqrt(rational.numerator*unit**2//rational.denominator)
    return Q(n,unit), Q(n+1,unit)


def weight_interval(a,x):
    low, high = root_interval(1+Q(a,x))
    # 2(s+2)/(s+1)^2 decreases for s>=1.
    return tuple(2*(s+2)/((s+1)**2*x*x) for s in (high, low))


def matrix_test():
    xs = (1,5,9,23)
    rows = [[weight_interval(a,x) for x in xs] for a in (2,7,19)]
    rows.append([(Q(1),Q(1)) for _ in xs])
    lo, hi = Q(0), Q(0)
    for perm in permutations(range(4)):
        inversions = sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
        first,last=Q(1),Q(1)
        for i,j in enumerate(perm):
            left,right=rows[i][j]
            first*=left
            last*=right
        if inversions % 2:
            lo-=last
            hi-=first
        else:
            lo+=first
            hi+=last
    assert hi < 0 or lo > 0
    # Stable rational interval from exact integer endpoints in units 10^-12.
    scale=10**12
    integer=(lo*scale).__floor__()
    assert integer == (hi*scale).__floor__() and integer not in (0,-1)
    return integer,integer+1


def kernel_filter():
    weights=(1,-10,16)
    divisors=(1,2,4)
    moment=lambda n: sum(Q(w,d**n) for w,d in zip(weights,divisors))
    assert [moment(n) for n in (1,3,4,5)] == [0,0,Q(7,16),Q(45,64)]
    for i in range(2,144):
        # A dense rational parametrization of sqrt(1+y^2).
        t=Q(i,19)
        if t==1:
            continue
        y=abs(t-1/t)/2
        hyp=(t+1/t)/2
        assert hyp*hyp==1+y*y
        s=hyp/y
        g=2*(s+2)/(s+1)**2
        w=1/(1+hyp)
        assert g==2*y-3*y**3+4*y**4-y**5*(4*w+w*w)
    sharp=Q(4,7)*Q(9,4)*moment(5)
    assert sharp==Q(405,448) and Q(4,7)*sum(map(abs,weights))==Q(108,7)
    return sharp


def regulator_test():
    # Differentiate the primitive in s=sqrt(1+t), directly against tG(t)dt.
    for n in range(1,133):
        s=1+Q(n,37)
        assert 4*s*s-8+8/(1+s) == (s*s-1)*2*(s+2)/(1+s)**2*2*s
    ds=(1,4,16)
    weights=(1,-10,16)
    total=sum(Q(w,d*d) for w,d in zip(weights,ds))
    log_moment=sum(Q(w*p,d*d) for w,d,p in zip(weights,ds,(0,2,4)))
    finite=Q(4,7)*total*Q(20,3)-1
    log2=Q(4,7)*(4*log_moment-8*total)
    assert (finite,log2)==(Q(2,3),Q(-30,7))
    # For the additional tail x^-2/log(x/b), the exact sharp-cutoff
    # increments on each full dyadic logarithmic interval are log(2).
    for n in range(1,10):
        product=Q(1)
        for k in range(2**n,2**(n+1)):
            product*=Q(k+1,k)
        assert product==2
    return finite,log2


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    print('Spherical kernel Taylor coefficients:',coefficient_check())
    print('Four-node analytic null jet responds in mass:',polynomial_witness())
    print('Three Lamb rows and one mass row, determinant bin / 10^12:',*matrix_test())
    print('Three-mass recovery, sharp signed-moment error constant:',kernel_filter())
    print('UV finite conversion, rational and log(2) parts:',*regulator_test())
    print('A 1/log Wilson correction accumulates log(2) in each of nine successive log shells.')
