"""Exact gates for finite native scalar spectroscopy. Python standard library."""
from fractions import Fraction as F
from itertools import product
from collections import Counter

# Q(sqrt(5),sqrt(89)), in the square-free monomial basis 1,x,y,xy.
def q(a=0,b=0,c=0,d=0):
    return tuple(map(F,(a,b,c,d)))
ZERO=q();ONE=q(1)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def scale(a,x):return tuple(a*b for b in x)
def mul(x,y):
    out=[F(0)]*4
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            common=i&j
            out[i^j]+=a*b*(5 if common&1 else 1)*(89 if common&2 else 1)
    return tuple(out)
def div(x,y):
    prod=ONE
    for mask in (1,2,3):
        conjugate=tuple((-a if ((index&mask).bit_count()%2) else a) for index,a in enumerate(y))
        prod=mul(prod,conjugate)
    norm=mul(prod,y)
    assert norm[0] and not any(norm[1:])
    return scale(1/norm[0],mul(x,prod))
def sums(items):
    total=ZERO
    for a in items:total=add(total,a)
    return total
def dot(x,y):
    return sums(mul(a,b) for a,b in zip(x,y))
def mv(A,v):return [dot(row,v) for row in A]
def mm(A,B):return [[dot(row,col) for col in zip(*B)] for row in A]
def tr(A):return sums(A[i][i] for i in range(len(A)))
def diag(v):return [[v[i] if i==j else ZERO for j in range(len(v))] for i in range(len(v))]

def geometry():
    for sizes in ((3,3,3),(3,4,5),(4,3,4)):
        points=list(product(*(range(n) for n in sizes)))
        seen=set()
        def move(x,d):
            p=list(x);p[d]=(p[d]+1)%sizes[d];return tuple(p)
        for x in points:
            for i,j in ((0,1),(0,2),(1,2)):
                chain=(((x,i),1),((move(x,i),j),1),((move(x,j),i),-1),((x,j),-1))
                for s in (-1,1):
                    label=tuple(sorted((e,c*s) for e,c in chain))
                    balance=Counter()
                    for (u,axis),v in label:
                        balance[u]-=v;balance[move(u,axis)]+=v
                    assert len(set(e for e,c in label))==4 and not any(balance.values())
                    assert label not in seen;seen.add(label)
        assert len(seen)==6*len(points)
    print('G01 Three periodic carriers: all individual Wilson Fourier characters distinct and Gauss-closed')

def ring():
    cosines=[ONE,q(F(-1,4),F(1,4)),q(F(-1,4),F(-1,4))]
    weights=[add(ONE,c) for c in cosines]
    mult=[1,2,2]
    inner=lambda u,v:sums(scale(F(n,5),mul(a,b)) for n,a,b in zip(mult,u,v))
    # Independent coordinate transfer on three actual even clock values.
    T=[[scale(F(mult[j],5),mul(mul(a,b),add(ONE,scale(F(1,2),mul(cosines[i],cosines[j])))))
        for j,b in enumerate(weights)] for i,a in enumerate(weights)]
    roots=[q(F(31,32),0,F(s*3,32)) for s in (1,-1)]
    lambdas=roots+[ZERO]
    identity=diag([ONE]*3)
    projectors=[]
    for n,value in enumerate(lambdas):
        op=identity
        for m,other in enumerate(lambdas):
            if n==m:continue
            op=mm(op,[[div(sub(cell,other if i==j else ZERO),sub(value,other)) for j,cell in enumerate(row)] for i,row in enumerate(T)])
        assert tr(op)==ONE and mm(op,op)==op
        projectors.append(op)
    assert all(sums(p[i][j] for p in projectors)==identity[i][j] for i in range(3) for j in range(3))
    source=[diag([ONE,ZERO,ZERO]),diag([ZERO,ONE,q(-1)])]
    produced=[]
    for projector in projectors[1:]:
        gram=[[tr(mm(mm(mm(projectors[0],di),projector),dj)) for dj in source] for di in source]
        assert gram[0][1]==gram[1][0]
        assert mul(gram[0][0],gram[1][1])==mul(gram[0][1],gram[0][1]) and gram[0][0]!=ZERO
        produced.append(gram)
    # Directions are inequivalent despite rank-one individual contributions.
    assert mul(produced[0][0][0],produced[1][0][1])!=mul(produced[1][0][0],produced[0][0][1])
    print('G02 Full two-site even transfer: two distinct rank-one connected energy/contact Gram matrices')
    true_vectors=[[mul(w,add(ONE,mul(sub(lam,q(F(3,2))),c))) for w,c in zip(weights,cosines)] for lam in roots]
    true_vectors.append([div(sub(scale(2,mul(c,c)),ONE),w) for w,c in zip(weights,cosines)])
    for j,v in enumerate(true_vectors):
        assert mv(T,v)==[mul(lambdas[j],a) for a in v]
        assert all(inner(v,u)==ZERO for u in true_vectors[:j])
    for i in (1,2):
        profile=[div(b,a) for a,b in zip(true_vectors[0],true_vectors[i])]
        v=mv(diag(profile),true_vectors[0])
        assert v==true_vectors[i]
        for j in (0,1,2):assert mv(projectors[j],v)==(v if i==j else [ZERO]*3)
    print('G03 Two bona fide algebraic angular readouts select exclusively finite energy or exact contact')

