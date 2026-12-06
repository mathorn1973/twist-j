"""Integer native plaquettes and signed link boundaries of a single simple loop."""
from collections import defaultdict, deque
from functools import lru_cache
from itertools import combinations, product
import resource
import sys


def orientation(x):
    return -1 if sum(x)%2 else 1


def moved(x, i, step=1):
    return x[:i] + (x[i] + step,) + x[i+1:]


def cycle(m):
    yz = [(y, z) for z in range(m) for y in (range(m) if z%2==0 else range(m-1,-1,-1))]
    walk = [(x, *yz[0]) for x in range(m)]
    for i in range(1,len(yz)):
        walk += [(x,*yz[i]) for x in (range(m-1,0,-1) if i%2 else range(1,m))]
    walk += [(0,*p) for p in reversed(yz[1:])]
    assert len(set(walk)) == len(walk) == m**3
    assert all(sum(abs(a-b) for a,b in zip(u,v))==1 for u,v in zip(walk,walk[1:]+walk[:1]))
    return [(u,v) for u,v in zip(walk,walk[1:]+walk[:1])]


def lower_shaft(m):
    box=tuple(product(range(m),repeat=3))
    holes=set()
    def bond(x,y):
        i=next(i for i in range(3) if x[i]!=y[i])
        return min(x,y),i
    for x in box:
        boundary=[i for i in range(3) if x[i] in (0,m-1)]
        if boundary:
            i=boundary[0];v=moved(x,i,-1 if x[i]==0 else 1)
        else:i=2;v=moved(x,i,1 if x[i]%2 else -1)
        holes.add(bond(x,v))
    flow={}
    for x in box:
        for i,sg in product(range(3),(-1,1)):
            a,k=bond(x,moved(x,i,sg))
            if (a,k) not in holes:flow[a,k]=orientation(a)
    def div(f):
        d=defaultdict(int)
        for (a,i),w in f.items():d[a]+=w;d[moved(a,i)]-=w
        return {k:v for k,v in d.items() if v}
    partial=div(flow)
    # On each outer y face there are two free rows. On each outer z
    # face the nonneutral sites are the boundary of an m by m square.
    perimeter=[(i,0) for i in range(m)]+[(m-1,j) for j in range(1,m)]+[(i,m-1) for i in reversed(range(m-1))]+[(0,j) for j in reversed(range(1,m-1))]
    for r in [-1,m]:
        paths=[[(x,r,z) for z in range(m)] for x in (0,m-1)]
        paths.append([(x,y,r) for x,y in perimeter])
        for path in paths:
            for u,v in zip(path[::2],path[1::2]):
                a,k=bond(u,v)
                assert (a,k) not in flow and partial[u]==-partial[v]
                flow[a,k]=-partial[a]
    assert div(flow)=={x:5*orientation(x) for x in box}
    assert len(flow)==5*m**3//2+12*m-8
    return flow


def cap(m,side):
    d=lower_shaft(m)
    target=defaultdict(int,{k:-v for k,v in d.items()})
    for u,v in cycle(m)[side::2]:
        a,b=sorted((u,v));i=next(i for i in range(3) if a[i]!=b[i])
        s=orientation(a)
        assert d[a,i]==s
        target[a,i]+=5*s
    # Hodge map the required one-cycle to a spatial two-cocycle.
    pp={}
    for (a,i),val in target.items():
        j,k=(i+1)%3,(i+2)%3
        pp[moved(a,i),min(j,k),max(j,k)]=val*(1 if j<k else -1)
    lo,hi=-3,m+3;r=range(lo,hi+1)
    X=list(product(r,repeat=3));neighbors=defaultdict(list)
    g={}
    for y,z in product(r,repeat=2):
        u,v=0,0
        for x in r:
            s=x,y,z
            for i,w in enumerate((0,u,v)):
                if s[i]<hi:g[s,i]=w
            u+=pp.get((s,0,1),0);v+=pp.get((s,0,2),0)
    def check(g):
        for x in X:
            for i,j in combinations(range(3),2):
                if x[i]==hi or x[j]==hi:continue
                assert g[x,i]+g[moved(x,i),j]-g[moved(x,j),i]-g[x,j]==pp.get((x,i,j),0)
    check(g)
    for (x,i),w in g.items():
        t=moved(x,i);limit=int(all(x[j] not in (lo,hi) for j in range(3) if j!=i))
        neighbors[x].append((t,limit-w));neighbors[t].append((x,limit+w))
    q=deque(X);inq=set(X);height=dict.fromkeys(X,0)
    while q:
        x=q.popleft();inq.remove(x)
        for y,cost in neighbors[x]:
            h=height[x]+cost
            if h>=height[y]:continue
            assert h>=-80, "failed bounded primitive"
            height[y]=h
            if y not in inq:inq.add(y);q.append(y)
    g={k:w+height[moved(*k)]-height[k[0]] for k,w in g.items()}
    check(g)
    assert max(map(abs,g.values()))<=1
    # A face of the dual 1-cochain crosses this primal positive face.
    cells={}
    for (s,k),val in g.items():
        if not val:continue
        i,j=(k+1)%3,(k+2)%3
        a=moved(moved(s,i,-1),j,-1)
        cells[(a,min(i,j),max(i,j))]=val*(1 if i<j else -1)
    return cells


