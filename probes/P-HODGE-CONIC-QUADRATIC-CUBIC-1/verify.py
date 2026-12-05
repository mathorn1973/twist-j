"""Finite projective atlas and the complete quadratic-texture cubic over Q(sqrt(5))."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from typing import NamedTuple


class Quadratic(NamedTuple):
    a: F
    b: F

    def __add__(x,y):
        if not isinstance(y,Quadratic):
            y=number(y)
        return Quadratic(x.a+y.a,x.b+y.b)

    __radd__=__add__

    def __neg__(x):
        return Quadratic(-x.a,-x.b)

    def __sub__(x,y):
        return x+(-y)

    def __mul__(x,y):
        if not isinstance(y,Quadratic):
            y=number(y)
        return Quadratic(x.a*y.a+5*x.b*y.b,x.a*y.b+x.b*y.a)

    __rmul__=__mul__

    def __truediv__(x,y):
        den=y.a*y.a-5*y.b*y.b
        assert den
        t=x*Quadratic(y.a,-y.b)
        return Quadratic(t.a/den,t.b/den)


def number(n):
    return Quadratic(F(n),F(0))


ZERO=number(0)
ONE=number(1)
LOW=Quadratic(F(-3,2),F(-1,2))
HIGH=Quadratic(F(-3,2),F(1,2))
REAL=((ONE,LOW,ONE),(LOW,LOW,ONE),(HIGH,HIGH,ONE),
      (HIGH,ONE,ONE),(ONE,HIGH,ONE),(LOW,ONE,ONE))
FINITE=((1,3,1),(1,3,2),(1,0,2),(1,4,1),(1,0,3),(1,4,3))
GEN=(((0,0,1),(1,0,2),(0,1,3)),((1,4,0),(3,3,0),(4,1,1)))
ID=tuple(tuple(int(i==j) for j in range(3)) for i in range(3))
METRIC=(2,2,2,3,0,3)
ALL=tuple(range(6))


def dot(v,w):
    return sum(a*b for a,b in zip(v,w))


def matrix_entries(fn):
    return tuple(tuple(fn(i,j) for j in range(3)) for i in range(3))


def add(a,b):
    return matrix_entries(lambda i,j:a[i][j]+b[i][j])


def mm(a,b):
    cols=tuple(zip(*b))
    return matrix_entries(lambda i,j:dot(a[i],cols[j]))


def comm(a,b):
    x,y=mm(a,b),mm(b,a)
    return matrix_entries(lambda i,j:x[i][j]-y[i][j])


def trace(a):
    return sum(a[i][i] for i in range(3))


def normalize(v):
    scale=pow(next(x%5 for x in v if x%5),-1,5)
    return tuple(x*scale%5 for x in v)


def group_actions():
    seen={ID}
    queue=[ID]
    while queue:
        a=queue.pop()
        for b in GEN:
            ab=mm(a,b)
            c=matrix_entries(lambda i,j:ab[i][j]%5)
            if c not in seen:
                queue.append(c)
                seen.add(c)
    assert len(seen)==60
    perm=[]
    for a in sorted(seen):
        points=[normalize(tuple(dot(row,v) for row in a)) for v in FINITE]
        perm.append(tuple(FINITE.index(v) for v in points))
    assert len(set(perm))==60
    return tuple(sorted(seen)),perm


def evaluate(c,v):
    x,y,z=v
    return dot(c,(x*x,y*y,z*z,x*y,x*z,y*z))%5


def texture(values):
    return tuple(min(x,(-x)%5) for x in values)


def form_product(u,v):
    a,b,c=u
    d,e,f=v
    return tuple(t%5 for t in (a*d,b*e,c*f,a*e+b*d,a*f+c*d,b*f+c*e))


def matchings(items):
    if not items:
        yield ()
        return
    for j in range(1,len(items)):
        for rest in matchings(items[1:j]+items[j+1:]):
            yield ((items[0],items[j]),)+rest


def projections():
    # The native positive metric is proportional to the matrix with diagonal 3
    # and off-diagonal 1. Its scalar cancels in each metric line projector.
    mats=[]
    for v in REAL:
        cov=tuple(sum(v)+2*x for x in v)
        den=dot(v,cov)
        p=matrix_entries(lambda i,j:v[i]*cov[j]/den)
        assert mm(p,p)==p and trace(p)==ONE
        mats.append(p)
    assert matrix_entries(lambda i,j:sum(p[i][j] for p in mats))==matrix_entries(lambda i,j:number(2*ID[i][j]))
    assert all(trace(mm(a,b))==number(F(1,5)) for a,b in combinations(mats,2))
    return mats


def symbolic(free):
    mats=projections()
    cube=lambda a,b,c:trace(mm(mm(a,b),c))
    hits=Counter()
    for matching in matchings(ALL):
        field=[0]*6
        e=[]
        for color,(a,b) in enumerate(matching):
            field[a]=field[b]=color
            e.append(add(mats[a],mats[b]))
        c=comm(e[1],e[2])
        r,s=comm(e[1],c),comm(e[2],c)
        coeff=(cube(r,r,r),3*cube(r,r,s),3*cube(r,s,s),cube(s,s,s))
        ok=tuple(field) in free
        k=number(F(-192,625) if ok else 0)
        assert coeff==(ZERO,-k,k,ZERO)
        hits[ok]+=1
    assert hits=={True:10,False:5}


def determinant_mod5(c):
    a,b,d,e,f,g=c
    e,f,g=3*e,3*f,3*g
    return (a*b*d+2*e*f*g-a*g*g-b*f*f-d*e*e)%5


def main():
    group,perms=group_actions()
    field_stabilizer=lambda field:sum(all(field[i]==field[p[i]] for i in ALL) for p in perms)
    free={f for f in product(range(3),repeat=6) if field_stabilizer(f)==1}
    rep=min(free)
    assert len(free)==60 and {tuple(rep[i] for i in p) for p in perms}==free
    assert all(sorted(Counter(f).values())==[2,2,2] for f in free)
    symbolic(free)
    print("60 free textures, one orbit, all fifteen exact symbolic matching cubics PASS")
    points=sorted({normalize(v) for v in product(range(5),repeat=3) if any(v)})
    assert len(points)==31 and {v for v in points if evaluate(METRIC,v)==0}==set(FINITE)
    sectors=Counter()
    images=Counter()
    all_forms={}
    for c in product(range(5),repeat=6):
        vals=tuple(evaluate(c,v) for v in FINITE)
        ok=texture(vals) in free
        all_forms[c]=ok
        images[vals]+=1
        det=determinant_mod5(c)
        tag='singular' if not det else 'square' if det in (1,4) else 'nonsquare'
        sectors[tag,ok]+=1
    assert len(images)==3125 and set(images.values())=={5}
    assert sum(1 for v in images if texture(v) in free)==240
    assert sum(all_forms.values())==1200
    assert sectors=={('singular',True):240,('singular',False):2985,
                     ('square',True):480,('square',False):5720,
                     ('nonsquare',True):480,('nonsquare',False):5720}
    # Independent changes of representative, nonresidue scaling, null metric shift.
    for c,ok in all_forms.items():
        assert all_forms[tuple((x+y)%5 for x,y in zip(c,METRIC))]==ok
        assert all_forms[tuple(2*x%5 for x in c)]==ok
    for v in FINITE:
        for c in ((1,4,0,2,3,1),(3,1,4,0,2,4)):
            original=texture((evaluate(c,v),))
            assert all(texture((evaluate(c,tuple(t*x%5 for x in v)),))==original for t in (1,2,3,4))
    print("15625 quadratic forms; 1200 active; nonsingular determinant classes 480+480 PASS")
    # Independent singular classification by actual lines in the dual finite plane.
    cut={u:sum(dot(u,v)%5==0 for v in FINITE) for u in points}
    assert Counter(cut.values())=={0:10,1:6,2:15}
    stabilized={u:{k for k,a in enumerate(group)
                   if normalize(tuple(dot(u,col) for col in zip(*a)))==u} for u in points}
    seen=set()
    active=0
    for u,v in combinations(points,2):
        c=form_product(u,v)
        geometric=(sorted((cut[u],cut[v]))==[0,2] and len(stabilized[u]&stabilized[v])==1)
        for t in (1,2,3,4):
            q=tuple(t*x%5 for x in c)
            assert determinant_mod5(q)==0 and q not in seen
            seen.add(q)
            assert all_forms[q]==geometric
            active+=all_forms[q]
    assert len(seen)==1860 and active==240
    assert not any(ok for c,ok in all_forms.items() if not determinant_mod5(c) and c not in seen)
    print("all split quadrics: 240 active, exactly free secant/external pairs; other singulars inactive PASS")
    assert sum(texture(v) in free for v in product(range(5),repeat=6))==960
    # For f=(2,phi-1,-phi) the Vandermonde discriminant is 125; q^3 flips
    # under complex conjugation. Compute this on the actual quadratic field.
    phi=Quadratic(F(1,2),F(1,2))
    f=(number(2),phi-ONE,-phi)
    delta=(f[0]-f[1])*(f[1]-f[2])*(f[2]-f[0])
    assert delta*delta==number(125)
    assert number(F(-192,625))*delta*delta*delta*delta==number(-4800)
    print("unconstrained fifth-root labels 960/15625; oriented cubic coefficient -4800 PASS")
    print("native quadratic conic atlas cubic classification PASS")


if __name__=="__main__":
    main()
