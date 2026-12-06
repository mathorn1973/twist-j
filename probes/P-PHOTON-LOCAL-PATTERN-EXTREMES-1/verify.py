"""Independent exact checks of sealed native patterns, their frequencies and straight runs."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


AXES = tuple(range(4))
FACES = tuple(combinations(AXES, 2))


def step(x, index, delta=1):
    return tuple(a + delta if i == index else a for i, a in enumerate(x))


def extend(x, shape):
    y = tuple(max(0, min(a, n)) for a, n in zip(x, shape))
    t = max(abs(a-b) for a, b in zip(x, y))
    result = []
    for a, n in zip(y, shape):
        result.append(max(0, a - min(n, t)))
        t = max(0, t-n)
    return tuple(result)


def graph_test():
    shape = (1, 2, 1, 1)
    radius = sum(shape)
    window = [range(-radius, n+radius+1) for n in shape]
    mapping = {x: extend(x, shape) for x in product(*window)}
    for x, y in mapping.items():
        if all(0 <= a <= n for a, n in zip(x, shape)):
            assert y == x
        if any(a <= -radius or a >= n+radius for a, n in zip(x, shape)):
            assert y == (0, 0, 0, 0)
    counts = Counter()
    for x in product(*(range(a.start, a.stop-1) for a in window)):
        for i, j in FACES:
            walk = [mapping[x], mapping[step(x,i)], mapping[step(step(x,i),j)], mapping[step(x,j)]]
            directed = Counter()
            for a, b in zip(walk, walk[1:] + walk[:1]):
                assert sum(abs(s-t) for s,t in zip(a,b)) <= 1
                if a != b:
                    directed[min(a,b), max(a,b)] += 1 if a < b else -1
            cycle = [(edge, v) for edge,v in directed.items() if v]
            if cycle:
                assert len(cycle) == 4 and all(abs(v) == 1 for _,v in cycle)
                varying = [k for k in AXES if len({a[k] for a in walk}) > 1]
                assert len(varying) == 2 and len(set(walk)) == 4
            counts[bool(cycle)] += 1
    assert counts[True] > 6 and counts[False] > counts[True]
    return counts


def boundary(x, dims):
    out = {}
    for pos, k in enumerate(dims):
        lower = tuple(i for i in dims if i != k)
        sign = (-1)**pos
        out[x, lower] = -sign
        out[step(x,k),lower] = sign
    return out


def rank(vectors):
    pivots = {}
    for vec in vectors:
        v = [x % 5 for x in vec]
        for j in sorted(pivots):
            a = v[j]
            v = [(b-a*c) % 5 for b,c in zip(v,pivots[j])]
        if any(v):
            j = next(j for j,a in enumerate(v) if a)
            inv = pow(v[j], 3, 5)
            pivots[j] = [inv*a % 5 for a in v]
    return len(pivots)


def exact_native_block():
    origin = (0,)*4
    cubes=[]
    for i in AXES:
        dims=tuple(a for a in AXES if a!=i)
        cubes.extend((boundary(origin,dims),boundary(step(origin,i),dims)))
    faces=sorted(set().union(*(g.keys() for g in cubes)))
    edges=sorted(set().union(*(boundary(x,dims).keys() for x,dims in faces)))
    vector=[[g.get(face,0) for face in faces] for g in cubes]
    assert len(faces)==24 and len(edges)==32 and rank(vector[:-1])==7
    assert rank([[boundary(*f).get(e,0) for e in edges] for f in faces])==17
    # Two opposite 3-facet surfaces and one bridging face use distinct
    # Fourier factors; the bridging face shares a link with both surfaces.
    left, right=cubes[:2]
    bridge=(origin,(0,1))
    assert bridge not in left and bridge not in right
    assert set(left).isdisjoint(right)
    be=set(boundary(*bridge))
    assert all(any(be & set(boundary(*f)) for f in body) for body in (left,right))
    idx={f:i for i,f in enumerate(faces)}
    tests=[[(idx[f],s % 5) for f,s in left.items()],[(idx[f],-s % 5) for f,s in right.items()],[(idx[bridge],0)]]
    columns=[[(i,v[j]) for i,v in enumerate(vector[:-1]) if v[j]] for j in range(24)]
    frequency=Counter()
    accepted=0
    for coeff in product(range(5),repeat=7):
        values=[]
        for col in columns:
            v=sum(a*coeff[i] for i,a in col) % 5
            if v in (2,3):
                break
            values.append(v)
        if len(values)!=24:
            continue
        accepted+=1
        hit=tuple(all(values[i]==a for i,a in test) for test in tests)
        frequency[hit]+=1 << values.count(0)
    # Either complete surface fixes the intervening face to zero.
    assert set(frequency)=={(False,False,False),(False,False,True),(True,False,True),(False,True,True),(True,True,True)} and accepted>=128
    z=sum(frequency.values())
    for t in product((Fraction(0),Fraction(1,3),Fraction(1)),repeat=3):
        observed=sum(weight*(t[0] if k[0] else 1)*(t[1] if k[1] else 1)*(t[2] if k[2] else 1) for k,weight in frequency.items())
        def mul(p,q):
            return p[0]*q[0]+5*p[1]*q[1],p[0]*q[1]+p[1]*q[0]
        upper=(Fraction(1),Fraction(0))
        for a,d in zip(t,(6,6,1)):
            c=(1,0)
            for _ in range(d):
                c=mul(c,(Fraction(3,8),Fraction(-1,8)))
            upper=mul(upper,(1-(1-a)*c[0],-(1-a)*c[1]))
        a,b=z*upper[0]-observed,z*upper[1]
        if b>=0:
            assert a>=0 or 5*b*b>=a*a
        else:
            assert a>=0 and a*a>=5*b*b
    return accepted,z


def rectangle(length):
    faces=Counter()
    base=((x,0,0,0) for x in range(length))
    rim=Counter()
    for x in base:
        faces[x,(0,1)]+=1
        rim.update(boundary(x,(0,1)))
    rim={e:v for e,v in rim.items() if v}
    # Add the side of each one-cell prism with orientation cancelling the
    # difference between its translated top and the desired original rim.
    for k in (2,3):
        for d in (-1,1):
            for x in range(length):
                faces[step((x,0,0,0),k,d),(0,1)]+=1
            for (x,(i,)),v in rim.items():
                anchor=x if d==1 else step(x,k,-1)
                faces[anchor,(i,k)]+=d*v
    b=Counter()
    for f,v in faces.items():
        assert abs(v)==1
        for e,s in boundary(*f).items():
            b[e]+=v*s
    assert {e:v for e,v in b.items() if v}=={e:5*v for e,v in rim.items()}
    assert len(faces)==13*length+8 and len(rim)==2*length+2
    vertices=set()
    for x,(i,) in rim:
        vertices.update((x,step(x,i)))
    sealed=set(faces)
    for x in vertices:
        for i in AXES:
            for a in (x,step(x,i,-1)):
                for k in AXES:
                    if k!=i:
                        dims=tuple(sorted((i,k)))
                        sealed.update(((a,dims),(step(a,k,-1),dims)))
    assert len(sealed)<=109*length+104
    shifted={(step(x,2,8),dims) for x,dims in sealed}
    assert sealed.isdisjoint(shifted)
    return len(sealed)


def main():
    counts=graph_test()
    print(f"clamp-shrink: one signed face {counts[True]}, zero walk {counts[False]}; all edge, identity and exterior tests pass")
    accepted,z=exact_native_block()
    print(f"original free 4-cube: {accepted} legal fields; 2^24 Z={z}; 27 joint transforms of three touching/disjoint-face events pass")
    for length in (1,2,7,23):
        e=rectangle(length)
        print(f"isolated rectangle L={length} F={13*length+8} current={2*length+2} sealed={e}")


if __name__=="__main__":
    main()