def thermal():
    # Use the full, unprojected three-time spin trace, including center charges.
    # Each cell weight is scaled by four; all twelve factors have a common scale.
    w=((8,0),(3,1),(3,-1),(3,-1),(3,1))
    def times(x,y):return x[0]*y[0]+5*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
    def fill(count,z,zz,mass,copies=1):
        i,j=min(z,5-z),min(zz,5-zz)
        count[i,j,0]+=copies*mass[0];count[i,j,1]+=copies*mass[1]
    def squared(z):return times(w[z],w[z])
    clocks=list(product(range(5),repeat=2))
    def zeta(a):return (a[1]-a[0])%5
    def step(a,b):
        return times(squared(zeta(a)),times(w[(b[0]-a[0])%5],w[(b[1]-a[1])%5]))
    K={(a,b):step(a,b) for a in clocks for b in clocks}
    raw=Counter()
    for a,b,c in product(clocks,repeat=3):
        fill(raw,zeta(a),zeta(b),times(times(K[a,b],K[b,c]),K[c,a]))
    other=Counter()
    for x,y,z in product(range(5),repeat=3):
        spatial=times(times(squared(x),squared(y)),squared(z))
        for a,b in product(range(5),repeat=2):
            delta=(-a-b)%5
            temporal=times(times(w[a],w[b]),w[delta])
            temporal=times(temporal,times(times(w[(a+y-x)%5],w[(b+z-y)%5]),w[(delta+x-z)%5]))
            # One common initial spin remains free after using the increments.
            fill(other,x,y,times(spatial,temporal),5)
    assert raw==other
    weights=[[q(raw[i,j,0],raw[i,j,1]) for j in range(3)] for i in range(3)]
    z=sums(v for row in weights for v in row)
    obs=((1,0,0),(0,1,-1))
    def mean(f):return sums(scale(f[i],weights[i][j]) for i,j in product(range(3),repeat=2))
    def centered(f,g):
        joint=sums(scale(f[i]*g[j],weights[i][j]) for i,j in product(range(3),repeat=2))
        return sub(mul(z,joint),mul(mean(f),mean(g)))
    a,b,c=centered(obs[0],obs[0]),centered(obs[0],obs[1]),centered(obs[1],obs[1])
    assert b==centered(obs[1],obs[0]) and all(x!=ZERO for x in (a,b,c))
    determinant=sub(mul(a,c),mul(b,b))
    def positive_real(x):
        u,v,other,extra=x
        assert other==extra==0
        if u>=0 and v>=0:return u+v>0
        if u<=0 and v<=0:return False
        return u*u>5*v*v if u>0 else 5*v*v>u*u
    assert positive_real(a) and positive_real(c) and positive_real(determinant)
    for k in (-7,-3,0,2,9):
        f=[k*i+j for i,j in zip(*obs)]
        assert centered(f,f)==sums((scale(k*k,a),scale(2*k,b),c))
    print('G04 Full three-time thermal clocks and orbit-increment sum recover all scalar Gram coefficients')

if __name__=='__main__':
    geometry()
    ring()
    thermal()
