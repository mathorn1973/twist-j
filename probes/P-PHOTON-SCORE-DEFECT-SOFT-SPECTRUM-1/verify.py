"""Exact primary checks of the score-defect covariance and soft transfer projection."""
from fractions import Fraction
from itertools import combinations, product
from math import isqrt


# Integer coefficients in 1, sqrt(5), sqrt(145), sqrt(725).
ZERO=(0,0,0,0)
ONE=(1,0,0,0)
W=((8,0,0,0),(3,1,0,0),(3,-1,0,0),(3,-1,0,0),(3,1,0,0))
X=(ZERO,ONE,(2,1,0,0),(-2,-1,0,0),(-1,0,0,0))
A=(5,-2,0,0)  # tan(pi/5)^2, X lists the score divided by tan(pi/5).


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def diff(a,b):
    return tuple(x-y for x,y in zip(a,b))


def scale(a,n):
    return tuple(n*x for x in a)


def mul(a,b):
    out=[0]*4
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                out[i^j]+=x*y*(5 if i&j&1 else 1)*(145 if i&j&2 else 1)
    return tuple(out)


def sum4(items):
    out=ZERO
    for x in items:
        out=add(out,x)
    return out


def sign(x):
    # Directed rational enclosures are ample for the finite windows and keep
    # all predicates exact, including equality at the linear-algebra fixtures.
    if x==ZERO:
        return 0
    den=10**36
    lower=upper=x[0]*den
    for v,n in zip(x[1:],(5,145,725)):
        root=isqrt(n*den*den)
        lower+=min(v*root,v*(root+1))
        upper+=max(v*root,v*(root+1))
    assert lower>0 or upper<0
    return 1 if lower>0 else -1


def matvec(matrix, v):
    return [sum4(mul(a,b) for a,b in zip(row,v)) for row in matrix]


def vacuum_ring():
    # The gauge-invariant transverse clock factor of the physical 3x1x1
    # spatial ring. Its positive Perron is in the constant-shift sector.
    states=[(0,a,b) for a,b in product(range(5),repeat=2)]
    spatial=[tuple((x[(j+1)%3]-x[j])%5 for j in range(3)) for x in states]
    weights=[mul(mul(W[f[0]],W[f[1]]),W[f[2]]) for f in spatial]
    def perron(f):
        twice_s=diff(sum4(W[p] for p in f),scale(ONE,12))
        return add(scale(ONE,576),mul((-13,0,5,0),twice_s))
    v=[perron(f) for f in spatial]
    assert all(sign(x)>0 for x in v)
    lam=scale((67,0,5,0),8000)
    m=[[ZERO]*25 for _ in states]
    # raw spatial weights multiply on the right, with unit changes absorbed in lam.
    e=[[[ZERO]*25 for _ in states] for _ in range(3)]
    h=[[[ZERO]*25 for _ in states] for _ in range(3)]
    for i,a in enumerate(states):
        for j,b in enumerate(states):
            for s in range(5):
                f=[(b[l]+s-a[l])%5 for l in range(3)]
                transition=mul(weights[j],mul(mul(W[f[0]],W[f[1]]),W[f[2]]))
                m[i][j]=add(m[i][j],transition)
                for l in range(3):
                    # At unit transverse extent the two opposite 01 faces cancel.
                    flux=diff(X[spatial[j][l]],X[spatial[i][l]])
                    electric_curl=diff(X[f[(l+1)%3]],X[f[l]])
                    e[l][i][j]=add(e[l][i][j],mul(transition,X[f[l]]))
                    h[l][i][j]=add(h[l][i][j],mul(transition,diff(flux,electric_curl)))
    assert matvec(m,v)==[mul(lam,x) for x in v]
    dv=[matvec(t,v) for t in h]
    ev=[matvec(t,v) for t in e]
    bv=[[mul(v[i],X[spatial[i][l]]) for i in range(25)] for l in range(3)]
    for l in range(3):
        motion=matvec(m,bv[l])
        for i in range(25):
            assert dv[l][i]==diff(diff(motion[i],mul(lam,bv[l][i])),diff(ev[(l+1)%3][i],ev[l][i]))
    norm=sum4(mul(w,mul(x,x)) for w,x in zip(weights,v))
    def norm2(vec):
        return sum4(mul(w,mul(x,x)) for w,x in zip(weights,vec))
    def project_modes(vectors,mode,ell):
        waves=[((1,1,1),1)] if mode==0 else [((2,-1,-1),1),((0,1,-1),3)]
        value=ZERO
        for wave,coeff in waves:
            packet=[sum4(scale(row[i],s) for row,s in zip(vectors,wave)) for i in range(25)]
            u=matvec(m,packet)
            assert matvec(m,u)==[scale(a,ell) for a in u]
            value=add(value,scale(norm2(u),coeff))
        return mul(A,value)
    results=[]
    for mode,ell,delta2 in ((0,16000,0),(1,208000,3)):
        # B,e,h have the same physical norm after multiplying the bare B by λ.
        bp=[[mul(lam,x) for x in row] for row in bv]
        bnum,enum,hnum=[project_modes(data,mode,ell) for data in (bp,ev,dv)]
        denominator=scale(mul(norm,mul(lam,lam)),ell*ell*(3 if mode==0 else 12))
        for eps in (Fraction(1,8),Fraction(19,24),Fraction(47,59),Fraction(63,64),Fraction(99,100)):
            a,b=eps.numerator,eps.denominator
            active=sign(diff(scale(ONE,b*ell),scale(lam,b-a)))>0
            # A single positive eigenvalue is visible in each odd Fourier packet.
            for value,top,bottom in ((bnum,a,2*b-a),(enum,a,2*b),
                                        (hnum,(1 if mode==0 else 2)*a**3+delta2*a*b*(2*b-a),b*b*(2*b-a))):
                measured=value if active else ZERO
                assert sign(diff(scale(denominator,top),scale(measured,bottom)))>=0
            results.append(int(active))
    print('Exact native 3-site vacuum, crossed electric and nonlinear cube vectors, two momenta and ten soft projections', ''.join(map(str,results)))


