"""Exact native joint-support, integer Fourier and diagnostic checks. Python standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt, prod


def geometry(L):
    def move(x, axis):
        point = list(x)
        point[axis] = (point[axis] + 1) % L
        return tuple(point)

    def bd(cell):
        point, axes = cell
        for i, direction in enumerate(axes):
            sub = axes[:i] + axes[i+1:]
            sign = (-1)**i
            yield (move(point, direction), sub), sign
            yield (point, sub), -sign

    def boundary(field):
        out = Counter()
        for face, v in field.items():
            for edge, s in bd(face):
                out[edge] += s*v
        return {edge:v for edge,v in out.items() if v}

    def atom(point, pair):
        core = point, pair
        field = Counter({core:1})
        for direction in sorted(set(range(4))-set(pair)):
            before = list(point)
            before[direction] = (before[direction]-1)%L
            for source in (point, tuple(before)):
                cube = dict(bd((source,tuple(sorted((*pair,direction))))))
                sign = -cube[core]
                field[core] += 1
                field.update({face:sign*v for face,v in cube.items()})
        clean = {f:v for f,v in field.items() if v}
        assert len(clean)==21 and set(abs(v) for v in clean.values())=={1}
        assert boundary(clean)=={e:5*s for e,s in bd(core)}
        return clean

    B = {((0,0,z,w),(0,1)) for z,w in product(range(L),repeat=2)}
    locations = list(product(range(0,8*(L//8),8),repeat=4))
    marks = {(x,(2,)):(-1)**(i%3) for i,x in enumerate(locations)}
    seen, touched = set(), set()
    for x in locations:
        a = atom(x,(2,3))
        edges = {e for f in a for e,_ in bd(f)}
        assert edges.isdisjoint(touched) and not(seen & a.keys()) and not(B & a.keys())
        assert sum(marks.get(e,0)*n for e,n in boundary(a).items()) == 5*marks[x,(2,)]
        touched.update(edges)
        seen.update(a)
    previously = set()
    for z,w in product(range(L),repeat=2):
        sheet = {((x,y,z,w),(0,1)):1 for x,y in product(range(L),repeat=2)}
        assert len(B & sheet.keys())==1 and not boundary(sheet)
        assert not (seen & sheet.keys() or previously & sheet.keys())
        previously.update(sheet)
    touched = set()
    for z,w in product(range(0,8*(L//8),8),repeat=2):
        a = atom((0,0,z,w),(0,1))
        assert sum(a.get(f,0) for f in B)==5
        edges={e for f in a for e,_ in bd(f)}
        assert not (edges & touched)
        touched.update(edges)
    def possible(n):
        s = {0}
        for _ in range(n):
            s = {i+j for i in s for j in (-1,0,1)}
        assert s == set(range(-n,n+1))
        return s
    return len(possible(L*L))*len(possible(len(marks)))


def bare_gauge(n):
    """All flat dual 1-cochains on the actual 2 by 2 by n torus."""
    distribution = Counter()
    ternary = {0:0,1:1,4:-1}
    for hz in range(5):
        columns = {}
        for s in product(range(5),repeat=n):
            diffs = [(s[(k+1)%n]-s[k]+(hz if k==n-1 else 0))%5 for k in range(n)]
            if all(d in ternary for d in diffs):
                columns[s] = 1<<diffs.count(0), sum(ternary[d] for d in diffs)
        pair = {}
        for a,b in product(columns,repeat=2):
            f = [(v-u)%5 for u,v in zip(a,b)]
            if any(d not in ternary for d in f):
                continue
            for h in range(5):
                reverse = [(h-v)%5 for v in f]
                if all(d in ternary for d in reverse):
                    pair[a,b,h] = 1<<(f.count(0)+reverse.count(0))
        for hx,hy in product(range(5),repeat=2):
            for a,(wa,integer_sum) in columns.items():
                if a[0]:
                    continue
                forward_x=[(b,wb[0]*pair[a,b,hx]) for b,wb in columns.items() if (a,b,hx) in pair]
                forward_y=[(c,wc[0]*pair[a,c,hy]) for c,wc in columns.items() if (a,c,hy) in pair]
                for b,wx in forward_x:
                    for c,wy in forward_y:
                        closing=sum(wd[0]*pair[b,d,hy]*pair[c,d,hx] for d,wd in columns.items()
                                    if (b,d,hy) in pair and (c,d,hx) in pair)
                        distribution[integer_sum] += wa*wx*wy*closing
    assert all(v>0 and v==distribution[-k] for k,v in distribution.items())
    z=sum(distribution.values())
    return {k:Q(v,z) for k,v in distribution.items()}


def spin_partitions(n,p):
    """Two native 2 by n slices and an intermediate source at angle 2*pi/15."""
    z=next(v for a in range(2,1000) if (v:=pow(a,(p-1)//15,p))!=1 and
           pow(v,3,p)!=1 and pow(v,5,p)!=1)
    assert pow(z,15,p)==1
    w=[(4+2*pow(z,j,p)+2*pow(z,(-j)%15,p))%p for j in range(15)]
    edges=[(y*n+k,(1-y)*n+k) for y,k in product(range(2),range(n))]
    edges += [(y*n+k,y*n+(k+1)%n) for y,k in product(range(2),range(n))]
    slices=list(product(range(5),repeat=2*n))
    def intra(s,j):
        return prod(w[(3*(s[b]-s[a])+j*((b==0)-(a==0)))%15] for a,b in edges)%p
    base=[intra(s,0) for s in slices]
    results=[]
    for angle in (0,1):
        arr=base
        for i in range(2*n):
            h=5**(2*n-1-i)
            weights=[w[(3*j-(angle if i==0 else 0))%15]**2%p for j in range(5)]
            out=[0]*len(arr)
            for start in range(0,len(arr),5*h):
                for k in range(h):
                    vals=arr[start+k:start+k+5*h:h]
                    for a in range(5):
                        out[start+k+a*h]=sum(v*weights[(b-a)%5] for b,v in enumerate(vals))%p
            arr=out
        results.append(sum(intra(s,angle)*v for s,v in zip(slices,arr) if s[0]==0)%p)
    return results


def thin(n):
    primes=(1000000021,1000000321,1000000411,1000000531,1000000711)
    ints=[0,0]
    mod=1
    for p in primes:
        assert p%15==1 and all(p%d for d in range(2,isqrt(p)+1))
        vals=spin_partitions(n,p)
        for k,v in enumerate(vals):
            ints[k]+=mod*((v-ints[k])*pow(mod,-1,p)%p)
        mod*=p
    assert mod > 8**(12*n)*5**(4*n-1)
    occupied=Q(2*(ints[0]-ints[1]),3*ints[0])
    original=bare_gauge(n)
    joint={(x,j):v*w for x,v in original.items() for j,w in
           [(-1,occupied/2),(0,1-occupied),(1,occupied/2)]}
    assert all(joint.values()) and 0<occupied<1
    assert set(joint)==set(product(range(-n,n+1),(-1,0,1)))
    decorated=Counter()
    for (x,j),v in joint.items():
        decorated[x+5*j]+=v
    support=sorted(set(original)|set(decorated))
    for x,v in original.items():
        assert sum(w*(x+5*j) for (k,j),w in joint.items() if k==x) == v*x
    for residue in range(5):
        old=sum(v for k,v in original.items() if k%5==residue)
        new=sum(v for k,v in decorated.items() if k%5==residue)
        assert old==new
    residue0=sum(v for k,v in original.items() if k%5==0)
    assert residue0>=Q(1,5) and original[0]==residue0
    assert decorated[0] == (1-occupied)*original[0]
    assert decorated[-5] == decorated[5] == residue0*occupied/2
    conditional_tv=[]
    for residue in range(5):
        keys=[k for k in support if k%5==residue]
        denominator=sum(original.get(k,0) for k in keys)
        conditional_tv.append(sum(abs(original.get(k,0)-decorated[k]) for k in keys)/(2*denominator))
    assert conditional_tv[0]==occupied and all(Q(0)<v<=occupied for v in conditional_tv)
    assert (len(set(conditional_tv))==1) == (n==2)
    overlap=sum(min(original.get(k,0),decorated[k]) for k in support)
    beyond=sum(v for k,v in decorated.items() if k not in original)
    return occupied,1-overlap,beyond


if __name__=='__main__':
    assert [geometry(n) for n in (8,16,17)]==[387,16929,19107]
    print('G01 Joint support and separate signed block packings on three native tori: 387, 16929, 19107 pairs')
    p,tv,beyond=thin(2)
    assert p==tv==beyond==Q(133738,46948499)
    print('G02 Full joint and conditioned laws on 2x2x1x2: total variation',tv)
    p,tv,beyond=thin(3)
    assert p==Q(61440678734,17008949963893)
    assert tv==Q(1162418457639375015931,321879728241062173995207)
    assert beyond==Q(3456652436427592373215,965639184723186521985621)
    print('G03 Independently summed primary and dual 2x2x1x3: total variation',tv)
