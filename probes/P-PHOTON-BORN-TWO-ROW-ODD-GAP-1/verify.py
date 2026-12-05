"""Finite exact audits of the fixed-weight two-row odd-spectrum theorem."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
import resource
import sys


def need(test, message):
    if not test:
        raise ArithmeticError(message)


def memory_guard():
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform != "darwin":
        rss *= 1024
    if rss > 256*1024**2:
        raise MemoryError("256 MiB verification cap")


def popcount(value):
    return bin(value).count("1")


def power_exponent(labels):
    residues = [v % 5 for v in labels]
    if 2 in residues or 3 in residues:
        return None
    return sum(v != 0 for v in residues)


def rectangle(m):
    faces = []
    for x in range(m):
        for y in range(2):
            faces.append({(x,y,0):1, (x+1,y,1):1, (x,y+1,0):-1, (x,y,1):-1})
    links = sorted(set().union(*faces))
    return [[face.get(edge,0) for face in faces] for edge in links]


def local_spatial_exponent(row):
    m = len(row)//2
    labels = list(row) + list(row[:2]) + list(row[-2:])
    for x in range(m):
        labels.append(row[2*x] - row[2*x+1])
        if x > 0:
            labels += [row[2*x+j] - row[2*x+j-2] for j in range(2)]
    return power_exponent(labels)


def gauge_gate():
    for m in (1,3):
        incidence = rectangle(m)
        need(len(incidence) == 5*m+2, "wrong rectangular link count")
        for j in range(2*m):
            need(any(col[j] and sum(t != 0 for t in col)==1 for col in incidence),
                 "missing private boundary edge")
        for row in product(range(5),repeat=2*m):
            link = [sum(a*b for a,b in zip(column,row)) for column in incidence]
            need(power_exponent(link) == local_spatial_exponent(row), "Born link factorization")
    print("G1 native link incidence and both kinds of open boundary: 2x1 and 2x3 rectangles")


def quadratic_mul(x,y):
    # Coefficient pairs for a + b sqrt(33), with rational a and b.
    a,b = x
    c,d = y
    return (a*c+33*b*d, a*d+b*c)


def nonnegative(x):
    a,b = x
    if b == 0:
        return a >= 0
    if b > 0:
        return a >= 0 or 33*b*b >= a*a
    return a >= 0 and a*a >= 33*b*b


def backbone_gate():
    # 16P is an integer matrix. The Perron eigenvalue of 16P is (9+sqrt(33))/2.
    mat = [[4,1,2], [1,4,2], [2,2,4]]
    need(max(map(sum,mat)) == 8, "leaf norm")
    h = [(Fraction(1),0),(Fraction(1),0),(Fraction(-1,4),Fraction(1,4))]
    eigenvalue = (Fraction(9,2),Fraction(1,2))
    for row,h_i in zip(mat,h):
        lhs = tuple(sum(k*x[j] for k,x in zip(row,h)) for j in range(2))
        need(lhs == quadratic_mul(eigenvalue,h_i) and nonnegative(h_i), "Perron identity")
    v = [1,1,1]
    spectral = (Fraction(3),Fraction(0))
    for _ in range(24):
        need(nonnegative((spectral[0]-sum(v),spectral[1])), "distinguished path bound")
        spectral = quadratic_mul(spectral,eigenvalue)
        v = [sum(k*t for k,t in zip(row,v)) for row in mat]
    print("G2 three-mask leaf norm, exact Perron eigenpair, 24 path lengths")


def finite_graph(m,T):
    def index(t,x,y):
        return 2*((t % T)*m+x)+y
    edges = []
    end = []
    base_edges = []
    for t,x,y in product(range(T),range(m),range(2)):
        i = index(t,x,y)
        edges.append((i,index(t+1,x,y)))
        if x+1 < m:
            edges.append((i,index(t,x+1,y)))
        if y == 0:
            edges.append((i,index(t,x,1)))
            base_edges.append((i//2,index(t+1,x,0)//2))
            if x+1 < m:
                base_edges.append((i//2,index(t,x+1,0)//2))
        if x == 0:
            end.append(i)
        if x == m-1:
            end.append(i)
    adj = [0]*(2*m*T)
    for i,j in edges:
        adj[i] |= 1<<j
        adj[j] |= 1<<i
    return adj,edges,end,base_edges


def components(mask,adj):
    out = []
    rest = mask
    while rest:
        seed = rest & -rest
        todo = seed
        reached = seed
        while todo:
            bit = todo & -todo
            todo ^= bit
            add = adj[bit.bit_length()-1] & rest & ~reached
            todo |= add
            reached |= add
        out.append(reached)
        rest ^= reached
    return out


def matmul(a,b):
    cols = list(zip(*b))
    return [[sum(x*y for x,y in zip(row,col)) for col in cols] for row in a]


def trace_route(m,T):
    # Use the nonsymmetric d(s)C(s,r) matrix inside the cyclic trace.
    rows = []
    for s in product((-1,0,1), repeat=2*m):
        k = local_spatial_exponent(s)
        if k is not None:
            rows.append((s,k))
    shift = 7*m+2
    transfer = []
    for s,k in rows:
        line = []
        for r,_ in rows:
            step = power_exponent(x-y for x,y in zip(s,r))
            line.append(0 if step is None else 1 << (shift-k-step))
        transfer.append(line)
    mat = transfer
    for _ in range(T-1):
        mat = matmul(mat,transfer)
    return Fraction(sum(mat[i][i] for i in range(len(mat))), 1 << (shift*T))


def sign_gate(m,T,pieces):
    rowmask = (1 << (2*m))-1
    later = rowmask << (2*m*(T//2))
    if any(c & rowmask and c & later for c in pieces):
        return
    def read(plus,minus,off):
        # Nonlinear, odd on the whole row. It includes a mixed cubic term.
        s = [int(bool(plus & (1<<(off+i))))-int(bool(minus & (1<<(off+i))))
             for i in range(2*m)]
        return sum((i+1)*v for i,v in enumerate(s)) + 3*s[0]**2*s[-1]
    for signs in product((False,True),repeat=len(pieces)):
        plus = sum(c for c,positive in zip(pieces,signs) if positive)
        minus = sum(c for c,positive in zip(pieces,signs) if not positive)
        flip = sum(c for c in pieces if c & rowmask)
        altered_plus = (plus & ~flip) | (minus & flip)
        altered_minus = (minus & ~flip) | (plus & flip)
        off = 2*m*(T//2)
        need(read(altered_plus,altered_minus,0) == -read(plus,minus,0), "odd row reversal")
        need(read(altered_plus,altered_minus,off) == read(plus,minus,off), "later row changed")


def cylinder(m,T):
    adj,edges,end,base_edges = finite_graph(m,T)
    N = len(adj)
    common = N+len(edges)+len(end)
    partition = 0
    seen = defaultdict(int)
    activity = {}
    projected = defaultdict(int)
    touching = False
    for mask in range(1<<N):
        if mask % 1024 == 0:
            memory_guard()
        pieces = components(mask,adj)
        cut = sum(((mask>>i)^(mask>>j))&1 for i,j in edges)
        cut += sum((mask>>i)&1 for i in end)
        exponent = popcount(mask)+cut
        weight = 1 << (common+len(pieces)-exponent)
        partition += weight
        for c in pieces:
            seen[c] += weight
        Ds = []
        for c in pieces:
            Ds.append(sum(1<<j for j in range(m*T) if (c>>(2*j))&3))
        need(sum(popcount(d) for d in Ds) == popcount(sum(Ds)), "overlapping projections")
        if not touching:
            union = sum(Ds)
            touching = any((union>>j)&1 and any((d>>i)&1 and not (d>>j)&1 for d in Ds)
                           for i,j in base_edges)
        if len(pieces) == 1:
            activity[mask] = weight
            projected[Ds[0]] += weight
        if m == 1:
            sign_gate(m,T,pieces)
    need(touching, "missing separated components touching after projection")
    need(Fraction(partition,1<<common) == trace_route(m,T), "mask and transfer partition disagree")
    for c,w in seen.items():
        need(w*(1<<common) <= partition*activity[c], "individual component deletion")
    gamma = (Fraction(9,16),Fraction(1,16))
    for D,w in projected.items():
        nbr = 0
        for i,j in base_edges:
            if ((D>>i)^(D>>j))&1:
                nbr |= (1<<j) if (D>>i)&1 else (1<<i)
        times = [t for t in range(T) if D & (((1<<m)-1)<<(t*m))]
        dist = max(min((x-y)%T,(y-x)%T) for x in times for y in times)
        prefactor = Fraction(3,1<<(popcount(D)+popcount(nbr)))
        bound = (prefactor,Fraction(0))
        for _ in range(dist):
            bound = quadratic_mul(bound,gamma)
        need(nonnegative((bound[0]-Fraction(w,1<<common),bound[1])), "summed projected bound")
    print(f"G3 2x{m} spatial by time {T}: exact trace, {len(seen)} deletions, {len(projected)} projections")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("use ordinary Python without optimization")
    gauge_gate()
    backbone_gate()
    cylinder(1,4)
    cylinder(2,4)
    print("G4 whole-row sign pairing exhaustive on the four-time 2x1 cylinder")
