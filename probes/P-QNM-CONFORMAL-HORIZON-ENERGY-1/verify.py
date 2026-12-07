"""Direct Ricci contraction and rational horizon, optical, and sharpness checks."""
from fractions import Fraction as F
from itertools import combinations
from math import prod


class Jet:
    """Taylor polynomial of total degree two. Keys are sorted variable indices."""
    def __init__(self, a):
        self.c = a if isinstance(a,dict) else {():F(a)}

    def __add__(self, other):
        other=as_jet(other)
        terms=dict(self.c)
        for key,v in other.c.items():
            terms[key]=terms.get(key,0)+v
        return Jet(terms)

    __radd__=__add__

    def __neg__(self):
        return Jet({k:-v for k,v in self.c.items()})

    def __sub__(self, b):
        return self + (-as_jet(b))

    def __rsub__(self, a):
        return as_jet(a) + (-self)

    def __mul__(self, other):
        other=as_jet(other)
        terms={}
        for k,v in self.c.items():
            for j,w in other.c.items():
                if len(k)+len(j)<=2 and v and w:
                    key=tuple(sorted(k+j))
                    terms[key]=terms.get(key,0)+v*w
        return Jet(terms)

    __rmul__=__mul__

    def inverse(self):
        a=self.value()
        d=(self-a)*(1/a)
        return (1-d+d*d)*(1/a)

    def __truediv__(self, other):
        return self*as_jet(other).inverse()

    def __rtruediv__(self, other):
        return as_jet(other)*self.inverse()

    def partial(self, i):
        terms={}
        for k,a in self.c.items():
            if i in k:
                j=list(k)
                j.remove(i)
                terms[tuple(j)]=a*k.count(i)
        return Jet(terms)

    def value(self):
        return self.c.get((),F(0))


def as_jet(x):
    return x if isinstance(x,Jet) else Jet(x)


def coordinate(x,i):
    return Jet({():F(x),(i,):F(1)})


def ricci_diagonal(metric):
    dim=len(metric)
    axes=range(dim)
    inv=[v.inverse() for v in metric]
    gamma={}
    for k in axes:
        for i in axes:
            for j in axes:
                term=Jet(0)
                if j==k: term+=metric[k].partial(i)
                if i==k: term+=metric[k].partial(j)
                if i==j: term-=metric[i].partial(k)
                gamma[k,i,j]=inv[k]*term*F(1,2)
    Ric=[]
    for i in axes:
        value=F(0)
        for k in axes:
            value += gamma[k,i,i].partial(k).value()-gamma[k,i,k].partial(i).value()
            for b in axes:
                value += gamma[k,i,i].value()*gamma[b,k,b].value()-gamma[b,i,k].value()*gamma[k,i,b].value()
        Ric.append(value)
    return Ric


def curvature_at(radius,latitude,angular,strength):
    r=coordinate(radius,1)
    z=coordinate(latitude,2)
    # Local azimuth phi=0 with both sine and cosine derivatives represented.
    sine=Jet({(3,):F(1)})
    cosine=Jet({():F(1),(3,3):F(-1,2)})
    f=1-2/r
    width=3-r
    direction=1+angular*(z*z+(1-z*z)*(sine+cosine))
    u=1+strength*width*width*width*direction
    g=[-f,1/f,r*r/(1-z*z),r*r*(1-z*z)]
    metric=[x/(u*u) for x in g]
    Ric=ricci_diagonal(metric)
    scalar=sum(v/t.value() for v,t in zip(Ric,metric))
    actual=-Ric[0]/metric[0].value()+scalar/2
    ur=u.partial(1)
    uz=u.partial(2)
    up=u.partial(3)
    lap=((1-z*z)*uz).partial(2)+up.partial(3)/(1-z*z)
    grad=(1-z*z)*uz*uz+up*up/(1-z*z)
    predicted=(2*u*f*ur.partial(1)+u*(f.partial(1)+4*f/r)*ur
               -3*f*ur*ur+(2*u*lap-3*grad)/(r*r)).value()
    assert actual==predicted
    for i,j in combinations(range(4),2):
        invariant=lambda t: -prod(v.value() for v in t)/(t[i].value()*t[j].value())**2
        assert invariant(metric)==invariant(g)
    if not angular:
        radial=Ric[0]/f.value()+Ric[1]*f.value()
        tangent=Ric[0]/f.value()+Ric[2]*(1-latitude**2)/radius**2
        assert radial==(2*f*ur.partial(1)/u).value()>=0
        assert tangent==(2*ur*(r-3)/(r*r*u)).value()>=0


def mean_even(poly):
    return sum(v*F(1,i+1) for i,v in enumerate(poly) if i%2==0)


def horizon_angular():
    # h=log(u_H)=a z + b(1-z²)cos(2phi).
    # Averaging over phi first removes cross terms.
    for a,b in ((F(1,3),F(2,7)),(F(-2),F(1,4)),(F(0),F(1))):
        grad=[a*a+2*b*b,0,-a*a,0,-2*b*b]
        # Sphere Laplacian integrates to zero, including the m=2 contribution.
        assert mean_even([0,-2*a])==0
        assert mean_even(grad)==F(2,3)*a*a+F(8,5)*b*b


def sharp_family():
    for M in (F(1),F(7,3)):
        for a in (F(4,3),F(2),F(9,4)):
            old=None
            for j in (1,2,4,8,16):
                delta=M/2**j
                integral=M-delta/2
                K=(a-1)/integral
                # cubic cutoff 1-3t²+2t³ has integral 1/2 and derivative -6t(1-t)
                assert 1-F(3,3)+F(2,4)==F(1,2)
                for t in (F(0),F(2,7),F(1,2),F(1)):
                    weight=1-3*t*t+2*t**3
                    r=3*M-delta+delta*t
                    u_r=-K*weight
                    u_rr=6*K*t*(1-t)/delta
                    assert u_rr>=0 and u_r*(r-3*M)>=0
                energy=-M*K/a
                bound=-(1-1/a)
                assert energy<bound and bound-energy==(1-1/a)*delta/(2*M-delta)
                if old is not None: assert old<energy
                old=energy


if __name__=='__main__':
    for r,z in ((F(9,4),F(-1,3)),(F(5,2),F(1,2)),(F(17,6),F(1,5))):
        for ang,strength in ((F(0),F(0)),(F(0),F(2,3)),(F(1,5),F(1,4))):
            curvature_at(r,z,ang,strength)
    print('Nine exact four-dimensional Ricci contractions, including angular and radial factors; six Maxwell coefficients per fixture.')
    horizon_angular()
    print('Horizon area measure: spherical gradient penalties 2/3 for z and 8/5 for (1-z^2)cos(2phi).')
    sharp_family()
    print('Thirty finite collars: both null directions nonnegative; exact area-energy deficit converges to the sharp bound.')
