"""Exact prospective Fourier, native patch, and integer local-cost controls."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import prod


def cyclotomic_integer(poly):
    """Reduce a Laurent polynomial at exp(i*pi/5) modulo Phi_10."""
    p = [poly.get(i, 0) for i in range(10)]
    for i in range(9, 3, -1):
        c = p[i]
        for j, a in enumerate((1, -1, 1, -1, 1)):
            p[i-4+j] -= c*a
    assert p[1:] == [0]*9
    return p[0]


def mul10(p, q):
    result = Counter()
    for i, a in p.items():
        for j, b in q.items():
            result[(i+j) % 10] += a*b
    return result


def coupled_sheets():
    # Normalized disk of area a contributes 2**a + 2*cos(theta).
    groups = [((1,0), (1,3,5,7,9)), ((0,1), (2,3,4,5,6)), ((1,-1), (2,3))]
    def primal(phase, subtract):
        integral = Counter()
        for x, y in product(range(5), repeat=2):
            total = {0: 1}
            for i, ((u,v), areas) in enumerate(groups):
                f = {0: 1}
                for a in areas:
                    j = (2*(u*x+v*y) + phase*(u+v)) % 10
                    fac = Counter({0: 2**a}); fac[j] += 1; fac[-j % 10] += 1
                    f = mul10(f, fac)
                if subtract and i < 2:
                    f[0] -= 1
                total = mul10(total, f)
            integral.update(total)
        return Q(cyclotomic_integer(integral), 25)
    flux = {(0,0): 1}
    for (u,v), areas in groups:
        for a in areas:
            nxt = Counter()
            for (x,y), w in flux.items():
                for k, scale in ((-1,1),(0,2**a),(1,1)):
                    nxt[x+k*u,y+k*v] += w*scale
            flux = nxt
    mass = Counter()
    for (x,y), w in flux.items():
        if x % 5 == y % 5 == 0:
            mass[(x+y)//5] += w
    normal = sum(mass.values())
    signed = sum((1 if j % 2 == 0 else -1)*w for j,w in mass.items())
    assert (primal(0,False), primal(1,False)) == (normal, signed)
    majorant = primal(0,True)
    maxima = [prod(2**a + 2 for a in ar) for _,ar in groups[:2]]
    assert 0 < signed <= majorant <= normal * prod(1-Q(1,m) for m in maxima)
    assert sorted(mass) == [-2,-1,0,1,2]
    return len(flux), len(mass), majorant-signed


def step(v, i, t=1):
    return tuple(a + t*(j==i) for j,a in enumerate(v))


def boundary(cells):
    out = Counter()
    for (v, axes), n in cells.items():
        for j, i in enumerate(axes):
            a = axes[:j] + axes[j+1:]
            out[step(v,i), a] += n*(-1)**j
            out[v, a] -= n*(-1)**j
    return {f:n for f,n in out.items() if n}


def rank5(rows):
    basis = {}
    for row in rows:
        v = [x % 5 for x in row]
        for i in sorted(basis):
            t = v[i]
            if t:
                v = [(x-t*y)%5 for x,y in zip(v,basis[i])]
        if any(v):
            i = next(i for i,t in enumerate(v) if t)
            basis[i] = [x*pow(v[i],-1,5)%5 for x in v]
    return len(basis)


def native_patch():
    origin = (0,0,0,0)
    anchors = [origin,step(origin,0),step(origin,1)]
    groups, blocks, states = [], [], []
    for v in anchors:
        p = (v, (0,1)); cubes = []
        for t,axis in product((1,-1),(2,3)):
            base = v if t > 0 else step(v,axis,-1)
            b = boundary({(base,(0,1,axis)):1})
            cubes.append({f:-b[p]*a for f,a in b.items()})
        groups.append(cubes)
        block = set().union(*cubes); blocks.append(block); st=[]
        for k in product((-1,0,1),repeat=4):
            raw = {f:sum(a*b.get(f,0) for a,b in zip(k,cubes)) for f in block}
            central = (raw[p]+2)%5-2
            if abs(central)>1:
                continue
            j = (central-raw[p])//5; raw[p]=central
            assert boundary(raw) == boundary({p:5*j})
            st.append((raw,j,sum(map(abs,raw.values()))))
        states.append(st)
    faces = sorted(set.union(*blocks))
    cols = [boundary({f:1}) for f in faces]
    edges = set().union(*cols)
    assert len(faces)-rank5([[v.get(e,0) for v in cols] for e in edges]) == 12
    assert not (blocks[1] & blocks[2])
    for i,cubes in enumerate(groups):
        for cube in cubes:
            cap = next(f for f in cube if f[1]==(0,1) and f[0]!=anchors[i])
            assert sum(cap in b for bs in groups for b in bs) == 1 and cube[cap]==1
    mass = [Counter() for _ in range(2)]; admissible = 0
    for a,qa,wa in states[0]:
        leaves = []
        for i in [1,2]:
            joint = sorted(blocks[i] & blocks[0]); assert len(joint)==4
            row=[]
            for b,qb,wb in states[i]:
                sums=[a[f]+b[f] for f in joint]
                if max(map(abs,sums))<=1:
                    correction=sum(abs(x)-abs(a[f])-abs(b[f]) for f,x in zip(joint,sums))
                    row.append((qb,wb+correction))
            leaves.append(row)
        for (qb,wb),(qc,wc) in product(*leaves):
            admissible+=1; w=1 << (len(faces)-wa-wb-wc)
            mass[0][qa+qb+qc]+=w
            mass[1][qa-qb-qc]+=w
    for m in mass:
        assert min(m)<0 and all(m[q]==m[-q] for q in m) and m[0]==max(m.values())
        assert 0<sum((1 if q%2==0 else -1)*w for q,w in m.items())<sum(m.values())
    assert sum(mass[0].values())==sum(mass[1].values()) and mass[0]!=mass[1]
    return len(faces), len(edges), admissible, tuple(max(m) for m in mass)


def log_bounds(a,b):
    z=Q(a-b,a+b)
    assert 0 <= z < 1
    lo=2*(z+z**3/3)
    return lo,lo+2*z**5/(5*(1-z*z))


def smooth_laws():
    # Exact coefficients of (z**(-1)+a+z)**(L**2).
    counts=[]
    for a in [4,6]:
        for L in [9,15,21]:
            n=L*L; row=[1]
            for _ in range(n):
                out=[0]*(len(row)+2)
                for j,v in enumerate(row):
                    out[j]+=v; out[j+1]+=a*v; out[j+2]+=v
                row=out
            lo,hi=log_bounds(row[n],row[n+1]); limit=Q(a+2,4)
            assert limit-Q(1,8) < n*lo <= n*hi < limit+Q(1,8)
            for k in range(1,L//3+1):
                k0,k1=log_bounds(row[n],row[n+k]); scale=k*k
                assert Q(9,10)<k0/(scale*hi)<=k1/(scale*lo)<Q(11,10)
            counts.append(L//3)
    # Equal variance in a single law and a 50:50 mixture, different curvatures.
    v = Q(1,8); low, high = Q(1,12), Q(1,6)
    assert (low+high)/2 == v and Q(1, 2*v) == 4
    # (1/low**1.5+1/high**1.5)/(2/low**.5+2/high**.5)
    # simplifies to 9-3*sqrt(2), which lies strictly between 4.7 and 4.8.
    assert ((9-Q(48,10))/3)**2 < 2 < ((9-Q(47,10))/3)**2
    return sum(counts), '3/2 and 2; matched variances 1/8'



if __name__ == '__main__':
    print('G1 full clock group versus closed flows and simultaneous scalar subtractions', coupled_sheets())
    print('G2 native three-plaquette source patch, signed quanta and all exterior-free fillings', native_patch())
    print('G3 integer coefficient controls and different allowed absolute costs', smooth_laws())
