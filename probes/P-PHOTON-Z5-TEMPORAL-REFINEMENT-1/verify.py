"""Finite exact audits for the Z5 Gauss rank and one-link time subdivision."""
from fractions import Fraction as Q
from itertools import combinations, product


def need(condition, label):
    if not condition:
        raise ArithmeticError(label)


# Pairs represent a + b*phi over Q. Multiplication uses phi^2 = phi + 1.
def scalar(a, b=0):
    return Q(a), Q(b)


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def scale(k, x):
    return k * x[0], k * x[1]


def mul(x, y):
    a, b = x
    c, d = y
    return a*c + b*d, a*d + b*c + b*d


def positive(x):
    # 2*(a+b*phi) = A+B*sqrt(5). Opposite signs require one squared comparison.
    a, b = x
    A, B = 2*a + b, b
    if B == 0:
        return A > 0
    if A == 0:
        return B > 0
    if (A > 0) == (B > 0):
        return A > 0
    return A*A > 5*B*B if A > 0 else 5*B*B > A*A


def fourier_even(f):
    phi, inv = scalar(0, 1), scalar(-1, 1)
    x, y, z = f
    return (add(x, scale(2, add(y, z))),
            add(x, add(mul(inv, y), scale(-1, mul(phi, z)))),
            add(x, add(scale(-1, mul(phi, y)), mul(inv, z))))


def spectral_checks():
    one, zero, phi, inv = scalar(1), scalar(0), scalar(0, 1), scalar(-1, 1)
    inv2 = mul(inv, inv)
    data = (scalar(Q(2,5)), scale(Q(1,10),mul(phi,phi)), scale(Q(1,10),inv2))
    dual = (scalar(Q(1,2)), scalar(Q(1,4)), zero)
    need(fourier_even(data) == (one, scalar(Q(1,2)), zero), "Born transform")
    A, B = scale(Q(1,4),mul(phi,phi)), scale(Q(1,4),inv2)
    need(fourier_even(dual) == (one,A,B), "dual transform")
    need(add(inv,inv2)==one and add(inv,mul(inv2,B))==A, "strict Jensen chord")
    need(positive(B) and positive(add(A,scale(-1,B))) and positive(add(one,scale(-1,A))), "0<B<A<1")
    need(positive(add(phi,scalar(-1))) and positive(add(scalar(2),scale(-1,phi))), "0<log2(phi)<1")
    need(positive(add(mul(phi,phi),scalar(-2))), "no Born half-step")
    root=(scalar(0),scalar(0),scalar(Q(1,2)))
    root_ft=fourier_even(root)
    need(tuple(mul(x,x) for x in root_ft)==(one,A,B) and positive(scale(-1,root_ft[1])),
         "stochastic dual square root has negative spectrum")
    print("G01 exact Z5 Fourier spectra, strict Jensen chord, signed square-root spectrum")


def sumset(a,b):
    return frozenset((i+j)%5 for i in a for j in b)


def subdivisions():
    subsets=[frozenset(c) for size in range(1,6) for c in combinations(range(5),size)]
    for a in subsets:
        for b in subsets:
            need(len(sumset(a,b))>=min(5,len(a)+len(b)-1), "Z5 sumset bound")
    target=frozenset((0,1,4))
    need([s for s in subsets if sumset(s,s)==target]==[frozenset((2,3))],
         "unique candidate support of dual square root")
    need(all(len(sumset(sumset(s,s),s))>=4 for s in subsets if len(s)>=2),
         "dual cannot have a positive cube or higher convolution root")
    # Fourier clock: c=cos(pi/5)=phi/2 and C=phi^2 bound the two harmonics.
    phi=scalar(0,1)
    need(positive(add(scale(Q(1,2),phi),scalar(-Q(4,5)))), "c > 4/5")
    C=mul(phi,phi)
    need(positive(add(scalar(Q(21,8)),scale(-1,C))), "C < 21/8")
    # Uniform total-variation separation of all homogeneous m-th powers.
    r=Q(49,100)
    need(Q(1,2)-2*Q(1,1000)>r, "primal target neighborhood")
    need(Q(7,10)**2==r and (Q(4,5)*Q(7,10)-Q(1,2))**2>Q(2,1000), "m=2")
    need(Q(63,80)**3<r and (Q(4,5)*Q(63,80)-Q(1,2))**3>Q(2,1000), "m=3")
    need(sum(Q(7,10)**j for j in range(5))>Q(21,8) and r**5>Q(2,1000), "m>=4")
    A,B=scale(Q(1,4),C),scale(Q(1,4),scalar(2,-1))
    need(positive(add(A,scalar(-Q(65,100)))) and positive(add(scalar(Q(1,10)),scale(-1,B))),
         "dual coefficients")
    need(Q(63,100)**2>Q(73,100)**3 and sum(Q(73,100)**j for j in range(4))>Q(21,8)
         and Q(63,100)**4>Q(12,100), "dual neighborhood m>=3")
    print("G02 exact square-root support, all 961 nonempty sumset pairs, uniform TV separation")


