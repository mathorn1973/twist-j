"""Exact charge projection tests for the native transfer, including a full 2^3 spatial cube."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from collections import Counter


W = ((8,0),(3,1),(3,-1),(3,-1),(3,1))       # four times w
COS = ((4,0),(-1,1),(-1,-1),(-1,-1),(-1,1)) # four times cos


def mul(a,b):
    return a[0]*b[0]+5*a[1]*b[1], a[0]*b[1]+a[1]*b[0]


def divide(a,b):
    x,y=mul(a,(b[0],-b[1]))
    d=b[0]*b[0]-5*b[1]*b[1]
    return Q(x,d),Q(y,d)


def positive(p):
    x,y=p
    if x>=0 and y>=0:return x+y>0
    if x<=0 and y<=0:return False
    return x*x>5*y*y if x>0 else 5*y*y>x*x


def cavity():
    best=[(0,0),(0,0)]
    maximizers=[set(),set()]
    for s in combinations_with_replacement(range(5),6):
        factors=[]
        for a in range(5):
            v=(1,0)
            for k in s:v=mul(v,W[(a+k)%5])
            factors.append(v)
        total=tuple(map(sum,zip(*factors)))
        for k in (1,2):
            terms=[mul(mul(factors[i],factors[j]),COS[k*(i-j)%5]) for i in range(5) for j in range(5)]
            ratio=divide(tuple(map(sum,zip(*terms))),mul((4,0),mul(total,total)))
            old=best[k-1]
            if positive((ratio[0]-old[0],ratio[1]-old[1])):
                best[k-1]=ratio
                maximizers[k-1]={s}
            elif old==ratio:
                maximizers[k-1].add(s)
    den=1854283202
    assert best==[(Q(1485257643,den),Q(122776871,den)),(Q(936845675,den),Q(340280025,den))]
    for i,b in enumerate((Q(975,1000),Q(957,1000))):
        assert (0,0,0,2,2,2) in maximizers[i] and positive((b*b-best[i][0],-best[i][1]))


def actual_cube():
    # At N=1 all spatial W cancels in charge probabilities; same spatial
    # gauge group, and six incident structurally distinct links per site.
    edges=tuple((i,i^(1<<d)) for i in range(8) for d in range(3) if not i&(1<<d))
    cubes={}
    for n in range(13):
        for m in range(13-n):
            v=(1,0)
            for s in [0]*(24-2*n-2*m)+[1]*(2*n)+[2]*(2*m):
                v=mul(v,W[s])
            cubes[n,m]=v
    hist=Counter()
    for raw in product(range(5),repeat=7):
        g=(0,)+raw
        diffs=[(g[v]-g[u])%5 for u,v in edges]
        key=sum(s in (1,4) for s in diffs),sum(s in (2,3) for s in diffs),g[1]
        hist[key]+=1
    primary=[]
    for k in range(3):
        total=[0,0]
        for (n,m,r),count in hist.items():
            v=mul(cubes[n,m],COS[k*r%5])
            total[0]+=count*v[0];total[1]+=count*v[1]
        assert total[1]==0
        primary.append(Q(total[0],4*8**24*5**7))
    # Independently solve the local Gauss equations on the twelve unoriented
    # bonds after summing the two independent link characters per bond.
    # Difference residues of a pair with single-link weights (2,1,0,0,1).
    pair=tuple(sum([2,1,0,0,1][a]*[2,1,0,0,1][(a+d)%5] for a in range(5)) for d in range(5))
    assert pair==(6,4,1,1,4)
    tree={(i&(i-1),i) for i in range(1,8)}
    chords=tuple(e for e in edges if e not in tree)
    assert len(chords)==5
    dual=[]
    for k in range(3):
        weight=0
        for flow in product(range(5),repeat=5):
            need=[0]*8;need[0]=k;need[1]=-k
            p=1
            for (u,v),a in zip(chords,flow):
                need[u]+=a;need[v]-=a;p*=pair[a]
            for v in range(7,0,-1):
                u=v&(v-1);a=need[v]%5
                p*=pair[a];need[u]+=need[v]
            assert need[0]%5==0
            weight+=p
        dual.append(Q(weight,16**12))
    assert primary==dual and 0<dual[2]<dual[1]<dual[0]<1
    local=[1]
    for _ in range(6):
        nxt=[0]*5
        for a,v in enumerate(local):
            for b,w in enumerate((2,1,0,0,1)):nxt[(a+b)%5]+=v*w
        local=nxt
    u,v=(Q(3,4),Q(1,16))
    powers=[Q(2),u]
    while len(powers)<=6:powers.append(u*powers[-1]-v*powers[-2])
    assert Q(local[0],4**6)==(1+2*powers[6])/5
    return dual,Q(local[0],4**6)


def compact_time():
    # A 2x1x1 periodic spatial slice factorizes into axial and neutral
    # spectators. Direct spacetime axial primary integral, two sites, N=3.
    bins=[[0,0] for _ in range(5)]
    for values in product(range(5),repeat=7):
        links=(0,)+values[:5]
        times=(0,0,0,0)+values[5:]
        factor=(1,0)
        for t in range(3):
            for x in (0,1):
                s=(links[2*t+x]+times[2*t+1-x]-links[2*((t+1)%3)+x]-times[2*t+x])%5
                factor=mul(factor,W[s])
        j=(times[4]-times[5])%5
        bins[j][0]+=factor[0];bins[j][1]+=factor[1]
    moments=[tuple(map(sum,zip(*(mul(bins[i],COS[k*i%5]) for i in range(5))))) for k in range(5)]
    assert all(b==0 for a,b in moments)
    r=[Q(a,moments[0][0]) for a,b in moments]
    states=tuple(product((-1,0,1),repeat=2))
    z=[sum(Q(1,2**(3*((a!=0)+(b!=0)))) for a,b in states if (a-b)%5==k) for k in range(5)]
    assert r==[v/z[0] for v in z]==[1,Q(8,33),Q(1,66),Q(1,66),Q(8,33)]
    return z[0]/sum(z)


def combinatorics():
    for shape in ((2,2,2),(3,3,3),(3,4,5),(5,2,4)):
        sites=tuple(product(*(range(l) for l in shape)))
        colors=[[i%2 if i+1<l or l%2==0 else 2 for i in range(l)] for l in shape]
        def color(x):return sum(colors[k][x[k]] for k in range(3))%3
        for x in sites:
            for k in range(3):
                y=list(x);y[k]=(y[k]+1)%shape[k]
                assert color(x)!=color(y)
        matching=[(x,(x[0]+1,x[1],x[2])) for x in sites if x[0]%2==0 and x[0]+1<shape[0]]
        assert len({v for e in matching for v in e})==2*len(matching)
        assert 3*len(matching)>=len(sites)
    # Distinct dipole labels and the matching contribution including both signs.
    seen=set()
    total=Q(0)
    for f in product((-1,0,1),repeat=6):
        rho=tuple(v for s in f for v in (s%5,(-s)%5))
        seen.add(rho)
        total+=Q(1,4**(3*sum(s!=0 for s in f)))
    assert len(seen)==3**6 and total==(1+2*Q(1,4**3))**6


if __name__=="__main__":
    cavity()
    print("210 conditional profiles per character: exact fundamental and second-harmonic maxima pass")
    p,d=actual_cube()
    print("native spatial 2^3, N=1: global neutral",p[0],"unit dipole",p[1],"double dipole",p[2],"one-site neutral",d)
    print("native compact spatial 2x1x1, N=3: global neutral",compact_time(),"Polyakov ratios 8/33 and 1/66")
    combinatorics()
    print("all independent color classes and disjoint dipoles pass; matching fugacity checked for 729 distinct sectors")