def full_field(m,length):
    shaft=lower_shaft(m)
    cells={}
    for t in range(length):
        for (s,i),v in shaft.items():cells[((t,)+s,0,i+1)]=int(v)
    end_sizes=[]
    for h,(t,sg) in enumerate(((0,-1),(length,1))):
        f=cap(m,h)
        end_sizes.append(len(f))
        for (s,i,j),v in f.items():cells[((t,)+s,i+1,j+1)]=int(v)*sg
    expected={}
    for t in range(length):
        for x in product(range(m),repeat=3):expected[((t,)+x,0)]=orientation(x)
    for h,(t,sg) in enumerate(((0,-1),(length,1))):
        for x,y in cycle(m)[h::2]:
            a,b=sorted((x,y));i=next(i for i in range(3) if a[i]!=b[i])
            expected[((t,)+a,i+1)]=int(sg*orientation(a))
    # Direct cubical boundary on all four links of every occupied native
    # plaquette. No Hodge/curl routine is called in this test.
    bd=defaultdict(int)
    for (a,i,j),value in cells.items():
        assert abs(value)==1 and i<j
        bd[a,i]+=value
        bd[moved(a,i),j]+=value
        bd[moved(a,j),i]-=value
        bd[a,j]-=value
    assert {e:w for e,w in bd.items() if w}=={e:5*w for e,w in expected.items()}
    successor={};incoming=set()
    for (u,i),sg in expected.items():
        v=moved(u,i);a,b=(u,v) if sg>0 else (v,u)
        assert a not in successor and b not in incoming
        successor[a]=b;incoming.add(b)
    start=next(iter(successor));v=start;visited=set()
    while v not in visited:
        visited.add(v);v=successor[v]
    assert v==start and visited==incoming==set(successor)
    assert len(expected)==m**3*(length+1)
    assert len(cells)==length*len(shaft)+sum(end_sizes)
    peak=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    assert peak*(1 if sys.platform=="darwin" else 1024)<512*1024**2
    return len(cells),len(expected),tuple(end_sizes)


def check_cap(m,spacing,side):
    exchanges=cycle(m)[side::2]
    patch={}
    expected=set()
    for first,last in exchanges:
        a,b=sorted((first,last))
        i=next(j for j in range(3) if a[j]!=b[j])
        start=tuple(spacing*y for y in a)
        intervals=[range(x-1,x+3) for x in start]
        intervals[i]=range(start[i]+1,start[i]+spacing+1)
        for s in product(*intervals):
            assert s not in patch
            patch[s]=i
        for step in range(1,spacing+1):
            expected.add((i,moved(start,i,step)))
    thresholds=[j*spacing for j in range(m)]
    @lru_cache(maxsize=40_000)
    def label(x):
        t,*s=x
        b=sum((sum(v>T for T in thresholds)%2)<<j for j,v in enumerate(s))
        i=patch.get(tuple(s)) if t else None
        return b^(0 if i is None else 1<<i)

    @lru_cache(maxsize=120_000)
    def face(x,i,j):
        v=label(x)
        a=label(moved(x,i))
        b=label(moved(x,j))
        c=label(moved(moved(x,i),j))
        for w,u in [(v,a),(v,b),(a,c),(b,c)]:
            assert (u^w) in (0,1,2,4)
        if len({v,a,b,c})<4:return 0
        di,dj=(v^a).bit_length()-1,(v^b).bit_length()-1
        k=3-di-dj
        assert c==v^(1<<di)^(1<<dj)
        hi=(v>>k)&1
        if k==2 and not hi:return 0
        return ((-1 if (v>>di)&1 else 1)*(-1 if (v>>dj)&1 else 1)
                *(1 if di<dj else -1)*(-1 if k%2 else 1)*(1 if hi else -1))

    def charge(x,dims):
        ret=0
        for k,i in enumerate(dims):
            jj=dims[:k]+dims[k+1:]
            ret+=(-1 if k%2 else 1)*(face(moved(x,i),*jj)-face(x,*jj))
        assert ret in (-5,0,5)
        return ret//5
    # Only this rectangular collar can contain one of all three crossings.
    # The fine threshold vector stays spatially constant outside each axis.
    box=range(-3,thresholds[-1]+4)
    before={}
    after={}
    bridges={}
    for y in product(box,repeat=3):
        for t,store in [(0,before),(1,after)]:
            j=charge((t,*y),(1,2,3))
            if j:store[y]=j
        for i in range(3):
            dims=(0,)+tuple(j+1 for j in range(3) if j!=i)
            j=charge((0,*y),dims)
            if j:bridges[i,y]=(-1 if (i+1)%2 else 1)*j
    assert {p for p in product(thresholds,repeat=3)}==set(before)
    assert not after and set(bridges)==expected
    divergence={}
    for (i,y),j in bridges.items():
        a=moved(y,i,-1)
        divergence[a]=divergence.get(a,0)+j
        divergence[y]=divergence.get(y,0)-j
    assert {y:v for y,v in divergence.items() if v}==before
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss*(1 if sys.platform=="darwin" else 1024)
    assert rss<512*1024**2
    return len(before),len(bridges)


if __name__=="__main__":
    small=full_field(4,7)
    assert small==(2997,512,(363,1234))
    print("compact control: one simple cycle of 512 edges, 2997 native plaquettes")
    f,n,caps=full_field(8,80)
    assert (f,n,caps)==(115449,41472,(1563,4446))
    assert 14*n-5*f==3363 and 2**14<7**5
    assert f*2>=5*n-10
    print("direct native boundary: F=115449 N=41472, one oriented simple cycle; caps 1563 and 4446")
    print("integer threshold: 14N-5F=3363 and 2^14<7^5")
    for side in (0,1):
        assert check_cap(4,5,side)==(64,160)
    print("asymptotic construction controls: both 64-lane caps close at 160 signed transverse edges each")
