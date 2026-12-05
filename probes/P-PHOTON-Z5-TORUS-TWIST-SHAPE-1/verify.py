"""Finite exact audits of the hypotheses used in the two finite-torus inequalities."""
from itertools import combinations, product

ZERO = (0, 0)
ONE = (1, 0)


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def minus(x, y):
    return x[0] - y[0], x[1] - y[1]


def times(x, y):
    """Quadratic integers in theta = (sqrt(5)-1)/2."""
    a, b = x
    c, d = y
    return a*c + b*d, a*d + b*c - b*d


def scale(k, x):
    return k*x[0], k*x[1]


def power(x, n):
    result = ONE
    while n:
        if n % 2:
            result = times(result, x)
        x = times(x, x)
        n //= 2
    return result


def sign(x):
    a, b = x
    u = 2*a - b
    if not u:
        return (b > 0) - (b < 0)
    if not b or (u > 0) == (b > 0):
        return (u > 0) - (u < 0)
    delta = u*u - 5*b*b
    return ((u > 0) - (u < 0)) * ((delta > 0) - (delta < 0))


def step(p, axis, lengths):
    q = list(p)
    q[axis] = (q[axis] + 1) % lengths[axis]
    return tuple(q)


def rank_mod5(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    rank = 0
    for j in range(cols):
        pivot = next((i for i in range(rank, rows) if matrix[i][j] % 5), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inv = pow(matrix[rank][j] % 5, -1, 5)
        row = [(v*inv) % 5 for v in matrix[rank]]
        matrix[rank] = row
        for i in range(rank+1, rows):
            c = matrix[i][j] % 5
            if c:
                matrix[i] = [(u-c*v) % 5 for u,v in zip(matrix[i], row)]
        rank += 1
        if rank == rows:
            break
    return rank


def cohomology(lengths):
    points = list(product(*(range(n) for n in lengths)))

    def coboundary_rank(k):
        old = [(p,a) for p in points for a in combinations(range(4),k)]
        index = {x:i for i,x in enumerate(old)}
        matrix = []
        for p in points:
            for axes in combinations(range(4),k+1):
                row = [0]*len(old)
                for i,a in enumerate(axes):
                    sub = axes[:i] + axes[i+1:]
                    t = (-1)**i
                    row[index[step(p,a,lengths),sub]] += t
                    row[index[p,sub]] -= t
                matrix.append(row)
        return rank_mod5(matrix)

    pairs = tuple(combinations(range(4),2))
    basis = lambda h,p,ab: int(h==ab and p[h[0]]==p[h[1]]==0)
    r1,r2 = coboundary_rank(1),coboundary_rank(2)
    assert 6*len(points)-r1-r2 == 6
    for h in pairs:
        for p in points:
            for a,b,c in combinations(range(4),3):
                deriv = (basis(h,step(p,a,lengths),(b,c))-basis(h,p,(b,c))
                       - basis(h,step(p,b,lengths),(a,c))+basis(h,p,(a,c))
                       + basis(h,step(p,c,lengths),(a,b))-basis(h,p,(a,b)))
                assert deriv % 5 == 0
        for ab in pairs:
            plane = [p for p in points if all(p[i]==0 for i in range(4) if i not in ab)]
            assert sum(basis(h,p,ab) for p in plane) == int(h==ab)
    for z in range(lengths[3]):
        for p in points:
            for axis in (0,1,3):
                q = step(p,axis,lengths)
                grad = int(0<q[3]<=z) - int(0<p[3]<=z)
                assert grad == int(axis==3)*(int(p[3]==0)-int(p[3]==z))
    labels = tuple(product(range(5), repeat=3))
    selected = []
    for q in labels:
        hist = [0]*5
        for h in labels:
            hist[(sum(a*b for a,b in zip(q,h))+h[2]) % 5] += 1
        if hist == [125,0,0,0,0]:
            selected.append(q)
        else:
            assert hist == [25]*5
    assert selected == [(0,0,4)]
    return r1,r2


def cyclic_product(x,y):
    return tuple(sum(x[i]*y[(k-i)%5] for i in range(5)) for k in range(5))


def cyclic_matrix_product(x,y):
    n = len(x)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            entries = [cyclic_product(x[i][r],y[r][j]) for r in range(n)]
            row.append(tuple(map(sum,zip(*entries))))
        out.append(row)
    return out


def phased_projections():
    kernel = (2,1,0,0,1)
    for weights in ((1,1,1,1,1),(0,2,1,3,0),(4,0,0,0,1),(2,3,5,7,11)):
        transfer = []
        for s in range(5):
            row = []
            for t in range(5):
                h = [0]*5
                # Two cut translations and a residual translation of p0,q1
                # in four raw Z5 link variables (p0,q0,p1,q1).
                for i,j,g in product(range(5),repeat=3):
                    factors = (i+g,t+i-s,j,j+g)
                    w = weights[s]*weights[t]
                    for f in factors:
                        w *= kernel[f%5]
                    h[(i+j)%5] += w
                row.append(tuple(h))
            transfer.append(row)
        matrix = transfer
        for n in range(1,10):
            h = tuple(sum(matrix[i][i][k] for i in range(5)) for k in range(5))
            assert h[1]==h[4] and h[2]==h[3]
            charged = (h[0]-h[2],h[1]-h[2])
            assert sign(charged)>0
            # At cut area 2, 1-rho^2=(14+3*theta)/16.
            bound = scale(sum(h),power((14,3),2*n))
            assert sign(minus(bound,scale(16**(2*n),charged)))>0
            matrix = cyclic_matrix_product(matrix,transfer)


def cut_spectra():
    eigen = ((4,0),(2,1),(1,-1),(1,-1),(2,1))
    for area in range(1,7):
        minimum = power((1,-1),area)
        for labels in product(range(5),repeat=area):
            if sum(labels)%5:
                continue
            value = ONE
            for i in labels:
                value = times(value,eigen[i])
            assert sign(minus(value,minimum))>=0
            assert sign(minus((4**area,0),value))>=0
        for charged in ((2**area,1),(2**area-1,-1)):
            assert sign(charged)>0
            assert sign(minus(minus((2**area+2,0),charged),minimum))>=0


def primal_blocks():
    lengths = (2,2,2,2)
    points = tuple(product(range(2),repeat=4))
    blocks = tuple(product(range(2),repeat=2))
    # A deterministic native link field, with 01 curvature computed independently.
    def link(p,axis):
        a,b,c,d=p
        return (a+2*b+3*c+d+axis*(a*c+b*d)+a*b*(d+axis)+axis*c*d)%5

    tables=[]
    weight=((8,0),(4,2),(2,-2),(2,-2),(4,2)) # 4 times primal w
    for block in blocks:
        flux=[]
        for p in points:
            if p[:2]!=block:
                continue
            flux.append((link(p,0)+link(step(p,0,lengths),1)
                        -link(step(p,1,lengths),0)-link(p,1))%5)
        values=[]
        for shift in range(5):
            v=ONE
            for f in flux:
                v=times(v,weight[(f+shift)%5])
            values.append(v)
        m=values[0]
        for x in values[1:]:
            if sign(minus(x,m))<0:
                m=x
        assert all(sign(minus(scale(4**4,m),times(power((1,-1),4),x)))>=0 for x in values)
        tables.append((m,[minus(x,m) for x in values]))
    sums=[[ZERO,ZERO] for _ in range(16)]
    for first in product(range(5),repeat=3):
        shifts=first+((-sum(first))%5,)
        for mask in range(16):
            for twist in (0,1):
                value=ONE
                for i,(m,residues) in enumerate(tables):
                    term=m if mask&(1<<i) else residues[(shifts[i]+int(i==0)*twist)%5]
                    assert sign(term)>=0
                    value=times(value,term)
                sums[mask][twist]=add(sums[mask][twist],value)
    assert all(x==y for x,y in sums[1:])
    total=[ZERO,ZERO]
    for x,y in sums:
        total[0]=add(total[0],x)
        total[1]=add(total[1],y)
    rhoB=power((1,-1),4)
    factor=power(minus((4**4,0),rhoB),4)
    bound=times(factor,total[0])
    assert sign(minus(bound,scale(4**16,sums[0][0])))>=0
    assert sign(minus(bound,scale(4**16,minus(total[0],total[1]))))>=0


def main():
    for lengths in ((2,2,2,2),(2,2,2,5)):
        ranks=cohomology(lengths)
        print(f"torus {lengths}: coboundary ranks {ranks}; six backgrounds and one mixed character")
    cut_spectra()
    print("cut spectra: six sizes and two conjugate charge pairs verified over Z[theta]")
    phased_projections()
    print("residual gauge phases: 36 two-cut trace comparisons verified")
    primal_blocks()
    print("primal relocation: 15 shared expanded terms; positive residual and prefactor one verified")


if __name__=="__main__":
    main()