def cubic_quintic():
    # Independent use of the 210 multisets instead of an ordered-cube loop.
    from itertools import combinations_with_replacement
    from math import factorial
    count=0
    profiles=[]
    for faces in combinations_with_replacement(range(5),6):
        if sum(faces)%5:
            continue
        def sym(order):
            terms=[]
            for subset in combinations(faces,order):
                term=ONE
                for f in subset:
                    term=mul(term,X[f])
                terms.append(term)
            return sum4(terms)
        cube=mul(A,sym(3));quint=mul(mul(A,A),sym(5))
        assert diff(cube,quint)==sym(1)
        profiles.append((cube,quint))
        multiplicity=factorial(6)
        for f in range(5):
            multiplicity//=factorial(faces.count(f))
        count+=multiplicity
    assert count==3125
    assert any(mul(a,d)!=mul(b,c) for a,b in profiles for c,d in profiles)
    print('Cube score identity on every realizable orbit, ordered multiplicity and two independent nonlinear profiles',len(profiles),count)


def hodge_and_colours():
    # Cell-centred odd spatial/time characters pi and signed pi/3 all have
    # signed real symbols 2sin(p/2) in {−2,−1,0,1,2} on a six-period torus.
    axes=range(4);pairs=list(combinations(axes,2))
    grids=0
    for s in product((-2,-1,0,1,2),repeat=4):
        d=[[0]*6 for _ in axes]
        for missing in axes:
            triple=tuple(x for x in axes if x!=missing)
            for j,axis in enumerate(triple):
                d[missing][pairs.index(triple[:j]+triple[j+1:])]=(-1)**(missing+j)*s[axis]
        for i,j in product(axes,repeat=2):
            assert sum(a*b for a,b in zip(d[i],d[j]))==(i==j)*sum(x*x for x in s)-s[i]*s[j]
        grids+=1
    lengths=(4,6,7,3)
    labels=[]
    for n in lengths:
        steps=[2]*((-n)%5)+[1]*(n-((-n)%5))
        labels.append([sum(steps[:j])%5 for j in range(n)])
    def shift(x,k):
        return tuple((v+(i==k))%n for i,(v,n) in enumerate(zip(x,lengths)))
    def edges(x,i,j):
        return ((x,i),(shift(x,i),j),(shift(x,j),i),(x,j))
    coords=list(product(*(range(n) for n in lengths)))
    for a,b in pairs:
        for col in range(5):
            owner={}
            for x in coords:
                color=sum((-1 if j==b else 1)*labels[j][x[j]] for j in axes)%5
                if color==col:
                    for d in (a,b):
                        assert (x,d) not in owner
                        owner[x,d]=x
            for x in coords:
                for i,j in pairs:
                    assert len({owner[e] for e in edges(x,i,j) if e in owner})<=1
    print('Hodge Gram matrices and direct four-link incidence checks across all orientation colours',grids,30)


if __name__=='__main__':
    cubic_quintic()
    hodge_and_colours()
    vacuum_ring()
