"""Exact frozen checks for direction order and screening-gap polarity."""
from fractions import Fraction
from itertools import combinations, product


def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):return x[0]*y[0]+5*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def scl(n,x):return n*x[0],n*x[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]

def sign(x):
    a,b=x
    if a*b>=0:return (a+b>0)-(a+b<0)
    return ((a>0)-(a<0))*((a*a>5*b*b)-(a*a<5*b*b))


def primary_swap():
    # Exact reduced 3x3x1x1 primary host. The link in either unit direction
    # is a 3x3 compact clock model independent of the remaining gauge links.
    X=((0,0),(1,0),(2,1),(-2,-1),(-1,0))
    W=((8,0),(3,1),(3,-1),(3,-1),(3,1))
    coords=list(product(range(3),repeat=2))
    shifts=[[3*((i+a)%3)+(j+b)%3 for i,j in coords] for a,b in coords]
    momenta=((0,0),(1,0),(0,1),(1,1))
    totals=[[(0,0) for k in momenta] for axis in range(2)]
    seen=bytearray(5**8)
    multiplicities=0
    for ident in range(len(seen)):
        if seen[ident]:continue
        enc=ident;conf=[0]
        for j in range(8):conf.append(enc%5);enc//=5
        orbit=set()
        for shift in shifts:
            for sg in (-1,1):
                new=0
                for idx in reversed(shift[1:]):new=5*new+(sg*(conf[idx]-conf[shift[0]]))%5
                orbit.add(new)
        assert ident in orbit and all(not seen[i] for i in orbit)
        for i in orbit:seen[i]=1
        mult=len(orbit);multiplicities+=mult
        flux=[[ (conf[shifts[step][i]]-conf[i])%5 for i in range(9)] for step in (3,1)]
        weight=(mult,0)
        for row in flux:
            for j in row:weight=mul(weight,W[j])
        for axis,row in enumerate(flux):
            for h,(kx,ky) in enumerate(momenta):
                amplitudes=[(0,0)]*3
                for pos,(x,y) in enumerate(coords):
                    t=(kx*x+ky*y)%3
                    amplitudes[t]=add(amplitudes[t],X[row[pos]])
                power=(0,0)
                for i,j in ((0,1),(1,2),(2,0)):
                    delta=sub(amplitudes[i],amplitudes[j]);power=add(power,mul(delta,delta))
                totals[axis][h]=add(totals[axis][h],mul(weight,power))
    assert multiplicities==len(seen)==390625 and all(seen)
    base,high,low,both=totals[0]
    assert totals[1]==[base,low,high,both]
    assert sign(sub(high,base))>0 and sign(sub(base,low))>0
    assert sign(sub(high,both))>=0 and sign(sub(both,low))>=0
    print('Full primitive clock sector with both mixed orientations: 390625 fields, axial sign and transverse order',sub(high,low)[0]%1000003)


def periodic_kernels():
    # The spectral trace includes exact degeneracy, the zero eigenvalue, and
    # complex transverse Fourier coefficients with one transpose parity.
    lam=(0,2,3,3,7)
    for length,cosines in ((4,(2,0,-2,0)),(6,(2,1,-1,-2,-1,1))):
        for crossing in (False,True):
            moments=[]
            for t in range(length):
                total=0
                for i,a in enumerate(lam):
                    for j,b in enumerate(lam):
                        u,v=min(i,j),max(i,j)
                        strength=(u+2*v+1)**2+(2*u-v+3)**2
                        if crossing:
                            if t>0 and u!=v:total-=strength*(a**(length-t-1))*(b**(t-1))
                        else:total+=strength*(a**(length-t))*(b**t)
                moments.append(total)
            powers=[sum(v*cosines[q*t%length] for t,v in enumerate(moments)) for q in range(length//2+1)]
            if crossing:assert all(x<y for x,y in zip(powers,powers[1:]))
            else:assert all(x>y for x,y in zip(powers,powers[1:]))
    print('Rotated trace order at four- and six-period Fourier characters with degenerate and null sectors')


def compact_electric():
    n=3
    origin=(0,0,0)
    def shift(x,i,v):return tuple((a+v*(j==i))%n for j,a in enumerate(x))
    current={}
    def path(steps):
        x=origin
        for axis,sg in steps:
            y=shift(x,axis,sg);key=(x if sg==1 else y,axis)
            assert key not in current
            current[key]=sg;x=y
        assert x==(1,0,0)
    path([(0,1)])
    for other,sg in product((1,2),(-1,1)):
        path([(other,sg),(0,1),(other,-sg)])
    divergence={}
    for (x,d),v in current.items():
        y=shift(x,d,1);divergence[x]=divergence.get(x,0)+v;divergence[y]=divergence.get(y,0)-v
    assert len(current)==13 and {x:v for x,v in divergence.items() if v}=={origin:5,(1,0,0):-5}
    assert [sum(v for (x,j),v in current.items() if j==i) for i in range(3)]==[5,0,0]
    print('Compact native Gauss-law state: 13 ternary links, opposite charge-five sources, nonzero score insertion')


def contact_and_cone():
    # Ordered orientations are produced from an actual monotone input function
    # and an independently varied off-diagonal bounded positive covariance.
    pairs=list(combinations(range(4),2))
    for s in ((7,-2,1,0),(13,1,-1,1),(2,3,7,-4),(5,-5,0,1)):
        lam=sum(x*x for x in s)
        diag=[Fraction(2*lam+s[i]**2+s[j]**2,6*lam) for i,j in pairs]
        total=sum((1-Fraction(2*(s[i]**2+s[j]**2),lam))*d for (i,j),d in zip(pairs,diag))
        assert total<=0
    # Positive transfer with equal free end vectors; averaging displaced cuts
    # fails reflection positivity already after six primitive transfer steps.
    v=(1,1);powers=[v]
    for j in range(6):v=(2*v[0]+v[1],v[0]+v[1]);powers.append(v)
    matrix=[[sum(powers[a][i]*powers[6-a][j] for a in (2,3,4)) for j in range(2)] for i in range(2)]
    assert matrix==[[1321,820],[820,509]] and matrix[0][0]*matrix[1][1]-matrix[0][1]**2==-11
    print('Four exact projector orders and explicit displaced free-boundary form determinant -11')


if __name__=='__main__':
    primary_swap();periodic_kernels();compact_electric();contact_and_cone()
