"""Direct finite checks for the native oriented current network."""
from collections import Counter, deque
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

AXES=range(4)
PAIRS=tuple(combinations(AXES,2))
HALF=tuple(product(AXES,(1,-1)))
ORIGIN=(0,0,0,0)


def move(x,axis,step):
    return x[:axis]+(x[axis]+step,)+x[axis+1:]


def carrier(length):
    sites=tuple(product(*(range(n) for n in length)))
    loc={x:i for i,x in enumerate(sites)}
    edges=[]
    for x in sites:
        for axis in AXES:
            terms=[]
            for f,(i,j) in enumerate(PAIRS):
                if axis not in (i,j):continue
                other=j if axis==i else i
                sign=1 if axis==i else -1
                back=x[:other]+((x[other]-1)%length[other],)+x[other+1:]
                terms.extend(((6*loc[x]+f,sign),(6*loc[back]+f,-sign)))
            edges.append(terms)
    return sites,loc,edges


def flow(demand):
    # Antiparallel unit capacities store signed net current in the residual graph.
    cap=[[0]*10 for _ in range(10)]
    for u,(i,s) in enumerate(HALF):
        for v,(j,t) in enumerate(HALF):cap[u][v]=int(i!=j)
        cap[8][u]=max(0,demand[u]);cap[u][9]=max(0,-demand[u])
    residual=[row[:] for row in cap]
    amount=0
    while True:
        prev={8:None}; queue=deque([8])
        while queue and 9 not in prev:
            u=queue.popleft()
            for v,c in enumerate(residual[u]):
                if c and v not in prev:prev[v]=u;queue.append(v)
        if 9 not in prev:break
        v=9
        while prev[v] is not None:
            u=prev[v];residual[u][v]-=1;residual[v][u]+=1;v=u
        amount+=1
    assert amount==sum(max(0,b) for b in demand)
    return {(i,j,si,sj):si*sj*(cap[u][v]-residual[u][v])
            for u,(i,si) in enumerate(HALF) for v,(j,sj) in enumerate(HALF) if i<j}


