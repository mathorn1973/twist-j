"""Exact physical flux representatives, native edge incidences and primary spin sums."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def shift(x, axis, amount, sizes):
    a=list(x); a[axis]=(a[axis]+amount)%sizes[axis]
    return tuple(a)


def boundary_cell(x, axes, sizes):
    for k,axis in enumerate(axes):
        others=axes[:k]+axes[k+1:]; s=(-1)**k
        yield (shift(x,axis,1,sizes),others),s
        yield (x,others),-s


def differential(profile,faces,sizes):
    return {f:sum(s*profile.get(e,0) for e,s in boundary_cell(*f,sizes)) for f in faces}


def pairing(a,b):
    return sum(w*b.get(k,0) for k,w in a.items())


def compact_atom(x,sizes):
    center=(x,(2,3));field=Counter({center:5})
    for transverse in (0,1):
        for side in (-1,1):
            start=x if side==1 else shift(x,transverse,-1,sizes)
            for bottom,orientation in boundary_cell(start,(transverse,2,3),sizes):
                field[bottom]+=side*orientation
    return {p:v for p,v in field.items() if v}


def geometric_checks():
    for sizes in ((4,4,4,4),(4,5,3,7),(8,8,8,8)):
        sites=list(product(*(range(d) for d in sizes)))
        faces=[(x,a) for x in sites for a in combinations(range(4),2)]
        stack={p:1 for p in faces if p[0][:2]==(0,0) and p[1]==(0,1)}
        for x in ((0,0,0,0),tuple(d-1 for d in sizes)):
            edge=(x,(2,)); decor={p:w for p,w in differential({edge:1},faces,sizes).items() if w}
            assert len(decor)==6 and set(decor).isdisjoint(stack) and max(map(abs,decor.values()))==1
            def reflect(cell):
                v,axes=cell; u=list(v)
                u[2]=(2*x[2]+1-v[2]-int(2 in axes))%sizes[2]
                return (tuple(u),axes),(-1 if 2 in axes else 1)
            for carrier,sign in [(stack,1),(decor,-1)]:
                assert {q:s*w for p,w in carrier.items() for q,s in [reflect(p)]}=={p:sign*w for p,w in carrier.items()}
            current=Counter(); field=compact_atom(x,sizes)
            for p,w in field.items():
                for e,s in boundary_cell(*p,sizes):current[e]+=w*s
            assert len(field)==21 and all(abs(w)==1 for w in field.values())
            target={e:5*s for e,s in boundary_cell(x,(2,3),sizes)}
            assert {e:w for e,w in current.items() if w}==target
            assert pairing(field,decor)==current[edge]==5 and pairing(field,stack)==0
            # Arbitrary nonconstant native links: add one fixed edge for every q.
            links={(v,(i,)):(sum((a+1)*b*b for a,b in enumerate(v))+i)%5 for v in sites for i in range(4)}
            old=differential(links,faces,sizes)
            for q in range(5):
                shifted=dict(links); shifted[edge]=(shifted[edge]+q)%5
                new=differential(shifted,faces,sizes)
                assert all((new[p]+q*stack.get(p,0)-old[p]-q*(stack.get(p,0)+decor.get(p,0)))%5==0 for p in faces)
    print('G01 Native representatives, edge-centered reflections and 21-face charged witnesses PASS')


def qmul(a,b):
    return a[0]*b[0]+5*a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def thin_spin_and_gauge():
    # Positive directions in the 2^3 cube are doubled by the distinct return bonds.
    bonds=[(x,x^(1<<axis),axis) for x in range(8) for axis in range(3) if not x&(1<<axis)]
    ordinary=[(8,0),(3,1),(3,-1),(3,-1),(3,1)]  # 4 w(2 pi j / 5)
    middle=[(5,1),(5,-1),(0,0),(5,-1),(5,1)]  # 4 w(2 pi j / 5 + pi/5)
    factors=[[qmul(w,w) for w in profile] for profile in (ordinary,middle)]
    spin=[[0,0],[0,0]]; gauge=[0]*5
    for seven in product(range(5),repeat=7):
        s=(0,)+seven; unmarked=(1,0); adjacent=[]
        for x,y,axis in bonds:
            diff=(s[y]-s[x])%5
            if x==0:adjacent.append(diff)
            else:unmarked=qmul(unmarked,factors[0][diff])
        for row,fac in zip(spin,factors):
            w=unmarked
            for diff in adjacent:w=qmul(w,fac[diff])
            row[0]+=w[0];row[1]+=w[1]
        # Independently enumerate all flat mod-five dual 1-forms for the 3D gauge part.
        # One fixed spin and three periods parameterize each in exactly one way.
        rows=[]
        for axis in range(3):
            f=[(s[y]-s[x])%5 for x,y,i in bonds if i==axis]
            if any(v not in (0,1,4) for v in f):break
            row=[0]*5
            for h in range(5):
                back=[(h-v)%5 for v in f]
                if all(v in (0,1,4) for v in back):row[h]=1<<(f.count(0)+back.count(0))
            rows.append(row)
        if len(rows)==3:
            for h,w in enumerate(rows[2]):gauge[h]+=sum(rows[0])*sum(rows[1])*w
    assert spin==[[23629953257963520000000,0],[23495328179159040000000,0]]
    prob=Fraction(spin[0][0]-spin[1][0],2*spin[0][0]);assert prob==Fraction(133738,46948499)
    assert gauge==[43792198,7791168,113170,113170,7791168]
    freq={j:Fraction(gauge[j%5],sum(gauge)) for j in range(-2,3)}
    tilted={j:(1-prob)*freq.get(j,0)+prob*(freq.get(j-5,0)+freq.get(j+5,0))/2 for j in range(-7,8)}
    assert sum(tilted.values())==1 and all(v>0 for v in tilted.values())
    assert all(tilted[k]==(1-prob)*freq[k] and tilted[k]<freq[k] for k in (1,2))
    for j in range(5):
        old=sum(v for k,v in freq.items() if k%5==j);new=sum(v for k,v in tilted.items() if k%5==j)
        old1=sum(k*v for k,v in freq.items() if k%5==j);new1=sum(k*v for k,v in tilted.items() if k%5==j)
        assert old==new and old1==new1
    assert sum(k*k*v for k,v in tilted.items())-sum(k*k*v for k,v in freq.items())==25*prob
    print('G02 Native thin charge probability',prob,'and ordinary coefficients',freq[1],freq[2])
    print('G03 Two true harmonics change by the common factor',1-prob,'while five values and slopes agree')


def strict_ratio_carrier():
    sizes=(2,2,3);x=(0,0,0);edges=Counter()
    paths=[[(0,1)],[(0,-1)],[(2,1),(0,1),(2,-1)],[(2,-1),(0,1),(2,1)],[(1,1),(0,1),(1,-1)]]
    for path in paths:
        v=x
        for axis,sgn in path:
            dst=shift(v,axis,sgn,sizes);key=(v if sgn==1 else dst,axis)
            assert key not in edges;edges[key]=sgn;v=dst
        assert v==(1,0,0)
    current=Counter()
    for (v,axis),w in edges.items():current[v]+=w;current[shift(v,axis,1,sizes)]-=w
    assert {k:v for k,v in current.items() if v}=={(0,0,0):5,(1,0,0):-5}
    # Full 01 sheets at distinct available x3 positions produce every positive frequency.
    sizes=(2,2,1,3);stack={((0,0,0,i),(0,1)):1 for i in range(3)}
    for count in range(1,4):
        sheet={((a,b,0,c),(0,1)):1 for a,b,c in product(range(2),range(2),range(count))};bd=Counter()
        for p in sheet:
            for e,sgn in boundary_cell(*p,sizes):bd[e]+=sgn
        assert not any(bd.values()) and pairing(sheet,stack)==count
    print('G04 Larger thin carrier: five separate native paths, nonzero third harmonic, strict ratio change PASS')


def two_block_fourier_check():
    # Each one-face core and its four five-face caps have only one boundary loop
    # after all private link constraints are enforced. Retain all five residues.
    plain=[Fraction(0) for _ in range(5)]; middle=[Fraction(0) for _ in range(5)]
    for state in product((-1,0,1),repeat=5):
        total=sum(state);r=total%5
        mass=Fraction(1,2**(abs(state[0])+5*sum(abs(x) for x in state[1:])))
        plain[r]+=mass
        middle[r]+=mass*(-1 if ((total-r)//5)%2 else 1)
    atom=Fraction(1,2**21);loss=4*atom
    assert abs(middle[0])==plain[0]-loss
    assert all(abs(mid)<=p for mid,p in zip(middle,plain))
    # Two interacting residue blocks, with an external w(x)w(y)w(x+y).
    # Average two independent primary Z5 angles in exact Q(zeta_5).
    # This is a boundary-contraction fixture, not a measurement of a bulk torus.
    def value(profile,x):
        v=[Fraction(0)]*5
        for r,a in enumerate(profile):v[(x*r)%5]+=a
        return v
    def mul(a,b):
        return [sum(a[j]*b[(i-j)%5] for j in range(5)) for i in range(5)]
    w=[Fraction(1),Fraction(1,2),0,0,Fraction(1,2)]
    d=Fraction(1,2**24);reduced=plain[:];reduced[0]-=d
    assert 0<d<=loss and reduced[0]>=abs(middle[0])
    average=[Fraction(0)]*5
    for x,y in product(range(5),repeat=2):
        factors=[value(w,x),value(w,y),value(w,x+y)]
        for angle in (x,y):
            constant=value(plain,angle);constant[0]-=d;factors.append(constant)
        f=[1,0,0,0,0]
        for g in factors:f=mul(f,g)
        average=[u+t/25 for u,t in zip(average,f)]
    exterior=Counter()
    for a,b,c in product(range(5),repeat=3):exterior[(-a-c)%5,(-b-c)%5]+=w[a]*w[b]*w[c]
    grouped=sum(v*reduced[a]*reduced[b] for (a,b),v in exterior.items())
    triangle=sum(v*abs(middle[a])*abs(middle[b]) for (a,b),v in exterior.items())
    assert triangle<=grouped
    average[0]-=grouped
    assert len(set(average))==1
    print('G05 Two complete five-sheet block boundary sums and primary zero-mode subtraction PASS')


if __name__=='__main__':
    geometric_checks()
    thin_spin_and_gauge()
    strict_ratio_carrier()
    two_block_fourier_check()
