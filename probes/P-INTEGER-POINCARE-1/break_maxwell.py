"""Blind midpoint spectral check from PREREG-B, without reading maxwell.py.

Uses determinant interpolation and a polynomial determinant, not a trace
recursion. All assertions are exact. No I/O on import.
"""
from fractions import Fraction
from itertools import permutations
from math import gcd


def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0:
        a.pop()
    return a


def add(a,b):
    out=[0]*max(len(a),len(b))
    for i,x in enumerate(a): out[i]+=x
    for i,x in enumerate(b): out[i]+=x
    return trim(out)


def pmul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return trim(out)


def divide(a,b):
    a=list(map(Fraction,trim(a)))
    b=list(map(Fraction,trim(b)))
    q=[Fraction(0)]*max(1,len(a)-len(b)+1)
    while any(a) and len(a)>=len(b):
        k=len(a)-len(b)
        v=a[-1]/b[-1]
        q[k]+=v
        for i,x in enumerate(b): a[k+i]-=v*x
        a=trim(a)
    return trim(q),trim(a)


def det(a):
    a=[list(map(int,row)) for row in a]
    n=len(a)
    last=1
    sign=1
    for k in range(n-1):
        if a[k][k]==0:
            pivot=next((i for i in range(k+1,n) if a[i][k]),None)
            if pivot is None: return 0
            a[k],a[pivot]=a[pivot],a[k]
            sign=-sign
        for i in range(k+1,n):
            for j in range(k+1,n):
                top=a[k][k]*a[i][j]-a[i][k]*a[k][j]
                assert top%last==0
                a[i][j]=top//last
        last=a[k][k]
        for i in range(k+1,n): a[i][k]=0
    return sign*a[-1][-1] if n else 1


def rank(a):
    a=[list(map(Fraction,row)) for row in a]
    if not a: return 0
    row=0
    for col in range(len(a[0])):
        pivot=next((k for k in range(row,len(a)) if a[k][col]),None)
        if pivot is None: continue
        a[row],a[pivot]=a[pivot],a[row]
        scale=a[row][col]
        a[row]=[x/scale for x in a[row]]
        for k in range(row+1,len(a)):
            scale=a[k][col]
            a[k]=[x-scale*y for x,y in zip(a[k],a[row])]
        row+=1
        if row==len(a): break
    return row


def characteristic(a):
    n=len(a)
    values=[det([[x*int(i==j)-a[i][j] for j in range(n)]
                 for i in range(n)]) for x in range(n+1)]
    out=[Fraction(0)]
    for x,value in enumerate(values):
        term=[Fraction(value)]
        denominator=1
        for y in range(n+1):
            if y!=x:
                term=pmul(term,[-y,1])
                denominator*=x-y
        out=add(out,[t/denominator for t in term])
    assert all(x.denominator==1 for x in out)
    return [int(x) for x in out]


def polynomial_det(a):
    out=[0]
    n=len(a)
    for p in permutations(range(n)):
        term=[(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))]
        for i in range(n): term=pmul(term,a[i][p[i]])
        out=add(out,term)
    return out


def audit(data):
    d1,d2,d3=(data[k] for k in ('D1','D2','D3'))
    r1,r2,r3=(rank(x) for x in (d1,d2,d3))
    n=len(d2)
    gram=[[sum(x*y for x,y in zip(d2[i],d2[j])) for j in range(n)] for i in range(n)]
    characteristic_ascending=characteristic(gram)
    assert r2==n, 'frozen expected zero electric harmonic dimension'
    harmonic=(n-r1-r2,len(d2[0])-r2-r3)
    assert harmonic==(0,0)
    pencil=[[[4*int(i==j)+gram[i][j],
              -8*int(i==j)+2*gram[i][j],
              4*int(i==j)+gram[i][j]] for j in range(n)] for i in range(n)]
    p=polynomial_det(pencil)
    content=0
    for x in p: content=gcd(content,abs(x))
    primitive=[x//content for x in p]
    if primitive[-1]<0: primitive=[-x for x in primitive]
    degree=len(primitive)-1
    bound=2*degree*degree
    polys={1:[-1,1]}
    surviving=[]
    tested=0
    for m in range(2,bound+1):
        poly=[-1]+[0]*(m-1)+[1]
        for d in range(1,m):
            if m%d==0:
                poly,rem=divide(poly,polys[d])
                assert rem==[0]
        polys[m]=poly
        if len(poly)-1<=degree:
            tested+=1
            _,rem=divide(primitive,poly)
            if rem==[0]: surviving.append(m)
    assert sum(primitive)!=0 and sum(x*(-1)**i for i,x in enumerate(primitive))!=0
    return {'characteristic_ascending':characteristic_ascending,
            'cayley_primitive_ascending':primitive,
            'cyclotomic_bound':bound,'cyclotomics_tested':tested,
            'surviving_orders':surviving,'harmonic_dimensions':list(harmonic),
            'method':'integer determinants, interpolation, polynomial determinant'}