def valence_and_extension():
    sites,loc,edges=carrier((4,)*4)
    for size in (1,2,3,4):
        cut=min(sum(HALF[i][0]!=HALF[j][0] for i in u for j in range(8) if j not in u)
                for u in combinations(range(8),size))
        assert cut==(6,10,12,12)[size-1]
    for u in combinations(HALF,3):
        assert any(all(a[0]!=b[0] for b in u if b!=a) for a in u)
    fold=[]
    for x in sites:
        for i,j in PAIRS:
            if any(x[k]%2 for k in AXES if k not in (i,j)):
                fold.append((None,0));continue
            center=[x[k]+(x[k]%2) for k in AXES]
            refl=[(-1)**(c//2) for c in center]
            si=refl[i]*(1-2*(x[i]%2));sj=refl[j]*(1-2*(x[j]%2))
            fold.append(((i,j,si,sj),prod(refl)*refl[i]*refl[j]))
    counts=Counter()
    for sig in product((-1,0,1),repeat=8):
        if sum(sig)!=0 or sig.count(1)>2:continue
        local=flow([5*x for x in sig]); assert len(local)==24
        field=[local[k]*s if s else 0 for k,s in fold]
        assert max(abs(x) for x in field)<=1
        div=[sum(field[p]*a for p,a in row) for row in edges]
        assert all(x%5==0 and abs(x)<=5 for x in div)
        for ix,(i,sg) in enumerate(HALF):
            tail=ORIGIN if sg==1 else move(ORIGIN,i,3)
            assert sg*div[4*loc[tail]+i]==5*sig[ix]
        for ix,x in enumerate(sites):
            for i in AXES:
                if any(x[k]%2 for k in AXES if k!=i):assert div[4*ix+i]==0
        counts[sig.count(1)]+=1
    assert counts=={0:1,1:56,2:420}
    print('oriented vertex patterns: 1+56+420; all 477 period-four extensions satisfy every edge equation')


def sharp_fields():
    sites,loc,edges=carrier((4,)*4)
    seen=set()
    odd=[(x,y) for x,y in product(range(4),repeat=2) if (x+y)%2]
    for bits in range(256):
        h={u:(1 if bits&(1<<k) else -1) for k,u in enumerate(odd)}
        j01=[]; field=[]
        for x,y,z,t in sites:
            s=(-1)**(z+t);p=h.get((x,y),0)
            a=s*(p-h.get((x,(y-1)%4),0));b=-s*(p-h.get(((x-1)%4,y),0))
            j01.extend((a,b,0,0));field.extend((s*p,a,a,b,b,0))
        assert sum(bool(v) for v in j01)==2*len(sites)
        assert all(sum(field[p]*a for p,a in row)==5*j for row,j in zip(edges,j01))
        seen.add(tuple(j01))
    assert len(seen)==256
    old=[]; target=[]
    for x,y,z,t in sites:
        a=(-1)**(y+z+t);b=(-1)**(x+z+t)
        old.extend(((a-b)//2,a,a,b,b,0));target.extend((a,b,0,0))
    assert all(sum(old[p]*a for p,a in row)==5*j for row,j in zip(edges,target))
    assert sum(bool(v) for v in target)==2*len(sites)
    print('saturation: previous sector and 256 distinct maximal currents on an even four-torus')


def cubical_boundary(chain):
    out=Counter()
    for (x,axes),weight in chain.items():
        for pos,axis in enumerate(axes):
            face=axes[:pos]+axes[pos+1:];sign=(-1)**pos
            out[move(x,axis,1),face]+=sign*weight
            out[x,face]-=sign*weight
    return {k:v for k,v in out.items() if v}


def atom(x):
    p=(x,(0,1));field=Counter({p:5})
    for k in (2,3):
        for off in (0,-1):
            shell=cubical_boundary({(move(x,k,off),(0,1,k)):1})
            for cell,value in shell.items():field[cell]+=-shell[p]*value
    assert len(field)==21 and set(map(abs,field.values()))=={1}
    assert cubical_boundary(field)==cubical_boundary({p:5})
    return field


def touching_atoms():
    first=atom(ORIGIN);second=atom((-1,-1,0,0))
    assert first.keys().isdisjoint(second)
    for flip in (1,-1):
        total=dict(first);total.update({k:flip*v for k,v in second.items()});d=cubical_boundary(total)
        assert len(d)==8 and set(map(abs,d.values()))=={5}
        central=[sg*d.get((ORIGIN if sg==1 else move(ORIGIN,i,-1),(i,)),0)//5 for i,sg in HALF]
        assert central.count(1)==central.count(-1)==2
    print('localized contact: 42 distinct occupied faces, two native loops, both relative signs')


# Exact pair a+b sqrt(5) for endpoint weights in a signed chain.
def mul(u,v):return (u[0]*v[0]+5*u[1]*v[1],u[1]*v[0]+u[0]*v[1])
def add(u,v):return (u[0]+v[0],u[1]+v[1])
def times(u,c):return (u[0]*c,u[1]*c)


def private_stars_and_chains():
    for m in (4,5,6):
        counts=Counter()
        for e in product((-1,0,1),repeat=m):
            if sum(e)%5==0:counts[e]=Q(1,2**sum(abs(v) for v in e))
        assert counts[(0,)*m]==1
        for i,j in combinations(range(m),2):
            e=tuple((k==i)-(k==j) for k in range(m))
            assert counts[e]==counts[tuple(-v for v in e)]==Q(1,4)
            assert counts[e]>=Q(1,2*m)
    for m in range(2,8):
        for signs in ((1,)*(m-2),tuple((-1)**j for j in range(m-2))):
            direct=(Q(0),Q(0))
            for shared in product((-1,0,1),repeat=m-1):
                b0=(Q(0),Q(1,16)) if shared[0] else (Q(1,16),Q(0))
                b1=(Q(0),Q(1,16)) if shared[-1] else (Q(1,16),Q(0))
                term=times(mul(b0,b1),Q(1,2**sum(map(bool,shared))))
                for i,(x,y) in enumerate(zip(shared,shared[1:])):
                    if x and y:fac=Q(1,4) if x*y==signs[i] else 0
                    else:fac=Q(1,16) if x or y else 0
                    term=times(term,fac)
                direct=add(direct,term)
            v0,v1=(Q(1,16),Q(0)),(Q(0),Q(1,16))
            for _ in range(m-2):
                v0,v1=times(v1,Q(1,16)),times(add(v0,times(v1,2)),Q(1,16))
            assert direct==add(times(v0,Q(1,16)),mul((Q(0),Q(1,16)),v1))
    assert 8<9  # (1+sqrt(2))^2 < 6 iff 2 sqrt(2) < 3.
    assert Q(43,10)**14*8*Q(6,256)**6<1
    print('touching stars: private Fourier domination and reduced matrix equal signed sums through seven edges')


def rank_checks():
    def first_edges(word):
        x=ORIGIN; chosen={}
        for axis,sg in word:
            if sg==1 and sum(x)>=0:chosen.setdefault(sum(x),(x,axis))
            x=move(x,axis,sg)
        return {h:chosen[h] for h in range(max(0,sum(x)))}
    def validate(chosen):
        faces={}
        for rank,(x,axis) in chosen.items():
            for j in AXES:
                if j==axis:continue
                pair=tuple(sorted((axis,j)))
                for p in (x,move(x,j,-1)):faces.setdefault((p,pair),[]).append(rank)
        pairs=[tuple(sorted(v)) for v in faces.values() if len(v)>1]
        assert all(len(p)==2 and p[1]==p[0]+1 for p in pairs)
        assert len(set(pairs))==len(pairs)
    for word in product(AXES,repeat=5):validate(first_edges([(j,1) for j in word]))
    validate(first_edges([(0,1),(1,1),(0,-1),(2,1),(3,1),(2,-1),(1,1),(0,1),(2,1)]))
    z=Q(1,8)
    for size in (3,5,6):
        distribution=Counter()
        def walk(last,n,back):
            if n==size:
                distribution[back]+=1;return
            for item in HALF:
                if last is not None and item==(last[0],-last[1]):continue
                walk(item,n+1,back+int(item[1]<0))
        walk(None,0,0)
        forward,down=Q(4),4*z
        for _ in range(size-1):forward,down=4*forward+3*down,z*(3*forward+4*down)
        assert sum(v*z**k for k,v in distribution.items())==forward+down
    assert 4+3*z*Q(4,5)<=Q(43,10) and 3+4*z*Q(4,5)<=Q(43,10)*Q(4,5)
    print('geometric paths: 1024 geodesics, a detour, and exact tilted walk counts; stretch bound 7/6')


if __name__=='__main__':
    valence_and_extension()
    sharp_fields()
    touching_atoms()
    private_stars_and_chains()
    rank_checks()