def divergence(vertices, edges, current):
    div=[0]*vertices
    for (a,b),j in zip(edges,current):
        div[a]-=j
        div[b]+=j
    return div


def census():
    cases=[
        ("path",3,[(0,1),(1,2)],1),
        ("square",4,[(0,1),(1,2),(2,3),(3,0)],3),
        ("theta",2,[(0,1)]*3,7),
        ("bowtie",5,[(0,1),(1,2),(2,0),(0,3),(3,4),(4,0)],9),
        ("tetrahedron",4,list(combinations(range(4),2)),15),
        ("five-strands",2,[(0,1)]*5,53),
    ]
    for name,V,E,expected in cases:
        full=rank=0
        for word in product(range(5),repeat=len(E)):
            if all(x%5==0 for x in divergence(V,E,word)):
                full+=1
                rank+=all(x in (0,1,4) for x in word)
        rho=len(E)-V+1
        direct=sum(all(x%5==0 for x in divergence(V,E,j))
                   for j in product((-1,0,1),repeat=len(E)))
        need(full==5**rho and rank==direct==expected and rank<=3**rho, name)
        print(f"G03 {name}: rho={rho} full={full} rank={rank}")


def torus(L):
    coords=list(product(range(L),repeat=3))
    def node(v):
        x,y,z=(k%L for k in v)
        return (x*L+y)*L+z
    def move(v,d,s=1):
        return tuple(v[i]+(s if i==d else 0) for i in range(3))
    edges=[(node(v),node(move(v,d))) for v in coords for d in range(3)]
    edge_id={e:i for i,e in enumerate(edges)}
    def chain(path):
        result={}
        for u,v in zip(path,path[1:]):
            a,b=node(u),node(v)
            e=(a,b) if (a,b) in edge_id else (b,a)
            idx=edge_id[e]
            result[idx]=result.get(idx,0)+(1 if e==(a,b) else -1)
        return {k:v for k,v in result.items() if v}
    def check_chain(cur):
        vec=[cur.get(i,0) for i in range(len(edges))]
        need(all(x in (-1,0,1) for x in vec),"ternary")
        return divergence(L**3,edges,vec)
    rho=len(edges)-len(coords)+1
    need(rho==2*L**3+1, "torus cycle rank")
    if L%2==0:
        used=set()
        loops=0
        for p in coords:
            if (p[0]+p[1])%2: continue
            u,v=move(p,0),move(p,1)
            cur=chain([p,u,move(u,1),v,p])
            need(len(cur)==4 and not used.intersection(cur) and not any(check_chain(cur)), "xy cycle packing")
            used.update(cur); loops+=1
        for x,y in product(range(L),repeat=2):
            cur=chain([(x,y,k) for k in range(L+1)])
            need(len(cur)==L and not used.intersection(cur) and not any(check_chain(cur)), "z cycle packing")
            used.update(cur); loops+=1
        need(loops==L**3//2+L**2, "independent cycle count")
        print(f"G04 L={L} rho={rho} independent cycles={loops}")
    # Disjoint 2x3x3 boxes. At each source five edge-disjoint paths meet the sink.
    boxes=0
    global_edges=set()
    for x in range(0,L-1,2):
        for y in range(1,L-1,3):
            for z in range(1,L-1,3):
                p=(x,y,z); q=move(p,0); cur=chain([p,q])
                for d,s in ((1,-1),(1,1),(2,-1),(2,1)):
                    detour=chain([p,move(p,d,s),move(q,d,s),q])
                    need(not set(cur).intersection(detour), "disjoint detours")
                    cur.update(detour)
                div=check_chain(cur)
                need(len(cur)==13 and div[node(p)]==-5 and div[node(q)]==5 and sum(map(abs,div))==10,
                     "mod-five charge junction")
                need(not global_edges.intersection(cur), "disjoint boxes")
                global_edges.update(cur); boxes+=1
    if L%6==0:
        need(boxes==L**3//18, "positive-density configurations")
    print(f"G05 L={L} isolated charge-five boxes={boxes}")


def entropy_fixtures():
    """Audit the reflection gluing and one-axis seam injection without a state-space matrix."""
    # A one-vertex open cube: six boundary ports in global positive-axis convention.
    ports = list(product((-1, 0, 1), repeat=3))
    fibers = [(incoming, outgoing) for incoming in ports for outgoing in ports
              if (sum(incoming) - sum(outgoing)) % 5 == 0]
    need(len(fibers) > len(ports), "open boundary degrees of freedom")
    side = 2
    sites = list(product(range(side), repeat=3))

    def predecessor(site, axis, shape):
        return tuple((v-1) % shape[i] if i == axis else v for i, v in enumerate(site))

    def conserved(current, shape):
        for v in product(*(range(n) for n in shape)):
            divergence = sum(current[v, j] - current[predecessor(v, j, shape), j]
                             for j in range(3))
            if divergence % 5:
                return False
        return True

    def insert_plane(current, shape, j):
        # Split the periodic seam in direction j by inserting one new face of vertices.
        enlarged = tuple(n + (i == j) for i, n in enumerate(shape))
        result = dict(current)
        for u in product(*(range(n) for n in enlarged)):
            if u[j] == shape[j]:
                before = predecessor(u, j, enlarged)
                for i in range(3):
                    result[u, i] = current[before, i] if i == j else 0
        return result, enlarged

    for incoming, outgoing in fibers:
        current = {}
        for v in sites:
            reflected = sum(v)
            for i in range(3):
                # det(R) R in fixed global positive coordinate edge directions.
                sign = (-1) ** (reflected + v[i])
                current[v, i] = sign * (incoming[i] if v[i] else outgoing[i])
        shape = (side, side, side)
        need(conserved(current, shape), "normal-port gluing under all eight reflections")
        original = dict(current)
        for i in range(3):
            current, shape = insert_plane(current, shape, i)
            need(conserved(current, shape), "subdivide periodic seam and insert zero tangential edges")
        need(all(current[key] == value for key, value in original.items()), "restriction is a left inverse")
    # Two distinct l=2 fillings with the identical all-zero port data can be chosen
    # INDEPENDENTLY in reflected blocks. An interior xy cycle is sufficient.
    l = 2
    cycle = {((0,0,0),0):1, ((1,0,0),1):1, ((0,1,0),0):-1, ((0,0,0),1):-1}
    big = (2*l,) * 3
    coords = list(product(range(2*l), repeat=3))
    for mask in (0x01, 0x96, 0xff):
        edges = {(v,i):0 for v in coords for i in range(3)}
        original_bits = []
        for number, block in enumerate(sites):
            if not (mask >> number) & 1:
                continue
            for (p, i), val in cycle.items():
                image = [l*block[j] + (l-1-p[j] if block[j] else p[j]) for j in range(3)]
                image[i] -= block[i]  # transport to the positive edge's origin
                key = (tuple(image), i)
                need(edges[key] == 0, "disjoint block interiors")
                edges[key] = val * (-1)**(sum(block) + block[i])
                if p == (0,0,0) and i == 0:
                    original_bits.append(number)
        need(conserved(edges, big), "independent reflected fillings conserve current")
        need(sum(2**i for i in original_bits)==mask, "recover each separate block choice")
    print("G06 all one-site boundary fibers glued and seam subdivisions inverted; independent two-site block choices")


def main():
    spectral_checks()
    subdivisions()
    census()
    for L in (3,4,6):
        torus(L)
    entropy_fixtures()


if __name__=="__main__":
    main()
